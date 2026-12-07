# BM25 miss analysis at k = 8, frozen dev split, 4 December 2026

Aggregate counts only. No question text, URLs or per-question rows are stored. This is a development diagnostic of the BM25 retriever on the 200 dev queries. It is not a test result and not a comparison.

## Command and evidence

From `RAG/CODE`, with an empty environment; the script also removes credential-like variables and blocks sockets itself:

```bash
env -i HOME="$HOME" PATH="$PATH" python3 -I -B ../../EXPERIMENTS/Offline_BM25_Development_20261204/miss_analysis/run_miss_analysis.py
```

- Exit code 0, 6.3 s.
- The script re-derives Recall@8 = 0.7511 and Hit@8 = 0.9933 and asserts they equal `../results.json`; the assertion passed.
- `../results.json` and `../run_bm25_dev.py` have the same SHA-256 before and after the run.
- The setup is identical to the original run: checksummed dataset, seed 20261202 dev split, production ingest and structure chunker (1,200/150), `BM25Index()` defaults, and the repository tokenizer.

## Denominators

- **Dev queries:** 200.
- **Null queries:** 50, excluded (no evidence).
- **Answerable queries:** 150.
- **Evidence URLs:** 390; 281 found in the top 8 chunks, **109 missed**.
- **Chunks indexed:** 7,485.

Micro recall (281/390 = 0.721) is lower than the reported macro Recall@8 (0.751) because questions with more evidence articles miss more of them.

## Missed evidence URLs at k = 8, by the best rank of any of the article's chunks

| Category | All | Comparison | Inference | Temporal |
|---|---|---|---|---|
| Best chunk at rank 9–16 | 39 | 5 | 23 | 11 |
| Best chunk at rank 17 or later (positive score) | 70 | 10 | 41 | 19 |
| No lexical overlap with the question | 0 | 0 | 0 | 0 |
| Missing from the corpus, unindexed or no chunks | 0 | 0 | 0 | 0 |

For the 70 late misses, the best rank is 17 at minimum, 33.5 at the median and 443 at maximum, out of 7,485 chunks.

**Ties.** BM25 orders by score, then by chunk ID. None of the 109 missed articles has a best chunk whose score equals the rank-8 score, so the tie-break did not cause any miss at the cutoff. Ties at the rank-16 boundary were not examined.

**No-overlap check.** Any article placed in that category is verified with the tokenizer to share no token with the question. The category is empty.

## Questions at k = 8

| | Complete (all evidence) | Partial (at least one, not all) | No hit |
|---|---|---|---|
| **All (150)** | **73** | **76** | **1** |
| Comparison (50) | 37 | 13 | 0 |
| Inference (50) | 9 | 40 | 1 |
| Temporal (50) | 27 | 23 | 0 |
| 2 evidence articles (81) | 58 | 23 | 0 |
| 3 evidence articles (48) | 13 | 34 | 1 |
| 4 evidence articles (21) | 2 | 19 | 0 |

Hit@8 = 0.993 says that almost every question gets at least one evidence article. Only 73 of 150 (48.7 %) get the complete evidence set in their 8 chunks. Incompleteness rises with the number of evidence articles and is concentrated in inference questions.

## What this changes for later evaluation

- Report evidence completeness (all gold articles retrieved) alongside Hit@k and Recall@k. On this split, Hit@8 hides that half the questions lack part of their evidence.
- Every miss is a ranking miss, not a coverage problem: no evidence article is missing from the index, and none lacks lexical overlap. The 39 misses at chunk ranks 9–16 explain the gain from k = 8 to k = 16 in the original run. 70 lie deeper.

## What this does not change

- No parameter is retuned. BM25 settings, chunking and k = 8 stay as they are, and the protocol is not edited. Adding completeness as a reported metric would need a logged protocol amendment before any test-split result is seen.
- These are development numbers only and say nothing about held-out performance.
- They say nothing about dense, hybrid, reranked or graph retrieval. In particular, they do not show that the graph condition would recover these misses.

## Limitations

- 150 queries, 50 per type, with no confidence intervals.
- Relevance is article-level. "Best chunk rank" is the rank of the article's best-scoring chunk, not proof that this chunk holds the evidence sentence.
- One in-memory index over the 609 evaluation articles, not the Neo4j index, and not the full `RagPipeline` query path.
