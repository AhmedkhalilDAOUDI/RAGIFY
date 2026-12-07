"""Isolated product-path RAG/GraphRAG comparison on frozen fictional data.

Requires a labelled disposable Neo4j container and the pinned SSH-only RTX route.
Never starts, stops, or alters an existing service.
"""
from collections import Counter
from functools import partial
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from statistics import mean, median
from types import SimpleNamespace

import httpx

HERE = Path(__file__).resolve().parent
CODE = HERE.parents[1] / 'RAG/CODE'
PATCH = HERE.parents[1] / 'citation_candidate.patch'
sys.path.insert(0, str(CODE))
from backend.nim.client import ChatResult, NimTokenBudgetError, RequestMetadata
from generation.generate import GenerationSettings
from graph.extraction import extract_document
from pipeline.contracts import QuerySettings
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.graph_store import Neo4jGraph
from retrieval.indexing import IndexingSettings
from retrieval.store import Neo4jStore

HELDOUT = Path('/private/tmp/ragify-rag-graph-compare/EXPERIMENTS/synthetic_multihop_heldout_v1')
FIXTURE = HELDOUT / 'fixture.json'
RUBRIC = HELDOUT / 'RUBRIC.md'
FREEZE = HELDOUT / 'FREEZE.json'
LOCK = HERE / 'RUN_LOCK.json'
OUT = HERE / 'results'
MODEL = 'qwen2.5:14b'
DIGEST = '7cdf5a0187d5c58cc5d369b255592f7841d1c4696d45a8c8a9489440385b22f6'
PORT = 17688
BOLT = f'bolt://127.0.0.1:{PORT}'
CHAT = 'http://127.0.0.1:11435/v1/chat/completions'
TAGS = 'http://127.0.0.1:11435/api/tags'
OWNER = 'synthetic-graph-heldout-v1'
PREFIX = 'GraphHeldoutV1'
EMBED_MODEL = 'deterministic-token-hash-128-v1'
ARMS = ('hybrid_rerank', 'graphrag')
def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def product_hashes():
    return {str(path.relative_to(CODE)): sha(path) for path in sorted(CODE.rglob('*.py'))}


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def atomic(path, data):
    path.parent.mkdir(mode=0o700, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=path.name+'.', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(canonical(data) + b'\n')
            stream.flush(); os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        Path(temp).unlink(missing_ok=True)


def fixture():
    frozen = json.loads(FREEZE.read_text())
    if sha(FIXTURE) != frozen['fixture_sha256'] or sha(RUBRIC) != frozen['rubric_sha256'] or \
       sha(HELDOUT/'author_suite.py') != frozen['author_sha256'] or \
       sha(HELDOUT/'validate_suite.py') != frozen['validator_sha256']:
        raise ValueError('Frozen fixture or rubric changed')
    data = json.loads(FIXTURE.read_text())
    docs = {x['id']: x for x in data['documents']}
    if len(docs) != 80 or len(data['cases']) != 48 or len({x['id'] for x in data['cases']}) != 48:
        raise ValueError('Frozen population changed')
    if Counter(x['kind'] for x in data['cases']) != {
        'answerable_multihop': 30, 'answerable_single': 8, 'unsupported': 10}:
        raise ValueError('Frozen split changed')
    for case in data['cases']:
        if case['kind'] == 'answerable_multihop':
            if len(case['gold_docs']) != 2 or any(x not in docs for x in case['gold_docs']):
                raise ValueError('Invalid gold source IDs')
            first, second = (docs[x]['text'] for x in case['gold_docs'])
            if case['bridge'] not in first or case['bridge'] not in second or \
               case['answer'] in first or case['answer'] not in second:
                raise ValueError('Case is not a two-document bridge')
        elif case['kind'] == 'answerable_single':
            if len(case['gold_docs']) != 1 or case['answer'] not in docs[case['gold_docs'][0]]['text']:
                raise ValueError('Single-source control lacks its reference')
        elif case['answer'] is not None or case['gold_docs']:
            raise ValueError('Unsupported case has an answer key')
    return data


def lock_spec(data):
    return {'fixture_sha256': sha(FIXTURE), 'rubric_sha256': sha(RUBRIC),
            'freeze_sha256': sha(FREEZE), 'runner_sha256': sha(__file__),
            'review_builder_sha256': sha(HERE/'build_blind_review.py'),
            'review_tally_sha256': sha(HERE/'tally_review.py'),
            'candidate_patch_sha256': sha(PATCH),
            'product_sha256': product_hashes(),
            'model': MODEL, 'model_digest': DIGEST, 'endpoint': CHAT,
            'graph_uri': BOLT, 'owner': OWNER, 'prefix': PREFIX,
            'embedding_model': EMBED_MODEL, 'embedding_dims': 128,
            'query': {'top_k': 2, 'candidates': 4, 'context_token_budget': 2048,
                      'max_tokens': 768, 'retry_max_tokens': 1024, 'temperature': 0,
                      'arms': list(ARMS)},
            'case_ids': [x['id'] for x in data['cases']]}


def prepare():
    data = fixture()
    if LOCK.exists():
        raise FileExistsError('Comparison already locked')
    atomic(LOCK, lock_spec(data))
    print({'locked_documents': 80, 'multihop': 30, 'single_source': 8, 'unsupported': 10,
           'lock_sha256': sha(LOCK)})


def validate_lock():
    data = fixture()
    if not LOCK.exists():
        raise ValueError('Run lock missing')
    lock = json.loads(LOCK.read_text())
    if lock != lock_spec(data):
        raise ValueError('Locked input, code or runtime changed')
    return data, lock


def verify_disposable_container():
    name = os.environ.get('RAGIFY_COMPARE_CONTAINER')
    if name != 'ragify-graph-heldout-v1':
        raise RuntimeError('Dedicated disposable container not specified')
    result = subprocess.run(['docker', 'inspect', name], capture_output=True, text=True, check=True)
    containers = json.loads(result.stdout)
    if len(containers) != 1:
        raise RuntimeError('Dedicated container identity ambiguous')
    item = containers[0]
    ports = item['HostConfig']['PortBindings'].get('7687/tcp') or []
    if not item['State']['Running'] or item['Config']['Labels'].get('ragify.compare') != 'synthetic-multihop-heldout-v1' or \
       ports != [{'HostIp': '127.0.0.1', 'HostPort': str(PORT)}]:
        raise RuntimeError('Neo4j target is not the labelled loopback disposable container')
    if os.environ.get('RAGIFY_COMPARE_NEO4J_URI') != BOLT or \
       not os.environ.get('RAGIFY_COMPARE_NEO4J_PASSWORD'):
        raise RuntimeError('Dedicated graph connection is not configured')
    return item['Id'], item['Config']['Image']


def verify_rtx(client):
    result = subprocess.run(['/usr/sbin/lsof', '-nP', '-tiTCP:11435', '-sTCP:LISTEN'],
                            capture_output=True, text=True, check=True)
    if not result.stdout.split():
        raise RuntimeError('RTX loopback tunnel is not listening')
    pinned = ('ssh', '127.0.0.1:11435:127.0.0.1:11435', 'StrictHostKeyChecking=yes',
              'ragify_rtx_known_hosts', 'ragify_rtx_tunnel', 'BatchMode=yes', 'IdentitiesOnly=yes')
    for pid in result.stdout.split():
        command = subprocess.run(['/bin/ps', '-ww', '-p', pid, '-o', 'command='],
                                 capture_output=True, text=True, check=True).stdout
        if all(token in command for token in pinned):
            break
    else:
        raise RuntimeError('Local port is not the pinned restricted SSH tunnel')
    response = client.get(TAGS)
    response.raise_for_status()
    models = [x for x in response.json().get('models', []) if x.get('name') == MODEL]
    if len(models) != 1 or models[0].get('digest') != DIGEST:
        raise RuntimeError('RTX Qwen model digest differs from lock')


def terms(text):
    return re.findall(r'\w+', text.casefold())


class LocalControlledClient:
    def __init__(self, http):
        self.http = http
        self.settings = SimpleNamespace(llm_model=MODEL, embedding_model=EMBED_MODEL)

    def embed(self, texts, input_type, model=None):
        if input_type not in {'query', 'passage'} or model not in (None, EMBED_MODEL):
            raise ValueError('Embedding configuration changed')
        vectors = []
        for value in texts:
            vec = [0.0] * 128
            for term in terms(value):
                digest = sha256(term.encode()).digest()
                vec[int.from_bytes(digest[:2], 'big') % 128] += 1 if digest[2] & 1 else -1
            norm = math.sqrt(sum(x*x for x in vec)) or 1.0
            vectors.append([x / norm for x in vec])
        return vectors

    def rerank(self, query, passages, model=None):
        q = set(terms(query))
        ranked = [(i, float(len(q & set(terms(p))))) for i, p in enumerate(passages)]
        return sorted(ranked, key=lambda row: (-row[1], row[0]))

    def chat(self, messages, model=None, temperature=0.0, max_tokens=1024, stream=False):
        if model != MODEL or temperature != 0 or stream or not 0 < max_tokens <= 8192:
            raise ValueError('Chat model or settings changed')
        start = time.monotonic()
        response = self.http.post(CHAT, json={'model': MODEL, 'messages': messages,
                                              'temperature': 0, 'max_tokens': max_tokens,
                                              'stream': False})
        response.raise_for_status()
        data = response.json()
        choice = data['choices'][0]
        if choice.get('finish_reason') == 'length':
            raise NimTokenBudgetError('Local model output truncated')
        text = choice['message']['content']
        if not isinstance(text, str):
            raise ValueError('Invalid local model output')
        usage = data.get('usage') or {}
        return ChatResult(text, usage, RequestMetadata(time.monotonic()-start, usage,
                          response.status_code), choice.get('finish_reason'), 0)

    def ocr(self, *_args, **_kwargs):
        raise RuntimeError('Markdown fixture must not invoke OCR')


def shape(result):
    if result.answer.failure or not result.answer.text.strip():
        return 'technical'
    text = result.answer.text.lstrip()
    marker = re.search(r'(?<!\w)INSUFFICIENT_EVIDENCE(?!\w)', text, re.I)
    return 'refusal' if marker and marker.start() == 0 else 'mixed' if marker else 'reply'


def score_case(case, record):
    if record['error']:
        return {'top2_full_gold': False, 'shown_full_gold': False, 'abstention': False}
    if case['kind'] == 'unsupported':
        return {'top2_full_gold': None, 'shown_full_gold': None,
                'abstention': record['shape'] == 'refusal'}
    gold = set(case['gold_docs'])
    retrieved = set(record['retrieved_docs'])
    return {'top2_full_gold': gold <= retrieved,
            'shown_full_gold': gold <= set(record['shown_docs']),
            'abstention': record['shape'] == 'refusal'}


def run():
    data, lock = validate_lock()
    container_id, image = verify_disposable_container()
    with httpx.Client(timeout=180, trust_env=False, follow_redirects=False) as http:
        verify_rtx(http)
        adapter = LocalControlledClient(http)
        with Neo4jStore(BOLT, os.environ.get('RAGIFY_COMPARE_NEO4J_USER', 'neo4j'),
                        os.environ['RAGIFY_COMPARE_NEO4J_PASSWORD'], EMBED_MODEL, 128,
                        prefix=PREFIX) as store:
            existing = store._run('MATCH (n) RETURN count(n) AS n')
            if not existing or existing[0]['n'] != 0:
                raise RuntimeError('Disposable graph database is not empty')
            store.ensure_schema()
            graph = Neo4jGraph(store)
            graph.ensure_schema()
            pipeline = RagPipeline(store, adapter, PipelineSettings(
                indexing=IndexingSettings(strategy='structure', chunk_size=1200, chunk_overlap=150),
                generation=GenerationSettings(context_token_budget=2048, max_tokens=768,
                                              retry_max_tokens=1024, model=MODEL)),
                graph=graph, extractor=partial(extract_document, client=adapter, model=MODEL,
                                                max_tokens=4096))
            doc_map = {}
            index_time = time.monotonic()
            graph_extraction_seconds = 0.0
            for doc in data['documents']:
                report = pipeline.index(OWNER, doc['text'].encode(), doc['id']+'.md')
                if report.warnings or graph.status(OWNER, report.doc_id) != 'done':
                    raise RuntimeError('Graph extraction did not complete for every document')
                doc_map[report.doc_id] = doc['id']
                graph_extraction_seconds += report.timings_s.get('graph', 0.0)
            index_seconds = time.monotonic() - index_time
            stats = graph.stats(OWNER)
            attributed = store._run(
                f'MATCH ()-[r:RELATED {{owner: $o}}]->() '
                f'MATCH (c:{store.chunk} {{owner: $o, chunk_id: r.chunk_id}}) '
                f'WHERE r.evidence IS NOT NULL AND r.evidence <> "" '
                f'RETURN count(r) AS n', o=OWNER)[0]['n']
            if stats['entities'] <= 0 or stats['relations'] <= 0 or attributed <= 0:
                raise RuntimeError('No persisted, chunk-attributed graph edges')
            OUT.mkdir(mode=0o700, exist_ok=True)
            atomic(OUT/'runtime.json', {'container_id': container_id, 'image': image,
                                        'model_digest': DIGEST, 'lock_sha256': sha(LOCK),
                                        'graph_stats': stats, 'attributed_edges': attributed,
                                        'index_seconds': round(index_seconds, 3),
                                        'graph_extraction_seconds': round(graph_extraction_seconds, 3)})
            records = []
            for index, case in enumerate(data['cases']):
                order = ARMS if index % 2 == 0 else ARMS[::-1]
                for arm in order:
                    dest = OUT / f"{case['id']}.{arm}.json"
                    if dest.exists():
                        raise RuntimeError('This comparison run already has a checkpoint')
                    start = time.monotonic()
                    try:
                        result = pipeline.query(OWNER, case['question'], QuerySettings(
                            mode=arm, top_k=2, candidates=4, research=True))
                        by_chunk = {x.chunk_id: doc_map[x.doc_id] for x in result.retrieved}
                        record = {'id': case['id'], 'kind': case['kind'], 'arm': arm,
                                  'lock_sha256': sha(LOCK),
                                  'answer': result.answer.text, 'shape': shape(result),
                                  'failure': result.answer.failure, 'error': None,
                                  'retrieved_docs': [doc_map[x.doc_id] for x in result.retrieved],
                                  'retrieved_chunk_ids': [x.chunk_id for x in result.retrieved],
                                  'shown_docs': [doc_map[s.candidate.doc_id] for s in result.answer.sources],
                                  'shown_sources': [{'number': s.number,
                                                     'doc': doc_map[s.candidate.doc_id],
                                                     'chunk_id': s.candidate.chunk_id}
                                                    for s in result.answer.sources],
                                  'context_dropped': [x.reason for x in result.answer.dropped],
                                  'cited_docs': [by_chunk[x] for x in result.answer.citations.chunk_ids
                                                 if x in by_chunk],
                                  'invalid_citation_ids': result.answer.citations.invalid_numbers,
                                  'citation_coverage': result.answer.citations.coverage,
                                  'citation_retry': bool(result.answer.usage.get('citation_retry')),
                                  'citation_retry_error': result.answer.usage.get('citation_retry_error'),
                                  'usage': result.answer.usage,
                                  'graph_trace': [{'chunk_id': cid, 'score': score, 'path': why}
                                                  for cid, score, why in result.trace.get('graph', [])],
                                  'graph_selected_docs': [doc_map[x.doc_id] for x in result.retrieved
                                                          if 'graph' in x.scores],
                                  'graph_trace_count': len(result.trace.get('graph', [])),
                                  'graph_selected_count': sum('graph' in x.scores for x in result.retrieved),
                                  'timings_s': result.timings_s,
                                  'wall_seconds': round(time.monotonic()-start, 3)}
                    except Exception as exc:
                        record = {'id': case['id'], 'kind': case['kind'], 'arm': arm,
                                  'lock_sha256': sha(LOCK),
                                  'answer': '', 'shape': 'technical', 'failure': type(exc).__name__,
                                  'error': type(exc).__name__, 'retrieved_docs': [],
                                  'retrieved_chunk_ids': [], 'shown_docs': [], 'shown_sources': [],
                                  'context_dropped': [], 'cited_docs': [], 'invalid_citation_ids': [],
                                  'citation_coverage': 0, 'citation_retry': False,
                                  'citation_retry_error': None, 'usage': {}, 'graph_trace_count': 0,
                                  'graph_selected_count': 0, 'graph_trace': [],
                                  'graph_selected_docs': [], 'timings_s': {},
                                  'wall_seconds': round(time.monotonic()-start, 3)}
                    atomic(dest, record)
                    records.append((case, record))
            graph_records = [r for _, r in records if r['arm'] == 'graphrag']
            by_case = {(c['id'], r['arm']): r for c, r in records}
            novel_graph_cases = sum(bool(set(by_case[(case['id'], 'graphrag')]['retrieved_docs']) -
                                         set(by_case[(case['id'], 'hybrid_rerank')]['retrieved_docs'])) and
                                    by_case[(case['id'], 'graphrag')]['graph_trace_count'] > 0 and
                                    by_case[(case['id'], 'graphrag')]['graph_selected_count'] > 0
                                    for case in data['cases'])
            if not any(r['graph_trace_count'] and r['graph_selected_count'] for r in graph_records):
                raise RuntimeError('Graph traversal supplied no selected evidence')
            scores = {(c['id'], r['arm']): score_case(c, r) for c, r in records}
            def percentile(values):
                return sorted(values)[math.ceil(.95 * len(values)) - 1]

            aggregate = {'lock_sha256': sha(LOCK), 'population': {
                            'answerable_multihop': 30, 'answerable_single': 8, 'unsupported': 10},
                         'graph': {'entities': stats['entities'], 'relations': stats['relations'],
                                   'attributed_edges': attributed,
                                   'traversal_cases': sum(r['graph_trace_count'] > 0 for r in graph_records),
                                   'graph_selected_cases': sum(r['graph_selected_count'] > 0 for r in graph_records),
                                   'novel_selected_cases': novel_graph_cases,
                                   'index_seconds': round(index_seconds, 3),
                                   'graph_extraction_seconds': round(graph_extraction_seconds, 3)},
                         'arms': {arm: {
                             'by_kind': {kind: {
                                 'selected_all_required': None if kind == 'unsupported' else sum(
                                     scores[(c['id'], arm)]['top2_full_gold'] is True
                                     for c in data['cases'] if c['kind'] == kind),
                                 'shown_all_required': None if kind == 'unsupported' else sum(
                                     scores[(c['id'], arm)]['shown_full_gold'] is True
                                     for c in data['cases'] if c['kind'] == kind),
                                 'prefix_refusal_shapes': sum(scores[(c['id'], arm)]['abstention'] is True
                                     for c in data['cases'] if c['kind'] == kind),
                                 'reply_shapes': sum(by_case[(c['id'], arm)]['shape'] == 'reply'
                                     for c in data['cases'] if c['kind'] == kind),
                                 'mixed_shapes': sum(by_case[(c['id'], arm)]['shape'] == 'mixed'
                                     for c in data['cases'] if c['kind'] == kind),
                             } for kind in ('answerable_multihop', 'answerable_single', 'unsupported')},
                             'technical_errors': sum(r['shape'] == 'technical' for c, r in records if r['arm'] == arm),
                             'citation_retry_count': sum(r['citation_retry'] for c, r in records if r['arm'] == arm),
                             'citation_retry_errors': sum(bool(r['citation_retry_error']) for c, r in records
                                                          if r['arm'] == arm),
                             'median_query_seconds': round(median(r['wall_seconds'] for c, r in records
                                                                  if r['arm'] == arm), 3),
                             'p95_query_seconds': round(percentile([r['wall_seconds'] for c, r in records
                                                                     if r['arm'] == arm]), 3),
                             'mean_retrieval_seconds': round(mean(r['timings_s'].get('retrieval_total', 0)
                                                                  for c, r in records if r['arm'] == arm), 3),
                             'mean_graph_expansion_seconds': round(mean(r['timings_s'].get('graph', 0)
                                                                        for c, r in records if r['arm'] == arm), 3),
                             'mean_generation_seconds': round(mean(r['timings_s'].get('generation', 0)
                                                                   for c, r in records if r['arm'] == arm), 3),
                         } for arm in ARMS},
                         'semantic_accuracy_reviewed': False,
                         'configuration': 'held-out fictional corpus, same isolated citation candidate in both product modes, deterministic local embedding/rerank, RTX Qwen generation/extraction'}
            atomic(OUT/'aggregate.json', aggregate)
            print({'graph_entities': stats['entities'], 'graph_relations': stats['relations'],
                   'attributed_edges': attributed, 'cases': 48, 'arms': aggregate['arms'],
                   'semantic_accuracy_reviewed': False})


if __name__ == '__main__':
    try:
        if sys.argv[1:] == ['prepare']:
            prepare()
        elif sys.argv[1:] == ['run']:
            run()
        elif sys.argv[1:] == ['check']:
            fixture(); print({'frozen_fixture': True, 'documents': 80, 'multihop': 30,
                              'single_source': 8, 'unsupported': 10})
        else:
            raise ValueError('Expected check, prepare or run')
    except BaseException as exc:
        print({'status': 'error', 'type': type(exc).__name__})
        raise SystemExit(2)
