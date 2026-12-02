"""Deterministic text cleanup that preserves paragraph boundaries."""

import re
import unicodedata


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))
    text = "".join(c for c in text if c in "\n\t" or not unicodedata.category(c).startswith("C"))
    text = re.sub(r"(?<=\w)-\n(?=\w)", "", text)
    text = re.sub(r"[ ]{2,}", " ", text)
    return text


def remove_repeated_headers_footers(pages: list[str]) -> list[str]:
    """Remove identical first/last nonblank lines on more than half of pages."""
    if len(pages) < 2:
        return pages.copy()
    counts: dict[str, int] = {}
    edges: list[tuple[str | None, str | None]] = []
    for page in pages:
        lines = [line.strip() for line in page.splitlines() if line.strip()]
        pair = (lines[0], lines[-1]) if len(lines) > 1 else (None, None)
        edges.append(pair)
        for line in set(pair) - {None}:
            counts[line] = counts.get(line, 0) + 1
    repeated = {line for line, count in counts.items() if count > len(pages) / 2}
    result = []
    for page, pair in zip(pages, edges):
        lines = page.split("\n")
        indices = [i for i, line in enumerate(lines) if line.strip()]
        drop = {indices[0] for edge in pair if edge in repeated and edge == lines[indices[0]].strip()} if indices else set()
        if indices and pair[1] in repeated:
            drop.add(indices[-1])
        result.append("\n".join(line for i, line in enumerate(lines) if i not in drop))
    return result
