from preprocessing.normalize import normalize_text, remove_repeated_headers_footers


def test_normalization_is_idempotent_and_keeps_paragraphs():
    raw = "Cafe\u0301\r\ninfor-\nmation  here\x00\x07\n\nNext\tword\r"
    expected = "Café\ninformation here\n\nNext\tword\n"
    assert normalize_text(raw) == expected
    assert normalize_text(expected) == expected


def test_repeated_page_edges_only():
    pages = ["Header\nBody one\nFooter", "Header\nBody two\nFooter", "Header\nBody three\nFooter"]
    result = remove_repeated_headers_footers(pages)
    assert result == ["Body one", "Body two", "Body three"]
    assert remove_repeated_headers_footers(result) == result
    assert remove_repeated_headers_footers(["Same", "Same", "Same"]) == ["Same"] * 3
