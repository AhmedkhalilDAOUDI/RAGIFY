"""Query pipeline: LangGraph orchestrates the retrieval stages; generation streams after it.

Stages per mode (docs/DECISIONS.md D-004):
  llm_only       no retrieval
  dense          Neo4j vector search
  sparse         BM25 (per owner)
  hybrid         dense + sparse fused with RRF
  hybrid_rerank  hybrid, then NIM cross-encoder reranking
  graphrag       hybrid + knowledge-graph expansion, then reranking of the union
"""

from collections import Counter
from dataclasses import dataclass, field, replace
import os
import threading
import time
from typing import Annotated, Callable, Iterator, Protocol, TypedDict

from langgraph.graph import END, START, StateGraph

from backend.nim.client import NimResponseError, NimTokenBudgetError

from generation.citations import parse_citations
from generation.context import Candidate, build_context
from generation.generate import AnswerResult, GenerationSettings, StreamReset, answer, answer_stream
from generation.prompts import INSUFFICIENT_EVIDENCE, PROMPT_VERSION, llm_only_messages
from pipeline.contracts import ModeUnavailable, QueryEvent, QueryResult, QuerySettings, RetrievedChunk
from retrieval.bm25 import BM25Index
from retrieval.fusion import rrf
from retrieval.indexing import IndexingReport, IndexingSettings, index_document


class GraphIndexMissing(ModeUnavailable):
    """graphrag mode was requested but no knowledge-graph expander is configured."""


class GraphExpander(Protocol):
    def expand(self, owner: str, question: str, seed_chunk_ids: list[str], limit: int) -> list[tuple[str, float, dict]]:
        """Chunks reached through the knowledge graph from the seeds: (chunk_id, score, explanation)."""


@dataclass(frozen=True)
class PipelineSettings:
    rrf_k: int = 60
    rerank_depth: int = 40     # fused candidates sent to the reranker (capped by QuerySettings.candidates)
    graph_seeds: int = 5       # cap on entry chunks: the fused top min(top_k, graph_seeds), i.e. what hybrid would return
    graph_limit: int = 10      # chunks reached by graph expansion
    graph_slots: int = 2       # final sources reserved for graph-reached chunks (at most top_k // 2); total stays top_k
    generation: GenerationSettings = field(default_factory=GenerationSettings)
    full_context_tokens: int = field(default_factory=lambda: int(os.environ.get("RAGIFY_FULL_CONTEXT_TOKENS", "24000")))
    indexing: IndexingSettings = field(default_factory=IndexingSettings)

    def __post_init__(self) -> None:
        if self.full_context_tokens <= 0:
            raise ValueError("RAGIFY_FULL_CONTEXT_TOKENS must be positive")


def _merge(a: dict, b: dict) -> dict:
    return {**a, **b}


def _merge_chunks(a: dict, b: dict) -> dict:
    """Per-chunk merge: a chunk found by several retrievers keeps its hit and all of its scores."""
    out = dict(a)
    for cid, c in b.items():
        prev = out.get(cid, {"hit": None, "scores": {}})
        out[cid] = {"hit": c.get("hit") or prev["hit"], "scores": {**prev["scores"], **c.get("scores", {})}}
    return out


class _State(TypedDict, total=False):
    owner: str
    question: str
    settings: QuerySettings
    chunks: Annotated[dict, _merge_chunks]      # chunk_id -> {"hit": DenseHit-like or None, "scores": {...}}
    dense: list
    sparse: list
    ranking: list                         # current ordered chunk ids
    graph_ids: list                       # graph-reached chunk ids (not seeds), best graph score first
    trace: Annotated[dict, _merge]
    timings: Annotated[dict, _merge]


