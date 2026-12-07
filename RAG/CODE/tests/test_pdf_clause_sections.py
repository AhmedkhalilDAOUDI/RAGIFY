"""Public synthetic PDF clause headings and metadata propagation."""

from ingestion.pipeline import ingest
from ingestion.models import Page, ParsedDocument, Section
from ingestion.parsers import parse_pdf
from ingestion.validation import IngestionSettings
from pipeline.contracts import RetrievedChunk
from pipeline.service import RagPipeline
from preprocessing.strategies import chunk_document
from retrieval.store import Neo4jStore, _hit
from generation.prompts import source_block


def fake_pdf(monkeypatch, *texts):
    class FakePage:
        def __init__(self, text):
            self.text, self.bold = text if isinstance(text, tuple) else (text, [])

        def extract_text(self, visitor_text=None):
            if visitor_text:
                for fragment in self.bold:
                    visitor_text(fragment, None, None, {"/BaseFont": "/Synthetic-Bold"}, 1)
            return self.text

    class FakeReader:
        is_encrypted = False
        metadata = None

        def __init__(self, _stream, strict=False):
            self.pages = [FakePage(text) for text in texts]

    monkeypatch.setattr("pypdf.PdfReader", FakeReader)
    return b"%PDF-synthetic"


def test_pdf_only_explicit_standalone_headings_keep_exact_offsets(monkeypatch):
    data = fake_pdf(monkeypatch,
        "Contents\n8.2.4 Changes to requirements .... 21\n"
        "1. inspect the record\n8.2.2 Review of requirements\n"
        "Requirements are reviewed (voir 8.4).\n"
        "8.2.4 Changes to requirements\nChanges are controlled.\n",
        "9.1 Surveillance et mesure\nLa mesure est suivie.\n")
    pages, _, _ = parse_pdf(data, None, IngestionSettings())
    assert [[s.title for s in page.sections] for page in pages] == [
        ["8.2.2 Review of requirements", "8.2.4 Changes to requirements"],
        ["9.1 Surveillance et mesure"]]
    assert [[s.level for s in page.sections] for page in pages] == [[3, 3], [2]]
    assert all(page.text[s.start:s.end] == s.title for page in pages for s in page.sections)


def test_pdf_heading_spacing_normalizes_without_losing_offsets(monkeypatch):
    data = fake_pdf(monkeypatch, "11.2   Contrôle des modifications\nLe texte commence ici.\n")
    pages, _, _ = parse_pdf(data, None, IngestionSettings())
    assert pages[0].text[pages[0].sections[0].start:pages[0].sections[0].end] == (
        "11.2   Contrôle des modifications")
    doc = ingest(data, "fiction.pdf")
    heading = doc.pages[0].sections[0]
    assert doc.pages[0].text[heading.start:heading.end] == "11.2 Contrôle des modifications"


def test_pdf_hierarchy_continues_then_changes_mid_page_and_at_opening(monkeypatch):
    data = fake_pdf(monkeypatch,
        "8.2.2 Review of requirements\nFirst requirement.\n",
        "Continuation of review.\n8.2.4 Changes to requirements\nNew requirement.\n",
        "9.1 Surveillance et mesure\nDifferent requirement.\n")
    doc = ingest(data, "fiction.pdf")
    assert all(doc.pages[i].text[s.start:s.end] == s.title
               for i in range(3) for s in doc.pages[i].sections)
    chunks = chunk_document(doc, "structure", 500, 0)
    by_text = {c.text: c.section_path for c in chunks}
    assert any("Continuation of review" in c.text and
               c.section_path[-1] == "8.2.2 Review of requirements" for c in chunks)
    assert any("New requirement" in c.text and
               c.section_path[-1] == "8.2.4 Changes to requirements" for c in chunks)
    assert any("Different requirement" in c.text and
               c.section_path == ("9.1 Surveillance et mesure",) for c in chunks)
    assert all(doc.pages[c.page - 1].text[c.start:c.end] == c.text for c in chunks)


