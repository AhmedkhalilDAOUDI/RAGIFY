# Task p3-chunk — chunking strategies for experiments (Phase 3)

Read AGENTS.md and directive sections 12.3 and 15.3. Existing: RAG/CODE/preprocessing/chunking.py (`chunk_text`, `Chunk`) — keep its public API and tests passing.
Files you own: RAG/CODE/preprocessing/strategies.py, RAG/CODE/tests/test_strategies.py.
Spec:
- Strategies over ingestion output (`ingestion.models.ParsedDocument` / `Page` / `Section` — read them):
  1. `fixed` — fixed character windows with overlap, no boundary awareness (baseline).
  2. `recursive` — current `chunk_text` behaviour (paragraph > sentence > whitespace).
  3. `structure` — never crosses a section boundary; each chunk carries its section title path; falls back to recursive inside long sections.
  Token-based sizing option: a pluggable `length_fn` (default len); provide a cheap whitespace-token approximation; note in docstrings that NIM tokenizers differ.
- `chunk_document(doc, strategy: str, size: int, overlap: int) -> list[DocChunk]`, where DocChunk = frozen dataclass(chunk_id, doc_id, text, page, section_path: tuple[str,...], start, end, strategy, size, overlap). chunk_id deterministic: f"{doc_id[:16]}:{page or 0}:{start}:{strategy}:{size}:{overlap}". Offsets refer to the page text; text == page.text[start:end].
- Chunks never span pages (keep page provenance for citations).
- Tests: invariants (offset round-trip, coverage, max length, overlap bound, determinism, unique ids) across all strategies with property-style loops (no new deps), section boundaries respected by `structure`, multi-page docs, empty pages skipped.
Run `RAG/CODE/scripts/test.sh -q` (or the equivalent uv command; say which interpreter you used). Handoff in agent-out/p3-chunk.handoff.md and as final message.
