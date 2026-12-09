"""HTTP contract tests with a process-local fake pipeline."""

from dataclasses import replace

from datetime import datetime, timedelta, timezone
import hashlib
import json
import threading

from fastapi.testclient import TestClient
import pytest

from backend.api import create_app
from backend.api.auth import InMemoryUserStore
from backend.api.settings import ApiSettings
from backend.nim.client import ChatResult, NimAuthError, NimRateLimitError, NimUnavailableError
from generation.citations import parse_citations
from generation.context import Candidate, Source
from generation.generate import AnswerResult
from ingestion.validation import IngestionError
from pipeline.contracts import QueryEvent, QueryResult, RetrievedChunk
from retrieval.indexing import IndexingReport
from tests.test_pipeline import CHUNKS, make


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
    users = InMemoryUserStore()
    client = TestClient(create_app(service, users, ApiSettings(allow_registration=True)))
    return client, service, users


def account(client, username="alice"):
    registered = client.post("/api/auth/register", json={"username": username, "password": "correct horse"})
    assert registered.status_code == 201
    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
    assert login.status_code == 200
    return registered.json()["id"], {"Authorization": f"Bearer {login.json()['access_token']}"}


def event_items(response):
    return [(block.split("\n")[0][7:], json.loads(block.split("\n")[1][6:]))
            for block in response.text.strip().split("\n\n")]


