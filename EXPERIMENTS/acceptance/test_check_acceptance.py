"""Checker behaviour on hand-written result snippets (no model, no network)."""

import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

from build_corpus import build
from check_acceptance import evaluate

SPEC = {"cases": [
    {"id": "m", "kind": "multihop", "modes": ["graphrag"], "expected_facts": ["ZR-5803"],
     "required_sources": [{"filename": "a.md", "passage": "led by Odile Marsh", "section_label": None},
                          {"filename": "b.md", "passage": "code ZR-5803", "section_label": None}]},
    {"id": "p", "kind": "pdf_clause", "modes": ["hybrid_rerank"], "expected_facts": ["thirty-one months"],
     "required_sources": [{"filename": "h.pdf", "passage": "retained for thirty-one months", "section_label": "6.2"}]},
    {"id": "x", "kind": "absent", "modes": ["hybrid_rerank"], "expected_facts": [], "required_sources": []},
    {"id": "f", "kind": "provider_failure", "modes": ["hybrid_rerank"], "expected_facts": [], "required_sources": []}],
    "uploads": [{"filename": "broken.pdf", "expect_status": 400, "detail_must_contain": "PDF"}]}


def src(n, cid, doc, text, section=""):
    return {"number": n, "candidate": {"chunk_id": cid, "doc_id": doc, "text": text, "section_path": section}}


def good():
    r = _good()
    for run in r["runs"]:  # the API returns every retrieved candidate; shown sources are a subset
        if "sources" in run["body"]:
            run["body"]["retrieved"] = [s["candidate"] for s in run["body"]["sources"]]
    return r


def _good():
    return {"candidate": "c", "environment": "local_live", "documents": {"A": "a.md", "B": "b.md", "H": "h.pdf"},
            "uploads": [{"filename": "broken.pdf", "status_code": 400, "body": {"detail": "The file content does not match its PDF extension."}}]
                       + [{"filename": f, "status_code": 200, "body": {"doc_id": d, "chunks": 1, "duplicate": False}}
                          for d, f in (("A", "a.md"), ("B", "b.md"), ("H", "h.pdf"))],
            "runs": [
                {"case_id": "m", "mode": "graphrag", "status_code": 200, "stream_events": None, "body": {
                    "answer": "Odile Marsh leads it [1] and holds code ZR-5803 [2].", "insufficient_evidence": False,
                    "citations": {"chunk_ids": ["a1", "b1"], "invalid_numbers": []},
                    "sources": [src(1, "a1", "A", "The survey is led by Odile Marsh."), src(2, "b1", "B", "Registered under code ZR-5803.")],
                    "trace": {"fused": [["a1", 0.1]], "graph": [["b1", 0.5, {}]]}}},
                {"case_id": "p", "mode": "hybrid_rerank", "status_code": 200, "stream_events": None, "body": {
                    "answer": "They are kept for thirty-one months [1].", "insufficient_evidence": False,
                    "citations": {"chunk_ids": ["h1"], "invalid_numbers": []},
                    "sources": [src(1, "h1", "H", "6.2 Storage\nLogs are retained for thirty-one months.", "6.2 Storage of calibration logs")],
                    "trace": {}}},
                {"case_id": "x", "mode": "hybrid_rerank", "status_code": 200, "stream_events": None, "body": {
                    "answer": "INSUFFICIENT_EVIDENCE No budget.", "insufficient_evidence": True,
                    "citations": {"chunk_ids": [], "invalid_numbers": []}, "sources": [], "trace": {}}},
                {"case_id": "f", "mode": "hybrid_rerank", "status_code": 503, "body": {"detail": "Inference service unavailable."},
                 "stream_events": [["retrieved", []], ["error", {"detail": "The model response could not be completed."}]]}]}


def run_of(results, case):
    return next(r for r in results["runs"] if r["case_id"] == case)


def test_all_pass_and_graph_credit_only_for_graph_only_chunk():
    report = evaluate(good(), SPEC)
    assert report["passed"] == report["total"] == 5
    assert report["rows"][0]["graph_added_evidence"] == {"a.md": False, "b.md": True}


def test_graph_gets_no_credit_for_a_chunk_regular_retrieval_found():
    r = good()
    run_of(r, "m")["body"]["trace"]["fused"].append(["b1", 0.05])
    assert evaluate(r, SPEC)["rows"][0]["graph_added_evidence"] == {"a.md": False, "b.md": False}


