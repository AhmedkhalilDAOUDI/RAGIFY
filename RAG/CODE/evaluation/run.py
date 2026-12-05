"""Run evaluation conditions over a query split and write raw per-query records (EXPERIMENTS/PROTOCOL.md).

    python -m evaluation.run --data <dir> --index <index results dir> --out <run dir> \
        --split dev|test|test_gen --kind retrieval|generation [--modes dense,sparse,...] [--limit N]

retrieval: pipeline.retrieve() only (no LLM), conditions C2-C6. --top-k defaults to 8, the depth generation uses,
  so the headline ranking is exactly the list the generator receives (GraphRAG reserves its graph slots inside it).
  The k = 16 sensitivity analysis is a separate run with --top-k 16 into its own directory.
generation: pipeline.query() with research trace, top_k = 8, conditions C1-C6.
Resumable: (qid, mode) pairs already in raw.jsonl are skipped, but only when the stored config matches this run.
GraphRAG runs refuse to start while any indexed document lacks a completed graph.
Re-aggregation never calls the API.
"""

import argparse
from dataclasses import asdict, is_dataclass
import json
from pathlib import Path
import subprocess
import sys
import time

from backend.nim.client import NimResponseError
from evaluation.build_index import EVAL_OWNER, eval_pipeline
from evaluation.multihop_rag import FILES, load, split
from pipeline.contracts import MODES, QuerySettings

RETRIEVAL_MODES = ("dense", "sparse", "hybrid", "hybrid_rerank", "graphrag")
GENERATION_TOP_K, CANDIDATES = 8, 40
# Config keys that must match for a resumed run to reuse earlier records.
RESUME_KEYS = ("split", "kind", "modes", "top_k", "candidates", "models", "pipeline", "dataset")


def _plain(x):
    if is_dataclass(x):
        return {k: _plain(v) for k, v in asdict(x).items()}
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def retrieval_record(pipe, q, mode, top_k) -> dict:
    retrieved, trace, timings = pipe.retrieve(EVAL_OWNER, q.question, QuerySettings(mode, top_k, CANDIDATES))
    return {"ranked": [[r.chunk_id, r.doc_id, r.scores] for r in retrieved], "timings_s": timings,
            "graph": trace.get("graph")}


def generation_record(pipe, q, mode, top_k=GENERATION_TOP_K) -> dict:
    r = pipe.query(EVAL_OWNER, q.question, QuerySettings(mode, top_k, CANDIDATES))
    a = r.answer
    by_chunk = {s.candidate.chunk_id: s.candidate.doc_id for s in a.sources}
    # A technical failure (token budget, broken stream) is recorded as such, never as an abstention.
    return {"answer": a.text, "insufficient": a.insufficient_evidence and not a.failure, "failure": a.failure,
            "cited_chunks": a.citations.chunk_ids, "cited_docs": [by_chunk.get(c) for c in a.citations.chunk_ids],
            "invalid_citations": a.citations.invalid_numbers, "coverage": a.citations.coverage,
            "sources": [[s.number, s.candidate.chunk_id, s.candidate.doc_id] for s in a.sources],
            "context_text": [s.candidate.text for s in a.sources],
            "ranked": [[x.chunk_id, x.doc_id, x.scores] for x in r.retrieved],
            "usage": _plain(a.usage), "timings_s": r.timings_s, "model": a.model, "prompt_version": a.prompt_version,
            "graph": r.trace.get("graph"), "dropped": r.trace.get("context_dropped")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--index", required=True, help="index results dir (doc_map.json)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--split", choices=("dev", "test", "test_gen"), required=True)
    ap.add_argument("--kind", choices=("retrieval", "generation"), required=True)
    ap.add_argument("--modes")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--top-k", type=int, default=GENERATION_TOP_K, help="retrieval runs only (generation is fixed at 8)")
    args = ap.parse_args(argv)
    top_k = args.top_k if args.kind == "retrieval" else GENERATION_TOP_K
    modes = tuple(args.modes.split(",")) if args.modes else (RETRIEVAL_MODES if args.kind == "retrieval" else MODES)
    if args.kind == "retrieval" and "llm_only" in modes:
        raise SystemExit("llm_only has no retrieval")
    _, queries = load(args.data)
    qs = split(queries)[args.split]
    if args.kind == "retrieval":
        qs = [q for q in qs if q.evidence_urls]  # null queries have no gold evidence (protocol)
    qs = qs[: args.limit] if args.limit else qs
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pipe, store, graph, nim, extraction_model = eval_pipeline(build_graph=False)  # querying never extracts
    cfg = {"split": args.split, "kind": args.kind, "modes": modes, "queries": len(qs),
           "top_k": top_k, "candidates": CANDIDATES,
           "commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
           "dataset": {"name": "MultiHop-RAG", "revision": "71ac0d0bd1f951d2d6b70311f7d2ae404e1ffa82", "sha256": FILES},
           "models": {"embedding": nim.settings.embedding_model, "reranking": nim.settings.reranking_model,
                      "generation": pipe.settings.generation.model or nim.settings.llm_model},
           "pipeline": _plain(pipe.settings), "index_dir": args.index, "graph": graph.stats(EVAL_OWNER),
           "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    if "graphrag" in modes:
        doc_ids = json.loads((Path(args.index) / "doc_map.json").read_text())
        missing = [d for d in doc_ids if graph.status(EVAL_OWNER, d) != "done"]
        if missing:
            store.close()
            raise SystemExit(f"graph incomplete for {len(missing)} of {len(doc_ids)} documents; rerun build_index first")
    raw = out / "raw.jsonl"
    if raw.exists() and (out / "config.json").exists():
        old = json.loads((out / "config.json").read_text())
        new = json.loads(json.dumps(cfg, default=str))
        diff = [k for k in RESUME_KEYS if old.get(k) != new.get(k)]
        if diff:
            store.close()
            raise SystemExit(f"{out} holds a run with a different configuration ({', '.join(diff)}); use a new --out")
    (out / "config.json").write_text(json.dumps(cfg, indent=1, default=str))
    done = set()
    if raw.exists():
        done = {(r["qid"], r["mode"]) for r in map(json.loads, raw.read_text().splitlines()) if "error" not in r}
    fn = retrieval_record if args.kind == "retrieval" else generation_record
    errors = 0
    with raw.open("a") as f:
        for i, q in enumerate(qs, 1):
            for mode in modes:
                if (q.qid, mode) in done:
                    continue
                t = time.monotonic()
                rec = {"qid": q.qid, "type": q.type, "mode": mode}
                try:
                    rec.update(fn(pipe, q, mode, top_k))
                except (NimResponseError, ValueError) as exc:
                    errors += 1
                    rec.update(error=type(exc).__name__, detail=str(exc)[:200])
                rec["wall_s"] = round(time.monotonic() - t, 3)
                f.write(json.dumps(rec, default=str) + "\n")
                f.flush()
            print(f"[{i}/{len(qs)}] errors so far: {errors}", flush=True)
    store.close()
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