def test_auth_flow_and_expiry(api):
    client, _, users = api
    owner, headers = account(client)
    assert client.get("/api/auth/me", headers=headers).json() == {"id": owner, "username": "alice"}
    assert client.post("/api/auth/login", json={"username": "alice", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
    assert client.post("/api/auth/login", json={"username": "missing", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
    token = headers["Authorization"].split()[1]
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    assert token not in users._sessions and token_hash in users._sessions
    users.save_session(token_hash, owner, datetime.now(timezone.utc) - timedelta(seconds=1))
    assert client.get("/api/auth/me", headers=headers).status_code == 401
    _, headers = account_login(client)
    assert client.post("/api/auth/logout", headers=headers).status_code == 200
    assert client.get("/api/auth/me", headers=headers).status_code == 401


def account_login(client, username="alice"):
    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
    return login.json()["access_token"], {"Authorization": f"Bearer {login.json()['access_token']}"}


def test_owner_isolation_and_upload(api):
    client, service, _ = api
    alice, a = account(client)
    bob, b = account(client, "bob")
    uploaded = client.post("/api/documents", headers=a, files={"file": ("memo.txt", b"fact")})
    assert uploaded.status_code == 200 and uploaded.json()["doc_id"] == "doc-1"
    assert service.calls[-1] == ("index", alice, b"fact", "memo.txt")
    assert client.get("/api/documents", headers=b).json() == []
    assert client.delete("/api/documents/doc-1", headers=b).status_code == 404
    assert client.post("/api/query", headers=b, json={"question": "A question?"}).status_code == 200
    assert service.calls[-1][1] == bob
    assert client.get("/api/documents", headers=a).json()[0]["doc_id"] == "doc-1"
    assert client.delete("/api/documents/doc-1", headers=a).status_code == 200


@pytest.mark.parametrize("path", ["/api/query", "/api/query/stream"])
def test_queries_keep_another_owners_passages_private(path, monkeypatch):
    pipeline, _, _ = make()
    client = TestClient(create_app(pipeline, InMemoryUserStore(), ApiSettings(allow_registration=True)))
    owner, alice = account(client)
    _, bob = account(client, "bob")
    passage = "The stocktake contains twelve private entries."
    monkeypatch.setitem(CHUNKS, owner, {"private-chunk": (passage, 0.9)})
    body = {"question": "How many entries are in the stocktake?", "mode": "hybrid", "research": True}

    for headers, expected in ((alice, [passage]), (bob, [])):
        response = client.post(path, headers=headers, json=body)
        assert response.status_code == 200
        if path.endswith("/stream"):
            events = event_items(response)
            kind, chunks = events[0]
            assert kind == "retrieved" and [chunk["text"] for chunk in chunks] == expected
            kind, result = events[-1]
            assert kind == "final"
        else:
            result = response.json()
        assert [chunk["text"] for chunk in result["retrieved"]] == expected
        assert [source["candidate"]["text"] for source in result["sources"]] == expected
        if not expected:
            assert result["insufficient_evidence"]
            for private_value in (passage, "private-chunk", "doc-" + owner):
                assert private_value not in response.text


def test_health_rejects_writes(api):
    client, _, _ = api
    response = client.post("/api/health")
    assert response.status_code == 405 and "GET" in response.headers["Allow"]


def test_upload_limit_and_ingestion_error(api):
    client, service, users = api
    _, headers = account(client)
    limited = TestClient(create_app(service, users, ApiSettings(max_upload_bytes=3)))
    response = limited.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abcd")})
    assert response.status_code == 413 and response.json() == {"detail": "File exceeds the size limit."}
    assert not any(call[0] == "index" for call in service.calls)
    service.error = IngestionError("Unsupported file type.")
    response = client.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abc")})
    assert response.status_code == 400 and response.json() == {"detail": "Unsupported file type."}


def test_document_cap_is_per_account_and_checked_before_reading(api, monkeypatch):
    client, service, users = api
    alice, headers = account(client)
    _, other_headers = account(client, "bob")
    capped = TestClient(create_app(service, users, ApiSettings(max_documents_per_user=1)))
    assert capped.post("/api/documents", headers=headers, files={"file": ("first.txt", b"first")}).status_code == 200
    assert capped.post("/api/documents", headers=other_headers, files={"file": ("other.txt", b"other")}).status_code == 200

    async def fail_read(*_args, **_kwargs):
        pytest.fail("upload body was read at the document cap")

    monkeypatch.setattr("starlette.datastructures.UploadFile.read", fail_read)
    response = capped.post("/api/documents", headers=headers, files={"file": ("second.txt", b"second")})
    assert response.status_code == 409 and response.json() == {"detail": "Document limit reached."}
    assert len(service.list_documents(alice)) == 1


def test_document_cap_and_banner_settings(monkeypatch):
    monkeypatch.delenv("RAGIFY_MAX_DOCUMENTS_PER_USER", raising=False)
    monkeypatch.delenv("RAGIFY_DEMO_BANNER", raising=False)
    assert ApiSettings.from_env().max_documents_per_user == 10
    assert ApiSettings.from_env().demo_banner is False
    monkeypatch.setenv("RAGIFY_MAX_DOCUMENTS_PER_USER", "2")
    monkeypatch.setenv("RAGIFY_DEMO_BANNER", "true")
    settings = ApiSettings.from_env()
    assert settings.max_documents_per_user == 2 and settings.demo_banner is True
    for invalid in ("0", "-1"):
        monkeypatch.setenv("RAGIFY_MAX_DOCUMENTS_PER_USER", invalid)
        with pytest.raises(ValueError, match="positive"):
            ApiSettings.from_env()


def test_upload_indexes_off_event_loop():
    service = FakeService()
    app = create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True))

    @app.get("/loop-thread")
    async def loop_thread():
        return {"thread_id": threading.get_ident()}

    with TestClient(app) as client:
        _, headers = account(client)
        loop_thread_id = client.get("/loop-thread").json()["thread_id"]
        response = client.post("/api/documents", headers=headers, files={"file": ("memo.txt", b"fact")})
    assert response.status_code == 200
    assert service.index_thread_id is not None and service.index_thread_id != loop_thread_id


def test_query_response_research_and_validation(api):
    client, service, _ = api
    _, headers = account(client)
    plain = client.post("/api/query", headers=headers, json={"question": "What?"})
    assert plain.status_code == 200
    data = plain.json()
    assert data["answer"] == "A fact [1]." and data["citations"]["coverage"] == 1.0
    assert data["citations"]["chunk_ids"] == ["chunk-1"] and data["citations"]["invalid_numbers"] == []
    assert data["retrieved"][0]["scores"]["bm25"] == 2.5
    assert data["sources"][0]["candidate"]["doc_id"] == "doc-1"
    assert data["timings_s"] == {"total": 0.2} and data["prompt_version"] == "v1" and data["model"] == "fake-model"
    assert "trace" not in data
    research = client.post("/api/query", headers=headers, json={"question": "What?", "research": True})
    assert research.json()["trace"]["bm25_terms"]["fact"] == 2.5
    for bad in ({"question": "?", "mode": "unknown"}, {"question": "?", "top_k": 50, "candidates": 3}, {"question": "  "}):
        assert client.post("/api/query", headers=headers, json=bad).status_code == 422
    assert service.calls[-1][0] == "query"  # invalid inputs never reach the service


def test_sse_order_reset_and_sanitized_error(api):
    client, service, _ = api
    _, headers = account(client)
    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "delta", "final"]
    assert events[2][1] == "token_budget" and "trace" not in events[-1][1]
    service.stream_error = RuntimeError("secret NVIDIA_API_KEY=abc")
    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "error"]
    assert "secret" not in str(events[-1]) and "stack" not in str(events[-1])


