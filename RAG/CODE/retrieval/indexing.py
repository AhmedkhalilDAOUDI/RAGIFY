"""Offline indexing pipeline: bytes -> ParsedDocument -> chunks -> NIM embeddings -> Neo4j (+ BM25)."""

from dataclasses import dataclass
import time

from ingestion.pipeline import ingest
from ingestion.validation import IngestionSettings, validate
from preprocessing.strategies import chunk_document
from retrieval.bm25 import BM25Index


@dataclass(frozen=True)
class IndexingSettings:
    strategy: str = "structure"
    chunk_size: int = 1200
    chunk_overlap: int = 150


@dataclass(frozen=True)
class IndexingReport:
    doc_id: str
    title: str
    pages: int
    ocr_pages: int
    chunks: int
    duplicate: bool
    warnings: list[str]
    timings_s: dict[str, float]


def make_ocr(nim):
    """Adapter from NimClient.ocr detections to page text in reading order (top-to-bottom, left-to-right)."""
    def ocr(png: bytes) -> str:
        detections = nim.ocr(png, "image/png")
        detections.sort(key=lambda d: (round(min(p["y"] for p in d[2]), 2), min(p["x"] for p in d[2])))
        return " ".join(d[0] for d in detections)
    return ocr


def index_document(data: bytes, filename: str, owner: str, store, nim, bm25_by_owner: dict | None = None,
                   settings: IndexingSettings = IndexingSettings()) -> IndexingReport:
    """Index one upload for one owner.

    bm25_by_owner maps owner -> BM25Index so sparse retrieval can never return another owner's chunks.
    A byte-identical upload with the same indexing configuration is skipped *before* parsing/OCR;
    with a different configuration it is reindexed (old chunks replaced in Neo4j and BM25).
    """
    t = {}
    start = time.monotonic()
    _, _, sha256 = validate(data, filename, IngestionSettings())
    config = {"strategy": settings.strategy, "size": settings.chunk_size, "overlap": settings.chunk_overlap,
              "embedding_model": store.embedding_model}
    existing = store.find_document(owner, sha256)
    if existing and existing["config"] == config:
        return IndexingReport(existing["doc_id"], existing["title"] or "", existing["pages"] or 0, 0, 0, True, [],
                              {"total": round(time.monotonic() - start, 3)})
    doc = ingest(data, filename, ocr=make_ocr(nim))
    t["parse"] = time.monotonic() - start
    s = time.monotonic()
    chunks = chunk_document(doc, settings.strategy, settings.chunk_size, settings.chunk_overlap)
    t["chunk"] = time.monotonic() - s
    s = time.monotonic()
    vectors = nim.embed([c.text for c in chunks], "passage") if chunks else []
    t["embed"] = time.monotonic() - s
    s = time.monotonic()
    old_ids = store.chunk_ids(owner, doc.doc_id) if existing else []
    store.upsert_document(owner, doc, chunks, vectors, config)
    t["store"] = time.monotonic() - s
    if bm25_by_owner is not None:
        index = bm25_by_owner.setdefault(owner, BM25Index())
        for cid in old_ids:
            if cid in index:
                index.remove_document(cid)
        for c in chunks:
            index.add_document(c.chunk_id, c.text)
    t["total"] = time.monotonic() - start
    return IndexingReport(doc.doc_id, doc.title, len(doc.pages), sum(p.source == "ocr" for p in doc.pages),
                          len(chunks), False, doc.warnings, {k: round(v, 3) for k, v in t.items()})
