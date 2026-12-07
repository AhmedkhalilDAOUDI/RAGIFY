## Handoff: p5-api

Objective / Agent / Dependencies: Build the Phase 5 FastAPI backend against `pipeline.contracts.RagService`; local implementation, no live service or network calls. The service implementation remains the integration dependency.

Files changed:
- `RAG/CODE/backend/api/__init__.py`, `app.py`, `auth.py`, `schemas.py`, `settings.py`, `ratelimit.py` (new API package)
- `RAG/CODE/tests/test_api.py`, `test_auth.py` (fake-service API and authentication tests)

Decisions (and alternatives rejected):
- Application factory receives service, user store, and settings explicitly. No import-time I/O or global service.
- Registration defaults to disabled. In-memory accounts and rate buckets serve the requested local contract; durable/shared storage would require a separate integration task.
- Sessions store only SHA-256 token hashes, with owner identity derived from the authenticated user ID. Research trace is returned only when requested.
- Uploads are read in bounded chunks and rejected above the configured cap before indexing. SSE converts service failures to a generic error event.
- Review round 1: indexing runs in Starlette's threadpool after the bounded read, so long synchronous indexing does not block the event loop. Login has independent process-local IP and casefolded-username token buckets, checked before password verification; both successful and failed attempts consume capacity.

Tests run: `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p5-api-uv-cache RAG/CODE/scripts/test.sh -q` -> 97 passed, 4 skipped, 17 dependency deprecation warnings (2026-12-02). New tests compare the event-loop thread with the indexing thread and exhaust login buckets across IPs and usernames, including unknown usernames. The four skipped tests require live Neo4j. The cache was copied to writable temporary storage because the original uv cache is sandbox read-only.

Known limitations / open questions: In-memory users, sessions, and rate buckets reset on restart and are not shared across workers. Real `RagService` integration, live NVIDIA calls, and live Neo4j behavior were not exercised in this task. The process-local rate limit needs a shared store before a multi-worker deployment.

Next actions: Review this worktree diff; integrate a concrete `RagService` implementation and persistent account/session store before deployment.
