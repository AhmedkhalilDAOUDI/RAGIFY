"""Parsed document data with offsets into each page's final text."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Section:
    title: str
    level: int
    start: int
    end: int


@dataclass(frozen=True)
class Page:
    number: int | None
    text: str
    source: Literal["text", "ocr"]
    sections: list[Section]


@dataclass(frozen=True)
class ParsedDocument:
    doc_id: str
    filename: str
    mime: str
    sha256: str
    size_bytes: int
    title: str
    pages: list[Page]
    warnings: list[str]
