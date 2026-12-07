## Handoff: p9-graph-api

Objective / Agent / Dependencies: Owner-scoped, read-only knowledge-graph explorer API / Codex / existing Neo4j graph store and authenticated FastAPI application.

Files changed:
- `RAG/CODE/retrieval/graph_store.py`: added overview and entity reads; renamed the internal entity label field to make `entity()` available.
- `RAG/CODE/pipeline/service.py`, `RAG/CODE/pipeline/contracts.py`: added graph read delegates and service contract.
- `RAG/CODE/backend/api/app.py`: added authenticated GET routes with limit validation and 404 behavior.
- `RAG/CODE/tests/test_api.py`, `RAG/CODE/tests/test_graph_api.py`, `RAG/CODE/tests/test_graph_store_integration.py`: updated fake service and added API and Neo4j coverage.

Decisions (and alternatives rejected): Reused FastAPI's synchronous route threadpool and `Query` validation; no schema class or dependency was needed. Graph reads use parameterized Cypher, with labels derived from the validated store prefix. `schemas.py` did not need a change.

Tests run:
- `UV_CACHE_DIR=/private/tmp/p7-metrics-uv UV_OFFLINE=1 RAG/CODE/scripts/test.sh tests/test_graph_api.py tests/test_graph_store_integration.py tests/test_api.py` -> 14 passed, 7 skipped.
- `UV_CACHE_DIR=/private/tmp/p7-metrics-uv UV_OFFLINE=1 RAG/CODE/scripts/test.sh` -> 136 passed, 14 skipped (150 collected).
- `python3 -m compileall -q` on changed Python modules and tests -> passed.
- `git diff --check` -> passed.

Known limitations / open questions: Neo4j integration tests skipped because `NEO4J_PASSWORD` was not available; the new Cypher queries have not been exercised against a live database in this worktree. `codex-rtk gain` could not open its tracking database under the sandbox. The default uv cache was also sandbox-inaccessible, so tests used an existing offline cache.

Next actions: Run `tests/test_graph_store_integration.py` with the existing Neo4j test setup before merging; review the diff.
