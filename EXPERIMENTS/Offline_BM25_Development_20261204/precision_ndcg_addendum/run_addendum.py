"""Precision@k and nDCG@k for the 4 Dec BM25-only dev run, same corpus, split, index and relevance rule.

Recall@k and MRR are recomputed as a check: they must equal ../results.json. Zero provider calls.
Run from RAG/CODE:  env -i HOME="$HOME" PATH="$PATH" python3 -I -B ../../EXPERIMENTS/Offline_BM25_Development_20261204/precision_ndcg_addendum/run_addendum.py
"""
import json
import socket
import statistics
import sys
from pathlib import Path

socket.socket = None  # no network
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "RAG" / "CODE"))

from evaluation.metrics import (evidence_ndcg_at_k, evidence_precision_at_k, evidence_recall_at_k,  # noqa: E402
                                evidence_reciprocal_rank)
from evaluation.multihop_rag import article_filename, article_markdown, doc_id, load, split  # noqa: E402
from ingestion.pipeline import ingest  # noqa: E402
from preprocessing.strategies import chunk_document  # noqa: E402
from retrieval.bm25 import BM25Index  # noqa: E402
from retrieval.indexing import IndexingSettings  # noqa: E402

KS = (8, 16)
mean = lambda v: round(statistics.fmean(v), 4)

articles, queries = load(ROOT / "EXPERIMENTS" / "data" / "multihop-rag")
dev = split(queries)["dev"]
settings, index, chunk_url, seen = IndexingSettings(), BM25Index(), {}, set()
for a in articles:
    if doc_id(a) in seen:
        continue
    seen.add(doc_id(a))
    for c in chunk_document(ingest(article_markdown(a), article_filename(a)), settings.strategy, settings.chunk_size, settings.chunk_overlap):
        chunk_url[c.chunk_id] = a.url
        index.add_document(c.chunk_id, c.text)

answerable = [q for q in dev if q.evidence_urls]
rows = {k: [] for k in KS}
for q in answerable:
    rel = set(q.evidence_urls)
    for k in KS:
        ranked = [h.id for h in index.search(q.question, k)]
        rows[k].append({
            "type": q.type,
            "recall": evidence_recall_at_k(ranked, rel, k, chunk_url),
            "mrr": evidence_reciprocal_rank(ranked, rel, chunk_url),
            # document level, protocol rule: distinct relevant articles in the list / k
            "precision_doc": evidence_precision_at_k(ranked, rel, k, chunk_url),
            # chunk level: share of the k retrieved chunks that come from a relevant article
            "precision_chunk": sum(chunk_url[c] in rel for c in ranked) / k,
            "ndcg": evidence_ndcg_at_k(ranked, rel, k, chunk_url),
            "relevant": len(rel),
        })

def summary(items):
    return {m: mean([r[m] for r in items]) for m in ("recall", "mrr", "precision_doc", "precision_chunk", "ndcg")} | {"n": len(items)}

types = sorted({r["type"] for r in rows[8]})
out = {"run": "addendum to Offline_BM25_Development_20261204, dev split, 150 answerable queries",
       "mean_relevant_articles_per_query": mean([r["relevant"] for r in rows[8]]),
       "results": {f"k{k}": {"overall": summary(rows[k]), "by_type": {t: summary([r for r in rows[k] if r["type"] == t]) for t in types}} for k in KS}}
base = json.loads((HERE.parent / "results.json").read_text())["results"]
for k in KS:
    for m in ("recall", "mrr"):
        assert out["results"][f"k{k}"]["overall"][m] == base[f"k{k}"]["overall"][m], (k, m)
out["check"] = "recall and MRR match ../results.json exactly"
(HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out["results"], indent=1))
