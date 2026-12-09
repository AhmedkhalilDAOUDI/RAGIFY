#!/bin/sh
# Acceptance runner with the product's declared dependencies.
cd "$(dirname "$0")/../acceptance"
exec uv run --no-project --with httpx --with neo4j --with langgraph --with fastapi --with pypdf --with python-docx \
  --with pypdfium2 --with pillow --with python-multipart --with "opentelemetry-api==1.45.3" --with uvicorn \
  python ../positive_control/run_control.py "$@"