def test_rate_limit_health_cors_and_nim_errors(api):
    client, service, users = api
    _, headers = account(client)
    limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
    assert limited.post("/api/query", headers=headers, json={"question": "First?"}).status_code == 200
    response = limited.post("/api/query", headers=headers, json={"question": "Second?"})
    assert response.status_code == 429 and int(response.headers["Retry-After"]) > 0
    upload_limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("a.txt", b"a")}).status_code == 200
    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("b.txt", b"b")}).status_code == 429
    health = client.get("/api/health")
    assert health.json() == {"status": "ok", "demo_banner": False, "open_workspace": False, "max_upload_bytes": 25 * 1024 * 1024} and "secret" not in health.text.lower()
    assert TestClient(create_app(service, users, ApiSettings(demo_banner=True, max_upload_bytes=5 * 1024 * 1024))).get("/api/health").json() == {"status": "ok", "demo_banner": True, "open_workspace": False, "max_upload_bytes": 5 * 1024 * 1024}
    assert health.headers["X-Content-Type-Options"] == "nosniff"
    assert health.headers["Referrer-Policy"] == "no-referrer"
    assert health.headers["X-Frame-Options"] == "DENY"
    assert "access-control-allow-origin" not in client.get("/api/health", headers={"Origin": "https://evil.example"}).headers
    cors = TestClient(create_app(service, users, ApiSettings(allowed_origins=("https://allowed.example",))))
    assert cors.get("/api/health", headers={"Origin": "https://allowed.example"}).headers["access-control-allow-origin"] == "https://allowed.example"
    for exc, status in ((NimAuthError("private key"), 502), (NimRateLimitError("private key"), 503), (NimUnavailableError("private key"), 503)):
        service.error = exc
        response = client.post("/api/query", headers=headers, json={"question": "What?"})
        assert response.status_code == status and "private key" not in response.text
    service.error = RuntimeError("private key")
    response = client.post("/api/query", headers=headers, json={"question": "What?"})
    assert response.status_code == 500 and "private key" not in response.text
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_settings_defaults_and_registration_gate(monkeypatch):
    for key in ("RAGIFY_ALLOW_REGISTRATION", "RAGIFY_ALLOWED_ORIGINS", "RAGIFY_SESSION_HOURS",
                "RAGIFY_LOGIN_RATE_CAPACITY", "RAGIFY_LOGIN_RATE_PER_MINUTE"):
        monkeypatch.delenv(key, raising=False)
    settings = ApiSettings.from_env()
    assert not settings.allow_registration and settings.allowed_origins == () and settings.session_hours == 12
    assert settings.login_rate_capacity == 10 and settings.login_rate_per_minute == 5
    client = TestClient(create_app(FakeService(), InMemoryUserStore(), settings))
    assert client.post("/api/auth/register", json={"username": "alice", "password": "correct horse"}).status_code == 403


