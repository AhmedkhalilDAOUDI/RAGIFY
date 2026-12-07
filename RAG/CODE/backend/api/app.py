"""FastAPI factory; all service state belongs to the application instance."""

import json
from dataclasses import dataclass

from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from starlette.concurrency import run_in_threadpool

from backend.nim.client import NimRateLimitError, NimResponseError, NimUnavailableError
from ingestion.validation import IngestionError
from pipeline.contracts import ModeUnavailable, QuerySettings, RagService

from .ratelimit import TokenBucket
from .schemas import QueryRequest
from .settings import ApiSettings


@dataclass(frozen=True)
class User:
    id: str
    username: str = "local"


def create_app(service: RagService, settings: ApiSettings) -> FastAPI:
    app = FastAPI()
    app.add_middleware(CORSMiddleware, allow_origins=list(settings.allowed_origins), allow_methods=["*"], allow_headers=["*"])
    limiter = TokenBucket(settings.rate_capacity, settings.rate_per_minute)
    local_user = User(id=settings.owner_id)

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        try:
            response = await call_next(request)
        except Exception:
            response = JSONResponse(status_code=500, content={"detail": "Internal server error."})
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-Frame-Options"] = "DENY"
        return response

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

    def current_user() -> User:
        return local_user

    def limited(request: Request, user: User = Depends(current_user)) -> User:
        retry = limiter.take(request.client.host if request.client else "unknown")
        if retry is not None:
            raise HTTPException(429, "Rate limit exceeded.", headers={"Retry-After": str(retry)})
        return user

    def query_input(body: QueryRequest) -> QuerySettings:
        if not body.question.strip() or len(body.question) > settings.max_question_chars:
            raise HTTPException(422, "Invalid question length.")
        try:
            return QuerySettings(mode=body.mode, top_k=body.top_k, candidates=body.candidates, research=body.research)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from None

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
    async def upload(file: UploadFile = File(...), user: User = Depends(limited)):
        chunks = []
        size = 0
        while block := await file.read(min(64 * 1024, settings.max_upload_bytes - size + 1)):
            size += len(block)
            if size > settings.max_upload_bytes:
                raise HTTPException(413, "File exceeds the size limit.")
            chunks.append(block)
        report = await run_in_threadpool(service.index, user.id, b"".join(chunks), file.filename or "")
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
    def query(body: QueryRequest, user: User = Depends(limited)):
        return result_data(service.query(user.id, body.question, query_input(body)), body.research)

    @app.post("/api/query/stream")
    def query_stream(body: QueryRequest, user: User = Depends(limited)):
        query_settings = query_input(body)

        def events():
            try:
                for event in service.query_stream(user.id, body.question, query_settings):
                    data = result_data(event.data, body.research) if event.kind == "final" else jsonable_encoder(event.data)
                    yield f"event: {event.kind}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"
            except ModeUnavailable as exc:  # our own configuration message, safe to show
                yield f"event: error\ndata: {json.dumps({'detail': str(exc)})}\n\n"
            except Exception:
                yield 'event: error\ndata: {"detail":"Query could not be completed."}\n\n'

        return StreamingResponse(events(), media_type="text/event-stream", headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})

    @app.get("/api/health")
    def health():
        return {"status": "ok"}

    return app
