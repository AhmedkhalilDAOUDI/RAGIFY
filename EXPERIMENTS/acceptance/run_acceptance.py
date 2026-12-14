"""Drive the real RAGIFY HTTP API end to end on an acceptance corpus and record raw responses.

Fresh owner → upload every manifest file → list documents → ask every case in each mode with research traces.
The app is built exactly as backend/main.py builds it (pipeline, graph, extractor, Neo4j user store, API factory)
and served by uvicorn on a loopback port; only the model client differs by environment:

  local_live: generation and graph extraction by qwen2.5:14b on the RTX machine (SSH loopback 127.0.0.1:11435),
              deterministic local embedding and term-overlap reranking (the heldout configuration). No paid calls.

Usage: run.sh --corpus DIR --cases cases.json --out results.json
Needs NEO4J_URI and NEO4J_PASSWORD for a disposable Neo4j. Credentials are generated per run and never written.
"""

import argparse
from functools import partial
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import secrets
import socket
import subprocess
import sys
import threading
import time
from types import SimpleNamespace

CODE = Path(__file__).resolve().parents[2] / 'RAG/CODE'
sys.path.insert(0, str(CODE))

import httpx  # noqa: E402
import uvicorn  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from backend.api import create_app  # noqa: E402
from backend.api.settings import ApiSettings  # noqa: E402
from backend.main import FRONTEND_DIR  # noqa: E402
from backend.nim.client import ChatResult, NimTokenBudgetError, NimUnavailableError, RequestMetadata  # noqa: E402
from backend.users_neo4j import Neo4jUserStore  # noqa: E402
from graph.extraction import extract_document  # noqa: E402
from pipeline.service import PipelineSettings, RagPipeline  # noqa: E402
from retrieval.graph_store import Neo4jGraph  # noqa: E402
from retrieval.store import Neo4jStore  # noqa: E402

MODEL = 'qwen2.5:14b'
DIGEST = '7cdf5a0187d5c58cc5d369b255592f7841d1c4696d45a8c8a9489440385b22f6'
BASE = 'http://127.0.0.1:11435'
EMBED_MODEL = 'deterministic-token-hash-128-v1'
MODES = ('hybrid_rerank', 'graphrag')


def terms(text):
    return re.findall(r'\w+', text.casefold())


class LocalClient:
    """Same interface as backend.nim.client.NimClient for the calls the pipeline makes."""

    def __init__(self):
        self.http = httpx.Client(timeout=600)
        self.settings = SimpleNamespace(llm_model=MODEL, embedding_model=EMBED_MODEL)
        self.fail = False  # simulated provider outage for the provider-failure case
        self.calls = []
        self.last_metadata = None

    def embed(self, texts, input_type, model=None):
        vectors = []
        for value in texts:
            vec = [0.0] * 128
            for term in terms(value):
                d = sha256(term.encode()).digest()
                vec[int.from_bytes(d[:2], 'big') % 128] += 1 if d[2] & 1 else -1
            norm = math.sqrt(sum(x * x for x in vec)) or 1.0
            vectors.append([x / norm for x in vec])
        return vectors

    def rerank(self, query, passages, model=None):
        q = set(terms(query))
        return sorted(((i, float(len(q & set(terms(p))))) for i, p in enumerate(passages)), key=lambda r: (-r[1], r[0]))

    def _post(self, messages, max_tokens):
        if self.fail:
            raise NimUnavailableError('simulated provider outage', 503)
        start = time.monotonic()
        r = self.http.post(f'{BASE}/v1/chat/completions', json={'model': MODEL, 'messages': messages, 'temperature': 0,
                                                                 'max_tokens': max_tokens, 'stream': False})
        r.raise_for_status()
        data = r.json()
        choice = data['choices'][0]
        if choice.get('finish_reason') == 'length':
            raise NimTokenBudgetError('local model output truncated')
        usage = data.get('usage') or {}
        self.last_metadata = RequestMetadata(time.monotonic() - start, usage, r.status_code)
        return ChatResult(choice['message']['content'], usage, self.last_metadata,
                          choice.get('finish_reason'), 0)

    def chat(self, messages, model=None, temperature=0.0, max_tokens=1024, stream=False):
        self.calls.append(model)
        if stream:
            return self.chat_stream(messages, model, temperature, max_tokens)
        return self._post(messages, max_tokens)

    def chat_stream(self, messages, model=None, temperature=0.0, max_tokens=1024):
        self.calls.append(model)
        yield self._post(messages, max_tokens).text  # one delta: same text as chat(), streamed by the API as SSE

    def ocr(self, *_a, **_k):
        raise NimUnavailableError('OCR is not available in the local environment', 503)