def test_login_rate_limit_by_username_across_ips_and_unknown_users(monkeypatch):
    app = create_app(FakeService(), InMemoryUserStore(), ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
    first_ip = TestClient(app, client=("198.51.100.1", 50000))
    second_ip = TestClient(app, client=("198.51.100.2", 50000))
    body = {"username": "Missing", "password": "wrong password"}
    assert first_ip.post("/api/auth/login", json=body).status_code == 401
    assert second_ip.post("/api/auth/login", json={**body, "username": "missing"}).status_code == 401
    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
    blocked = first_ip.post("/api/auth/login", json=body)
    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
    assert blocked.json() == {"detail": "Rate limit exceeded."}


def test_login_rate_limit_by_ip_across_usernames_before_verification(monkeypatch):
    users = InMemoryUserStore()
    users.create_user("alice", "correct horse")
    users.create_user("bob", "correct horse")
    app = create_app(FakeService(), users, ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
    same_ip = TestClient(app, client=("198.51.100.3", 50000))
    assert same_ip.post("/api/auth/login", json={"username": "alice", "password": "correct horse"}).status_code == 200
    assert same_ip.post("/api/auth/login", json={"username": "bob", "password": "wrong password"}).status_code == 401
    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
    blocked = same_ip.post("/api/auth/login", json={"username": "unknown", "password": "wrong password"})
    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
    assert blocked.json() == {"detail": "Rate limit exceeded."}


def test_login_rate_settings_from_env(monkeypatch):
    monkeypatch.setenv("RAGIFY_LOGIN_RATE_CAPACITY", "3")
    monkeypatch.setenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "1.5")
    settings = ApiSettings.from_env()
    assert settings.login_rate_capacity == 3 and settings.login_rate_per_minute == 1.5


def test_unavailable_mode_returns_409_and_safe_stream_error(api):
    from pipeline.contracts import ModeUnavailable
    client, service, _ = api
    _, headers = account(client)
    service.error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
    r = client.post("/api/query", json={"question": "q", "mode": "graphrag"}, headers=headers)
    assert r.status_code == 409 and r.json() == {"detail": "graphrag mode needs the knowledge-graph index"}
    service.stream_error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
    items = event_items(client.post("/api/query/stream", json={"question": "q", "mode": "graphrag"}, headers=headers))
    assert items[-1] == ("error", {"detail": "graphrag mode needs the knowledge-graph index"})


@pytest.mark.parametrize("failure", ["stream_error", "token_budget"])
def test_technical_generation_failure_is_an_error_not_a_refusal(api, monkeypatch, failure):
    client, service, _ = api
    _, headers = account(client)
    original = service._result

    def failed(question, settings):
        base = original(question, settings)
        answer = replace(base.answer, text="INSUFFICIENT_EVIDENCE The model response could not be completed.",
                         insufficient_evidence=True, failure=failure)
        return replace(base, answer=answer)

    monkeypatch.setattr(service, "_result", failed)
    response = client.post("/api/query", headers=headers, json={"question": "What?"})
    assert response.status_code == 502 and "INSUFFICIENT_EVIDENCE" not in response.text
    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
    assert events[-1][0] == "error" and "final" not in [kind for kind, _ in events]


def test_outage_during_citation_correction_reaches_client_as_error_not_success(monkeypatch):
    pipeline, _, nim = make()
    client = TestClient(create_app(pipeline, InMemoryUserStore(), ApiSettings(allow_registration=True)))
    owner, alice = account(client)
    monkeypatch.setitem(CHUNKS, owner, {"boiler": ("The boiler is serviced every 23 days.", 0.9)})
    state = {"n": 0}

    def chat(messages, model=None, max_tokens=1024):
        state["n"] += 1
        if state["n"] > 1:
            raise NimUnavailableError("down", 503)
        return ChatResult("Every 23 days.", {}, None, "stop", 0)

    def chat_stream(messages, model=None, max_tokens=1024):
        state["n"] += 1
        if state["n"] > 1:
            raise NimUnavailableError("down", 503)
        yield "Every 23 days."

    nim.chat, nim.chat_stream = chat, chat_stream
    body = {"question": "How often?", "mode": "hybrid"}
    assert client.post("/api/query", headers=alice, json=body).status_code == 502
    state["n"] = 0
    events = event_items(client.post("/api/query/stream", headers=alice, json=body))
    assert events[-1][0] == "error" and "final" not in [kind for kind, _ in events]


def test_open_workspace_needs_no_sign_in_and_reports_itself():
    service = FakeService()
    client = TestClient(create_app(service, InMemoryUserStore(), ApiSettings(open_workspace=True)))
    assert client.get("/api/health").json()["open_workspace"] is True
    home = client.get("/", follow_redirects=False)
    assert home.status_code == 307 and home.headers["location"] == "/workspace/"
    assert client.get("/api/auth/me").json()["username"] == "guest"
    assert client.post("/api/documents", files={"file": ("memo.txt", b"fact")}).status_code == 200
    assert client.post("/api/query", json={"question": "A question?"}).status_code == 200
    assert TestClient(create_app(service, InMemoryUserStore(), ApiSettings())).post(
        "/api/query", json={"question": "A question?"}).status_code == 401
