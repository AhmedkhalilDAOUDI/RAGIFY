"""Integration tests against a running Neo4j (skipped when unavailable). Uses Test* labels, cleans up."""
import os
import uuid

import pytest

from ingestion.models import Page, ParsedDocument
from preprocessing.strategies import DocChunk

neo4j = pytest.importorskip("neo4j")
from retrieval.store import IndexModelMismatch, Neo4jStore  # noqa: E402

DIM = 8


def _store(model="test-model", dim=DIM):
    pw = os.environ.get("NEO4J_PASSWORD")
    if not pw:
        pytest.skip("NEO4J_PASSWORD not set")
    s = Neo4jStore(os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
                   pw, model, dim, prefix="Test")
    try:
        s.driver.verify_connectivity()
    except Exception:
        s.close()
        pytest.skip("Neo4j not reachable")
    return s


@pytest.fixture
def store():
    s = _store()
    s.ensure_schema()
    yield s
    s._run("MATCH (n) WHERE n:TestDocument OR n:TestChunk DETACH DELETE n")
    s.close()


def _doc(doc_id, text="alpha beta"):
    return ParsedDocument(doc_id, f"{doc_id}.txt", "text/plain", doc_id, len(text), doc_id, [Page(1, text, "text", [])], [])


def _chunks(doc_id, n):
    return [DocChunk(f"{doc_id}:{i}", doc_id, f"text {i}", 1, ("S",), i, i + 1, "fixed", 10, 0) for i in range(n)]


def _vec(i):
    v = [0.0] * DIM
    v[i % DIM] = 1.0
    return v


def test_owner_isolation_in_vector_search(store):
    a, b = f"alice-{uuid.uuid4().hex}", f"bob-{uuid.uuid4().hex}"
    store.upsert_document(a, _doc("d1"), _chunks("d1", 2), [_vec(0), _vec(1)])
    store.upsert_document(b, _doc("d2"), _chunks("d2", 1), [_vec(0)])
    hits = store.dense_search(a, _vec(0), 5)
    assert [h.doc_id for h in hits] == ["d1", "d1"]
    assert hits[0].chunk_id == "d1:0" and hits[0].score == pytest.approx(1.0)
    assert [h.doc_id for h in store.dense_search(b, _vec(0), 5)] == ["d2"]
    assert store.list_documents(b)[0]["doc_id"] == "d2" and len(store.list_documents(a)) == 1


def test_reupsert_replaces_chunks_and_delete_removes_everything(store):
    o = f"o-{uuid.uuid4().hex}"
    store.upsert_document(o, _doc("d1"), _chunks("d1", 3), [_vec(i) for i in range(3)])
    store.upsert_document(o, _doc("d1"), _chunks("d1", 1), [_vec(0)])
    assert len(store.chunk_texts(o)) == 1
    assert store.find_document(o, "d1")["doc_id"] == "d1"
    assert store.delete_document(o, "d1") is True
    assert store.chunk_texts(o) == [] and store.list_documents(o) == []
    assert store.delete_document(o, "d1") is False


def test_same_document_for_two_owners_is_independent(store):
    a, b = f"a-{uuid.uuid4().hex}", f"b-{uuid.uuid4().hex}"
    for o in (a, b):
        store.upsert_document(o, _doc("same"), _chunks("same", 1), [_vec(2)])
    store.delete_document(a, "same")
    assert store.list_documents(a) == [] and len(store.list_documents(b)) == 1


def test_dimension_and_model_mismatch_rejected(store):
    with pytest.raises(IndexModelMismatch):
        store.upsert_document("o", _doc("d"), _chunks("d", 1), [[1.0, 0.0]])
    with pytest.raises(IndexModelMismatch):
        store.dense_search("o", [1.0], 3)
    other = _store(model="another-model")
    try:
        with pytest.raises(IndexModelMismatch):
            other.ensure_schema()
    finally:
        other.close()
