import pytest

from retrieval.fusion import min_max, rrf


def test_rrf_hand_computed_missing_ids_and_ranks():
    hits = rrf([["a", "b"], ["b", "c"]], k=60)
    # a=1/61, b=1/62+1/61, c=1/62.
    assert [hit.id for hit in hits] == ["b", "a", "c"]
    assert hits[0].score == pytest.approx(1 / 62 + 1 / 61, abs=1e-9)
    assert hits[0].ranks == {0: 2, 1: 1}
    assert hits[1].ranks == {0: 1}
    assert hits[2].ranks == {1: 2}


def test_rrf_weights_and_deterministic_ties():
    assert [hit.id for hit in rrf([["z"], ["a"]])] == ["a", "z"]
    hits = rrf([["z"], ["a"]], weights=[2, 1])
    assert [hit.id for hit in hits] == ["z", "a"]
    assert hits[0].score == pytest.approx(2 / 61)
    assert rrf([]) == []
    with pytest.raises(ValueError):
        rrf([["a"]], k=0)
    with pytest.raises(ValueError):
        rrf([["a", "a"]])
    with pytest.raises(ValueError):
        rrf([["a"]], weights=[1, 2])


def test_min_max_baseline_weights_missing_ids_and_constant_list():
    hits = min_max([[('a', 2), ('b', 1)], [('b', 10), ('c', 5)]])
    assert [hit.id for hit in hits] == ["a", "b", "c"]
    assert [hit.score for hit in hits] == [1, 1, 0]
    assert hits[1].ranks == {0: 2, 1: 1}
    weighted = min_max([[('a', 2), ('b', 1)], [('b', 10), ('c', 5)]], weights=[1, 2])
    assert [hit.id for hit in weighted] == ["b", "a", "c"]
    assert min_max([[('x', 4), ('y', 4)]])[0].score == 1
    with pytest.raises(ValueError):
        min_max([[('x', float('nan'))]])
    with pytest.raises(ValueError):
        min_max([[('x', 1), ('x', 2)]])
