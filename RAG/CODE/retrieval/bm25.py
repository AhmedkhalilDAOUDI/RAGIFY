"""Incremental Okapi BM25 index with inspectable score components."""

from collections import Counter, defaultdict
from dataclasses import dataclass
import math

from retrieval.tokenize import tokenize


@dataclass(frozen=True)
class ScoredHit:
    id: str
    score: float
    term_contributions: dict[str, float]


class BM25Index:
    """Robertson-Zaragoza BM25, using non-negative log(1 + odds) IDF."""

    def __init__(
        self, k1: float = 1.2, b: float = 0.75, stopwords: bool | list[str] = False
    ):
        if not math.isfinite(k1) or k1 <= 0 or not math.isfinite(b) or not 0 <= b <= 1:
            raise ValueError("require finite k1 > 0 and 0 <= b <= 1")
        self.k1, self.b = k1, b
        self.stopwords = stopwords.copy() if isinstance(stopwords, list) else stopwords
        self._documents: dict[str, list[str]] = {}
        self._postings: dict[str, dict[str, int]] = defaultdict(dict)
        self._total_length = 0

    def add_document(self, id: str, text: str) -> None:
        """Insert or replace one document by id."""
        if not isinstance(id, str) or not isinstance(text, str):
            raise TypeError("document id and text must be strings")
        if id in self._documents:
            self.remove_document(id)
        self._add_tokens(id, tokenize(text, self.stopwords))

    def _add_tokens(self, id: str, tokens: list[str]) -> None:
        self._documents[id] = tokens
        self._total_length += len(tokens)
        for term, frequency in Counter(tokens).items():
            self._postings[term][id] = frequency

    def __contains__(self, id: object) -> bool:
        return id in self._documents

    def remove_document(self, id: str) -> None:
        """Remove an indexed document; raise KeyError if absent."""
        tokens = self._documents.pop(id)
        self._total_length -= len(tokens)
        for term in set(tokens):
            del self._postings[term][id]
            if not self._postings[term]:
                del self._postings[term]

    def search(
        self, query: str, top_k: int, filter_ids: set[str] | None = None
    ) -> list[ScoredHit]:
        """Return matching documents, ordered by score then id."""
        if top_k < 0:
            raise ValueError("top_k must be non-negative")
        n = len(self._documents)
        if not n or not top_k:
            return []
        allowed = None if filter_ids is None else set(filter_ids)
        avgdl = self._total_length / n
        contributions: dict[str, dict[str, float]] = defaultdict(dict)
        for term, query_frequency in Counter(tokenize(query, self.stopwords)).items():
            postings = self._postings.get(term)
            if not postings:
                continue
            df = len(postings)
            idf = math.log1p((n - df + 0.5) / (df + 0.5))
            for id, frequency in postings.items():
                if allowed is not None and id not in allowed:
                    continue
                length = len(self._documents[id])
                denominator = frequency + self.k1 * (1 - self.b + self.b * length / avgdl)
                contributions[id][term] = query_frequency * idf * frequency * (self.k1 + 1) / denominator
        hits = [ScoredHit(id, sum(parts.values()), parts) for id, parts in contributions.items()]
        return sorted(hits, key=lambda hit: (-hit.score, hit.id))[:top_k]

    def to_dict(self) -> dict:
        """Return JSON-safe index state, including analyzer configuration."""
        return {
            "k1": self.k1,
            "b": self.b,
            "stopwords": self.stopwords.copy() if isinstance(self.stopwords, list) else self.stopwords,
            "documents": {id: tokens.copy() for id, tokens in self._documents.items()},
        }

    @classmethod
    def from_dict(cls, data: dict) -> "BM25Index":
        """Restore an index and recompute postings and corpus statistics."""
        index = cls(data["k1"], data["b"], data["stopwords"])
        for id, tokens in data["documents"].items():
            if not isinstance(id, str) or not isinstance(tokens, list) or not all(
                isinstance(token, str) for token in tokens
            ):
                raise ValueError("documents must map string ids to token lists")
            index._add_tokens(id, tokens.copy())
        return index
