"""Independent acceptance contracts. A failure demonstrates a checker gap."""

import json
from pathlib import Path

import pytest

from check_acceptance import evaluate


HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "cases.json").read_text())


@pytest.fixture
def recorded():
    return json.loads((HERE / "results/accept_candidate.json").read_text())


def run(results, case, mode="hybrid_rerank"):
    return next(r for r in results["runs"] if (r["case_id"], r["mode"]) == (case, mode))


def row(results, case, mode="hybrid_rerank"):
    return next(r for r in evaluate(results, SPEC)["rows"] if (r["case"], r["mode"]) == (case, mode))


def test_wrong_numeric_answer_fails(recorded):
    body = run(recorded, "single-01")["body"]
    body["answer"] = body["answer"].replace("23 days", "123 days")
    body["citations"]["text"] = body["answer"]
    assert not row(recorded, "single-01")["pass"]


def test_answer_marker_must_resolve_to_reported_passage(recorded):
    body = run(recorded, "single-01")["body"]
    body["answer"] = body["answer"].replace("[1]", "[2]")
    body["citations"]["text"] = body["answer"]
    assert not row(recorded, "single-01")["pass"]


def test_extra_citation_to_depot_cannot_support_boiler_service_interval(recorded):
    body = run(recorded, "single-01")["body"]
    body["answer"] = body["answer"].replace("[1]", "[1][2]")
    body["citations"]["text"] = body["answer"]
    body["citations"]["sentences"][0]["text"] = body["answer"]
    source = next(s for s in body["sources"] if s["number"] == 2)
    assert "Copper Ridge depot" in source["candidate"]["text"]
    body["citations"]["chunk_ids"].append(source["candidate"]["chunk_id"])
    assert not row(recorded, "single-01")["pass"]


def test_hallucinated_budget_with_abstention_flag_fails(recorded):
    body = run(recorded, "absent-01")["body"]
    body["answer"] = "The annual budget is $9 million."
    body["citations"]["text"] = body["answer"]
    assert not row(recorded, "absent-01")["pass"]


def test_authentication_failure_is_not_a_provider_failure(recorded):
    failure = run(recorded, "fail-01")
    failure.update(status_code=401, body={"detail": "Authentication required"})
    failure["stream_events"] = [["error", {"detail": "Authentication required"}]]
    assert not row(recorded, "fail-01")["pass"]


def test_missing_successful_uploads_fail_end_to_end_acceptance(recorded):
    recorded["uploads"] = [u for u in recorded["uploads"] if u["status_code"] != 200]
    report = evaluate(recorded, SPEC)
    assert report["passed"] < report["total"]


def test_missing_fused_trace_cannot_establish_new_graph_evidence(recorded):
    body = run(recorded, "multi-01", "graphrag")["body"]
    chunk_id = body["citations"]["chunk_ids"][0]
    assert chunk_id in {r[0] for r in body["trace"]["fused"]}
    body["trace"]["graph"] = [[chunk_id, 0.5, {}]]
    del body["trace"]["fused"]
    credit = row(recorded, "multi-01", "graphrag").get("graph_added_evidence", {})
    assert not any(credit.values())


def test_clause_16_2_does_not_match_required_clause_6_2(recorded):
    body = run(recorded, "pdf-01")["body"]
    source = next(s for s in body["sources"] if "Calibration logs are retained" in s["candidate"]["text"])
    source["candidate"]["section_path"] = "16.2 Storage of calibration logs"
    assert not row(recorded, "pdf-01")["pass"]
