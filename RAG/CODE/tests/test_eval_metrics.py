from math import log2

import pytest

from evaluation.answers import (citation_precision, citation_recall, exact_match, is_abstention,
                                normalize_answer, token_f1)
from evaluation.metrics import (average_precision, document_ranking, evidence_average_precision,
                                evidence_hit_rate_at_k, evidence_ndcg_at_k, evidence_precision_at_k,
                                evidence_recall_at_k, evidence_reciprocal_rank, hit_rate_at_k,
                                ndcg_at_k, precision_at_k, recall_at_k, reciprocal_rank)


def test_binary_retrieval_hand_calculation():
    ranked, relevant = ["x", "a", "a", "b"], {"a", "b", "c"}
    assert precision_at_k(ranked, relevant, 4) == 0.5
    assert recall_at_k(ranked, relevant, 4) == 2 / 3
    assert hit_rate_at_k(ranked, relevant, 1) == 0
    assert hit_rate_at_k(ranked, relevant, 2) == 1
    assert reciprocal_rank(ranked, relevant) == 0.5
    assert average_precision(ranked, relevant) == pytest.approx((1 / 2 + 2 / 4) / 3)
    assert precision_at_k(["a"], relevant, 5) == 1 / 5
    assert recall_at_k(["a"], relevant, 5) == 1 / 3
    assert reciprocal_rank(["x"], relevant) == 0


def test_graded_ndcg_worked_example_and_edges():
    # Grades: a=3, b=2, c=1. At k=2, [b,a] gives 3 + 7/log2(3);
    # ideal [a,b] gives 7 + 3/log2(3).
    grades = {"a": 3, "b": 2, "c": 1}
    assert ndcg_at_k(["b", "a"], grades, 2) == pytest.approx((3 + 7 / log2(3)) / (7 + 3 / log2(3)))
    assert ndcg_at_k(["a", "a"], grades, 2) == pytest.approx(7 / (7 + 3 / log2(3)))
    assert ndcg_at_k([], grades, 10) == 0
    for metric in (precision_at_k, recall_at_k, hit_rate_at_k, ndcg_at_k):
        assert metric(["x"], set(), 5) is None
        with pytest.raises(ValueError):
            metric([], grades, 0)
    assert reciprocal_rank([], set()) is None
    assert average_precision([], set()) is None
    assert ndcg_at_k(["x"], {"x": 0}, 1) is None


def test_document_evidence_first_occurrence():
    mapping = {"a1": "A", "a2": "A", "b1": "B", "x": "X"}
    chunks = ["x", "a1", "a2", "b1"]
    assert document_ranking(chunks, mapping) == ["X", "A", "B"]
    assert evidence_precision_at_k(chunks, {"A", "B"}, 3, mapping) == 2 / 3
    assert evidence_recall_at_k(chunks, {"A", "B"}, 2, mapping) == 1 / 2
    assert evidence_hit_rate_at_k(chunks, {"A"}, 2, mapping) == 1
    assert evidence_reciprocal_rank(chunks, {"A"}, mapping) == 1 / 2
    assert evidence_average_precision(chunks, {"A", "B"}, mapping) == (1 / 2 + 2 / 3) / 2
    assert evidence_ndcg_at_k(chunks, {"A": 2, "B": 1}, 3, mapping) == ndcg_at_k(["X", "A", "B"], {"A": 2, "B": 1}, 3)
    with pytest.raises(KeyError):
        document_ranking(["unknown"], mapping)


def test_answers_and_citations():
    assert normalize_answer("The, a CAT!") == "cat"
    assert exact_match("The CAT!", "cat") == 1
    assert exact_match("yes", "no") == 0
    assert token_f1("cat cat dog", "cat dog") == 4 / 5
    assert token_f1("yes, because", "yes") == 0
    assert token_f1("", "") == 1
    assert token_f1("", "answer") == 0
    mapping = {"a1": "A", "a2": "A", "b1": "B", "x": "X"}
    assert citation_precision(["a1", "a2", "x"], {"A", "B"}, mapping) == 1 / 2
    assert citation_recall(["a1", "a2", "x"], {"A", "B"}, mapping) == 1 / 2
    assert citation_precision([], {"A"}, mapping) is None
    assert citation_recall([], {"A"}, mapping) == 0
    assert citation_recall(["a1"], set(), mapping) is None
    assert is_abstention("  INSUFFICIENT_EVIDENCE: unknown")
    assert not is_abstention("Evidence insufficient")
