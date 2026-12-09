#!/usr/bin/env bash
# Browser end-to-end tests (Playwright + Chromium) with the declared dependencies; downloads Chromium on first run.
set -euo pipefail
cd "$(dirname "$0")/.."
R=(uv run --no-project --with pytest --with playwright --with httpx --with pypdf --with python-docx --with pypdfium2
   --with pillow --with neo4j --with fastapi --with "opentelemetry-api==1.45.3" --with python-multipart --with uvicorn
   --with langgraph)
"${R[@]}" python -m playwright install chromium >/dev/null
exec "${R[@]}" python -m pytest tests/e2e "$@"
