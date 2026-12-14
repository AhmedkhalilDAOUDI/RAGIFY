"""Knowledge graph in Neo4j: owner-scoped entities, chunk provenance and graph expansion for GraphRAG.

Schema (labels carry the store prefix):
  (:Chunk)-[:MENTIONS]->(:Entity {key: owner:entity_key, owner, ekey, name, type, description})
  (:Entity)-[:RELATED {owner, type, evidence, chunk_id}]->(:Entity)
Every relation records the chunk it was extracted from, so deleting or reindexing a document removes exactly
the graph facts that came from it (``prune``).
"""

import math
import re

from retrieval.store import Neo4jStore


class Neo4jGraph:
    def __init__(self, store: Neo4jStore, direct_weight: float = 1.0, neighbour_weight: float = 0.5,
                 max_neighbours: int = 50):
        self.s = store
        self.entity_label = store.chunk.removesuffix("Chunk") + "Entity"
        self.w_direct, self.w_neighbour, self.max_neighbours = direct_weight, neighbour_weight, max_neighbours

    def ensure_schema(self) -> None:
        self.s._run(f"CREATE CONSTRAINT {self.entity_label.lower()}_key IF NOT EXISTS FOR (e:{self.entity_label}) REQUIRE e.key IS UNIQUE")
        self.s._run(f"CREATE INDEX {self.entity_label.lower()}_owner IF NOT EXISTS FOR (e:{self.entity_label}) ON (e.owner)")

    def upsert_extractions(self, owner: str, extractions) -> dict:
        """Replace the graph facts of each extracted chunk. Extractions are duck-typed:
        .chunk_id, .entities[.key .name .type .description], .relations[.source_key .target_key .type .evidence]."""
        rows = [{
            "chunk": f"{owner}:{x.chunk_id}", "chunk_id": x.chunk_id,
            "entities": [{"key": f"{owner}:{e.key}", "ekey": e.key, "name": e.name, "type": e.type,
                          "description": e.description or ""} for e in x.entities],
            "relations": [{"s": f"{owner}:{r.source_key}", "t": f"{owner}:{r.target_key}", "type": r.type,
                           "evidence": r.evidence} for r in x.relations],
        } for x in extractions]

        def work(tx):
            tx.run(f"UNWIND $rows AS row MATCH (c:{self.s.chunk} {{key: row.chunk}})-[m:MENTIONS]->() DELETE m", rows=rows)
            tx.run(f"UNWIND $rows AS row MATCH ()-[r:RELATED {{owner: $o, chunk_id: row.chunk_id}}]->() DELETE r",
                   rows=rows, o=owner)
            tx.run(
                f"UNWIND $rows AS row MATCH (c:{self.s.chunk} {{key: row.chunk}}) "
                f"UNWIND row.entities AS ent "
                f"MERGE (e:{self.entity_label} {{key: ent.key}}) "
                f"ON CREATE SET e.owner = $o, e.ekey = ent.ekey, e.name = ent.name, e.type = ent.type, "
                f"e.description = ent.description "
                f"ON MATCH SET e.description = CASE WHEN size(ent.description) > size(coalesce(e.description, '')) "
                f"THEN ent.description ELSE e.description END "
                f"MERGE (c)-[:MENTIONS]->(e)", rows=rows, o=owner)
            tx.run(
                f"UNWIND $rows AS row MATCH (:{self.s.chunk} {{key: row.chunk}}) "
                f"UNWIND row.relations AS rel "
                f"MATCH (a:{self.entity_label} {{key: rel.s}}), (b:{self.entity_label} {{key: rel.t}}) "
                f"CREATE (a)-[:RELATED {{owner: $o, type: rel.type, evidence: rel.evidence, chunk_id: row.chunk_id}}]->(b)",
                rows=rows, o=owner)

        with self.s.driver.session(database="neo4j") as session:
            session.execute_write(work)
        return self.prune(owner)

    def prune(self, owner: str) -> dict:
        """Drop relations whose source chunk is gone and entities no chunk mentions any more."""
        r = self.s._run(
            f"MATCH ()-[r:RELATED {{owner: $o}}]->() "
            f"WHERE NOT EXISTS {{ MATCH (c:{self.s.chunk} {{key: $o + ':' + r.chunk_id}}) }} "
            f"DELETE r RETURN count(r) AS n", o=owner)
        e = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o}}) WHERE NOT EXISTS {{ MATCH (:{self.s.chunk})-[:MENTIONS]->(e) }} "
            f"DETACH DELETE e RETURN count(e) AS n", o=owner)
        return {"relations_removed": r[0]["n"], "entities_removed": e[0]["n"]}

    def set_status(self, owner: str, doc_id: str, status: str) -> None:
        """Graph extraction state of a document: pending | done | failed."""
        self.s._run(f"MATCH (d:{self.s.doc} {{key: $k}}) SET d.graph_status = $st", k=f"{owner}:{doc_id}", st=status)

    def status(self, owner: str, doc_id: str) -> str | None:
        r = self.s._run(f"MATCH (d:{self.s.doc} {{key: $k}}) RETURN d.graph_status AS st", k=f"{owner}:{doc_id}")
        return r[0]["st"] if r else None

    def stats(self, owner: str) -> dict:
        r = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o}}) WITH count(e) AS entities "
            f"OPTIONAL MATCH ()-[r:RELATED {{owner: $o}}]->() RETURN entities, count(r) AS relations", o=owner)
        return dict(r[0])

    def overview(self, owner: str, limit: int = 150) -> dict:
        stats = self.stats(owner)
        rows = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o}}) "
            f"OPTIONAL MATCH (d:{self.s.doc} {{owner: $o}})-[:HAS_CHUNK]->(c:{self.s.chunk} {{owner: $o}})-[:MENTIONS]->(e) "
            f"WITH e, count(DISTINCT c) AS mentions, collect(DISTINCT d.doc_id) AS docs "
            f"OPTIONAL MATCH (e)-[r:RELATED {{owner: $o}}]-(n:{self.entity_label} {{owner: $o}}) "
            f"RETURN e.ekey AS id, e.name AS name, e.type AS type, mentions, docs, "
            f"mentions + count(DISTINCT r) AS degree "
            f"ORDER BY degree DESC, id LIMIT $limit", o=owner, limit=limit)
        nodes = [dict(row) for row in rows]
        edges = self.s._run(
            f"MATCH (a:{self.entity_label} {{owner: $o}})-[r:RELATED {{owner: $o}}]->"
            f"(b:{self.entity_label} {{owner: $o}}) "
            f"WHERE a.ekey IN $ids AND b.ekey IN $ids "
            f"RETURN a.ekey AS source, b.ekey AS target, r.type AS type, "
            f"count(DISTINCT r.chunk_id) AS weight ORDER BY source, target, type",
            o=owner, ids=[node["id"] for node in nodes]) if nodes else []
        return {"nodes": nodes, "edges": [dict(row) for row in edges],
                "stats": {**stats, "truncated": stats["entities"] > len(nodes)}}

    def entity(self, owner: str, ekey: str, limit: int = 8) -> dict | None:
        rows = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}}) "
            f"RETURN e.ekey AS id, e.name AS name, e.type AS type, e.description AS description",
            o=owner, key=ekey)
        if not rows:
            return None
        result = dict(rows[0])
        neighbours = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}})-[r:RELATED {{owner: $o}}]-"
            f"(n:{self.entity_label} {{owner: $o}}) "
            f"WITH e, n, r.type AS relation, "
            f"CASE WHEN startNode(r) = e THEN 'out' ELSE 'in' END AS direction, "
            f"collect(DISTINCT r.evidence) AS evidence "
            f"RETURN n.ekey AS id, n.name AS name, n.type AS type, relation, direction, "
            f"head(evidence) AS evidence ORDER BY id, relation, direction LIMIT 25",
            o=owner, key=ekey)
        passages = self.s._run(
            f"MATCH (e:{self.entity_label} {{owner: $o, ekey: $key}})<-[:MENTIONS]-"
            f"(c:{self.s.chunk} {{owner: $o}})<-[:HAS_CHUNK]-(d:{self.s.doc} {{owner: $o}}) "
            f"RETURN c.chunk_id AS chunk_id, d.doc_id AS doc_id, d.title AS title, "
            f"coalesce(head(c.section_path), '') AS section, left(c.text, 300) AS excerpt "
            f"ORDER BY chunk_id LIMIT $limit", o=owner, key=ekey, limit=limit)
        return {**result, "neighbours": [dict(row) for row in neighbours],
                "passages": [dict(row) for row in passages]}

    def expand(self, owner: str, question: str, seed_chunk_ids: list[str], limit: int) -> list[tuple[str, float, dict]]:
        """Chunks related to the seeds through shared or neighbouring entities.

        Entry entities: those mentioned by the seed chunks, plus entities whose name appears in the question.
        score(chunk) = sum over entry entities it mentions of w_direct / ln(2 + df) plus, for entities one RELATED
        hop away, w_neighbour / ln(2 + df), where df = number of chunks mentioning the entity (dampens hubs).
        """
        if limit <= 0:
            return []
        seeds = [f"{owner}:{c}" for c in seed_chunk_ids]
        # shortcut: whole-word match of names against the punctuation-stripped question, so names that
        # themselves contain punctuation ("C++", "Dr. X") only enter via seed chunks; upgrade to a full-text index.
        q = " " + " ".join(re.sub(r"[^\w]+", " ", question.casefold()).split()) + " "
        entry = self.s._run(
            f"MATCH (c:{self.s.chunk})-[:MENTIONS]->(e:{self.entity_label}) WHERE c.key IN $seeds "
            f"RETURN DISTINCT e.key AS key, e.name AS name "
            f"UNION "
            f"MATCH (e:{self.entity_label} {{owner: $o}}) WHERE size(e.name) >= 3 AND $q CONTAINS (' ' + toLower(e.name) + ' ') "
            f"RETURN DISTINCT e.key AS key, e.name AS name", seeds=seeds, o=owner, q=q)
        direct = {x["key"]: x["name"] for x in entry}
        if not direct:
            return []
        hops = self.s._run(
            f"MATCH (e:{self.entity_label})-[r:RELATED]-(n:{self.entity_label}) WHERE e.key IN $keys AND NOT n.key IN $keys "
            f"RETURN e.name AS src, r.type AS type, n.key AS key, n.name AS name LIMIT $cap",
            keys=list(direct), cap=self.max_neighbours)
        neighbours: dict[str, tuple[str, str]] = {}
        for h in hops:
            neighbours.setdefault(h["key"], (h["name"], f"{h['src']} -{h['type']}- {h['name']}"))
        rows = self.s._run(
            f"MATCH (e:{self.entity_label}) WHERE e.key IN $keys "
            f"MATCH (c:{self.s.chunk})-[:MENTIONS]->(e) "
            f"WITH e, collect(c) AS cs, count(c) AS df UNWIND cs AS c "
            f"WITH e, df, c WHERE NOT c.key IN $seeds RETURN c.chunk_id AS chunk_id, e.key AS key, df",
            keys=list(direct) + list(neighbours), seeds=seeds)
        score: dict[str, float] = {}
        why: dict[str, dict] = {}
        for r in rows:
            is_direct = r["key"] in direct
            w = (self.w_direct if is_direct else self.w_neighbour) / math.log(2 + r["df"])
            score[r["chunk_id"]] = score.get(r["chunk_id"], 0.0) + w
            info = why.setdefault(r["chunk_id"], {"entities": [], "paths": []})
            if is_direct:
                info["entities"].append(direct[r["key"]])
            else:
                info["paths"].append(neighbours[r["key"]][1])
        ranked = sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
        return [(cid, round(s, 6), {k: sorted(v) for k, v in why[cid].items()}) for cid, s in ranked]
