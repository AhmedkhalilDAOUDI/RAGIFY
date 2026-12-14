from dataclasses import dataclass

import pytest

from backend.nim.client import ChatResult
from pipeline.contracts import QuerySettings
from pipeline.service import GraphIndexMissing, PipelineSettings, RagPipeline
from retrieval.store import DenseHit

CHUNKS = {  # owner -> chunk_id -> (text, dense vector score for any query)
    "alice": {
        "a1": ("BM25 uses k1 and b parameters for term saturation.", 0.2),
        "a2": ("Dense retrieval embeds questions and passages in one vector space.", 0.9),
        "a3": ("Reciprocal rank fusion combines rankings from several retrievers.", 0.5),
        "a4": ("The knowledge graph links entities such as Neo4j and LangGraph.", 0.1),
    },
    "bob": {"b1": ("Payroll is processed monthly by the finance team.", 0.8)},
}


def hit(owner, cid, score=0.0):
    return DenseHit(cid, "doc-" + owner, "Title " + owner, 1, ("Sec",), CHUNKS[owner][cid][0], score)


class FakeStore:
    def __init__(self):
        self.chunk_text_calls, self.deleted = [], []

    def chunk_texts(self, owner):
        self.chunk_text_calls.append(owner)
        return [(cid, t) for cid, (t, _) in CHUNKS.get(owner, {}).items() if (owner, cid) not in self.deleted]

    def dense_search(self, owner, qv, k):
        hits = [hit(owner, cid, s) for cid, (_, s) in CHUNKS.get(owner, {}).items()]
        return sorted(hits, key=lambda h: -h.score)[:k]

    def get_chunks(self, owner, ids):
        return [hit(owner, cid) for cid in ids if cid in CHUNKS.get(owner, {})]

    def chunk_ids(self, owner, doc_id):
        return list(CHUNKS.get(owner, {}))

    def delete_document(self, owner, doc_id):
        self.deleted += [(owner, cid) for cid in CHUNKS.get(owner, {})]
        return True

    def list_documents(self, owner):
        return [{"doc_id": "doc-" + owner}]

    def document_chunks(self, owner, doc_id):
        return [hit(owner, cid) for cid in CHUNKS.get(owner, {})]


@dataclass
class _S:
    llm_model: str = "fake-llm"


class FakeNim:
    def __init__(self):
        self.settings, self.calls, self.last_metadata = _S(), [], None

    def embed(self, texts, input_type):
        self.calls.append(("embed", input_type))
        return [[1.0, 0.0] for _ in texts]

    def rerank(self, query, passages):
        self.calls.append(("rerank", len(passages)))
        # Prefer passages mentioning "graph", then shorter ones: deterministic and different from fusion.
        scored = [(i, (10.0 if "graph" in p else 0.0) - len(p) / 100) for i, p in enumerate(passages)]
        return sorted(scored, key=lambda x: -x[1])

    def chat(self, messages, model=None, max_tokens=1024):
        self.calls.append(("chat", messages[0]["content"][:20]))
        return ChatResult("Answer [1].", {"completion_tokens": 3}, None, "stop", 0)

    def chat_stream(self, messages, model=None, max_tokens=1024):
        self.calls.append(("chat_stream", None))
        yield from ["Answer ", "[1]."]


class FakeGraph:
    def __init__(self):
        self.seeds = None

    def expand(self, owner, question, seeds, limit):
        self.seeds = seeds
        return [("a4", 0.7, {"path": ["Neo4j", "LangGraph"]})] if owner == "alice" else []


def make(graph=None):
    store, nim = FakeStore(), FakeNim()
    return RagPipeline(store, nim, PipelineSettings(), graph), store, nim


def ids(result):
    return [r.chunk_id for r in result.retrieved]


def test_dense_mode_uses_vector_search_only():
    p, store, nim = make()
    r = p.query("alice", "how do embeddings work", QuerySettings("dense", top_k=2, candidates=4))
    assert ids(r) == ["a2", "a3"] and "bm25" not in r.retrieved[0].scores
    assert ("embed", "query") in nim.calls and not any(c[0] == "rerank" for c in nim.calls)
    assert store.chunk_text_calls == []  # BM25 not touched


def test_sparse_mode_hydrates_bm25_hits_from_store():
    p, _, nim = make()
    r = p.query("alice", "rank fusion retrievers", QuerySettings("sparse", top_k=1, candidates=4, research=True))
    assert ids(r) == ["a3"] and r.retrieved[0].text.startswith("Reciprocal") and "bm25" in r.retrieved[0].scores
    assert not any(c[0] == "embed" for c in nim.calls)
    assert "sparse" in r.trace and r.trace["sparse"][0][2]  # term contributions for research mode
    labels = r.trace["chunks"]  # every traced chunk gets a title/excerpt, including unselected BM25 hits
    assert set(labels) == {row[0] for row in r.trace["sparse"]}
    assert labels["a3"]["excerpt"].startswith("Reciprocal") and len(labels["a3"]["excerpt"]) <= 200
    plain = p.query("alice", "rank fusion retrievers", QuerySettings("sparse", top_k=1, candidates=4))
    assert "chunks" not in plain.trace  # ordinary queries skip the extra label lookup


