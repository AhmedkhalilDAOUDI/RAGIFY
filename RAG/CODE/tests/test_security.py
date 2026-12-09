"""Offline security contracts at the HTTP boundary."""

from datetime import datetime, timedelta, timezone
from hashlib import sha256
from unittest.mock import Mock, call

from fastapi.testclient import TestClient
from neo4j.exceptions import ServiceUnavailable
import pytest

from backend.api import create_app
from backend.api.auth import InMemoryUserStore
from backend.api.settings import ApiSettings
from backend.nim.client import NimUnavailableError
from ingestion import IngestionSettings
from pipeline.service import RagPipeline
from tests.test_api import FakeService, account, event_items
from tests.test_indexing import FakeNim, FakeStore
from tests.test_ingestion import docx, pdf


def test_every_protected_route_requires_a_current_bearer():
    users = InMemoryUserStore()
    app = create_app(FakeService(), users, ApiSettings(allow_registration=True))
    client = TestClient(app)
    owner, valid = account(client)
    _, revoked = account(client, "former")
    assert client.post("/api/auth/logout", headers=revoked).status_code == 200
    expired = "expired-session-fixture"
    public = {("POST", "/api/auth/register"), ("POST", "/api/auth/login"), ("GET", "/api/health"),
              ("GET", "/api/ready")}  # probes: booleans only, no data
    docs = {app.openapi_url, app.docs_url, app.redoc_url, app.swagger_ui_oauth2_redirect_url}
    for route in app.routes:
        for method in route.methods:
            if (method, route.path) in public or (route.path in docs and method in {"GET", "HEAD"}):
                continue
            path = route.url_path_for(route.name, **{key: "1" for key in route.param_convertors})
            body = {}
            if (method, route.path) == ("POST", "/api/documents"):
                body = {"files": {"file": ("note.txt", b"Note")}}
            elif route.path in {"/api/query", "/api/query/stream"}:
                body = {"json": {"question": "What?"}}
            users.save_session(sha256(expired.encode()).hexdigest(), owner,
                               datetime.now(timezone.utc) - timedelta(seconds=1))
            for headers in ({}, {"Authorization": "Bearer"}, {"Authorization": valid["Authorization"].replace("Bearer ", "Basic ", 1)},
                            {"Authorization": "Bearer unknown"}, {"Authorization": f"Bearer {expired}"}, revoked):
                response = client.request(method, str(path), headers=headers, **body)
                assert response.status_code == 401, (method, route.path)
                assert response.headers["WWW-Authenticate"] == "Bearer"
                assert response.json() == {"detail": "Authentication required."}


def test_session_store_receives_only_the_token_digest():
    users = Mock(wraps=InMemoryUserStore())
    client = TestClient(create_app(FakeService(), users, ApiSettings(allow_registration=True)))
    owner, headers = account(client)
    digest = sha256(headers["Authorization"].split()[1].encode()).hexdigest()
    users.save_session.assert_called_once()
    stored_hash, stored_owner, expires = users.save_session.call_args.args
    assert (stored_hash, stored_owner) == (digest, owner)
    assert expires > datetime.now(timezone.utc)
    assert client.get("/api/auth/me", headers=headers).status_code == 200
    assert client.post("/api/auth/logout", headers=headers).status_code == 200
    assert client.get("/api/auth/me", headers=headers).status_code == 401
    assert users.get_session.call_args_list == [call(digest)] * 3
    users.delete_session.assert_called_once_with(digest)


def test_registration_gate_and_credential_limits(monkeypatch):
    monkeypatch.setenv("RAGIFY_ALLOW_REGISTRATION", "false")
    users = InMemoryUserStore()
    client = TestClient(create_app(FakeService(), users, ApiSettings.from_env()))
    response = client.post("/api/auth/register", json={"username": "alice", "password": "correct horse"})
    assert response.status_code == 403 and response.json() == {"detail": "Registration disabled."}
    monkeypatch.setenv("RAGIFY_ALLOW_REGISTRATION", "true")
    client = TestClient(create_app(FakeService(), users, ApiSettings.from_env()))
    for username, password in (("alice", "short"), ("alice", "x" * 129), ("x" * 65, "correct horse")):
        response = client.post("/api/auth/register", json={"username": username, "password": password})
        assert response.status_code == 422
        assert users.get_user_by_username(username) is None


def test_query_rate_limit_is_shared_between_routes_and_scoped_to_account():
    service = FakeService()
    client = TestClient(create_app(service, InMemoryUserStore(),
                                  ApiSettings(allow_registration=True, rate_capacity=1, rate_per_minute=0.01)))
    _, alice = account(client)
    _, bob = account(client, "bob")
    question = {"question": "What?"}
    assert client.post("/api/query", headers=alice, json=question).status_code == 200
    for path in ("/api/query", "/api/query/stream"):
        response = client.post(path, headers=alice, json=question)
        assert response.status_code == 429 and response.json() == {"detail": "Rate limit exceeded."}
        assert int(response.headers["Retry-After"]) > 0
    assert [c[0] for c in service.calls] == ["query"]
    assert client.post("/api/query", headers=bob, json=question).status_code == 200


@pytest.mark.parametrize("path", ["/api/query", "/api/query/stream"])
def test_query_input_limits(path):
    service = FakeService()
    client = TestClient(create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True, max_question_chars=5)))
    _, headers = account(client)
    for body in ({"question": "123456"}, {"mode": "other"}, {"top_k": 0}, {"top_k": 201, "candidates": 201}):
        response = client.post(path, headers=headers, json={"question": "12345", **body})
        assert response.status_code == 422
    assert service.calls == []
    assert client.post(path, headers=headers, json={"question": "12345", "top_k": 1}).status_code == 200


