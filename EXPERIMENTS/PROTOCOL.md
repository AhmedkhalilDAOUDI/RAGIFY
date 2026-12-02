# Evaluation protocol (v1, frozen before any test-set run)

Status: draft v1, 2026-12-02. Changes after the first test-set run are recorded in the changelog at the end and must
not be motivated by test-set results.

## Research questions
- RQ1 Retrieval. On multi-hop questions over a closed corpus, how do dense retrieval, BM25, hybrid RRF fusion,
  hybrid + cross-encoder reranking, and hybrid + reranking + knowledge-graph expansion (GraphRAG) compare in recovering
  the gold evidence documents?
- RQ2 Generation. Does better retrieval translate into more correct, better-cited, more faithful answers than an LLM
  without retrieval, with the generator and prompt held fixed? Does the system abstain on unanswerable (null) questions?
- RQ3 Cost. What latency and token cost does each stage add (embedding, reranking, graph expansion, generation)?
- RQ4 Sensitivity (secondary). How sensitive is retrieval quality to top-k (all retrieval conditions) and to chunk size
  (non-graph conditions only, because re-extracting the graph per chunk size is too costly)?

## Conditions (D-004)
C1 llm_only · C2 dense · C3 sparse (BM25) · C4 hybrid (RRF, k = 60) · C5 hybrid_rerank · C6 graphrag.
Fixed across conditions: corpus, chunking (structure strategy, 1,200 characters, 150 overlap), embedding model, reranker,
generator model and prompt (`grounded-v1`), context budget, top_k = 8 sources, candidates = 40, temperature 0.
Model identifiers and parameters are written into every run record. Primary comparison: C6 vs C5 (does the graph add
anything over the strongest non-graph pipeline); secondary: C5 vs C4 (reranking), C4 vs C2/C3 (fusion), C2-C6 vs C1.

## Data and splits
MultiHop-RAG (EXPERIMENTS/DATASETS.md). Each article is indexed as one Markdown document:
`# <title>` + a line `Source: <source>. Published: <published_at>.` + body (source/date are part of the article
record and are needed by temporal and comparison questions; identical for all conditions).
Queries are split once with seed 20261202, stratified by question type:
- dev: 200 queries (50 per type) — the only data used for debugging and any parameter choice.
- test: the remaining 2,356 — retrieval metrics on all answerable test queries (C2-C6).
- test-gen: a stratified subset of the test split, 100 per type (400), for generation conditions C1-C6.
Parameters that may be chosen on dev only: graph_slots, graph_seeds, rerank depth, RRF k. Defaults are kept unless dev
results show a clear failure; any change is logged.

## Metrics
Relevance is document-level: a retrieved chunk is relevant if its article is in the query's gold evidence list.
Ranked chunks are mapped to articles, keeping each article's first rank.
- Retrieval (RQ1, RQ4): Recall@k, Precision@k, Hit@k, MRR, nDCG@k (binary gains), k in {1, 2, 4, 8, 16} with k = 8 as
  the headline (the generator's context size). The headline run retrieves exactly 8 chunks per query, the list the
  generator receives (GraphRAG's reserved graph slots fall inside it); k = 16 comes from a separate sensitivity run with
  16 chunks. Null queries have no gold evidence: excluded from retrieval metrics (counted and reported).
- Runs are valid only on a complete index: GraphRAG runs refuse to start while any document lacks a completed graph,
  and a resumed run must match the stored configuration. Errors are reported per (query, condition) final outcome,
  with superseded failed attempts counted separately.
- Generation (RQ2):
  - Answer accuracy: normalized gold answer contained in the normalized answer (answers are short; exact match against a
    full-sentence answer is not meaningful), plus token F1 for reference. Yes/no answers matched as words.
  - Citation precision / recall against gold evidence articles (from the cited chunk ids).
  - Abstention: on null queries, rate of INSUFFICIENT_EVIDENCE answers (correct); on answerable queries, rate of
    abstention (false abstention).
  - Faithfulness / unsupported-claim rate and answer relevance: LLM judge (NVIDIA-hosted, prompt versioned), applied to
    C2-C6. Bias: the judge belongs to the same model family as the generator; therefore it is a secondary metric,
    validated by a manual check of 50 judged answers (agreement reported).
- Cost (RQ3): per-stage latency from the pipeline's timings (retrieval computation separated from hosted inference
  calls), tokens from the API usage fields, and failures / retries / rate-limit incidents.

## Statistics
Per-query paired comparisons. 95% percentile bootstrap confidence intervals (10,000 resamples, fixed seed) for means and
for paired differences; paired randomization (sign-flip) test, two-sided, for the pre-registered comparisons
(C6-C5, C5-C4, C4-C2, C4-C3, best retrieval condition vs C1 for accuracy), Holm-Bonferroni correction across them.
Results are reported per question type as well as overall. Negative and null results are reported as such.

## Reproducibility and caching
Every run writes `EXPERIMENTS/results/<run_id>/`: config.json (commit, dataset revision and checksums, model ids,
parameters, seed, date), raw.jsonl (one record per query x condition: ranked ids with scores, answer, citations,
usage, timings, errors), and the aggregated tables. Raw records are the cache: re-aggregation never calls the API;
re-running a condition creates a new run. Latency is only reported from live calls.

## Changelog
- v1 (2026-12-02): initial protocol.