def test_hybrid_keeps_both_scores_for_chunks_found_twice():
    p, _, _ = make()
    r = p.query("alice", "rank fusion retrievers", QuerySettings("hybrid", top_k=4, candidates=4))
    a3 = next(x for x in r.retrieved if x.chunk_id == "a3")
    assert {"dense", "bm25", "rrf"} <= set(a3.scores)
    assert ids(r)[0] == "a3"  # in both lists, so it wins RRF


def test_hybrid_rerank_reorders_with_reranker():
    p, _, nim = make()
    r = p.query("alice", "graph entities", QuerySettings("hybrid_rerank", top_k=2, candidates=4))
    assert ("rerank", 4) in nim.calls
    assert ids(r)[0] == "a4" and r.retrieved[0].scores["rank_rerank"] == 1


def test_graphrag_adds_graph_chunks_before_reranking():
    graph = FakeGraph()
    p, _, nim = make(graph)
    r = p.query("alice", "rank fusion retrievers", QuerySettings("graphrag", top_k=2, candidates=2))
    assert graph.seeds and graph.seeds[0] == "a3"
    assert ("rerank", 3) in nim.calls  # 2 hybrid candidates + 1 graph chunk
    assert ids(r)[0] == "a4" and r.retrieved[0].scores["graph"] == 0.7
    assert r.trace["graph"][0][2] == {"path": ["Neo4j", "LangGraph"]}


def test_graphrag_without_graph_index_fails_clearly():
    p, _, _ = make()
    with pytest.raises(GraphIndexMissing):
        p.query("alice", "q", QuerySettings("graphrag"))


def test_llm_only_skips_retrieval():
    p, store, nim = make()
    r = p.query("alice", "what is BM25", QuerySettings("llm_only"))
    assert r.retrieved == [] and [c[0] for c in nim.calls] == ["chat"] and store.chunk_text_calls == []
    assert r.answer.text == "Answer [1]." and r.answer.citations.chunk_ids == []


def test_owners_never_see_each_other():
    p, _, _ = make()
    for mode in ("dense", "sparse", "hybrid", "hybrid_rerank"):
        r = p.query("bob", "rank fusion retrievers payroll", QuerySettings(mode, top_k=4, candidates=4))
        assert set(ids(r)) <= {"b1"}, mode


def test_bm25_rebuilt_once_per_owner_and_updated_on_delete():
    p, store, _ = make()
    q = QuerySettings("sparse", top_k=4, candidates=4)
    p.query("alice", "rank fusion", q)
    p.query("alice", "rank fusion", q)
    assert store.chunk_text_calls == ["alice"]
    assert p.delete_document("alice", "doc-alice")
    assert p.query("alice", "rank fusion", q).retrieved == []


def test_stream_emits_retrieved_deltas_final():
    p, _, _ = make()
    events = list(p.query_stream("alice", "rank fusion retrievers", QuerySettings("hybrid", top_k=2, candidates=4)))
    kinds = [e.kind for e in events]
    assert kinds[0] == "retrieved" and kinds[-1] == "final" and kinds.count("delta") == 2
    final = events[-1].data
    assert final.answer.citations.coverage == 1.0 and final.answer.citations.chunk_ids == [ids(final)[0]]
    assert set(final.timings_s) >= {"retrieval_total", "generation", "total"}


def test_graph_duplicates_are_merged_keeping_best_score():
    class DupGraph:
        def expand(self, owner, question, seeds, limit):
            return [("a4", 0.3, {"path": "weak"}), ("a4", 0.8, {"path": "strong"})]
    p, _, nim = make(DupGraph())
    r = p.query("alice", "rank fusion retrievers", QuerySettings("graphrag", top_k=2, candidates=2))
    assert ("rerank", 3) in nim.calls and ids(r).count("a4") == 1
    assert r.trace["graph"] == [("a4", 0.8, {"path": "strong"})]


def test_rerank_pool_never_smaller_than_top_k():
    p, _, nim = make()
    p.settings = PipelineSettings(rerank_depth=1)
    r = p.query("alice", "rank fusion retrievers graph", QuerySettings("hybrid_rerank", top_k=3, candidates=4))
    assert ("rerank", 3) in nim.calls and len(r.retrieved) == 3


