from dataclasses import FrozenInstanceError

import pytest

from preprocessing.chunking import Chunk, chunk_text


def test_empty_and_invalid_arguments():
    assert chunk_text("") == []
    assert chunk_text(" \n\t ") == []
    for max_chars, overlap in ((0, 0), (-1, 0), (10, -1), (10, 10), (10, 11)):
        with pytest.raises(ValueError):
            chunk_text("hello", max_chars, overlap)
    with pytest.raises(ValueError):
        chunk_text("", 0, 0)


def test_chunk_fields_offsets_and_french_text():
    text = "Élève à l'école. Café crème ! Voilà la réponse ?\n\nDeuxième paragraphe."
    chunks = chunk_text(text, max_chars=30, overlap=5, source="mémoire.txt")
    assert chunks
    assert chunks[0].start == 0
    assert chunks[-1].end == len(text)
    assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
    assert all(chunk.index == i and chunk.source == "mémoire.txt" for i, chunk in enumerate(chunks))
    assert all(len(chunk.text) <= 30 for chunk in chunks)
    assert all(left.end >= right.start and left.end < right.end for left, right in zip(chunks, chunks[1:]))
    with pytest.raises(FrozenInstanceError):
        chunks[0].text = "changed"
    assert Chunk("x", 0, 0, 1).source is None


def test_prefers_paragraph_then_sentence_then_whitespace():
    assert chunk_text("First. Next\n\nThird. Last", 19, 0)[0].text == "First. Next\n\n"
    assert chunk_text("First. Next words here", 18, 0)[0].text == "First. "
    assert chunk_text("alpha beta gamma", 11, 0)[0].text == "alpha beta "


def test_overlap_uses_word_start_and_still_advances():
    text = "alpha beta gamma delta epsilon"
    chunks = chunk_text(text, 12, 5)
    assert len(chunks) > 1
    assert any(right.start < left.end for left, right in zip(chunks, chunks[1:]))
    assert all(left.end - right.start <= 5 for left, right in zip(chunks, chunks[1:]))
    assert all(right.start == 0 or text[right.start - 1].isspace() for right in chunks[1:])
    assert all(left.end < right.end for left, right in zip(chunks, chunks[1:]))


def test_hard_split_only_when_word_is_too_long():
    long_word = "supercalifragilistic"
    chunks = chunk_text(long_word, 7, 0)
    assert [chunk.text for chunk in chunks] == ["superca", "lifragi", "listic"]
    text = "abc defghij klm"
    chunks = chunk_text(text, 7, 3)
    assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
    assert all(
        chunk.end == len(text) or text[chunk.end - 1].isspace() or text[chunk.end].isspace()
        for chunk in chunks
    )
