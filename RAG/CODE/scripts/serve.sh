#!/usr/bin/env bash
# Start the RAGIFY API: loads the repository .env (never printed), binds to localhost by default.
set -euo pipefail
cd "$(dirname "$0")/.."
ENV_FILE="${RAGIFY_ENV_FILE:-../../.env}"
[ -f "$ENV_FILE" ] || { echo "missing $ENV_FILE (copy .env.example and fill it in)" >&2; exit 1; }
set -a; . "$ENV_FILE"; set +a
exec uv run --no-project --with httpx --with pypdf --with python-docx --with pypdfium2 --with pillow --with neo4j \
  --with fastapi --with "opentelemetry-api==1.45.3" --with python-multipart --with uvicorn --with langgraph \
  uvicorn backend.main:build_app --factory --host "${RAGIFY_HOST:-127.0.0.1}" --port "${RAGIFY_PORT:-8000}"
