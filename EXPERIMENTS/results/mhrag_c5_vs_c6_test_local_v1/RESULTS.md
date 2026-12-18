# MultiHop-RAG test split: C5 vs C6 with local models

C5 is hybrid retrieval (BM25 + dense, reciprocal rank fusion) with a reranker. C6 is C5 plus graph expansion. Both use the product's `RagPipeline` unchanged; only the embedding model and the reranker are swapped for local stand-ins. No paid or hosted model calls were made.

## Setup

- **Data:** MultiHop-RAG (Tang & Yang, 2024, arXiv:2401.15391; ODC-BY 1.0). 609 articles, 7,485 chunks, frozen test split.
- **Retrieval:** all 2,105 test questions × 3 arms (hybrid without reranker, C5, C6), top 8, 0 technical failures.
- **Answers:** a stratified subset of 400 test questions (100 per type: comparison, inference, temporal, null), answered by C5 and C6 (800 answers, 0 pipeline errors).
- **Models (Ollama on the RTX desktop):**
  - embeddings: `all-minilm:22m`
  - reranker: `Qwen3-Reranker-0.6B` Q8_0, scored as P(yes) / (P(yes) + P(no))
  - answers: `Qwen3.5-9B-Uncensored` Q8_0, temperature 0, thinking off, 8,192-token context

  Digests are in `test/run_manifest.json` and `test_gen/config.json`.
- **Graph:** the finished 15 Dec 2026 graph in Neo4j (DeepSeek extraction, 609/609 documents), read only. Settings: 5 seeds, 10 graph chunks, up to 2 reserved graph slots in the top 8.
- **Statistics:**
  - Retrieval: paired percentile bootstrap CIs and a two-sided paired sign-flip test (10,000 resamples, seed 20261202). Holm correction over Recall@8 and nDCG@8, and separately per metric across the three question types.
  - Answers: exact two-sided McNemar test.

## Retrieval (n = 2,105)

| Metric | Hybrid | C5 | C6 | C6 − C5 [95% CI] | p (Holm) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Recall@8 | 0.686 | 0.796 | 0.770 | −0.027 [−0.033, −0.021] | 0.0002 |
| nDCG@8 | 0.641 | 0.761 | 0.746 | −0.014 [−0.018, −0.011] | 0.0002 |
| Hit@8 | 0.968 | 0.996 | 0.992 | −0.004 [−0.008, −0.001] | 0.032 (unadjusted) |
| MRR@8 | 0.777 | 0.871 | 0.870 | −0.001 [−0.002, 0.001] | 0.35 (unadjusted) |

On Recall@8, C6 was better on 73 questions, C5 on 222, and 1,810 were ties.

By question type, the Recall@8 difference is:

| Question type | n | Recall@8 difference | Holm p |
| --- | ---: | ---: | ---: |
| Comparison | 806 | −0.026 | 0.0003 |
| Inference | 766 | −0.031 | 0.0003 |
| Temporal | 533 | −0.021 | 0.0003 |

The graph put 963 documents into the top 8 that neither C5 nor plain hybrid had, spread over 833 questions. Only 47 of them were gold. On 232 questions it displaced a gold document that C5 had kept (239 gold documents in total).

![Retrieval: three arms with 95% CIs, and C6 − C5 by question type](fig_mhrag_c5_c6_retrieval.png)

## Answers (400 questions)

| | C5 | C6 | Exact McNemar p |
| --- | ---: | ---: | ---: |
| Correct, answerable questions (n = 300) | 208 | 203 | 0.36 (C6 only 7, C5 only 12) |
| Comparison (n = 100) | 54 | 55 | |
| Inference (n = 100) | 96 | 97 | |
| Temporal (n = 100) | 58 | 51 | |
| Correct abstentions, null questions (n = 100) | 62 | 60 | 0.77 (C6 only 5, C5 only 7) |
| Answerable questions refused | 0 | 0 | |
| Answers that ran out of tokens (counted as wrong) | 8 | 9 | |
| Citation precision / recall | 0.716 / 0.735 | 0.734 / 0.729 | |

![Answers: C5 vs C6 by question type and on null questions](fig_mhrag_c5_c6_answers.png)

## Conclusion

On this benchmark, with these local models, graph expansion lowers retrieval quality compared with C5. The drop is small (about 2.7 points of Recall@8) but significant overall and in every question type. Most documents the graph adds are not gold, and its reserved slots push out gold documents the reranker had kept. Answer accuracy and abstention show no significant difference between C5 and C6. The answer subset is powered only for large effects.

## Caveats

- **Local stand-ins, not the production models.** The production embedding and reranker are NVIDIA-hosted. all-MiniLM truncates long chunks, and the 0.6B reranker is a different model. The hosted run on the same split reached C5 Recall@8 0.826, so only the C5−C6 gap within this run is a fair comparison, and the local reranker may change its size.
- **The graph is the 15 Dec DeepSeek extraction, used read only.** It holds 29,414 entities, 50,705 entity-to-entity links and 66,945 passage-to-entity links.
- **A separate significance test.** This comparison is not part of the protocol's original family of four Holm-corrected comparisons. Here the correction covers only the metrics and types listed above.
- **Source tree.** The run used the local source tree (its digest is in `run_manifest.json`). The published `RAG/CODE` has since added a full-context demo mode and a broader abstention check. The fusion, reranking and graph-expansion code used here is unchanged.
- **Answer grading is automatic.** It uses the repository's `generation_metrics`. A blind human audit of 50 answers agreed with it on 43 (86%, 95% CI 74% to 93%); the auto-scorer passed 36 and the human 37, so the answer accuracy above is close but not exact. See [human_audit/AUDIT_RESULTS.md](human_audit/AUDIT_RESULTS.md).

## Files

- **Scripts:**
  - `run.py`: retrieval
  - `gen.py`: answers
  - `aggregate.py` and `gen_aggregate.py`: statistics
  - `make_charts.py`: figures
- **Results:**
  - `test/`: `aggregate.json`, `paired_stats.json`, `run_manifest.json`, `config.json`
  - `test_gen/`: `gen_aggregate.json`, `config.json`
  - `smoke_dev20/`: the 20-question dev smoke check
- **Not published:** the per-question raw rankings (19 MB), graph traces (5 MB) and generated answers (11 MB) stay local. The ODC-BY licence would allow sharing them with attribution; they are left out only to keep the repository small. The aggregation scripts regenerate everything here from them.
