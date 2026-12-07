#!/usr/bin/env bash
# Lance le fil rouge avec les dépendances déclarées du code (aucun appel réseau une fois le cache uv rempli).
set -euo pipefail
cd "$(dirname "$0")"
exec uv run --no-project --with httpx --with pypdf --with python-docx --with pypdfium2 --with pillow \
  --with neo4j --with fastapi --with python-multipart --with langgraph python fil_rouge.py "$@"
