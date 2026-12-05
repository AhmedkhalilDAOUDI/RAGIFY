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


def test_technical_failures_never_score_as_correct_abstentions():
    from evaluation.multihop_rag import Query
    from evaluation.report import generation_metrics, technical_failure
    null = Query("n1", "?", "Insufficient information.", "null_query", ())
    answerable = Query("q1", "?", "Yes", "comparison_query", ("u1",))
    base = {"mode": "hybrid", "cited_docs": [], "usage": {}, "timings_s": {}, "coverage": 0.0}
    genuine = {**base, "answer": "INSUFFICIENT_EVIDENCE The sources do not say.", "insufficient": True}
    marked = {**base, "answer": "INSUFFICIENT_EVIDENCE The model's answer exceeded the token budget.",
              "insufficient": False, "failure": "token_budget", "usage": {"error": "token_budget"}}
    legacy_budget = {**base, "answer": "INSUFFICIENT_EVIDENCE The model's answer exceeded the token budget.", "insufficient": True}
    legacy_stream = {**base, "answer": "INSUFFICIENT_EVIDENCE The model response could not be completed.", "insufficient": True}
    legacy_llm_only = {**base, "mode": "llm_only", "answer": "INSUFFICIENT_EVIDENCE x", "insufficient": True,
                       "usage": {"error": "token_budget"}}
    m = generation_metrics(genuine, null, {})
    assert m["correct_abstention"] == 1 and m["technical_failure"] == 0
    for rec, reason in ((marked, "token_budget"), (legacy_budget, "token_budget"), (legacy_stream, "stream_error"),
                        (legacy_llm_only, "token_budget")):
        assert technical_failure(rec) == reason
        m = generation_metrics(rec, null, {})
        assert m["correct_abstention"] == 0 and m["abstained"] == 0 and m["technical_failure"] == 1
        m = generation_metrics(rec, answerable, {})
        assert m["accuracy"] == 0 and m["token_f1"] == 0.0 and m["false_abstention"] == 0
    assert generation_metrics(legacy_stream, null, {})["token_budget_failure"] == 0
    assert technical_failure({**base, "answer": "Yes, it does.", "insufficient": False}) is None


def test_generation_record_does_not_store_a_technical_failure_as_an_abstention():
    from types import SimpleNamespace
    from evaluation import run
    answer = SimpleNamespace(text="INSUFFICIENT_EVIDENCE The model's answer exceeded the token budget.",
                             insufficient_evidence=True, failure="token_budget", sources=[],
                             citations=SimpleNamespace(chunk_ids=[], invalid_numbers=[], coverage=0.0),
                             usage={"error": "token_budget"}, model="m", prompt_version="v")
    result = SimpleNamespace(answer=answer, retrieved=[], timings_s={}, trace={})
    pipe = SimpleNamespace(query=lambda *a, **k: result)
    rec = run.generation_record(pipe, SimpleNamespace(question="?"), "hybrid")
    assert rec["insufficient"] is False and rec["failure"] == "token_budget"



def test_grounded_choice_is_development_only_and_deterministic():
    import pytest
    from evaluation.report import GROUNDED_CONDITIONS, select_grounded_condition
    qids = {"q1", "q2"}
    rows = {m: {q: {"recall@8": 0.5, "ndcg@8": 0.4} for q in qids} for m in GROUNDED_CONDITIONS}
    assert select_grounded_condition(rows, qids)["selected"] == "dense"
    rows["sparse"]["q1"]["ndcg@8"] = 0.8
    assert select_grounded_condition(rows, qids)["selected"] == "sparse"
    rows["hybrid"]["q2"]["recall@8"] = 1.0
    assert select_grounded_condition(rows, qids)["selected"] == "hybrid"
    del rows["graphrag"]["q2"]
    with pytest.raises(ValueError, match="complete paired coverage"):
        select_grounded_condition(rows, qids)



def test_frozen_dev_selection_checks_matching_config_and_split(tmp_path, monkeypatch):
    from hashlib import sha256
    import json
    import pytest
    import evaluation.report as report
    from evaluation.multihop_rag import Query
    q = Query("dv1", "?", "a", "comparison_query", ("u",))
    monkeypatch.setattr(report, "split", lambda qs: {"dev": [q]})
    base = {k: {} for k in ("dataset", "models", "pipeline", "candidates", "index_dir", "graph")}
    dev = {**base, "kind": "retrieval", "split": "dev", "top_k": 8}
    rows = [{"qid": "dv1", "mode": mode, "ranked": [["c", "win" if mode == "hybrid" else "miss", {}]]}
            for mode in report.GROUNDED_CONDITIONS]
    raw = ("\n".join(map(json.dumps, rows)) + "\n").encode()
    (tmp_path / "config.json").write_text(json.dumps(dev))
    (tmp_path / "raw.jsonl").write_bytes(raw)
    outcome = report.frozen_dev_selection(tmp_path, base, [q], {"win": "u", "miss": "bad"})
    assert outcome["selected"] == "hybrid"
    assert outcome["development_raw_sha256"] == sha256(raw).hexdigest()
    with pytest.raises(ValueError, match="disagree on models"):
        report.frozen_dev_selection(tmp_path, {**base, "models": {"changed": True}}, [q], {})
    (tmp_path / "config.json").write_text(json.dumps({**dev, "split": "test"}))
    with pytest.raises(ValueError, match="must be dev retrieval"):
        report.frozen_dev_selection(tmp_path, base, [q], {})
