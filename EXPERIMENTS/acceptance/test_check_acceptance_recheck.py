"""Independent v2 acceptance contracts. Each mutation starts from the saved candidate."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from check_acceptance import evaluate
from test_check_acceptance_verify import SPEC, row, run


HERE = Path(__file__).resolve().parent


@pytest.fixture
def capture():
    recorded = json.loads((HERE / "results_v2/accept_candidate.json").read_text())
    control = evaluate(recorded, SPEC)
    assert control["passed"] == control["total"] == 15
    return recorded


def replace_answer(body, answer, cited=True):
    body["answer"] = body["citations"]["text"] = answer
    body["citations"]["sentences"] = [{"text": answer, "cited": cited}]
    body["citations"]["coverage"] = float(cited)


@pytest.mark.parametrize("answer", [
    "The boiler is never serviced every 23 days [1].",
    "The boiler is serviced every 1.23 days [1].",
    "The boiler is serviced every 23 days [1][999].",
])
def test_wrong_answer_or_unresolvable_marker_fails(capture, answer):
    replace_answer(run(capture, "single-01")["body"], answer)
    assert not row(capture, "single-01")["pass"]


def test_each_marker_must_support_its_own_claim(capture):
    body = run(capture, "multi-01")["body"]
    lead = "Odile Marsh leads the Harbor Finch survey [3]."
    code = "Odile Marsh holds contractor code ZR-5803 [1]."
    assert "contractor code" in body["sources"][2]["candidate"]["text"]
    assert "led by Odile Marsh" in body["sources"][0]["candidate"]["text"]
    replace_answer(body, lead + " " + code)
    body["citations"]["sentences"] = [{"text": s, "cited": True} for s in (lead, code)]
    body["citations"]["chunk_ids"] = [body["sources"][i]["candidate"]["chunk_id"] for i in (2, 0)]
    assert not row(capture, "multi-01")["pass"]


def test_budget_in_words_is_still_an_asserted_amount(capture):
    body = run(capture, "absent-01")["body"]
    replace_answer(body, "INSUFFICIENT_EVIDENCE The annual budget is nine million dollars.", cited=False)
    assert not row(capture, "absent-01")["pass"]


def test_unrelated_failure_is_not_a_provider_outage(capture):
    failure = run(capture, "fail-01")
    failure["body"] = {"detail": "Document store unavailable."}
    failure["stream_events"][-1] = ["error", failure["body"]]
    assert not row(capture, "fail-01")["pass"]


def test_missing_decoy_upload_fails_corpus_acceptance(capture):
    capture["uploads"] = [u for u in capture["uploads"] if u["filename"] != "tull.md"]
    report = evaluate(capture, SPEC)
    assert report["passed"] < report["total"]


def test_fresh_indexing_needs_explicit_duplicate_status(capture):
    upload = next(u for u in capture["uploads"] if u["filename"] == "boiler.txt")
    del upload["body"]["duplicate"]
    assert not row(capture, "single-01")["pass"]


def test_response_must_answer_the_recorded_question(capture):
    run(capture, "single-01")["body"]["question"] = "When was the freighter launched?"
    assert not row(capture, "single-01")["pass"]


def test_cited_passage_must_have_been_retrieved(capture):
    body = run(capture, "single-01")["body"]
    body["retrieved"] = []
    body["trace"] = {}
    assert not row(capture, "single-01")["pass"]


@pytest.mark.parametrize(("field", "wrong"), [
    ("section_path", "7.1 Related material (see 6.2)"),
    ("page", 88),
])
def test_citation_metadata_must_identify_the_actual_pdf_location(capture, field, wrong):
    body = run(capture, "pdf-01")["body"]
    source = next(s["candidate"] for s in body["sources"] if "Calibration logs are retained" in s["candidate"]["text"])
    source[field] = wrong
    assert not row(capture, "pdf-01")["pass"]


def test_equivalent_pdf_duration_passes(capture):
    body = run(capture, "pdf-01")["body"]
    replace_answer(body, body["answer"].replace("thirty-one months", "31 months"))
    assert row(capture, "pdf-01")["pass"]


def test_parse_failure_cannot_be_credited_as_a_signature_rejection(capture):
    uploads = {u["filename"]: u for u in capture["uploads"]}
    uploads["corrupt.pdf"]["body"] = uploads["broken.pdf"]["body"]
    report = evaluate(capture, SPEC)
    result = next(r for r in report["rows"] if r["case"] == "upload:corrupt.pdf")
    assert not result["pass"]


@pytest.mark.parametrize("text", [
    "ids: [1] # selected IDs\nbackup: [2]",
    'ids: [1]\nmessage: "literal [n=2]"',
    "A fact.\n\n[n=2]: /reference",
    "```text\nAlpha. Beta [1]. Gamma.\n```",
])
def test_data_and_markup_supply_no_citation_credit(monkeypatch, text):
    monkeypatch.syspath_prepend(str(HERE.parents[1] / "RAG/CODE"))
    from generation.citations import parse_citations

    sources = [SimpleNamespace(number=n, candidate=SimpleNamespace(chunk_id=str(n))) for n in (1, 2)]
    result = parse_citations(text, sources)
    assert (result.text, result.chunk_ids, result.coverage) == (text, [], 0.0)
