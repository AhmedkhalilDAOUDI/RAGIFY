"""FastAPI factory; all service state belongs to the application instance."""

import json
import unicodedata

from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from starlette.concurrency import run_in_threadpool

from backend.nim.client import NimRateLimitError, NimResponseError, NimUnavailableError
from backend.observability import RequestMiddleware, identify_user, log_exception, readiness_checks, record_result
from ingestion.validation import IngestionError
from pipeline.contracts import ModeUnavailable, QuerySettings, RagService

from .ratelimit import TokenBucket
from .schemas import QueryRequest
from .settings import ApiSettings


MODEL_FAILURE = "The model response could not be completed. Please try again."
# No accounts: every visitor works in one shared workspace, stored under this owner id.
OWNER = "open-workspace"


def create_app(service: RagService, settings: ApiSettings) -> FastAPI:
    app = FastAPI()
    app.add_middleware(CORSMiddleware, allow_origins=list(settings.allowed_origins), allow_methods=["*"],
                       allow_headers=["*"], expose_headers=["X-Request-ID"])
    app.add_middleware(RequestMiddleware)
    limiter = TokenBucket(settings.rate_capacity, settings.rate_per_minute)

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

    def current_user(request: Request) -> str:
        identify_user(request.state, OWNER)
        return OWNER

    def limited(request: Request, owner: str = Depends(current_user)) -> str:
        # one shared workspace, so limit each visitor by address
        retry = limiter.take(request.client.host if request.client else "unknown")
        if retry is not None:
            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(retry)})
        return owner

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

    @app.post("/api/documents")
    async def upload(file: UploadFile = File(...), user: str = Depends(limited)):
        filename = file.filename or ""
        if "/" in filename or "\\" in filename or any(unicodedata.category(c) == "Cc" for c in filename):
            raise HTTPException(400, "Invalid upload filename.")
        # shortcut: simultaneous uploads can pass this check; use an atomic store guard if strict concurrency is needed.
        if len(service.list_documents(user)) >= settings.max_documents_per_user:
            raise HTTPException(409, "Document limit reached.")
        chunks = []
        size = 0
        while block := await file.read(min(64 * 1024, settings.max_upload_bytes - size + 1)):
            size += len(block)
            if size > settings.max_upload_bytes:
                raise HTTPException(413, "File exceeds the size limit.")
            chunks.append(block)
        report = await run_in_threadpool(service.index, user, b"".join(chunks), filename)
        return jsonable_encoder(report)

    @app.get("/api/documents")
    def documents(user: str = Depends(current_user)):
        return service.list_documents(user)

    @app.delete("/api/documents/{doc_id}")
    def delete_document(doc_id: str, user: str = Depends(current_user)):
        if not service.delete_document(user, doc_id):
            raise HTTPException(404, "Document not found.")
        return {"ok": True}

    @app.get("/api/graph")
    def graph_overview(limit: int = Query(default=150, ge=1, le=500), user: str = Depends(current_user)):
        return service.graph_overview(user, limit)

    @app.get("/api/graph/entities/{ekey}")
    def graph_entity(ekey: str, user: str = Depends(current_user)):
        entity = service.graph_entity(user, ekey)
        if entity is None:
            raise HTTPException(404, "Entity not found.")
        return entity

    @app.post("/api/query")
    def query(body: QueryRequest, request: Request, user: str = Depends(limited)):
        result = service.query(user, body.question, query_input(body, request))
        record_result(request.state, result)
        if result.answer.failure:  # no real answer for a technical reason: an error, never a refusal
            raise HTTPException(502, MODEL_FAILURE)
        return result_data(result, body.research)

    @app.post("/api/query/stream")
    def query_stream(body: QueryRequest, request: Request, user: str = Depends(limited)):
        query_settings = query_input(body, request)

        def events():
            try:
                for event in service.query_stream(user, body.question, query_settings):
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

    @app.get("/api/health")
    def health():
        return {"status": "ok", "demo_banner": settings.demo_banner, "max_upload_bytes": settings.max_upload_bytes}

    @app.get("/api/ready")
    def ready():
        checks = readiness_checks(service)
        if all(checks.values()):
            return {"status": "ready"}
        return JSONResponse({"status": "not_ready", "checks": checks}, status_code=503)

    return app
