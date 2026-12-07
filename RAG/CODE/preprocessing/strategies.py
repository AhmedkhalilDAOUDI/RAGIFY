"""Page-local chunking strategies for reproducible retrieval experiments.

``length_fn`` counts sizing units; ``len`` counts characters and
``whitespace_token_length`` gives a cheap token estimate. NIM model tokenizers
differ, so estimated token counts must not be treated as NIM token limits.
"""

from dataclasses import dataclass
import re
from typing import Callable

from ingestion.models import ParsedDocument
from preprocessing.chunking import chunk_text


@dataclass(frozen=True)
class DocChunk:
    chunk_id: str
    doc_id: str
    text: str
    page: int | None
    section_path: tuple[str, ...]
    start: int
    end: int
    strategy: str
    size: int
    overlap: int


def whitespace_token_length(text: str) -> int:
    """Estimate tokens as whitespace-separated words; NIM tokenizers differ."""
    return len(text.split())


_BREAKS = (
    re.compile(r"(?:\r?\n[^\S\r\n]*){2,}"),
    re.compile(r"(?<=[.!?])\s+"),
    re.compile(r"\s+"),
)
_PDF_NUMBERED_LINE = re.compile(r"(?m)^[ \t]{0,3}[1-9]\d?(?:\.[1-9]\d*){0,4}(?:[ \t]+[^\n]{0,100})?[ \t]*$")
_PDF_NUMBER = re.compile(r"^([1-9]\d?(?:\.[1-9]\d*)*)(?:[ \t]|$)")


def _windows(text: str, size: int, overlap: int, length_fn: Callable[[str], int],
             recursive: bool) -> list[tuple[int, int]]:
    """Return covering ranges, assuming a monotone, nonnegative length function."""
    ranges = []
    covered = 0
    while covered < len(text):
        start = covered
        if overlap and ranges:
            lo, hi = ranges[-1][0], covered
            while lo < hi:
                mid = (lo + hi) // 2
                if length_fn(text[mid:covered]) <= overlap:
                    hi = mid
                else:
                    lo = mid + 1
            start = lo
        # Keep the next character beyond the old frontier, even when overlap
        # consumes the entire size budget.
        if length_fn(text[start:covered + 1]) > size:
            start = covered
        lo, hi = covered + 1, len(text)
        if length_fn(text[start:lo]) > size:
            raise ValueError("length_fn counts one character above size")
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if length_fn(text[start:mid]) <= size:
                lo = mid
            else:
                hi = mid - 1
        end = lo
        if recursive and end < len(text):
            for pattern in _BREAKS:
                ends = [m.end() for m in pattern.finditer(text, start, end) if m.end() > covered]
                if ends:
                    end = ends[-1]
                    break
        ranges.append((start, end))
        covered = end
    return ranges


def chunk_document(doc: ParsedDocument, strategy: str, size: int, overlap: int,
                   length_fn: Callable[[str], int] = len) -> list[DocChunk]:
    """Chunk each page independently; size and overlap use ``length_fn`` units.

    The default counts characters. ``whitespace_token_length`` is an estimate;
    NIM tokenizers differ. Custom length functions must be monotone on text
    slices and count nonnegative units.
    """
    if strategy not in {"fixed", "recursive", "structure"}:
        raise ValueError(f"unknown chunking strategy: {strategy}")
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("require size > 0 and 0 <= overlap < size")

    output = []
    active_pdf_path: list[tuple[int, str]] = []
    for page in doc.pages:
        if not page.text.strip():
            active_pdf_path = []
            continue
        pdf_structure = strategy == "structure" and doc.mime == "application/pdf"
        if pdf_structure and page.source == "ocr":
            active_pdf_path = []
        sections = (
            sorted(page.sections, key=lambda section: section.start)
            if strategy == "structure" else []
        )
        regions = []
        path: list[tuple[int, str]] = active_pdf_path.copy() if pdf_structure else []
        previous = 0
        events = [(section.start, section) for section in sections]
        if pdf_structure and page.source == "text":
            heading_lines = {page.text.rfind("\n", 0, section.start) + 1 for section in sections}
            events += [(match.start(), None) for match in _PDF_NUMBERED_LINE.finditer(page.text)
                       if match.start() not in heading_lines]
        for event_start, section in sorted(events, key=lambda event: event[0]):
            # Section offsets point at the title; cut at the start of its line so heading markers
            # ("## ") stay with their own section instead of trailing the previous one.
            cut = max(previous, page.text.rfind("\n", 0, section.start) + 1 if section else event_start)
            if cut > previous:
                regions.append((previous, cut, tuple(title for _, title in path)))
            if section is None:
                path = []
            elif pdf_structure:
                match = _PDF_NUMBER.match(section.title)
                number = match.group(1) if match else None
                path = [(level, title) for level, title in path if number and level < section.level and
                        _PDF_NUMBER.match(title) and
                        number.startswith(_PDF_NUMBER.match(title).group(1) + ".")]
                path.append((section.level, section.title))
            else:
                path = [(level, title) for level, title in path if level < section.level]
                path.append((section.level, section.title))
            previous = cut
        if pdf_structure:
            active_pdf_path = path
        if previous < len(page.text):
            regions.append((previous, len(page.text), tuple(title for _, title in path)))

        for base, stop, section_path in regions or [(0, len(page.text), ())]:
            fragment = page.text[base:stop]
            if strategy == "fixed":
                ranges = _windows(fragment, size, overlap, length_fn, False)
            elif length_fn is len:
                ranges = [(part.start, part.end) for part in chunk_text(fragment, size, overlap)]
                if not ranges and fragment:
                    ranges = _windows(fragment, size, overlap, length_fn, False)
            else:
                ranges = _windows(fragment, size, overlap, length_fn, True)
            last_start = -1
            last_end = 0
            for start, end in ranges:
                start += base
                end += base
                if last_start >= start:
                    start = last_end
                if start >= end:
                    continue
                last_start, last_end = start, end
                output.append(DocChunk(
                    f"{doc.doc_id[:16]}:{page.number or 0}:{start}:{strategy}:{size}:{overlap}",
                    doc.doc_id, page.text[start:end], page.number, section_path,
                    start, end, strategy, size, overlap,
                ))
    return output
