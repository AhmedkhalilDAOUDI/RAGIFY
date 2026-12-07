## Handoff: p6-kgx
Objective / Agent / Dependencies: Implement Phase 6 chunk-level knowledge-graph extraction and normalization; Codex; uses existing `NimClient.chat` without changing it.

Files changed:
- `RAG/CODE/graph/__init__.py`
- `RAG/CODE/graph/extraction.py`
- `RAG/CODE/graph/normalize.py`
- `RAG/CODE/tests/test_graph_extraction.py`
- `agent-out/p6-kgx.handoff.md`

Decisions (and alternatives rejected): Strict allowlisted types, quoted relation evidence, bounded output, and local normalization. `extract_document` returns a list subclass exposing summed numeric `usage`, preserving the specified list result. No new dependency, Neo4j access, or other module changes.

Tests run: `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/p6-kgx-uv-cache RAG/CODE/scripts/test.sh -q` -> 105 passed, 4 skipped, 17 third-party deprecation warnings. `git diff --check` -> clean. Default UV cache was inaccessible in the sandbox; a writable copy was used.

Known limitations / open questions: Four existing integration tests were skipped. NIM live behavior and Neo4j persistence were not exercised, per task constraints. Caller must persist entity/relation provenance and enforce user isolation in the later storage integration.

Next actions: Cross-review this diff; integrate graph extraction with indexing/storage in a separately owned task.
