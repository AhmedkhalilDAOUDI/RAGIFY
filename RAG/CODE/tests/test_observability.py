"""HTTP observability contracts using process-local services and captured JSON lines."""

from dataclasses import replace
import hashlib
from io import StringIO
import json
import logging
from pathlib import Path
import re
import subprocess
import sys
from types import SimpleNamespace
from unittest.mock import Mock

from fastapi.testclient import TestClient
import pytest

from backend.api import create_app
from backend.api.auth import InMemoryUserStore
from backend.api.settings import ApiSettings
from backend.nim.config import NimSettings
from backend.observability import JsonFormatter
from retrieval.store import Neo4jStore
from test_api import FakeService, account


@pytest.fixture
def output():
    buffer = StringIO()
    handler = logging.StreamHandler(buffer)
    handler.setFormatter(JsonFormatter())
    logger = logging.getLogger("ragify")
    level = logger.level
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    try:
        yield buffer
    finally:
        logger.removeHandler(handler)
        logger.setLevel(level)


@pytest.fixture
def api():
    service = FakeService()
    with TestClient(create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True))) as client:
        yield client, service


def records(output, msg):
    rows = [json.loads(line) for line in output.getvalue().splitlines()]
    return [row for row in rows if row["msg"] == msg]


def test_request_ids(api, output):
    client, _ = api
    generated = set()
    for value in (None, "", "bad/id", "x" * 65, "Az09_-", "a" * 64):
        headers = {"X-Request-ID": value} if value is not None else {}
        response = client.get("/api/health", headers=headers)
        actual = response.headers["X-Request-ID"]
        assert re.fullmatch(r"[A-Za-z0-9_-]{1,64}", actual)
        assert records(output, "access")[-1]["request_id"] == actual
        if value in ("Az09_-", "a" * 64):
            assert actual == value
        else:
            assert actual != value and actual not in generated
            generated.add(actual)


def test_access_and_query_log_privacy(api, output):
    client, _ = api
    owner, headers = account(client)
    headers["X-Request-ID"] = "obs-101"
    question = "Private report for reader@example.invalid"
    assert client.post("/api/query", headers=headers, json={"question": question, "research": True}).is_success
    assert client.delete("/api/documents/confidential-filename.pdf", headers=headers).status_code == 404
    assert client.get("/unknown/private-path").status_code == 404
    query_access, delete, unknown = records(output, "access")[-3:]
    assert query_access["route"] == "/api/query" and query_access["method"] == "POST"
    assert query_access["status"] == 200 and query_access["duration_ms"] >= 0
    assert query_access["user_id_hash"] == hashlib.sha256(owner.encode()).hexdigest()[:12]
    assert query_access["request_id"] == "obs-101"
    assert all(query_access[key] for key in ("ts", "level", "logger"))
    assert delete["route"] == "/api/documents/{doc_id}" and delete["status"] == 404
    assert unknown["status"] == 404
    invalid = client.post("/api/query", headers=headers, json={"question": question, "mode": "reader@example.invalid"})
    assert invalid.status_code == 422
    for private in (question, "reader@example.invalid", headers["Authorization"].split()[1], owner,
                    "confidential-filename.pdf", "private-path", "correct horse", "A fact.", "Authorization"):
        assert private not in output.getvalue()


@pytest.mark.parametrize("suffix", ["", "/stream"])
@pytest.mark.parametrize(("insufficient", "failure", "outcome"), [
    (False, None, "answered"), (True, None, "refused"), (True, "token_budget", "error"),
])
def test_query_summary_at_completion(api, output, monkeypatch, suffix, insufficient, failure, outcome):
    client, service = api
    _, headers = account(client)
    stages = {name: i / 10 for i, name in enumerate(
        ("embed_query", "dense", "bm25", "fuse", "graph", "rerank", "generation"), 1)}
    original = service._result

    def result(question, settings):
        assert records(output, "query") == []
        base = original(question, settings)
        answer = replace(base.answer, insufficient_evidence=insufficient, failure=failure)
        return replace(base, answer=answer, timings_s=stages)

    monkeypatch.setattr(service, "_result", result)
    if suffix:
        original_stream = service.query_stream

        def stream(*args):
            for item in original_stream(*args):
                assert records(output, "query") == []
                yield item

        monkeypatch.setattr(service, "query_stream", stream)
    response = client.post("/api/query" + suffix, headers=headers,
                           json={"question": "What?", "mode": "hybrid", "top_k": 3})
    # a technical failure is an HTTP error on /api/query and an SSE error event on the stream
    assert response.status_code == (502 if failure and not suffix else 200)
    summary, = records(output, "query")
    assert summary["request_id"] == response.headers["X-Request-ID"]
    assert (summary["mode"], summary["top_k"], summary["outcome"]) == ("hybrid", 3, outcome)
    assert summary["source_count"] == 1 and summary["timings_s"] == stages


