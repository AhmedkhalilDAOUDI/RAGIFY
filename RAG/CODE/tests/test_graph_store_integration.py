"""Knowledge-graph store against a running Neo4j (skipped when unavailable). Test* labels, cleaned up."""
from dataclasses import dataclass, field
import uuid

import pytest

from tests.test_store_integration import _doc, _store
from preprocessing.strategies import DocChunk

pytest.importorskip("neo4j")
from retrieval.graph_store import Neo4jGraph  # noqa: E402


@dataclass
class E:
    key: str
    name: str
    type: str
    description: str = ""


@dataclass
class R:
    source_key: str
    target_key: str
    type: str
    evidence: str


@dataclass
class X:
    chunk_id: str
    entities: list
    relations: list = field(default_factory=list)


@pytest.fixture
def graph():
    s = _store()
    s.ensure_schema()
    g = Neo4jGraph(s)
    g.ensure_schema()
    yield g
    s._run("MATCH (n) WHERE n:TestDocument OR n:TestChunk OR n:TestEntity DETACH DELETE n")
    s.close()


def _index(g, owner, doc_id, n):
    chunks = [DocChunk(f"{doc_id}:{i}", doc_id, f"text {i}", 1, ("S",), i, i + 1, "fixed", 10, 0) for i in range(n)]
    v = [1.0] + [0.0] * 7
    g.s.upsert_document(owner, _doc(doc_id), chunks, [v] * n)


ALICE = E("alice|person", "Alice Martin", "PERSON", "engineer")
NEO = E("neo4j|technology", "Neo4j", "TECHNOLOGY", "graph database")
LG = E("langgraph|technology", "LangGraph", "TECHNOLOGY", "orchestration library")
HUB = E("company|organization", "Company", "ORGANIZATION")


def _seed(g, owner):
    _index(g, owner, "d", 5)
    g.upsert_extractions(owner, [
        X("d:0", [ALICE, NEO, HUB], [R(ALICE.key, NEO.key, "EXPERT_IN", "Alice is our Neo4j expert")]),
        X("d:1", [NEO, HUB]),
        X("d:2", [LG, HUB], [R(LG.key, NEO.key, "USES", "LangGraph stores state in Neo4j")]),
        X("d:3", [HUB]),
        X("d:4", [ALICE]),
    ])


def test_expand_scores_direct_neighbour_and_dampens_hubs(graph):
    o = f"o-{uuid.uuid4().hex}"
    _seed(graph, o)
    out = graph.expand(o, "who knows the database?", ["d:0"], 10)
    got = {cid: (score, why) for cid, score, why in out}
    assert "d:0" not in got                                   # seeds are not returned
    assert {"d:1", "d:2", "d:4"} <= set(got)
    assert got["d:1"][0] > got["d:3"][0]                      # Neo4j (df 2) + hub beats hub alone (df 4)
    assert "Neo4j" in got["d:1"][1]["entities"]
    assert any("USES" in p for p in got["d:2"][1]["paths"])  # reached through LangGraph -USES- Neo4j
    assert [c for c, _, _ in out] == sorted(got, key=lambda c: (-got[c][0], c))


def test_question_entities_are_entry_points(graph):
    o = f"o-{uuid.uuid4().hex}"
    _seed(graph, o)
    out = graph.expand(o, "What does LangGraph do?", [], 5)
    assert out and out[0][0] == "d:2" and "LangGraph" in out[0][2]["entities"]


def test_owner_isolation_and_prune_after_delete(graph):
    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
    _seed(graph, a)
    _seed(graph, b)
    assert graph.stats(a) == {"entities": 4, "relations": 2}
    graph.s.delete_document(a, "d")
    assert graph.prune(a) == {"relations_removed": 2, "entities_removed": 4}
    assert graph.stats(a) == {"entities": 0, "relations": 0} and graph.expand(a, "Neo4j", [], 5) == []
    assert graph.stats(b) == {"entities": 4, "relations": 2}


def test_reextraction_replaces_chunk_facts(graph):
    o = f"o-{uuid.uuid4().hex}"
    _seed(graph, o)
    graph.upsert_extractions(o, [X("d:0", [NEO])])            # Alice + EXPERT_IN no longer stated in d:0
    assert graph.stats(o) == {"entities": 4, "relations": 1}  # Alice survives via d:4
    graph.upsert_extractions(o, [X("d:4", [])])
    assert graph.stats(o)["entities"] == 3


def test_graph_status_roundtrip(graph):
    o = f"o-{uuid.uuid4().hex}"
    _index(graph, o, "d", 1)
    assert graph.status(o, "d") is None
    graph.set_status(o, "d", "failed")
    assert graph.status(o, "d") == "failed" and graph.status("someone-else", "d") is None


