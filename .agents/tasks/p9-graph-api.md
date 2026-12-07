# Task p9-graph-api — knowledge-graph read API for the graph explorer

## Goal
The frontend will show an interactive explorer of the knowledge graph extracted from the signed-in user's documents.
Give it two owner-scoped, read-only endpoints. No frontend work in this task.

## Owned files
- `RAG/CODE/retrieval/graph_store.py` — add read methods to `Neo4jGraph` (do not change existing methods' behaviour).
- `RAG/CODE/pipeline/service.py` — add two thin `RagPipeline` methods that delegate to `self.graph`.
- `RAG/CODE/pipeline/contracts.py` — extend the `RagService` Protocol with the two methods.
- `RAG/CODE/backend/api/app.py`, `RAG/CODE/backend/api/schemas.py` — two GET routes.
- Tests: `RAG/CODE/tests/test_graph_api.py` (new), and additions to `tests/test_graph_store.py` for the Neo4j-backed methods
  (these run only where Neo4j is reachable; follow that file's existing skip pattern).
- Any fake `RagService` used by existing API tests must gain the two methods so they keep passing.

## Contract
`Neo4jGraph.overview(owner, limit=150) -> dict`
- `nodes`: up to `limit` entities of that owner, the most connected first (degree = RELATED edges + MENTIONS edges),
  each `{"id": ekey, "name", "type", "degree", "mentions"}` (mentions = number of chunks that mention it).
- `edges`: RELATED edges whose both ends are in `nodes`, de-duplicated per (source, target, type),
  each `{"source": ekey, "target": ekey, "type", "weight"}` (weight = number of chunks asserting it).
- `stats`: `{"entities": total entities of owner, "relations": total RELATED of owner, "truncated": bool}`.

`Neo4jGraph.entity(owner, ekey, limit=8) -> dict | None`
- `None` when the entity does not exist for that owner (another owner's entity must look nonexistent).
- `{"id", "name", "type", "description",
    "neighbours": [{"id", "name", "type", "relation", "direction": "out"|"in", "evidence"}] (max 25),
    "passages": [{"chunk_id", "doc_id", "title", "section", "excerpt"}] (max `limit`, excerpt ≤ 300 chars)}`.

`RagPipeline.graph_overview(owner, limit)` / `RagPipeline.graph_entity(owner, ekey)` delegate to `self.graph`;
if `self.graph is None` raise `GraphIndexMissing` (already maps to HTTP 409 in the API).

API (authenticated exactly like `/api/documents`):
- `GET /api/graph?limit=150` — `limit` 1..500, else 422.
- `GET /api/graph/entities/{ekey}` — 404 `{"detail": "Entity not found."}` when `None`.
Queries run in the threadpool like other blocking calls in `app.py`.

## Acceptance tests (must pass: `RAG/CODE/scripts/test.sh`)
1. Overview ordering, truncation flag, edge filtering to returned nodes, edge de-duplication with weight (fake graph at
   the pipeline/API level; real Cypher covered by Neo4j tests that skip without Neo4j).
2. Owner isolation: user B gets 404 for user A's entity key and never sees A's nodes in the overview.
3. Unauthenticated requests get 401; `limit=0` and `limit=501` get 422.
4. No graph configured → 409.
5. All existing tests still pass.

## Constraints
- Parameterised Cypher only; no string interpolation of user input (labels come from the store prefix, as today).
- No new dependencies. No network. No secrets in code, logs or the handoff.
- Keep the existing style: small functions, no new abstractions beyond what the contract needs.
- Write the handoff to `agent-out/p9-graph-api.handoff.md` (files changed, tests run with counts, limitations).