@pytest.mark.parametrize("stream", [False, True])
def test_error_trace_is_private(api, output, stream):
    client, service = api
    _, headers = account(client)
    error = RuntimeError("private diagnostic for hidden@example.invalid")
    if stream:
        service.stream_error = error
    else:
        service.error = error
    response = client.post("/api/query" + ("/stream" if stream else ""), headers=headers,
                           json={"question": "Private question?"})
    if stream:
        assert response.status_code == 200 and "Query could not be completed." in response.text
    else:
        assert response.status_code == 500 and response.json() == {"detail": "Internal server error."}
    summary, = records(output, "query")
    assert summary["outcome"] == "error"
    trace, = records(output, "exception")
    assert trace["request_id"] == response.headers["X-Request-ID"]
    assert "RuntimeError" in json.dumps(trace) and "test_api.py" in json.dumps(trace)
    for private in (str(error), "hidden@example.invalid", "Private question?", headers["Authorization"].split()[1]):
        assert private not in output.getvalue() and private not in response.text
    assert "RuntimeError" not in response.text and "test_api.py" not in response.text


@pytest.mark.parametrize(("db_ok", "inference_ok"), [(True, True), (False, True), (True, False), (False, False)])
def test_readiness_and_liveness(api, db_ok, inference_ok):
    client, service = api
    ping = Mock(return_value=True)
    if not db_ok:
        ping.side_effect = RuntimeError("private connection detail")
    service.store = SimpleNamespace(ping=ping)
    service.nim = SimpleNamespace(settings=NimSettings(
        api_key="test-value", llm_model="chat" if inference_ok else "", embedding_model="embed", reranking_model="rank"))
    assert client.get("/api/health").status_code == 200
    ping.assert_not_called()
    response = client.get("/api/ready")
    ping.assert_called_once_with()
    if db_ok and inference_ok:
        assert response.status_code == 200 and response.json() == {"status": "ready"}
    else:
        assert response.status_code == 503
        assert response.json() == {"status": "not_ready", "checks": {"neo4j": db_ok, "inference": inference_ok}}


def test_store_ping_executes_trivial_query():
    store = Neo4jStore.__new__(Neo4jStore)
    store.driver = Mock()
    store.driver.execute_query.return_value = ([{"ok": 1}], None, None)
    assert store.ping() is True
    store.driver.execute_query.assert_called_once_with("RETURN 1 AS ok", {}, database_="neo4j")


@pytest.mark.parametrize("level", [None, "DEBUG"])
def test_production_logging_stdout_and_privacy(level):
    script = """
import logging
from uvicorn import Config
from backend.observability import configure_logging

Config(None)
configure_logging()
logger = logging.getLogger("ragify")
logger.info("access")
logger.debug("query")
logging.getLogger("uvicorn.access").info('%s - "%s %s HTTP/%s" %d', "ip", "GET", "/private-file", "1.1", 200)
logging.getLogger("httpx").info("GET https://example.invalid/private-file")
logging.getLogger("neo4j").debug("query parameter: private-file")
"""
    env = {"RAGIFY_LOG_LEVEL": level} if level else {}
    result = subprocess.run([sys.executable, "-c", script], cwd=Path(__file__).resolve().parents[1],
                            env=env, capture_output=True, text=True, check=True)
    assert "private-file" not in result.stdout + result.stderr
    rows = [json.loads(line) for line in result.stdout.splitlines()]
    emitted = [row for row in rows if row["logger"] == "ragify"]
    assert [row["level"] for row in emitted] == (["INFO", "DEBUG"] if level else ["INFO"])
    assert all({"ts", "level", "logger", "msg", "request_id"} <= row.keys() for row in rows)