def test_heading_at_page_end_owns_next_page_continuation(monkeypatch):
    data = fake_pdf(monkeypatch,
        "Unlabeled opening text.\n8.2.4 Changes to requirements",
        "Continuation of changed requirements.\n")
    doc = ingest(data, "fiction.pdf")
    chunks = chunk_document(doc, "structure", 500, 0)
    assert any(c.page == 1 and "Unlabeled opening" in c.text and not c.section_path for c in chunks)
    assert any(c.page == 1 and c.text.startswith("8.2.4") and
               c.section_path == ("8.2.4 Changes to requirements",) for c in chunks)
    assert any(c.page == 2 and c.section_path == ("8.2.4 Changes to requirements",)
               for c in chunks)


def test_ambiguous_linebreak_ocr_and_pdf_without_headings_remain_unlabeled(monkeypatch):
    data = fake_pdf(monkeypatch,
        "8.2.4\nChanges to requirements\nNo secure standalone heading.\n",
        "A paragraph says (voir 8.4) and lists 1. an example.\n")
    doc = ingest(data, "fiction.pdf")
    assert all(not page.sections for page in doc.pages)
    assert all(not c.section_path for c in chunk_document(doc, "structure", 500, 0))
    pdf_doc = ParsedDocument("doc", "x.pdf", "application/pdf", "sha", 1, "Title", [
        Page(1, "8.2.2 Review of requirements\nBody.", "text", [
            Section("8.2.2 Review of requirements", 3, 0, 28)]),
        Page(2, "8.2.4\nBroken OCR heading and body.", "ocr", []),
        Page(3, "Uncertain continuation.", "text", [])], [])
    chunks = chunk_document(pdf_doc, "structure", 500, 0)
    assert all(not c.section_path for c in chunks if c.page in (2, 3))


def test_ambiguous_new_page_breaks_prior_clause_and_one_word_opening(monkeypatch):
    data = fake_pdf(monkeypatch,
        "8.2.2 Review of requirements\nBody before the page break.\n",
        "8.2.4\nChanges to requirements on a broken line.\n",
        "10 Amélioration\nA new top-level subject starts here.\n")
    doc = ingest(data, "fiction.pdf")
    chunks = chunk_document(doc, "structure", 500, 0)
    assert all(not c.section_path for c in chunks if c.page == 2)
    assert any(c.page == 3 and c.section_path == ("10 Amélioration",) for c in chunks)


def test_repeated_running_clause_header_is_not_a_new_section(monkeypatch):
    data = fake_pdf(monkeypatch,
        "8.2.4 Changes to requirements\nFirst page body.\n",
        "8.2.4 Changes to requirements\nSecond page body.\n")
    pages, _, _ = parse_pdf(data, None, IngestionSettings())
    assert all(not page.sections for page in pages)


def test_pdf_clause_survives_stored_record_candidate_and_source_block(monkeypatch):
    data = fake_pdf(monkeypatch, "8.2.4 Changes to requirements\nChanged requirements are reviewed.\n")
    doc = ingest(data, "fiction.pdf")
    chunks = chunk_document(doc, "structure", 500, 0)
    assert len(chunks) == 1 and chunks[0].section_path == ("8.2.4 Changes to requirements",)

    captured = {}
    class Tx:
        def run(self, _query, **kwargs):
            if "rows" in kwargs:
                captured["rows"] = kwargs["rows"]
    class Session:
        def __enter__(self): return self
        def __exit__(self, *_): pass
        def execute_write(self, work): work(Tx())
    class Driver:
        def session(self, **_): return Session()
    store = Neo4jStore.__new__(Neo4jStore)
    store.driver, store.doc, store.chunk, store.embedding_model, store.dimensions = (
        Driver(), "Document", "Chunk", "fake-embed", 2)
    store.upsert_document("owner", doc, chunks, [[1.0, 0.0]], {"strategy": "structure"})
    node = captured["rows"][0]
    assert node["section_path"] == ["8.2.4 Changes to requirements"]
    node["doc_id"] = doc.doc_id
    hit = _hit(node, doc.title, 1.0)
    retrieved = RetrievedChunk(hit.chunk_id, hit.doc_id, hit.title, hit.page,
                               hit.section_path, hit.text, {"dense": 1.0})
    candidate = RagPipeline._candidates([retrieved])[0]
    assert candidate.section_path == "8.2.4 Changes to requirements"
    assert "Section: 8.2.4 Changes to requirements" in source_block(1, candidate)


