# BM25-only development retrieval benchmark, 4 December 2026 (zero provider calls)

This is a development-split diagnostic of the sparse retriever alone. It is not a protocol condition run (C2–C6), not a test-split result, and not a comparison with any other retriever.

## Command

From `RAG/CODE`, with an empty environment (no credentials), sockets blocked inside the script:

```bash
env -i HOME="$HOME" PATH="$PATH" python3 -I -B ../../EXPERIMENTS/Offline_BM25_Development_20261204/run_bm25_dev.py
```

Exit code 0. Run time 8.6 s on the MacBook Air M2 (index build 1.7 s, 300 searches 6.7 s). A second run produced byte-identical `results.json` apart from timings. The output holds aggregate numbers only.

## What was run

Repository code, unchanged:
- **Dataset:** `evaluation.multihop_rag.load`, which checks both frozen dataset checksums.
- **Split:** `split()` with seed 20261202, dev split only. The test split was never scored.
- **Documents and chunks:** each article is built as the protocol's Markdown document, then passed through `ingest` and `chunk_document` (structure strategy, 1,200 characters, 150 overlap).
- **Index:** one `BM25Index()` with production defaults (k1 = 1.2, b = 0.75, no stopword removal).
- **Metrics:** `evaluation.metrics`.

No embeddings, OCR, Neo4j, `eval_pipeline` or provider client were used. Nothing was tuned.

**Relevance (protocol).** A chunk counts as relevant if its article URL is in the query's evidence list. Chunks map to articles, keeping each article's first rank. Each query retrieves exactly 8 chunks. k = 16 is a separate 16-chunk run.

## Denominators

| Item | Count |
|---|---|
| All queries | 2,556 |
| Dev queries | 200 (50 per type) |
| Dev null queries (no evidence), excluded and counted | 50, all of type `null_query` |
| **Dev answerable queries scored** | **150** |
| Evidence URLs in those queries | 390 |
| Evidence URLs missing from the corpus | 0 (rule, had any occurred: kept in the denominator) |
| Corpus articles / unique documents indexed | 609 / 609 (0 byte-identical duplicates, 0 without chunks) |
| **Chunks indexed** | **7,485** |

## Results (dev, 150 answerable queries)

| | Recall@8 | MRR@8 | Hit@8 |
|---|---|---|---|
| **Overall** | **0.751** | **0.839** | 0.993 |
| Comparison (50) | 0.873 | 0.874 | 1.000 |
| Inference (50) | 0.610 | 0.757 | 0.980 |
| Temporal (50) | 0.770 | 0.885 | 1.000 |

The 8 chunks cover 5.34 distinct articles on average, because several chunks often come from the same article.

k = 16 sensitivity (16 chunks, 9.23 distinct articles on average):
- Recall@16: 0.842 overall; 0.917 comparison, 0.750 inference, 0.860 temporal.
- MRR@16: 0.840.
- Hit@16: 1.000.

MRR is the mean reciprocal rank of the first relevant article in the retrieved list, and 0 if none is retrieved.

## Namespace and limitations

- **Namespace.** One in-memory index over the 609 evaluation articles only. This corresponds to the single evaluation owner, `eval-mhrag`, in the protocol. It is not the Neo4j `Eval*` index, which was not read; this run neither checks nor depends on its state.
- **Not the pipeline.** The production query path loads BM25 hits from Neo4j by chunk ID and then applies its own steps. Here, ranking is BM25 score order straight from `BM25Index.search` (ties broken by chunk ID), cut at k. This matches the sparse ranking in principle but was not run through `RagPipeline`.
- **Development data only.** These are the 200 queries the protocol reserves for debugging and parameter choice. The numbers are not held-out estimates and must not be quoted as test results.
- **Small sample.** 150 queries, 50 per type, with no confidence intervals computed.
- **Documentary relevance.** Evidence URLs mark whole articles. A retrieved chunk from a relevant article counts even if it does not contain the evidence sentence.
- **No comparison.** These numbers say nothing about dense, hybrid, reranked or graph retrieval. No such run was made.