def test_overview_ranking_truncation_edge_weight_and_owner_isolation(graph):
    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
    _seed(graph, a)
    _seed(graph, b)
    graph.upsert_extractions(a, [
        X("d:1", [NEO, HUB], [R(ALICE.key, NEO.key, "EXPERT_IN", "Repeated assertion")]),
    ])
    full = graph.overview(a)
    assert full["stats"] == {"entities": 4, "relations": 3, "truncated": False}
    assert [n["id"] for n in full["nodes"]] == [NEO.key, ALICE.key, HUB.key, LG.key]
    assert full["nodes"][0]["mentions"] == 2 and full["nodes"][0]["degree"] == 5
    assert all(n["docs"] == ["d"] for n in full["nodes"])  # the documents each entity appears in
    assert {tuple(e[k] for k in ("source", "target", "type", "weight")) for e in full["edges"]} == {
        (ALICE.key, NEO.key, "EXPERT_IN", 2), (LG.key, NEO.key, "USES", 1)}
    small = graph.overview(a, 2)
    assert small["stats"]["truncated"] is True and small["edges"] == [
        {"source": ALICE.key, "target": NEO.key, "type": "EXPERT_IN", "weight": 2}]
    assert graph.overview(b)["stats"] == {"entities": 4, "relations": 2, "truncated": False}


def test_entity_neighbours_passages_and_owner_isolation(graph):
    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
    _seed(graph, a)
    _seed(graph, b)
    detail = graph.entity(a, NEO.key, 1)
    assert {k: detail[k] for k in ("id", "name", "type", "description")} == {
        "id": NEO.key, "name": "Neo4j", "type": "TECHNOLOGY", "description": "graph database"}
    assert {(n["id"], n["relation"], n["direction"]) for n in detail["neighbours"]} == {
        (ALICE.key, "EXPERT_IN", "in"), (LG.key, "USES", "in")}
    assert len(detail["passages"]) == 1
    assert detail["passages"][0] == {"chunk_id": "d:0", "doc_id": "d", "title": "d",
                                     "section": "S", "excerpt": "text 0"}
    assert graph.entity(b, NEO.key)["id"] == NEO.key
    assert graph.entity("someone-else", NEO.key) is None


def test_empty_extraction_completes_but_invalid_output_does_not(graph, monkeypatch):
    """End to end on a real store: extraction module -> pipeline -> graph status in Neo4j (fake model client)."""
    import json
    from types import SimpleNamespace
    from backend.nim.client import ChatResult
    from graph.extraction import extract_document
    from pipeline.service import RagPipeline
    from retrieval.indexing import IndexingReport
    import pipeline.service as svc

    class Client:
        def __init__(self, *outputs):
            self.outputs = iter(outputs)

        def chat(self, messages, model=None, temperature=0.0, max_tokens=2048):
            return ChatResult(next(self.outputs), {"total_tokens": 1}, None, "stop", 0)

    o = f"o-{uuid.uuid4().hex}"
    _index(graph, o, "d", 2)
    empty = json.dumps({"entities": [], "relations": []})
    runs = iter([Client(empty, "No facts here."), Client(empty, empty)])
    pipe = RagPipeline(graph.s, SimpleNamespace(), graph=graph,
                       extractor=lambda chunks: extract_document(chunks, next(runs)))
    monkeypatch.setattr(svc, "index_document", lambda *a, **k: IndexingReport("d", "d.txt", 1, 0, 2, True, [], {}))
    first = pipe.index(o, b"x", "d.txt")
    assert graph.status(o, "d") == "failed" and any("1 of 2 passages" in w for w in first.warnings)
    pipe.index(o, b"x", "d.txt")                     # duplicate upload retries; both passages validly empty
    assert graph.status(o, "d") == "done" and graph.stats(o) == {"entities": 0, "relations": 0}


def test_failed_retry_keeps_facts_from_an_earlier_valid_extraction(graph, monkeypatch):
    import json
    from backend.nim.client import ChatResult
    from graph.extraction import extract_document
    from pipeline.service import RagPipeline
    from retrieval.indexing import IndexingReport
    from types import SimpleNamespace
    import pipeline.service as svc

    class Client:
        def __init__(self, *outputs):
            self.outputs = iter(outputs)

        def chat(self, messages, model=None, temperature=0.0, max_tokens=2048):
            return ChatResult(next(self.outputs), {"total_tokens": 1}, None, "stop", 0)

    o = f"o-{uuid.uuid4().hex}"
    _index(graph, o, "d", 2)
    alice = json.dumps({"entities": [{"name": "Alice Martin", "type": "PERSON"}], "relations": []})
    empty = json.dumps({"entities": [], "relations": []})
    runs = iter([Client(alice, "not json"), Client("not json", empty)])
    pipe = RagPipeline(graph.s, SimpleNamespace(), graph=graph,
                       extractor=lambda chunks: extract_document(chunks, next(runs)))
    monkeypatch.setattr(svc, "index_document", lambda *a, **k: IndexingReport("d", "d.txt", 1, 0, 2, True, [], {}))
    pipe.index(o, b"x", "d.txt")
    assert graph.status(o, "d") == "failed" and graph.stats(o)["entities"] == 1
    pipe.index(o, b"x", "d.txt")                     # d:0 now fails: its earlier facts must survive
    assert graph.status(o, "d") == "failed" and graph.stats(o)["entities"] == 1
