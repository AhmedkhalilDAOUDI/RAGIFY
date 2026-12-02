from evaluation.report import answer_correct, retrieval_metrics, summarize


def test_answer_correct_contains_and_yes_no():
    assert answer_correct("The answer is Sam Bankman-Fried [1].", "Sam Bankman-Fried") == 1
    assert answer_correct("Bankman was charged.", "Sam Bankman-Fried") == 0
    assert answer_correct("Yes, both reported it [1][2].", "Yes") == 1
    assert answer_correct("No. Not yes in any sense.", "Yes") == 0
    assert answer_correct("INSUFFICIENT_EVIDENCE missing.", "Yes") == 0


def test_retrieval_metrics_map_chunks_to_documents_first_rank():
    rec = {"ranked": [["c1", "d1", {}], ["c2", "d1", {}], ["c3", "d2", {}], ["c4", "d3", {}]],
           "timings_s": {"retrieval_total": 1.0, "embed_query": 0.2, "rerank": 0.3}}
    m = retrieval_metrics(rec, {"u2", "u3"}, {"d1": "u1", "d2": "u2", "d3": "u3"})
    assert m["recall@2"] == 0.5 and m["recall@8"] == 1.0 and m["mrr"] == 0.5 and m["hit@1"] == 0
    assert m["latency_inference_s"] == 0.5


def test_summarize_paired_tests_and_by_type():
    per = {"a": {f"q{i}": {"x": 1.0} for i in range(20)}, "b": {f"q{i}": {"x": 0.0} for i in range(20)}}
    s = summarize(per, ["x"], [("a", "b")], ["x"], {f"q{i}": "t1" if i % 2 else "t2" for i in range(20)})
    assert s["overall"]["a"]["x"]["mean"] == 1.0 and s["by_type"]["t1"]["b"]["x"] == 0.0
    t = s["tests"]["x"]["a - b"]
    assert t["n_pairs"] == 20 and t["p"] < 0.01 and t["p_holm"] == t["p"]


def test_llm_only_citation_metrics_are_undefined():
    from evaluation.multihop_rag import Query
    from evaluation.report import generation_metrics
    q = Query("q1", "?", "Yes", "comparison_query", ("u1",))
    rec = {"mode": "llm_only", "answer": "Yes.", "insufficient": False, "cited_docs": [], "usage": {}, "timings_s": {}}
    m = generation_metrics(rec, q, {})
    assert m["accuracy"] == 1 and m["citation_recall"] is None and m["citation_coverage"] is None
    m2 = generation_metrics({**rec, "mode": "hybrid", "cited_docs": ["d1"], "coverage": 1.0}, q, {"d1": "u1"})
    assert m2["citation_recall"] == 1.0 and m2["citation_precision"] == 1.0


def test_final_outcomes_prefers_success_and_counts_retries():
    from evaluation.report import final_outcomes
    recs = [{"qid": "q1", "mode": "dense", "error": "X"}, {"qid": "q1", "mode": "dense", "ranked": []},
            {"qid": "q2", "mode": "dense", "error": "X"}, {"qid": "q2", "mode": "dense", "error": "Y"},
            {"qid": "q3", "mode": "dense", "ranked": []}]
    final, retried = final_outcomes(recs)
    by = {(r["qid"], r["mode"]): r for r in final}
    assert len(final) == 3 and "error" not in by[("q1", "dense")]
    assert by[("q2", "dense")]["error"] == "Y"  # still failing: latest attempt
    assert retried == 2  # q1's failure was superseded; q2's first failure was replaced by a later one
