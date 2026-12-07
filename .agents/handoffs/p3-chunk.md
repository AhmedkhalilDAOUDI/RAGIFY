## Handoff: p3-chunk

Objective / Agent / Dependencies: Implement page-local fixed, recursive, and structure-aware chunking for experiments; uses existing ingestion models and `chunk_text`.

Files changed:
- `RAG/CODE/preprocessing/strategies.py` — frozen `DocChunk`, deterministic IDs, three strategies, optional length function and whitespace-token estimate.
- `RAG/CODE/tests/test_strategies.py` — invariant loops, section and page provenance, token sizing, configuration checks.
- `agent-out/p3-chunk.handoff.md` — this handoff.

Decisions (and alternatives rejected): Reused `chunk_text` for default recursive sizing so its existing behavior and public API remain intact. Fixed windows intentionally ignore text boundaries. Section regions start at heading offsets; heading hierarchy determines the title path. Custom length functions are assumed monotone on slices. No dependency added.

Tests run:
- `PYTHONPATH=RAG/CODE python -m pytest RAG/CODE/tests/test_strategies.py RAG/CODE/tests/test_chunking.py -q` using `/opt/anaconda3/bin/python` (Python 3.11) -> 17 passed.
- `python -m py_compile RAG/CODE/preprocessing/strategies.py RAG/CODE/tests/test_strategies.py` -> passed.
- `git diff --check` -> passed.
- `RAG/CODE/scripts/test.sh -q` -> could not start: sandbox denies access to the default uv cache.
- `UV_CACHE_DIR=/private/tmp/ragify-p3-uv-cache UV_OFFLINE=1 RAG/CODE/scripts/test.sh RAG/CODE/tests/test_strategies.py -q` -> could not resolve pytest from an empty offline cache.
- `PYTHONPATH=RAG/CODE python -m pytest RAG/CODE/tests -q` -> collection blocked by missing `python-docx` and `respx` in Anaconda.

Known limitations / open questions: The full repository suite needs a usable uv cache or an environment with the declared dependencies. Whitespace token counts are estimates and can differ from NIM tokenizers. The specified ID format assumes page numbers distinguish pages within a document, as the ingestion parsers currently provide.

Next actions: Run `RAG/CODE/scripts/test.sh -q` in the configured environment, review this diff, then move this handoff into `.agents/handoffs/` before merge.
