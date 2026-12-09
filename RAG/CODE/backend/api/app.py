"""FastAPI factory; all service state belongs to the application instance."""

import hashlib
import json
import secrets
import unicodedata
from datetime import datetime, timedelta, timezone

from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse, StreamingResponse
from starlette.concurrency import run_in_threadpool

from backend.nim.client import NimRateLimitError, NimResponseError, NimUnavailableError
from backend.observability import RequestMiddleware, identify_user, log_exception, readiness_checks, record_result
from ingestion.validation import IngestionError
from pipeline.contracts import ModeUnavailable, QuerySettings, RagService

from .auth import User, UserStore, authenticate, validate_credentials
from .ratelimit import TokenBucket
from .schemas import Credentials, QueryRequest
from .settings import ApiSettings


MODEL_FAILURE = "The model response could not be completed. Please try again."


def create_app(service: RagService, users: UserStore, settings: ApiSettings) -> FastAPI:
    app = FastAPI()
    app.add_middleware(CORSMiddleware, allow_origins=list(settings.allowed_origins), allow_methods=["*"],
                       allow_headers=["*"], expose_headers=["X-Request-ID"])
    app.add_middleware(RequestMiddleware)
    limiter = TokenBucket(settings.rate_capacity, settings.rate_per_minute)
    login_ip_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)
    login_username_limiter = TokenBucket(settings.login_rate_capacity, settings.login_rate_per_minute)

    @app.exception_handler(IngestionError)
    async def ingestion_error(_request: Request, exc: IngestionError):
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.exception_handler(ModeUnavailable)
    async def mode_unavailable(_request: Request, exc: ModeUnavailable):
        return JSONResponse(status_code=409, content={"detail": str(exc)})

    @app.exception_handler(NimResponseError)
    async def nim_error(_request: Request, exc: NimResponseError):
        status = 503 if isinstance(exc, (NimRateLimitError, NimUnavailableError)) else 502
        return JSONResponse(status_code=status, content={"detail": "Inference service unavailable."})

    open_user = User("open-workspace", "guest", "")

    def current_user(request: Request) -> User:
        if settings.open_workspace:
            identify_user(request.state, open_user.id)
            return open_user
        scheme, _, token = request.headers.get("authorization", "").partition(" ")
        if scheme.lower() != "bearer" or not token or not token.isascii():
            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
        user_id = users.get_session(hashlib.sha256(token.encode()).hexdigest())
        user = users.get_user_by_id(user_id) if user_id else None
        if user is None:
            raise HTTPException(401, "Authentication required.", headers={"WWW-Authenticate": "Bearer"})
        identify_user(request.state, user.id)
        return user

    def limited(request: Request, user: User = Depends(current_user)) -> User:
        # one shared account in open mode, so limit each visitor by address instead
        key = (request.client.host if request.client else "unknown") if settings.open_workspace else user.id
        retry = limiter.take(key)
        if retry is not None:
            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(retry)})
        return user

    def query_input(body: QueryRequest, request: Request) -> QuerySettings:
        if not body.question.strip() or len(body.question) > settings.max_question_chars:
            raise HTTPException(422, "Invalid question length.")
        try:
            validated = QuerySettings(mode=body.mode, top_k=body.top_k, candidates=body.candidates, research=body.research)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from None
        request.state.query = {"mode": validated.mode, "top_k": validated.top_k}
        return validated

    def result_data(result, research: bool):
        answer = result.answer
        payload = {
            "question": result.question, "mode": result.mode, "answer": answer.text,
            "citations": jsonable_encoder(answer.citations), "sources": jsonable_encoder(answer.sources),
            "retrieved": jsonable_encoder(result.retrieved), "timings_s": result.timings_s,
            "insufficient_evidence": answer.insufficient_evidence,
            "prompt_version": answer.prompt_version, "model": answer.model,
        }
        if research:
            payload["trace"] = jsonable_encoder(result.trace)
        return payload

    @app.post("/api/auth/register", status_code=201)
    def register(body: Credentials, request: Request):
        if not settings.allow_registration:
            raise HTTPException(403, "Registration disabled.")
        try:
            validate_credentials(body.username, body.password)
            user = users.create_user(body.username, body.password)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from None
        identify_user(request.state, user.id)
        return {"id": user.id, "username": user.username}

    @app.post("/api/auth/login")
    def login(body: Credentials, request: Request):
        retry_ip = login_ip_limiter.take(request.client.host if request.client else "unknown")
        retry_username = login_username_limiter.take(body.username.casefold())
        if retry_ip is not None or retry_username is not None:
            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(max(retry_ip or 0, retry_username or 0))})
        user = authenticate(users, body.username, body.password)
        if user is None:
            raise HTTPException(401, "Invalid credentials.")
        identify_user(request.state, user.id)
        token = secrets.token_urlsafe(32)
        users.save_session(hashlib.sha256(token.encode()).hexdigest(), user.id,
                           datetime.now(timezone.utc) + timedelta(hours=settings.session_hours))
        return {"access_token": token, "token_type": "bearer", "expires_in": settings.session_hours * 3600}

    @app.post("/api/auth/logout")
    def logout(request: Request, _user: User = Depends(current_user)):
        token = request.headers["authorization"].partition(" ")[2]
        users.delete_session(hashlib.sha256(token.encode()).hexdigest())
        return {"ok": True}

    @app.get("/api/auth/me")
    def me(user: User = Depends(current_user)):
        return {"id": user.id, "username": user.username}

    @app.post("/api/documents")
    async def upload(file: UploadFile = File(...), user: User = Depends(limited)):
        filename = file.filename or ""
        if "/" in filename or "\\" in filename or any(unicodedata.category(c) == "Cc" for c in filename):
            raise HTTPException(400, "Invalid upload filename.")
        # shortcut: simultaneous uploads can pass this check; use an atomic store guard if strict concurrency is needed.
        if len(service.list_documents(user.id)) >= settings.max_documents_per_user:
            raise HTTPException(409, "Document limit reached.")
        chunks = []
        size = 0
        while block := await file.read(min(64 * 1024, settings.max_upload_bytes - size + 1)):
            size += len(block)
            if size > settings.max_upload_bytes:
                raise HTTPException(413, "File exceeds the size limit.")
            chunks.append(block)
        report = await run_in_threadpool(service.index, user.id, b"".join(chunks), filename)
        return jsonable_encoder(report)

    @app.get("/api/documents")
    def documents(user: User = Depends(current_user)):
        return service.list_documents(user.id)

    @app.delete("/api/documents/{doc_id}")
    def delete_document(doc_id: str, user: User = Depends(current_user)):
        if not service.delete_document(user.id, doc_id):
            raise HTTPException(404, "Document not found.")
        return {"ok": True}

    @app.get("/api/graph")
    def graph_overview(limit: int = Query(default=150, ge=1, le=500), user: User = Depends(current_user)):
        return service.graph_overview(user.id, limit)

    @app.get("/api/graph/entities/{ekey}")
    def graph_entity(ekey: str, user: User = Depends(current_user)):
        entity = service.graph_entity(user.id, ekey)
        if entity is None:
            raise HTTPException(404, "Entity not found.")
        return entity

    @app.post("/api/query")
    def query(body: QueryRequest, request: Request, user: User = Depends(limited)):
        result = service.query(user.id, body.question, query_input(body, request))
        record_result(request.state, result)
        if result.answer.failure:  # no real answer for a technical reason: an error, never a refusal
            raise HTTPException(502, MODEL_FAILURE)
        return result_data(result, body.research)

    @app.post("/api/query/stream")
    def query_stream(body: QueryRequest, request: Request, user: User = Depends(limited)):
        query_settings = query_input(body, request)

        def events():
            try:
                for event in service.query_stream(user.id, body.question, query_settings):
                    if event.kind == "final":
                        record_result(request.state, event.data)
                        if event.data.answer.failure:
                            yield f"event: error\ndata: {json.dumps({'detail': MODEL_FAILURE})}\n\n"
                            return
                    data = result_data(event.data, body.research) if event.kind == "final" else jsonable_encoder(event.data)
                    yield f"event: {event.kind}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"
            except ModeUnavailable as exc:  # our own configuration message, safe to show
                request.state.query["outcome"] = "error"
                yield f"event: error\ndata: {json.dumps({'detail': str(exc)})}\n\n"
            except Exception as exc:
                request.state.query["outcome"] = "error"
                log_exception(exc)
                yield 'event: error\ndata: {"detail":"Query could not be completed."}\n\n'

        return StreamingResponse(events(), media_type="text/event-stream", headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})

    if settings.open_workspace:
        @app.get("/", include_in_schema=False)
        def home():  # no accounts, so the landing page is skipped too
            return RedirectResponse("/workspace/", status_code=307)

    @app.get("/api/health")
    def health():
        return {"status": "ok", "demo_banner": settings.demo_banner, "open_workspace": settings.open_workspace, "max_upload_bytes": settings.max_upload_bytes}

    @app.get("/api/ready")
    def ready():
        checks = readiness_checks(service)
        if all(checks.values()):
            return {"status": "ready"}
        return JSONResponse({"status": "not_ready", "checks": checks}, status_code=503)

    return app
