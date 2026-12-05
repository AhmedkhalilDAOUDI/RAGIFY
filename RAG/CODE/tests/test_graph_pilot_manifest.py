import json

import pytest

from evaluation import graph_pilot_manifest as pilot
from evaluation.multihop_rag import Article, doc_id


def test_pilot_seal_exact_failure_and_verifies_tamper(tmp_path, monkeypatch, capsys):
    done = Article("a", "Good", "source", "date", "text")
    failed = Article("b", "Bad", "source", "date", "other text")
    articles = [done, failed]
    docs = {doc_id(a): a.url for a in articles}
    raw = "".join(json.dumps({"url": a.url, "doc_id": doc_id(a), "graph_status": status}) + "\n"
                  for a, status in zip(articles, ("done", "failed")))
    (tmp_path / "doc_map.json").write_text(json.dumps(docs))
    (tmp_path / "index_log.jsonl").write_text(raw)
    monkeypatch.setattr(pilot, "load", lambda path: (articles, []))
    args = ["--index", str(tmp_path), "--data", str(tmp_path), "--limit", "1"]
    assert pilot.main(args) == 0
    sealed = json.loads(capsys.readouterr().out)
    manifest = sealed["manifest"]
    assert [row["document_id"] for row in manifest["documents"]] == [doc_id(failed)]
    assert not manifest["live_executor_present"]
    assert manifest["work_if_exact_live_chunks_match"]["max_extraction_requests_if_one_token_retry"] == 2
    output = tmp_path / "sealed.json"
    output.write_text(json.dumps(sealed))
    assert pilot.main(args + ["--verify", str(output), "--expected-sha256", sealed["manifest_sha256"]]) == 0
    manifest["documents"][0]["chunk_ids"] = ["tampered"]
    output.write_text(json.dumps(sealed))
    with pytest.raises(SystemExit):
        pilot.main(args + ["--verify", str(output), "--expected-sha256", sealed["manifest_sha256"]])
    with pytest.raises(ValueError, match="torn"):
        pilot.make_manifest(docs, (raw + "{").encode(), articles, 1)
    with pytest.raises(ValueError, match="1 to 3"):
        pilot.make_manifest(docs, raw.encode(), articles, 4)
    monkeypatch.setattr(pilot, "MAX_CHUNKS", 0)
    with pytest.raises(ValueError, match="exceeds"):
        pilot.make_manifest(docs, raw.encode(), articles, 1)
