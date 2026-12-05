"""Index the MultiHop-RAG corpus into separate Eval* Neo4j labels (resumable).

    python -m evaluation.build_index --data <dir with corpus.json> --out <results dir> [--limit N] [--no-graph]

Re-running skips documents already indexed with a complete graph (RAGIFY's duplicate detection) and retries
failed graph extractions. Use the same output directory and unchanged pinned settings on a restart.
Progress is appended to <out>/index_log.jsonl. Legacy output metadata must be kept in its original directory.
"""

import argparse
from dataclasses import asdict
from hashlib import sha256
from functools import partial
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from neo4j.exceptions import ServiceUnavailable, SessionExpired

from backend.main import DEFAULT_EXTRACTION_MODEL
from backend.nim.client import (NimAuthError, NimClient, NimRateLimitError, NimResponseError, NimUnavailableError)
from backend.nim.config import NimSettings
from evaluation.index_checkpoint import file_set_digest, pin_index_checkpoint
from evaluation.multihop_rag import FILES, article_filename, article_markdown, doc_id, load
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


def _source_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    folders = ("backend/nim", "evaluation", "graph", "ingestion", "pipeline", "preprocessing", "retrieval")
    relatives = [p.relative_to(root).as_posix() for folder in folders for p in (root / folder).rglob("*.py")]
    relatives.append("backend/main.py")
    return file_set_digest(root, relatives)


def _record_attempt(log, rec):
    log.write(json.dumps(rec) + "\n")
    log.flush()
    os.fsync(log.fileno())


def _run_articles(articles, log_path, no_graph):
    pipe, store, graph, _, _ = eval_pipeline(not no_graph)
    failures = 0
    try:
        with log_path.open("a", encoding="utf-8") as log:
            for i, a in enumerate(articles, 1):
                t = time.monotonic()
                rec = {"i": i, "url": a.url, "doc_id": doc_id(a)}
                stop = False
                try:
                    r = pipe.index(EVAL_OWNER, article_markdown(a), article_filename(a))
                    rec.update(chunks=r.chunks, duplicate=r.duplicate, warnings=r.warnings, timings_s=r.timings_s,
                               graph_status=graph.status(EVAL_OWNER, r.doc_id))
                    if not no_graph and rec["graph_status"] != "done":
                        failures += 1
                except (NimAuthError, NimRateLimitError, NimUnavailableError,
                        ServiceUnavailable, SessionExpired, ConnectionError) as exc:
                    failures += 1
                    rec.update(error=type(exc).__name__, paused=True)
                    stop = True
                except (NimResponseError, ValueError) as exc:
                    failures += 1
                    rec.update(error=type(exc).__name__)
                rec["wall_s"] = round(time.monotonic() - t, 3)
                _record_attempt(log, rec)
                print(f"[{i}/{len(articles)}] {rec.get('graph_status', rec.get('error'))} {rec['wall_s']}s", flush=True)
                if stop:
                    print("paused after a provider or database failure; checkpoint saved", file=sys.stderr)
                    return 2
        print("done; failures:", failures, "graph:", graph.stats(EVAL_OWNER))
        return 0 if failures == 0 else 1
    finally:
        store.close()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--no-graph", action="store_true")
    args = ap.parse_args(argv)
    if args.limit is not None and args.limit <= 0:
        ap.error("--limit must be positive")
    articles, _ = load(args.data)
    articles = articles[:args.limit] if args.limit is not None else articles
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    settings = PipelineSettings()
    # Hash endpoint settings to detect environment drift without logging credentials or connection strings.
    endpoint_settings = [os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
                         os.environ.get("NVIDIA_BASE_URL", NimSettings.base_url),
                         os.environ.get("NVIDIA_CV_URL", NimSettings.cv_url)]
    contract = {
        "version": 1, "owner": EVAL_OWNER, "prefix": EVAL_PREFIX, "commit": commit, "source_sha256": _source_digest(),
        "dataset_sha256": FILES, "articles": len(articles), "limit": args.limit,
        "embedding_model": os.environ.get("NVIDIA_EMBEDDING_MODEL", ""),
        "ocr_model": os.environ.get("NVIDIA_OCR_MODEL", NimSettings.ocr_model),
        "extraction_model": None if args.no_graph else os.environ.get("NVIDIA_EXTRACTION_MODEL", DEFAULT_EXTRACTION_MODEL),
        "extraction_max_tokens": None if args.no_graph else 4096,
        "no_graph": args.no_graph, "chunking": asdict(settings.indexing),
        "endpoint_sha256": sha256(json.dumps(endpoint_settings).encode()).hexdigest(),
    }
    try:
        with pin_index_checkpoint(Path(args.out), contract, {doc_id(a): a.url for a in articles},
                                  time.strftime("%Y-%m-%dT%H:%M:%S%z")) as log_path:
            return _run_articles(articles, log_path, args.no_graph)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
