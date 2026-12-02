"""Deterministic retrieval metrics for one query at a time."""

from math import log2


def _grades(relevant):
    grades = {key: float(value) for key, value in relevant.items()} if isinstance(relevant, dict) else {key: 1.0 for key in relevant}
    if any(value < 0 for value in grades.values()):
        raise ValueError("relevance grades must be nonnegative")
    return {key: value for key, value in grades.items() if value > 0}


def _check_k(k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer")


def _unique_hits(ranked, grades, k):
    seen = set()
    for key in ranked[:k]:
        gain = grades.get(key, 0) if key not in seen else 0
        seen.add(key)
        yield gain


def precision_at_k(ranked, relevant, k):
    """P@k = distinct relevant hits in first k ranks / k; missing ranks count as misses. Empty judgments -> None; k may exceed the list."""
    _check_k(k)
    grades = _grades(relevant)
    return sum(gain > 0 for gain in _unique_hits(ranked, grades, k)) / k if grades else None


def recall_at_k(ranked, relevant, k):
    """R@k = distinct relevant hits in first k ranks / number of relevant items; empty judgments -> None; k may exceed the list."""
    _check_k(k)
    grades = _grades(relevant)
    return sum(gain > 0 for gain in _unique_hits(ranked, grades, k)) / len(grades) if grades else None


def hit_rate_at_k(ranked, relevant, k):
    """Hit@k = 1 if any of the first k ranks is relevant, else 0; empty judgments -> None; k may exceed the list."""
    _check_k(k)
    grades = _grades(relevant)
    return int(any(_unique_hits(ranked, grades, k))) if grades else None


def reciprocal_rank(ranked, relevant):
    """RR = 1 / rank of the first relevant item, or 0 if none retrieved; empty judgments -> None. MRR is the mean of defined RR scores."""
    grades = _grades(relevant)
    if not grades:
        return None
    return next((1 / rank for rank, key in enumerate(ranked, 1) if key in grades), 0.0)


def average_precision(ranked, relevant):
    """AP = sum of precision at each first relevant hit / number of relevant items; unretrieved items contribute 0. Empty judgments -> None."""
    grades = _grades(relevant)
    if not grades:
        return None
    seen = set()
    hits = total = 0
    for rank, key in enumerate(ranked, 1):
        if key in grades and key not in seen:
            hits += 1
            total += hits / rank
        seen.add(key)
    return total / len(grades)


def ndcg_at_k(ranked, relevant, k):
    """nDCG@k = sum((2^grade - 1)/log2(rank+1)) / ideal DCG from the top k judgments. Duplicate IDs gain 0; empty relevant judgments -> None; k may exceed the list."""
    _check_k(k)
    grades = _grades(relevant)
    if not grades:
        return None
    dcg = sum((2**gain - 1) / log2(rank + 1) for rank, gain in enumerate(_unique_hits(ranked, grades, k), 1))
    ideal = sum((2**gain - 1) / log2(rank + 1) for rank, gain in enumerate(sorted(grades.values(), reverse=True)[:k], 1))
    return dcg / ideal


def document_ranking(retrieved, doc_key):
    """Map ranked chunk IDs or objects to document keys, retaining each document's first rank. doc_key is a mapping or callable; missing mappings raise."""
    result = []
    seen = set()
    for chunk in retrieved:
        key = doc_key(chunk) if callable(doc_key) else doc_key[chunk.chunk_id if hasattr(chunk, "chunk_id") else chunk]
        if key not in seen:
            result.append(key)
            seen.add(key)
    return result


def evidence_precision_at_k(retrieved, relevant_docs, k, doc_key):
    """Document P@k after first-occurrence deduplication; same undefined and short-list rules as precision_at_k."""
    return precision_at_k(document_ranking(retrieved, doc_key), relevant_docs, k)


def evidence_recall_at_k(retrieved, relevant_docs, k, doc_key):
    """Document R@k after first-occurrence deduplication; same undefined and short-list rules as recall_at_k."""
    return recall_at_k(document_ranking(retrieved, doc_key), relevant_docs, k)


def evidence_hit_rate_at_k(retrieved, relevant_docs, k, doc_key):
    """Document Hit@k after first-occurrence deduplication; same undefined and short-list rules as hit_rate_at_k."""
    return hit_rate_at_k(document_ranking(retrieved, doc_key), relevant_docs, k)


def evidence_reciprocal_rank(retrieved, relevant_docs, doc_key):
    """Document RR after first-occurrence deduplication; empty judgments -> None."""
    return reciprocal_rank(document_ranking(retrieved, doc_key), relevant_docs)


def evidence_average_precision(retrieved, relevant_docs, doc_key):
    """Document AP after first-occurrence deduplication; empty judgments -> None."""
    return average_precision(document_ranking(retrieved, doc_key), relevant_docs)


def evidence_ndcg_at_k(retrieved, relevant_docs, k, doc_key):
    """Document nDCG@k after first-occurrence deduplication; empty judgments -> None."""
    return ndcg_at_k(document_ranking(retrieved, doc_key), relevant_docs, k)