def check_model():
    tags = httpx.get(f'{BASE}/api/tags', timeout=10).json()['models']
    if not any(m['name'] == MODEL and m['digest'] == DIGEST for m in tags):
        raise SystemExit('pinned local model not available on the tunnel')


def free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def sse(text):
    events = []
    for block in text.strip().split('\n\n'):
        lines = dict(line.split(': ', 1) for line in block.splitlines() if ': ' in line)
        if 'event' in lines:
            events.append([lines['event'], json.loads(lines.get('data', 'null'))])
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--corpus', required=True, type=Path)
    ap.add_argument('--cases', required=True, type=Path)
    ap.add_argument('--out', required=True, type=Path)
    ap.add_argument('--serve', type=Path, default=None,
                    help='after the run keep the app up on port 8765 and write the test login to this file (mode 600)')
    ap.add_argument('--top-k', type=int, default=None, help='query top_k (default: the API default)')
    args = ap.parse_args()
    check_model()
    manifest = json.loads((args.corpus / 'manifest.json').read_text())
    spec = json.loads(args.cases.read_text())

    client = LocalClient()
    run_id = secrets.token_hex(4)
    store = Neo4jStore(os.environ['NEO4J_URI'], os.environ.get('NEO4J_USER', 'neo4j'), os.environ['NEO4J_PASSWORD'],
                       EMBED_MODEL, 128)
    store.ensure_schema()
    graph = Neo4jGraph(store)
    graph.ensure_schema()
    users = Neo4jUserStore(store)
    users.ensure_schema()
    extractor = partial(extract_document, client=client, model=MODEL, max_tokens=4096)
    service = RagPipeline(store, client, PipelineSettings(), graph=graph, extractor=extractor)
    app = create_app(service, users, ApiSettings(allow_registration=True, rate_capacity=1000, rate_per_minute=1000))
    app.mount('/', StaticFiles(directory=FRONTEND_DIR, html=True), name='frontend')
    port = 8765 if args.serve else free_port()
    server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=port, log_level='warning'))
    threading.Thread(target=server.run, daemon=True).start()
    while not server.started:
        time.sleep(0.05)

    http = httpx.Client(base_url=f'http://127.0.0.1:{port}', timeout=900)
    username, password = f'accept-{run_id}', secrets.token_urlsafe(18)
    assert http.post('/api/auth/register', json={'username': username, 'password': password}).status_code == 201
    token = http.post('/api/auth/login', json={'username': username, 'password': password}).json()['access_token']
    auth = {'Authorization': f'Bearer {token}'}

    uploads = []
    for item in manifest:
        path = args.corpus / item['filename']
        r = http.post('/api/documents', headers=auth, files={'file': (item['filename'], path.read_bytes())})
        uploads.append({'filename': item['filename'], 'status_code': r.status_code, 'body': r.json()})
        print('upload', item['filename'], r.status_code, flush=True)
    documents = {d['doc_id']: d.get('filename') or d.get('title') for d in http.get('/api/documents', headers=auth).json()}
    # Map doc ids to the uploaded filename even when the listing shows a parsed title.
    for u in uploads:
        if u['status_code'] == 200 and isinstance(u['body'], dict) and u['body'].get('doc_id'):
            documents[u['body']['doc_id']] = u['filename']

    runs = []
    for case in spec['cases']:
        for mode in case.get('modes') or MODES:
            body = {'question': case['question'], 'mode': mode, 'research': True}
            if args.top_k:
                body['top_k'] = args.top_k
            client.fail = case.get('inject') == 'provider_failure'
            try:
                r = http.post('/api/query', headers=auth, json=body)
                events = None
                if client.fail:
                    events = sse(http.post('/api/query/stream', headers=auth, json=body).text)
            finally:
                client.fail = False
            runs.append({'case_id': case['id'], 'mode': mode, 'status_code': r.status_code, 'body': r.json(),
                         'stream_events': events})
            print('case', case['id'], mode, r.status_code, flush=True)

    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=CODE, capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--', '.'], cwd=CODE, capture_output=True, text=True).stdout)
    out = {'candidate': commit + ('+dirty' if dirty else ''), 'environment': 'local_live',
           'model': f'{MODEL}@{DIGEST[:12]} (RTX, loopback); embedding {EMBED_MODEL}; rerank term-overlap',
           'api': f'real HTTP via uvicorn 127.0.0.1:{port}', 'owner_run': run_id,
           'uploads': uploads, 'documents': documents, 'runs': runs}
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print('wrote', args.out, flush=True)
    if args.serve:
        args.serve.touch(mode=0o600)
        args.serve.write_text(json.dumps({'url': f'http://127.0.0.1:{port}/workspace/', 'username': username, 'password': password}))
        print('serving', f'http://127.0.0.1:{port}/workspace/', flush=True)
        while True:
            time.sleep(3600)
    server.should_exit = True


if __name__ == '__main__':
    main()
