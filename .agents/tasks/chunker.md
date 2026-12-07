# Task: chunker

Goal: implement the text chunker RAGIFY uses before entity extraction and embedding.

Files you own (create only these):
- src/ragify/chunking.py
- tests/test_chunking.py

Spec:
- `@dataclass(frozen=True) class Chunk: text: str; index: int; start: int; end: int; source: str | None = None` where start/end are character offsets into the original text (text == original[start:end]).
- `def chunk_text(text: str, max_chars: int = 1200, overlap: int = 150, source: str | None = None) -> list[Chunk]`
  - Prefer splitting on paragraph breaks (blank lines), then sentence ends (. ! ? followed by whitespace), then whitespace; hard-split only if a single word exceeds max_chars.
  - Consecutive chunks overlap by up to `overlap` characters, aligned to a word boundary.
  - Raise ValueError if max_chars <= 0, overlap < 0, or overlap >= max_chars.
  - Empty or whitespace-only text returns [].
  - Every chunk length <= max_chars; chunks cover the whole text in order.
- Standard library only. Do not create src/ragify/__init__.py or pyproject.toml (another task owns them).

Acceptance: `PYTHONPATH=src python3 -m pytest tests/test_chunking.py -q` passes, with tests for each rule above including the offset invariant and French text with accents.
