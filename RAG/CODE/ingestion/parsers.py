"""Format-specific extraction; document content remains untrusted data."""

from io import BytesIO
import logging
import math
import re
from typing import Callable
import zipfile

from .models import Page, Section
from .validation import IngestionError, IngestionSettings


_ATX = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$", re.MULTILINE)
_logger = logging.getLogger(__name__)


def markdown_sections(text: str) -> list[Section]:
    return [Section(m.group(2), len(m.group(1)), m.start(), m.end()) for m in _ATX.finditer(text)]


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
            text = pdf_page.extract_text() or ""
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
            pages.append(Page(index + 1, text, source, []))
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