class RagPipeline:
    def __init__(self, store, nim, settings: PipelineSettings = PipelineSettings(), graph: GraphExpander | None = None,
                 extractor: Callable[[list[tuple[str, str]]], list] | None = None):
        """graph: expander (and, if it has upsert_extractions/prune, the graph writer); extractor: chunk texts ->
        per-chunk extractions. With both, every newly indexed document is added to the knowledge graph."""
        self.store, self.nim, self.settings, self.graph, self.extractor = store, nim, settings, graph, extractor
        self._bm25: dict[str, BM25Index] = {}
        self._lock = threading.Lock()
        self._retrieval = self._build_graph()

    # --- documents -------------------------------------------------------------------------------
    def _owner_bm25(self, owner: str) -> BM25Index:
        """The owner's BM25 index, rebuilt from Neo4j the first time it is needed (e.g. after a restart)."""
        with self._lock:
            index = self._bm25.get(owner)
            if index is None:
                index = BM25Index()
                for cid, text in self.store.chunk_texts(owner):
                    index.add_document(cid, text)
                self._bm25[owner] = index
            return index

    def index(self, owner: str, data: bytes, filename: str) -> IndexingReport:
        self._owner_bm25(owner)
        with self._lock:
            report = index_document(data, filename, owner, self.store, self.nim, self._bm25, self.settings.indexing)
        if self.extractor and hasattr(self.graph, "upsert_extractions") and (
                not report.duplicate or self.graph.status(owner, report.doc_id) != "done"):
            # A duplicate upload whose earlier extraction failed or never ran retries it here.
            # shortcut: extraction runs inside the upload request (one LLM call per chunk); move to a background
            # job when documents get large.
            t = time.monotonic()
            self.graph.set_status(owner, report.doc_id, "pending")
            try:
                expected = set(self.store.chunk_ids(owner, report.doc_id))
                chunks = self.store.get_chunks(owner, sorted(expected))
                extractions = list(self.extractor([(c.chunk_id, c.text) for c in chunks]))
                returned = Counter(x.chunk_id for x in extractions)
                valid = [x for x in extractions if x.chunk_id in expected and returned[x.chunk_id] == 1
                         and getattr(x, "outcome", "ok") == "ok"]
                # Do not let duplicate, foreign, or failed outcomes replace earlier valid facts.
                self.graph.upsert_extractions(owner, valid)
            except NimResponseError:
                # The document stays searchable in every non-graph mode; re-uploading the file retries.
                self.graph.set_status(owner, report.doc_id, "failed")
                return replace(report, warnings=[*report.warnings,
                               "Knowledge-graph extraction failed; upload the same file again to retry."])
            # A passage with no entities is a valid result; invalid or missing model output is not.
            unsuccessful = expected - {x.chunk_id for x in valid}
            unexpected = set(returned) - expected
            if unsuccessful or unexpected:
                coverage = f"{len(unsuccessful)} of {len(expected)} passages"
                if unexpected:
                    coverage += f" and {len(unexpected)} unexpected outcomes"
                self.graph.set_status(owner, report.doc_id, "failed")
                return replace(report, warnings=[*report.warnings,
                               f"Knowledge-graph extraction failed for {coverage}; "
                               "upload the same file again to retry."])
            self.graph.set_status(owner, report.doc_id, "done")
            report = replace(report, timings_s={**report.timings_s, "graph": round(time.monotonic() - t, 3)})
        return report

    def list_documents(self, owner: str) -> list[dict]:
        return self.store.list_documents(owner)

    def graph_overview(self, owner: str, limit: int = 150) -> dict:
        if self.graph is None:
            raise GraphIndexMissing("knowledge-graph index is not configured")
        return self.graph.overview(owner, limit)

    def graph_entity(self, owner: str, ekey: str) -> dict | None:
        if self.graph is None:
            raise GraphIndexMissing("knowledge-graph index is not configured")
        return self.graph.entity(owner, ekey)

    def delete_document(self, owner: str, doc_id: str) -> bool:
        index = self._owner_bm25(owner)
        with self._lock:
            ids = self.store.chunk_ids(owner, doc_id)
            deleted = self.store.delete_document(owner, doc_id)
            for cid in ids:
                if cid in index:
                    index.remove_document(cid)
        if deleted and hasattr(self.graph, "prune"):
            self.graph.prune(owner)
        return deleted

    # --- retrieval graph -------------------------------------------------------------------------
    def _build_graph(self):
        g = StateGraph(_State)
        g.add_node("dense", self._dense)
        g.add_node("sparse", self._sparse)
        g.add_node("fuse", self._fuse)
        g.add_node("graph", self._expand)
        g.add_node("rerank", self._rerank)
        g.add_edge(START, "dense")
        g.add_edge(START, "sparse")
        g.add_edge(["dense", "sparse"], "fuse")
        g.add_conditional_edges("fuse", lambda s: {"graphrag": "graph", "hybrid_rerank": "rerank"}.get(s["settings"].mode, END),
                                ["graph", "rerank", END])
        g.add_edge("graph", "rerank")
        g.add_edge("rerank", END)
        return g.compile()

    def _dense(self, s: _State) -> dict:
        if s["settings"].mode in ("llm_only", "sparse"):
            return {"dense": []}
        t = time.monotonic()
        qv = self.nim.embed([s["question"]], "query")[0]
        t_embed = time.monotonic() - t
        hits = self.store.dense_search(s["owner"], qv, s["settings"].candidates)
        return {"dense": [h.chunk_id for h in hits],
                "chunks": {h.chunk_id: {"hit": h, "scores": {"dense": h.score, "rank_dense": i}} for i, h in enumerate(hits, 1)},
                "trace": {"dense": [(h.chunk_id, round(h.score, 6)) for h in hits]},
                "timings": {"embed_query": t_embed, "dense": time.monotonic() - t - t_embed}}

    def _sparse(self, s: _State) -> dict:
        if s["settings"].mode in ("llm_only", "dense"):
            return {"sparse": []}
        t = time.monotonic()
        hits = self._owner_bm25(s["owner"]).search(s["question"], s["settings"].candidates)
        return {"sparse": [h.id for h in hits],
                "chunks": {h.id: {"hit": None, "scores": {"bm25": h.score, "rank_bm25": i}} for i, h in enumerate(hits, 1)},
                "trace": {"sparse": [(h.id, round(h.score, 6), h.term_contributions) for h in hits]},
                "timings": {"bm25": time.monotonic() - t}}

    def _fuse(self, s: _State) -> dict:
        mode, dense, sparse = s["settings"].mode, s.get("dense", []), s.get("sparse", [])
        if mode in ("dense", "sparse", "llm_only"):
            return {"ranking": dense or sparse}
        t = time.monotonic()
        fused = rrf([dense, sparse], k=self.settings.rrf_k)
        update = {cid: {"scores": {**s["chunks"][cid]["scores"], "rrf": h.score, "rank_rrf": i}}
                  for i, h in enumerate(fused, 1) for cid in [h.id]}
        return {"ranking": [h.id for h in fused], "chunks": {k: {**s["chunks"][k], **v} for k, v in update.items()},
                "trace": {"fused": [(h.id, round(h.score, 6)) for h in fused]}, "timings": {"fuse": time.monotonic() - t}}

    def _expand(self, s: _State) -> dict:
        if self.graph is None:
            raise GraphIndexMissing("graphrag mode needs the knowledge-graph index, which is not configured")
        t = time.monotonic()
        seeds = s["ranking"][: min(self.settings.graph_seeds, s["settings"].top_k)]
        best: dict[str, tuple[float, dict]] = {}
        for cid, score, why in self.graph.expand(s["owner"], s["question"], seeds, self.settings.graph_limit):
            if cid not in best or score > best[cid][0]:  # several paths can reach one chunk: keep the strongest
                best[cid] = (score, why)
        found = sorted(((cid, score, why) for cid, (score, why) in best.items()), key=lambda x: (-x[1], x[0]))
        pool = s["ranking"][: self._depth(s["settings"])]
        chunks = {}
        for cid, score, _ in found:
            prev = s["chunks"].get(cid, {"hit": None, "scores": {}})
            chunks[cid] = {**prev, "scores": {**prev["scores"], "graph": score}}
        # Graph chunks join the rerank pool (also those fused below the rerank depth).
        ranking = pool + [cid for cid, _, _ in found if cid not in pool]
        return {"ranking": ranking, "chunks": chunks, "graph_ids": [cid for cid, _, _ in found],
                "trace": {"graph": [(cid, round(score, 6), why) for cid, score, why in found]},
                "timings": {"graph": time.monotonic() - t}}

    def _rerank(self, s: _State) -> dict:
        t = time.monotonic()
        pool = s["ranking"] if s["settings"].mode == "graphrag" else s["ranking"][: self._depth(s["settings"])]
        chunks = self._hydrate(s["owner"], pool, s["chunks"])
        pool = [cid for cid in pool if chunks[cid]["hit"] is not None]
        order = self.nim.rerank(s["question"], [chunks[cid]["hit"].text for cid in pool])
        ranking = [pool[i] for i, _ in order]
        for rank, (i, logit) in enumerate(order, 1):
            chunks[pool[i]]["scores"].update(rerank=logit, rank_rerank=rank)
        return {"ranking": ranking, "chunks": chunks,
                "trace": {"rerank": [(pool[i], round(logit, 6)) for i, logit in order]},
                "timings": {"rerank": time.monotonic() - t}}

    def _depth(self, settings: QuerySettings) -> int:
        """Rerank pool size: the configured depth, but never fewer than top_k."""
        return max(min(self.settings.rerank_depth, settings.candidates), settings.top_k)

    def _hydrate(self, owner: str, ids: list[str], chunks: dict) -> dict:
        """Fill in text/metadata for chunks known only by id (BM25 or graph hits)."""
        out = {cid: {"hit": c["hit"], "scores": dict(c["scores"])} for cid, c in chunks.items()}
        for cid in ids:
            out.setdefault(cid, {"hit": None, "scores": {}})
        missing = [cid for cid in ids if out[cid]["hit"] is None]
        for hit in self.store.get_chunks(owner, missing) if missing else []:
            out[hit.chunk_id]["hit"] = hit
        return out

    def _select(self, ranking: list[str], graph_ids: list[str], k: int) -> list[str]:
        """Top k by rank; in graphrag, up to graph_slots of them are reserved for graph-reached chunks so the graph
        can change what the generator sees. Replacing (not appending) keeps the source count equal across modes."""
        slots = min(self.settings.graph_slots, k // 2, len(graph_ids))
        picks = ranking[: k - slots]
        extra = [c for c in graph_ids if c not in picks and c in ranking][:slots]
        rest = [c for c in ranking if c not in picks and c not in extra]
        return picks + extra + rest[: k - len(picks) - len(extra)]

    def retrieve(self, owner: str, question: str, settings: QuerySettings) -> tuple[list[RetrievedChunk], dict, dict]:
        t = time.monotonic()
        if settings.mode == "full_context":
            hits = (hit for doc in self.store.list_documents(owner)
                    for hit in self.store.document_chunks(owner, doc["doc_id"]))
            retrieved = [RetrievedChunk(h.chunk_id, h.doc_id, h.title, h.page, tuple(h.section_path), h.text, {})
                         for h in hits]
            return retrieved, {}, {"retrieval_total": round(time.monotonic() - t, 4)}
        s = self._retrieval.invoke({"owner": owner, "question": question, "settings": settings,
                                    "chunks": {}, "trace": {}, "timings": {}})
        top = self._select(s.get("ranking", []), s.get("graph_ids", []), settings.top_k)
        chunks = self._hydrate(owner, top, s.get("chunks", {}))
        retrieved = [RetrievedChunk(h.chunk_id, h.doc_id, h.title, h.page, tuple(h.section_path), h.text,
                                    chunks[cid]["scores"])
                     for cid in top for h in [chunks[cid]["hit"]] if h is not None]
        trace = dict(s.get("trace", {}))
        traced = list(dict.fromkeys(row[0] for stage in trace.values() for row in stage))
        if settings.research and traced:  # research view: label every traced chunk, not only the selected ones
            known = self._hydrate(owner, traced, chunks)
            trace["chunks"] = {cid: {"title": h.title, "section": " > ".join(h.section_path), "excerpt": h.text[:200]}
                               for cid in traced for h in [known[cid]["hit"]] if h is not None}
        timings = {k: round(v, 4) for k, v in s.get("timings", {}).items()}
        timings["retrieval_total"] = round(time.monotonic() - t, 4)
        return retrieved, trace, timings

    # --- query -----------------------------------------------------------------------------------
    @staticmethod
    def _candidates(retrieved: list[RetrievedChunk]) -> list[Candidate]:
        return [Candidate(r.chunk_id, r.doc_id, r.title, r.page, " > ".join(r.section_path), r.text, r.scores)
                for r in retrieved]

    def _llm_only(self, question: str, text: str, usage: dict, latency: float, failure: str | None = None) -> AnswerResult:
        return AnswerResult(text, parse_citations(text, []), [], [], text.strip().startswith(INSUFFICIENT_EVIDENCE),
                            usage, latency, PROMPT_VERSION,
                            self._model(), failure)

    def _model(self) -> str | None:
        return self.settings.generation.model or self.nim.settings.llm_model

    def _result(self, question, settings, ans, retrieved, trace, timings, start) -> QueryResult:
        if settings.mode == "full_context":
            included = {source.candidate.chunk_id for source in ans.sources}
            retrieved = [chunk for chunk in retrieved if chunk.chunk_id in included]
        trace = {**trace, "context_dropped": [(d.chunk_id, d.reason) for d in ans.dropped]}
        timings = {**timings, "generation": round(ans.latency_seconds, 4), "total": round(time.monotonic() - start, 4)}
        return QueryResult(question, settings.mode, ans, retrieved, timings, trace)

    def query(self, owner: str, question: str, settings: QuerySettings) -> QueryResult:
        start = time.monotonic()
        if settings.mode == "llm_only":
            t = time.monotonic()
            try:
                r = self.nim.chat(llm_only_messages(question), model=self._model(),
                                  max_tokens=self.settings.generation.retry_max_tokens)
                ans = self._llm_only(question, r.text, {**r.usage, "reasoning_tokens": r.reasoning_tokens},
                                     time.monotonic() - t)
            except NimTokenBudgetError:
                # Same budget and same outcome as the grounded path (generation.generate.answer).
                ans = self._llm_only(question, f"{INSUFFICIENT_EVIDENCE} The model's answer exceeded the token budget.",
                                     {"error": "token_budget"}, time.monotonic() - t, failure="token_budget")
            return self._result(question, settings, ans, [], {}, {}, start)
        retrieved, trace, timings = self.retrieve(owner, question, settings)
        generation = (replace(self.settings.generation, context_token_budget=self.settings.full_context_tokens)
                      if settings.mode == "full_context" else self.settings.generation)
        ans = answer(question, self._candidates(retrieved), self.nim, generation)
        return self._result(question, settings, ans, retrieved, trace, timings, start)

    def query_stream(self, owner: str, question: str, settings: QuerySettings) -> Iterator[QueryEvent]:
        start = time.monotonic()
        if settings.mode == "llm_only":
            yield QueryEvent("retrieved", [])
            t, parts = time.monotonic(), []
            try:
                for delta in self.nim.chat_stream(llm_only_messages(question), model=self._model(),
                                                  max_tokens=self.settings.generation.retry_max_tokens):
                    parts.append(delta)
                    yield QueryEvent("delta", delta)
            except NimResponseError:
                if parts:  # tell the client to discard the partial text before the error surfaces
                    yield QueryEvent("reset", "stream_error")
                raise
            meta = self.nim.last_metadata
            usage = dict(meta.usage) if meta else {}
            ans = self._llm_only(question, "".join(parts), usage, time.monotonic() - t)
            yield QueryEvent("final", self._result(question, settings, ans, [], {}, {}, start))
            return
        retrieved, trace, timings = self.retrieve(owner, question, settings)
        generation = (replace(self.settings.generation, context_token_budget=self.settings.full_context_tokens)
                      if settings.mode == "full_context" else self.settings.generation)
        if settings.mode == "full_context":
            included = {source.candidate.chunk_id for source in build_context(self._candidates(retrieved), generation.context_token_budget).sources}
            yielded = [chunk for chunk in retrieved if chunk.chunk_id in included]
        else:
            yielded = retrieved
        yield QueryEvent("retrieved", yielded)
        for event in answer_stream(question, self._candidates(retrieved), self.nim, generation):
            if isinstance(event, str):
                yield QueryEvent("delta", event)
            elif isinstance(event, StreamReset):
                yield QueryEvent("reset", event.reason)
            else:
                yield QueryEvent("final", self._result(question, settings, event, retrieved, trace, timings, start))
