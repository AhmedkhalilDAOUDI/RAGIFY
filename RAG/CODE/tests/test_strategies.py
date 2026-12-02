from dataclasses import FrozenInstanceError

import pytest

from ingestion.models import Page, ParsedDocument, Section
from preprocessing.chunking import chunk_text
from preprocessing.strategies import chunk_document, whitespace_token_length


def document(*pages):
    return ParsedDocument("abcdef0123456789" * 4, "x.md", "text/markdown", "hash", 1,
                          "Example", list(pages), [])


@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
def test_invariants_across_sizes_and_overlaps(strategy):
    texts = [
        "alpha beta gamma delta epsilon",
        "First. Second!\n\nThird paragraph with more words.",
        "a" * 37,
        "  heading\nbody\n",
    ]
    for text in texts:
        doc = document(Page(1, text, "text", []))
        for size in (1, 2, 5, 11, 30):
            for overlap in (0, size // 2, size - 1):
                chunks = chunk_document(doc, strategy, size, overlap)
                assert chunks == chunk_document(doc, strategy, size, overlap)
                assert len({chunk.chunk_id for chunk in chunks}) == len(chunks)
                assert chunks[0].start == 0
                assert chunks[-1].end == len(text)
                assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
                assert all(len(chunk.text) <= size for chunk in chunks)
                assert all(chunk.strategy == strategy and chunk.size == size
                           and chunk.overlap == overlap for chunk in chunks)
                assert all(left.end >= right.start and left.end < right.end
                           and left.end - right.start <= overlap
                           for left, right in zip(chunks, chunks[1:]))
                with pytest.raises(FrozenInstanceError):
                    chunks[0].text = "changed"


def test_recursive_reuses_existing_behavior_and_fixed_ignores_boundaries():
    text = "First. Next words here"
    doc = document(Page(None, text, "text", []))
    assert [(c.start, c.end) for c in chunk_document(doc, "recursive", 18, 0)] == [
        (c.start, c.end) for c in chunk_text(text, 18, 0)
    ]
    assert chunk_document(doc, "fixed", 18, 0)[0].text == text[:18]


def test_section_paths_and_boundaries():
    text = "Intro\n# One\n" + "body " * 8 + "\n## Child\nchild text\n# Two\nlast"
    first = text.index("# One")
    child = text.index("## Child")
    second = text.index("# Two")
    doc = document(Page(None, text, "text", [
        Section("One", 1, first, first + 5),
        Section("Child", 2, child, child + 8),
        Section("Two", 1, second, second + 5),
    ]))
    chunks = chunk_document(doc, "structure", 12, 3)
    regions = [
        (0, first, ()), (first, child, ("One",)),
        (child, second, ("One", "Child")), (second, len(text), ("Two",)),
    ]
    assert all(any(c.start >= start and c.end <= end and c.section_path == path
                   for start, end, path in regions) for c in chunks)
    assert all(any(c.start >= start and c.end <= end and c.section_path == path
                   for c in chunks) for start, end, path in regions)
    assert all([c.start for c in chunks if start <= c.start < end][0] == start
               and [c.end for c in chunks if start < c.end <= end][-1] == end
               for start, end, _ in regions)
    assert chunks[-1].end == len(text)


@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
def test_pages_and_empty_pages(strategy):
    doc = document(Page(1, "alpha beta", "text", []), Page(2, " \n", "text", []),
                   Page(3, "gamma delta", "ocr", []))
    chunks = chunk_document(doc, strategy, 6, 2)
    assert {c.page for c in chunks} == {1, 3}
    assert len({c.chunk_id for c in chunks}) == len(chunks)
    assert all(c.text == doc.pages[c.page - 1].text[c.start:c.end] for c in chunks)
    assert chunks[0].chunk_id == f"{doc.doc_id[:16]}:1:0:{strategy}:6:2"


@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
def test_whitespace_token_sizing(strategy):
    text = "alpha beta gamma delta epsilon zeta"
    doc = document(Page(1, text, "text", []))
    chunks = chunk_document(doc, strategy, 3, 1, length_fn=whitespace_token_length)
    assert chunks[0].start == 0 and chunks[-1].end == len(text)
    assert all(c.text == text[c.start:c.end] and whitespace_token_length(c.text) <= 3
               for c in chunks)
    assert all(left.end >= right.start and left.end < right.end
               and whitespace_token_length(text[right.start:left.end]) <= 1
               for left, right in zip(chunks, chunks[1:]))


def test_invalid_configuration():
    doc = document(Page(1, "text", "text", []))
    for strategy, size, overlap in [("unknown", 4, 0), ("fixed", 0, 0),
                                    ("recursive", 2, -1), ("structure", 2, 2)]:
        with pytest.raises(ValueError):
            chunk_document(doc, strategy, size, overlap)


def test_structure_keeps_heading_markers_with_their_section():
    from ingestion.pipeline import ingest
    doc = ingest(b"Preface.\n\n# A\n\nBody of A.\n\n## A.1\n\nDeep body.", "x.md")
    chunks = chunk_document(doc, "structure", 400, 50)
    assert [(c.text, c.section_path) for c in chunks] == [
        ("Preface.\n\n", ()), ("# A\n\nBody of A.\n\n", ("A",)), ("## A.1\n\nDeep body.", ("A", "A.1"))]
