"""C1 (llm_only, no retrieval) answers on the same 400 MultiHop-RAG test_gen questions as the local C5/C6 run.

Same generator as ../mhrag_c5_vs_c6_test_local_v1/gen.py (Qwen 3.5 9B Uncensored Q8_0 on the RTX through Ollama,
temperature 0, thinking off, 8,192-token context, digest checked), through the product's pipeline.query() in llm_only
mode (prompt llm_only_messages, same token budget). No retrieval, no Neo4j. Records use evaluation.run.generation_record.
Usage (repository root): RAG/CODE/.venv/bin/python <this> --out <dir> [--limit N]   (resumable)
"""
from pathlib import Path
import argparse, json, sys, time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'mhrag_c5_vs_c6_test_local_v1'))
import gen as G  # LocalChatNim, LLM; also puts RAG/CODE on sys.path via run.py
import run as R
from evaluation.build_index import _source_digest
from evaluation.multihop_rag import load, split
from evaluation.run import generation_record
from pipeline.service import PipelineSettings, RagPipeline

MODE = 'llm_only'
C5C6 = HERE.parent / 'mhrag_c5_vs_c6_test_local_v1/test_gen/config.json'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--limit', type=int)
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    _, queries = load(R.repo / 'EXPERIMENTS/data/multihop-rag')
    qs = split(queries)['test_gen']
    qs = qs[: a.limit] if a.limit else qs
    tags = {m['name']: m.get('digest') for m in R.http.get(f'{R.OLLAMA}/api/tags').json()['models']}
    want = json.loads(C5C6.read_text())['models']['generation_digest']
    if tags.get(G.LLM) != want:  # C1 must use the exact generator of the C5/C6 run to be paired with it
        raise SystemExit(f'generator digest {tags.get(G.LLM)} differs from the C5/C6 run ({want})')
    pipe = RagPipeline(None, G.LocalChatNim(), PipelineSettings())  # llm_only never touches the store
    cfg = dict(split='test_gen', queries=len(qs), modes=[MODE],
               models=dict(generation=G.LLM, generation_digest=want, temperature=0, think=False, num_ctx=8192),
               source_digest=_source_digest(), started=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
    cp = out / 'config.json'
    if not cp.exists():
        cp.write_text(json.dumps(cfg, indent=1, default=str) + '\n')
    raw = out / 'raw.jsonl'
    done = set()
    for r in map(json.loads, raw.read_text().splitlines()) if raw.exists() else []:
        if 'error' not in r:
            done.add(r['qid'])
    streak = errors = 0
    with raw.open('a') as f:
        for i, q in enumerate(qs, 1):
            if q.qid in done:
                continue
            t = time.monotonic(); rec = dict(qid=q.qid, type=q.type, mode=MODE)
            try:
                rec.update(generation_record(pipe, q, MODE))
            except Exception as exc:  # transport failure
                errors += 1; rec.update(error=type(exc).__name__, detail=str(exc)[:300])
            rec['wall_s'] = round(time.monotonic() - t, 3)
            f.write(json.dumps(rec, default=str) + '\n'); f.flush()
            streak = streak + 1 if 'error' in rec else 0
            if streak >= 5:
                raise SystemExit(f'stopped after 5 consecutive technical failures (last: {rec["error"]})')
            if i % 25 == 0 or i == len(qs):
                print(f'[{i}/{len(qs)}] errors so far: {errors}', flush=True)


if __name__ == '__main__':
    main()
