"""HTTP contract tests with a process-local fake pipeline."""

import json
import threading

from fastapi.testclient import TestClient
import pytest

from backend.api import create_app
from backend.api.settings import ApiSettings
from backend.nim.client import NimAuthError, NimRateLimitError, NimUnavailableError
from generation.citations import parse_citations
from generation.context import Candidate, Source
from generation.generate import AnswerResult
from ingestion.validation import IngestionError
from pipeline.contracts import QueryEvent, QueryResult, RetrievedChunk
from retrieval.indexing import IndexingReport


class FakeService:
    def __init__(self):
        self.docs = {}
        self.calls = []
        self.error = None
        self.stream_error = None
        self.index_thread_id = None

    def index(self, owner, data, filename):
        self.index_thread_id = threading.get_ident()
        self.calls.append(("index", owner, data, filename))
        if self.error:
            raise self.error
        self.docs.setdefault(owner, {})["doc-1"] = {"doc_id": "doc-1", "title": filename}
        return IndexingReport("doc-1", filename, 1, 0, 1, False, [], {"total": 0.1})

    def list_documents(self, owner):
        self.calls.append(("list", owner))
        return list(self.docs.get(owner, {}).values())

    def delete_document(self, owner, doc_id):
        self.calls.append(("delete", owner, doc_id))
        return self.docs.get(owner, {}).pop(doc_id, None) is not None

    def graph_overview(self, owner, limit=150):
        return {"nodes": [], "edges": [], "stats": {"entities": 0, "relations": 0, "truncated": False}}

    def graph_entity(self, owner, ekey):
        return None

    def _result(self, question, settings):
        candidate = Candidate("chunk-1", "doc-1", "Document", 2, "Section", "A fact.", {"bm25": 2.5})
        sources = [Source(1, candidate)]
        citations = parse_citations("A fact [1].", sources)
        answer = AnswerResult(citations.text, citations, sources, [], False, {"total_tokens": 5}, 0.2, "v1", "fake-model")
        retrieved = [RetrievedChunk("chunk-1", "doc-1", "Document", 2, ("Section",), "A fact.", {"bm25": 2.5})]
        return QueryResult(question, settings.mode, answer, retrieved, {"total": 0.2}, {"bm25_terms": {"fact": 2.5}})

    def query(self, owner, question, settings):
        self.calls.append(("query", owner, question, settings))
        if self.error:
            raise self.error
        return self._result(question, settings)

    def query_stream(self, owner, question, settings):
        self.calls.append(("stream", owner, question, settings))
        result = self._result(question, settings)
        yield QueryEvent("retrieved", result.retrieved)
        yield QueryEvent("delta", "partial")
        yield QueryEvent("reset", "token_budget")
        if self.stream_error:
            raise self.stream_error
        yield QueryEvent("delta", "A fact [1].")
        yield QueryEvent("final", result)


@pytest.fixture
def api():
    service = FakeService()
    client = TestClient(create_app(service, ApiSettings()))
    return client, service


def event_items(response):
    return [(block.split("\n")[0][7:], json.loads(block.split("\n")[1][6:]))
            for block in response.text.strip().split("\n\n")]


def test_local_owner_and_removed_auth_routes(api, monkeypatch):
    client, service = api
    assert client.get("/api/documents").status_code == 200
    assert service.calls[-1] == ("list", "local")
    for method, path in (("post", "register"), ("post", "login"), ("post", "logout"), ("get", "me")):
        assert getattr(client, method)(f"/api/auth/{path}").status_code in (404, 405)
    monkeypatch.setenv("RAGIFY_OWNER_ID", "chosen-owner")
    custom = TestClient(create_app(service, ApiSettings.from_env()))
    assert custom.get("/api/documents").status_code == 200
    assert service.calls[-1] == ("list", "chosen-owner")


def test_local_owner_and_upload(api):
    client, service = api
    uploaded = client.post("/api/documents", files={"file": ("memo.txt", b"fact")})
    assert uploaded.status_code == 200 and uploaded.json()["doc_id"] == "doc-1"
    assert service.calls[-1] == ("index", "local", b"fact", "memo.txt")
    assert client.get("/api/documents").json()[0]["doc_id"] == "doc-1"
    assert client.post("/api/query", json={"question": "A question?"}).status_code == 200
    assert service.calls[-1][1] == "local"
    assert client.delete("/api/documents/doc-1").status_code == 200


def test_upload_limit_and_ingestion_error(api):
    client, service = api
    limited = TestClient(create_app(service, ApiSettings(max_upload_bytes=3)))
    assert limited.post("/api/documents", files={"file": ("x.txt", b"abcd")}).status_code == 413
    assert not service.calls
    service.error = IngestionError("Unsupported file type.")
    response = client.post("/api/documents", files={"file": ("x.txt", b"abc")})
    assert response.status_code == 400 and response.json() == {"detail": "Unsupported file type."}


def test_upload_indexes_off_event_loop():
    service = FakeService()
    app = create_app(service, ApiSettings())

    @app.get("/loop-thread")
    async def loop_thread():
        return {"thread_id": threading.get_ident()}

    with TestClient(app) as client:
        loop_thread_id = client.get("/loop-thread").json()["thread_id"]
        response = client.post("/api/documents", files={"file": ("memo.txt", b"fact")})
    assert response.status_code == 200
    assert service.index_thread_id is not None and service.index_thread_id != loop_thread_id


