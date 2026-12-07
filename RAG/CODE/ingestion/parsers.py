"""Format-specific extraction; document content remains untrusted data."""

from io import BytesIO
import logging
import math
import re
from typing import Callable
import zipfile

from preprocessing.normalize import normalize_text

from .models import Page, Section
from .validation import IngestionError, IngestionSettings


_ATX = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$", re.MULTILINE)
_PDF_HEADING = re.compile(
    r"(?m)^[ \t]{0,3}([1-9]\d?(?:\.[1-9]\d*){0,4})[ \t]+"
    r"([A-ZÀ-ÖØ-Þ][^\n]{3,100}?)\s*$"
)
_NATIVE_LINE = re.compile(
    r"(?m)^[ \t]{0,3}([1-9]\d?(?:\.[1-9]\d*){0,4})[ \t]+([^\n]{2,180}?)[ \t]*$"
)
_NATIVE_BOLD = re.compile(r"(?:bold|demi|semibold|black|heavy)", re.I)
_logger = logging.getLogger(__name__)


def markdown_sections(text: str) -> list[Section]:
    return [Section(m.group(2), len(m.group(1)), m.start(), m.end()) for m in _ATX.finditer(text)]


def _pdf_sections(text: str) -> list[Section]:
    sections = []
    for match in _PDF_HEADING.finditer(text):
        number, title = match.group(1), match.group(2).strip()
        words = re.findall(r"[^\W\d_]+", title)
        prefix = text[:match.start(1)]
        one_word_opening = len(words) == 1 and len(words[0]) >= 7 and (
            not prefix.strip() or bool(re.search(r"\n[ \t]*\n[ \t]*$", prefix)))
        if (not words or (len(words) < 2 and not one_word_opening) or
                re.search(r"\.{2,}|\s\d+\s*$", title) or
                title.endswith((".", "?", "!", ";", ":"))):
            continue
        heading = text[match.start(1):match.end(2)].rstrip()
        sections.append(Section(heading, number.count(".") + 1, match.start(1), match.start(1) + len(heading)))
    return sections


def _pdf_native_sections(text: str, bold_fragments: list[str]) -> list[Section]:
    """Use native type evidence for clause starts text heuristics cannot establish.

    Confirm a unique, line-leading match against the extracted text. A bold
    dotted number by itself is accepted only before a same-line lead-in ending
    in a colon; its metadata contains only the number, never the lead-in.
    """
    sections = {section.start: section for section in _pdf_sections(text)}
    by_number: dict[str, list[re.Match]] = {}
    for line in _NATIVE_LINE.finditer(text):
        by_number.setdefault(line[1], []).append(line)
    bold = {re.sub(r"\s+", " ", normalize_text(fragment)).strip()
            for fragment in bold_fragments}
    for number, lines in by_number.items():
        if len(lines) != 1:
            continue
        line = lines[0]
        if line.start(1) in sections:
            continue
        title = line[2].strip()
        norm = re.sub(r"\s+", " ", normalize_text(title))
        if not norm or not norm[0].isupper() or re.search(r"\.{2,}|\s\d+\s*$", norm):
            continue
        if (f"{number} {norm}" in bold and text.count(text[line.start(1):line.end(2)]) == 1
                and not norm.endswith((".", "?", "!", ";", ":"))):
            end = line.end(2)
        elif ("." in number and number in bold and norm.endswith(":")
                and text.count(number) == 1
                and len(re.findall(r"[^\W\d_]+", norm)) >= 3):
            end = line.end(1)
        else:
            continue
        start = line.start(1)
        sections[start] = Section(text[start:end], number.count(".") + 1, start, end)
    return sorted(sections.values(), key=lambda section: section.start)


