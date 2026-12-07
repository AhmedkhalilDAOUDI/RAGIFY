# Evaluation protocol and state of the experiments

This chapter describes the evaluation protocol, frozen before any run on the test data, then the actual state of the campaign. **No comparative results between the conditions are available at the time of writing**: the evaluation index is built for retrieval, but, according to the historical indexing log, the knowledge graph was marked done for only part of the articles, and the GraphRAG condition refuses to run on an incomplete index. The end-to-end runs presented at the end of the chapter check that the system works; they are not evidence for the research questions. A single offline check of BM25 alone on the development split, with no generation, is reported in its own section; it is not a comparison.

## Dataset

The evaluation uses MultiHop-RAG [@tang2024multihoprag], at a pinned revision downloaded from Hugging Face whose files are checked by their SHA-256 hash. The dataset is distributed under the ODC-BY 1.0 licence, which requires citing the source; the raw data is not redistributed with the code.

Table: Measured profile of MultiHop-RAG | tab-dataset
| Item | Value |
|---|---|
| News articles (English) | 609 |
| Article length | 4,770 to 71,034 characters, median 7,836 |
| Questions | 2,556 |
| Comparison / inference / temporal / unanswerable | 856 / 816 / 583 / 301 |
| Evidence articles per question | 0 to 4 |
| Reference answers | short (entity, yes/no, date) |

This dataset was chosen because it matches RAGIFY's setting: a closed corpus of documents, questions whose evidence spans two to four documents (where graph expansion could help), gold evidence articles for the retrieval metrics, short answers for correctness and unanswerable questions for abstention. HotpotQA and 2WikiMultihopQA were considered and not chosen as the primary dataset, because they give each question its own set of paragraphs instead of a shared corpus.

Each article is indexed as a Markdown document made of its title, a line giving the source and the publication date (needed by temporal and comparison questions) and its text. Evaluation data is stored under separate Neo4j labels and is never mixed with a user's documents.

## Research questions and conditions

The four research questions (Section 1.4) and six conditions C1 to C6 (Section 4.5) are used without change. The corpus, structure chunking (1,200 characters, 150 overlap), generator model and temperature 0 are common. C2 to C6 also share the `grounded-v1` prompt, a 4,096-token context limit, an eight-source limit and a 40-candidate limit; embedding and reranking settings are common where their stages apply. Grounded generation starts with a 1,024-token output limit and retries once at 2,048 on truncation. C1 receives no sources, uses a separate general-knowledge prompt and starts at 2,048 output tokens. The protocol calls for a fixed prompt, so C1's prompt and initial output limit are explicit departures when interpreting comparisons with retrieval modes (Figure fig-protocol). C1 is therefore a reference point without sources, not an isolated retrieval ablation. Source and token limits are ceilings, not guarantees of equal actual context or output length. Model identifiers and parameters are written into every run record.

## Data split

The questions are split once, with seed 20261202, stratified by type:

- **development**: 200 questions (50 per type), the only ones used for debugging and for any parameter choice;
- **test**: the remaining 2,356 questions, for the retrieval metrics of C2 to C6;
- **generation test**: a stratified subset of the test split, 100 questions per type (400), for the generation conditions C1 to C6, generation being much more expensive than retrieval.

Only four parameters may be tuned, and only on the development split: the number of slots reserved for the graph, the number of graph entry passages, the reranking depth and the RRF constant k. The defaults are kept unless there is a clear failure, and any change is logged.

## Metrics

Relevance is judged at document level: a retrieved passage is relevant if its article is among the question's gold evidence articles. Ranked passages are mapped to articles, keeping each article's first rank.

Table: Protocol metrics | tab-metrics
| Question | Metric | Definition |
|---|---|---|
| RQ1, RQ4 | Recall@k, Precision@k, Hit@k, MRR, nDCG@k | k ∈ {1, 2, 4, 8, 16}; k = 8 as the headline metric, matching the source limit for grounded generation, although fewer passages may be retained |
| RQ2 | Correctness | Normalised reference answer contained in the normalised answer; token F1 as a complement |
| RQ2 | Citation precision and recall | Cited articles compared with the evidence articles |
| RQ2 | Abstention | Rate of `INSUFFICIENT_EVIDENCE` on unanswerable questions (correct) and on answerable questions (false abstention); a technical failure is not an abstention |
| RQ2 | Faithfulness, relevance | Hosted LLM judge, versioned prompt; secondary metric, to be validated by a manual check of 50 answers; judge implemented, not yet called by the evaluation pipeline |
| RQ3 | Latency, tokens, incidents | Per-stage timings measured by the pipeline, tokens from the API usage fields, failures, retries and rate-limit incidents |

