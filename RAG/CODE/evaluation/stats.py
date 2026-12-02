"""Seeded, dependency-free summary and paired comparison statistics."""

from math import sqrt
from random import Random


def mean(values):
    """Return (arithmetic mean, defined sample count), skipping None; empty -> (None, 0)."""
    defined = [value for value in values if value is not None]
    return (sum(defined) / len(defined), len(defined)) if defined else (None, 0)


def _validate(n, alpha):
    if not isinstance(n, int) or isinstance(n, bool) or n < 1 or not 0 < alpha < 1:
        raise ValueError("n_resamples must be positive and alpha must be between 0 and 1")


def _percentile(sorted_values, probability):
    position = (len(sorted_values) - 1) * probability
    lower = int(position)
    fraction = position - lower
    return sorted_values[lower] * (1 - fraction) + sorted_values[min(lower + 1, len(sorted_values) - 1)] * fraction


def bootstrap_ci(values, n_resamples=10000, alpha=0.05, seed=None):
    """Percentile bootstrap CI for the mean of defined values; empty -> (None, None)."""
    _validate(n_resamples, alpha)
    defined = [v for v in values if v is not None]
    if not defined:
        return None, None
    rng = Random(seed)
    estimates = sorted(sum(rng.choices(defined, k=len(defined))) / len(defined) for _ in range(n_resamples))
    return _percentile(estimates, alpha / 2), _percentile(estimates, 1 - alpha / 2)


def _differences(a, b):
    a, b = list(a), list(b)
    if len(a) != len(b):
        raise ValueError("paired samples must have equal length")
    return [x - y for x, y in zip(a, b) if x is not None and y is not None]


def paired_bootstrap_diff(a, b, n_resamples=10000, alpha=0.05, seed=None):
    """Percentile bootstrap CI for mean(a-b), resampling complete pairs only; no pairs -> (None, None)."""
    return bootstrap_ci(_differences(a, b), n_resamples, alpha, seed)


def paired_randomization_test(a, b, n=10000, seed=None):
    """Two-sided paired sign-flip Monte Carlo p for mean(a-b), with +1 correction; no pairs -> None."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be positive")
    differences = _differences(a, b)
    if not differences:
        return None
    observed = abs(sum(differences))
    rng = Random(seed)
    extreme = sum(abs(sum(value if rng.getrandbits(1) else -value for value in differences)) >= observed - 1e-12 for _ in range(n))
    return (extreme + 1) / (n + 1)


def holm_bonferroni(pvalues):
    """Return family-wise Holm adjusted p-values, monotone in ascending raw p order."""
    if any(not 0 <= p <= 1 for p in pvalues.values()):
        raise ValueError("p-values must be between 0 and 1")
    ordered = sorted(pvalues, key=pvalues.get)
    result = {}
    prior = 0.0
    for index, key in enumerate(ordered):
        prior = min(1.0, max(prior, (len(ordered) - index) * pvalues[key]))
        result[key] = prior
    return result


def paired_effect_size(a, b):
    """Cohen-style dz = mean(a-b) / sample SD(a-b); fewer than two pairs or zero SD -> None."""
    differences = _differences(a, b)
    if len(differences) < 2:
        return None
    average = sum(differences) / len(differences)
    sd = sqrt(sum((value - average) ** 2 for value in differences) / (len(differences) - 1))
    return average / sd if sd else None
