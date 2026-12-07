"""Validate, extract, normalize, and retain offsets into normalized text."""

from dataclasses import replace
import re
from typing import Callable

from preprocessing.normalize import normalize_text, remove_repeated_headers_footers

from .models import ParsedDocument, Section
from .parsers import parse_docx, parse_markdown, parse_pdf, parse_txt
from .validation import IngestionSettings, validate


def ingest(data: bytes, filename: str, ocr: Callable[[bytes], str] | None = None,
           settings: IngestionSettings | None = None) -> ParsedDocument:
    settings = settings or IngestionSettings()
    name, mime, digest = validate(data, filename, settings)
    if name.lower().endswith(".pdf"):
        pages, title, warnings = parse_pdf(data, ocr, settings)
    elif name.lower().endswith(".docx"):
        pages, title, warnings = parse_docx(data)
    elif name.lower().endswith(".md"):
        pages, title, warnings = parse_markdown(data)
    else:
        pages, title, warnings = parse_txt(data)

    texts = remove_repeated_headers_footers([normalize_text(page.text) for page in pages])
    normalized_pages = []
    for page, text in zip(pages, texts):
        sections = []
        cursor = 0
        for section in page.sections:
            heading = normalize_text(section.title)
            if mime == "application/pdf":
                # A short numeric heading must bind to a line start, not to a
                # cross-reference or the prefix of a longer clause number.
                pattern = re.compile(r"(?m)^[ \t]*(" + re.escape(heading) +
                                     r")(?=[ \t]|$)")
                match = pattern.search(text, cursor)
                start = match.start(1) if match else -1
            else:
                start = text.find(heading, cursor)
            if start >= 0:
                sections.append(Section(heading, section.level, start, start + len(heading)))
                cursor = start + len(heading)
        normalized_pages.append(replace(page, text=text, sections=sections))
    if not title:
        title = next((page.sections[0].title for page in normalized_pages if page.sections), name)
    return ParsedDocument(digest, name, mime, digest, len(data), title, normalized_pages, warnings)


def is_duplicate(sha256: str, known: set[str]) -> bool:
    return sha256 in known
