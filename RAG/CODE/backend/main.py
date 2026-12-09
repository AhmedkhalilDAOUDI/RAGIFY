"""Production wiring: NVIDIA NIM + Neo4j + pipeline + API.

Run:  RAG/CODE/scripts/serve.sh   (loads the repository .env, then starts uvicorn on 127.0.0.1:8000)
Configuration comes from the environment (see .env.example); secrets are never logged or returned.
"""

from functools import partial
import os
from pathlib import Path

from fastapi.staticfiles import StaticFiles

from backend.api import create_app
from backend.api.settings import ApiSettings
from backend.nim.client import NimClient
from backend.nim.config import NimSettings
from backend.observability import configure_logging
from backend.users_neo4j import Neo4jUserStore
from graph.extraction import extract_document
from pipeline.service import PipelineSettings, RagPipeline
from retrieval.graph_store import Neo4jGraph
from retrieval.store import Neo4jStore

DEFAULT_EXTRACTION_MODEL = "nvidia/nemotron-3.5-bolt-e4b"  # docs/DECISIONS.md D-008


def build_service():
    nim = NimClient(NimSettings.from_env())
    # Dimension comes from the configured model itself, so switching models can never silently mix spaces.
    dims = len(nim.embed(["dimension probe"], "query")[0])
    store = Neo4jStore(os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
                       os.environ["NEO4J_PASSWORD"], nim.settings.embedding_model, dims)
    store.ensure_schema()
    graph = Neo4jGraph(store)
    graph.ensure_schema()
    users = Neo4jUserStore(store)
    users.ensure_schema()
    users.purge_expired_sessions()
    extractor = None
    if os.environ.get("RAGIFY_BUILD_GRAPH", "true").lower() == "true":
        extractor = partial(extract_document, client=nim,
                            model=os.environ.get("NVIDIA_EXTRACTION_MODEL", DEFAULT_EXTRACTION_MODEL), max_tokens=4096)
    return RagPipeline(store, nim, PipelineSettings(), graph=graph, extractor=extractor), users


FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"


def build_app():
    configure_logging()
    service, users = build_service()
    app = create_app(service, users, ApiSettings.from_env())
    # Same origin as the API: no CORS needed. Mounted last so /api routes take precedence.
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
    return app
