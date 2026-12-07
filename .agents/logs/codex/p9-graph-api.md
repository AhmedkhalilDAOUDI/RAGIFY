# Codex result: p9-graph-api

## Codex final message
Implemented the two authenticated, owner-scoped graph read endpoints and wrote the [handoff](</Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p9-graph-api/agent-out/p9-graph-api.handoff.md>).

The full test script reported **136 passed, 14 skipped**. The API tests passed; the Neo4j integration tests were skipped because this worktree has no configured Neo4j connection.

Skipped: live validation of the new Cypher queries. Run the Neo4j integration tests before merging.

Codex session ID: 01a2383f-d990-7962-9956-cce9ec67d330
Resume in Codex: codex resume 01a2383f-d990-7962-9956-cce9ec67d330

## Diff vs main
```diff
 RAG/CODE/backend/api/app.py                    | 13 ++++-
 RAG/CODE/pipeline/contracts.py                 |  2 +
 RAG/CODE/pipeline/service.py                   | 10 ++++
 RAG/CODE/retrieval/graph_store.py              | 69 ++++++++++++++++++++++----
 RAG/CODE/tests/test_api.py                     |  6 +++
 RAG/CODE/tests/test_graph_api.py               | 66 ++++++++++++++++++++++++
 RAG/CODE/tests/test_graph_store_integration.py | 35 +++++++++++++
 agent-out/p9-graph-api.handoff.md              | 21 ++++++++
 8 files changed, 210 insertions(+), 12 deletions(-)
diff --git a/RAG/CODE/backend/api/app.py b/RAG/CODE/backend/api/app.py
index 79223fb..2292888 100644
--- a/RAG/CODE/backend/api/app.py
+++ b/RAG/CODE/backend/api/app.py
@@ -5,7 +5,7 @@ import json
 import secrets
 from datetime import datetime, timedelta, timezone
 
-from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile
+from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
 from fastapi.encoders import jsonable_encoder
 from fastapi.middleware.cors import CORSMiddleware
 from fastapi.responses import JSONResponse, StreamingResponse
@@ -146,6 +146,17 @@ def create_app(service: RagService, users: UserStore, settings: ApiSettings) ->
             raise HTTPException(404, "Document not found.")
         return {"ok": True}
 
+    @app.get("/api/graph")
+    def graph_overview(limit: int = Query(default=150, ge=1, le=500), user: User = Depends(current_user)):
+        return service.graph_overview(user.id, limit)
+
+    @app.get("/api/graph/entities/{ekey}")
+    def graph_entity(ekey: str, user: User = Depends(current_user)):
+        entity = service.graph_entity(user.id, ekey)
+        if entity is None:
+            raise HTTPException(404, "Entity not found.")
+        return entity
+
     @app.post("/api/query")
     def query(body: QueryRequest, user: User = Depends(limited)):
         return result_data(service.query(user.id, body.question, query_input(body)), body.research)
diff --git a/RAG/CODE/pipeline/contracts.py b/RAG/CODE/pipeline/contracts.py
index cda2c77..e187622 100644
--- a/RAG/CODE/pipeline/contracts.py
+++ b/RAG/CODE/pipeline/contracts.py
@@ -63,5 +63,7 @@ class RagService(Protocol):
     def index(self, owner: str, data: bytes, filename: str) -> IndexingReport: ...
     def list_documents(self, owner: str) -> list[dict]: ...
     def delete_document(self, owner: str, doc_id: str) -> bool: ...
+    def graph_overview(self, owner: str, limit: int = 150) -> dict: ...
+    def graph_entity(self, owner: str, ekey: str) -> dict | None: ...
     def query(self, owner: str, question: str, settings: QuerySettings) -> QueryResult: ...
     def query_stream(self, owner: str, question: str, settings: QuerySettings) -> Iterator[QueryEvent]: ...
diff --git a/RAG/CODE/pipeline/service.py b/RAG/CODE/pipeline/service.py
index 0b3c5fd..fbae6d8 100644
--- a/RAG/CODE/pipeline/service.py
+++ b/RAG/CODE/pipeline/service.py
@@ -122,6 +122,16 @@ class RagPipeline:
     def list_documents(self, owner: str) -> list[dict]:
         return self.store.list_documents(owner)
 
+    def graph_overview(self, owner: str, limit: int = 150) -> dict:
+        if self.graph is None:
+            raise GraphIndexMissing("knowledge-graph index is not configured")
+        return self.graph.overview(owner, limit)
+
+    def graph_entity(self, owner: str, ekey: str) -> dict | None:
+        if self.graph is None:
+            raise GraphIndexMissing("knowledge-graph index is not configured")
+        return self.graph.entity(owner, ekey)
+
     def delete_document(self, owner: str, doc_id: str) -> bool:
         index = self._owner_bm25(owner)
         with self._lock:
diff --git a/RAG/CODE/retrieval/graph_store.py b/RAG/CODE/retrieval/graph_store.py
index c31b6d0..a3c5fd9 100644
--- a/RAG/CODE/retrieval/graph_store.py
+++ b/RAG/CODE/retrieval/graph_store.py
@@ -17,12 +17,12 @@ class Neo4jGraph:
     def __init__(self, store: Neo4jStore, direct_weight: float = 1.0, neighbour_weight: float = 0.5,
                  max_neighbours: int = 50):
         self.s = store
-        self.entity = store.chunk.removesuffix("Chunk") + "Entity"
+        self.entity_label = store.chunk.removesuffix("Chunk") + "Entity"
         self.w_direct, self.w_neighbour, self.max_neighbours = direct_weight, neighbour_weight, max_neighbours
 
     def ensure_schema(self) -> None:
-        self.s._run(f"CREATE CONSTRAINT {self.entity.lower()}_key IF NOT EXISTS FOR (e:{self.entity}) REQUIRE e.key IS UNIQUE")
-        self.s._run(f"CREATE INDEX {self.entity.lower()}_owner IF NOT EXISTS FOR (e:{self.entity}) ON (e.owner)")
+        self.s._run(f"CREATE CONSTRAINT {self.entity_label.lower()}_key IF NOT EXISTS FOR (e:{self.entity_label}) REQUIRE e.key IS UNIQUE")
+        self.s._run(f"CREATE INDEX {self.entity_label.lower()}_owner IF NOT EXISTS FOR (e:{self.entity_label}) ON (e.owner)")
 
     def upsert_extractions(self, owner: str, extractions) -> dict:
         """Replace the graph facts of each extracted chunk. Extractions are duck-typed:
@@ -42,7 +42,7 @@ class Neo4jGraph:
             tx.run(
                 f"UNWIND $rows AS row MATCH (c:{self.s.chunk} {{key: row.chunk}}) "
                 f"UNWIND row.entities AS ent "
-                f"MERGE (e:{self.entity} {{key: ent.key}}) "
+                f"MERGE (e:{self.entity_label} {{key: ent.key}}) "
                 f"ON CREATE SET e.owner = $o, e.ekey = ent.ekey, e.name = ent.name, e.type = ent.type, "
                 f"e.description = ent.description "
                 f"ON MATCH SET e.description = CASE WHEN size(ent.description) > size(coalesce(e.description, '')) "
@@ -51,7 +51,7 @@ class Neo4jGraph:
             tx.run(
                 f"UNWIND $rows AS row MATCH (:{self.s.chunk} {{key: row.chunk}}) "
                 f"UNWIND row.relations AS rel "
-                f"MATCH (a:{self.entity} {{key: rel.s}}), (b:{self.entity} {{key: rel.t}}) "
+                f"MATCH (a:{self.entity_label} {{key: rel.s}}), (b:{self.entity_label} {{key: rel.t}}) "
                 f"CREATE (a)-[:RELATED {{owner: $o, type: rel.type, evidence: rel.evidence, chunk_id: row.chunk_id}}]->(b)",
                 rows=rows, o=owner)
 
@@ -66,7 +66,7 @@ class Neo4jGraph:
             f"WHERE NOT EXISTS {{ MATCH (c:{self.s.chunk} {{key: $o + ':' + r.chunk_id}}) }} "
             f"DELETE r RETURN count(r) AS n", o=owner)
         e = self.s._run(
-            f"MATCH (e:{self.entity} {{owner: $o}}) WHERE NOT EXISTS {{ MATCH (:{self.s.chunk})-[:MENTIONS]->(e) }} "
+            f"MATCH (e:{self.entity_label} {{owner: $o}}) WHERE NOT EXISTS {{ MATCH (:{self.s.chunk})-[:MENTIONS]->(e) }} "
             f"DETACH DELETE e RETURN count(e) AS n", o=owner)
         return {"relations_removed": r[0]["n"], "entities_removed": e[0]["n"]}
 
@@ -80,10 +80,57 @@ class Neo4jGraph:
 
     def stats(self, owner: str) -> dict:
         r = self.s._run(
-            f"MATCH (e:{self.entity} {{owner: $o}}) WITH count(e) AS entities "
+            f"MATCH (e:{self.entity_label} {{owner: $o}}) WITH count(e) AS entities "
             f"OPTIONAL MATCH ()-[r:RELATED {{owner: $o}}]->() RETURN entities, count(r) AS relations", o=owner)
         return dict(r[0])
 
+    def overview(self, owner: str, limit: int = 150) -> dict:
+        stats = self.stats(owner)
+        rows = self.s._run(
+            f"MATCH (e:{self.entity_label} {{owner: $o}}) "
+            f"OPTIONAL MATCH (c:{self.s.chunk} {{owner: $o}})-[:MENTIONS]->(e) "
+            f"WITH e, count(DISTINCT c) AS mentions "
+            f"OPTIONAL MATCH (e)-[r:RELATED {{owner: $o}}]-(n:{self.entity_label} {{owner: $o}}) "
+            f"RETURN e.ekey AS id, e.name AS name, e.type AS type, mentions, "
+            f"mentions + count(DISTINCT r) AS degree "
+            f"ORDER BY degree DESC, id LIMIT $limit", o=owner, limit=limit)
+        nodes = [dict(row) for row in rows]
+        edges = self.s._run(
+            f"MATCH (a:{self.entity_label} {{owner: $o}})-[r:RELATED {{owner: $o}}]->"
+            f"(b:{self.entity_label} {{owner: $o}}) "
+            f"WHERE a.ekey IN $ids AND b.ekey IN $ids "
+            f"RETURN a.ekey AS source, b.ekey AS target, r.type AS type, "
+            f"count(DISTINCT r.chunk_id) AS weight ORDER BY source, target, type",
+            o=owner, ids=[node["id"] for node in nodes]) if nodes else []
+        return {"nodes": nodes, "edges": [dict(row) for row in edges],
+                "stats": {**stats, "truncated": stats["entities"] > len(nodes)}}
+
+    def entity(self, owner: str, ekey: str, limit: int = 8) -> dict | None:
+        rows = self.s._run(
+            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}}) "
+            f"RETURN e.ekey AS id, e.name AS name, e.type AS type, e.description AS description",
+            o=owner, key=ekey)
+        if not rows:
+            return None
+        result = dict(rows[0])
+        neighbours = self.s._run(
+            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}})-[r:RELATED {{owner: $o}}]-"
+            f"(n:{self.entity_label} {{owner: $o}}) "
+            f"WITH e, n, r.type AS relation, "
+            f"CASE WHEN startNode(r) = e THEN 'out' ELSE 'in' END AS direction, "
+            f"collect(DISTINCT r.evidence) AS evidence "
+            f"RETURN n.ekey AS id, n.name AS name, n.type AS type, relation, direction, "
+            f"head(evidence) AS evidence ORDER BY id, relation, direction LIMIT 25",
+            o=owner, key=ekey)
+        passages = self.s._run(
+            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}})<-[:MENTIONS]-"
+            f"(c:{self.s.chunk} {{owner: $o}})<-[:HAS_CHUNK]-(d:{self.s.doc} {{owner: $o}}) "
+            f"RETURN c.chunk_id AS chunk_id, d.doc_id AS doc_id, d.title AS title, "
+            f"coalesce(head(c.section_path), '') AS section, left(c.text, 300) AS excerpt "
+            f"ORDER BY chunk_id LIMIT $limit", o=owner, key=ekey, limit=limit)
+        return {**result, "neighbours": [dict(row) for row in neighbours],
+                "passages": [dict(row) for row in passages]}
+
     def expand(self, owner: str, question: str, seed_chunk_ids: list[str], limit: int) -> list[tuple[str, float, dict]]:
         """Chunks related to the seeds through shared or neighbouring entities.
 
@@ -98,23 +145,23 @@ class Neo4jGraph:
         # themselves contain punctuation ("C++", "Dr. X") only enter via seed chunks; upgrade to a full-text index.
         q = " " + " ".join(re.sub(r"[^\w]+", " ", question.casefold()).split()) + " "
         entry = self.s._run(
-            f"MATCH (c:{self.s.chunk})-[:MENTIONS]->(e:{self.entity}) WHERE c.key IN $seeds "
+            f"MATCH (c:{self.s.chunk})-[:MENTIONS]->(e:{self.entity_label}) WHERE c.key IN $seeds "
             f"RETURN DISTINCT e.key AS key, e.name AS name "
             f"UNION "
-            f"MATCH (e:{self.entity} {{owner: $o}}) WHERE size(e.name) >= 3 AND $q CONTAINS (' ' + toLower(e.name) + ' ') "
+            f"MATCH (e:{self.entity_label} {{owner: $o}}) WHERE size(e.name) >= 3 AND $q CONTAINS (' ' + toLower(e.name) + ' ') "
             f"RETURN DISTINCT e.key AS key, e.name AS name", seeds=seeds, o=owner, q=q)
         direct = {x["key"]: x["name"] for x in entry}
         if not direct:
             return []
         hops = self.s._run(
-            f"MATCH (e:{self.entity})-[r:RELATED]-(n:{self.entity}) WHERE e.key IN $keys AND NOT n.key IN $keys "
+            f"MATCH (e:{self.entity_label})-[r:RELATED]-(n:{self.entity_label}) WHERE e.key IN $keys AND NOT n.key IN $keys "
             f"RETURN e.name AS src, r.type AS type, n.key AS key, n.name AS name LIMIT $cap",
             keys=list(direct), cap=self.max_neighbours)
         neighbours: dict[str, tuple[str, str]] = {}
         for h in hops:
             neighbours.setdefault(h["key"], (h["name"], f"{h['src']} -{h['type']}- {h['name']}"))
         rows = self.s._run(
-            f"MATCH (e:{self.entity}) WHERE e.key IN $keys "
+            f"MATCH (e:{self.entity_label}) WHERE e.key IN $keys "
             f"MATCH (c:{self.s.chunk})-[:MENTIONS]->(e) "
             f"WITH e, collect(c) AS cs, count(c) AS df UNWIND cs AS c "
             f"WITH e, df, c WHERE NOT c.key IN $seeds RETURN c.chunk_id AS chunk_id, e.key AS key, df",
diff --git a/RAG/CODE/tests/test_api.py b/RAG/CODE/tests/test_api.py
index 2f87fa0..f816b09 100644
--- a/RAG/CODE/tests/test_api.py
+++ b/RAG/CODE/tests/test_api.py
@@ -44,6 +44,12 @@ class FakeService:
         self.calls.append(("delete", owner, doc_id))
         return self.docs.get(owner, {}).pop(doc_id, None) is not None
 
+    def graph_overview(self, owner, limit=150):
+        return {"nodes": [], "edges": [], "stats": {"entities": 0, "relations": 0, "truncated": False}}
+
+    def graph_entity(self, owner, ekey):
+        return None
+
     def _result(self, question, settings):
         candidate = Candidate("chunk-1", "doc-1", "Document", 2, "Section", "A fact.", {"bm25": 2.5})
         sources = [Source(1, candidate)]
diff --git a/RAG/CODE/tests/test_graph_api.py b/RAG/CODE/tests/test_graph_api.py
new file mode 100644
index 0000000..0670ad6
--- /dev/null
+++ b/RAG/CODE/tests/test_graph_api.py
@@ -0,0 +1,66 @@
+"""Owner-scoped graph explorer HTTP contract."""
+
+import threading
+
+from fastapi.testclient import TestClient
+
+from backend.api import create_app
+from backend.api.auth import InMemoryUserStore
+from backend.api.settings import ApiSettings
+from pipeline.service import RagPipeline
+from tests.test_api import account
+
+
+class FakeGraph:
+    def __init__(self):
+        self.data = {}
+        self.calls = []
+
+    def overview(self, owner, limit=150):
+        self.calls.append(("overview", owner, limit, threading.get_ident()))
+        return self.data.get(owner, {"nodes": [], "edges": [], "stats": {
+            "entities": 0, "relations": 0, "truncated": False}})
+
+    def entity(self, owner, ekey):
+        self.calls.append(("entity", owner, ekey, threading.get_ident()))
+        return self.data.get(owner, {}).get("entity") if ekey == "alice|person" else None
+
+
+def test_graph_routes_owner_auth_validation_and_threadpool():
+    graph = FakeGraph()
+    app = create_app(RagPipeline(None, None, graph=graph), InMemoryUserStore(), ApiSettings(allow_registration=True))
+
+    @app.get("/loop-thread")
+    async def loop_thread():
+        return {"id": threading.get_ident()}
+
+    with TestClient(app) as client:
+        alice, a = account(client)
+        bob, b = account(client, "bob")
+        graph.data[alice] = {
+            "nodes": [{"id": "alice|person", "name": "Alice", "type": "PERSON", "degree": 3, "mentions": 2}],
+            "edges": [], "stats": {"entities": 2, "relations": 1, "truncated": True},
+            "entity": {"id": "alice|person", "name": "Alice", "type": "PERSON", "description": "engineer",
+                       "neighbours": [], "passages": []},
+        }
+        loop_id = client.get("/loop-thread").json()["id"]
+        assert client.get("/api/graph").status_code == 401
+        assert client.get("/api/graph/entities/alice%7Cperson").status_code == 401
+        assert client.get("/api/graph?limit=0", headers=a).status_code == 422
+        assert client.get("/api/graph?limit=501", headers=a).status_code == 422
+        assert client.get("/api/graph?limit=1", headers=a).json()["nodes"][0]["id"] == "alice|person"
+        assert graph.calls[-1][:3] == ("overview", alice, 1)
+        assert graph.calls[-1][3] != loop_id
+        assert client.get("/api/graph", headers=b).json()["nodes"] == []
+        assert graph.calls[-1][1:3] == (bob, 150)
+        missing = client.get("/api/graph/entities/alice%7Cperson", headers=b)
+        assert missing.status_code == 404 and missing.json() == {"detail": "Entity not found."}
+        assert client.get("/api/graph/entities/alice%7Cperson", headers=a).json()["id"] == "alice|person"
+        assert graph.calls[-1][3] != loop_id
+
+
+def test_graph_routes_without_index_return_409():
+    client = TestClient(create_app(RagPipeline(None, None), InMemoryUserStore(), ApiSettings(allow_registration=True)))
+    _, headers = account(client)
+    assert client.get("/api/graph", headers=headers).status_code == 409
+    assert client.get("/api/graph/entities/anything", headers=headers).status_code == 409
diff --git a/RAG/CODE/tests/test_graph_store_integration.py b/RAG/CODE/tests/test_graph_store_integration.py
index a123586..2b0093a 100644
--- a/RAG/CODE/tests/test_graph_store_integration.py
+++ b/RAG/CODE/tests/test_graph_store_integration.py
@@ -114,3 +114,38 @@ def test_graph_status_roundtrip(graph):
     assert graph.status(o, "d") is None
     graph.set_status(o, "d", "failed")
     assert graph.status(o, "d") == "failed" and graph.status("someone-else", "d") is None
+
+
+def test_overview_ranking_truncation_edge_weight_and_owner_isolation(graph):
+    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
+    _seed(graph, a)
+    _seed(graph, b)
+    graph.upsert_extractions(a, [
+        X("d:1", [NEO, HUB], [R(ALICE.key, NEO.key, "EXPERT_IN", "Repeated assertion")]),
+    ])
+    full = graph.overview(a)
+    assert full["stats"] == {"entities": 4, "relations": 3, "truncated": False}
+    assert [n["id"] for n in full["nodes"]] == [NEO.key, ALICE.key, HUB.key, LG.key]
+    assert full["nodes"][0]["mentions"] == 2 and full["nodes"][0]["degree"] == 5
+    assert {tuple(e[k] for k in ("source", "target", "type", "weight")) for e in full["edges"]} == {
+        (ALICE.key, NEO.key, "EXPERT_IN", 2), (LG.key, NEO.key, "USES", 1)}
+    small = graph.overview(a, 2)
+    assert small["stats"]["truncated"] is True and small["edges"] == [
+        {"source": ALICE.key, "target": NEO.key, "type": "EXPERT_IN", "weight": 2}]
+    assert graph.overview(b)["stats"] == {"entities": 4, "relations": 2, "truncated": False}
+
+
+def test_entity_neighbours_passages_and_owner_isolation(graph):
+    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
+    _seed(graph, a)
+    _seed(graph, b)
+    detail = graph.entity(a, NEO.key, 1)
+    assert {k: detail[k] for k in ("id", "name", "type", "description")} == {
+        "id": NEO.key, "name": "Neo4j", "type": "TECHNOLOGY", "description": "graph database"}
+    assert {(n["id"], n["relation"], n["direction"]) for n in detail["neighbours"]} == {
+        (ALICE.key, "EXPERT_IN", "in"), (LG.key, "USES", "in")}
+    assert len(detail["passages"]) == 1
+    assert detail["passages"][0] == {"chunk_id": "d:0", "doc_id": "d", "title": "d",
+                                     "section": "S", "excerpt": "text 0"}
+    assert graph.entity(b, NEO.key)["id"] == NEO.key
+    assert graph.entity("someone-else", NEO.key) is None
diff --git a/agent-out/p9-graph-api.handoff.md b/agent-out/p9-graph-api.handoff.md
new file mode 100644
index 0000000..14ab55f
--- /dev/null
+++ b/agent-out/p9-graph-api.handoff.md
@@ -0,0 +1,21 @@
+## Handoff: p9-graph-api
+
+Objective / Agent / Dependencies: Owner-scoped, read-only knowledge-graph explorer API / Codex / existing Neo4j graph store and authenticated FastAPI application.
+
+Files changed:
+- `RAG/CODE/retrieval/graph_store.py`: added overview and entity reads; renamed the internal entity label field to make `entity()` available.
+- `RAG/CODE/pipeline/service.py`, `RAG/CODE/pipeline/contracts.py`: added graph read delegates and service contract.
+- `RAG/CODE/backend/api/app.py`: added authenticated GET routes with limit validation and 404 behavior.
+- `RAG/CODE/tests/test_api.py`, `RAG/CODE/tests/test_graph_api.py`, `RAG/CODE/tests/test_graph_store_integration.py`: updated fake service and added API and Neo4j coverage.
+
+Decisions (and alternatives rejected): Reused FastAPI's synchronous route threadpool and `Query` validation; no schema class or dependency was needed. Graph reads use parameterized Cypher, with labels derived from the validated store prefix. `schemas.py` did not need a change.
+
+Tests run:
+- `UV_CACHE_DIR=/private/tmp/p7-metrics-uv UV_OFFLINE=1 RAG/CODE/scripts/test.sh tests/test_graph_api.py tests/test_graph_store_integration.py tests/test_api.py` -> 14 passed, 7 skipped.
+- `UV_CACHE_DIR=/private/tmp/p7-metrics-uv UV_OFFLINE=1 RAG/CODE/scripts/test.sh` -> 136 passed, 14 skipped (150 collected).
+- `python3 -m compileall -q` on changed Python modules and tests -> passed.
+- `git diff --check` -> passed.
+
+Known limitations / open questions: Neo4j integration tests skipped because `NEO4J_PASSWORD` was not available; the new Cypher queries have not been exercised against a live database in this worktree. `codex-rtk gain` could not open its tracking database under the sandbox. The default uv cache was also sandbox-inaccessible, so tests used an existing offline cache.
+
+Next actions: Run `tests/test_graph_store_integration.py` with the existing Neo4j test setup before merging; review the diff.
```
