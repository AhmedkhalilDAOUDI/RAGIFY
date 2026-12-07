# Codex result: p5-api

## Codex final message
**Review round 1 fixed.** Upload indexing now runs in a threadpool after the bounded read. Login now checks separate client IP and casefolded username limits before password verification; successful attempts also consume capacity.

Added tests for the indexing thread, both login limits, unknown usernames, and `Retry-After`. The full suite passed: **97 passed, 4 skipped**. The updated handoff is [p5-api.handoff.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p5-api/agent-out/p5-api.handoff.md).

The four skipped tests require live Neo4j. Login limits remain process-local and need shared storage for multi-worker deployment.

Codex session ID: 01a23782-64f9-79c3-9db0-1572a5bbcd78
Resume in Codex: codex resume 01a23782-64f9-79c3-9db0-1572a5bbcd78

## Diff vs main
```diff
 RAG/CODE/backend/api/__init__.py  |   5 +
 RAG/CODE/backend/api/app.py       | 167 +++++++++++++++++++++++++
 RAG/CODE/backend/api/auth.py      | 116 +++++++++++++++++
 RAG/CODE/backend/api/ratelimit.py |  25 ++++
 RAG/CODE/backend/api/schemas.py   |  16 +++
 RAG/CODE/backend/api/settings.py  |  36 ++++++
 RAG/CODE/tests/test_api.py        | 257 ++++++++++++++++++++++++++++++++++++++
 RAG/CODE/tests/test_auth.py       |  56 +++++++++
 agent-out/p5-api.handoff.md       |  20 +++
 9 files changed, 698 insertions(+)
diff --git a/RAG/CODE/backend/api/__init__.py b/RAG/CODE/backend/api/__init__.py
new file mode 100644
index 0000000..d60ff67
--- /dev/null
+++ b/RAG/CODE/backend/api/__init__.py
@@ -0,0 +1,5 @@
+"""HTTP API for RAGIFY."""
+
+from .app import create_app
+
+__all__ = ["create_app"]
diff --git a/RAG/CODE/backend/api/app.py b/RAG/CODE/backend/api/app.py
new file mode 100644
index 0000000..bb616c0
--- /dev/null
+++ b/RAG/CODE/backend/api/app.py
@@ -0,0 +1,167 @@
+"""FastAPI factory; all service state belongs to the application instance."""
+
+import hashlib
+import json
+import secrets
+from datetime import datetime, timedelta, timezone
+
+from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile
+from fastapi.encoders import jsonable_encoder
+from fastapi.middleware.cors import CORSMiddleware
+from fastapi.responses import JSONResponse, StreamingResponse
+from starlette.concurrency import run_in_threadpool
+
+from backend.nim.client import NimRateLimitError, NimResponseError, NimUnavailableError
+from ingestion.validation import IngestionError
+from pipeline.contracts import QuerySettings, RagService
+
+from .auth import User, UserStore, authenticate, validate_credentials
+from .ratelimit import TokenBucket
+from .schemas import Credentials, QueryRequest
+from .settings import ApiSettings
+
+
+def create_app(service: RagService, users: UserStore, settings: ApiSettings) -> FastAPI:
+    app = FastAPI()
+    app.add_middleware(CORSMiddleware, allow_origins=list(settings.allowed_origins), allow_methods=["*"], allow_headers=["*"])
+    limiter = TokenBucket(settings.rate_capacity, settings.rate_per_minute)
+    login_ip_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)
+    login_username_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)
+
+    @app.middleware("http")
+    async def security_headers(request: Request, call_next):
+        try:
+            response = await call_next(request)
+        except Exception:
+            response = JSONResponse(status_code=500, content={"detail": "Internal server error."})
+        response.headers["X-Content-Type-Options"] = "nosniff"
+        response.headers["Referrer-Policy"] = "no-referrer"
+        response.headers["X-Frame-Options"] = "DENY"
+        return response
+
+    @app.exception_handler(IngestionError)
+    async def ingestion_error(_request: Request, exc: IngestionError):
+        return JSONResponse(status_code=400, content={"detail": str(exc)})
+
+    @app.exception_handler(NimResponseError)
+    async def nim_error(_request: Request, exc: NimResponseError):
+        status = 503 if isinstance(exc, (NimRateLimitError, NimUnavailableError)) else 502
+        return JSONResponse(status_code=status, content={"detail": "Inference service unavailable."})
+
+    def current_user(request: Request) -> User:
+        scheme, _, token = request.headers.get("authorization", "").partition(" ")
+        if scheme.lower() != "bearer" or not token or not token.isascii():
+            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
+        user_id = users.get_session(hashlib.sha256(token.encode()).hexdigest())
+        user = users.get_user_by_id(user_id) if user_id else None
+        if user is None:
+            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
+        return user
+
+    def limited(user: User = Depends(current_user)) -> User:
+        retry = limiter.take(user.id)
+        if retry is not None:
+            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(retry)})
+        return user
+
+    def query_input(body: QueryRequest) -> QuerySettings:
+        if not body.question.strip() or len(body.question) > settings.max_question_chars:
+            raise HTTPException(422, "Invalid question length.")
+        try:
+            return QuerySettings(mode=body.mode, top_k=body.top_k, candidates=body.candidates)
+        except ValueError as exc:
+            raise HTTPException(422, str(exc)) from None
+
+    def result_data(result, research: bool):
+        answer = result.answer
+        payload = {
+            "question": result.question, "mode": result.mode, "answer": answer.text,
+            "citations": jsonable_encoder(answer.citations), "sources": jsonable_encoder(answer.sources),
+            "retrieved": jsonable_encoder(result.retrieved), "timings_s": result.timings_s,
+            "insufficient_evidence": answer.insufficient_evidence,
+            "prompt_version": answer.prompt_version, "model": answer.model,
+        }
+        if research:
+            payload["trace"] = jsonable_encoder(result.trace)
+        return payload
+
+    @app.post("/api/auth/register", status_code=201)
+    def register(body: Credentials):
+        if not settings.allow_registration:
+            raise HTTPException(403, "Registration disabled.")
+        try:
+            validate_credentials(body.username, body.password)
+            user = users.create_user(body.username, body.password)
+        except ValueError as exc:
+            raise HTTPException(422, str(exc)) from None
+        return {"id": user.id, "username": user.username}
+
+    @app.post("/api/auth/login")
+    def login(body: Credentials, request: Request):
+        retry_ip = login_ip_limiter.take(request.client.host if request.client else "unknown")
+        retry_username = login_username_limiter.take(body.username.casefold())
+        if retry_ip is not None or retry_username is not None:
+            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(max(retry_ip or 0, retry_username or 0))})
+        user = authenticate(users, body.username, body.password)
+        if user is None:
+            raise HTTPException(401, "Invalid credentials.")
+        token = secrets.token_urlsafe(32)
+        users.save_session(hashlib.sha256(token.encode()).hexdigest(), user.id,
+                           datetime.now(timezone.utc) + timedelta(hours=settings.session_hours))
+        return {"access_token": token, "token_type": "bearer", "expires_in": settings.session_hours * 3600}
+
+    @app.post("/api/auth/logout")
+    def logout(request: Request, _user: User = Depends(current_user)):
+        token = request.headers["authorization"].partition(" ")[2]
+        users.delete_session(hashlib.sha256(token.encode()).hexdigest())
+        return {"ok": True}
+
+    @app.get("/api/auth/me")
+    def me(user: User = Depends(current_user)):
+        return {"id": user.id, "username": user.username}
+
+    @app.post("/api/documents")
+    async def upload(file: UploadFile = File(...), user: User = Depends(limited)):
+        chunks = []
+        size = 0
+        while block := await file.read(min(64 * 1024, settings.max_upload_bytes - size + 1)):
+            size += len(block)
+            if size > settings.max_upload_bytes:
+                raise HTTPException(413, "File exceeds the size limit.")
+            chunks.append(block)
+        report = await run_in_threadpool(service.index, user.id, b"".join(chunks), file.filename or "")
+        return jsonable_encoder(report)
+
+    @app.get("/api/documents")
+    def documents(user: User = Depends(current_user)):
+        return service.list_documents(user.id)
+
+    @app.delete("/api/documents/{doc_id}")
+    def delete_document(doc_id: str, user: User = Depends(current_user)):
+        if not service.delete_document(user.id, doc_id):
+            raise HTTPException(404, "Document not found.")
+        return {"ok": True}
+
+    @app.post("/api/query")
+    def query(body: QueryRequest, user: User = Depends(limited)):
+        return result_data(service.query(user.id, body.question, query_input(body)), body.research)
+
+    @app.post("/api/query/stream")
+    def query_stream(body: QueryRequest, user: User = Depends(limited)):
+        query_settings = query_input(body)
+
+        def events():
+            try:
+                for event in service.query_stream(user.id, body.question, query_settings):
+                    data = result_data(event.data, body.research) if event.kind == "final" else jsonable_encoder(event.data)
+                    yield f"event: {event.kind}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"
+            except Exception:
+                yield 'event: error\ndata: {"detail":"Query could not be completed."}\n\n'
+
+        return StreamingResponse(events(), media_type="text/event-stream", headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})
+
+    @app.get("/api/health")
+    def health():
+        return {"status": "ok"}
+
+    return app
diff --git a/RAG/CODE/backend/api/auth.py b/RAG/CODE/backend/api/auth.py
new file mode 100644
index 0000000..1e39d89
--- /dev/null
+++ b/RAG/CODE/backend/api/auth.py
@@ -0,0 +1,116 @@
+"""Local accounts and opaque bearer sessions for the API."""
+
+from dataclasses import dataclass
+from datetime import datetime, timezone
+import hashlib
+import hmac
+import re
+import secrets
+from threading import Lock
+from typing import Protocol
+from uuid import uuid4
+
+
+_USERNAME = re.compile(r"[A-Za-z0-9_.-]{3,64}\Z")
+_SCRYPT_N, _SCRYPT_R, _SCRYPT_P = 2**14, 8, 1
+
+
+@dataclass(frozen=True)
+class User:
+    id: str
+    username: str
+    password_hash: str
+
+
+class UserStore(Protocol):
+    def create_user(self, username: str, password: str) -> User: ...
+    def get_user_by_username(self, username: str) -> User | None: ...
+    def get_user_by_id(self, user_id: str) -> User | None: ...
+    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None: ...
+    def get_session(self, token_hash: str) -> str | None: ...
+    def delete_session(self, token_hash: str) -> None: ...
+
+
+def validate_credentials(username: str, password: str) -> None:
+    if not _USERNAME.fullmatch(username):
+        raise ValueError("Username must be 3-64 letters, digits, dots, underscores, or hyphens.")
+    if not 8 <= len(password) <= 128:
+        raise ValueError("Password must be 8-128 characters.")
+
+
+def hash_password(password: str) -> str:
+    salt = secrets.token_bytes(16)
+    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=_SCRYPT_N, r=_SCRYPT_R, p=_SCRYPT_P)
+    return f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${salt.hex()}${digest.hex()}"
+
+
+def verify_password(password: str, stored: str) -> bool:
+    try:
+        algorithm, n, r, p, salt, expected = stored.split("$")
+        if algorithm != "scrypt" or (int(n), int(r), int(p)) != (_SCRYPT_N, _SCRYPT_R, _SCRYPT_P):
+            return False
+        salt_bytes, expected_bytes = bytes.fromhex(salt), bytes.fromhex(expected)
+        if len(salt_bytes) != 16 or len(expected_bytes) != 64:
+            return False
+        actual = hashlib.scrypt(password.encode("utf-8"), salt=salt_bytes, n=int(n), r=int(r), p=int(p))
+        return hmac.compare_digest(actual, expected_bytes)
+    except (TypeError, ValueError, OverflowError):
+        return False
+
+
+def authenticate(store: UserStore, username: str, password: str) -> User | None:
+    if len(username) > 64 or not 8 <= len(password) <= 128:
+        return None
+    user = store.get_user_by_username(username) if _USERNAME.fullmatch(username) else None
+    # Match the password check cost when the username is unknown.
+    stored = user.password_hash if user else f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${'00' * 16}${'00' * 64}"
+    return user if verify_password(password, stored) else None
+
+
+class InMemoryUserStore:
+    """Process-local account storage for development and tests."""
+
+    def __init__(self) -> None:
+        self._users: dict[str, User] = {}
+        self._users_by_id: dict[str, User] = {}
+        self._sessions: dict[str, tuple[str, datetime]] = {}
+        self._lock = Lock()
+
+    def create_user(self, username: str, password: str) -> User:
+        validate_credentials(username, password)
+        key = username.casefold()
+        password_hash = hash_password(password)
+        with self._lock:
+            if key in self._users:
+                raise ValueError("Username is unavailable.")
+            user = User(uuid4().hex, username, password_hash)
+            self._users[key] = user
+            self._users_by_id[user.id] = user
+            return user
+
+    def get_user_by_username(self, username: str) -> User | None:
+        with self._lock:
+            return self._users.get(username.casefold())
+
+    def get_user_by_id(self, user_id: str) -> User | None:
+        with self._lock:
+            return self._users_by_id.get(user_id)
+
+    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None:
+        with self._lock:
+            self._sessions[token_hash] = (user_id, expires_at)
+
+    def get_session(self, token_hash: str) -> str | None:
+        with self._lock:
+            session = self._sessions.get(token_hash)
+            if not session:
+                return None
+            user_id, expires_at = session
+            if expires_at <= datetime.now(timezone.utc):
+                del self._sessions[token_hash]
+                return None
+            return user_id
+
+    def delete_session(self, token_hash: str) -> None:
+        with self._lock:
+            self._sessions.pop(token_hash, None)
diff --git a/RAG/CODE/backend/api/ratelimit.py b/RAG/CODE/backend/api/ratelimit.py
new file mode 100644
index 0000000..c55602d
--- /dev/null
+++ b/RAG/CODE/backend/api/ratelimit.py
@@ -0,0 +1,25 @@
+"""Per-owner request budget."""
+
+import math
+from threading import Lock
+import time
+
+
+class TokenBucket:
+    # shortcut: process-local state resets on restart and is not shared across workers; use a shared store for multi-worker deployment.
+    def __init__(self, capacity: int, per_minute: float):
+        self.capacity = capacity
+        self.refill_per_second = per_minute / 60
+        self._buckets: dict[str, tuple[float, float]] = {}
+        self._lock = Lock()
+
+    def take(self, owner: str) -> int | None:
+        now = time.monotonic()
+        with self._lock:
+            tokens, updated = self._buckets.get(owner, (float(self.capacity), now))
+            tokens = min(self.capacity, tokens + (now - updated) * self.refill_per_second)
+            if tokens < 1:
+                self._buckets[owner] = (tokens, now)
+                return max(1, math.ceil((1 - tokens) / self.refill_per_second))
+            self._buckets[owner] = (tokens - 1, now)
+            return None
diff --git a/RAG/CODE/backend/api/schemas.py b/RAG/CODE/backend/api/schemas.py
new file mode 100644
index 0000000..1d6fa47
--- /dev/null
+++ b/RAG/CODE/backend/api/schemas.py
@@ -0,0 +1,16 @@
+"""Validated HTTP inputs."""
+
+from pydantic import BaseModel, Field
+
+
+class Credentials(BaseModel):
+    username: str
+    password: str
+
+
+class QueryRequest(BaseModel):
+    question: str
+    mode: str = "graphrag"
+    top_k: int = Field(default=8, strict=True)
+    candidates: int = Field(default=40, strict=True)
+    research: bool = False
diff --git a/RAG/CODE/backend/api/settings.py b/RAG/CODE/backend/api/settings.py
new file mode 100644
index 0000000..16389eb
--- /dev/null
+++ b/RAG/CODE/backend/api/settings.py
@@ -0,0 +1,36 @@
+"""Non-secret HTTP configuration."""
+
+from dataclasses import dataclass
+import os
+
+
+@dataclass(frozen=True)
+class ApiSettings:
+    allow_registration: bool = False
+    session_hours: int = 12
+    max_upload_bytes: int = 25 * 1024 * 1024
+    max_question_chars: int = 4000
+    rate_capacity: int = 20
+    rate_per_minute: float = 10.0
+    login_rate_capacity: int = 10
+    login_rate_per_minute: float = 5.0
+    allowed_origins: tuple[str, ...] = ()
+
+    def __post_init__(self) -> None:
+        if min(self.session_hours, self.max_upload_bytes, self.max_question_chars, self.rate_capacity,
+               self.login_rate_capacity) <= 0 or min(self.rate_per_minute, self.login_rate_per_minute) <= 0:
+            raise ValueError("API limits must be positive")
+
+    @classmethod
+    def from_env(cls) -> "ApiSettings":
+        return cls(
+            allow_registration=os.getenv("RAGIFY_ALLOW_REGISTRATION", "false").lower() == "true",
+            session_hours=int(os.getenv("RAGIFY_SESSION_HOURS", "12")),
+            max_upload_bytes=int(os.getenv("RAGIFY_MAX_UPLOAD_BYTES", str(25 * 1024 * 1024))),
+            max_question_chars=int(os.getenv("RAGIFY_MAX_QUESTION_CHARS", "4000")),
+            rate_capacity=int(os.getenv("RAGIFY_RATE_CAPACITY", "20")),
+            rate_per_minute=float(os.getenv("RAGIFY_RATE_PER_MINUTE", "10")),
+            login_rate_capacity=int(os.getenv("RAGIFY_LOGIN_RATE_CAPACITY", "10")),
+            login_rate_per_minute=float(os.getenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "5")),
+            allowed_origins=tuple(origin.strip() for origin in os.getenv("RAGIFY_ALLOWED_ORIGINS", "").split(",") if origin.strip()),
+        )
diff --git a/RAG/CODE/tests/test_api.py b/RAG/CODE/tests/test_api.py
new file mode 100644
index 0000000..15e05c2
--- /dev/null
+++ b/RAG/CODE/tests/test_api.py
@@ -0,0 +1,257 @@
+"""HTTP contract tests with a process-local fake pipeline."""
+
+from datetime import datetime, timedelta, timezone
+import hashlib
+import json
+import threading
+
+from fastapi.testclient import TestClient
+import pytest
+
+from backend.api import create_app
+from backend.api.auth import InMemoryUserStore
+from backend.api.settings import ApiSettings
+from backend.nim.client import NimAuthError, NimRateLimitError, NimUnavailableError
+from generation.citations import parse_citations
+from generation.context import Candidate, Source
+from generation.generate import AnswerResult
+from ingestion.validation import IngestionError
+from pipeline.contracts import QueryEvent, QueryResult, RetrievedChunk
+from retrieval.indexing import IndexingReport
+
+
+class FakeService:
+    def __init__(self):
+        self.docs = {}
+        self.calls = []
+        self.error = None
+        self.stream_error = None
+        self.index_thread_id = None
+
+    def index(self, owner, data, filename):
+        self.index_thread_id = threading.get_ident()
+        self.calls.append(("index", owner, data, filename))
+        if self.error:
+            raise self.error
+        self.docs.setdefault(owner, {})["doc-1"] = {"doc_id": "doc-1", "title": filename}
+        return IndexingReport("doc-1", filename, 1, 0, 1, False, [], {"total": 0.1})
+
+    def list_documents(self, owner):
+        self.calls.append(("list", owner))
+        return list(self.docs.get(owner, {}).values())
+
+    def delete_document(self, owner, doc_id):
+        self.calls.append(("delete", owner, doc_id))
+        return self.docs.get(owner, {}).pop(doc_id, None) is not None
+
+    def _result(self, question, settings):
+        candidate = Candidate("chunk-1", "doc-1", "Document", 2, "Section", "A fact.", {"bm25": 2.5})
+        sources = [Source(1, candidate)]
+        citations = parse_citations("A fact [1].", sources)
+        answer = AnswerResult(citations.text, citations, sources, [], False, {"total_tokens": 5}, 0.2, "v1", "fake-model")
+        retrieved = [RetrievedChunk("chunk-1", "doc-1", "Document", 2, ("Section",), "A fact.", {"bm25": 2.5})]
+        return QueryResult(question, settings.mode, answer, retrieved, {"total": 0.2}, {"bm25_terms": {"fact": 2.5}})
+
+    def query(self, owner, question, settings):
+        self.calls.append(("query", owner, question, settings))
+        if self.error:
+            raise self.error
+        return self._result(question, settings)
+
+    def query_stream(self, owner, question, settings):
+        self.calls.append(("stream", owner, question, settings))
+        result = self._result(question, settings)
+        yield QueryEvent("retrieved", result.retrieved)
+        yield QueryEvent("delta", "partial")
+        yield QueryEvent("reset", "token_budget")
+        if self.stream_error:
+            raise self.stream_error
+        yield QueryEvent("delta", "A fact [1].")
+        yield QueryEvent("final", result)
+
+
+@pytest.fixture
+def api():
+    service = FakeService()
+    users = InMemoryUserStore()
+    client = TestClient(create_app(service, users, ApiSettings(allow_registration=True)))
+    return client, service, users
+
+
+def account(client, username="alice"):
+    registered = client.post("/api/auth/register", json={"username": username, "password": "correct horse"})
+    assert registered.status_code == 201
+    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
+    assert login.status_code == 200
+    return registered.json()["id"], {"Authorization": f"Bearer {login.json()['access_token']}"}
+
+
+def event_items(response):
+    return [(block.split("\n")[0][7:], json.loads(block.split("\n")[1][6:]))
+            for block in response.text.strip().split("\n\n")]
+
+
+def test_auth_flow_and_expiry(api):
+    client, _, users = api
+    owner, headers = account(client)
+    assert client.get("/api/auth/me", headers=headers).json() == {"id": owner, "username": "alice"}
+    assert client.post("/api/auth/login", json={"username": "alice", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
+    assert client.post("/api/auth/login", json={"username": "missing", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
+    token = headers["Authorization"].split()[1]
+    token_hash = hashlib.sha256(token.encode()).hexdigest()
+    assert token not in users._sessions and token_hash in users._sessions
+    users.save_session(token_hash, owner, datetime.now(timezone.utc) - timedelta(seconds=1))
+    assert client.get("/api/auth/me", headers=headers).status_code == 401
+    _, headers = account_login(client)
+    assert client.post("/api/auth/logout", headers=headers).status_code == 200
+    assert client.get("/api/auth/me", headers=headers).status_code == 401
+
+
+def account_login(client, username="alice"):
+    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
+    return login.json()["access_token"], {"Authorization": f"Bearer {login.json()['access_token']}"}
+
+
+def test_owner_isolation_and_upload(api):
+    client, service, _ = api
+    alice, a = account(client)
+    bob, b = account(client, "bob")
+    uploaded = client.post("/api/documents", headers=a, files={"file": ("memo.txt", b"fact")})
+    assert uploaded.status_code == 200 and uploaded.json()["doc_id"] == "doc-1"
+    assert service.calls[-1] == ("index", alice, b"fact", "memo.txt")
+    assert client.get("/api/documents", headers=b).json() == []
+    assert client.delete("/api/documents/doc-1", headers=b).status_code == 404
+    assert client.post("/api/query", headers=b, json={"question": "A question?"}).status_code == 200
+    assert service.calls[-1][1] == bob
+    assert client.get("/api/documents", headers=a).json()[0]["doc_id"] == "doc-1"
+    assert client.delete("/api/documents/doc-1", headers=a).status_code == 200
+
+
+def test_upload_limit_and_ingestion_error(api):
+    client, service, users = api
+    _, headers = account(client)
+    limited = TestClient(create_app(service, users, ApiSettings(max_upload_bytes=3)))
+    assert limited.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abcd")}).status_code == 413
+    assert not service.calls
+    service.error = IngestionError("Unsupported file type.")
+    response = client.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abc")})
+    assert response.status_code == 400 and response.json() == {"detail": "Unsupported file type."}
+
+
+def test_upload_indexes_off_event_loop():
+    service = FakeService()
+    app = create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True))
+
+    @app.get("/loop-thread")
+    async def loop_thread():
+        return {"thread_id": threading.get_ident()}
+
+    with TestClient(app) as client:
+        _, headers = account(client)
+        loop_thread_id = client.get("/loop-thread").json()["thread_id"]
+        response = client.post("/api/documents", headers=headers, files={"file": ("memo.txt", b"fact")})
+    assert response.status_code == 200
+    assert service.index_thread_id is not None and service.index_thread_id != loop_thread_id
+
+
+def test_query_response_research_and_validation(api):
+    client, service, _ = api
+    _, headers = account(client)
+    plain = client.post("/api/query", headers=headers, json={"question": "What?"})
+    assert plain.status_code == 200
+    data = plain.json()
+    assert data["answer"] == "A fact [1]." and data["citations"]["coverage"] == 1.0
+    assert data["citations"]["chunk_ids"] == ["chunk-1"] and data["citations"]["invalid_numbers"] == []
+    assert data["retrieved"][0]["scores"]["bm25"] == 2.5
+    assert data["sources"][0]["candidate"]["doc_id"] == "doc-1"
+    assert data["timings_s"] == {"total": 0.2} and data["prompt_version"] == "v1" and data["model"] == "fake-model"
+    assert "trace" not in data
+    research = client.post("/api/query", headers=headers, json={"question": "What?", "research": True})
+    assert research.json()["trace"]["bm25_terms"]["fact"] == 2.5
+    for bad in ({"question": "?", "mode": "unknown"}, {"question": "?", "top_k": 50, "candidates": 3}, {"question": "  "}):
+        assert client.post("/api/query", headers=headers, json=bad).status_code == 422
+    assert service.calls[-1][0] == "query"  # invalid inputs never reach the service
+
+
+def test_sse_order_reset_and_sanitized_error(api):
+    client, service, _ = api
+    _, headers = account(client)
+    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
+    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "delta", "final"]
+    assert events[2][1] == "token_budget" and "trace" not in events[-1][1]
+    service.stream_error = RuntimeError("secret NVIDIA_API_KEY=abc")
+    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
+    assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "error"]
+    assert "secret" not in str(events[-1]) and "stack" not in str(events[-1])
+
+
+def test_rate_limit_health_cors_and_nim_errors(api):
+    client, service, users = api
+    _, headers = account(client)
+    limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
+    assert limited.post("/api/query", headers=headers, json={"question": "First?"}).status_code == 200
+    response = limited.post("/api/query", headers=headers, json={"question": "Second?"})
+    assert response.status_code == 429 and int(response.headers["Retry-After"]) > 0
+    upload_limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
+    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("a.txt", b"a")}).status_code == 200
+    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("b.txt", b"b")}).status_code == 429
+    health = client.get("/api/health")
+    assert health.json() == {"status": "ok"} and "secret" not in health.text.lower()
+    assert health.headers["X-Content-Type-Options"] == "nosniff"
+    assert health.headers["Referrer-Policy"] == "no-referrer"
+    assert health.headers["X-Frame-Options"] == "DENY"
+    assert "access-control-allow-origin" not in client.get("/api/health", headers={"Origin": "https://evil.example"}).headers
+    cors = TestClient(create_app(service, users, ApiSettings(allowed_origins=("https://allowed.example",))))
+    assert cors.get("/api/health", headers={"Origin": "https://allowed.example"}).headers["access-control-allow-origin"] == "https://allowed.example"
+    for exc, status in ((NimAuthError("private key"), 502), (NimRateLimitError("private key"), 503), (NimUnavailableError("private key"), 503)):
+        service.error = exc
+        response = client.post("/api/query", headers=headers, json={"question": "What?"})
+        assert response.status_code == status and "private key" not in response.text
+    service.error = RuntimeError("private key")
+    response = client.post("/api/query", headers=headers, json={"question": "What?"})
+    assert response.status_code == 500 and "private key" not in response.text
+    assert response.headers["X-Content-Type-Options"] == "nosniff"
+
+
+def test_settings_defaults_and_registration_gate(monkeypatch):
+    for key in ("RAGIFY_ALLOW_REGISTRATION", "RAGIFY_ALLOWED_ORIGINS", "RAGIFY_SESSION_HOURS",
+                "RAGIFY_LOGIN_RATE_CAPACITY", "RAGIFY_LOGIN_RATE_PER_MINUTE"):
+        monkeypatch.delenv(key, raising=False)
+    settings = ApiSettings.from_env()
+    assert not settings.allow_registration and settings.allowed_origins == () and settings.session_hours == 12
+    assert settings.login_rate_capacity == 10 and settings.login_rate_per_minute == 5
+    client = TestClient(create_app(FakeService(), InMemoryUserStore(), settings))
+    assert client.post("/api/auth/register", json={"username": "alice", "password": "correct horse"}).status_code == 403
+
+
+def test_login_rate_limit_by_username_across_ips_and_unknown_users(monkeypatch):
+    app = create_app(FakeService(), InMemoryUserStore(), ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
+    first_ip = TestClient(app, client=("198.51.100.1", 50000))
+    second_ip = TestClient(app, client=("198.51.100.2", 50000))
+    body = {"username": "Missing", "password": "wrong password"}
+    assert first_ip.post("/api/auth/login", json=body).status_code == 401
+    assert second_ip.post("/api/auth/login", json={**body, "username": "missing"}).status_code == 401
+    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
+    blocked = first_ip.post("/api/auth/login", json=body)
+    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
+    assert blocked.json() == {"detail": "Rate limit exceeded."}
+
+
+def test_login_rate_limit_by_ip_across_usernames_before_verification(monkeypatch):
+    users = InMemoryUserStore()
+    users.create_user("alice", "correct horse")
+    users.create_user("bob", "correct horse")
+    app = create_app(FakeService(), users, ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
+    same_ip = TestClient(app, client=("198.51.100.3", 50000))
+    assert same_ip.post("/api/auth/login", json={"username": "alice", "password": "correct horse"}).status_code == 200
+    assert same_ip.post("/api/auth/login", json={"username": "bob", "password": "wrong password"}).status_code == 401
+    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
+    blocked = same_ip.post("/api/auth/login", json={"username": "unknown", "password": "wrong password"})
+    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
+
+
+def test_login_rate_settings_from_env(monkeypatch):
+    monkeypatch.setenv("RAGIFY_LOGIN_RATE_CAPACITY", "3")
+    monkeypatch.setenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "1.5")
+    settings = ApiSettings.from_env()
+    assert settings.login_rate_capacity == 3 and settings.login_rate_per_minute == 1.5
diff --git a/RAG/CODE/tests/test_auth.py b/RAG/CODE/tests/test_auth.py
new file mode 100644
index 0000000..ca65620
--- /dev/null
+++ b/RAG/CODE/tests/test_auth.py
@@ -0,0 +1,56 @@
+"""Account and session properties at the API trust boundary."""
+
+from datetime import datetime, timedelta, timezone
+import hashlib
+import secrets
+
+import pytest
+
+from backend.api.auth import InMemoryUserStore, authenticate, hash_password, validate_credentials, verify_password
+
+
+def test_password_hash_uses_random_salt_and_verified_parameters():
+    first = hash_password("correct horse battery")
+    second = hash_password("correct horse battery")
+    assert first != second
+    assert first.startswith("scrypt$16384$8$1$")
+    assert verify_password("correct horse battery", first)
+    assert not verify_password("wrong password", first)
+    assert not verify_password("correct horse battery", first.replace("$16384$", "$2$"))
+    assert not verify_password("correct horse battery", "broken")
+
+
+def test_accounts_have_stable_ids_and_case_insensitive_unique_names():
+    store = InMemoryUserStore()
+    user = store.create_user("Alice", "a strong password")
+    assert user.id != user.username
+    assert store.get_user_by_username("alice") == user
+    assert store.get_user_by_id(user.id) == user
+    assert authenticate(store, "ALICE", "a strong password") == user
+    assert authenticate(store, "Alice", "incorrect") is None
+    assert authenticate(store, "nobody", "a strong password") is None
+    with pytest.raises(ValueError, match="unavailable"):
+        store.create_user("ALICE", "another strong password")
+
+
+def test_credential_length_limits():
+    for username, password in (("ab", "a strong password"), ("a" * 65, "a strong password"),
+                               ("valid", "short"), ("valid", "a" * 129)):
+        with pytest.raises(ValueError):
+            validate_credentials(username, password)
+
+
+def test_only_token_hash_is_stored_and_expiry_is_enforced():
+    store = InMemoryUserStore()
+    user = store.create_user("alice", "a strong password")
+    token = secrets.token_urlsafe(32)
+    token_hash = hashlib.sha256(token.encode()).hexdigest()
+    store.save_session(token_hash, user.id, datetime.now(timezone.utc) + timedelta(hours=12))
+    assert store.get_session(token_hash) == user.id
+    assert store.get_session(token) is None
+    assert token not in repr(store._sessions)
+    store.delete_session(token_hash)
+    assert store.get_session(token_hash) is None
+    store.save_session(token_hash, user.id, datetime.now(timezone.utc) - timedelta(seconds=1))
+    assert store.get_session(token_hash) is None
+    assert token_hash not in store._sessions
diff --git a/agent-out/p5-api.handoff.md b/agent-out/p5-api.handoff.md
new file mode 100644
index 0000000..5bbaf90
--- /dev/null
+++ b/agent-out/p5-api.handoff.md
@@ -0,0 +1,20 @@
+## Handoff: p5-api
+
+Objective / Agent / Dependencies: Build the Phase 5 FastAPI backend against `pipeline.contracts.RagService`; local implementation, no live service or network calls. The service implementation remains the integration dependency.
+
+Files changed:
+- `RAG/CODE/backend/api/__init__.py`, `app.py`, `auth.py`, `schemas.py`, `settings.py`, `ratelimit.py` (new API package)
+- `RAG/CODE/tests/test_api.py`, `test_auth.py` (fake-service API and authentication tests)
+
+Decisions (and alternatives rejected):
+- Application factory receives service, user store, and settings explicitly. No import-time I/O or global service.
+- Registration defaults to disabled. In-memory accounts and rate buckets serve the requested local contract; durable/shared storage would require a separate integration task.
+- Sessions store only SHA-256 token hashes, with owner identity derived from the authenticated user ID. Research trace is returned only when requested.
+- Uploads are read in bounded chunks and rejected above the configured cap before indexing. SSE converts service failures to a generic error event.
+- Review round 1: indexing runs in Starlette's threadpool after the bounded read, so long synchronous indexing does not block the event loop. Login has independent process-local IP and casefolded-username token buckets, checked before password verification; both successful and failed attempts consume capacity.
+
+Tests run: `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p5-api-uv-cache RAG/CODE/scripts/test.sh -q` -> 97 passed, 4 skipped, 17 dependency deprecation warnings (2026-12-02). New tests compare the event-loop thread with the indexing thread and exhaust login buckets across IPs and usernames, including unknown usernames. The four skipped tests require live Neo4j. The cache was copied to writable temporary storage because the original uv cache is sandbox read-only.
+
+Known limitations / open questions: In-memory users, sessions, and rate buckets reset on restart and are not shared across workers. Real `RagService` integration, live NVIDIA calls, and live Neo4j behavior were not exercised in this task. The process-local rate limit needs a shared store before a multi-worker deployment.
+
+Next actions: Review this worktree diff; integrate a concrete `RagService` implementation and persistent account/session store before deployment.
```
