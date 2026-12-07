"""Minimal isolated extension for the proposed paired-metric addendum (not approved, not wired in).

Adds only what evaluation/ lacks: AllEvidence@k, and strict same-query pairing for retrieval records
that scores a technical retrieval failure as a miss (0) and counts it, instead of dropping the query
from the pair. Reuses evaluation.report._doc_ranking and evaluation.metrics unchanged.
"""

from evaluation.metrics import hit_rate_at_k, recall_at_k
from evaluation.report import _doc_ranking


def all_evidence_at_k(ranking, relevant, k):
    """1 if every distinct relevant document is in the first k ranks, else 0; empty judgments -> None."""
    r = recall_at_k(ranking, relevant, k)
    return None if r is None else int(r == 1.0)


def paired_retrieval(records, mode_a, mode_b, gold, doc_map, k=8):
    """Score two modes on exactly the same answerable qids.

    records: raw run records (qid, mode, ranked or error). gold: qid -> evidence URLs for every expected
    query of the split, null queries included (empty). Refuses missing, extra or duplicate successful
    records. A record with "error" scores 0 on both metrics and is counted as a technical failure.
    """
    expected = sorted(q for q, urls in gold.items() if urls)
    out = {"n_pairs": len(expected), "null_excluded": sum(not urls for urls in gold.values())}
    for mode in (mode_a, mode_b):
        rows = [r for r in records if r["mode"] == mode]
        ok = [r["qid"] for r in rows if "error" not in r]
        if len(ok) != len(set(ok)):
            raise ValueError(f"{mode}: more than one successful record for a question id")
        latest = {}
        for r in rows:
            if r["qid"] not in latest or "error" in latest[r["qid"]]:
                latest[r["qid"]] = r
        if sorted(q for q in latest if gold.get(q)) != expected or any(q not in gold for q in latest):
            raise ValueError(f"{mode}: question ids do not match the expected answerable set")
        scores = {"anyhit": [], "allevidence": [], "technical_failures": 0}
        for q in expected:
            r = latest[q]
            if "error" in r:
                scores["technical_failures"] += 1
                scores["anyhit"].append(0)
                scores["allevidence"].append(0)
                continue
            ranking = _doc_ranking(r["ranked"][:k], doc_map)
            scores["anyhit"].append(hit_rate_at_k(ranking, set(gold[q]), k))
            scores["allevidence"].append(all_evidence_at_k(ranking, set(gold[q]), k))
        out[mode] = scores
    return out
