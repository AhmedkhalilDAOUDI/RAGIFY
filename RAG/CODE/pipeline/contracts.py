"""Contract between the query pipeline (pipeline/) and the HTTP API (backend/api/).

The API depends only on ``RagService``; tests use a fake. Every call is scoped to an owner id that the
API derives from the authenticated user, never from request input.
"""

from dataclasses import dataclass, field
from typing import Iterator, Literal, Protocol

from generation.generate import AnswerResult
from retrieval.indexing import IndexingReport

# Experimental conditions (docs/DECISIONS.md D-004); also selectable in research mode.
MODES = ("llm_only", "dense", "sparse", "hybrid", "hybrid_rerank", "graphrag")
DEMO_MODES = (*MODES, "full_context")


class ModeUnavailable(ValueError):
    """The requested mode cannot run with the current server configuration (API: 409 with this message)."""


@dataclass(frozen=True)
class QuerySettings:
    mode: str = "graphrag"
    top_k: int = 8            # sources passed to generation
    candidates: int = 40      # per-retriever depth before fusion / reranking
    research: bool = False    # label every traced chunk (title, section, excerpt) for the research view

    def __post_init__(self) -> None:
        if self.mode not in DEMO_MODES:
            raise ValueError(f"unknown mode: {self.mode}")
        if not (1 <= self.top_k <= self.candidates <= 200):
            raise ValueError("require 1 <= top_k <= candidates <= 200")


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: str
    doc_id: str
    title: str
    page: int | None
    section_path: tuple[str, ...]
    text: str
    scores: dict[str, float]  # any of: dense, bm25, rrf, rerank, graph; plus rank_<name>


@dataclass(frozen=True)
class QueryResult:
    question: str
    mode: str
    answer: AnswerResult
    retrieved: list[RetrievedChunk]
    timings_s: dict[str, float]
    trace: dict = field(default_factory=dict)  # research-mode detail: per-stage rankings, BM25 term contributions


@dataclass(frozen=True)
class QueryEvent:
    kind: Literal["retrieved", "delta", "reset", "final"]
    data: object  # list[RetrievedChunk] | str | str (reset reason) | QueryResult


class RagService(Protocol):
    def index(self, owner: str, data: bytes, filename: str) -> IndexingReport: ...
    def list_documents(self, owner: str) -> list[dict]: ...
    def delete_document(self, owner: str, doc_id: str) -> bool: ...
    def graph_overview(self, owner: str, limit: int = 150) -> dict: ...
    def graph_entity(self, owner: str, ekey: str) -> dict | None: ...
    def query(self, owner: str, question: str, settings: QuerySettings) -> QueryResult: ...
    def query_stream(self, owner: str, question: str, settings: QuerySettings) -> Iterator[QueryEvent]: ...
