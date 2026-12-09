"""Standalone zero-provider BM25 development benchmark on the fixed MultiHop-RAG dev split.

Uses the repository's own code unchanged: evaluation.multihop_rag (checksummed load, frozen seed split,
article Markdown and filename), ingestion.pipeline.ingest, preprocessing.strategies.chunk_document with
retrieval.indexing.IndexingSettings (structure, 1200/150), retrieval.bm25.BM25Index with default parameters,
and evaluation.metrics. No eval_pipeline, embeddings, OCR, Neo4j or provider client.

Relevance follows EXPERIMENTS/PROTOCOL.md: a retrieved chunk is relevant if its article URL is in the
query's evidence list; ranked chunks map to articles keeping each article's first rank; null queries
(no evidence) are excluded and counted. Headline: exactly 8 chunks per query; k=16 is a separate
16-chunk sensitivity run. No parameter is tuned; the test split is never scored.

Writes only aggregate numbers to results.json next to this file.

    cd RAG/CODE && env -i HOME="$HOME" PATH="$PATH" python3 -I -B \
        ../../EXPERIMENTS/Offline_BM25_Development_20261204/run_bm25_dev.py
"""

import os
import socket
import sys

for name in [k for k in os.environ if any(s in k.upper() for s in ("KEY", "TOKEN", "PASSWORD", "SECRET", "NEO4J", "NVIDIA"))]:
    del os.environ[name]


def _blocked(*a, **k):
    raise RuntimeError("network disabled for the offline BM25 benchmark")


socket.socket.connect = _blocked
socket.socket.connect_ex = _blocked
socket.create_connection = _blocked
socket.getaddrinfo = _blocked

import hashlib  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402
import platform  # noqa: E402
import statistics  # noqa: E402
import time  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "RAG" / "CODE"))

from evaluation.metrics import evidence_hit_rate_at_k, evidence_recall_at_k, evidence_reciprocal_rank  # noqa: E402
from evaluation.multihop_rag import FILES, SPLIT_SEED, article_filename, article_markdown, doc_id, load, split  # noqa: E402
from ingestion.pipeline import ingest  # noqa: E402
from preprocessing.strategies import chunk_document  # noqa: E402
from retrieval.bm25 import BM25Index  # noqa: E402
from retrieval.indexing import IndexingSettings  # noqa: E402

DATA = ROOT / "EXPERIMENTS" / "data" / "multihop-rag"
KS = (8, 16)


def mean(values):
    return round(statistics.fmean(values), 4) if values else None


def main() -> int:
    started = time.monotonic()
    articles, queries = load(DATA)  # raises unless both frozen checksums match
    dev = split(queries)["dev"]

    settings = IndexingSettings()
    index = BM25Index()  # production default: k1=1.2, b=0.75, no stopword removal
    chunk_url, docs_seen, duplicate_docs, empty_docs = {}, set(), 0, 0
    for a in articles:
        did = doc_id(a)
        if did in docs_seen:  # production skips byte-identical uploads
            duplicate_docs += 1
            continue
        docs_seen.add(did)
        chunks = chunk_document(ingest(article_markdown(a), article_filename(a)),
                                settings.strategy, settings.chunk_size, settings.chunk_overlap)
        empty_docs += not chunks
        for c in chunks:
            if c.chunk_id in chunk_url:
                raise ValueError("chunk id collision")
            chunk_url[c.chunk_id] = a.url
            index.add_document(c.chunk_id, c.text)
    index_s = time.monotonic() - started
    corpus_urls = set(chunk_url.values())

    null = [q for q in dev if not q.evidence_urls]
    answerable = [q for q in dev if q.evidence_urls]
    missing_urls = sum(u not in corpus_urls for q in answerable for u in q.evidence_urls)
    queries_with_missing = sum(any(u not in corpus_urls for u in q.evidence_urls) for q in answerable)

    rows, distinct = {k: [] for k in KS}, {k: [] for k in KS}
    t = time.monotonic()
    for q in answerable:
        relevant = set(q.evidence_urls)  # URLs absent from the corpus stay in the denominator (counted above)
        for k in KS:
            ranked = [h.id for h in index.search(q.question, k)]
            rows[k].append((q.type,
                            evidence_recall_at_k(ranked, relevant, k, chunk_url),
                            evidence_reciprocal_rank(ranked, relevant, chunk_url),
                            evidence_hit_rate_at_k(ranked, relevant, k, chunk_url)))
            distinct[k].append(len({chunk_url[c] for c in ranked}))
    search_s = time.monotonic() - t

    def summary(items):
        return {"n": len(items), "recall": mean([r[1] for r in items]), "mrr": mean([r[2] for r in items]),
                "hit": mean([r[3] for r in items])}

    types = sorted({q.type for q in dev})
    result = {
        "benchmark": "BM25-only development retrieval, zero provider calls",
        "dataset_sha256": FILES, "split_seed": SPLIT_SEED, "split": "dev",
        "code": {"bm25": {"k1": index.k1, "b": index.b, "stopwords": index.stopwords},
                 "chunking": {"strategy": settings.strategy, "chunk_size": settings.chunk_size,
                              "chunk_overlap": settings.chunk_overlap},
                 "source_sha256": hashlib.sha256(b"".join(
                     (ROOT / "RAG/CODE" / p).read_bytes() for p in (
                         "retrieval/bm25.py", "retrieval/tokenize.py", "preprocessing/strategies.py",
                         "preprocessing/chunking.py", "ingestion/pipeline.py", "evaluation/metrics.py",
                         "evaluation/multihop_rag.py"))).hexdigest()},
        "denominators": {
            "all_queries": len(queries), "dev_queries": len(dev),
            "dev_by_type": {t: sum(q.type == t for q in dev) for t in types},
            "dev_null_no_evidence_excluded": len(null),
            "dev_null_by_type": {t: sum(q.type == t for q in null) for t in types},
            "dev_answerable_scored": len(answerable),
            "dev_evidence_urls": sum(len(q.evidence_urls) for q in answerable),
            "dev_evidence_urls_missing_from_corpus": missing_urls,
            "dev_answerable_queries_with_missing_url": queries_with_missing,
        },
        "corpus": {"articles": len(articles), "unique_documents_indexed": len(docs_seen),
                   "byte_identical_duplicates_skipped": duplicate_docs, "documents_without_chunks": empty_docs,
                   "chunks": len(chunk_url)},
        "results": {f"k{k}": {"chunks_retrieved_per_query": k,
                              "mean_distinct_articles_in_list": mean(distinct[k]),
                              "overall": summary(rows[k]),
                              "by_type": {t: summary([r for r in rows[k] if r[0] == t]) for t in types}}
                    for k in KS},
        "timing_s": {"index_build": round(index_s, 1), "search_all": round(search_s, 1)},
        "machine": {"platform": platform.platform(), "python": platform.python_version()},
        "network": "sockets blocked in-process; credential-like environment variables removed",
    }
    (HERE / "results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: result[k] for k in ("denominators", "corpus", "results", "timing_s")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
