## Handoff: p1-nim

Objective / Agent / Dependencies: Correct hosted NIM client behavior from the 2026-12-02 authenticated probe evidence in `EXPERIMENTS/results/nim_discovery/*.json` in the main checkout. Task owner: p1-nim worktree. No live API access in this sandbox.

Files changed:
- `RAG/CODE/backend/nim/__init__.py`
- `RAG/CODE/backend/nim/client.py`
- `RAG/CODE/backend/nim/config.py`
- `RAG/CODE/scripts/nim_discovery.py`
- `RAG/CODE/tests/test_nim_client.py`
- `agent-out/p1-stack.codex-review.md` (stack review updated with live probe evidence)
- `agent-out/p1-nim.handoff.md`

Decisions (and alternatives rejected): Treat `NVIDIA_RERANKING_URL` as a base and append the model-specific route; the former generic route returned 404 in the live probe. Raise `NimTokenBudgetError` for chat `finish_reason=length`; never surface `reasoning_content`. Bound sleep to `NVIDIA_MAX_RETRY_DELAY`, failing fast when a server `Retry-After` exceeds it. Preserve OCR bounding-box points from the hosted response without transforming coordinates. The discovery report includes counts and usage, not OCR or reasoning text.

Tests run: `PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -c 'import sys,glob; sys.path[:0]=glob.glob("/Users/khalildaoudi/.cache/uv/archive-v0/*"); import pytest; raise SystemExit(pytest.main(["-q"]))'` from `RAG/CODE` -> 25 passed in 0.62 s. Discovery CLI `--help` smoke check -> success. `git diff --check` -> clean. The documented `uv run --no-project --with pytest --with httpx --with respx python -m pytest -q` cannot resolve dependencies in this network-restricted sandbox; its default cache is also not writable here.

Known limitations / open questions: No new live NIM calls; live endpoint evidence is from the main-checkout reports. The OCR probe proves a minimal request succeeded, not scanned-document quality or sustained entitlement. No application-level upload size limit is in this module.

Next actions: Run the discovery CLI with chosen model IDs and a representative OCR image in a network-enabled environment. Cross-review the diff, then place the stack review and handoff at their coordination paths when writable.
