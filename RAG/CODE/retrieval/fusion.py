"""Deterministic rank and score fusion baselines."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class FusedHit:
    id: str
    score: float
    ranks: dict[int, int]


def _weights(count: int, weights: list[float] | None) -> list[float]:
    values = [1.0] * count if weights is None else list(weights)
    if len(values) != count or any(not math.isfinite(value) or value < 0 for value in values):
        raise ValueError("weights must contain one finite non-negative value per ranking")
    return values


def rrf(
    rankings: list[list[str]], k: int = 60, weights: list[float] | None = None
) -> list[FusedHit]:
    """Sum weight/(k + 1-based rank) over lists, as in Cormack et al. (2009)."""
    if k <= 0:
        raise ValueError("k must be positive")
    values = _weights(len(rankings), weights)
    scores: dict[str, float] = {}
    ranks: dict[str, dict[int, int]] = {}
    for source, ranking in enumerate(rankings):
        for rank, id in enumerate(ranking, 1):
            if id in ranks and source in ranks[id]:
                raise ValueError("duplicate id within a ranking")
            ranks.setdefault(id, {})[source] = rank
            scores[id] = scores.get(id, 0.0) + values[source] / (k + rank)
    return sorted(
        (FusedHit(id, scores[id], seen) for id, seen in ranks.items()),
        key=lambda hit: (-hit.score, hit.id),
    )


def min_max(
    rankings: list[list[tuple[str, float]]], weights: list[float] | None = None
) -> list[FusedHit]:
    """Fuse scored lists after per-list min-max normalization; absent ids score zero.

    A constant-valued list gives every present id 1, preserving its membership.
    """
    values = _weights(len(rankings), weights)
    scores: dict[str, float] = {}
    ranks: dict[str, dict[int, int]] = {}
    for source, ranking in enumerate(rankings):
        if not ranking:
            continue
        low = min(score for _, score in ranking)
        high = max(score for _, score in ranking)
        if not all(math.isfinite(score) for _, score in ranking):
            raise ValueError("scores must be finite")
        for rank, (id, score) in enumerate(ranking, 1):
            if id in ranks and source in ranks[id]:
                raise ValueError("duplicate id within a ranking")
            ranks.setdefault(id, {})[source] = rank
            normalized = (score - low) / (high - low) if high > low else 1.0
            scores[id] = scores.get(id, 0.0) + values[source] * normalized
    return sorted(
        (FusedHit(id, scores[id], seen) for id, seen in ranks.items()),
        key=lambda hit: (-hit.score, hit.id),
    )
