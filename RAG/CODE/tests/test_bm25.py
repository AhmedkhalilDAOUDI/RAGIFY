import json
import math

import pytest

from retrieval.bm25 import BM25Index
from retrieval.tokenize import tokenize


def test_analyzer_folds_accents_and_optional_stopwords():
    assert tokenize("Élève, CAFE! l'école 2026") == ["eleve", "cafe", "l", "ecole", "2026"]
    assert tokenize("The café et le cafe", True) == ["cafe", "cafe"]
    assert tokenize("The café et le cafe", {"the", "et"}) == ["cafe", "le", "cafe"]
    assert tokenize("café cafe", ["café"]) == []
    assert tokenize("running runs") == ["running", "runs"]


def test_hand_computed_bm25_and_term_contributions():
    index = BM25Index(k1=1.2, b=0.75)
    index.add_document("a", "cat cat dog")
    index.add_document("b", "dog")
    hits = index.search("cat dog", 2)
    # N=2, avgdl=2. For a: cat df=1, tf=2, dl=3; dog df=2, tf=1.
    # cat = ln(1+1.5/1.5) * 2*(2.2)/(2+1.2*(.25+.75*3/2))
    # dog = ln(1+.5/2.5) * 1*(2.2)/(1+1.2*(.25+.75*3/2))
    cat = math.log(2) * 4.4 / 3.65
    dog = math.log(1.2) * 2.2 / 2.65
    assert hits[0].id == "a"
    assert hits[0].term_contributions == pytest.approx({"cat": cat, "dog": dog}, abs=1e-9)
    assert hits[0].score == pytest.approx(cat + dog, abs=1e-9)
    assert hits[1].term_contributions == pytest.approx({"dog": math.log(1.2) * 2.2 / 1.75}, abs=1e-9)
    assert all(hit.score >= 0 for hit in hits)


def test_idf_stays_positive_when_term_appears_in_every_document():
    index = BM25Index()
    for id in ("a", "b", "c"):
        index.add_document(id, "common")
    assert all(hit.term_contributions["common"] > 0 for hit in index.search("common", 3))


def test_parameters_length_normalization_and_query_frequency():
    short = BM25Index(k1=1.2, b=0)
    long = BM25Index(k1=1.2, b=0.75)
    saturated = BM25Index(k1=2.0, b=0)
    for index in (short, long, saturated):
        index.add_document("a", "cat")
        index.add_document("b", "cat dog dog dog")
    assert short.search("cat", 2)[0].score == pytest.approx(short.search("cat", 2)[1].score)
    assert [hit.id for hit in long.search("cat", 2)] == ["a", "b"]
    assert saturated.search("dog", 2)[0].score > short.search("dog", 2)[0].score
    assert short.search("dog dog", 2)[0].score == pytest.approx(2 * short.search("dog", 2)[0].score)


def test_incremental_replacement_removal_matches_rebuild():
    incremental = BM25Index()
    incremental.add_document("a", "old old")
    incremental.add_document("b", "fresh café")
    incremental.add_document("a", "fresh")
    incremental.remove_document("b")
    incremental.add_document("c", "fresh fresh")
    rebuilt = BM25Index()
    rebuilt.add_document("a", "fresh")
    rebuilt.add_document("c", "fresh fresh")
    assert incremental.to_dict() == rebuilt.to_dict()
    assert incremental.search("old fresh", 10) == rebuilt.search("old fresh", 10)
    with pytest.raises(KeyError):
        incremental.remove_document("missing")


def test_filter_persistence_empty_and_determinism():
    index = BM25Index(stopwords=True)
    index.add_document("z", "the café")
    index.add_document("a", "the cafe")
    index.add_document("empty", "the")
    assert [hit.id for hit in index.search("cafe", 10)] == ["a", "z"]
    assert [hit.id for hit in index.search("cafe", 10, filter_ids={"z"})] == ["z"]
    assert index.search("the", 10) == []
    assert index.search("cafe", 0) == []
    restored = BM25Index.from_dict(json.loads(json.dumps(index.to_dict())))
    assert restored.to_dict() == index.to_dict()
    assert restored.search("cafe", 10) == index.search("cafe", 10)
    custom = BM25Index(stopwords=["café"])
    custom.add_document("a", "cafe tea")
    loaded = BM25Index.from_dict(json.loads(json.dumps(custom.to_dict())))
    assert loaded.search("café tea", 10) == custom.search("café tea", 10)
    with pytest.raises(ValueError):
        index.search("cafe", -1)
    with pytest.raises(ValueError):
        BM25Index(k1=0)
    with pytest.raises(ValueError):
        BM25Index(b=1.1)
