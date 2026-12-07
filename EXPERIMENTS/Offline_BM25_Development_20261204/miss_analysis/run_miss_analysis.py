"""BM25 miss analysis on the frozen MultiHop-RAG dev split (aggregate output only, zero provider calls).

Same setup as ../run_bm25_dev.py: checksummed load, seed-20261202 dev split, production ingest + structure
chunker (1200/150), BM25Index defaults, the repository tokenizer, evidence URLs as document relevance.

For each answerable dev query, the headline list is the top 8 chunks. Every evidence URL whose article is
not among them is classified by the best (lowest) rank of any of its chunks in the full BM25 ranking:
  rank_9_16            best chunk at rank 9..16
  rank_17_plus         best chunk at a later positive-score rank
  no_lexical_overlap   no chunk of the article shares a token with the question (not in the ranking)
  missing_or_unindexed URL absent from the corpus, or its article produced no chunks
Questions are counted as no_hit / partial / complete at k=8. Recall and Hit are checked against
../results.json. Writes only aggregate counts to results.json in this folder.

    cd RAG/CODE && env -i HOME="$HOME" PATH="$PATH" python3 -I -B \
        ../../EXPERIMENTS/Offline_BM25_Development_20261204/miss_analysis/run_miss_analysis.py
"""

import os
import socket
import sys

for name in [k for k in os.environ if any(s in k.upper() for s in ("KEY", "TOKEN", "PASSWORD", "SECRET", "NEO4J", "NVIDIA"))]:
    del os.environ[name]


def _blocked(*a, **k):
    raise RuntimeError("network disabled for the offline miss analysis")


socket.socket.connect = _blocked
socket.socket.connect_ex = _blocked
socket.create_connection = _blocked
socket.getaddrinfo = _blocked

from collections import Counter, defaultdict  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402
import statistics  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "RAG" / "CODE"))

from evaluation.metrics import evidence_hit_rate_at_k, evidence_recall_at_k  # noqa: E402
from evaluation.multihop_rag import FILES, SPLIT_SEED, article_filename, article_markdown, doc_id, load, split  # noqa: E402
from ingestion.pipeline import ingest  # noqa: E402
from preprocessing.strategies import chunk_document  # noqa: E402
from retrieval.bm25 import BM25Index  # noqa: E402
from retrieval.indexing import IndexingSettings  # noqa: E402
from retrieval.tokenize import tokenize  # noqa: E402

K = 8
CATEGORIES = ("rank_9_16", "rank_17_plus", "no_lexical_overlap", "missing_or_unindexed")


def main() -> int:
    articles, queries = load(ROOT / "EXPERIMENTS" / "data" / "multihop-rag")
    dev = split(queries)["dev"]
    s = IndexingSettings()
    index, chunk_url, url_chunks, seen = BM25Index(), {}, defaultdict(list), set()
    for a in articles:
        if doc_id(a) in seen:
            continue
        seen.add(doc_id(a))
        for c in chunk_document(ingest(article_markdown(a), article_filename(a)), s.strategy, s.chunk_size, s.chunk_overlap):
            chunk_url[c.chunk_id] = a.url
            url_chunks[a.url].append(c)
            index.add_document(c.chunk_id, c.text)
    n_chunks = len(chunk_url)

    answerable = [q for q in dev if q.evidence_urls]
    cats, cats_by_type = Counter(), defaultdict(Counter)
    qclass, qclass_by_type = Counter(), defaultdict(Counter)
    missed_by_evidence_count = defaultdict(Counter)
    ties_at_cutoff, best_ranks_late, recalls, hits = 0, [], [], []
    for q in answerable:
        ranking = index.search(q.question, n_chunks)  # every chunk with a positive score, (-score, id) order
        rank_of = {h.id: r for r, h in enumerate(ranking, 1)}
        top = ranking[:K]
        top_ids = [h.id for h in top]
        recalls.append(evidence_recall_at_k(top_ids, set(q.evidence_urls), K, chunk_url))
        hits.append(evidence_hit_rate_at_k(top_ids, set(q.evidence_urls), K, chunk_url))
        top_urls = {chunk_url[c] for c in top_ids}
        found = [u for u in q.evidence_urls if u in top_urls]
        missed = [u for u in q.evidence_urls if u not in top_urls]
        qc = "complete" if not missed else "no_hit" if not found else "partial"
        qclass[qc] += 1
        qclass_by_type[q.type][qc] += 1
        missed_by_evidence_count[len(q.evidence_urls)][qc] += 1
        cutoff_score = top[-1].score if len(top) == K else None
        q_terms = set(tokenize(q.question))
        for u in missed:
            chunks = url_chunks.get(u, [])
            ranks = [rank_of[c.chunk_id] for c in chunks if c.chunk_id in rank_of]
            if not chunks:
                cat = "missing_or_unindexed"
            elif not ranks:
                assert not any(q_terms & set(tokenize(c.text)) for c in chunks)  # verify: truly no shared token
                cat = "no_lexical_overlap"
            else:
                best = min(ranks)
                cat = "rank_9_16" if best <= 16 else "rank_17_plus"
                if best > 16:
                    best_ranks_late.append(best)
                if cutoff_score is not None and ranking[best - 1].score == cutoff_score:
                    ties_at_cutoff += 1  # same score as rank 8, excluded only by the chunk-id tie-break
            cats[cat] += 1
            cats_by_type[q.type][cat] += 1

    original = json.loads((HERE.parent / "results.json").read_text())["results"]["k8"]["overall"]
    check = {"recall_at_8": round(statistics.fmean(recalls), 4), "hit_at_8": round(statistics.fmean(hits), 4)}
    assert check == {"recall_at_8": original["recall"], "hit_at_8": original["hit"]}, (check, original)

    types = sorted({q.type for q in answerable})
    total_evidence = sum(len(q.evidence_urls) for q in answerable)
    result = {
        "analysis": "BM25 k=8 miss analysis, frozen dev split, aggregate only",
        "dataset_sha256": FILES, "split_seed": SPLIT_SEED,
        "denominators": {"dev_queries": len(dev), "null_excluded": len(dev) - len(answerable),
                         "answerable_queries": len(answerable), "evidence_urls": total_evidence,
                         "evidence_urls_found_at_8": total_evidence - sum(cats.values()),
                         "evidence_urls_missed_at_8": sum(cats.values()), "chunks_indexed": n_chunks},
        "consistency_with_original_run": check,
        "missed_evidence_by_best_chunk_rank": {c: cats[c] for c in CATEGORIES},
        "missed_evidence_by_type": {t: {c: cats_by_type[t][c] for c in CATEGORIES} for t in types},
        "rank_17_plus_best_rank": ({"min": min(best_ranks_late), "median": statistics.median(best_ranks_late),
                                    "max": max(best_ranks_late)} if best_ranks_late else None),
        "missed_with_score_tied_to_rank_8": ties_at_cutoff,
        "questions_at_8": {c: qclass[c] for c in ("complete", "partial", "no_hit")},
        "questions_at_8_by_type": {t: {c: qclass_by_type[t][c] for c in ("complete", "partial", "no_hit")}
                                   for t in types},
        "questions_at_8_by_evidence_count": {str(n): {c: v[c] for c in ("complete", "partial", "no_hit")}
                                             for n, v in sorted(missed_by_evidence_count.items())},
        "network": "sockets blocked in-process; credential-like environment variables removed",
    }
    (HERE / "results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
