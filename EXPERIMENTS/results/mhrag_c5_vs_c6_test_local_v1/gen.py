"""MultiHop-RAG test_gen (400 = 100 per type, nulls included) answers for C5 and C6 with local models only.

Retrieval is run.py's local setup (all-minilm:22m dense, Qwen3-Reranker-0.6B, the EvalDs graph). Generation is the
product's pipeline.query() and generation.generate.answer, unchanged (prompt grounded-v2-citations, context budget,
citation parsing, correction retry); only the chat transport is local: Qwen 3.5 9B Uncensored (HauhauCS, Q8_0) on the
RTX through Ollama, temperature 0, thinking off, 8,192-token context, pinned by digest. Records use
evaluation.run.generation_record, which keeps technical failures (failure) apart from refusals (insufficient).
Both modes of one question run in the same process, so C5 and C6 share reranker scores.
Usage (repository root, NEO4J_* exported): RAG/CODE/.venv/bin/python <this> --out <dir> [--limit N]   (resumable)
"""
from pathlib import Path
import argparse, json, sys, time

sys.path.insert(0, str(Path(__file__).parent))
import run as R  # LocalStore, LocalNim, constants; its main() does not run on import
from backend.nim.client import ChatResult, NimResponseError, NimTokenBudgetError
from evaluation.build_index import EVAL_OWNER, _source_digest
from evaluation.multihop_rag import load, split
from evaluation.run import generation_record
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.graph_store import Neo4jGraph
from retrieval.store import Neo4jStore
import os

LLM = 'hf.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive:Q8_0'
MODES = ('hybrid_rerank', 'graphrag')


class LocalChatNim(R.LocalNim):
    def __init__(self):
        super().__init__()
        self.settings = type('S', (), {'llm_model': LLM})()

    def chat(self, messages, model=None, temperature=0.0, max_tokens=1024):
        r = R.http.post(f'{R.OLLAMA}/api/chat', json={'model': model or LLM, 'messages': messages, 'stream': False, 'think': False,
                        'options': {'temperature': temperature, 'num_ctx': 8192, 'num_predict': max_tokens}})
        if r.status_code != 200:
            raise NimResponseError(f'Ollama returned {r.status_code}', r.status_code)
        j = r.json()
        if j.get('done_reason') == 'length':
            raise NimTokenBudgetError('token budget exhausted', 200)
        return ChatResult(j['message']['content'], {'prompt_tokens': j.get('prompt_eval_count'), 'completion_tokens': j.get('eval_count')},
                          None, j.get('done_reason'), 0)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--limit', type=int)
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    _, queries = load(R.repo / 'EXPERIMENTS/data/multihop-rag')
    qs = split(queries)['test_gen']
    qs = qs[: a.limit] if a.limit else qs
    tags = {m['name']: m.get('digest') for m in R.http.get(f'{R.OLLAMA}/api/tags').json()['models']}
    real = Neo4jStore(os.environ.get('NEO4J_URI', 'bolt://localhost:7687'), os.environ.get('NEO4J_USER', 'neo4j'),
                      os.environ['NEO4J_PASSWORD'], 'nvidia/nemotron-3.5-embed-1b', 2048, prefix=R.PREFIX)
    nim = LocalChatNim()
    pipe = RagPipeline(R.LocalStore(real), nim, PipelineSettings(), graph=Neo4jGraph(real))
    cfg = dict(split='test_gen', queries=len(qs), modes=MODES, top_k=8, candidates=40,
               models=dict(generation=LLM, generation_digest=tags[LLM], temperature=0, think=False, num_ctx=8192,
                           embedding=R.EMB, embedding_digest=tags.get(R.EMB), reranking=R.RER, reranking_digest=tags.get(R.RER),
                           graph_extraction='deepseek-chat (2026-12-15 EvalDs graph, read only)'),
               source_digest=_source_digest(), started=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
    cp = out / 'config.json'
    if not cp.exists():
        cp.write_text(json.dumps(cfg, indent=1, default=str) + '\n')
    elif json.loads(cp.read_text())['models'] != json.loads(json.dumps(cfg['models'])):
        raise SystemExit('different models in this folder; use a new --out')
    raw = out / 'raw.jsonl'
    last = {}
    for r in map(json.loads, raw.read_text().splitlines()) if raw.exists() else []:
        last[(r['qid'], r['mode'])] = r
    done = {q.qid for q in qs if all((q.qid, m) in last and 'error' not in last[(q.qid, m)] for m in MODES)}
    streak = errors = 0
    with raw.open('a') as f:
        for i, q in enumerate(qs, 1):
            if q.qid in done:
                continue
            for mode in MODES:
                t = time.monotonic(); rec = dict(qid=q.qid, type=q.type, mode=mode)
                try:
                    rec.update(generation_record(pipe, q, mode))
                except Exception as exc:  # pipeline-level technical failure (retrieval or transport)
                    errors += 1; rec.update(error=type(exc).__name__, detail=str(exc)[:300])
                rec['wall_s'] = round(time.monotonic() - t, 3)
                f.write(json.dumps(rec, default=str) + '\n'); f.flush()
                streak = streak + 1 if 'error' in rec else 0
                if streak >= 5:
                    real.close(); raise SystemExit(f'stopped after 5 consecutive technical failures (last: {rec["error"]})')
            if i % 10 == 0 or i == len(qs):
                print(f'[{i}/{len(qs)}] pipeline errors so far: {errors}', flush=True)
    real.close()


if __name__ == '__main__':
    main()
