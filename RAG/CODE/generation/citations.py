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
    cited: bool  # the sentence carries its own valid citation marker
    covered: bool = False  # counted as cited in coverage (see _covered)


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


LIST_ITEM = re.compile(r"^[ \t]*(?:[-*+]|\d{1,3}[.)])[ \t]+\S")
TABLE_ROW = re.compile(r"^[ \t]*\|")
TABLE_RULE = re.compile(r"^[ \t]*\|?[ \t]*:?-{3,}:?[ \t]*(?:\|[ \t]*:?-{3,}:?[ \t]*)*\|?[ \t]*$")
HEADING = re.compile(r"^[ \t]{0,3}#{1,6}(?:[ \t]|$)")
BOLD_LABEL = re.compile(r"^[ \t]*(\*\*|__)[^*_\n]+\1[ \t]*:?[ \t]*$")
CLOSERS = "\"'”’)"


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
            # an ellipsis ends a sentence only at its last dot, and not when the sentence carries on in lower case
            if text[pos + 1:pos + 2] == ".":
                continue
            if text[max(0, pos - 2):pos] == ".." and re.match(r"\s*[a-z]", text[pos + 1:]):
                continue
            prefix = text[start:pos + 1].lower()
            if any(prefix.endswith(abbreviation) for abbreviation in abbreviations):
                continue
        end = pos + 1
        while end < len(text) and text[end] in CLOSERS:  # 'checked." Next' ends after the closing quote
            end += 1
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


def _label(line: str) -> bool:
    """A heading, a bold label or a short list intro ('Checks:') states no claim of its own."""
    value = line.strip()
    return bool(HEADING.match(line) or BOLD_LABEL.match(line) or (
        value.endswith(":") and not re.search(r"[.!?]", value) and not MARKER.search(value)))


def _blocks(text: str) -> list[tuple[int, int, bool]]:
    """Split an answer into paragraphs as (start, end, atomic) spans that cover it in order.

    A blank line, a list item, a table row and a fenced block each start a new paragraph, so items of a list
    written without full stops are counted one by one. A table row or a fenced block is one unit (atomic); prose
    is split into sentences. Headings, bold labels and list intros join the paragraph that follows them, and
    table header and rule rows join the first data row (or are left out at the very end), so they never count as
    uncited claims."""
    blocks: list[tuple[int, int, bool]] = []
    start = label_start = None
    atomic = False
    fence_char, fence_width = "", 0

    def close(end: int) -> None:
        nonlocal start
        if start is not None:
            blocks.append((start, end, atomic))
        start = None

    def open_at(offset: int, is_atomic: bool) -> None:
        nonlocal start, atomic, label_start
        start, atomic = (label_start if label_start is not None else offset), is_atomic
        label_start = None

    lines = text.splitlines(keepends=True)
    offset = 0
    for index, line in enumerate(lines):
        end = offset + len(line)
        fence = FENCE.match(line)
        if fence_char:
            if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_width:
                fence_char, fence_width = "", 0
                close(end)
        elif fence:
            close(offset)
            fence_char, fence_width = fence.group(1)[0], len(fence.group(1))
            open_at(offset, True)
        elif not line.strip():
            close(offset)
        elif TABLE_ROW.match(line):
            close(offset)
            following = lines[index + 1] if index + 1 < len(lines) else ""
            if TABLE_RULE.match(line) or TABLE_RULE.match(following):
                label_start = offset if label_start is None else label_start
            else:
                open_at(offset, True)
                close(end)
        elif _label(line):
            close(offset)
            label_start = offset if label_start is None else label_start
        elif LIST_ITEM.match(line):
            close(offset)
            open_at(offset, False)
        elif start is None or atomic:
            close(offset)
            open_at(offset, False)
        offset = end
    close(len(text))
    if label_start is not None and not blocks:  # an answer that is only a heading still counts once
        blocks.append((label_start, len(text), False))
    return blocks  # trailing labels with nothing after them state nothing and are left out


def _covered(cited: list[bool]) -> list[bool]:
    """Coverage rule: a citation covers the uncited sentences before it in the same paragraph, back to the previous
    citation, as a citation closing a run of sentences does in academic writing. So 'A. B. C [1].' is fully
    covered, while 'A [1]. B.' leaves B uncovered. List items, table rows and code blocks are paragraphs of their
    own, so a citation never reaches across them."""
    covered, later = [], False
    for value in reversed(cited):
        later = later or value
        covered.append(later)
    return covered[::-1]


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
    sentences = []
    for block_start, block_end, block_atomic in (_blocks(cleaned) if not structured else [(0, len(cleaned), False)]):
        block = cleaned[block_start:block_end]
        units = [block.strip()] if block_atomic else _sentences(block)
        spans, cursor = [], 0
        for part in units:
            if not part:
                continue
            start = block.find(part, cursor)
            cursor = start + len(part)
            spans.append((part, any(block_start + start <= mark < block_start + cursor for mark in marks)))
        for (part, cited), covered in zip(spans, _covered([cited for _, cited in spans])):
            sentences.append(SentenceCitation(part, cited, covered))
    coverage = sum(sentence.covered for sentence in sentences) / len(sentences) if sentences else 0.0
    return CitationResult(cleaned, chunk_ids, invalid, sentences, coverage)
