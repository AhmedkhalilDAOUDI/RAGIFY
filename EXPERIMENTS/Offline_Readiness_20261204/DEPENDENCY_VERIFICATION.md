# Offline dependency verification — 2026-12-04

RAGIFY now pins `opentelemetry-api==1.45.3` in its Python package and in the two convenience scripts (`scripts/test.sh`, `scripts/serve.sh`). Those scripts use `uv run --no-project`, so they do not inherit package dependencies. This narrow pin addresses an observed telemetry TypeError in 11 API tests with OpenTelemetry API 1.46.0 and FastAPI 0.165.x; it does not lock the entire environment. Re-test the API suite before updating the pin.

From `RAG/CODE`:

```sh
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 \
  bash scripts/test.sh -q -p no:cacheprovider
node --test frontend/tests/logic.test.mjs
bash -n scripts/test.sh
bash -n scripts/serve.sh
```

With the local package cache, the checked-in test runner resolved OpenTelemetry API 1.45.3 and FastAPI 0.165.1. Python: 151 passed, 13 skipped, 17 upstream LangSmith deprecation warnings. Frontend: 12 passed. Shell syntax and `git diff --check` passed. The launch script was not started; no live providers, hosted database, or comparative benchmark were run.
