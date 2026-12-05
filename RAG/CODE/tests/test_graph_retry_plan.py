import json
import pytest
from evaluation.graph_retry_plan import make_plan


def test_latest_attempt_capped_dry_run():
    checkpoint = [
        {"url":"u1","doc_id":"d1","graph_status":"failed"},
        {"url":"u1","doc_id":"d1","graph_status":"done","duplicate":True},
        {"url":"u2","doc_id":"d2","graph_status":"failed","duplicate":True},
    ]
    raw = ("\n".join(map(json.dumps, checkpoint)) + "\n{").encode()
    p = make_plan({"d1":"u1","d2":"u2","d3":"u3"}, raw, 1)
    assert p["live_verified"] is False and p["torn_tail_rows_ignored"] == 1
    assert p["counts"]["historical_done_needs_live_revalidation"] == 1
    assert p["candidate_count"] == 2 and p["candidates"] == [{"doc_id":"d2","url":"u2","latest":"failed"}]
    with pytest.raises(ValueError, match="checkpoint row 4"):
        make_plan({"d1":"u1","d2":"u2"}, raw + b"\n")



def test_pilot_validates_document_map_and_omits_identities(tmp_path, monkeypatch, capsys):
    from evaluation.graph_retry_plan import main
    from evaluation.multihop_rag import Article, doc_id

    article = Article("sample-url", "title", "source", "2026", "body")
    ident = doc_id(article)
    monkeypatch.setattr("evaluation.multihop_rag.load", lambda path: ([article], []))
    (tmp_path / "doc_map.json").write_text(json.dumps({ident: article.url}))
    (tmp_path / "index_log.jsonl").write_text("")
    args = ["--index", str(tmp_path), "--pilot-data", str(tmp_path), "--summary-only"]
    assert main(args + ["--limit", "1"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["pilot_document_count"] == 1 and result["corpus_checksum_verified"]
    assert result["vendor_calls"] == result["database_writes"] == 0
    assert not result["live_run_authorized"] and "candidates" not in result
    assert {p.name for p in tmp_path.iterdir()} == {"doc_map.json", "index_log.jsonl"}
    with pytest.raises(SystemExit) as exc:
        main(args + ["--limit", "6"])
    assert exc.value.code == 2
    (tmp_path / "doc_map.json").write_text(json.dumps({"wrong-id": article.url}))
    with pytest.raises(SystemExit) as exc:
        main(args + ["--limit", "1"])
    assert exc.value.code == 2
    assert "does not match" in capsys.readouterr().err
