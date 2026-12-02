"""Citation validation and sentence-level coverage for generated answers."""

from dataclasses import dataclass
import re


MARKER = re.compile(r"\[\s*\d+(?:\s*(?:,|-)\s*\d+)*\s*\]")


@dataclass(frozen=True)
class SentenceCitation:
    text: str
    cited: bool


@dataclass(frozen=True)
class CitationResult:
    text: str
    chunk_ids: list[str]
    invalid_numbers: list[int]
    sentences: list[SentenceCitation]
    coverage: float


def _numbers(marker: str, available: set[int]) -> tuple[list[int], list[int]]:
    body = marker[1:-1]
    if "-" in body:
        first, last = (int(part.strip()) for part in body.split("-"))
        if last < first:
            return [], [first, last]
        if not available:
            return [], list(dict.fromkeys((first, last)))
        valid = sorted(number for number in available if first <= number <= last)
        # Record invalid span boundaries without expanding an attacker-sized range.
        invalid = []
        if first < min(available):
            invalid.extend((first, min(last, min(available) - 1)))
        if last > max(available):
            invalid.extend((max(first, max(available) + 1), last))
        return valid, list(dict.fromkeys(invalid))
    numbers = [int(part.strip()) for part in body.split(",")]
    return [number for number in numbers if number in available], [number for number in numbers if number not in available]


def _sentences(text: str) -> list[str]:
    abbreviations = {"e.g.", "i.e.", "etc.", "dr.", "fig."}
    parts = []
    start = 0
    for match in re.finditer(r"[.!?]", text):
        pos = match.start()
        if text[pos] == ".":
            if pos and pos + 1 < len(text) and text[pos - 1].isdigit() and text[pos + 1].isdigit():
                continue
            prefix = text[start:pos + 1].lower()
            if any(prefix.endswith(abbreviation) for abbreviation in abbreviations):
                continue
        end = pos + 1
        marker_tail = re.match(r"(?:\s*\[\d+(?:, \d+)*\])*", text[end:])
        if marker_tail:
            end += len(marker_tail.group())
        if end < len(text) and not text[end].isspace():
            continue
        part = text[start:end].strip()
        if part:
            parts.append(part)
        start = end
    tail = text[start:].strip()
    if tail:
        parts.append(tail)
    return parts


def parse_citations(text: str, sources: list) -> CitationResult:
    by_number = {source.number: source.candidate.chunk_id for source in sources}
    chunk_ids: list[str] = []
    invalid: list[int] = []

    def replace(match: re.Match) -> str:
        valid, invalid_numbers = _numbers(match.group(), set(by_number))
        for number in valid:
            if by_number[number] not in chunk_ids:
                chunk_ids.append(by_number[number])
        for number in invalid_numbers:
            if number not in invalid:
                invalid.append(number)
        return "[" + ", ".join(map(str, valid)) + "]" if valid else ""

    cleaned = MARKER.sub(replace, text)
    cleaned = re.sub(r" +(?=[.,!?])", "", cleaned).strip()
    parts = _sentences(cleaned)
    sentences = [SentenceCitation(part.strip(), bool(MARKER.search(part))) for part in parts if part.strip()]
    coverage = sum(sentence.cited for sentence in sentences) / len(sentences) if sentences else 0.0
    return CitationResult(cleaned, chunk_ids, invalid, sentences, coverage)
