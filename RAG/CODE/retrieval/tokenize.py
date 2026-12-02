"""Deterministic English/French lexical analyzer for documents and queries."""

import re
import unicodedata
from collections.abc import Iterable

# Intentionally no stemming: it changes exact lexical matches and hides which
# surface terms contributed to an explainable BM25 score.
STOPWORDS = frozenset(
    "a an and are as at be by for from in is it of on or that the to was were with "
    "au aux avec ce ces dans de des du en est et il la le les mais ou par pour que qui sur un une"
    .split()
)
_TOKEN = re.compile(r"[^\W_]+", re.UNICODE)


def _fold(text: str) -> str:
    return "".join(
        char for char in unicodedata.normalize("NFKD", text.casefold())
        if not unicodedata.combining(char)
    )


def tokenize(text: str, stopwords: bool | Iterable[str] = False) -> list[str]:
    """Fold accents/case, split on non-alphanumerics, optionally omit stopwords."""
    terms = _TOKEN.findall(_fold(text))
    if stopwords is False:
        return terms
    omitted = STOPWORDS if stopwords is True else {
        term for word in stopwords for term in _TOKEN.findall(_fold(word))
    }
    return [term for term in terms if term not in omitted]
