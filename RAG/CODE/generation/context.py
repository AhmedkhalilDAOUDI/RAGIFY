"""Rank-preserving context selection with an auditable drop record."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import re
from typing import Callable, Iterable

from .prompts import source_block


@dataclass(frozen=True)
class Candidate:
    chunk_id: str
    doc_id: str
    title: str
    page: int | None
    section_path: str
    text: str
    scores: dict


@dataclass(frozen=True)
class Source:
    number: int
    candidate: Candidate


@dataclass(frozen=True)
class Dropped:
    chunk_id: str
    reason: str


@dataclass(frozen=True)
class ContextResult:
    sources: list[Source]
    dropped: list[Dropped]
    tokens: int


def approx_tokens(text: str) -> int:
    return max(1, (len(text) + 3) // 4)


def _words(text: str) -> Counter[str]:
    return Counter(re.findall(r"\w+", text.casefold()))


def build_context(
    candidates: Iterable[Candidate | tuple], token_budget: int,
    length_fn: Callable[[str], int] = approx_tokens,
) -> ContextResult:
    if token_budget < 0:
        raise ValueError("token_budget must be nonnegative")
    sources: list[Source] = []
    dropped: list[Dropped] = []
    seen_hashes: set[str] = set()
    seen_words: list[Counter[str]] = []
    used = 0
    for raw in candidates:
        candidate = raw if isinstance(raw, Candidate) else Candidate(*raw)
        words = _words(candidate.text)
        if not words:
            dropped.append(Dropped(candidate.chunk_id, "empty"))
            continue
        normalized = " ".join(re.findall(r"\w+", candidate.text.casefold()))
        digest = sha256(normalized.encode()).hexdigest()
        if digest in seen_hashes or any(
            sum((words & previous).values()) / min(sum(words.values()), sum(previous.values())) > 0.9
            for previous in seen_words
        ):
            dropped.append(Dropped(candidate.chunk_id, "duplicate"))
            continue
        source = Source(len(sources) + 1, candidate)
        cost = length_fn(source_block(source.number, candidate))
        if cost < 0:
            raise ValueError("length_fn must return a nonnegative length")
        if used + cost > token_budget:
            dropped.append(Dropped(candidate.chunk_id, "budget"))
            continue
        sources.append(source)
        used += cost
        seen_hashes.add(digest)
        seen_words.append(words)
    return ContextResult(sources, dropped, used)