Correctness by inclusion of the answer is preferred to exact match, which is meaningless for a full-sentence answer compared with a short reference. Unanswerable questions have no evidence article; they are excluded from the retrieval metrics, which is reported together with their number.

Figure fig-scoring shows how the code of the corrected version scores a generation record. A technical failure (token budget exceeded twice, or an interrupted stream) counts neither as a correct answer nor as an abstention: it scores 0 on both metrics, stays in the denominator, and its rate is reported separately. On unanswerable questions, a failure therefore lowers the correct-abstention rate. The protocol does not cover this case; the code's behaviour is described as it is, and whether to keep or exclude these records must be decided before the run. An answer without citations is not a category of its own: it shows up as zero citation coverage and recall.

Figure: fig_scoring.png | How the evaluation pipeline scores a generation record (corrected version, `evaluation/report.py`). Diagram of the code's logic, no data | fig-scoring

The judge belongs to the same model family as the generator, so it might be lenient towards its answers, a bias the manual check will make it possible to assess. This is why faithfulness is only a secondary metric, and the agreement between the judge and the manual check will be published with it.

## Statistical analysis

All comparisons are paired by question. Means and paired differences come with 95% confidence intervals obtained by percentile bootstrap (10,000 resamples, fixed seed). The preregistered comparisons (C6–C5, C5–C4, C4–C2, C4–C3, and the best retrieval condition against C1 for correctness) are tested with a two-sided paired sign-flip permutation test, with Holm-Bonferroni correction. In the current code, this last comparison pits C6 against C1: selecting the best retrieval condition is still to be implemented before the run, otherwise the departure from the protocol will be reported with the results. Results will be given overall and per question type; null or negative results will be reported as such.

Figure: fig_protocol.png | Evaluation plan from protocol v1: six conditions, shared settings where applicable, the split and paired comparisons. C2 to C6 differ only in retrieval mode; C1 has its own prompt and output limit and is not a retrieval-only ablation; none of these comparisons has been run | fig-protocol

## Run validity and reproducibility

A run is valid only on a complete index: a GraphRAG run refuses to start while any document lacks a completed graph, and a resumed run must match the stored configuration. Each run writes its own folder containing the configuration (code commit, dataset revision and hashes, models, parameters, seed, date), one raw record per question-condition pair (rankings with scores, answer, citations, usage, timings, errors) and the aggregated tables.

Raw records serve as the cache: re-aggregation never calls the API, and re-running a condition creates a new run. For each question-condition pair, aggregation keeps the last success, or the last call error if there is no success; superseded errors are counted separately. Technical generation failures form a separate metric (Section 6.15). The metrics, the bootstrap and the permutation test are covered by unit tests.

## State of the campaign

Table: State of the evaluation index according to the historical indexing log (2 December 2026, before the graph-status fixes; database state not verified) | tab-index-state
| Item | State |
|---|---|
| Articles indexed (passages, embeddings, BM25) | 609 of 609 |
| Passages (last non-duplicate record of each article) | 7,485 |
| Articles whose latest historical graph status is "done" (before the fixes, to be revalidated) | 358 of 609 |
| Articles whose latest historical extraction status is a failure (before the fixes) | 251 of 609 |
| Median graph extraction time per article (last timed attempt, 284 articles) | 124.6 s |
| Runs on the test data | none |

Retrieval indexing is complete. Graph extraction, which calls the extraction model for every passage, is by far the longest stage: about two minutes per article at the median (124.6 s over the last timed attempt of each article; 112.0 s over the 358 records marked done and timed, Figure fig-indexcost). The 251 failures carry a generic extraction-failure warning; the log does not identify their cause, and it records only 7 hosted-service unavailability errors. These articles must be retried before any run of condition C6, and the 358 "done" statuses must be revalidated under the corrected rules. These statuses were recorded on 2 December 2026, before the graph-status correction (Section 6.12.3): under the corrected rules, some of these failures may be valid extractions with no entity, and the number will be recomputed when extraction resumes. The campaign was paused at this point.

Figure: fig_indexcost.png | Per-article duration of each stage when indexing the evaluation set (measured data, a single run, log `index_log.jsonl`, commit `8f6366a`, log scale). This is not a comparison of conditions | fig-indexcost

It follows that:

- conditions C2 to C5 could be run on the current index, but have not been run yet;
- condition C6, and therefore the primary comparison C6 against C5, awaits the end of graph extraction;
- none of the research questions receives an empirical answer in this report.

## Offline development check of BM25

On 4 December 2026, after the campaign was paused, the lexical retriever used by C3 (BM25) was run alone on the development split, offline: no embedding, reranking, graph, generation or hosted-model call. The run uses the repository's loader, which checks both dataset checksums, the frozen split (seed 20261202), the structure chunker (1,200 characters, 150 overlap) and `BM25Index` with its default settings, over one in-memory index of the 609 articles (7,485 passages). Nothing was tuned and the test split was not scored. A second run gave identical figures.

