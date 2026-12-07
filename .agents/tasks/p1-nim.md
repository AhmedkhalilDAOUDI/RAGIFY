# Task p1-nim — NVIDIA NIM client + independent stack review (Phase 1)

Read AGENTS.md first, then sections 4, 9, 13, 17 and 33 of .agents/MASTER_DIRECTIVE.md.

## Part A — independent technology review (no code)
The file `image-1796220487598.png` in this directory is the user's technology specification. Inspect the image yourself (do not rely on any summary). Write `.agents/reviews/p1-stack.codex-review.md` containing:
1. Every technology and requirement you see in the image, verbatim where possible.
2. Your interpretation of the intended architecture and each technology's role.
3. Compatibility concerns, gaps, and conflicts with the hard constraint "all neural inference on NVIDIA-hosted NIM" (consider OCR specifically: is Tesseract neural? what hosted options might exist?).
4. Whether a single Neo4j instance can serve dense vector search, BM25-style full-text search and graph traversal, and the trade-offs vs separate stores.
5. Security and deployment implications (8 GB RAM Mac, CPU-only hosting, Neo4j memory, API-key protection, abuse of the NVIDIA allowance).
6. Assumptions you think are unsupported, and what evidence would settle them.
If you have a web-search tool, use official docs (build.nvidia.com, docs.api.nvidia.com, neo4j.com/docs, langchain-ai.github.io/langgraph) and cite URLs; if not, say so explicitly and mark claims as unverified.

## Part B — NIM client module (code + mocked tests)
Files you own (create only these):
- RAG/CODE/backend/nim/__init__.py
- RAG/CODE/backend/nim/client.py
- RAG/CODE/backend/nim/config.py
- RAG/CODE/tests/test_nim_client.py
- RAG/CODE/scripts/nim_discovery.py

Spec:
- Python 3.11+, `httpx` (sync client is fine) — available offline: `uv run --no-project --with pytest --with httpx --with respx python -m pytest`.
- `config.py`: frozen dataclass `NimSettings` loaded from env: NVIDIA_API_KEY (required; never include it in repr/str/logs/exceptions), NVIDIA_BASE_URL (default https://integrate.api.nvidia.com/v1), NVIDIA_LLM_MODEL, NVIDIA_EMBEDDING_MODEL, NVIDIA_RERANKING_MODEL, NVIDIA_RERANKING_URL (rerank uses a different host/path than the OpenAI-compatible base; keep it configurable), timeout, max_retries.
- `client.py`: `NimClient` with
  - `list_models() -> list[str]` (GET /models)
  - `embed(texts: list[str], input_type: "query"|"passage", model=None) -> list[list[float]]` (POST /embeddings, OpenAI-compatible body plus `input_type` and `truncate` fields used by NVIDIA retrieval embedding models); batches inputs (configurable batch size); validates that every vector has the same dimension and count matches input.
  - `rerank(query: str, passages: list[str], model=None) -> list[tuple[int, float]]` (NVIDIA rerank API: body `{"model", "query": {"text"}, "passages": [{"text"}...]}`, response `rankings: [{"index", "logit"}]`); returns (original index, score) sorted by score desc.
  - `chat(messages, model=None, temperature=0.0, max_tokens=..., stream=False)` (POST /chat/completions); returns text + usage dict; `chat_stream(...)` yields text deltas from SSE.
  - Timeouts; retries with exponential backoff + jitter on 429/5xx/connect/timeout errors, honoring `Retry-After`; no retry on 400/401/403/404; typed exceptions (`NimAuthError`, `NimRateLimitError`, `NimResponseError`, `NimUnavailableError`); response-shape validation; per-call latency and usage recorded in a returned/inspectable metadata object.
  - Never log request bodies (they contain user documents) or the key.
- `scripts/nim_discovery.py`: CLI that loads `.env`-style env (do not add python-dotenv; read env only), calls list_models, probes one embedding, one rerank and one chat call against model IDs passed as flags, and prints a JSON report (model id, ok/error, status code, latency, embedding dim, usage). Must print nothing secret. It will be run by Claude with network access; you cannot run it live.
- `tests/test_nim_client.py`: respx-mocked tests for every behavior above, including key redaction in repr and exception messages, retry/backoff on 429 with Retry-After, no retry on 401, dimension-mismatch detection, batching, rerank ordering, SSE stream parsing.

Acceptance: `cd RAG/CODE && uv run --no-project --with pytest --with httpx --with respx python -m pytest -q` passes; Part A file exists with all six sections; handoff in the format from AGENTS.md as your final message.
