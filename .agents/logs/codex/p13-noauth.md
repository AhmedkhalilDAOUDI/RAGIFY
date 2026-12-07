# Codex result: p13-noauth

## Codex final message
## Handoff: p13-noauth

**Changed:** The workspace opens directly with no sign-in or session token. API requests use the fixed local owner from `RAGIFY_OWNER_ID` (default `local`), and request rate limits use the client host. Removed the auth routes, account code, unused settings and UI, and updated the README. The file-level handoff is [agent-out/p13-noauth.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-noauth/agent-out/p13-noauth.md). Changes are uncommitted.

**Tests:** Python suite: 139 passed, 11 skipped. Frontend suite: 12 passed. The frontend sign-in text scan found no matches; `git diff --check` passed.

**Open issues:** Live Neo4j tests and browser navigation were not checked in this sandbox. Keep `RAGIFY_HOST` on localhost: anyone who can reach the port can use the app and its NVIDIA key.

Codex session ID: 01a238bd-8c4d-73f0-8a72-0a1a74c0ac4d
Resume in Codex: codex resume 01a238bd-8c4d-73f0-8a72-0a1a74c0ac4d

## Diff vs main
```diff
 RAG/CODE/backend/api/app.py                    |  68 ++--------
 RAG/CODE/backend/api/auth.py                   | 116 ----------------
 RAG/CODE/backend/api/ratelimit.py              |  10 +-
 RAG/CODE/backend/api/schemas.py                |   5 -
 RAG/CODE/backend/api/settings.py               |  13 +-
 RAG/CODE/backend/main.py                       |  10 +-
 RAG/CODE/backend/manage.py                     |  36 -----
 RAG/CODE/backend/users_neo4j.py                |  68 ----------
 RAG/CODE/frontend/css/style.css                |  79 +----------
 RAG/CODE/frontend/index.html                   |  32 +----
 RAG/CODE/frontend/js/api.mjs                   |  10 +-
 RAG/CODE/frontend/js/i18n-workspace.mjs        |  32 -----
 RAG/CODE/frontend/js/i18n.mjs                  |   4 -
 RAG/CODE/frontend/js/main.mjs                  |  98 ++------------
 RAG/CODE/frontend/tests/logic.test.mjs         |  18 +--
 RAG/CODE/tests/test_api.py                     | 180 +++++++++----------------
 RAG/CODE/tests/test_auth.py                    |  56 --------
 RAG/CODE/tests/test_graph_api.py               |  37 +++--
 RAG/CODE/tests/test_users_neo4j_integration.py |  50 -------
 README.md                                      |   4 +-
 agent-out/p13-noauth.md                        |  12 ++
 21 files changed, 149 insertions(+), 789 deletions(-)
diff --git a/RAG/CODE/backend/api/app.py b/RAG/CODE/backend/api/app.py
index 2292888..0a6f5e5 100644
--- a/RAG/CODE/backend/api/app.py
+++ b/RAG/CODE/backend/api/app.py
@@ -1,9 +1,7 @@
 """FastAPI factory; all service state belongs to the application instance."""
 
-import hashlib
 import json
-import secrets
-from datetime import datetime, timedelta, timezone
+from dataclasses import dataclass
 
 from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
 from fastapi.encoders import jsonable_encoder
@@ -15,18 +13,22 @@ from backend.nim.client import NimRateLimitError, NimResponseError, NimUnavailab
 from ingestion.validation import IngestionError
 from pipeline.contracts import ModeUnavailable, QuerySettings, RagService
 
-from .auth import User, UserStore, authenticate, validate_credentials
 from .ratelimit import TokenBucket
-from .schemas import Credentials, QueryRequest
+from .schemas import QueryRequest
 from .settings import ApiSettings
 
 
-def create_app(service: RagService, users: UserStore, settings: ApiSettings) -> FastAPI:
+@dataclass(frozen=True)
+class User:
+    id: str
+    username: str = "local"
+
+
+def create_app(service: RagService, settings: ApiSettings) -> FastAPI:
     app = FastAPI()
     app.add_middleware(CORSMiddleware, allow_origins=list(settings.allowed_origins), allow_methods=["*"], allow_headers=["*"])
     limiter = TokenBucket(settings.rate_capacity, settings.rate_per_minute)
-    login_ip_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)
-    login_username_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)
+    local_user = User(id=settings.owner_id)
 
     @app.middleware("http")
     async def security_headers(request: Request, call_next):
@@ -52,18 +54,11 @@ def create_app(service: RagService, users: UserStore, settings: ApiSettings) ->
         status = 503 if isinstance(exc, (NimRateLimitError, NimUnavailableError)) else 502
         return JSONResponse(status_code=status, content={"detail": "Inference service unavailable."})
 
-    def current_user(request: Request) -> User:
-        scheme, _, token = request.headers.get("authorization", "").partition(" ")
-        if scheme.lower() != "bearer" or not token or not token.isascii():
-            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
-        user_id = users.get_session(hashlib.sha256(token.encode()).hexdigest())
-        user = users.get_user_by_id(user_id) if user_id else None
-        if user is None:
-            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
-        return user
+    def current_user() -> User:
+        return local_user
 
-    def limited(user: User = Depends(current_user)) -> User:
-        retry = limiter.take(user.id)
+    def limited(request: Request, user: User = Depends(current_user)) -> User:
+        retry = limiter.take(request.client.host if request.client else "unknown")
         if retry is not None:
             raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(retry)})
         return user
@@ -89,41 +84,6 @@ def create_app(service: RagService, users: UserStore, settings: ApiSettings) ->
             payload["trace"] = jsonable_encoder(result.trace)
         return payload
 
-    @app.post("/api/auth/register", status_code=201)
-    def register(body: Credentials):
-        if not settings.allow_registration:
-            raise HTTPException(403, "Registration disabled.")
-        try:
-            validate_credentials(body.username, body.password)
-            user = users.create_user(body.username, body.password)
-        except ValueError as exc:
-            raise HTTPException(422, str(exc)) from None
-        return {"id": user.id, "username": user.username}
-
-    @app.post("/api/auth/login")
-    def login(body: Credentials, request: Request):
-        retry_ip = login_ip_limiter.take(request.client.host if request.client else "unknown")
-        retry_username = login_username_limiter.take(body.username.casefold())
-        if retry_ip is not None or retry_username is not None:
-            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(max(retry_ip or 0, retry_username or 0))})
-        user = authenticate(users, body.username, body.password)
-        if user is None:
-            raise HTTPException(401, "Invalid credentials.")
-        token = secrets.token_urlsafe(32)
-        users.save_session(hashlib.sha256(token.encode()).hexdigest(), user.id,
-                           datetime.now(timezone.utc) + timedelta(hours=settings.session_hours))
-        return {"access_token": token, "token_type": "bearer", "expires_in": settings.session_hours * 3600}
-
-    @app.post("/api/auth/logout")
-    def logout(request: Request, _user: User = Depends(current_user)):
-        token = request.headers["authorization"].partition(" ")[2]
-        users.delete_session(hashlib.sha256(token.encode()).hexdigest())
-        return {"ok": True}
-
-    @app.get("/api/auth/me")
-    def me(user: User = Depends(current_user)):
-        return {"id": user.id, "username": user.username}
-
     @app.post("/api/documents")
     async def upload(file: UploadFile = File(...), user: User = Depends(limited)):
         chunks = []
diff --git a/RAG/CODE/backend/api/auth.py b/RAG/CODE/backend/api/auth.py
deleted file mode 100644
index 1e39d89..0000000
--- a/RAG/CODE/backend/api/auth.py
+++ /dev/null
@@ -1,116 +0,0 @@
-"""Local accounts and opaque bearer sessions for the API."""
-
-from dataclasses import dataclass
-from datetime import datetime, timezone
-import hashlib
-import hmac
-import re
-import secrets
-from threading import Lock
-from typing import Protocol
-from uuid import uuid4
-
-
-_USERNAME = re.compile(r"[A-Za-z0-9_.-]{3,64}\Z")
-_SCRYPT_N, _SCRYPT_R, _SCRYPT_P = 2**14, 8, 1
-
-
-@dataclass(frozen=True)
-class User:
-    id: str
-    username: str
-    password_hash: str
-
-
-class UserStore(Protocol):
-    def create_user(self, username: str, password: str) -> User: ...
-    def get_user_by_username(self, username: str) -> User | None: ...
-    def get_user_by_id(self, user_id: str) -> User | None: ...
-    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None: ...
-    def get_session(self, token_hash: str) -> str | None: ...
-    def delete_session(self, token_hash: str) -> None: ...
-
-
-def validate_credentials(username: str, password: str) -> None:
-    if not _USERNAME.fullmatch(username):
-        raise ValueError("Username must be 3-64 letters, digits, dots, underscores, or hyphens.")
-    if not 8 <= len(password) <= 128:
-        raise ValueError("Password must be 8-128 characters.")
-
-
-def hash_password(password: str) -> str:
-    salt = secrets.token_bytes(16)
-    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=_SCRYPT_N, r=_SCRYPT_R, p=_SCRYPT_P)
-    return f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${salt.hex()}${digest.hex()}"
-
-
-def verify_password(password: str, stored: str) -> bool:
-    try:
-        algorithm, n, r, p, salt, expected = stored.split("$")
-        if algorithm != "scrypt" or (int(n), int(r), int(p)) != (_SCRYPT_N, _SCRYPT_R, _SCRYPT_P):
-            return False
-        salt_bytes, expected_bytes = bytes.fromhex(salt), bytes.fromhex(expected)
-        if len(salt_bytes) != 16 or len(expected_bytes) != 64:
-            return False
-        actual = hashlib.scrypt(password.encode("utf-8"), salt=salt_bytes, n=int(n), r=int(r), p=int(p))
-        return hmac.compare_digest(actual, expected_bytes)
-    except (TypeError, ValueError, OverflowError):
-        return False
-
-
-def authenticate(store: UserStore, username: str, password: str) -> User | None:
-    if len(username) > 64 or not 8 <= len(password) <= 128:
-        return None
-    user = store.get_user_by_username(username) if _USERNAME.fullmatch(username) else None
-    # Match the password check cost when the username is unknown.
-    stored = user.password_hash if user else f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${'00' * 16}${'00' * 64}"
-    return user if verify_password(password, stored) else None
-
-
-class InMemoryUserStore:
-    """Process-local account storage for development and tests."""
-
-    def __init__(self) -> None:
-        self._users: dict[str, User] = {}
-        self._users_by_id: dict[str, User] = {}
-        self._sessions: dict[str, tuple[str, datetime]] = {}
-        self._lock = Lock()
-
-    def create_user(self, username: str, password: str) -> User:
-        validate_credentials(username, password)
-        key = username.casefold()
-        password_hash = hash_password(password)
-        with self._lock:
-            if key in self._users:
-                raise ValueError("Username is unavailable.")
-            user = User(uuid4().hex, username, password_hash)
-            self._users[key] = user
-            self._users_by_id[user.id] = user
-            return user
-
-    def get_user_by_username(self, username: str) -> User | None:
-        with self._lock:
-            return self._users.get(username.casefold())
-
-    def get_user_by_id(self, user_id: str) -> User | None:
-        with self._lock:
-            return self._users_by_id.get(user_id)
-
-    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None:
-        with self._lock:
-            self._sessions[token_hash] = (user_id, expires_at)
-
-    def get_session(self, token_hash: str) -> str | None:
-        with self._lock:
-            session = self._sessions.get(token_hash)
-            if not session:
-                return None
-            user_id, expires_at = session
-            if expires_at <= datetime.now(timezone.utc):
-                del self._sessions[token_hash]
-                return None
-            return user_id
-
-    def delete_session(self, token_hash: str) -> None:
-        with self._lock:
-            self._sessions.pop(token_hash, None)
diff --git a/RAG/CODE/backend/api/ratelimit.py b/RAG/CODE/backend/api/ratelimit.py
index c55602d..6c86381 100644
--- a/RAG/CODE/backend/api/ratelimit.py
+++ b/RAG/CODE/backend/api/ratelimit.py
@@ -1,4 +1,4 @@
-"""Per-owner request budget."""
+"""Per-client request budget."""
 
 import math
 from threading import Lock
@@ -13,13 +13,13 @@ class TokenBucket:
         self._buckets: dict[str, tuple[float, float]] = {}
         self._lock = Lock()
 
-    def take(self, owner: str) -> int | None:
+    def take(self, client_host: str) -> int | None:
         now = time.monotonic()
         with self._lock:
-            tokens, updated = self._buckets.get(owner, (float(self.capacity), now))
+            tokens, updated = self._buckets.get(client_host, (float(self.capacity), now))
             tokens = min(self.capacity, tokens + (now - updated) * self.refill_per_second)
             if tokens < 1:
-                self._buckets[owner] = (tokens, now)
+                self._buckets[client_host] = (tokens, now)
                 return max(1, math.ceil((1 - tokens) / self.refill_per_second))
-            self._buckets[owner] = (tokens - 1, now)
+            self._buckets[client_host] = (tokens - 1, now)
             return None
diff --git a/RAG/CODE/backend/api/schemas.py b/RAG/CODE/backend/api/schemas.py
index 1d6fa47..897fa36 100644
--- a/RAG/CODE/backend/api/schemas.py
+++ b/RAG/CODE/backend/api/schemas.py
@@ -3,11 +3,6 @@
 from pydantic import BaseModel, Field
 
 
-class Credentials(BaseModel):
-    username: str
-    password: str
-
-
 class QueryRequest(BaseModel):
     question: str
     mode: str = "graphrag"
diff --git a/RAG/CODE/backend/api/settings.py b/RAG/CODE/backend/api/settings.py
index 16389eb..cf10a6a 100644
--- a/RAG/CODE/backend/api/settings.py
+++ b/RAG/CODE/backend/api/settings.py
@@ -6,31 +6,24 @@ import os
 
 @dataclass(frozen=True)
 class ApiSettings:
-    allow_registration: bool = False
-    session_hours: int = 12
+    owner_id: str = "local"
     max_upload_bytes: int = 25 * 1024 * 1024
     max_question_chars: int = 4000
     rate_capacity: int = 20
     rate_per_minute: float = 10.0
-    login_rate_capacity: int = 10
-    login_rate_per_minute: float = 5.0
     allowed_origins: tuple[str, ...] = ()
 
     def __post_init__(self) -> None:
-        if min(self.session_hours, self.max_upload_bytes, self.max_question_chars, self.rate_capacity,
-               self.login_rate_capacity) <= 0 or min(self.rate_per_minute, self.login_rate_per_minute) <= 0:
+        if not self.owner_id or min(self.max_upload_bytes, self.max_question_chars, self.rate_capacity) <= 0 or self.rate_per_minute <= 0:
             raise ValueError("API limits must be positive")
 
     @classmethod
     def from_env(cls) -> "ApiSettings":
         return cls(
-            allow_registration=os.getenv("RAGIFY_ALLOW_REGISTRATION", "false").lower() == "true",
-            session_hours=int(os.getenv("RAGIFY_SESSION_HOURS", "12")),
+            owner_id=os.getenv("RAGIFY_OWNER_ID", "local"),
             max_upload_bytes=int(os.getenv("RAGIFY_MAX_UPLOAD_BYTES", str(25 * 1024 * 1024))),
             max_question_chars=int(os.getenv("RAGIFY_MAX_QUESTION_CHARS", "4000")),
             rate_capacity=int(os.getenv("RAGIFY_RATE_CAPACITY", "20")),
             rate_per_minute=float(os.getenv("RAGIFY_RATE_PER_MINUTE", "10")),
-            login_rate_capacity=int(os.getenv("RAGIFY_LOGIN_RATE_CAPACITY", "10")),
-            login_rate_per_minute=float(os.getenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "5")),
             allowed_origins=tuple(origin.strip() for origin in os.getenv("RAGIFY_ALLOWED_ORIGINS", "").split(",") if origin.strip()),
         )
diff --git a/RAG/CODE/backend/main.py b/RAG/CODE/backend/main.py
index 944596e..046f3be 100644
--- a/RAG/CODE/backend/main.py
+++ b/RAG/CODE/backend/main.py
@@ -14,7 +14,6 @@ from backend.api import create_app
 from backend.api.settings import ApiSettings
 from backend.nim.client import NimClient
 from backend.nim.config import NimSettings
-from backend.users_neo4j import Neo4jUserStore
 from graph.extraction import extract_document
 from pipeline.service import PipelineSettings, RagPipeline
 from retrieval.graph_store import Neo4jGraph
@@ -32,22 +31,19 @@ def build_service():
     store.ensure_schema()
     graph = Neo4jGraph(store)
     graph.ensure_schema()
-    users = Neo4jUserStore(store)
-    users.ensure_schema()
-    users.purge_expired_sessions()
     extractor = None
     if os.environ.get("RAGIFY_BUILD_GRAPH", "true").lower() == "true":
         extractor = partial(extract_document, client=nim,
                             model=os.environ.get("NVIDIA_EXTRACTION_MODEL", DEFAULT_EXTRACTION_MODEL), max_tokens=4096)
-    return RagPipeline(store, nim, PipelineSettings(), graph=graph, extractor=extractor), users
+    return RagPipeline(store, nim, PipelineSettings(), graph=graph, extractor=extractor)
 
 
 FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"
 
 
 def build_app():
-    service, users = build_service()
-    app = create_app(service, users, ApiSettings.from_env())
+    service = build_service()
+    app = create_app(service, ApiSettings.from_env())
     # Same origin as the API: no CORS needed. Mounted last so /api routes take precedence.
     app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
     return app
diff --git a/RAG/CODE/backend/manage.py b/RAG/CODE/backend/manage.py
deleted file mode 100644
index d66f3cc..0000000
--- a/RAG/CODE/backend/manage.py
+++ /dev/null
@@ -1,36 +0,0 @@
-"""Admin commands.  python -m backend.manage create-user <username>   (password read from the terminal)"""
-
-import getpass
-import os
-import sys
-
-from backend.users_neo4j import Neo4jUserStore
-from retrieval.store import Neo4jStore
-
-
-def main(argv: list[str]) -> int:
-    if len(argv) != 2 or argv[0] != "create-user":
-        print(__doc__)
-        return 2
-    password = getpass.getpass("Password: ")
-    if password != getpass.getpass("Repeat: "):
-        print("Passwords differ.")
-        return 1
-    # Users do not depend on the embedding space; model/dimension arguments are placeholders and unused here.
-    store = Neo4jStore(os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
-                       os.environ["NEO4J_PASSWORD"], "-", 1)
-    try:
-        users = Neo4jUserStore(store)
-        users.ensure_schema()
-        user = users.create_user(argv[1], password)
-    except ValueError as exc:
-        print(exc)
-        return 1
-    finally:
-        store.close()
-    print(f"created user {user.username}")
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/RAG/CODE/backend/users_neo4j.py b/RAG/CODE/backend/users_neo4j.py
deleted file mode 100644
index 5907392..0000000
--- a/RAG/CODE/backend/users_neo4j.py
+++ /dev/null
@@ -1,68 +0,0 @@
-"""Persistent accounts and sessions in Neo4j (implements backend.api.auth.UserStore)."""
-
-from datetime import datetime, timezone
-from uuid import uuid4
-
-from neo4j.exceptions import ConstraintError
-
-from backend.api.auth import User, hash_password, validate_credentials
-from retrieval.store import Neo4jStore
-
-
-class Neo4jUserStore:
-    def __init__(self, store: Neo4jStore):
-        self.s = store
-        base = store.chunk.removesuffix("Chunk")
-        self.user, self.session = f"{base}User", f"{base}Session"
-
-    def ensure_schema(self) -> None:
-        self.s._run(f"CREATE CONSTRAINT {self.user.lower()}_name IF NOT EXISTS FOR (u:{self.user}) REQUIRE u.username_cf IS UNIQUE")
-        self.s._run(f"CREATE CONSTRAINT {self.user.lower()}_id IF NOT EXISTS FOR (u:{self.user}) REQUIRE u.id IS UNIQUE")
-        self.s._run(f"CREATE CONSTRAINT {self.session.lower()}_hash IF NOT EXISTS FOR (s:{self.session}) REQUIRE s.token_hash IS UNIQUE")
-
-    def create_user(self, username: str, password: str) -> User:
-        validate_credentials(username, password)
-        user = User(uuid4().hex, username, hash_password(password))
-        try:
-            self.s._run(f"CREATE (:{self.user} {{id: $id, username: $u, username_cf: $cf, password_hash: $h, created_at: $t}})",
-                        id=user.id, u=username, cf=username.casefold(), h=user.password_hash, t=_now().isoformat())
-        except ConstraintError:
-            raise ValueError("Username is unavailable.") from None
-        return user
-
-    def _user(self, where: str, **params) -> User | None:
-        r = self.s._run(f"MATCH (u:{self.user}) WHERE {where} RETURN u.id AS id, u.username AS username, "
-                        f"u.password_hash AS password_hash", **params)
-        return User(r[0]["id"], r[0]["username"], r[0]["password_hash"]) if r else None
-
-    def get_user_by_username(self, username: str) -> User | None:
-        return self._user("u.username_cf = $cf", cf=username.casefold())
-
-    def get_user_by_id(self, user_id: str) -> User | None:
-        return self._user("u.id = $id", id=user_id)
-
-    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None:
-        self.s._run(f"CREATE (:{self.session} {{token_hash: $h, user_id: $u, expires_at: $e}})",
-                    h=token_hash, u=user_id, e=expires_at)
-
-    def get_session(self, token_hash: str) -> str | None:
-        r = self.s._run(f"MATCH (s:{self.session} {{token_hash: $h}}) RETURN s.user_id AS u, s.expires_at <= $now AS expired",
-                        h=token_hash, now=_now())
-        if not r:
-            return None
-        if r[0]["expired"]:
-            self.delete_session(token_hash)
-            return None
-        return r[0]["u"]
-
-    def purge_expired_sessions(self) -> int:
-        """Housekeeping, run separately (e.g. at startup), not on every request."""
-        return self.s._run(f"MATCH (s:{self.session}) WHERE s.expires_at <= $now DELETE s RETURN count(s) AS n",
-                           now=_now())[0]["n"]
-
-    def delete_session(self, token_hash: str) -> None:
-        self.s._run(f"MATCH (s:{self.session} {{token_hash: $h}}) DELETE s", h=token_hash)
-
-
-def _now() -> datetime:
-    return datetime.now(timezone.utc)
diff --git a/RAG/CODE/frontend/css/style.css b/RAG/CODE/frontend/css/style.css
index de37a00..d95cc7c 100644
--- a/RAG/CODE/frontend/css/style.css
+++ b/RAG/CODE/frontend/css/style.css
@@ -160,18 +160,6 @@ svg {
   color: #fff;
 }
 
-.link-button {
-  border: 0;
-  background: none;
-  padding: 4px 0;
-  color: var(--blue);
-  font-size: 14px;
-}
-
-.link-button:hover {
-  text-decoration: underline;
-}
-
 .icon-button {
   display: grid;
   place-items: center;
@@ -258,7 +246,7 @@ svg {
   from { stroke-dashoffset: 1; }
 }
 
-.nav, .account {
+.nav {
   display: flex;
   align-items: center;
   gap: 26px;
@@ -274,17 +262,12 @@ svg {
   text-decoration: none;
 }
 
-.nav .button, .account .button {
+.nav .button {
   min-height: 34px;
   padding: 0 14px;
   font-size: 14px;
 }
 
-.account {
-  gap: 14px;
-  color: var(--slate);
-}
-
 /* In the workspace the landing anchors lead nowhere. */
 body:has(#landing[hidden]) .nav a {
   display: none;
@@ -892,72 +875,20 @@ dialog::backdrop {
   background: rgba(22, 32, 44, 0.45);
 }
 
-.auth-form, .confirm {
+.confirm {
   display: grid;
   gap: 16px;
 }
 
-.auth-form h2, .confirm h2 {
+.confirm h2 {
   font-size: 24px;
 }
 
-.auth-form p, .confirm p {
+.confirm p {
   color: var(--slate);
   font-size: 15px;
 }
 
-.auth-form label {
-  display: grid;
-  gap: 6px;
-  font-size: 14px;
-  font-weight: 600;
-}
-
-.auth-form input {
-  width: 100%;
-  min-height: 42px;
-  padding: 0 12px;
-  border: 1px solid #c9cfd8;
-  border-radius: var(--radius-s);
-  background: var(--surface);
-  font-weight: 400;
-}
-
-.auth-form .button-primary {
-  min-height: 44px;
-}
-
-.auth-form .link-button {
-  justify-self: center;
-}
-
-.auth-form .error:empty {
-  display: none;
-}
-
-.dialog-close {
-  position: absolute;
-  top: 14px;
-  right: 14px;
-  width: 32px;
-  height: 32px;
-  display: grid;
-  place-items: center;
-  border: 0;
-  border-radius: var(--radius-s);
-  background: none;
-  color: var(--slate);
-}
-
-.dialog-close svg {
-  width: 18px;
-  height: 18px;
-}
-
-.dialog-close:hover {
-  background: var(--paper);
-}
-
 .confirm-actions {
   display: flex;
   justify-content: flex-end;
diff --git a/RAG/CODE/frontend/index.html b/RAG/CODE/frontend/index.html
index d686829..4934ce7 100644
--- a/RAG/CODE/frontend/index.html
+++ b/RAG/CODE/frontend/index.html
@@ -22,12 +22,7 @@
         <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
           <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
         </div>
-        <button id="nav-signin" class="button button-quiet" type="button" data-i18n="nav.signin">Sign in</button>
       </nav>
-      <div id="account" class="account" hidden>
-        <span id="username"></span>
-        <button id="signout" type="button" class="button button-quiet" data-i18n="nav.signout">Sign out</button>
-      </div>
     </div>
   </header>
 
@@ -49,7 +44,7 @@
         <h1 id="hero-title"><span data-i18n="hero.title">Ask your documents. Check every answer against its source.</span> <span class="cite-chip" aria-hidden="true">[1]</span></h1>
         <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
         <div class="hero-actions">
-          <button id="hero-signin" class="button button-primary" type="button" data-i18n="hero.open">Open workspace</button>
+          <button id="open-workspace" class="button button-primary" type="button" data-i18n="hero.open">Open workspace</button>
           <a class="button button-quiet" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
           <button class="button button-quiet" type="button" data-present data-i18n="hero.present">Present</button>
         </div>
@@ -111,7 +106,7 @@
     <section class="section end-cta">
       <div class="container">
         <h2 data-i18n="cta.title">Start with your own documents.</h2>
-        <button id="footer-signin" class="button button-primary" type="button" data-i18n="hero.open">Open workspace</button>
+        <button id="footer-open-workspace" class="button button-primary" type="button" data-i18n="hero.open">Open workspace</button>
       </div>
     </section>
   </main>
@@ -210,16 +205,12 @@
         </button>
       </header>
       <div id="assistant-log" class="assistant-log" aria-live="polite">
-        <div class="assistant-empty" id="assistant-guest">
-          <p data-i18n="assistant.guest">Sign in to ask questions about your documents. Every answer links to the passages it uses.</p>
-          <button id="assistant-signin" class="button button-primary" type="button" data-i18n="auth.signin">Sign in</button>
-        </div>
-        <div class="assistant-empty" id="assistant-hello" hidden>
+        <div class="assistant-empty" id="assistant-hello">
           <p data-i18n="assistant.hello">Ask anything about your documents.</p>
           <div class="assistant-suggestions" id="assistant-suggestions"></div>
         </div>
       </div>
-      <form id="assistant-form" class="assistant-form" hidden>
+      <form id="assistant-form" class="assistant-form">
         <label for="assistant-question" class="visually-hidden" data-i18n="assistant.question">Question for the assistant</label>
         <textarea id="assistant-question" rows="1" maxlength="4000" required placeholder="Ask about your documents" data-i18n-attr="placeholder:workspace.questionPlaceholder"></textarea>
         <button id="assistant-send" class="assistant-send" type="submit" aria-label="Send question" data-i18n-attr="aria-label:assistant.send">
@@ -233,21 +224,6 @@
     </button>
   </div>
 
-  <dialog id="auth-dialog" aria-labelledby="auth-title">
-    <form id="auth-form" class="auth-form">
-      <button id="close-auth" class="dialog-close" type="button" aria-label="Close" data-i18n-attr="aria-label:auth.close">
-        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
-      </button>
-      <h2 id="auth-title" data-i18n="auth.signin">Sign in</h2>
-      <p data-i18n="auth.privacy">Your documents and questions are private to your account.</p>
-      <label><span data-i18n="auth.username">Username</span><input id="auth-user" name="username" autocomplete="username" required minlength="3"></label>
-      <label><span data-i18n="auth.password">Password</span><input id="auth-password" name="password" type="password" autocomplete="current-password" required></label>
-      <p id="auth-error" class="error" role="alert"></p>
-      <button class="button button-primary primary" type="submit" data-i18n="auth.signin">Sign in</button>
-      <button id="register-switch" class="link-button" type="button" data-i18n="auth.createTitle">Create an account</button>
-    </form>
-  </dialog>
-
   <dialog id="delete-dialog" aria-labelledby="delete-title">
     <div class="confirm">
       <h2 id="delete-title" data-i18n="delete.title">Delete document?</h2>
diff --git a/RAG/CODE/frontend/js/api.mjs b/RAG/CODE/frontend/js/api.mjs
index afe4313..9fdc8c9 100644
--- a/RAG/CODE/frontend/js/api.mjs
+++ b/RAG/CODE/frontend/js/api.mjs
@@ -12,20 +12,13 @@ export class ApiError extends Error {
 
 export function mapApiError(status, detail, retryAfter = null) {
   const details = {
-    'Authentication required.': 'api.authenticationRequired',
     'Rate limit exceeded.': 'api.rateExceeded',
     'Invalid question length.': 'api.invalidQuestion',
-    'Registration disabled.': 'api.registrationDisabled',
-    'Invalid credentials.': 'api.invalidCredentials',
     'File exceeds the size limit.': 'api.fileSize',
     'Document not found.': 'api.documentMissing',
     'Entity not found.': 'api.entityMissing',
-    'Username must be 3-64 letters, digits, dots, underscores, or hyphens.': 'api.usernameRules',
-    'Password must be 8-128 characters.': 'api.passwordRules',
-    'Username is unavailable.': 'api.usernameUnavailable',
   };
   const fallback = {
-    401: t('api.expired'),
     403: t('api.forbidden'),
     409: t('api.modeUnavailable'),
     413: t('api.tooLarge'),
@@ -43,10 +36,9 @@ export async function errorFromResponse(response) {
   return mapApiError(response.status, payload.detail, response.headers.get('Retry-After'));
 }
 
-export async function apiRequest(path, { token, method = 'GET', body, fetchImpl = fetch, raw = false } = {}) {
+export async function apiRequest(path, { method = 'GET', body, fetchImpl = fetch, raw = false } = {}) {
   if (!path.startsWith('/api/')) throw new TypeError('API paths must be same-origin /api/ URLs.');
   const headers = { Accept: raw ? 'text/event-stream' : 'application/json' };
-  if (token) headers.Authorization = `Bearer ${token}`;
   if (body !== undefined && !(body instanceof FormData)) headers['Content-Type'] = 'application/json';
   const response = await fetchImpl(path, {
     method,
diff --git a/RAG/CODE/frontend/js/i18n-workspace.mjs b/RAG/CODE/frontend/js/i18n-workspace.mjs
index e5cfdaf..eebf3ac 100644
--- a/RAG/CODE/frontend/js/i18n-workspace.mjs
+++ b/RAG/CODE/frontend/js/i18n-workspace.mjs
@@ -30,21 +30,12 @@ export const workspaceStrings = {
     'assistant.title': 'Ask RAGIFY',
     'assistant.subtitle': 'Answers from your documents, with sources',
     'assistant.close': 'Close assistant',
-    'assistant.guest': 'Sign in to ask questions about your documents. Every answer links to the passages it uses.',
     'assistant.hello': 'Ask anything about your documents.',
     'assistant.question': 'Question for the assistant',
     'assistant.send': 'Send question',
     'assistant.suggestion.1': 'What are the main topics across my documents?',
     'assistant.suggestion.2': 'Which organisations come up most often?',
     'assistant.suggestion.3': 'Summarise what my documents say about risks.',
-    'auth.close': 'Close',
-    'auth.signin': 'Sign in',
-    'auth.createTitle': 'Create an account',
-    'auth.createButton': 'Create account',
-    'auth.haveAccount': 'I already have an account',
-    'auth.privacy': 'Your documents and questions are private to your account.',
-    'auth.username': 'Username',
-    'auth.password': 'Password',
     'delete.title': 'Delete document?',
     'delete.warning': 'This removes the document and its indexed passages. It cannot be undone.',
     'delete.cancel': 'Cancel',
@@ -118,24 +109,17 @@ export const workspaceStrings = {
     'graph.empty': 'No entities yet. Upload documents; entities appear once extraction finishes.',
     'graph.unconfigured': 'The knowledge graph is not configured on this server.',
     'graph.loadError': 'The knowledge graph could not be loaded.',
-    'api.expired': 'Your session has expired. Please sign in again.',
     'api.forbidden': 'This action is not allowed.',
     'api.modeUnavailable': 'This mode is unavailable. Try Hybrid + reranking.',
     'api.tooLarge': 'The file exceeds the server size limit.',
     'api.rateLimit': 'Too many requests. Please wait and try again.',
     'api.unavailable': 'The service is temporarily unavailable.',
     'api.failed': 'The request could not be completed.',
-    'api.authenticationRequired': 'Authentication required.',
     'api.rateExceeded': 'Rate limit exceeded.',
     'api.invalidQuestion': 'Invalid question length.',
-    'api.registrationDisabled': 'Registration disabled.',
-    'api.invalidCredentials': 'Invalid credentials.',
     'api.fileSize': 'File exceeds the size limit.',
     'api.documentMissing': 'Document not found.',
     'api.entityMissing': 'Entity not found.',
-    'api.usernameRules': 'Username must be 3-64 letters, digits, dots, underscores, or hyphens.',
-    'api.passwordRules': 'Password must be 8-128 characters.',
-    'api.usernameUnavailable': 'Username is unavailable.',
   },
   fr: {
     'workspace.documents': 'Documents',
@@ -166,21 +150,12 @@ export const workspaceStrings = {
     'assistant.title': 'Interroger RAGIFY',
     'assistant.subtitle': 'Des réponses fondées sur vos documents, avec leurs sources',
     'assistant.close': 'Fermer l’assistant',
-    'assistant.guest': 'Connectez-vous pour interroger vos documents. Chaque réponse renvoie aux passages utilisés.',
     'assistant.hello': 'Posez toutes vos questions sur vos documents.',
     'assistant.question': 'Question pour l’assistant',
     'assistant.send': 'Envoyer la question',
     'assistant.suggestion.1': 'Quels sont les principaux thèmes de mes documents ?',
     'assistant.suggestion.2': 'Quelles organisations sont les plus souvent mentionnées ?',
     'assistant.suggestion.3': 'Résumez ce que mes documents disent des risques.',
-    'auth.close': 'Fermer',
-    'auth.signin': 'Se connecter',
-    'auth.createTitle': 'Créer un compte',
-    'auth.createButton': 'Créer le compte',
-    'auth.haveAccount': 'J’ai déjà un compte',
-    'auth.privacy': 'Vos documents et vos questions sont privés et liés à votre compte.',
-    'auth.username': 'Nom d’utilisateur',
-    'auth.password': 'Mot de passe',
     'delete.title': 'Supprimer le document ?',
     'delete.warning': 'Cette action supprime le document et ses passages indexés. Elle est irréversible.',
     'delete.cancel': 'Annuler',
@@ -254,24 +229,17 @@ export const workspaceStrings = {
     'graph.empty': 'Aucune entité pour le moment. Ajoutez des documents ; les entités apparaîtront une fois l’extraction terminée.',
     'graph.unconfigured': 'Le graphe de connaissances n’est pas configuré sur ce serveur.',
     'graph.loadError': 'Impossible de charger le graphe de connaissances.',
-    'api.expired': 'Votre session a expiré. Veuillez vous reconnecter.',
     'api.forbidden': 'Cette action n’est pas autorisée.',
     'api.modeUnavailable': 'Ce mode est indisponible. Essayez Hybride avec reclassement.',
     'api.tooLarge': 'Le fichier dépasse la limite de taille du serveur.',
     'api.rateLimit': 'Trop de requêtes. Veuillez patienter, puis réessayer.',
     'api.unavailable': 'Le service est temporairement indisponible.',
     'api.failed': 'Impossible de terminer la requête.',
-    'api.authenticationRequired': 'Authentification requise.',
     'api.rateExceeded': 'Limite de requêtes dépassée.',
     'api.invalidQuestion': 'Longueur de question invalide.',
-    'api.registrationDisabled': 'Création de compte désactivée.',
-    'api.invalidCredentials': 'Identifiants incorrects.',
     'api.fileSize': 'Le fichier dépasse la taille autorisée.',
     'api.documentMissing': 'Document introuvable.',
     'api.entityMissing': 'Entité introuvable.',
-    'api.usernameRules': 'Le nom d’utilisateur doit contenir de 3 à 64 lettres, chiffres, points, tirets bas ou traits d’union.',
-    'api.passwordRules': 'Le mot de passe doit contenir de 8 à 128 caractères.',
-    'api.usernameUnavailable': 'Ce nom d’utilisateur est indisponible.',
   },
 };
 
diff --git a/RAG/CODE/frontend/js/i18n.mjs b/RAG/CODE/frontend/js/i18n.mjs
index 8bceed7..2884e65 100644
--- a/RAG/CODE/frontend/js/i18n.mjs
+++ b/RAG/CODE/frontend/js/i18n.mjs
@@ -61,8 +61,6 @@ addStrings({
     'meta.description': 'RAGIFY answers questions about your documents and shows the passages each answer is based on.',
     'nav.how': 'How it works',
     'nav.modes': 'Retrieval modes',
-    'nav.signin': 'Sign in',
-    'nav.signout': 'Sign out',
     'nav.home': 'RAGIFY home',
     'nav.main': 'Main navigation',
     'nav.lang': 'Language',
@@ -104,8 +102,6 @@ addStrings({
     'meta.description': 'RAGIFY répond aux questions sur vos documents et montre les passages sur lesquels chaque réponse s’appuie.',
     'nav.how': 'Fonctionnement',
     'nav.modes': 'Modes de recherche',
-    'nav.signin': 'Se connecter',
-    'nav.signout': 'Se déconnecter',
     'nav.home': 'Accueil RAGIFY',
     'nav.main': 'Navigation principale',
     'nav.lang': 'Langue',
diff --git a/RAG/CODE/frontend/js/main.mjs b/RAG/CODE/frontend/js/main.mjs
index a55eefd..51162a3 100644
--- a/RAG/CODE/frontend/js/main.mjs
+++ b/RAG/CODE/frontend/js/main.mjs
@@ -16,8 +16,6 @@ const node = (tag, className, content) => {
   if (content != null) element.textContent = String(content);
   return element;
 };
-let token = sessionStorage.getItem('ragify-token');
-let registerMode = false;
 let pendingDelete = null;
 let busy = false;
 
@@ -28,7 +26,7 @@ initShelf(document.querySelector('[data-shelf]'));
 initStory($('hero-canvas'));
 const logos = [...document.querySelectorAll('[data-logo]')].map(mountLogo);
 const graph = mountGraph($('graph-view'), {
-  request: path => apiRequest(path, { token }),
+  request: path => apiRequest(path),
   onAsk: question => { openAssistant(); askAssistant(question); },
 });
 let currentDocuments = null;
@@ -44,88 +42,32 @@ function warningNode(warning) {
   const page = /^Page (\d+) has little or no extractable text; OCR was not provided\.$/.exec(warning);
   return page ? localized(node('p', 'error'), 'documents.ocrWarning', { page: page[1] }) : node('p', 'error', warning);
 }
-for (const id of ['nav-signin', 'hero-signin', 'footer-signin']) $(id).addEventListener('click', () => $('auth-dialog').showModal());
-$('close-auth').addEventListener('click', () => $('auth-dialog').close());
-$('auth-dialog').addEventListener('close', () => { $('auth-error').textContent = ''; });
-function renderAuthMode() {
-  $('auth-title').textContent = t(registerMode ? 'auth.createTitle' : 'auth.signin');
-  $('auth-form').querySelector('.primary').textContent = t(registerMode ? 'auth.createButton' : 'auth.signin');
-  $('register-switch').textContent = t(registerMode ? 'auth.haveAccount' : 'auth.createTitle');
-}
-$('register-switch').addEventListener('click', () => {
-  registerMode = !registerMode;
-  renderAuthMode();
-  $('auth-password').autocomplete = registerMode ? 'new-password' : 'current-password';
-  $('auth-error').textContent = '';
-});
-
 function showLanding() {
-  token = null;
-  sessionStorage.removeItem('ragify-token');
   $('workspace').hidden = true;
   $('landing').hidden = false;
-  // Account-specific state must not survive into the next session on this tab.
-  for (const id of ['upload-list', 'document-list']) $(id).replaceChildren();
-  currentDocuments = null;
-  $('library-status').textContent = '';
-  $('account').hidden = true;
-  $('nav-signin').hidden = false;
-  graph.reset();
-  // Questions and answers belong to the account that asked them; clear them on sign-out and on session expiry.
-  $('conversation').replaceChildren(localized(node('div', 'chat-empty'), 'documents.begin'));
-  $('assistant-log').querySelectorAll('.turn').forEach(turn => turn.remove());
-  showView('ask');
-  setAssistantSignedIn(false);
   window.scrollTo(0, 0);
 }
 
-async function showWorkspace(user) {
-  $('username').textContent = user.username;
+async function showWorkspace() {
   $('landing').hidden = true;
   $('workspace').hidden = false;
-  $('account').hidden = false;
-  $('nav-signin').hidden = true;
-  $('auth-dialog').close();
-  setAssistantSignedIn(true);
   window.scrollTo(0, 0);
   await loadDocuments();
 }
 
 function handleError(error, target) {
-  if (error?.status === 401 && token) {
-    showLanding();
-    $('auth-dialog').showModal();
-  }
   if (target) target.textContent = error?.message || t('api.failed');
 }
 
-$('auth-form').addEventListener('submit', async event => {
-  event.preventDefault();
-  const username = $('auth-user').value.trim();
-  const password = $('auth-password').value;
-  const button = $('auth-form').querySelector('.primary');
-  button.disabled = true;
-  $('auth-error').textContent = '';
-  try {
-    if (registerMode) {
-      await apiRequest('/api/auth/register', { method: 'POST', body: { username, password } });
-      $('register-switch').click();
-    }
-    const result = await apiRequest('/api/auth/login', { method: 'POST', body: { username, password } });
-    token = result.access_token;
-    sessionStorage.setItem('ragify-token', token);
-    $('auth-password').value = '';
-    await showWorkspace(await apiRequest('/api/auth/me', { token }));
-  } catch (error) {
-    if (registerMode && error.status === 403) { $('register-switch').click(); $('register-switch').hidden = true; }
-    handleError(error, $('auth-error'));
-  } finally { button.disabled = false; }
+for (const id of ['open-workspace', 'footer-open-workspace']) $(id).addEventListener('click', () => {
+  if (location.hash === '#workspace') showWorkspace();
+  else location.hash = 'workspace';
 });
-
-$('signout').addEventListener('click', async () => {
-  try { await apiRequest('/api/auth/logout', { method: 'POST', token }); } catch (_) { /* Local token must still be cleared. */ }
-  showLanding();
+window.addEventListener('hashchange', () => {
+  if (location.hash === '#workspace') showWorkspace();
+  else if (!$('workspace').hidden) showLanding();
 });
+if (location.hash === '#workspace') showWorkspace();
 
 function showView(name) {
   const graphView = name === 'graph';
@@ -179,7 +121,7 @@ async function loadDocuments() {
   localized($('library-status'), 'documents.loading');
   $('document-list').replaceChildren();
   try {
-    const documents = await apiRequest('/api/documents', { token });
+    const documents = await apiRequest('/api/documents');
     currentDocuments = documents;
     renderDocuments(documents);
   } catch (error) { delete $('library-status').dataset.i18nDynamic; handleError(error, $('library-status')); }
@@ -191,7 +133,7 @@ $('confirm-delete').addEventListener('click', async () => {
   const button = $('confirm-delete');
   button.disabled = true;
   try {
-    await apiRequest(`/api/documents/${encodeURIComponent(pendingDelete)}`, { token, method: 'DELETE' });
+    await apiRequest(`/api/documents/${encodeURIComponent(pendingDelete)}`, { method: 'DELETE' });
     $('delete-dialog').close();
     pendingDelete = null;
     await loadDocuments();
@@ -219,7 +161,6 @@ function uploadFile(file) {
   }
   const request = new XMLHttpRequest();
   request.open('POST', '/api/documents');
-  request.setRequestHeader('Authorization', `Bearer ${token}`);
   request.upload.onprogress = event => {
     if (event.lengthComputable) progress.value = Math.round(event.loaded / event.total * 100);
   };
@@ -394,7 +335,7 @@ async function ask(question, mode, topK, research, conversation = $('conversatio
   });
   try {
     const response = await apiRequest('/api/query/stream', {
-      token, method: 'POST', body: { question, mode, top_k: topK, research }, raw: true,
+      method: 'POST', body: { question, mode, top_k: topK, research }, raw: true,
     });
     const reader = response.body.getReader();
     const decoder = new TextDecoder();
@@ -434,21 +375,14 @@ $('question').addEventListener('keydown', event => {
   }
 });
 
-if (token) apiRequest('/api/auth/me', { token }).then(showWorkspace).catch(() => { showLanding(); $('auth-dialog').showModal(); });
-
 // Floating assistant: the same streamed, cited answers, on every page.
 const SUGGESTIONS = ['assistant.suggestion.1', 'assistant.suggestion.2', 'assistant.suggestion.3'];
 let assistantBusy = false;
-function setAssistantSignedIn(signedIn) {
-  $('assistant-guest').hidden = signedIn;
-  $('assistant-hello').hidden = !signedIn || Boolean($('assistant-log').querySelector('.turn'));
-  $('assistant-form').hidden = !signedIn;
-}
 function openAssistant() {
   $('assistant-panel').hidden = false;
   $('assistant-toggle').setAttribute('aria-expanded', 'true');
   requestAnimationFrame(() => $('assistant').classList.add('open'));
-  (token ? $('assistant-question') : $('assistant-signin')).focus();
+  $('assistant-question').focus();
 }
 function closeAssistant() {
   $('assistant').classList.remove('open');
@@ -459,7 +393,7 @@ function closeAssistant() {
   $('assistant-toggle').focus();
 }
 async function askAssistant(question) {
-  if (assistantBusy || !token || !question.trim()) return;
+  if (assistantBusy || !question.trim()) return;
   assistantBusy = true;
   $('assistant-send').disabled = true;
   logos.forEach(logo => logo.setEnergy(1));
@@ -479,7 +413,6 @@ function renderSuggestions() {
 renderSuggestions();
 $('assistant-toggle').addEventListener('click', () => ($('assistant').classList.contains('open') ? closeAssistant() : openAssistant()));
 $('assistant-close').addEventListener('click', closeAssistant);
-$('assistant-signin').addEventListener('click', () => $('auth-dialog').showModal());
 $('assistant-panel').addEventListener('keydown', event => { if (event.key === 'Escape') closeAssistant(); });
 $('assistant-form').addEventListener('submit', event => {
   event.preventDefault();
@@ -495,10 +428,7 @@ $('assistant-question').addEventListener('input', event => {
 $('assistant-question').addEventListener('keydown', event => {
   if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); $('assistant-form').requestSubmit(); }
 });
-setAssistantSignedIn(Boolean(token));
-
 document.addEventListener('langchange', () => {
-  renderAuthMode();
   renderSuggestions();
   if (currentDocuments) renderDocuments(currentDocuments);
   for (const element of document.querySelectorAll('[data-i18n-dynamic]')) {
diff --git a/RAG/CODE/frontend/tests/logic.test.mjs b/RAG/CODE/frontend/tests/logic.test.mjs
index a74d412..111eb5c 100644
--- a/RAG/CODE/frontend/tests/logic.test.mjs
+++ b/RAG/CODE/frontend/tests/logic.test.mjs
@@ -26,8 +26,8 @@ test('French strings and known API details switch with the language', () => {
   try {
     setLang('fr');
     assert.equal(t('graph.askAbout', { name: 'Neo4j' }), 'Poser une question sur Neo4j');
-    assert.equal(mapApiError(401, 'Invalid credentials.').message, 'Identifiants incorrects.');
-    assert.equal(mapApiError(401, 'Unrecognized server detail.').message, t('api.expired'));
+    assert.equal(mapApiError(429, 'Rate limit exceeded.').message, 'Limite de requêtes dépassée.');
+    assert.equal(mapApiError(409, 'Unrecognized server detail.').message, t('api.modeUnavailable'));
   } finally {
     setLang('en');
     if (previous === undefined) delete globalThis.document;
@@ -45,7 +45,7 @@ test('workspace markup and script translation keys exist in both languages', ()
       ...[...source.matchAll(/data-i18n-attr="[^"]+?:([^";]+)"/g)].map(match => match[1]),
     ];
     for (const key of keys) {
-      if (!/^(workspace|assistant|auth|delete|documents|upload|source|research|answer|graph|api)\./.test(key)) continue;
+      if (!/^(workspace|assistant|delete|documents|upload|source|research|answer|graph|api)\./.test(key)) continue;
       assert.ok(workspaceStrings.en[key], `${file}: missing English ${key}`);
       assert.ok(workspaceStrings.fr[key], `${file}: missing French ${key}`);
     }
@@ -83,8 +83,8 @@ test('citation tokenizer preserves text and expands the supported markers', () =
   assert.deepEqual(tokenizeCitations('[1-999999]')[0].numbers, []);
 });
 
-test('API errors map authentication, authorization, conflict, upload, rate and service responses', async () => {
-  const details = new Map([[401, 'Invalid credentials.'], [403, 'Registration disabled.'], [409, 'Graph index missing.'], [413, 'Too big.'], [429, 'Rate limit exceeded.'], [503, 'secret internal error']]);
+test('API errors map conflict, upload, rate and service responses', async () => {
+  const details = new Map([[403, 'Action blocked.'], [409, 'Graph index missing.'], [413, 'Too big.'], [429, 'Rate limit exceeded.'], [503, 'secret internal error']]);
   for (const [status, detail] of details) {
     await assert.rejects(apiRequest('/api/query', {
       fetchImpl: async () => new Response(JSON.stringify({ detail }), {
@@ -97,15 +97,15 @@ test('API errors map authentication, authorization, conflict, upload, rate and s
   assert.match(mapApiError(409).message, /Hybrid/);
 });
 
-test('API client sends JSON or multipart to same-origin paths without leaking token into URL', async () => {
+test('API client sends JSON or multipart to same-origin paths without credentials', async () => {
   const calls = [];
   const fetchImpl = async (...args) => {
     calls.push(args);
     return new Response('{"ok":true}', { headers: { 'Content-Type': 'application/json' } });
   };
-  assert.deepEqual(await apiRequest('/api/auth/me', { token: 'abc', fetchImpl }), { ok: true });
-  assert.equal(calls[0][0], '/api/auth/me');
-  assert.equal(calls[0][1].headers.Authorization, 'Bearer abc');
+  assert.deepEqual(await apiRequest('/api/documents', { fetchImpl }), { ok: true });
+  assert.equal(calls[0][0], '/api/documents');
+  assert.equal('Authorization' in calls[0][1].headers, false);
   const form = new FormData();
   form.append('file', new Blob(['x']), 'a.txt');
   await apiRequest('/api/documents', { method: 'POST', body: form, fetchImpl });
diff --git a/RAG/CODE/tests/test_api.py b/RAG/CODE/tests/test_api.py
index f816b09..78ca879 100644
--- a/RAG/CODE/tests/test_api.py
+++ b/RAG/CODE/tests/test_api.py
@@ -1,7 +1,5 @@
 """HTTP contract tests with a process-local fake pipeline."""
 
-from datetime import datetime, timedelta, timezone
-import hashlib
 import json
 import threading
 
@@ -9,7 +7,6 @@ from fastapi.testclient import TestClient
 import pytest
 
 from backend.api import create_app
-from backend.api.auth import InMemoryUserStore
 from backend.api.settings import ApiSettings
 from backend.nim.client import NimAuthError, NimRateLimitError, NimUnavailableError
 from generation.citations import parse_citations
@@ -79,17 +76,8 @@ class FakeService:
 @pytest.fixture
 def api():
     service = FakeService()
-    users = InMemoryUserStore()
-    client = TestClient(create_app(service, users, ApiSettings(allow_registration=True)))
-    return client, service, users
-
-
-def account(client, username="alice"):
-    registered = client.post("/api/auth/register", json={"username": username, "password": "correct horse"})
-    assert registered.status_code == 201
-    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
-    assert login.status_code == 200
-    return registered.json()["id"], {"Authorization": f"Bearer {login.json()['access_token']}"}
+    client = TestClient(create_app(service, ApiSettings()))
+    return client, service
 
 
 def event_items(response):
@@ -97,73 +85,57 @@ def event_items(response):
             for block in response.text.strip().split("\n\n")]
 
 
-def test_auth_flow_and_expiry(api):
-    client, _, users = api
-    owner, headers = account(client)
-    assert client.get("/api/auth/me", headers=headers).json() == {"id": owner, "username": "alice"}
-    assert client.post("/api/auth/login", json={"username": "alice", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
-    assert client.post("/api/auth/login", json={"username": "missing", "password": "wrong password"}).json() == {"detail": "Invalid credentials."}
-    token = headers["Authorization"].split()[1]
-    token_hash = hashlib.sha256(token.encode()).hexdigest()
-    assert token not in users._sessions and token_hash in users._sessions
-    users.save_session(token_hash, owner, datetime.now(timezone.utc) - timedelta(seconds=1))
-    assert client.get("/api/auth/me", headers=headers).status_code == 401
-    _, headers = account_login(client)
-    assert client.post("/api/auth/logout", headers=headers).status_code == 200
-    assert client.get("/api/auth/me", headers=headers).status_code == 401
-
-
-def account_login(client, username="alice"):
-    login = client.post("/api/auth/login", json={"username": username, "password": "correct horse"})
-    return login.json()["access_token"], {"Authorization": f"Bearer {login.json()['access_token']}"}
-
-
-def test_owner_isolation_and_upload(api):
-    client, service, _ = api
-    alice, a = account(client)
-    bob, b = account(client, "bob")
-    uploaded = client.post("/api/documents", headers=a, files={"file": ("memo.txt", b"fact")})
+def test_local_owner_and_removed_auth_routes(api, monkeypatch):
+    client, service = api
+    assert client.get("/api/documents").status_code == 200
+    assert service.calls[-1] == ("list", "local")
+    for method, path in (("post", "register"), ("post", "login"), ("post", "logout"), ("get", "me")):
+        assert getattr(client, method)(f"/api/auth/{path}").status_code in (404, 405)
+    monkeypatch.setenv("RAGIFY_OWNER_ID", "chosen-owner")
+    custom = TestClient(create_app(service, ApiSettings.from_env()))
+    assert custom.get("/api/documents").status_code == 200
+    assert service.calls[-1] == ("list", "chosen-owner")
+
+
+def test_local_owner_and_upload(api):
+    client, service = api
+    uploaded = client.post("/api/documents", files={"file": ("memo.txt", b"fact")})
     assert uploaded.status_code == 200 and uploaded.json()["doc_id"] == "doc-1"
-    assert service.calls[-1] == ("index", alice, b"fact", "memo.txt")
-    assert client.get("/api/documents", headers=b).json() == []
-    assert client.delete("/api/documents/doc-1", headers=b).status_code == 404
-    assert client.post("/api/query", headers=b, json={"question": "A question?"}).status_code == 200
-    assert service.calls[-1][1] == bob
-    assert client.get("/api/documents", headers=a).json()[0]["doc_id"] == "doc-1"
-    assert client.delete("/api/documents/doc-1", headers=a).status_code == 200
+    assert service.calls[-1] == ("index", "local", b"fact", "memo.txt")
+    assert client.get("/api/documents").json()[0]["doc_id"] == "doc-1"
+    assert client.post("/api/query", json={"question": "A question?"}).status_code == 200
+    assert service.calls[-1][1] == "local"
+    assert client.delete("/api/documents/doc-1").status_code == 200
 
 
 def test_upload_limit_and_ingestion_error(api):
-    client, service, users = api
-    _, headers = account(client)
-    limited = TestClient(create_app(service, users, ApiSettings(max_upload_bytes=3)))
-    assert limited.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abcd")}).status_code == 413
+    client, service = api
+    limited = TestClient(create_app(service, ApiSettings(max_upload_bytes=3)))
+    assert limited.post("/api/documents", files={"file": ("x.txt", b"abcd")}).status_code == 413
     assert not service.calls
     service.error = IngestionError("Unsupported file type.")
-    response = client.post("/api/documents", headers=headers, files={"file": ("x.txt", b"abc")})
+    response = client.post("/api/documents", files={"file": ("x.txt", b"abc")})
     assert response.status_code == 400 and response.json() == {"detail": "Unsupported file type."}
 
 
 def test_upload_indexes_off_event_loop():
     service = FakeService()
-    app = create_app(service, InMemoryUserStore(), ApiSettings(allow_registration=True))
+    app = create_app(service, ApiSettings())
 
     @app.get("/loop-thread")
     async def loop_thread():
         return {"thread_id": threading.get_ident()}
 
     with TestClient(app) as client:
-        _, headers = account(client)
         loop_thread_id = client.get("/loop-thread").json()["thread_id"]
-        response = client.post("/api/documents", headers=headers, files={"file": ("memo.txt", b"fact")})
+        response = client.post("/api/documents", files={"file": ("memo.txt", b"fact")})
     assert response.status_code == 200
     assert service.index_thread_id is not None and service.index_thread_id != loop_thread_id
 
 
 def test_query_response_research_and_validation(api):
-    client, service, _ = api
-    _, headers = account(client)
-    plain = client.post("/api/query", headers=headers, json={"question": "What?"})
+    client, service = api
+    plain = client.post("/api/query", json={"question": "What?"})
     assert plain.status_code == 200
     data = plain.json()
     assert data["answer"] == "A fact [1]." and data["citations"]["coverage"] == 1.0
@@ -172,104 +144,76 @@ def test_query_response_research_and_validation(api):
     assert data["sources"][0]["candidate"]["doc_id"] == "doc-1"
     assert data["timings_s"] == {"total": 0.2} and data["prompt_version"] == "v1" and data["model"] == "fake-model"
     assert "trace" not in data
-    research = client.post("/api/query", headers=headers, json={"question": "What?", "research": True})
+    research = client.post("/api/query", json={"question": "What?", "research": True})
     assert research.json()["trace"]["bm25_terms"]["fact"] == 2.5
     for bad in ({"question": "?", "mode": "unknown"}, {"question": "?", "top_k": 50, "candidates": 3}, {"question": "  "}):
-        assert client.post("/api/query", headers=headers, json=bad).status_code == 422
+        assert client.post("/api/query", json=bad).status_code == 422
     assert service.calls[-1][0] == "query"  # invalid inputs never reach the service
 
 
 def test_sse_order_reset_and_sanitized_error(api):
-    client, service, _ = api
-    _, headers = account(client)
-    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
+    client, service = api
+    events = event_items(client.post("/api/query/stream", json={"question": "What?"}))
     assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "delta", "final"]
     assert events[2][1] == "token_budget" and "trace" not in events[-1][1]
     service.stream_error = RuntimeError("secret NVIDIA_API_KEY=abc")
-    events = event_items(client.post("/api/query/stream", headers=headers, json={"question": "What?"}))
+    events = event_items(client.post("/api/query/stream", json={"question": "What?"}))
     assert [kind for kind, _ in events] == ["retrieved", "delta", "reset", "error"]
     assert "secret" not in str(events[-1]) and "stack" not in str(events[-1])
 
 
 def test_rate_limit_health_cors_and_nim_errors(api):
-    client, service, users = api
-    _, headers = account(client)
-    limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
-    assert limited.post("/api/query", headers=headers, json={"question": "First?"}).status_code == 200
-    response = limited.post("/api/query", headers=headers, json={"question": "Second?"})
+    client, service = api
+    limited = TestClient(create_app(service, ApiSettings(rate_capacity=1, rate_per_minute=1)))
+    assert limited.post("/api/query", json={"question": "First?"}).status_code == 200
+    response = limited.post("/api/query", json={"question": "Second?"})
     assert response.status_code == 429 and int(response.headers["Retry-After"]) > 0
-    upload_limited = TestClient(create_app(service, users, ApiSettings(rate_capacity=1, rate_per_minute=1)))
-    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("a.txt", b"a")}).status_code == 200
-    assert upload_limited.post("/api/documents", headers=headers, files={"file": ("b.txt", b"b")}).status_code == 429
+    upload_limited = TestClient(create_app(service, ApiSettings(rate_capacity=1, rate_per_minute=1)))
+    assert upload_limited.post("/api/documents", files={"file": ("a.txt", b"a")}).status_code == 200
+    assert upload_limited.post("/api/documents", files={"file": ("b.txt", b"b")}).status_code == 429
     health = client.get("/api/health")
     assert health.json() == {"status": "ok"} and "secret" not in health.text.lower()
     assert health.headers["X-Content-Type-Options"] == "nosniff"
     assert health.headers["Referrer-Policy"] == "no-referrer"
     assert health.headers["X-Frame-Options"] == "DENY"
     assert "access-control-allow-origin" not in client.get("/api/health", headers={"Origin": "https://evil.example"}).headers
-    cors = TestClient(create_app(service, users, ApiSettings(allowed_origins=("https://allowed.example",))))
+    cors = TestClient(create_app(service, ApiSettings(allowed_origins=("https://allowed.example",))))
     assert cors.get("/api/health", headers={"Origin": "https://allowed.example"}).headers["access-control-allow-origin"] == "https://allowed.example"
     for exc, status in ((NimAuthError("private key"), 502), (NimRateLimitError("private key"), 503), (NimUnavailableError("private key"), 503)):
         service.error = exc
-        response = client.post("/api/query", headers=headers, json={"question": "What?"})
+        response = client.post("/api/query", json={"question": "What?"})
         assert response.status_code == status and "private key" not in response.text
     service.error = RuntimeError("private key")
-    response = client.post("/api/query", headers=headers, json={"question": "What?"})
+    response = client.post("/api/query", json={"question": "What?"})
     assert response.status_code == 500 and "private key" not in response.text
     assert response.headers["X-Content-Type-Options"] == "nosniff"
 
 
-def test_settings_defaults_and_registration_gate(monkeypatch):
-    for key in ("RAGIFY_ALLOW_REGISTRATION", "RAGIFY_ALLOWED_ORIGINS", "RAGIFY_SESSION_HOURS",
-                "RAGIFY_LOGIN_RATE_CAPACITY", "RAGIFY_LOGIN_RATE_PER_MINUTE"):
-        monkeypatch.delenv(key, raising=False)
+def test_settings_defaults(monkeypatch):
+    monkeypatch.delenv("RAGIFY_OWNER_ID", raising=False)
+    monkeypatch.delenv("RAGIFY_ALLOWED_ORIGINS", raising=False)
     settings = ApiSettings.from_env()
-    assert not settings.allow_registration and settings.allowed_origins == () and settings.session_hours == 12
-    assert settings.login_rate_capacity == 10 and settings.login_rate_per_minute == 5
-    client = TestClient(create_app(FakeService(), InMemoryUserStore(), settings))
-    assert client.post("/api/auth/register", json={"username": "alice", "password": "correct horse"}).status_code == 403
-
-
-def test_login_rate_limit_by_username_across_ips_and_unknown_users(monkeypatch):
-    app = create_app(FakeService(), InMemoryUserStore(), ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
-    first_ip = TestClient(app, client=("198.51.100.1", 50000))
-    second_ip = TestClient(app, client=("198.51.100.2", 50000))
-    body = {"username": "Missing", "password": "wrong password"}
-    assert first_ip.post("/api/auth/login", json=body).status_code == 401
-    assert second_ip.post("/api/auth/login", json={**body, "username": "missing"}).status_code == 401
-    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
-    blocked = first_ip.post("/api/auth/login", json=body)
-    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
-    assert blocked.json() == {"detail": "Rate limit exceeded."}
-
-
-def test_login_rate_limit_by_ip_across_usernames_before_verification(monkeypatch):
-    users = InMemoryUserStore()
-    users.create_user("alice", "correct horse")
-    users.create_user("bob", "correct horse")
-    app = create_app(FakeService(), users, ApiSettings(login_rate_capacity=2, login_rate_per_minute=0.01))
-    same_ip = TestClient(app, client=("198.51.100.3", 50000))
-    assert same_ip.post("/api/auth/login", json={"username": "alice", "password": "correct horse"}).status_code == 200
-    assert same_ip.post("/api/auth/login", json={"username": "bob", "password": "wrong password"}).status_code == 401
-    monkeypatch.setattr("backend.api.app.authenticate", lambda *_: pytest.fail("blocked login verified a password"))
-    blocked = same_ip.post("/api/auth/login", json={"username": "unknown", "password": "wrong password"})
-    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
+    assert settings.owner_id == "local" and settings.allowed_origins == ()
+    with pytest.raises(ValueError, match="positive"):
+        ApiSettings(owner_id="")
 
 
-def test_login_rate_settings_from_env(monkeypatch):
-    monkeypatch.setenv("RAGIFY_LOGIN_RATE_CAPACITY", "3")
-    monkeypatch.setenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "1.5")
-    settings = ApiSettings.from_env()
-    assert settings.login_rate_capacity == 3 and settings.login_rate_per_minute == 1.5
+def test_rate_limit_uses_client_host():
+    app = create_app(FakeService(), ApiSettings(rate_capacity=1, rate_per_minute=0.01))
+    first = TestClient(app, client=("198.51.100.1", 50000))
+    second = TestClient(app, client=("198.51.100.2", 50000))
+    assert first.post("/api/query", json={"question": "First?"}).status_code == 200
+    blocked = first.post("/api/query", json={"question": "Second?"})
+    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0
+    assert second.post("/api/query", json={"question": "Third?"}).status_code == 200
 
 
 def test_unavailable_mode_returns_409_and_safe_stream_error(api):
     from pipeline.contracts import ModeUnavailable
-    client, service, _ = api
-    _, headers = account(client)
+    client, service = api
     service.error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
-    r = client.post("/api/query", json={"question": "q", "mode": "graphrag"}, headers=headers)
+    r = client.post("/api/query", json={"question": "q", "mode": "graphrag"})
     assert r.status_code == 409 and r.json() == {"detail": "graphrag mode needs the knowledge-graph index"}
     service.stream_error = ModeUnavailable("graphrag mode needs the knowledge-graph index")
-    items = event_items(client.post("/api/query/stream", json={"question": "q", "mode": "graphrag"}, headers=headers))
+    items = event_items(client.post("/api/query/stream", json={"question": "q", "mode": "graphrag"}))
     assert items[-1] == ("error", {"detail": "graphrag mode needs the knowledge-graph index"})
diff --git a/RAG/CODE/tests/test_auth.py b/RAG/CODE/tests/test_auth.py
deleted file mode 100644
index ca65620..0000000
--- a/RAG/CODE/tests/test_auth.py
+++ /dev/null
@@ -1,56 +0,0 @@
-"""Account and session properties at the API trust boundary."""
-
-from datetime import datetime, timedelta, timezone
-import hashlib
-import secrets
-
-import pytest
-
-from backend.api.auth import InMemoryUserStore, authenticate, hash_password, validate_credentials, verify_password
-
-
-def test_password_hash_uses_random_salt_and_verified_parameters():
-    first = hash_password("correct horse battery")
-    second = hash_password("correct horse battery")
-    assert first != second
-    assert first.startswith("scrypt$16384$8$1$")
-    assert verify_password("correct horse battery", first)
-    assert not verify_password("wrong password", first)
-    assert not verify_password("correct horse battery", first.replace("$16384$", "$2$"))
-    assert not verify_password("correct horse battery", "broken")
-
-
-def test_accounts_have_stable_ids_and_case_insensitive_unique_names():
-    store = InMemoryUserStore()
-    user = store.create_user("Alice", "a strong password")
-    assert user.id != user.username
-    assert store.get_user_by_username("alice") == user
-    assert store.get_user_by_id(user.id) == user
-    assert authenticate(store, "ALICE", "a strong password") == user
-    assert authenticate(store, "Alice", "incorrect") is None
-    assert authenticate(store, "nobody", "a strong password") is None
-    with pytest.raises(ValueError, match="unavailable"):
-        store.create_user("ALICE", "another strong password")
-
-
-def test_credential_length_limits():
-    for username, password in (("ab", "a strong password"), ("a" * 65, "a strong password"),
-                               ("valid", "short"), ("valid", "a" * 129)):
-        with pytest.raises(ValueError):
-            validate_credentials(username, password)
-
-
-def test_only_token_hash_is_stored_and_expiry_is_enforced():
-    store = InMemoryUserStore()
-    user = store.create_user("alice", "a strong password")
-    token = secrets.token_urlsafe(32)
-    token_hash = hashlib.sha256(token.encode()).hexdigest()
-    store.save_session(token_hash, user.id, datetime.now(timezone.utc) + timedelta(hours=12))
-    assert store.get_session(token_hash) == user.id
-    assert store.get_session(token) is None
-    assert token not in repr(store._sessions)
-    store.delete_session(token_hash)
-    assert store.get_session(token_hash) is None
-    store.save_session(token_hash, user.id, datetime.now(timezone.utc) - timedelta(seconds=1))
-    assert store.get_session(token_hash) is None
-    assert token_hash not in store._sessions
diff --git a/RAG/CODE/tests/test_graph_api.py b/RAG/CODE/tests/test_graph_api.py
index 0670ad6..6d7ddde 100644
--- a/RAG/CODE/tests/test_graph_api.py
+++ b/RAG/CODE/tests/test_graph_api.py
@@ -5,10 +5,8 @@ import threading
 from fastapi.testclient import TestClient
 
 from backend.api import create_app
-from backend.api.auth import InMemoryUserStore
 from backend.api.settings import ApiSettings
 from pipeline.service import RagPipeline
-from tests.test_api import account
 
 
 class FakeGraph:
@@ -26,41 +24,38 @@ class FakeGraph:
         return self.data.get(owner, {}).get("entity") if ekey == "alice|person" else None
 
 
-def test_graph_routes_owner_auth_validation_and_threadpool():
+def test_graph_routes_owner_validation_and_threadpool():
     graph = FakeGraph()
-    app = create_app(RagPipeline(None, None, graph=graph), InMemoryUserStore(), ApiSettings(allow_registration=True))
+    service = RagPipeline(None, None, graph=graph)
+    app = create_app(service, ApiSettings())
 
     @app.get("/loop-thread")
     async def loop_thread():
         return {"id": threading.get_ident()}
 
     with TestClient(app) as client:
-        alice, a = account(client)
-        bob, b = account(client, "bob")
-        graph.data[alice] = {
+        graph.data["local"] = {
             "nodes": [{"id": "alice|person", "name": "Alice", "type": "PERSON", "degree": 3, "mentions": 2}],
             "edges": [], "stats": {"entities": 2, "relations": 1, "truncated": True},
             "entity": {"id": "alice|person", "name": "Alice", "type": "PERSON", "description": "engineer",
                        "neighbours": [], "passages": []},
         }
         loop_id = client.get("/loop-thread").json()["id"]
-        assert client.get("/api/graph").status_code == 401
-        assert client.get("/api/graph/entities/alice%7Cperson").status_code == 401
-        assert client.get("/api/graph?limit=0", headers=a).status_code == 422
-        assert client.get("/api/graph?limit=501", headers=a).status_code == 422
-        assert client.get("/api/graph?limit=1", headers=a).json()["nodes"][0]["id"] == "alice|person"
-        assert graph.calls[-1][:3] == ("overview", alice, 1)
+        assert client.get("/api/graph?limit=0").status_code == 422
+        assert client.get("/api/graph?limit=501").status_code == 422
+        assert client.get("/api/graph?limit=1").json()["nodes"][0]["id"] == "alice|person"
+        assert graph.calls[-1][:3] == ("overview", "local", 1)
         assert graph.calls[-1][3] != loop_id
-        assert client.get("/api/graph", headers=b).json()["nodes"] == []
-        assert graph.calls[-1][1:3] == (bob, 150)
-        missing = client.get("/api/graph/entities/alice%7Cperson", headers=b)
+        missing = client.get("/api/graph/entities/unknown")
         assert missing.status_code == 404 and missing.json() == {"detail": "Entity not found."}
-        assert client.get("/api/graph/entities/alice%7Cperson", headers=a).json()["id"] == "alice|person"
+        assert client.get("/api/graph/entities/alice%7Cperson").json()["id"] == "alice|person"
         assert graph.calls[-1][3] != loop_id
+        other = TestClient(create_app(service, ApiSettings(owner_id="other")))
+        assert other.get("/api/graph").json()["nodes"] == []
+        assert graph.calls[-1][1:3] == ("other", 150)
 
 
 def test_graph_routes_without_index_return_409():
-    client = TestClient(create_app(RagPipeline(None, None), InMemoryUserStore(), ApiSettings(allow_registration=True)))
-    _, headers = account(client)
-    assert client.get("/api/graph", headers=headers).status_code == 409
-    assert client.get("/api/graph/entities/anything", headers=headers).status_code == 409
+    client = TestClient(create_app(RagPipeline(None, None), ApiSettings()))
+    assert client.get("/api/graph").status_code == 409
+    assert client.get("/api/graph/entities/anything").status_code == 409
diff --git a/RAG/CODE/tests/test_users_neo4j_integration.py b/RAG/CODE/tests/test_users_neo4j_integration.py
deleted file mode 100644
index e0c324f..0000000
--- a/RAG/CODE/tests/test_users_neo4j_integration.py
+++ /dev/null
@@ -1,50 +0,0 @@
-"""Neo4j account/session store against a running Neo4j (skipped when unavailable). Test* labels, cleaned up."""
-from datetime import datetime, timedelta, timezone
-import uuid
-
-import pytest
-
-from tests.test_store_integration import _store
-
-pytest.importorskip("neo4j")
-from backend.api.auth import authenticate  # noqa: E402
-from backend.users_neo4j import Neo4jUserStore  # noqa: E402
-
-
-@pytest.fixture
-def users():
-    s = _store()
-    u = Neo4jUserStore(s)
-    u.ensure_schema()
-    yield u
-    s._run("MATCH (n) WHERE n:TestUser OR n:TestSession DETACH DELETE n")
-    s.close()
-
-
-def test_users_persist_and_are_unique_case_insensitively(users):
-    name = f"user{uuid.uuid4().hex[:8]}"
-    created = users.create_user(name, "correct horse")
-    assert users.get_user_by_username(name.upper()) == created == users.get_user_by_id(created.id)
-    assert authenticate(users, name, "correct horse") == created and authenticate(users, name, "wrong pass") is None
-    with pytest.raises(ValueError, match="unavailable"):
-        users.create_user(name.upper(), "another password")
-    assert users.s._run("MATCH (u:TestUser {id: $id}) RETURN u.password_hash AS h", id=created.id)[0]["h"].startswith("scrypt$")
-
-
-def test_sessions_expire_and_delete(users):
-    now = datetime.now(timezone.utc)
-    users.save_session("live", "u1", now + timedelta(hours=1))
-    users.save_session("old", "u1", now - timedelta(seconds=1))
-    assert users.get_session("live") == "u1" and users.get_session("old") is None
-    assert not users.s._run("MATCH (s:TestSession {token_hash: 'old'}) RETURN s")
-    users.delete_session("live")
-    assert users.get_session("live") is None
-
-
-def test_purge_removes_only_expired_sessions(users):
-    now = datetime.now(timezone.utc)
-    users.save_session("keep", "u2", now + timedelta(hours=1))
-    users.save_session("gone", "u2", now - timedelta(minutes=1))
-    assert users.purge_expired_sessions() >= 1
-    assert users.get_session("keep") == "u2"
-    assert not users.s._run("MATCH (s:TestSession {token_hash: 'gone'}) RETURN s")
diff --git a/README.md b/README.md
index d29d1be..7dd2265 100644
--- a/README.md
+++ b/README.md
@@ -57,9 +57,7 @@ docker compose --env-file .env -f RAG/CODE/configs/docker-compose.yml up -d
 RAG/CODE/scripts/serve.sh       # http://127.0.0.1:8000
 ```
 