def parse_pdf(data: bytes, ocr: Callable[[bytes], str] | None, settings: IngestionSettings) -> tuple[list[Page], str | None, list[str]]:
    from pypdf import PdfReader
    from pypdf.errors import PdfReadError
    from pypdfium2 import PdfiumError

    try:
        reader = PdfReader(BytesIO(data), strict=False)
        if reader.is_encrypted:
            raise IngestionError("Encrypted PDFs are not supported.")
        if len(reader.pages) > settings.max_pages:
            raise IngestionError("The PDF has too many pages.")
        title = reader.metadata.title if reader.metadata else None
        pages = []
        warnings = []
        for index, pdf_page in enumerate(reader.pages):
            bold_fragments: list[str] = []

            def collect_style(fragment, _cm, _tm, font, _size):
                if font and _NATIVE_BOLD.search(str(font.get("/BaseFont", ""))):
                    bold_fragments.append(fragment)

            text = pdf_page.extract_text(visitor_text=collect_style) or ""
            source = "text"
            if len(text.strip()) < 10:
                if ocr is None:
                    warnings.append(f"Page {index + 1} has little or no extractable text; OCR was not provided.")
                else:
                    import pypdfium2 as pdfium

                    with pdfium.PdfDocument(data) as rendered:
                        rendered_page = rendered[index]
                        width, height = rendered_page.get_size()
                        if width <= 0 or height <= 0:
                            raise IngestionError("The PDF page has invalid dimensions.")
                        scale = min(2, math.sqrt(8_000_000 / (width * height)))
                        bitmap = rendered_page.render(scale=scale)
                        image = BytesIO()
                        bitmap.to_pil().save(image, format="PNG")
                    text = ocr(image.getvalue())
                    if not isinstance(text, str):
                        raise IngestionError("OCR returned invalid text.")
                    source = "ocr"
            pages.append(Page(index + 1, text, source, _pdf_native_sections(text, bold_fragments) if source == "text" else []))
        # A repeated edge heading is more likely a running header than a section start.
        edges = {}
        for page in pages:
            lines = [line.strip() for line in page.text.splitlines() if line.strip()]
            edges[page.number] = {lines[0], lines[-1]} if lines else set()
        repeated = {section.title for page in pages for section in page.sections
                    if sum(section.title in edge for edge in edges.values()) > 1}
        pages = [Page(page.number, page.text, page.source,
                      [section for section in page.sections if section.title not in repeated or
                       section.title not in edges[page.number]]) for page in pages]
        if not title:
            title = next((line.strip() for page in pages for line in page.text.splitlines() if line.strip()), None)
        return pages, title, warnings
    except IngestionError:
        raise
    except (PdfReadError, PdfiumError, OSError) as exc:
        _logger.warning("PDF parser failed: %s", type(exc).__name__)
        raise IngestionError("The PDF could not be read.") from None


def parse_docx(data: bytes) -> tuple[list[Page], str | None, list[str]]:
    from docx import Document
    from docx.opc.exceptions import OpcError
    from lxml.etree import XMLSyntaxError

    try:
        doc = Document(BytesIO(data))
        parts = []
        sections = []
        for paragraph in doc.paragraphs:
            start = sum(len(part) + 1 for part in parts)
            text = paragraph.text
            parts.append(text)
            match = re.fullmatch(r"Heading ([1-9])", paragraph.style.name)
            if match and text.strip():
                sections.append(Section(text, int(match.group(1)), start, start + len(text)))
        title = doc.core_properties.title or (sections[0].title if sections else None)
        return [Page(None, "\n".join(parts), "text", sections)], title, []
    except (OpcError, zipfile.BadZipFile, KeyError, ValueError, OSError, XMLSyntaxError) as exc:
        _logger.warning("DOCX parser failed: %s", type(exc).__name__)
        raise IngestionError("The DOCX could not be read.") from None


def parse_markdown(data: bytes) -> tuple[list[Page], str | None, list[str]]:
    text = data.decode("utf-8")
    sections = markdown_sections(text)
    return [Page(None, text, "text", sections)], sections[0].title if sections else None, []


def parse_txt(data: bytes) -> tuple[list[Page], str | None, list[str]]:
    return [Page(None, data.decode("utf-8"), "text", [])], None, []
