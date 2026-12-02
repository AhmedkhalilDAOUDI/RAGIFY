"""Split source text into offset-preserving chunks."""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Chunk:
    text: str
    index: int
    start: int
    end: int
    source: str | None = None


_BREAKS = (
    re.compile(r"(?:\r?\n[^\S\r\n]*){2,}"),
    re.compile(r"(?<=[.!?])\s+"),
    re.compile(r"\s+"),
)
_WORD_START = re.compile(r"(?<!\S)\S")


def chunk_text(
    text: str, max_chars: int = 1200, overlap: int = 150, source: str | None = None
) -> list[Chunk]:
    """Return ordered chunks whose offsets refer to the unmodified input."""
    if max_chars <= 0 or overlap < 0 or overlap >= max_chars:
        raise ValueError("require max_chars > 0 and 0 <= overlap < max_chars")
    if not text.strip():
        return []

    chunks: list[Chunk] = []
    covered = 0
    while covered < len(text):
        start = covered
        if overlap:
            starts = list(_WORD_START.finditer(text, max(0, covered - overlap), covered))
            if starts:
                start = starts[0].start()

        for candidate in (start, covered) if start != covered else (covered,):
            limit = min(candidate + max_chars, len(text))
            if limit == len(text):
                start, end = candidate, limit
                break
            end = None
            for pattern in _BREAKS:
                for match in pattern.finditer(text, candidate, limit):
                    if match.end() > covered:
                        end = match.end()
                if end is not None:
                    break
            if end is not None:
                start = candidate
                break
        else:
            start, end = covered, min(covered + max_chars, len(text))

        chunks.append(Chunk(text[start:end], len(chunks), start, end, source))
        covered = end
    return chunks
