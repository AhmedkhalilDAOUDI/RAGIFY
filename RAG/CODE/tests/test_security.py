"""Offline security contracts at the HTTP boundary."""


from fastapi.testclient import TestClient
from neo4j.exceptions import ServiceUnavailable
import pytest

from backend.api import create_app
from backend.api.settings import ApiSettings
from backend.nim.client import NimUnavailableError
from ingestion import IngestionSettings
from pipeline.service import RagPipeline
from tests.test_api import FakeService, account, event_items
from tests.test_indexing import FakeNim, FakeStore
from tests.test_ingestion import docx, pdf


def test_no_account_routes_and_no_credentials_accepted():
    app = create_app(FakeService(), ApiSettings())
    assert not any(route.path.startswith("/api/auth") for route in app.routes)
    client = TestClient(app)
    # A bearer header is ignored, not trusted: the workspace is the same with or without one.
    assert client.get("/api/documents", headers={"Authorization": "Bearer forged"}).json() == client.get("/api/documents").json()


def test_query_rate_limit_is_shared_between_routes_and_scoped_to_address():
    service = FakeService()
    client = TestClient(create_app(service,
                                  ApiSettings(rate_capacity=1, rate_per_minute=0.01)), client=("198.51.100.1", 50000))
    other = TestClient(client.app, client=("198.51.100.2", 50000))
    _, alice = account(client)
    question = {"question": "What?"}
    assert client.post("/api/query", headers=alice, json=question).status_code == 200
    for path in ("/api/query", "/api/query/stream"):
        response = client.post(path, headers=alice, json=question)
        assert response.status_code == 429 and response.json() == {"detail": "Rate limit exceeded."}
        assert int(response.headers["Retry-After"]) > 0
    assert [c[0] for c in service.calls] == ["query"]
    assert other.post("/api/query", json=question).status_code == 200


@pytest.mark.parametrize("path", ["/api/query", "/api/query/stream"])
def test_query_input_limits(path):
    service = FakeService()
    client = TestClient(create_app(service, ApiSettings(max_question_chars=5)))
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
    client = TestClient(create_app(RagPipeline(store, FakeNim()), ApiSettings()))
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
    client = TestClient(create_app(service, ApiSettings()))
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
    client = TestClient(create_app(FakeService(), ApiSettings(allowed_origins=(allowed,))))
    for origin, permitted in ((allowed, True), ("https://other.example", False)):
        headers = {"Origin": origin}
        preflight = client.options("/api/query", headers={**headers, "Access-Control-Request-Method": "POST",
                                                          "Access-Control-Request-Headers": "authorization"})
        assert preflight.status_code == (200 if permitted else 400)
        success = client.get("/api/health", headers=headers)
        error = client.get("/api/graph/entities/missing", headers=headers)
        assert success.status_code == 200 and error.status_code == 404
        for response in (success, error, preflight):
            assert response.headers.get("access-control-allow-origin") == (origin if permitted else None)
            assert response.headers["X-Content-Type-Options"] == "nosniff"
            assert response.headers["Referrer-Policy"] == "no-referrer"
            assert response.headers["X-Frame-Options"] == "DENY"


def test_wildcard_cors_does_not_grant_credentials():
    client = TestClient(create_app(FakeService(), ApiSettings(allowed_origins=("*",))))
    origin = {"Origin": "https://app.example"}
    response = client.get("/api/health", headers=origin)
    preflight = client.options("/api/query", headers={**origin, "Access-Control-Request-Method": "POST",
                                                      "Access-Control-Request-Headers": "authorization"})
    for result in (response, preflight):
        assert result.status_code == 200
        assert result.headers["access-control-allow-origin"] == "*"
        assert "access-control-allow-credentials" not in result.headers
