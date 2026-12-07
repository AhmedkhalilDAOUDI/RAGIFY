## Handoff: p3-ingest

Objective / Agent / Dependencies: Implement offline document validation, extraction, normalization, and duplicate detection. Task owner: ingestion lane. Runtime dependencies are declared in `RAG/CODE/pyproject.toml`; OCR is an injected callable.

Files changed: `RAG/CODE/ingestion/__init__.py`, `models.py`, `validation.py`, `parsers.py`, `pipeline.py`; `RAG/CODE/preprocessing/normalize.py`; `RAG/CODE/pyproject.toml`; `RAG/CODE/tests/test_ingestion.py`, `test_normalize.py`.

Decisions (and alternatives rejected): SHA-256 is the stable document ID. OCR is injected as `ocr(png_bytes) -> str`; the caller can adapt hosted OCR detections to text without putting network or credentials in ingestion. Pillow is an explicit runtime dependency for PNG rendering. DOCX members are decompressed with a running actual-byte cap, member count cap, and size/CRC checks; declared sizes alone are not trusted. PDFs use `strict=False` for common files while retaining upload limits and malformed-file errors. Known parser exceptions are logged by class only and converted to user-safe `IngestionError`; unexpected programming errors propagate.

Tests run: `UV_CACHE_DIR=/private/tmp/ragify-uv-cache UV_OFFLINE=1 uv run --no-project --with pytest --with httpx --with respx --with pypdf --with python-docx --with pypdfium2 --with pillow python -m pytest -q` in `RAG/CODE` -> **44 passed in 0.66s**. The uv environment used Python **3.14.6** and Pillow **13.0.0**. `git diff --check` -> clean. The default shared uv cache is inaccessible in this sandbox, so a writable temporary cache view of the existing offline packages was used.

Known limitations / open questions: Live hosted OCR was not called. PDF title fallback uses the first nonempty line when metadata is absent; it does not infer visual heading levels. Exact section offsets are recomputed by matching normalized heading text in order; ambiguous repeated identical heading text may need a richer source position mapping.

Next actions: Review the diff and wire an OCR adapter in the calling backend. Run a live OCR integration check in an authorized environment before claiming hosted OCR connectivity for this task.
