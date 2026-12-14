"""Graph positive control through the real HTTP API (local live). Usage: run.sh OUT.json

One fresh owner, one upload of the frozen fixture, then the same question and settings in
hybrid_rerank, graphrag (expansion on) and graphrag with expansion off (graph_limit 0, same index).
Also records the Neo4j MENTIONS paths between A's and B's chunks. Pass/fail is judged by check_control.py.
"""

from dataclasses import replace
import json
from pathlib import Path
import sys
import threading
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'acceptance'))

import run_acceptance as ra  # noqa: E402  (LocalClient, pinned model, app wiring helpers)


def main():
    out = Path(sys.argv[1])
    case = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else HERE  # folder with fixture/ and expected.json
    exp = json.loads((case / 'expected.json').read_text())
    ra.check_model()
    import os, secrets, subprocess
    from functools import partial
    client = ra.LocalClient()
    store = ra.Neo4jStore(os.environ['NEO4J_URI'], os.environ.get('NEO4J_USER', 'neo4j'), os.environ['NEO4J_PASSWORD'],
                          ra.EMBED_MODEL, 128)
    store.ensure_schema()
    graph = ra.Neo4jGraph(store)
    graph.ensure_schema()
    users = ra.Neo4jUserStore(store)
    users.ensure_schema()
    service = ra.RagPipeline(store, client, ra.PipelineSettings(), graph=graph,
                             extractor=partial(ra.extract_document, client=client, model=ra.MODEL, max_tokens=4096))
    app = ra.create_app(service, users, ra.ApiSettings(allow_registration=True, rate_capacity=1000, rate_per_minute=1000))
    port = ra.free_port()
    server = ra.uvicorn.Server(ra.uvicorn.Config(app, host='127.0.0.1', port=port, log_level='warning'))
    threading.Thread(target=server.run, daemon=True).start()
    while not server.started:
        time.sleep(0.05)
    http = ra.httpx.Client(base_url=f'http://127.0.0.1:{port}', timeout=900)
    user, pw = f'control-{secrets.token_hex(4)}', secrets.token_urlsafe(18)
    assert http.post('/api/auth/register', json={'username': user, 'password': pw}).status_code == 201
    auth = {'Authorization': 'Bearer ' + http.post('/api/auth/login', json={'username': user, 'password': pw}).json()['access_token']}

    uploads, documents = [], {}
    for path in sorted((case / 'fixture').iterdir()):
        r = http.post('/api/documents', headers=auth, files={'file': (path.name, path.read_bytes())})
        uploads.append({'filename': path.name, 'status_code': r.status_code, 'body': r.json()})
        documents[r.json().get('doc_id')] = path.name
        print('upload', path.name, r.status_code, flush=True)

    body = {'question': exp['question'], **{k: exp['settings'][k] for k in ('top_k', 'candidates', 'research')}}
    runs = []
    for label, mode, graph_limit in [('hybrid_rerank', 'hybrid_rerank', None), ('graphrag_on', 'graphrag', None),
                                     ('graphrag_off', 'graphrag', 0)]:
        base = service.settings
        if graph_limit is not None:
            service.settings = replace(base, graph_limit=graph_limit)
        try:
            r = http.post('/api/query', headers=auth, json={**body, 'mode': mode})
        finally:
            service.settings = base
        runs.append({'run': label, 'mode': mode, 'graph_limit': graph_limit if graph_limit is not None else base.graph_limit,
                     'request': {**body, 'mode': mode}, 'status_code': r.status_code, 'body': r.json()})
        print('run', label, r.status_code, flush=True)

    by_file = {v: k for k, v in documents.items()}
    chunks = {f: [x['id'] for x in store._run(f"MATCH (c:{store.chunk} {{doc_id: $d}}) RETURN c.chunk_id AS id", d=by_file[f])]
              for f in ('a_trial.md', 'b_register.md') if f in by_file}
    paths = [] if 'b_register.md' not in by_file else [dict(x) for x in store._run(
        f"MATCH (a:{store.chunk} {{doc_id: $a}})-[:MENTIONS]->(e:{graph.entity_label})<-[:MENTIONS]-(b:{store.chunk} {{doc_id: $b}}) "
        f"RETURN a.chunk_id AS a_chunk, e.name AS entity, e.key AS entity_key, b.chunk_id AS b_chunk",
        a=by_file['a_trial.md'], b=by_file['b_register.md'])]
    paths = paths
    mentions = [dict(x) for x in store._run(
        f"MATCH (c:{store.chunk})-[:MENTIONS]->(e:{graph.entity_label}) WHERE c.doc_id IN $ids "
        f"RETURN c.doc_id AS doc_id, c.chunk_id AS chunk_id, collect(e.name) AS entities ORDER BY doc_id", ids=list(documents))]
    for m in mentions:
        m['file'] = documents[m['doc_id']]

    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=HERE, capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--', str(HERE.parents[1] / 'RAG/CODE')],
                                capture_output=True, text=True).stdout)
    out.write_text(json.dumps({
        'commit': commit, 'case': case.name, 'pipeline_code_dirty': dirty, 'environment': 'local_live',
        'model': f'{ra.MODEL}@{ra.DIGEST[:12]} (RTX, loopback); embedding {ra.EMBED_MODEL}; rerank term-overlap',
        'neo4j': 'disposable container, wiped before the run', 'api': f'real HTTP via uvicorn 127.0.0.1:{port}',
        'pipeline_settings': {k: getattr(service.settings, k) for k in ('rrf_k', 'rerank_depth', 'graph_seeds', 'graph_limit', 'graph_slots')},
        'uploads': uploads, 'documents': documents, 'chunks': chunks, 'neo4j_bridge_paths': paths,
        'neo4j_mentions': mentions, 'runs': runs}, indent=1, ensure_ascii=False))
    print('wrote', out, flush=True)
    server.should_exit = True


if __name__ == '__main__':
    main()