@pytest.fixture
def upload_api():
    store = FakeStore()
    store.list_documents = lambda owner: []
    store.chunk_texts = lambda owner: []
    client = TestClient(create_app(RagPipeline(store, FakeNim()), InMemoryUserStore(), ApiSettings(allow_registration=True)))
    _, headers = account(client)
    return client, headers, store


@pytest.mark.parametrize(("name", "data", "detail"), [
    ("memo.bin", b"memo", "Unsupported file type. Use PDF, DOCX, Markdown, or TXT."),
    ("memo.pdf", b"memo", "The file content does not match its PDF extension."),
    ("memo.pdf", pdf(encrypted=True), "Encrypted PDFs are not supported."),
    ("memo.pdf", b"%PDF-1.7\n", "The PDF could not be read."),
], ids=["extension", "content", "encrypted", "malformed"])
def test_upload_validation_errors(upload_api, name, data, detail):
    client, headers, store = upload_api
    response = client.post("/api/documents", headers=headers, files={"file": (name, data)})
    assert response.status_code == 400 and response.json() == {"detail": detail}
    assert store.docs == {}


def test_docx_expansion_rejected_before_storage(upload_api, monkeypatch):
    client, headers, store = upload_api
    # Exercise the real expansion guard with an ordinary document and a small budget.
    monkeypatch.setattr("retrieval.indexing.IngestionSettings", lambda: IngestionSettings(max_docx_uncompressed_bytes=1024))
    response = client.post("/api/documents", headers=headers, files={"file": ("memo.docx", docx())})
    assert response.status_code == 400 and response.json() == {"detail": "The DOCX expands beyond the safety limit."}
    assert store.docs == {}


@pytest.mark.parametrize("name", ["../memo.txt", "..\\memo.txt", "me\x7fmo.txt"], ids=["parent", "backslash", "control"])
def test_upload_rejects_unsafe_filename(upload_api, name):
    client, headers, store = upload_api
    response = client.post("/api/documents", headers=headers, files={"file": (name, b"memo")})
    assert response.status_code == 400 and response.json() == {"detail": "Invalid upload filename."}
    assert store.docs == {}


def test_upload_accepts_plain_unicode_filename(upload_api):
    client, headers, store = upload_api
    name = "Résumé 2026.txt"
    response = client.post("/api/documents", headers=headers, files={"file": (name, b"memo")})
    assert response.status_code == 200
    (stored,) = store.docs.values()
    assert stored[0].filename == name


@pytest.mark.parametrize(("exception", "status", "detail"), [
    (NimUnavailableError, 503, "Inference service unavailable."),
    (ServiceUnavailable, 500, "Internal server error."),
    (RuntimeError, 500, "Internal server error."),
])
def test_errors_are_generic_in_json_and_stream(exception, status, detail):
    service = FakeService()
    client = TestClient(create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True)))
    _, headers = account(client)
    diagnostic = "diagnostic at /private/example/config RAGIFY_SESSION_HOURS=12"
    service.error = service.stream_error = exception(diagnostic)
    question = {"question": "What?"}
    response = client.post("/api/query", headers=headers, json=question)
    assert response.status_code == status and response.json() == {"detail": detail}
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert response.headers["X-Frame-Options"] == "DENY"
    stream = client.post("/api/query/stream", headers=headers, json=question)
    assert stream.status_code == 200
    assert event_items(stream)[-1] == ("error", {"detail": "Query could not be completed."})
    for fragment in ("diagnostic", "/private/example", "RAGIFY_SESSION_HOURS", "Traceback"):
        assert fragment not in stream.text


def test_security_headers_and_cors_on_allowed_and_denied_requests():
    allowed = "https://app.example"
    client = TestClient(create_app(FakeService(), InMemoryUserStore(), ApiSettings(allowed_origins=(allowed,))))
    for origin, permitted in ((allowed, True), ("https://other.example", False)):
        headers = {"Origin": origin}
        preflight = client.options("/api/query", headers={**headers, "Access-Control-Request-Method": "POST",
                                                          "Access-Control-Request-Headers": "authorization"})
        assert preflight.status_code == (200 if permitted else 400)
        success = client.get("/api/health", headers=headers)
        error = client.get("/api/auth/me", headers=headers)
        assert success.status_code == 200 and error.status_code == 401
        for response in (success, error, preflight):
            assert response.headers.get("access-control-allow-origin") == (origin if permitted else None)
            assert response.headers["X-Content-Type-Options"] == "nosniff"
            assert response.headers["Referrer-Policy"] == "no-referrer"
            assert response.headers["X-Frame-Options"] == "DENY"


def test_wildcard_cors_does_not_grant_credentials():
    client = TestClient(create_app(FakeService(), InMemoryUserStore(), ApiSettings(allowed_origins=("*",))))
    origin = {"Origin": "https://app.example"}
    response = client.get("/api/health", headers=origin)
    preflight = client.options("/api/query", headers={**origin, "Access-Control-Request-Method": "POST",
                                                      "Access-Control-Request-Headers": "authorization"})
    for result in (response, preflight):
        assert result.status_code == 200
        assert result.headers["access-control-allow-origin"] == "*"
        assert "access-control-allow-credentials" not in result.headers
