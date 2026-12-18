"""C2 (dense), C3 (sparse, BM25) and C4 (hybrid RRF) on MultiHop-RAG with the exact local setup of the C5/C6 run.

Reuses ../mhrag_c5_vs_c6_test_local_v1/run.py (LocalStore: all-minilm:22m chunk vectors from the same cache, exact
cosine) and gen.py (LocalChatNim: Qwen 3.5 9B Uncensored Q8_0, temperature 0, thinking off, num_ctx 8192) unchanged.
The product's RagPipeline and PipelineSettings run unchanged (BM25 k1 1.2 b 0.75, RRF k 60, top 8, 40 candidates,
prompt grounded-v2-citations, context budget, citation parsing, correction retry). No reranker or graph is used.
Stages (repository root, NEO4J_PASSWORD exported):
  --stage retrieval   all 2,105 answerable test questions x 3 modes -> retrieval/raw.jsonl
  --stage gen         the 400 test_gen questions x 3 modes          -> test_gen/raw.jsonl
Both resumable; both refuse to run unless the Ollama digests equal the C5/C6 run's.
"""
from pathlib import Path
import argparse, json, os, subprocess, sys, time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'mhrag_c5_vs_c6_test_local_v1'))
import run as R  # also puts RAG/CODE on sys.path
import gen as G
from evaluation.build_index import EVAL_OWNER, _source_digest
from evaluation.multihop_rag import FILES, load, split
from evaluation.run import generation_record
from pipeline.contracts import QuerySettings
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.store import Neo4jStore

MODES = ('dense', 'sparse', 'hybrid')  # C2, C3, C4
REF = json.loads((HERE.parent / 'mhrag_c5_vs_c6_test_local_v1/test_gen/config.json').read_text())['models']


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--stage', choices=('retrieval', 'gen'), required=True)
    ap.add_argument('--limit', type=int); ap.add_argument('--out', default=str(HERE))
    a = ap.parse_args()
    tags = {m['name']: m.get('digest') for m in R.http.get(f'{R.OLLAMA}/api/tags').json()['models']}
    for name, key in ((G.LLM, 'generation_digest'), (R.EMB, 'embedding_digest')):
        if tags.get(name) != REF[key]:
            raise SystemExit(f'{name} digest {tags.get(name)} differs from the C5/C6 run ({REF[key]}); stopping')
    _, queries = load(R.repo / 'EXPERIMENTS/data/multihop-rag')
    sp = split(queries)
    qs = [q for q in sp['test'] if q.evidence_urls] if a.stage == 'retrieval' else sp['test_gen']
    qs = qs[: a.limit] if a.limit else qs
    real = Neo4jStore(os.environ.get('NEO4J_URI', 'bolt://localhost:7687'), os.environ.get('NEO4J_USER', 'neo4j'),
                      os.environ['NEO4J_PASSWORD'], 'nvidia/nemotron-3.5-embed-1b', 2048, prefix=R.PREFIX)
    store = R.LocalStore(real)
    pipe = RagPipeline(store, G.LocalChatNim(), PipelineSettings())  # no graph: C2-C4 never expand
    out = Path(a.out) / ('retrieval' if a.stage == 'retrieval' else 'test_gen'); out.mkdir(parents=True, exist_ok=True)
    cfg = dict(stage=a.stage, split='test' if a.stage == 'retrieval' else 'test_gen', queries=len(qs), modes=MODES,
               top_k=R.TOP_K, candidates=R.CANDIDATES, owner=EVAL_OWNER, chunks=len(store.ids),
               models=dict(generation=G.LLM, generation_digest=tags[G.LLM], temperature=0, think=False, num_ctx=8192,
                           embedding=R.EMB, embedding_digest=tags[R.EMB], reranking=None, graph=None),
               pipeline=json.loads(json.dumps(PipelineSettings().__dict__, default=lambda o: o.__dict__)),
               source_digest=_source_digest(),
               commit=subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=R.repo).stdout.strip(),
               dataset=dict(name='MultiHop-RAG', revision='71ac0d0bd1f951d2d6b70311f7d2ae404e1ffa82', sha256=FILES, split_seed=20261202),
               started=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
    cp = out / 'config.json'
    if not cp.exists():
        cp.write_text(json.dumps(cfg, indent=1, default=str) + '\n')
    elif json.loads(cp.read_text())['models'] != json.loads(json.dumps(cfg['models'])):
        raise SystemExit('different models in this folder; use a new --out')
    raw = out / 'raw.jsonl'
    last = {}
    for r in map(json.loads, raw.read_text().splitlines()) if raw.exists() else []:
        last[(r['qid'], r['mode'])] = r
    errors = streak = 0
    with raw.open('a') as f:
        for i, q in enumerate(qs, 1):
            for mode in MODES:
                if (q.qid, mode) in last and 'error' not in last[(q.qid, mode)]:
                    continue
                t = time.monotonic(); rec = dict(qid=q.qid, type=q.type, mode=mode)
                try:
                    if a.stage == 'retrieval':
                        got, _, timings = pipe.retrieve(EVAL_OWNER, q.question, QuerySettings(mode, R.TOP_K, R.CANDIDATES))
                        rec.update(ranked=[[r.chunk_id, r.doc_id, r.scores] for r in got], timings_s=timings)
                        if len(got) != R.TOP_K:
                            raise ValueError(f'{len(got)} of {R.TOP_K} results')
                    else:
                        rec.update(generation_record(pipe, q, mode))
                except Exception as exc:  # technical failure, kept apart from refusals
                    errors += 1; rec.update(error=type(exc).__name__, detail=str(exc)[:300])
                rec['wall_s'] = round(time.monotonic() - t, 3)
                f.write(json.dumps(rec, default=str) + '\n'); f.flush()
                streak = streak + 1 if 'error' in rec else 0
                if streak >= 5:
                    real.close(); raise SystemExit(f'stopped after 5 consecutive technical failures (last: {rec["error"]})')
            if i % 25 == 0 or i == len(qs):
                print(f'[{a.stage} {i}/{len(qs)}] technical failures so far: {errors}', flush=True)
    real.close()


if __name__ == '__main__':
    main()