def test_llm_only_stream_failure_resets_then_raises():
    from backend.nim.client import NimUnavailableError
    p, _, nim = make()

    def broken(*a, **k):
        yield "partial"
        raise NimUnavailableError("lost")
    nim.chat_stream = broken
    events = []
    with pytest.raises(NimUnavailableError):
        for e in p.query_stream("alice", "q", QuerySettings("llm_only")):
            events.append(e)
    assert [e.kind for e in events] == ["retrieved", "delta", "reset"]


def test_index_extracts_graph_for_new_documents_and_prunes_on_delete():
    from retrieval.indexing import IndexingReport

    class GraphWriter(FakeGraph):
        def __init__(self):
            super().__init__()
            self.upserts, self.prunes = [], 0

        def upsert_extractions(self, owner, extractions):
            self.upserts.append((owner, extractions))

        def prune(self, owner):
            self.prunes += 1

        def set_status(self, owner, doc_id, status):
            self.state = status

        def status(self, owner, doc_id):
            return getattr(self, "state", None)

    seen = []
    graph = GraphWriter()
    p, store, _ = make(graph)
    from graph.extraction import ChunkExtraction
    p.extractor = lambda chunks: seen.append(chunks) or [ChunkExtraction(cid, [], [], []) for cid, _ in chunks]
    reports = iter([IndexingReport("doc-alice", "t", 1, 0, 4, False, [], {}),
                    IndexingReport("doc-alice", "t", 1, 0, 0, True, [], {})])
    import pipeline.service as svc
    orig = svc.index_document
    svc.index_document = lambda *a, **k: next(reports)
    try:
        r = p.index("alice", b"x", "a.md")
        assert "graph" in r.timings_s and len(graph.upserts) == 1 and graph.upserts[0][0] == "alice"
        assert [x.chunk_id for x in graph.upserts[0][1]] == ["a1", "a2", "a3", "a4"]
        assert [cid for cid, _ in seen[0]] == ["a1", "a2", "a3", "a4"]
        p.index("alice", b"x", "a.md")                      # duplicate: no second extraction
        assert len(graph.upserts) == 1
    finally:
        svc.index_document = orig
    p.delete_document("alice", "doc-alice")
    assert graph.prunes == 1


def test_graph_chunk_gets_a_reserved_slot_even_when_reranked_last():
    class G:
        def __init__(self):
            self.seeds = None

        def expand(self, owner, question, seeds, limit):
            self.seeds = seeds
            return [("a2", 0.9, {"entities": ["Neo4j"]})]
    g = G()
    p, _, _ = make(g)
    q = QuerySettings("graphrag", top_k=2, candidates=4)
    r = p.query("alice", "graph entities", q)        # whole corpus is in the pool; reranker puts a2 last
    assert len(g.seeds) == 2                          # entry points = what hybrid would return (top_k)
    assert ids(r) == ["a4", "a2"] and r.retrieved[1].scores["graph"] == 0.9
    base = p.query("alice", "graph entities", QuerySettings("hybrid_rerank", top_k=2, candidates=4))
    assert len(base.retrieved) == len(r.retrieved) and "a2" not in ids(base)   # same source count, graph changed it


def test_failed_graph_extraction_keeps_document_and_retries_on_reupload():
    from backend.nim.client import NimUnavailableError
    from retrieval.indexing import IndexingReport
    import pipeline.service as svc

    class Writer(FakeGraph):
        state, upserts = None, 0

        def upsert_extractions(self, owner, extractions):
            self.upserts += 1

        def set_status(self, owner, doc_id, status):
            self.state = status

        def status(self, owner, doc_id):
            return self.state

    graph, calls = Writer(), []

    def extractor(chunks):
        calls.append(1)
        if len(calls) == 1:
            raise NimUnavailableError("down")
        from graph.extraction import ChunkExtraction
        return [ChunkExtraction(cid, [], [], []) for cid, _ in chunks]
    p, _, _ = make(graph)
    p.extractor = extractor
    reports = iter([IndexingReport("doc-alice", "t", 1, 0, 4, False, [], {}),
                    IndexingReport("doc-alice", "t", 1, 0, 0, True, [], {}),
                    IndexingReport("doc-alice", "t", 1, 0, 0, True, [], {})])
    orig, svc.index_document = svc.index_document, lambda *a, **k: next(reports)
    try:
        first = p.index("alice", b"x", "a.md")
        assert graph.state == "failed" and any("retry" in w for w in first.warnings)
        p.index("alice", b"x", "a.md")                     # duplicate, but graph incomplete -> retried
        assert graph.state == "done" and graph.upserts == 1
        p.index("alice", b"x", "a.md")                     # duplicate and complete -> skipped
        assert len(calls) == 2
    finally:
        svc.index_document = orig