def test_correct_answer_missing_one_citation_fails():
    r = good()
    run_of(r, "m")["body"]["citations"]["chunk_ids"] = ["b1"]
    assert "required source a.md not cited with its passage" in evaluate(r, SPEC)["rows"][0]["fails"]


def test_wrong_fact_and_bad_citation_numbers_fail():
    r = good()
    body = run_of(r, "m")["body"]
    body["answer"] = "Odile Marsh holds code ZR-5804 [1][2][9]."
    body["citations"]["invalid_numbers"] = [9]
    fails = evaluate(r, SPEC)["rows"][0]["fails"]
    assert any("missing fact" in f for f in fails) and any("outside the sources" in f for f in fails)


def test_cited_text_must_contain_the_passage():
    r = good()
    run_of(r, "m")["body"]["sources"][1]["candidate"]["text"] = "Unrelated text."
    assert not evaluate(r, SPEC)["rows"][0]["pass"]


def test_clause_label_required():
    r = good()
    run_of(r, "p")["body"]["sources"][0]["candidate"]["section_path"] = ""
    assert any("clause label" in f for f in evaluate(r, SPEC)["rows"][1]["fails"])


@pytest.mark.parametrize("change", ["answered", "cited", "error"])
def test_absent_needs_an_honest_refusal(change):
    r = good()
    body = run_of(r, "x")["body"]
    if change == "answered":
        body["insufficient_evidence"] = False
    elif change == "cited":
        body["citations"]["chunk_ids"] = ["a1"]
    else:
        run_of(r, "x")["status_code"] = 502
    assert not evaluate(r, SPEC)["rows"][2]["pass"]


@pytest.mark.parametrize("change", ["status", "refusal_final", "no_stream"])
def test_provider_failure_must_be_an_error_not_a_refusal(change):
    r = good()
    run = run_of(r, "f")
    if change == "status":
        run["status_code"] = 200
    elif change == "refusal_final":
        run["stream_events"] = [["retrieved", []], ["final", {"answer": "INSUFFICIENT_EVIDENCE The model response could not be completed."}]]
    else:
        run["stream_events"] = None
    assert not evaluate(r, SPEC)["rows"][3]["pass"]


@pytest.mark.parametrize("body", [{"detail": ""}, {"detail": "Traceback (most recent call last)"},
                                  {"detail": "failed at /Users/x/app.py"}, {"detail": "Bad file"}])
def test_upload_errors_must_be_clear_and_clean(body):
    r = good()
    r["uploads"][0]["body"] = body
    assert not evaluate(r, SPEC)["rows"][4]["pass"]


def test_corpus_file_rejected_is_a_failure():
    r = good()
    r["uploads"].append({"filename": "a.md", "status_code": 400, "body": {"detail": "x"}})
    assert evaluate(r, SPEC)["rows"][-1]["fails"] == ["corpus file rejected with 400"]


def test_missing_run_fails():
    r = good()
    r["runs"] = r["runs"][1:]
    assert evaluate(r, SPEC)["rows"][0]["fails"] == ["not run"]


def test_corpus_is_deterministic_and_matches_cases(tmp_path):
    build(tmp_path / "a")
    build(tmp_path / "b")
    names = sorted(p.name for p in (tmp_path / "a").iterdir())
    assert all((tmp_path / "a" / n).read_bytes() == (tmp_path / "b" / n).read_bytes() for n in names)
    spec = json.loads((Path(__file__).parent / "cases.json").read_text())
    for case in spec["cases"]:
        for req in case["required_sources"]:
            if not req["filename"].endswith(".pdf"):
                assert req["passage"] in (tmp_path / "a" / req["filename"]).read_text()
        for req in case["required_sources"][:1] if case["kind"] == "multihop" else []:
            text = (tmp_path / "a" / req["filename"]).read_text()
            assert not any(f.casefold() in text.casefold() for f in case["expected_facts"])  # first doc alone lacks the answer


def test_pdf_parses_with_clause_label(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "RAG/CODE"))
    from ingestion.pipeline import ingest
    build(tmp_path)
    doc = ingest((tmp_path / "handbook.pdf").read_bytes(), "handbook.pdf")
    titles = [s.title for p in doc.pages for s in p.sections]
    assert any(t.startswith("6.2 ") for t in titles)
    assert "thirty-one months" in "".join(p.text for p in doc.pages)
