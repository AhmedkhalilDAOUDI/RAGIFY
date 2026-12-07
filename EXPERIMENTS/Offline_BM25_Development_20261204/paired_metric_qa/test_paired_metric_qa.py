"""Synthetic metric QA: validates the real evaluation code and the isolated extension. No data, network or DB."""

import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from evaluation.metrics import evidence_hit_rate_at_k, hit_rate_at_k, recall_at_k  # noqa: E402
from evaluation.multihop_rag import Query, load  # noqa: E402
from evaluation.report import final_outcomes, generation_metrics, summarize  # noqa: E402
from paired_metrics import all_evidence_at_k, paired_retrieval  # noqa: E402

DOCS = {"d1": "u1", "d2": "u2", "d3": "u3", "d9": "u9"}


def rec(qid, mode, docs=None, error=None):
    r = {"qid": qid, "mode": mode}
    if error:
        r["error"] = error
    else:
        r["ranked"] = [(f"{d}:c{i}", d, 1.0) for i, d in enumerate(docs)]
    return r


# Real code -------------------------------------------------------------------------------------------

def test_real_hit_and_recall_hide_incomplete_evidence():
    ranking = ["u1", "u9", "u9"]
    assert hit_rate_at_k(ranking, {"u1", "u2"}, 8) == 1
    assert recall_at_k(ranking, {"u1", "u2"}, 8) == 0.5
    assert hit_rate_at_k(ranking, set(), 8) is None and recall_at_k(ranking, set(), 8) is None


def test_real_document_dedup_counts_repeated_chunks_once():
    chunks = ["a:0", "a:1", "a:2", "b:0"]
    assert evidence_hit_rate_at_k(chunks, {"B"}, 2, {"a:0": "A", "a:1": "A", "a:2": "A", "b:0": "B"}) == 1


def test_real_loader_deduplicates_repeated_evidence_urls(tmp_path):
    (tmp_path / "corpus.json").write_text(json.dumps([{"url": "u1", "title": "t", "source": "s",
                                                       "published_at": "p", "body": "b"}]))
    (tmp_path / "MultiHopRAG.json").write_text(json.dumps([{"query": "q", "answer": "a", "question_type": "t",
                                                            "evidence_list": [{"url": "u1"}, {"url": "u1"}]}]))
    _, queries = load(tmp_path, verify=False)
    assert queries[0].evidence_urls == ("u1",)


def q(qtype="inference_query", answer="Acme"):
    return Query("q1", "?", answer, qtype, () if qtype == "null_query" else ("u1",))


def test_real_generation_scoring_separates_technical_failure_from_null_abstention():
    genuine = generation_metrics({"answer": "INSUFFICIENT_EVIDENCE", "insufficient": True}, q("null_query"), DOCS)
    assert (genuine["correct_abstention"], genuine["technical_failure"]) == (1, 0)
    failed = generation_metrics({"answer": "INSUFFICIENT_EVIDENCE", "insufficient": True, "failure": "token_budget"},
                                q("null_query"), DOCS)
    assert (failed["correct_abstention"], failed["abstained"], failed["technical_failure"]) == (0, 0, 1)
    legacy = generation_metrics({"answer": "INSUFFICIENT_EVIDENCE The model response could not be completed.",
                                 "insufficient": True}, q("null_query"), DOCS)
    assert (legacy["correct_abstention"], legacy["technical_failure"]) == (0, 1)
    answerable = generation_metrics({"answer": "Acme", "failure": "stream_error"}, q(), DOCS)
    assert (answerable["accuracy"], answerable["false_abstention"], answerable["technical_failure"]) == (0, 0, 1)


def test_real_final_outcomes_collapse_duplicate_question_ids():
    final, superseded = final_outcomes([rec("q1", "sparse", error="Timeout"), rec("q1", "sparse", ["d1"]),
                                        rec("q1", "sparse", ["d2"])])
    assert len(final) == 1 and final[0]["ranked"][0][1] == "d2" and superseded == 1  # latest success silently wins


def test_real_summarize_pairs_on_intersection_and_reports_fewer_pairs():
    per = {"graphrag": {"q1": {"recall@8": 1.0}, "q2": {"recall@8": 0.0}},
           "hybrid_rerank": {"q1": {"recall@8": 0.5}}}  # q2 dropped, e.g. a retrieval error
    out = summarize(per, ["recall@8"], [("graphrag", "hybrid_rerank")], ["recall@8"],
                    {"q1": "t", "q2": "t"})
    assert out["tests"]["recall@8"]["graphrag - hybrid_rerank"]["n_pairs"] == 1  # no refusal, only a smaller n


# Isolated extension ----------------------------------------------------------------------------------

def test_all_evidence_at_k():
    assert all_evidence_at_k(["u1", "u2"], {"u1", "u2"}, 8) == 1
    assert all_evidence_at_k(["u1", "u9"], {"u1", "u2"}, 8) == 0
    assert all_evidence_at_k(["u9"] * 8 + ["u2"], {"u2"}, 8) == 0  # evidence past k is not counted
    assert all_evidence_at_k(["u1"], set(), 8) is None


GOLD = {"q1": ("u1", "u2"), "q2": ("u3",), "q3": ()}  # q3 is a genuine null query


def test_paired_scores_failure_as_zero_and_counts_it_separately():
    records = [rec("q1", "sparse", ["d1", "d9"]), rec("q2", "sparse", ["d3"]),
               rec("q1", "graphrag", ["d1", "d2"]), rec("q2", "graphrag", error="NimUnavailableError")]
    out = paired_retrieval(records, "sparse", "graphrag", GOLD, DOCS)
    assert out["n_pairs"] == 2 and out["null_excluded"] == 1
    assert out["sparse"] == {"anyhit": [1, 1], "allevidence": [0, 1], "technical_failures": 0}
    assert out["graphrag"] == {"anyhit": [1, 0], "allevidence": [1, 0], "technical_failures": 1}


def test_paired_refuses_missing_extra_or_duplicate_question_ids():
    base = [rec("q1", "sparse", ["d1"]), rec("q2", "sparse", ["d3"]), rec("q1", "graphrag", ["d1"])]
    with pytest.raises(ValueError, match="graphrag: question ids"):
        paired_retrieval(base, "sparse", "graphrag", GOLD, DOCS)  # q2 missing for graphrag
    with pytest.raises(ValueError, match="question ids"):
        paired_retrieval(base + [rec("q2", "graphrag", ["d3"]), rec("q99", "graphrag", ["d3"])],
                         "sparse", "graphrag", GOLD, DOCS)
    with pytest.raises(ValueError, match="more than one successful record"):
        paired_retrieval(base + [rec("q2", "graphrag", ["d3"]), rec("q1", "graphrag", ["d2"])],
                         "sparse", "graphrag", GOLD, DOCS)
