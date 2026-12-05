#!/usr/bin/env bash
# Runs the test suite with the declared dependencies (offline once the uv cache is warm).
set -euo pipefail
cd "$(dirname "$0")/.."
exec uv run --no-project --with pytest --with respx --with httpx --with pypdf --with python-docx --with pypdfium2 --with pillow --with neo4j --with fastapi --with "opentelemetry-api==1.45.3" --with python-multipart --with uvicorn --with langgraph python -m pytest "$@"
