import json

import pytest

from evaluation.index_checkpoint import pin_index_checkpoint


def test_same_checkpoint_keeps_metadata_and_config_drift_refuses_existing_log(tmp_path):
    doc_map = {"d": "u"}
    cfg = {"embedding_model": "old", "articles": 1}
    with pin_index_checkpoint(tmp_path, cfg, doc_map, "first") as log:
        log.write_text('{"doc_id":"d"}\n')
        with pytest.raises(ValueError, match="already being indexed"):
            with pin_index_checkpoint(tmp_path, cfg, doc_map, "parallel"):
                pass
    config = (tmp_path / "index_config.json").read_bytes()
    with pin_index_checkpoint(tmp_path, cfg, doc_map, "later") as log:
        assert log.read_text() == '{"doc_id":"d"}\n'
    assert (tmp_path / "index_config.json").read_bytes() == config
    assert json.loads(config)["started"] == "first"
    with pytest.raises(ValueError, match="embedding_model"):
        with pin_index_checkpoint(tmp_path, {**cfg, "embedding_model": "different"}, doc_map, "later"):
            pass
    with pytest.raises(ValueError, match="document map changed"):
        with pin_index_checkpoint(tmp_path, cfg, {"extra": "another"}, "later"):
            pass
    assert (tmp_path / "index_config.json").read_bytes() == config


def test_legacy_metadata_and_partial_last_row_fail_closed(tmp_path):
    old = tmp_path / "legacy"
    old.mkdir()
    (old / "index_config.json").write_text('{"articles":1}')
    (old / "doc_map.json").write_text('{"d":"u"}')
    with pytest.raises(ValueError, match="legacy checkpoint"):
        with pin_index_checkpoint(old, {}, {"d": "u"}, "new"):
            pass
    fresh = tmp_path / "fresh"
    with pin_index_checkpoint(fresh, {}, {"d": "u"}, "new") as log:
        log.write_text("{")
    with pytest.raises(ValueError, match="partial record"):
        with pin_index_checkpoint(fresh, {}, {"d": "u"}, "later"):
            pass


def test_index_contract_guard_is_checked_before_model_initialization(tmp_path, monkeypatch):
    from types import SimpleNamespace

    from evaluation import build_index as b
    from evaluation.multihop_rag import Article
    a = Article("u", "Title", "source", "date", "body")
    monkeypatch.setattr(b, "load", lambda _: ([a], []))
    monkeypatch.setattr(b, "_source_digest", lambda: "test")
    monkeypatch.setattr(b.subprocess, "run", lambda *a, **k: SimpleNamespace(stdout="commit"))
    calls = []
    monkeypatch.setattr(b, "_run_articles", lambda *args: calls.append(args) or 0)
    argv = ["--data", "mock", "--out", str(tmp_path)]
    assert b.main(argv) == 0
    assert len(calls) == 1
    with pytest.raises(SystemExit) as failure:
        b.main([*argv, "--no-graph"])
    assert failure.value.code == 2 and len(calls) == 1


def test_index_transient_failure_records_checkpoint_and_stops(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from evaluation import build_index as b
    from evaluation.multihop_rag import Article

    a = Article("u1", "Title1", "source", "date", "body")
    c = Article("u2", "Title2", "source", "date", "other")
    called = []
    closed = []

    def index(*args):
        called.append(args)
        raise b.NimRateLimitError("this text must not enter the log")

    monkeypatch.setattr(b, "eval_pipeline", lambda _: (SimpleNamespace(index=index),
        SimpleNamespace(close=lambda: closed.append(True)), None, None, None))
    log = tmp_path / "index_log.jsonl"
    assert b._run_articles([a, c], log, False) == 2
    assert len(called) == 1 and closed == [True]
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    assert len(rows) == 1 and rows[0]["error"] == "NimRateLimitError" and rows[0]["paused"]
    assert "this text" not in log.read_text()