def test_query_response_research_and_validation(api):
    client, service = api
    plain = client.post("/api/query", json={"question": "What?"})
    assert plain.status_code == 200
    data = plain.json()
    assert data["answer"] == "A fact [1]." and data["citations"]["coverage"] == 1.0
    assert data["citations"]["chunk_ids"] == ["chunk-1"] and data["citations"]["invalid_numbers"] == []
    assert data["retrieved"][0]["scores"]["bm25"] == 2.5
    assert data["sources"][0]["candidate"]["doc_id"] == "doc-1"
    assert data["timings_s"] == {"total": 0.2} and data["prompt_version"] == "v1" and data["model"] == "fake-model"
    assert "trace" not in data
    research = client.post("/api/query", json={"question": "What?", "research": True})
    assert research.json()["trace"]["bm25_terms"]["fact"] == 2.5
    for bad in ({"question": "?", "mode": "unknown"}, {"question": "?", "top_k": 50, "candidates": 3}, {"question": "  "}):
        assert client.post("/api/query", json=bad).status_code == 422
    assert service.calls[-1][0] == "query"  # invalid inputs never reach the service


def test_sse_order_reset_and_sanitized_error(api):
    client, service = api
    events = event_items(client.post("/api/query/stream", json={"question": "What?"}))
    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "delta", "final"]
    assert events[2][1] == "token_budget" and "trace" not in events[-1][1]
    service.stream_error = RuntimeError("secret NVIDIA_API_KEY=abc")
    events = event_items(client.post("/api/query/stream", json={"question": "What?"}))
    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "error"]
    assert "secret" not in str(events[-1]) and "stack" not in str(events[-1])


def test_rate_limit_health_cors_and_nim_errors(api):
    client, service = api
    limited = TestClient(create_app(service, ApiSettings(rate_capacity=1, rate_per_minute=1)))
    assert limited.post("/api/query", json={"question": "First?"}).status_code == 200
    response = limited.post("/api/query", json={"question": "Second?"})
    assert response.status_code == 429 and int(response.headers["Retry-After"]) > 0
    upload_limited = TestClient(create_app(service, ApiSettings(rate_capacity=1, rate_per_minute=1)))
    assert upload_limited.post("/api/documents", files={"file": ("a.txt", b"a")}).status_code == 200
    assert upload_limited.post("/api/documents", files={"file": ("b.txt", b"b")}).status_code == 429
    health = client.get("/api/health")
    assert health.json() == {"status": "ok"} and "secret" not in health.text.lower()
    assert health.headers["X-Content-Type-Options"] == "nosniff"
    assert health.headers["Referrer-Policy"] == "no-referrer"
    assert health.headers["X-Frame-Options"] == "DENY"
    assert "access-control-allow-origin" not in client.get("/api/health", headers={"Origin": "https://evil.example"}).headers
    cors = TestClient(create_app(service, ApiSettings(allowed_origins=("https://allowed.example",))))
    assert cors.get("/api/health", headers={"Origin": "https://allowed.example"}).headers["access-control-allow-origin"] == "https://allowed.example"
    for exc, status in ((NimAuthError("private key"), 502), (NimRateLimitError("private key"), 503), (NimUnavailableError("private key"), 503)):
        service.error = exc
        response = client.post("/api/query", json={"question": "What?"})
        assert response.status_code == status and "private key" not in response.text
    service.error = RuntimeError("private key")
    response = client.post("/api/query", json={"question": "What?"})
    assert response.status_code == 500 and "private key" not in response.text
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_settings_defaults(monkeypatch):
    monkeypatch.delenv("RAGIFY_OWNER_ID", raising=False)
    monkeypatch.delenv("RAGIFY_ALLOWED_ORIGINS", raising=False)
    settings = ApiSettings.from_env()
    assert settings.owner_id == "local" and settings.allowed_origins == ()
    with pytest.raises(ValueError, match="positive"):
        ApiSettings(owner_id="")


def test_rate_limit_uses_client_host():
    app = create_app(FakeService(), ApiSettings(rate_capacity=1, rate_per_minute=0.01))
    first = TestClient(app, client=("198.51.100.1", 50000))
    second = TestClient(app, client=("198.51.100.2", 50000))
    assert first.post("/api/query", json={"question": "First?"}).status_code == 200
    blocked = first.post("/api/query", json={"question": "Second?"})
    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
    assert second.post("/api/query", json={"question": "Third?"}).status_code == 200


def test_unavailable_mode_returns_409_and_safe_stream_error(api):
    from pipeline.contracts import ModeUnavailable
    client, service = api
    service.error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
    r = client.post("/api/query", json={"question": "q", "mode": "graphrag"})
    assert r.status_code == 409 and r.json() == {"detail": "graphrag mode needs the knowledge-graph index"}
    service.stream_error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
    items = event_items(client.post("/api/query/stream", json={"question": "q", "mode": "graphrag"}))
    assert items[-1] == ("error", {"detail": "graphrag mode needs the knowledge-graph index"})
