"""Neo4j persistence for documents, chunks and embeddings, with per-owner isolation.

Every node carries an ``owner`` property and every query filters on it; the vector index declares
``owner`` as an in-index filter property so top-k is computed only over the caller's chunks.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
import re

from neo4j import GraphDatabase

from ingestion.models import ParsedDocument
from preprocessing.strategies import DocChunk


class IndexModelMismatch(RuntimeError):
    """The stored index was built with a different embedding model or dimension: reindex required."""


@dataclass(frozen=True)
class DenseHit:
    chunk_id: str
    doc_id: str
    title: str
    page: int | None
    section_path: tuple[str, ...]
    text: str
    score: float


_LABEL = re.compile(r"^[A-Z][A-Za-z0-9]{0,30}$")


class Neo4jStore:
    def __init__(self, uri: str, user: str, password: str, embedding_model: str, dimensions: int,
                 prefix: str = ""):
        # prefix lets tests use separate labels/indexes in the same database.
        if prefix and not _LABEL.match(prefix):
            raise ValueError("prefix must be a CamelCase identifier")
        if dimensions < 1 or dimensions > 4096:
            raise ValueError("Neo4j vector indexes support 1..4096 dimensions")
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self.embedding_model, self.dimensions = embedding_model, dimensions
        self.doc, self.chunk, self.meta = f"{prefix}Document", f"{prefix}Chunk", f"{prefix}IndexMeta"
        self.vindex = f"{prefix.lower()}chunk_embedding" if prefix else "chunk_embedding"

    def close(self) -> None:
        self.driver.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def _run(self, query: str, **params):
        records, _, _ = self.driver.execute_query(query, params, database_="neo4j")
        return records

    def ping(self) -> bool:
        records = self._run("RETURN 1 AS ok")
        return bool(records) and records[0]["ok"] == 1

    def ensure_schema(self) -> None:
        """Create constraints and the vector index; refuse to mix embedding spaces."""
        self._run(f"CREATE CONSTRAINT {self.doc.lower()}_key IF NOT EXISTS FOR (d:{self.doc}) REQUIRE d.key IS UNIQUE")
        self._run(f"CREATE CONSTRAINT {self.chunk.lower()}_key IF NOT EXISTS FOR (c:{self.chunk}) REQUIRE c.key IS UNIQUE")
        meta = self._run(f"MATCH (m:{self.meta} {{name: 'default'}}) RETURN m.embedding_model AS model, m.dimensions AS dims")
        if meta and (meta[0]["model"] != self.embedding_model or meta[0]["dims"] != self.dimensions):
            raise IndexModelMismatch(
                f"index built with {meta[0]['model']} ({meta[0]['dims']}-d); configured {self.embedding_model} "
                f"({self.dimensions}-d). Reindex all documents before switching models.")
        if not meta:
            self._run(f"CREATE (:{self.meta} {{name: 'default', embedding_model: $m, dimensions: $d, created_at: $t}})",
                      m=self.embedding_model, d=self.dimensions, t=_now())
        self._run(
            f"CYPHER 25 CREATE VECTOR INDEX {self.vindex} IF NOT EXISTS FOR (c:{self.chunk}) ON c.embedding "
            f"WITH [c.owner] OPTIONS {{indexConfig: {{`vector.dimensions`: {self.dimensions}, "
            f"`vector.similarity_function`: 'cosine'}}}}")
        self._run("CALL db.awaitIndexes(120)")

    def find_document(self, owner: str, sha256: str) -> dict | None:
        """The owner's document with these bytes, with the indexing config it was built with."""
        r = self._run(
            f"MATCH (d:{self.doc} {{owner: $o, sha256: $s}}) RETURN d.doc_id AS doc_id, d.title AS title, "
            f"d.page_count AS pages, d.cfg_strategy AS strategy, d.cfg_size AS size, d.cfg_overlap AS overlap, "
            f"d.embedding_model AS embedding_model", o=owner, s=sha256)
        if not r:
            return None
        x = dict(r[0])
        x["config"] = {k: x.pop(k) for k in ("strategy", "size", "overlap", "embedding_model")}
        return x

    def chunk_ids(self, owner: str, doc_id: str) -> list[str]:
        r = self._run(f"MATCH (:{self.doc} {{key: $k}})-[:HAS_CHUNK]->(c) RETURN c.chunk_id AS id", k=f"{owner}:{doc_id}")
        return [x["id"] for x in r]

    def upsert_document(self, owner: str, doc: ParsedDocument, chunks: list[DocChunk],
                        embeddings: list[list[float]], config: dict | None = None) -> None:
        """Replace a document and all its chunks in one transaction."""
        if len(chunks) != len(embeddings):
            raise ValueError("one embedding per chunk is required")
        if any(len(v) != self.dimensions for v in embeddings):
            raise IndexModelMismatch(f"embedding dimension differs from index ({self.dimensions})")
        rows = [{
            "key": f"{owner}:{c.chunk_id}", "chunk_id": c.chunk_id, "text": c.text, "page": c.page,
            "section_path": list(c.section_path), "start": c.start, "end": c.end, "strategy": c.strategy,
            "size": c.size, "overlap": c.overlap, "embedding": v,
        } for c, v in zip(chunks, embeddings)]
        dkey = f"{owner}:{doc.doc_id}"

        def work(tx):
            tx.run(f"MATCH (d:{self.doc} {{key: $k}})-[:HAS_CHUNK]->(c) DETACH DELETE c", k=dkey)
            tx.run(
                f"MERGE (d:{self.doc} {{key: $k}}) SET d.doc_id = $id, d.owner = $o, d.filename = $fn, "
                f"d.title = $title, d.mime = $mime, d.sha256 = $sha, d.size_bytes = $size, "
                f"d.page_count = $pages, d.warnings = $warn, d.embedding_model = $model, "
                f"d.chunk_count = $n, d.status = 'indexed', d.indexed_at = $t, "
                f"d.cfg_strategy = $cs, d.cfg_size = $cz, d.cfg_overlap = $co",
                k=dkey, id=doc.doc_id, o=owner, fn=doc.filename, title=doc.title, mime=doc.mime,
                sha=doc.sha256, size=doc.size_bytes, pages=len(doc.pages), warn=list(doc.warnings),
                model=self.embedding_model, n=len(rows), t=_now(), cs=(config or {}).get("strategy"),
                cz=(config or {}).get("size"), co=(config or {}).get("overlap"))
            tx.run(
                f"MATCH (d:{self.doc} {{key: $k}}) UNWIND $rows AS r "
                f"CREATE (c:{self.chunk}) SET c = r, c.owner = $o, c.doc_id = $id "
                f"CREATE (d)-[:HAS_CHUNK]->(c)",
                k=dkey, rows=rows, o=owner, id=doc.doc_id)

        with self.driver.session(database="neo4j") as s:
            s.execute_write(work)

    def delete_document(self, owner: str, doc_id: str) -> bool:
        r = self._run(
            f"MATCH (d:{self.doc} {{key: $k}}) OPTIONAL MATCH (d)-[:HAS_CHUNK]->(c) "
            f"WITH d, collect(c) AS cs FOREACH (c IN cs | DETACH DELETE c) DETACH DELETE d RETURN count(*) AS n",
            k=f"{owner}:{doc_id}")
        return bool(r and r[0]["n"])

    def list_documents(self, owner: str) -> list[dict]:
        r = self._run(
            f"MATCH (d:{self.doc} {{owner: $o}}) RETURN d.doc_id AS doc_id, d.title AS title, "
            f"d.filename AS filename, d.chunk_count AS chunks, d.page_count AS pages, d.status AS status, "
            f"d.indexed_at AS indexed_at, d.warnings AS warnings ORDER BY d.indexed_at DESC", o=owner)
        return [dict(x) for x in r]

    def chunk_texts(self, owner: str) -> list[tuple[str, str]]:
        """(chunk_id, text) for rebuilding the owner's BM25 index after a restart."""
        r = self._run(f"MATCH (c:{self.chunk} {{owner: $o}}) RETURN c.chunk_id AS id, c.text AS text", o=owner)
        return [(x["id"], x["text"]) for x in r]

    def get_chunks(self, owner: str, chunk_ids: list[str]) -> list[DenseHit]:
        r = self._run(
            f"UNWIND $ids AS cid MATCH (d:{self.doc})-[:HAS_CHUNK]->(c:{self.chunk} {{key: $o + ':' + cid}}) "
            f"RETURN c, d.title AS title", ids=chunk_ids, o=owner)
        return [_hit(x["c"], x["title"], 0.0) for x in r]

    def document_chunks(self, owner: str, doc_id: str) -> list[DenseHit]:
        r = self._run(
            f"MATCH (d:{self.doc} {{key: $k}})-[:HAS_CHUNK]->(c:{self.chunk}) "
            f"RETURN c, d.title AS title ORDER BY c.page, c.start, c.end, c.chunk_id",
            k=f"{owner}:{doc_id}")
        return [_hit(x["c"], x["title"], 0.0) for x in r]

    def dense_search(self, owner: str, query_vector: list[float], k: int) -> list[DenseHit]:
        if len(query_vector) != self.dimensions:
            raise IndexModelMismatch("query embedding dimension differs from index")
        r = self._run(
            f"CYPHER 25 MATCH (c:{self.chunk}) SEARCH c IN (VECTOR INDEX {self.vindex} FOR $q "
            f"WHERE c.owner = $o LIMIT $k) SCORE AS score "
            f"MATCH (d:{self.doc})-[:HAS_CHUNK]->(c) RETURN c, d.title AS title, score ORDER BY score DESC",
            q=query_vector, o=owner, k=k)
        return [_hit(x["c"], x["title"], x["score"]) for x in r]


def _hit(node, title, score) -> DenseHit:
    return DenseHit(node["chunk_id"], node["doc_id"], title or "", node.get("page"),
                    tuple(node.get("section_path") or ()), node["text"], float(score))


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