def test_llm_only_token_budget_becomes_graceful_answer():
    from backend.nim.client import NimTokenBudgetError
    p, _, nim = make()

    def exhausted(*a, **k):
        raise NimTokenBudgetError("budget")
    nim.chat = exhausted
    r = p.query("alice", "q", QuerySettings("llm_only"))
    assert r.answer.insufficient_evidence and r.answer.usage == {"error": "token_budget"}


def test_graph_status_separates_valid_empty_from_invalid_extractions():
    from types import SimpleNamespace
    from graph.extraction import ChunkExtraction
    from retrieval.indexing import IndexingReport
    import pipeline.service as svc

    class Writer:
        state, upserts = None, 0

        def upsert_extractions(self, owner, extractions):
            self.upserts += 1
            self.written.append([x.chunk_id for x in extractions])

        def set_status(self, owner, doc_id, status):
            self.state = status

        def status(self, owner, doc_id):
            return self.state

    outcomes = iter([["ok", "invalid"], ["ok", "failed"], ["ok"], ["ok", "ok"]])
    graph = Writer()
    graph.written = []
    p, _, _ = make(graph)
    p.extractor = lambda chunks: [ChunkExtraction(cid, [], [], [], outcome=o) for (cid, _), o in zip(chunks, next(outcomes))]
    p.store.chunk_ids = lambda owner, doc_id: ["c1", "c2"]
    p.store.get_chunks = lambda owner, ids: [SimpleNamespace(chunk_id=c, text="t") for c in ids]
    orig, svc.index_document = svc.index_document, lambda *a, **k: IndexingReport("doc-a", "t", 1, 0, 2, True, [], {})
    try:
        first = p.index("alice", b"x", "a.md")
        assert graph.state == "failed" and any("1 of 2 passages" in w for w in first.warnings)
        p.index("alice", b"x", "a.md")                     # retried because not done; budget failure also fails
        assert graph.state == "failed"
        missing = p.index("alice", b"x", "a.md")            # second passage omitted entirely
        assert graph.state == "failed" and any("1 of 2 passages" in w for w in missing.warnings)
        p.index("alice", b"x", "a.md")                     # every passage valid, even with no entities
        assert graph.state == "done" and graph.upserts == 4
        assert graph.written == [["c1"], ["c1"], ["c1"], ["c1", "c2"]]  # invalid or failed passages are never written
    finally:
        svc.index_document = orig


def test_full_context_gives_every_chunk_in_order_without_retrieval():
    p, store, nim = make()
    r = p.query("alice", "what is BM25", QuerySettings("full_context", top_k=1, candidates=1))
    assert ids(r) == ["a1", "a2", "a3", "a4"]  # top_k is ignored in this mode
    assert [c[0] for c in nim.calls] == ["chat"] and store.chunk_text_calls == []
    assert r.answer.citations.chunk_ids == ["a1"]


def test_full_context_budget_keeps_the_head_and_reports_the_rest():
    store, nim = FakeStore(), FakeNim()
    p = RagPipeline(store, nim, PipelineSettings(full_context_tokens=50), None)
    r = p.query("alice", "what is BM25", QuerySettings("full_context"))
    assert ids(r) and ids(r) == ["a1", "a2", "a3", "a4"][: len(ids(r))] and len(ids(r)) < 4
    assert {cid for cid, _ in r.trace["context_dropped"]} == {"a1", "a2", "a3", "a4"} - set(ids(r))


def test_full_context_stream_announces_the_chunks_it_sends():
    p, _, nim = make()
    events = list(p.query_stream("alice", "rank fusion", QuerySettings("full_context")))
    assert events[0].kind == "retrieved" and [c.chunk_id for c in events[0].data] == ids(events[-1].data)
    assert not any(c[0] in ("embed", "rerank") for c in nim.calls)


def test_full_context_with_no_documents_retrieves_nothing():
    p, _, nim = make()
    r = p.query("carol", "anything", QuerySettings("full_context"))
    assert r.retrieved == [] and not any(c[0] in ("embed", "rerank") for c in nim.calls)


def test_full_context_is_a_demo_mode_not_an_evaluation_condition():
    from pipeline.contracts import DEMO_MODES, MODES
    assert MODES == ("llm_only", "dense", "sparse", "hybrid", "hybrid_rerank", "graphrag")
    assert DEMO_MODES == (*MODES, "full_context")
    with pytest.raises(ValueError):
        PipelineSettings(full_context_tokens=0)


def test_llm_only_refusal_is_recognised_in_any_case():
    p, _, _ = make()
    assert p._llm_only("q", "Insufficient_Evidence no idea.", {}, 0.0).insufficient_evidence
