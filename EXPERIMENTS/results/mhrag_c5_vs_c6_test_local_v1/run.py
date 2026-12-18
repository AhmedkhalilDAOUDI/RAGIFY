"""MultiHop-RAG C5 (hybrid_rerank) vs C6 (graphrag) with local models only; no NVIDIA or DeepSeek calls.

The product's RagPipeline runs unchanged (RAG/CODE: fusion, rerank pool, graph expansion with 1/ln(2+df) hub damping,
min(graph_slots, k // 2) reserved graph slots). Two components are swapped for local, read-only stand-ins:
- dense: all-minilm:22m (Ollama on the RTX) over the 7,485 EvalDs chunk texts, exact cosine on the Mac. The EvalDs
  chunk vectors (nvidia/nemotron-3.5-embed-1b, 2048-d) are not used, since a query vector would need a NIM call.
- rerank: hf.co/QuantFactory/Qwen3-Reranker-0.6B-GGUF:Q8_0 (Ollama on the RTX), score P(yes) / (P(yes) + P(no)), the
  same scorer as agenteval_retrievers_dev_v1. This is NOT the production reranker (nvidia/nemotron-3.5-rerank-1b).
The knowledge graph is the finished 2026-12-15 EvalDs graph in Neo4j (DeepSeek extraction, 609/609 documents done),
read only. Hybrid (C4) is also recorded per query: it is the fused list the graph seeds come from.
Scores of one (question, chunk) pair are computed once and reused by C5 and C6 (identical inputs, temperature 0).

Usage (from the repository root, with NEO4J_* in the environment):
  RAG/CODE/.venv/bin/python EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/run.py --split dev --limit 20 --out <dir>
  RAG/CODE/.venv/bin/python EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/run.py --split test --out <dir>
Resumable: (qid, mode) rows already in <dir>/raw.jsonl without an error are skipped.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse, hashlib, json, math, os, subprocess, sys, time

repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'RAG/CODE'))
import httpx
from evaluation.build_index import EVAL_OWNER, _source_digest  # RAG/CODE source hash (covers uncommitted files)
from evaluation.multihop_rag import FILES, load, split
from pipeline.contracts import QuerySettings
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.graph_store import Neo4jGraph
from retrieval.store import DenseHit, Neo4jStore

OLLAMA = 'http://127.0.0.1:11435'  # RTX through the SSH tunnel; no model files on the Mac
EMB = 'all-minilm:22m'
RER = 'hf.co/QuantFactory/Qwen3-Reranker-0.6B-GGUF:Q8_0'
RTPL = ('<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the Instruct provided. '
        'Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n<Instruct>: Given a web search query, '
        'retrieve relevant passages that answer the query\n<Query>: {q}\n<Document>: {d}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n')
PREFIX, TOP_K, CANDIDATES, MODES = 'EvalDs', 8, 40, ('hybrid', 'hybrid_rerank', 'graphrag')
EMB_CACHE = repo / 'EXPERIMENTS/data/multihop-rag-derived/evalds_minilm_embeddings.json'
http = httpx.Client(timeout=600)


def unit(v):
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def ollama_embed(texts, bs=64):
    out = []
    for i in range(0, len(texts), bs):
        r = http.post(f'{OLLAMA}/api/embed', json={'model': EMB, 'input': texts[i:i + bs], 'truncate': True})
        r.raise_for_status()
        out += r.json()['embeddings']
    return [unit(v) for v in out]


class LocalStore:
    """Neo4jStore for chunk texts and hydration (read only); dense search over local all-minilm vectors."""

    def __init__(self, real: Neo4jStore):
        self.real = real
        rows = sorted(real.chunk_texts(EVAL_OWNER))
        texts = {cid: t for cid, t in rows}
        cache = json.loads(EMB_CACHE.read_text()) if EMB_CACHE.exists() else {}
        key = lambda t: hashlib.sha256(t.encode()).hexdigest()
        todo = sorted({key(t): t for t in texts.values() if key(t) not in cache}.items())
        if todo:
            for (h, _), v in zip(todo, ollama_embed([t for _, t in todo])):
                cache[h] = v
            EMB_CACHE.write_text(json.dumps(cache))
        self.ids = [cid for cid, _ in rows]
        self.vecs = [cache[key(texts[cid])] for cid in self.ids]
        self._hits = {}

    def chunk_texts(self, owner):
        return self.real.chunk_texts(owner)

    def get_chunks(self, owner, chunk_ids):
        miss = [c for c in chunk_ids if c not in self._hits]
        for h in self.real.get_chunks(owner, miss) if miss else []:
            self._hits[h.chunk_id] = h
        return [self._hits[c] for c in chunk_ids if c in self._hits]

    def dense_search(self, owner, qv, k):
        sc = sorted(((sum(a * b for a, b in zip(qv, v)), cid) for cid, v in zip(self.ids, self.vecs)), key=lambda x: (-x[0], x[1]))[:k]
        hits = self.get_chunks(owner, [cid for _, cid in sc])
        by = {h.chunk_id: h for h in hits}
        return [DenseHit(**{**by[cid].__dict__, 'score': s}) for s, cid in sc if cid in by]


class LocalNim:
    """embed and rerank, the only NimClient methods retrieve() uses."""

    def __init__(self):
        self._q, self._r = {}, {}
        self.pool = ThreadPoolExecutor(4)

    def embed(self, texts, kind):
        miss = [t for t in texts if t not in self._q]
        for t, v in zip(miss, ollama_embed(miss) if miss else []):
            self._q[t] = v
        return [self._q[t] for t in texts]

    def _score(self, q, d):
        k = (q, hashlib.sha256(d.encode()).hexdigest())
        if k not in self._r:
            r = http.post(f'{OLLAMA}/api/generate', json={'model': RER, 'prompt': RTPL.format(q=q, d=d), 'raw': True, 'stream': False,
                          'logprobs': True, 'top_logprobs': 20, 'options': {'num_predict': 1, 'temperature': 0, 'num_ctx': 4096}})
            r.raise_for_status()
            y = n = 0.0
            for x in r.json()['logprobs'][0]['top_logprobs']:  # case variants summed; outside the top 20 counts as 0
                w = x['token'].strip().lower()
                y += math.exp(x['logprob']) if w == 'yes' else 0.0
                n += math.exp(x['logprob']) if w == 'no' else 0.0
            if y + n == 0:
                raise ValueError('reranker returned neither yes nor no in its top 20 tokens')
            self._r[k] = y / (y + n)
        return self._r[k]

    def rerank(self, query, passages, model=None):
        scores = list(self.pool.map(lambda p: self._score(query, p), passages))
        return sorted(enumerate(scores), key=lambda p: p[1], reverse=True)  # same order rule as NimClient.rerank


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--split', choices=('dev', 'test'), required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--limit', type=int)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    _, queries = load(repo / 'EXPERIMENTS/data/multihop-rag')
    qs = [q for q in split(queries)[a.split] if q.evidence_urls]
    qs = qs[: a.limit] if a.limit else qs
    real = Neo4jStore(os.environ.get('NEO4J_URI', 'bolt://localhost:7687'), os.environ.get('NEO4J_USER', 'neo4j'),
                      os.environ['NEO4J_PASSWORD'], 'nvidia/nemotron-3.5-embed-1b', 2048, prefix=PREFIX)
    graph = Neo4jGraph(real)
    stats = graph.stats(EVAL_OWNER)
    store, nim = LocalStore(real), LocalNim()
    pipe = RagPipeline(store, nim, PipelineSettings(), graph=graph)
    tags = {m['name']: m.get('digest') for m in http.get(f'{OLLAMA}/api/tags').json()['models']}
    cfg = dict(split=a.split, queries=len(qs), modes=MODES, top_k=TOP_K, candidates=CANDIDATES, owner=EVAL_OWNER,
               neo4j=dict(database='neo4j', label_prefix=PREFIX, graph=stats, chunks=len(store.ids)),
               models=dict(embedding=EMB, embedding_digest=tags.get(EMB), reranking=RER, reranking_digest=tags.get(RER),
                           reranking_score='P(yes) / (P(yes) + P(no)), first answer token, top 20 logprobs',
                           graph_extraction='deepseek-chat (2026-12-15, existing graph, no new calls)',
                           note='local stand-ins; not the production NIM embedding or reranker'),
               pipeline=json.loads(json.dumps(PipelineSettings().__dict__, default=lambda o: o.__dict__)),
               source_digest=_source_digest(),
               commit=subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=repo).stdout.strip(),
               dataset=dict(name='MultiHop-RAG', revision='71ac0d0bd1f951d2d6b70311f7d2ae404e1ffa82', sha256=FILES, split_seed=20261202),
               started=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
    cpath = out / 'config.json'
    if cpath.exists():
        old = json.loads(cpath.read_text())
        diff = [k for k in ('split', 'modes', 'top_k', 'candidates', 'models', 'pipeline', 'dataset') if old.get(k) != json.loads(json.dumps(cfg, default=str)).get(k)]
        if diff:
            raise SystemExit(f'{out} holds a run with a different configuration ({diff}); use a new --out')
    else:
        cpath.write_text(json.dumps(cfg, indent=1, default=str) + '\n')
    raw = out / 'raw.jsonl'
    # Resume whole questions only: the rerank cache is in memory, so C5 and C6 of one question must share one process.
    # A question counts as done when the last row of each of its modes succeeded; otherwise all its modes rerun and
    # the aggregation keeps the last row per (qid, mode).
    last = {}
    for r in map(json.loads, raw.read_text().splitlines()) if raw.exists() else []:
        last[(r['qid'], r['mode'])] = r
    done = {q.qid for q in qs if all((q.qid, m) in last and 'error' not in last[(q.qid, m)] for m in MODES)}
    errors = streak = 0
    with raw.open('a') as f:
        for i, q in enumerate(qs, 1):
            if q.qid in done:
                continue
            for mode in MODES:
                t = time.monotonic(); rec = dict(qid=q.qid, type=q.type, mode=mode)
                try:
                    got, trace, timings = pipe.retrieve(EVAL_OWNER, q.question, QuerySettings(mode, TOP_K, CANDIDATES))
                    rec.update(ranked=[[r.chunk_id, r.doc_id, r.scores] for r in got], timings_s=timings, graph=trace.get('graph'))
                    if len(got) != TOP_K:
                        raise ValueError(f'{len(got)} of {TOP_K} results')
                except Exception as exc:  # recorded as a technical failure, never dropped
                    errors += 1
                    rec.update(error=type(exc).__name__, detail=str(exc)[:300])
                rec['wall_s'] = round(time.monotonic() - t, 3)
                f.write(json.dumps(rec, default=str) + '\n'); f.flush()
                streak = streak + 1 if 'error' in rec else 0
                if streak >= 5:  # a dropped tunnel fails everything at once: stop instead of writing thousands of errors
                    real.close()
                    raise SystemExit(f'stopped after 5 consecutive technical failures (last: {rec["error"]}); fix and rerun to resume')
            if i % 25 == 0 or i == len(qs):
                print(f'[{i}/{len(qs)}] technical failures so far: {errors}, rerank pairs scored: {len(nim._r)}', flush=True)
    real.close()
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
