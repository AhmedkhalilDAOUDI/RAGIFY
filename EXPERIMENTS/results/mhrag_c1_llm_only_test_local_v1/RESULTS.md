# MultiHop-RAG test_gen: C1 (no retrieval) vs C5 and C6, local models

C1 answers each question with no retrieved passages, using the product's `llm_only` mode unchanged: prompt "Answer the question using your general knowledge. State uncertainty where appropriate.", one call, 2,048-token cap. C5 and C6 answers are the existing ones from `../mhrag_c5_vs_c6_test_local_v1/test_gen/`. No paid or hosted model calls.

## Setup

- **Questions:** the same 400 test_gen questions as the C5/C6 run (100 each of comparison, inference, temporal and null).
- **Generator:** the same Qwen 3.5 9B Uncensored Q8_0 on the RTX through Ollama, temperature 0, thinking off, 8,192-token context. The script refuses to run unless the digest matches the C5/C6 run (`c10dd385a53a…`).
- **Scoring:** identical to the C5/C6 run (`evaluation.report.generation_metrics`: the reference answer must appear in the reply, and yes/no gold is compared with the first yes/no word). Technical failures count as wrong.
- **Run:** 400/400 answers, 0 transport errors; 14 replies hit the 2,048-token cap (13 null, 1 inference).

## Answerable questions (n = 300, pre-specified comparison)

| Arm | Correct | Comparison | Inference | Temporal |
| --- | ---: | ---: | ---: | ---: |
| C1 no retrieval | 200/300 (66.7%) | 59/100 | 84/100 | 57/100 |
| C5 hybrid + rerank | 208/300 (69.3%) | 54/100 | 96/100 | 58/100 |
| C6 GraphRAG | 203/300 (67.7%) | 55/100 | 97/100 | 51/100 |

Paired, exact two-sided McNemar:

| Comparison | Only retrieval arm correct | Only C1 correct | p |
| --- | ---: | ---: | ---: |
| C5 vs C1 | 25 | 17 | 0.28 |
| C6 vs C1 | 28 | 25 | 0.78 |

On the pre-specified measure, retrieval did not significantly beat no retrieval.

## Why: split by answer form (exploratory, chosen after seeing the results)

| Answer form | n | C1 | C5 | C5 vs C1 (b / c, p) | C6 | C6 vs C1 (b / c, p) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Named entity | 120 | 102 | 113 | 13 / 2, p = 0.0074 | 114 | 14 / 2, p = 0.0042 |
| Yes/no | 180 | 98 | 95 | 12 / 15, p = 0.70 | 89 | 14 / 23, p = 0.19 |

b = only the retrieval arm correct, c = only C1 correct. The p-values are unadjusted and the split was not planned, so they are exploratory.

- **Named-entity questions:** retrieval helps. C5 and C6 each fix 13–14 questions C1 gets wrong and lose only 2.
- **Yes/no questions** (94 comparison, 86 temporal): every arm is close to a coin flip (C1 54%, C5 53%, C6 49%). Retrieval does not help here in this setup; the bottleneck is the answer step, not retrieval.

## Caveats

- **The model may already know the answers.** MultiHop-RAG is built from late-2023 news, and the generator was released well after that. Many named-entity answers (Google, OpenAI, Sam Bankman-Fried) can be answered from memory, which inflates C1.
- **The scorer favours long replies.** C1's median reply is 349 words, against 159 for C5 and 164 for C6. Substring matching gives a long reply more chances to contain the reference: for example, a C1 reply naming "YouTube (owned by Google)" counts as correct for the gold answer "Google".
- **Null questions are not comparable.** The C1 prompt has no abstention rule, so C1 never answers INSUFFICIENT_EVIDENCE: 0/100 correct abstentions, against 62/100 (C5) and 60/100 (C6).

## Files

- `gen_c1.py`: the run (resumable; checks the generator digest).
- `aggregate_c1.py`: scoring, paired tests and the answer-form split; writes `c1_aggregate.json`.
- `test_gen/config.json`: run settings.
- `test_gen/raw.jsonl` (the 400 answers) is kept locally, like the C5/C6 answers: it quotes MultiHop-RAG questions and model output at length.
