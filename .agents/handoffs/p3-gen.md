## Handoff: p3-gen

Objective / Agent / Dependencies: Implement grounded generation, context selection and citation validation; Codex; existing NIM client API.

Files changed:
- `RAG/CODE/generation/context.py`: ranked source selection, normalized exact and >0.9 shorter-text overlap deduplication, serialized-source token budget, drop reasons.
- `RAG/CODE/generation/prompts.py`: versioned grounded and LLM-only prompts; escaped source attributes and delimiter-only neutralization in source prose.
- `RAG/CODE/generation/citations.py`: list/range citation parsing, bounded range expansion, invalid-number removal, chunk mapping and sentence coverage that preserves decimals and common abbreviations.
- `RAG/CODE/generation/generate.py`: non-streaming and live-delta streaming answer orchestration, reset event on partial stream failure, one retry, structured result and empty-context sentinel.
- `RAG/CODE/tests/test_generation.py`: fake-client tests for selection, injection boundaries, exact live-answer coverage regression, large ranges, sentinel, retry and incremental stream results.

Decisions (and alternatives rejected): Count the serialized source block against the context budget so metadata and delimiter overhead are included. Stream deltas immediately; emit `StreamReset(reason)` after a partial failed attempt so the UI can clear it before retry output. Preserve quotes and ampersands in source prose while neutralizing source-tag look-alikes. Record invalid citation range boundaries instead of allocating a huge list. No client changes or new dependencies.

Tests run:
- `RAG/CODE/scripts/test.sh -q` -> blocked before pytest: default uv cache is outside the writable sandbox.
- `UV_CACHE_DIR=/private/tmp/ragify-p3-gen-uv-cache RAG/CODE/scripts/test.sh -q` -> blocked by offline PyPI DNS resolution.
- `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p3-gen-uv-cache RAG/CODE/scripts/test.sh -q tests/test_generation.py` -> 11 passed in 0.03s (review round 1).
- `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p3-gen-uv-cache RAG/CODE/scripts/test.sh -q` -> 76 passed in 0.75s (review round 1). The temporary cache is a copy of the existing uv cache.
- `python3 -m compileall -q RAG/CODE/generation RAG/CODE/tests/test_generation.py` -> passed.
- `git diff --check` -> passed.

Known limitations / open questions: The UI must handle `StreamReset` by clearing partial displayed text. Citation `invalid_numbers` records the endpoints of a large invalid range, not every integer in that range. Sentence splitting covers the requested cases but is not a full natural-language sentence parser. Prompt instructions and delimiter neutralization mitigate prompt injection but cannot guarantee model compliance. Claude reported a live NVIDIA run on nemotron-3.5-super-vl-120b-a12b; this sandbox did not repeat that call.

Next actions: Cross-review the round-1 diff, wire `StreamReset` into the query UI, and recheck live citation coverage with the reviewed model in the main integration environment.
