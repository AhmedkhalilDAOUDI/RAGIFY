# Task p3-ingest — document ingestion (Phase 3, wave 1)

Read AGENTS.md, then directive sections 12.1, 12.2, 17 and 18 in .agents/MASTER_DIRECTIVE.md, and docs/ARCHITECTURE.md section 3.

Files you own (create/modify only these):
- RAG/CODE/ingestion/__init__.py, RAG/CODE/ingestion/models.py, RAG/CODE/ingestion/validation.py, RAG/CODE/ingestion/parsers.py, RAG/CODE/ingestion/pipeline.py
- RAG/CODE/preprocessing/normalize.py
- RAG/CODE/tests/test_ingestion.py, RAG/CODE/tests/test_normalize.py, RAG/CODE/tests/fixtures/ingestion/ (generate fixtures programmatically in tests where possible; small committed fixtures are fine)
Do not touch backend/nim/ (use its public API: `NimClient.ocr(image_bytes, mime, model=None)` returning detections with text and confidence — read backend/nim/client.py for the exact return type).

Spec:
- models.py: frozen dataclasses `Page(number: int | None, text: str, source: "text"|"ocr", sections: list[Section])`, `Section(title, level, start, end)` (offsets into page text), `ParsedDocument(doc_id, filename, mime, sha256, size_bytes, title, pages, warnings: list[str])`. doc_id derived from sha256 (stable).
- validation.py: allowed types PDF, DOCX, Markdown, TXT; check extension AND content signature (PDF `%PDF-`, DOCX = zip with word/document.xml, text = valid UTF-8 (fallback: reject with clear error, no silent mojibake)); max size configurable (default 25 MB); reject empty files; sanitize display filename (strip directories, control chars; never use it to build filesystem paths); typed `IngestionError` with user-safe messages.
- parsers.py: PDF via pypdf (per-page text, page numbers 1-based; document title from metadata or first heading); pages whose extracted text is empty/near-empty are rendered with pypdfium2 to PNG and sent to an injected OCR callable `ocr(png_bytes) -> str` (source="ocr"); if no OCR callable is provided, keep the page with empty text and add a warning. DOCX via python-docx (paragraphs; Heading 1..n styles -> sections; page=None). Markdown: ATX headings -> sections, keep text. TXT: single page.
  Defend against: encrypted PDFs (clear error), malformed files (IngestionError, never a raw traceback), zip bombs in DOCX (cap decompressed size), huge page counts (configurable max pages).
- preprocessing/normalize.py: `normalize_text(text) -> str` — Unicode NFC, unify newlines, remove NUL/control chars except \n\t, collapse runs of spaces, de-hyphenate line-break hyphenation ("infor-\nmation" -> "information"), drop repeated header/footer lines that appear on >50% of pages (function over a list of pages), keep paragraph breaks. Must be idempotent. Return offsets-safe output (sections are recomputed after normalization in pipeline.py).
- pipeline.py: `ingest(data: bytes, filename: str, ocr=None, settings=None) -> ParsedDocument` = validate -> parse -> normalize -> recompute sections. Plus `is_duplicate(sha256, known: set[str]) -> bool`.
- Tests (offline): valid/invalid signatures, extension spoofing (PDF bytes named .txt and vice versa), empty file, oversized file, non-UTF-8 text, encrypted PDF, malformed PDF, scanned page -> OCR callable called with PNG bytes and text marked source="ocr", missing OCR -> warning, DOCX headings -> sections, Markdown headings, normalization rules + idempotence, duplicate detection, filename sanitization (path traversal names like ../../etc/passwd), prompt-injection text in a document is preserved as plain data (ingestion must not interpret it).
  Create test PDFs/DOCX programmatically (pypdf can write simple PDFs; for a text-layer PDF you may write a minimal PDF by hand; python-docx writes DOCX).
- Dependencies available offline in the uv cache: pypdf 7.2.0, python-docx, pypdfium2, httpx, respx, pytest. Test command: `cd RAG/CODE && uv run --no-project --with pytest --with httpx --with respx --with pypdf --with python-docx --with pypdfium2 python -m pytest -q` (if uv cannot write its cache in your sandbox, use any Python that has these packages and say which).

Put your handoff (AGENTS.md format) in agent-out/p3-ingest.handoff.md and as your final message.
