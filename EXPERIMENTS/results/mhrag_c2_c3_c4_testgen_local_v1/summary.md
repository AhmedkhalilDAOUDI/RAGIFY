# MultiHop-RAG C1–C6 with local models: C2 dense, C3 BM25, C4 hybrid RRF added

C2/C3/C4 were run on the same questions with the same local setup as C1 (`../mhrag_c1_llm_only_test_local_v1`) and
C5/C6 (`../mhrag_c5_vs_c6_test_local_v1`); those folders were only read. `run_c234.py` reuses that run's `LocalStore`
(all-minilm:22m chunk vectors, exact cosine) and `LocalChatNim` (Qwen 3.5 9B Uncensored Q8_0, digest c10dd385a53a,
temperature 0, thinking off, num_ctx 8192) unchanged, inside the product's `RagPipeline` with default settings
(BM25 k1 1.2 b 0.75, RRF k 60, top 8, 40 candidates, prompt grounded-v1, context budget, citation retry). No reranker,
no graph. Embedding digest 1b226e2802db; commit 6ce3bd5; RAG/CODE source digest b011cd704927; MultiHop-RAG revision
71ac0d0 with file SHA-256s in `*/config.json`. Started 2026-12-18 21:18 UTC.

Checks: C4's top 8 equals the C5/C6 run's recorded hybrid ranking on 2,105/2,105 questions; the scorer reproduces
C1 200, C5 208 and C6 203 (and their by-type and answer-form splits). 0 technical failures in 6,315 retrieval rows and
1,200 answer rows. `aggregate_c1_c6.py` -> `summary.json`. Rows of all three arms are in one `raw.jsonl` per stage,
keyed by `mode` (dense = C2, sparse = C3, hybrid = C4); both raw files stay local (answer rows hold publisher text).

## Retrieval, 2,105 answerable test questions (document level)

| | Recall@8 | nDCG@8 | Hit@8 | MRR@8 |
|---|---|---|---|---|
| C2 dense (all-minilm) | 0.5862 | 0.5434 | 0.9059 | 0.6852 |
| C3 BM25 | 0.7255 | 0.6889 | 0.9800 | 0.8248 |
| C4 hybrid RRF | 0.6859 | 0.6414 | 0.9682 | 0.7768 |
| C5 hybrid + rerank | 0.7962 | 0.7607 | 0.9962 | 0.8705 |
| C6 GraphRAG | 0.7696 | 0.7464 | 0.9919 | 0.8699 |

With the 22M-parameter local embedder, dense retrieval is weak and fusing it with BM25 (C4) scores below BM25 alone.

## Answers, 400 test_gen questions

| | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| Answerable correct /300 | 200 (66.7%) | 172 (57.3%) | 198 (66.0%) | 185 (61.7%) | 208 (69.3%) | 203 (67.7%) |
| Comparison /100 | 59 | 36 | 51 | 46 | 54 | 55 |
| Inference /100 | 84 | 91 | 95 | 93 | 96 | 97 |
| Temporal /100 | 57 | 45 | 52 | 46 | 58 | 51 |
| Named-entity /120 (exploratory) | 102 | 104 | 111 | 106 | 113 | 114 |
| Yes/no /180 (exploratory) | 98 | 68 | 87 | 79 | 95 | 89 |
| Null refused /100 | 0* | 73 | 64 | 69 | 62 | 60 |
| False refusals /300 | 0 | 6 | 0 | 0 | 0 | 0 |
| Token-cap hits (of 400) | 14 | 11 | 12 | 12 | 8 | 9 |
| Transport errors | 0 | 0 | 0 | 0 | 0 | 0 |
| Citation precision / recall | n/a | 0.598 / 0.541 | 0.687 / 0.656 | 0.658 / 0.636 | 0.716 / 0.735 | 0.734 / 0.729 |
| Median reply, words | 349 | 192 | 182 | 173 | 159 | 164 |

*C1's prompt has no abstention rule. Token-cap hits and failures count as wrong. Citation metrics: answerable questions.

## Paired exact McNemar on the 300 answerable questions (two-sided)

| Test | only first / only second correct | p | Holm (7 tests) |
|---|---|---|---|
| C5 vs C4 (rerank) | 36 / 13 | 0.0014 | **0.0098** |
| C4 vs C2 | 32 / 19 | 0.092 | 0.37 |
| C4 vs C3 | 19 / 32 | 0.092 | 0.37 |
| C2 vs C1 | 32 / 60 | 0.0046 | **0.028** |
| C3 vs C1 | 31 / 33 | 0.90 | 0.90 |
| C4 vs C1 | 28 / 43 | 0.096 | 0.37 |
| C6 vs C4 | 33 / 15 | 0.013 | 0.067 |

Exploratory split by gold-answer form (chosen after the C1 results; unadjusted p): named-entity, C5 vs C4 8/1
(p = 0.039), C6 vs C4 9/1 (p = 0.022), C3 vs C1 13/4 (p = 0.049); yes/no, C2 vs C1 19/49 (p = 0.0004), C4 vs C1 17/36
(p = 0.013), C5 vs C4 28/12 (p = 0.017). All pairs are in `summary.json`.

## Reading

Reranking is the only retrieval step with a significant answer gain after Holm (C5 vs C4, 36/13). No retrieval arm
beats C1 significantly; dense-only C2 is significantly worse than no retrieval (60/32), and its loss is almost all on
yes/no questions (68/180 against C1's 98). Answer accuracy follows retrieval quality across C2 < C4 < C3 < C5, with
C6 between C4 and C5. Local stand-in models throughout; the hosted C5 Recall@8 was 0.826. Single run, temperature 0.

## For reference only: C2 if refusals counted as correct (not used here; that rule is applied only to the gpt-6-luna ablation)

Only C2 changes, because it is the only arm with refusals on answerable questions (6, of which the auto scorer had
already passed 3): C2 175/300 (comparison 36, inference 91, temporal 48; named-entity 105/120, yes/no 70/180).
C4 vs C2 becomes 32 / 22 (p = 0.22); C2 vs C1 becomes 33 / 58 (p = 0.0115). Holm over the same 7 tests: C5 vs C4
0.0098, C2 vs C1 0.069, C6 vs C4 0.069 (Holm takes the running maximum), the rest >= 0.37. Exploratory yes/no C2 vs C1: 20 / 48 (p = 0.0009).
