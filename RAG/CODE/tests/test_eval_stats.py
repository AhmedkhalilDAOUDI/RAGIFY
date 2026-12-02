import pytest

from evaluation.stats import (bootstrap_ci, holm_bonferroni, mean, paired_bootstrap_diff,
                              paired_effect_size, paired_randomization_test)


def test_mean_and_bootstrap():
    assert mean([1, None, 3]) == (2, 2)
    assert mean([None]) == (None, 0)
    assert bootstrap_ci([None], seed=4) == (None, None)
    assert bootstrap_ci([2, 2], seed=4) == (2, 2)
    assert bootstrap_ci([1, 2, 3], n_resamples=100, seed=4) == bootstrap_ci([1, 2, 3], n_resamples=100, seed=4)
    with pytest.raises(ValueError):
        bootstrap_ci([1], n_resamples=0)


def test_paired_statistics_and_seed():
    assert paired_bootstrap_diff([3, None, 6], [1, 7, 2], seed=1) == (2, 4)
    assert paired_bootstrap_diff([None], [1]) == (None, None)
    assert paired_randomization_test([1] * 20, [0] * 20, n=10000, seed=8) < 0.01
    assert paired_randomization_test([1, 1], [1, 1], n=100, seed=8) == 1
    assert paired_randomization_test([1, 3], [2, 2], n=100, seed=8) == paired_randomization_test([1, 3], [2, 2], n=100, seed=8)
    assert paired_randomization_test([None], [2]) is None
    assert paired_effect_size([2, 4, 6], [1, 1, 1]) == pytest.approx(3 / 2)
    assert paired_effect_size([2, 2], [1, 1]) is None
    with pytest.raises(ValueError):
        paired_effect_size([1], [1, 2])


def test_holm_known_example():
    assert holm_bonferroni({"a": .01, "b": .04, "c": .03}) == {"a": .03, "c": .06, "b": .06}
    with pytest.raises(ValueError):
        holm_bonferroni({"a": 1.1})
