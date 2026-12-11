"""Citation validation and sentence-level coverage for generated answers."""

from dataclasses import dataclass
import json
import re


MARKER = re.compile(r"\[\s*\d+(?:\s*(?:,|-)\s*\d+)*\s*\]")
ALIAS = re.compile(r"\[\s*n\s*=?\s*\d+(?:\s*[,;]\s*n\s*=?\s*\d+)*\s*\]", re.I)
ALIAS_NUMBER = re.compile(r"n\s*=?\s*(\d+)", re.I)
BACKTICKS = re.compile(r"`+")
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})")
# a Markdown reference definition, '[label]: destination "optional title"', is markup, not a citation
REFERENCE_DEFINITION = re.compile(r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*\S+(?:[ \t]+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^)\n]*\)))?[ \t]*\r?\n?$")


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


def _cited_prose(line: str) -> bool:
    """'Label: some words [1].' is a cited sentence, not a YAML field whose whole value is a list."""
    value = re.sub(r"(?:^|\s)#.*$", "", line.split(":", 1)[1]).strip()  # a YAML comment is not prose
    if re.fullmatch(r'"[^"]*"|\'[^\']*\'', value):  # nor is a quoted scalar
        return False
    return bool(MARKER.search(value) or ALIAS.search(value)) and bool(
        re.search(r"\w", ALIAS.sub("", MARKER.sub("", value))))


def _structured(text: str) -> bool:
    value = text.lstrip()
    if value.startswith(("{", "[")):
        try:
            if isinstance(json.loads(value), (dict, list)):
                return True
        except (ValueError, TypeError):
            pass
    lines = [line.strip() for line in value.splitlines() if line.strip()]
    return value.startswith("---\n") or (len(lines) >= 2 and
        all(re.match(r"^(?:-\s*)?[A-Za-z_][\w-]*:\s", line) for line in lines) and
        not any(_cited_prose(line) for line in lines)) or (
        len(lines) == 1 and bool(re.fullmatch(r"[A-Za-z_][\w-]*:\s*\[[^\]]+\]", lines[0])))


def _segments(text: str):
    """Yield prose and protected code/structured spans without changing their bytes."""
    if _structured(text):
        yield text, False
        return
    fence_char, fence_width = "", 0
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if marker:
            token = marker.group(1)
            if not fence_char:
                fence_char, fence_width = token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_width:
                fence_char, fence_width = "", 0
            yield line, False
            continue
        if fence_char or REFERENCE_DEFINITION.match(line):
            yield line, False
            continue
        marks = list(BACKTICKS.finditer(line))
        cursor = index = 0
        while index < len(marks):
            opening = marks[index]
            if opening.start() > cursor:
                yield line[cursor:opening.start()], True
            closing = next((j for j in range(index + 1, len(marks))
                            if len(marks[j].group()) == len(opening.group())), None)
            if closing is None:
                yield line[opening.start():], False
                cursor = len(line)
                break
            yield line[opening.start():marks[closing].end()], False
            cursor = marks[closing].end()
            index = closing + 1
        if cursor < len(line):
            yield line[cursor:], True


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
            # "1." opening a numbered list item is a marker, not a sentence
            if re.fullmatch(r"\s*\d{1,3}", text[text.rfind("\n", 0, pos) + 1:pos]):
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

    def alias(match: re.Match, part: str, earlier: str) -> str:
        before = (earlier + part[:match.start()]).rstrip()
        if not before or not (before[-1].isalnum() or before[-1] in ".,;:!?)]}`") or \
           part[match.end():].startswith("("):
            return match.group()
        numbers = [int(value) for value in ALIAS_NUMBER.findall(match.group())]
        bad = [number for number in numbers if number not in by_number]
        if bad:
            invalid.extend(number for number in bad if number not in invalid)
            return ""
        return "".join(f"[{number}]" for number in numbers)

    def replace(match: re.Match) -> str:
        valid, invalid_numbers = _numbers(match.group(), set(by_number))
        for number in valid:
            if by_number[number] not in chunk_ids:
                chunk_ids.append(by_number[number])
        for number in invalid_numbers:
            if number not in invalid:
                invalid.append(number)
        return "[" + ", ".join(map(str, valid)) + "]" if valid else ""

    parts = []
    structured = _structured(text)
    for part, prose in _segments(text):
        if prose:
            earlier = "".join(parts)
            part = ALIAS.sub(lambda match: alias(match, part, earlier), part)
            part = MARKER.sub(replace, part)
        parts.append(part)
    cleaned = "".join(parts)
    cleaned = re.sub(r" +(?=[.,!?])", "", cleaned).strip()
    # coverage follows the same protection decision as citation binding, made once on the whole answer so a
    # sentence inside a fence or other protected span is never re-read as prose
    marks, offset = [], 0
    for span, prose in _segments(cleaned):
        if prose and not structured:
            marks.extend(offset + match.start() for match in MARKER.finditer(span))
        offset += len(span)
    sentences, cursor = [], 0
    for part in _sentences(cleaned):
        start = cleaned.find(part, cursor)
        end = start + len(part)
        cursor = end
        sentences.append(SentenceCitation(part, any(start <= mark < end for mark in marks)))
    coverage = sum(sentence.cited for sentence in sentences) / len(sentences) if sentences else 0.0
    return CitationResult(cleaned, chunk_ids, invalid, sentences, coverage)