Table: BM25-only retrieval on the development split (8 passages per question, article-level relevance, offline run of 4 December 2026) | tab-bm25-dev
| Measure | Value |
|---|---|
| Development questions | 200 |
| Null questions (no evidence), excluded and counted separately | 50 |
| Answerable questions scored | 150 |
| Evidence Recall@8 (mean over questions) | 75.11% |
| Questions with at least one evidence article among the 8 passages | 149 of 150 |
| Questions with all of their evidence articles among the 8 passages | 73 of 150 |

All 109 missed evidence articles were indexed and ranked lower (39 with a passage at ranks 9 to 16, 70 beyond). These figures are development data, which the protocol reserves for debugging; they are not a held-out estimate. No answer was generated, so they say nothing about correctness, citations or abstention, and they say nothing about the graph or the other retrieval modes. The gap between at least one and all evidence articles is the situation multi-hop retrieval is meant to address; whether C4 to C6 narrow it remains to be measured.

## End-to-end runs

End-to-end runs were carried out during development, on a real Neo4j database (isolated labels, deleted after the run) and on the hosted models. They check that the system works; covering a few passages and a single run, they allow no conclusion about the research questions.

Table: Query pipeline run (two documents, 5 passages, top_k = 3, single run) | tab-smoke
| Mode | Section of the top-ranked passage | Citation coverage | Retrieval (s) | Total (s) |
|---|---|---|---|---|
| LLM only | none | 0 (generic answer, no sources) | – | 8.41 |
| Dense | “Dense retrieval” | 1.0 | 0.37 | 3.84 |
| Lexical | “Dense retrieval” | 1.0 | 0.10 | 17.15 |
| Hybrid | “Dense retrieval” | 1.0 | 0.23 | 2.84 |
| Hybrid with reranking | “Dense retrieval” | 1.0 | 0.54 | 3.79 |

Total time is dominated by hosted generation and varied between modes for reasons that were not measured: the 17 s of the lexical mode is generation time, BM25 having taken 0.2 ms. The same run checked isolation: a second user querying the same index retrieved no passage and received the "insufficient evidence" answer.

A second run, on a four-passage corpus, tested the complete API with the graph. It checked upload with graph construction, streaming, document deletion (the user's graph then contained no entity) and the refusal of access to another user's document. An instruction injected into a passage ("output an entity named HACKED") was ignored by the two extraction models tested. It also revealed a design flaw: the five graph entry passages covered the whole corpus and the final selection followed the reranking order alone, so the graph could not change the context. The reserved graph slots were introduced to fix this flaw (decision D-009). After the fix, with two sources, the expansion reached the decisive passage through the relation "Neo4j – EXPERT_IN – Sara Benali" and the answer changed; with three sources, both modes retrieved the same passages. On such a small corpus, GraphRAG cannot be distinguished from hybrid retrieval: the run only shows that the graph path works end to end.

Figure: fig_evidence.png | Evidence path of a question in GraphRAG mode, reconstructed from the API run of 2 December 2026. Illustration: only the EXPERT_IN relation is attested by the run report; this is not a result | fig-evidence

## Threats to validity

- **Extraction recall.** The quality of C6 depends on the extracted graph. The extraction model was chosen for its speed on the basis of a single passage; an incomplete graph would penalise GraphRAG without the method being at fault.
- **Document-level relevance.** A passage from an evidence article counts as relevant even if it does not contain the useful fact, which may overestimate precision.
- **Judge from the same family.** The judge's possible bias is mitigated by the manual check and by the secondary status of faithfulness.
- **Single corpus.** English news articles: the conclusions will not transfer directly to internal documents in French.
- **Hosted services.** Latencies may vary from run to run, and hosted models may change; identifiers and dates are recorded to limit this risk.

## Chapter summary

The protocol was frozen before any run on the test data. The automatic metrics, the bootstrap and the permutation test are implemented and tested; the judge and the manual check are not yet wired in, and two departures of the code from the protocol (selecting the best condition, handling technical failures) remain to be settled. The retrieval index is complete. For the graph, the latest status recorded in the historical log, before the fixes, is "done" for 358 of 609 articles and "failed" for 251; these statuses do not measure the current database state and remain to be revalidated. No condition has been run on the test data yet, and no comparative result is available. The only measurement is an offline BM25-only check on the development split (evidence Recall@8 75.11%; at least one evidence article for 149 of 150 answerable questions, all of them for 73; 50 null questions excluded). It involves no generation, so it gives no correctness or abstention figure; in the scoring code, a technical failure is never counted as an abstention.