-Self-registration is off by default. Set `RAGIFY_ALLOW_REGISTRATION=true` in `.env` to create accounts from the
-sign-in dialog. Other settings (session length, upload size, rate limits, allowed origins) are read from
-`RAGIFY_*` variables in `RAG/CODE/backend/api/settings.py`.
+There is no sign-in: anyone who can reach the port can use the app and its NVIDIA key, so keep `RAGIFY_HOST` on localhost.
 
 ## Tests
 
diff --git a/agent-out/p13-noauth.md b/agent-out/p13-noauth.md
new file mode 100644
index 0000000..6e9d021
--- /dev/null
+++ b/agent-out/p13-noauth.md
@@ -0,0 +1,12 @@
+## Handoff: p13-noauth
+Objective / Agent / Dependencies: Remove account and session flow for one local owner; Codex; existing RAGIFY API and static frontend.
+
+Files changed: `RAG/CODE/backend/api/app.py`, `ratelimit.py`, `schemas.py`, `settings.py`, `backend/main.py`, `RAG/CODE/tests/test_api.py`, `test_graph_api.py`, `RAG/CODE/frontend/index.html`, `css/style.css`, `js/main.mjs`, `js/api.mjs`, `js/i18n.mjs`, `js/i18n-workspace.mjs`, `frontend/tests/logic.test.mjs`, `README.md`. Deleted `backend/api/auth.py`, `backend/users_neo4j.py`, `backend/manage.py`, `tests/test_auth.py`, `tests/test_users_neo4j_integration.py`.
+
+Decisions (and alternatives rejected): Fixed `User(id=RAGIFY_OWNER_ID or "local", username="local")` in the API factory; preserved service owner scoping. Request limiter uses client host. Removed account and session implementation rather than leaving dead code. No Neo4j data or migrations changed.
+
+Tests run: `UV_CACHE_DIR=/private/tmp/ragify-p13-uv-cache UV_OFFLINE=1 RAG/CODE/scripts/test.sh` -> 139 passed, 11 skipped (Neo4j integration service unavailable). `node --test RAG/CODE/frontend/tests/` -> 12 passed. `rg -n -i 'sign ?in|signin|login|password|register|ragify-token' RAG/CODE/frontend` -> no matches. `git diff --check` -> passed.
+
+Known limitations / open questions: Browser navigation and live Neo4j/NVIDIA calls were not exercised in this sandbox. Removing sign-in means anyone who can reach the server port can use the application and its hosted inference key; README directs keeping `RAGIFY_HOST` on localhost.
+
+Next actions: Cross-review the uncommitted worktree diff; run live integration and browser smoke checks in an environment with the services available.
```
