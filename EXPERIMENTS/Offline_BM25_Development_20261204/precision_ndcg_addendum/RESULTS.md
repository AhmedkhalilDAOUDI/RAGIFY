# Addendum: precision and nDCG for the 4 December BM25-only dev run

This uses the same corpus, dev split (seed 20261202), BM25 defaults, chunking and relevance rule as `../RESULTS.md`, with zero provider calls. As a check, Recall and MRR were recomputed and match `../results.json` exactly. The run covers 150 answerable dev queries, with 2.6 relevant articles per query on average.

| k | Recall | MRR | nDCG | Precision (articles) | Precision (chunks) |
|---|---|---|---|---|---|
| 8 | 0.751 | 0.839 | 0.704 | 0.234 | 0.474 |
| 16 | 0.842 | 0.840 | 0.744 | 0.133 | 0.375 |

nDCG@8 by type is 0.796 for comparison, 0.578 for inference and 0.737 for temporal queries.

- **Precision (articles)** follows the protocol rule. Distinct relevant articles in the list are divided by k. With 2.6 relevant articles and k = 8, its ceiling is about 0.33, so low values are expected.
- **Precision (chunks)** is the share of the k retrieved chunks that come from a relevant article.
- These figures cover BM25 only, on development data. They are not the full pipeline, and they are not test-split figures.
