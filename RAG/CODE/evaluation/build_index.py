"""Index the MultiHop-RAG corpus into separate Eval* Neo4j labels (resumable).

    python -m evaluation.build_index --data <dir with corpus.json> --out <results dir> [--limit N] [--no-graph]

Re-running skips documents already indexed with a complete graph (RAGIFY's duplicate detection) and retries
failed graph extractions. Progress is appended to <out>/index_log.jsonl; nothing secret is written.
"""

import argparse
from functools import partial
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from backend.main import DEFAULT_EXTRACTION_MODEL
from backend.nim.client import NimClient, NimResponseError
from backend.nim.config import NimSettings
from evaluation.multihop_rag import article_filename, article_markdown, doc_id, load
from graph.extraction import extract_document
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.graph_store import Neo4jGraph
from retrieval.store import Neo4jStore

EVAL_OWNER = "eval-mhrag"
EVAL_PREFIX = "Eval"


def eval_pipeline(build_graph: bool = True):
    nim = NimClient(NimSettings.from_env())
    dims = len(nim.embed(["dimension probe"], "query")[0])
    store = Neo4jStore(os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
                       os.environ["NEO4J_PASSWORD"], nim.settings.embedding_model, dims, prefix=EVAL_PREFIX)
    store.ensure_schema()
    graph = Neo4jGraph(store)
    graph.ensure_schema()
    model = os.environ.get("NVIDIA_EXTRACTION_MODEL", DEFAULT_EXTRACTION_MODEL)
    extractor = partial(extract_document, client=nim, model=model, max_tokens=4096) if build_graph else None
    return RagPipeline(store, nim, PipelineSettings(), graph=graph, extractor=extractor), store, graph, nim, model


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--no-graph", action="store_true")
    args = ap.parse_args(argv)
    articles, _ = load(args.data)
    articles = articles[: args.limit] if args.limit else articles
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pipe, store, graph, nim, model = eval_pipeline(not args.no_graph)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (out / "index_config.json").write_text(json.dumps({
        "owner": EVAL_OWNER, "prefix": EVAL_PREFIX, "commit": commit, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "embedding_model": nim.settings.embedding_model, "extraction_model": None if args.no_graph else model,
        "chunking": vars(pipe.settings.indexing) if hasattr(pipe.settings.indexing, "__dict__") else str(pipe.settings.indexing),
        "articles": len(articles)}, indent=1))
    (out / "doc_map.json").write_text(json.dumps({doc_id(a): a.url for a in articles}, indent=0))
    failures = 0
    with open(out / "index_log.jsonl", "a") as log:
        for i, a in enumerate(articles, 1):
            t = time.monotonic()
            rec = {"i": i, "url": a.url, "doc_id": doc_id(a)}
            try:
                r = pipe.index(EVAL_OWNER, article_markdown(a), article_filename(a))
                rec.update(chunks=r.chunks, duplicate=r.duplicate, warnings=r.warnings, timings_s=r.timings_s,
                           graph_status=graph.status(EVAL_OWNER, r.doc_id))
                if not args.no_graph and rec["graph_status"] != "done":
                    failures += 1  # extraction failures come back as warnings; an incomplete graph is a failed index
            except (NimResponseError, ValueError) as exc:
                failures += 1
                rec.update(error=type(exc).__name__, detail=str(exc)[:200])
            rec["wall_s"] = round(time.monotonic() - t, 3)
            log.write(json.dumps(rec) + "\n")
            log.flush()
            print(f"[{i}/{len(articles)}] {rec.get('graph_status', rec.get('error'))} {rec['wall_s']}s", flush=True)
    stats = graph.stats(EVAL_OWNER)
    print("done; failures:", failures, "graph:", stats)
    store.close()
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
