"""Request-scoped, content-free operational telemetry."""

from contextvars import ContextVar
from datetime import datetime, timezone
import hashlib
import json
import logging
import os
import re
import sys
from time import perf_counter
import traceback
from uuid import uuid4

from starlette.datastructures import Headers, MutableHeaders
from starlette.responses import JSONResponse

logger = logging.getLogger("ragify")
request_id = ContextVar("request_id", default=None)
REQUEST_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")
QUERY_ROUTES = {"/api/query", "/api/query/stream"}
TIMINGS = {"embed_query", "dense", "bm25", "fuse", "graph", "rerank", "generation", "retrieval_total", "total"}
HTTP_METHODS = {"GET", "HEAD", "POST", "PUT", "DELETE", "CONNECT", "OPTIONS", "TRACE", "PATCH"}


class JsonFormatter(logging.Formatter):
    def format(self, record):
        # Dependency messages can contain raw URLs, payloads and exception arguments.
        msg = record.getMessage() if record.name == logger.name else "library_event"
        row = {"ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(timespec="milliseconds"),
               "level": record.levelname, "logger": record.name, "msg": msg,
               "request_id": getattr(record, "request_id", request_id.get())}
        if record.name == logger.name:
            row.update(getattr(record, "fields", {}))
        return json.dumps(row)


def configure_logging():
    level = os.getenv("RAGIFY_LOG_LEVEL", "INFO").upper()
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logging.basicConfig(handlers=[handler], level=logging.getLevelNamesMapping().get(level, logging.INFO), force=True)
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        server_logger = logging.getLogger(name)
        server_logger.handlers.clear()
        server_logger.propagate = True
        server_logger.setLevel(logging.NOTSET)
    # The server's default access line contains the unredacted request target.
    logging.getLogger("uvicorn.access").disabled = True


def log_event(level, msg, **fields):
    logger.log(level, msg, extra={"request_id": request_id.get(), "fields": fields})


def log_exception(exc):
    # Only code locations: source lines, locals and exception messages may contain user data.
    stack = [f"{os.path.basename(frame.f_code.co_filename)}:{line} in {frame.f_code.co_name}"
             for frame, line in traceback.walk_tb(exc.__traceback__)]
    log_event(logging.ERROR, "exception", exception_type=type(exc).__name__, stack=stack)


def identify_user(state, user_id):
    state.user_id_hash = hashlib.sha256(user_id.encode()).hexdigest()[:12]


def record_result(state, result):
    answer = result.answer
    outcome = "refused" if answer.insufficient_evidence else "answered"
    state.query.update(
        timings_s={k: v for k, v in result.timings_s.items() if k in TIMINGS and isinstance(v, (float, int))},
        source_count=len(answer.sources),
        outcome="error" if answer.failure else outcome,
        failure=answer.failure,  # a short reason code such as token_budget; never content
    )


def route_template(scope):
    route = scope.get("route")
    if route is not None:
        return route.path
    # Mounted static files and the framework's docs routes only set the endpoint.
    endpoint = scope.get("endpoint")
    if endpoint is not None:
        for route in scope["router"].routes:
            if endpoint is route.app or endpoint is getattr(route, "endpoint", None):
                return route.path_format
    return "<unmatched>"


class RequestMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        start = perf_counter()
        ids = Headers(scope=scope).getlist("x-request-id")
        rid = ids[0] if len(ids) == 1 and REQUEST_ID.fullmatch(ids[0]) else uuid4().hex
        token = request_id.set(rid)
        state = scope.setdefault("state", {})
        status = None
        finished = False

        async def send_response(message):
            nonlocal status, finished
            if message["type"] == "http.response.start":
                status = message["status"]
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = rid
                headers["X-Content-Type-Options"] = "nosniff"
                headers["Referrer-Policy"] = "no-referrer"
                headers["X-Frame-Options"] = "DENY"
            await send(message)
            if message["type"] == "http.response.body" and not message.get("more_body", False):
                finished = True

        try:
            await self.app(scope, receive, send_response)
        except Exception as exc:
            log_exception(exc)
            if status is not None:
                raise
            response = JSONResponse({"detail": "Internal server error."}, status_code=500)
            await response(scope, receive, send_response)
        finally:
            try:
                duration = round((perf_counter() - start) * 1000, 3)
                route = route_template(scope)
                method = scope["method"] if scope["method"] in HTTP_METHODS else "OTHER"
                if method == "POST" and route in QUERY_ROUTES:
                    fields = {"mode": None, "top_k": None, "timings_s": {}, "source_count": 0, "outcome": "error"}
                    fields.update(state.get("query", {}))
                    if not finished or status != 200:
                        fields["outcome"] = "error"
                    log_event(logging.INFO, "query", route=route, **fields)
                log_event(logging.INFO, "access", method=method, route=route, status=status,
                          duration_ms=duration, user_id_hash=state.get("user_id_hash"))
            finally:
                request_id.reset(token)


def readiness_checks(service) -> dict[str, bool]:
    try:
        neo4j = bool(service.store.ping())
    except Exception:
        neo4j = False
    settings = getattr(getattr(service, "nim", None), "settings", None)
    required = ("api_key", "base_url", "llm_model", "embedding_model", "reranking_url", "reranking_model")
    inference = all((getattr(settings, name, "") or "").strip() for name in required)
    return {"neo4j": neo4j, "inference": inference}
