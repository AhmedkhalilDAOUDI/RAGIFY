## Handoff: p7-metrics

Objective / Agent / Dependencies: Implement Phase 7 retrieval, answer, statistical, and NIM judge metrics in owned files. Local evaluation logic uses the standard library; the judge calls the existing NIM client contract. No new dependencies or network calls were made.

Files changed:
- `RAG/CODE/evaluation/metrics.py`: chunk and deduplicated document-level retrieval metrics.
- `RAG/CODE/evaluation/answers.py`: answer normalization, EM/F1, citation metrics, abstention detection.
- `RAG/CODE/evaluation/stats.py`: None-aware means, seeded percentile bootstrap, paired randomization, Holm adjustment, paired effect size.
- `RAG/CODE/evaluation/judge.py`: versioned hosted-model prompt, strict parsed scores, token-budget retry and error result.
- `RAG/CODE/tests/test_eval_metrics.py`, `test_eval_stats.py`, `test_eval_judge.py`: hand-computed, edge-case, deterministic, and fake-client coverage.

Decisions (and alternatives rejected): Undefined per-query metrics return `None`; `mean` reports `(value, n)` so undefined queries are visible. P@k divides by requested k, including unfilled ranks. Duplicate chunk/document hits receive credit once. No extra dependency was added.

Tests run:
- `UV_OFFLINE=1 RAG/CODE/scripts/test.sh -q` -> initially blocked by sandbox access to shared uv cache.
- `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/p7-metrics-uv RAG/CODE/scripts/test.sh -q` after copying the cache to writable temporary storage -> 134 passed, 12 skipped, 17 upstream deprecation warnings.
- `python3 -m py_compile RAG/CODE/evaluation/{metrics,answers,stats,judge}.py` -> passed.
- `git diff --check` -> passed.

Known limitations / open questions: Integration tests needing live Neo4j were skipped by the suite. Hosted NIM judge behavior was verified only with a fake client; no live evaluator call was made. The statistical routines assume the supplied query observations are suitable for paired resampling.

Next actions: Cross-review the diff and connect these functions to the future evaluation harness, preserving query IDs, model/prompt versions, seed, raw judgments and run metadata.