def test_native_style_recovers_short_and_number_only_headings(monkeypatch):
    input_pdf = fake_pdf(monkeypatch, (
        "Read clause 8.2.3 in the introduction.\n"
        "8 Controls\n8.2 Review\n8.2.1 General\nBody sentence.\n"
        "8.2.2 The team must record the following:\n(a) Its decision.\n",
        ["8 Controls", "8.2 Review", "8.2.1 General", "8.2.2"],
    ))
    doc = ingest(input_pdf, "fiction.pdf")
    page = doc.pages[0]
    assert [s.title for s in page.sections] == ["8 Controls", "8.2 Review", "8.2.1 General", "8.2.2"]
    assert all(page.text[s.start:s.end] == s.title for s in page.sections)
    chunks = chunk_document(doc, "structure", 500, 0)
    assert next(c for c in chunks if "Its decision" in c.text).section_path == (
        "8 Controls", "8.2 Review", "8.2.2",
    )


def test_native_style_ignores_crossrefs_footers_and_ambiguous_repeats(monkeypatch):
    input_pdf = fake_pdf(monkeypatch, (
        "See 8.2.2 in the handbook.\n8.2.2 The team must record this:\n"
        "8.2.2 The team must record this:\n"
        "8.2.3\nAn ambiguous split heading.\n"
        "9.1 Measurements .... 12\n10 Copyright notice 2026\n",
        ["8.2.2", "8.2.3", "9.1 Measurements .... 12", "10 Copyright notice 2026"],
    ))
    doc = ingest(input_pdf, "fiction.pdf")
    assert not doc.pages[0].sections


def test_numeric_heading_with_inline_occurrence_is_ambiguous(monkeypatch):
    input_pdf = fake_pdf(monkeypatch, (
        "See 8.2.2 for more information.\n"
        "8.2.20 Other requirements\n"
        "8.2.2 The team must document its decision:\n(a) Details.\n",
        ["8.2.2"],
    ))
    doc = ingest(input_pdf, "fiction.pdf")
    assert not any(s.title == "8.2.2" for s in doc.pages[0].sections)


def test_native_number_does_not_bind_to_a_different_occurrence(monkeypatch):
    input_pdf = fake_pdf(monkeypatch, (
        "The bold cross-reference 8.2.2 is inline.\n"
        "8.2.2 The team must record its decision:\n(a) Details.\n",
        ["8.2.2"],
    ))
    doc = ingest(input_pdf, "fiction.pdf")
    assert not doc.pages[0].sections


def test_native_full_heading_requires_unique_text_occurrence(monkeypatch):
    input_pdf = fake_pdf(monkeypatch, (
        "8 Review\nThe phrase 8 Review occurs in a footnote.\n",
        ["8 Review"],
    ))
    doc = ingest(input_pdf, "fiction.pdf")
    assert not doc.pages[0].sections


def test_normalized_heading_offset_skips_earlier_inline_mention(monkeypatch):
    heading = "8.2.4 Changes to requirements"
    input_pdf = fake_pdf(monkeypatch,
        f"A paragraph mentions {heading} before its heading.\n"
        f"{heading}\nThe obligation follows.\n")
    doc = ingest(input_pdf, "fiction.pdf")
    page = doc.pages[0]
    assert len(page.sections) == 1
    assert page.sections[0].start == page.text.index("\n" + heading) + 1
    chunks = chunk_document(doc, "structure", 500, 0)
    assert any("A paragraph mentions" in c.text and not c.section_path for c in chunks)
    assert any("The obligation follows" in c.text and c.section_path == (heading,)
               for c in chunks)


def test_number_only_heading_keeps_verified_parent_across_pages(monkeypatch):
    data = fake_pdf(monkeypatch,
        ("8 Requirements\nOpening body.\n", ["8 Requirements"]),
        ("8.2.2 The team must record:\n(a) A record.\n", ["8.2.2"]))
    doc = ingest(data, "fiction.pdf")
    chunks = chunk_document(doc, "structure", 500, 0)
    assert any(c.page == 2 and "A record" in c.text and
               c.section_path == ("8 Requirements", "8.2.2") for c in chunks)
