# RAGIFY project history

**Evidence cutoff: 16 December 2026.** This living record combines the engineering history supplied by Claude Code with the thesis evidence synthesis. It reports public-safe aggregate results only; it is not an official benchmark submission or a final thesis.

## Claude Code engineering record

Technical chronology and aggregate results from repository milestones and saved artifacts. Dates are the dates recorded by the project. Local-only evidence and public artifacts are distinguished.

## 1. How to read the numbers

These metrics answer different questions and must not be compared with each other:

| Metric | What it counts | Where it is used |
|---|---|---|
| Exact-ID complete evidence | A question counts only if **every** gold passage ID appears in the top 8. Reported as x/n rows. | AgentEval (this project’s strict passage-ID analysis) |
| Mean Recall@8 | Fraction of gold items found in the top 8, averaged over questions (partial credit). | MultiHop-RAG (document level), AgentEval (passage ID level) |
| Content recall | A gold passage counts as found if any top-8 passage has identical text, whatever its ID. Secondary, diagnostic. | AgentEval only |
| Answer correctness | A graded judgment of the generated answer against the reference. | heldout_v1, heldout_v2, MultiHop-RAG dev |
| Attribution | Every claim in a correct answer is supported by a cited passage. | heldout_v1, heldout_v2 |
| Refusal | On questions with no supporting evidence, the system declines instead of answering. | heldout suites, MultiHop-RAG null questions, demo check |
| Acceptance test | A pass/fail check of the running product (upload, answer, citation, refusal), not a benchmark. | Demo check of 2026-12-16 |

## 2. Timeline

### 2026-12-02: inception and the first full build (one day, about 60 commits)

- Project set up as a PFE (Executive Master, Data Engineering) RAG system with GraphRAG as an evaluated condition,
  not future work (decision D-004, `docs/DECISIONS.md`).
- Decisions recorded the same day (`docs/DECISIONS.md`):
  - D-003: OCR on the hosted `nvidia/nemotron-ocr-v1`, not Tesseract.
  - D-005: Neo4j stores vectors and the graph; BM25 is computed in the backend.
  - D-007: Python and FastAPI for the backend.
  - D-008: the default entity extraction model is `nemotron-3.5-bolt-e4b`.
  - D-009: graph-reached chunks get reserved slots in a fixed-size context.
  - D-006 (model choice) stayed "Proposed", pending experiments.
- Build order on main (git log):
  1. offset-preserving chunker;
  2. NVIDIA NIM client (embeddings, rerank, chat, streaming, OCR) with retries and typed errors;
  3. ingestion (PDF, DOCX, Markdown, TXT, hosted OCR for scanned pages);
  4. fixed, recursive and structure-aware chunking with page provenance;
  5. BM25 with an EN/FR analyzer, plus RRF and min-max fusion;
  6. Neo4j store with per-owner vector isolation;
  7. grounded generation with citation validation;
  8. the LangGraph query pipeline (six modes: dense, sparse, hybrid, hybrid + rerank, GraphRAG, LLM only);
  9. knowledge-graph extraction with evidence validation;
  10. the FastAPI backend with SSE streaming;
  11. the evaluation harness, metrics, paired statistics and report;
  12. the web frontend and the knowledge-graph explorer.
- Evaluation protocol v1 frozen (`EXPERIMENTS/PROTOCOL.md`). It sets four research questions (retrieval, generation,
  cost, sensitivity) and says that changes after the first test run go to a changelog and must not be motivated by
  test results.
- First clean public snapshot of the repository published the same day.

### 2026-12-03: product simplification and evaluation fixes

- Sign-in was removed in one local single-owner build (`5c40c51`); this does not describe authentication on the published lineage.
- Evaluation fixes (`658c38b`):
  - technical generation failures are scored as failed answers, never as abstentions;
  - a graph-extraction retry can no longer erase earlier valid facts.
- The site design was chosen from 28 front-end variants.

### 2026-12-08 to 2026-12-10: academic reset, sealed held-out suite, acceptance work

- 2026-12-08 (D-010): the old report and deck drafts were retired and the report restarted.
- 2026-12-08 (D-011, Proposed): `heldout_v1` becomes development data. A new suite, `heldout_v2`, is written and
  sealed before any run to measure the GraphRAG comparison.
- 2026-12-08: an exact paired McNemar analysis was added for the held-out multi-hop results (`030b017`).
- 2026-12-09: `heldout_v2` authored and frozen (merge `38555cc`); first green CI run recorded (`9250bb2`).
- 2026-12-09: a known limitation was documented: entity names act as identifiers in the graph (`f029638`).
- 2026-12-10: acceptance v3. An independent recheck withheld sign-off on 18 failing tests:
  - 13 checker false passes;
  - 1 false rejection;
  - 4 citation-parser cases.

  They were fixed on a product branch (46/46 checker tests, pipeline suite 248 passed / 21 skipped), which was not
  merged into the deploy line. Source: `.agents/PROJECT_STATE.md`, evidence table.

### 2026-12-14 to 2026-12-15: MultiHop-RAG runs, scope cuts and spending stop

- 2026-12-14: dev retrieval runs and a dev answer-depth test (8 vs 16 passages).
- 2026-12-15: MultiHop-RAG test-split retrieval (2,105 answerable questions, top 8).
- 2026-12-15: a separate GraphRAG graph was built for all 609 MultiHop-RAG articles (609/609). The GraphRAG run on
  the test split was stopped: the hosted reranker kept failing and no further paid calls were approved. The
  pre-registered GraphRAG vs hybrid + rerank comparison on MultiHop-RAG is therefore **open**.
- 2026-12-15: the private ISO 9001 benchmark track was retired. Its files are archived and none of its figures are
  reported (`EXPERIMENTS/RESULTS_SUMMARY.md`, "Excluded work").
- 2026-12-15: paused additional hosted-model spending; the later demo used a separately authorized one-off NVIDIA exception.
- Public repository main updated with CI green (`.agents/DELIVERABLE_CHECKLIST.md`).
- CI: GitHub Actions green on the deploy line, covering unit, Neo4j integration, frontend, end-to-end, Docker and
  secrets checks.

### 2026-12-16: AgentEval, held-out review, demo acceptance

- AgentEval Part I imported offline. A label-free dev/test split was frozen (dev 573, test 1,627), and title routing
  was scored once on test (`37c46ee`).
- MultiHop-RAG offline check of sibling expansion and BM25 title weighting (`50806ad`).
- heldout_v2 blind review and McNemar test recorded (`bbe8ff4`).
- AgentEval duplicate-question diagnostic and content recall (`03a4fe3`); cross-benchmark summary and figures
  (`cc298c3`).
- Second-source rerank tested and rejected; title disambiguation committed with the 698 result (`a272598`,
  `a11d1bb`).
- Retrospective three-way scoring audit (local result, see §4.2).
- Robustness fixes on the product line:
  - the NIM client now retries dropped connections, not only timeouts;
  - Neo4j's memory cap was raised to 1536 MB after its process was killed at the old limit.
- Local demo acceptance check passed 4/4 (`fa901aa`); a labelled reconstruction video was made and the dev headroom
  audit recorded (`2ed83d3`).
- Deployment state: the static frontend is live on Vercel and GitHub Pages. A working hosted backend was not verified; a temporary
  public demo tunnel was stopped on 2026-12-16.

## 3. Architecture as built

- **Ingestion:** validation, PDF/DOCX/MD/TXT parsing and hosted OCR for scanned pages. Duplicate documents are
  detected before parsing, and documents are reindexed when the chunking configuration changes.
- **Chunking:** fixed, recursive and structure-aware strategies, keeping page provenance for citations.
- **Retrieval:**
  - BM25, built in-house and partitioned per owner;
  - dense vectors in a Neo4j HNSW index with an in-index owner filter;
  - RRF fusion;
  - cross-encoder reranking;
  - GraphRAG: an evidence-validated entity/relation graph with chunk provenance, where graph-reached chunks get
    reserved context slots (D-009).
- **Generation:** context selection with deduplication and a token budget, a versioned grounded prompt
  (`grounded-v2-citations` from 2026-12-14), citation parsing and validation, and streaming with one retry.
- **Serving:** FastAPI with SSE streaming, a LangGraph pipeline over six modes, Neo4j in Docker (memory-capped) and a
  static vanilla HTML/CSS/JS frontend.
- **Two settings stay off by default:** `RAGIFY_SIBLING_WINDOW` and `RAGIFY_BM25_TITLE`. They exist on a feature
  branch and are not merged, because both hurt MultiHop-RAG (§4.1).

## 4. Verified results

### 4.1 MultiHop-RAG (public news corpus, 609 articles; protocol v1/v1.1)

- **Split:** made once with seed 20261202: dev 200, test 2,356, of which 2,105 have gold evidence.
- **Test retrieval, document Recall@8 (2,105):**

  | Mode | Recall@8 [95% CI] | nDCG@8 |
  |---|---|---|
  | dense | 0.752 [0.741, 0.764] | 0.702 |
  | BM25 | 0.725 [0.714, 0.737] | 0.689 |
  | hybrid (RRF) | 0.767 [0.755, 0.778] | 0.724 |
  | hybrid + rerank | 0.826 [0.816, 0.836] | 0.802 |

  Paired tests (Holm over 3), all significant:
  - rerank vs hybrid: +0.059, p_holm 0.0003;
  - hybrid vs dense: +0.014, p_holm 0.0016;
  - hybrid vs BM25: +0.041, p_holm 0.0003.

  Source: `EXPERIMENTS/results/retrieval_test_2026-12-15/results.json`.
- **Dev answers (200, including 50 null), hybrid + rerank, automatic scoring:**
  - 8 passages: 131/200 correct;
  - 16 passages: 129/200 correct;
  - exact McNemar p = 0.86 (no difference).

  Source: `EXPERIMENTS/results/answers_depth_dev_2026-12-14/summary.json`.
- **Failed experiment, sibling expansion and BM25 title weighting** (offline BM25, test 2,105): every variant lowered
  Recall@8, all p_holm 0.0004:
  - title weighting: −0.025;
  - siblings window 1: −0.135;
  - siblings window 2: −0.208;
  - title plus window 1: −0.151.

  Source: `EXPERIMENTS/results/multihop_sibling_title_v1/aggregate.json`.
- **Not measured:** test-split answer accuracy and the GraphRAG condition.

### 4.2 AgentEval Part I (public competition data, non-commercial research terms; retrieval only)

- **Data:** 3,600 passages in 1,200 documents; 2,200 labelled questions, 554 of them with two gold passages.
- **Duplication:**
  - only 308 distinct passage texts and 285 distinct documents;
  - one passage text has 617 copies;
  - 691 distinct question texts; identical question texts often carry different gold IDs.
- **Exact-ID complete evidence, top 8, by method:**

  | Method | All 2,200 | Test 1,627 | Source |
  |---|---|---|---|
  | Plain BM25 | 193 | – | `agenteval_paired_v1`, `agenteval_content_recall_v1` |
  | BM25 + sibling chunks | 540 | 364 | `agenteval_sibling_paired_v1`, `agenteval_title_routing_test_v1` |
  | Title routing (frozen, scored once on test) | 691 | 455 | `agenteval_title_routing_test_v1` |
  | `spare_round` title disambiguation (chosen on dev 239/573) | **698 (31.7%)** | **459 (28.2%)** | `agenteval_title_disambiguation_v1/aggregate.json` |

  - **Mean exact-ID Recall@8:** plain BM25 0.128; siblings 0.367; on test, routing 0.372 and `spare_round` 0.373.
  - **`spare_round` change:** two-source rows with both gold IDs found rise from 128 to 133 of 554.
  - **Title routing paired result** (test, mean Recall@8 vs BM25 + siblings): +0.036 [0.029, 0.044], with 91
    questions better and 0 worse.
- **Clean subset** (450 question texts whose duplicates agree on gold), complete evidence:
  - plain 58;
  - siblings 184;
  - routing 306.

  Source: `agenteval_dedup_clean_v1`.
- **Content recall** (secondary; complete evidence counted by identical text):
  - plain: 193 → 514;
  - siblings: 540 → 1,669;
  - routing: 691 → 2,200.

  Duplication makes text matches far easier than in a normal corpus. Source: `agenteval_content_recall_v1`.
- **Failed experiment, second-source rerank** (on top of 698): none of 48 label-free configurations beat the baseline
  on dev without losing a single-source question, so test was not scored. Source: `agenteval_second_source_v1`.
- **Scoring audit (2026-12-16, local):** on the frozen `spare_round` top 8, test split (1,627), every gold passage
  matched by a distinct passage:

  | Scoring | All rows | Consistent groups (331) | Conflicting groups (1,296) |
  |---|---|---|---|
  | Exact ID | 459 (28.2%) | 238 | 221 |
  | Same document and identical text | 459 (28.2%) | 238 | 221 |
  | Identical text from any source (diagnostic) | 1,627 (100%) | 331 | 1,296 |

  - The source-preserving target of 814 (50%) was **missed**; tuning stopped.
  - Label-only exact-ID oracle for any method that gives identical question text the same top 8: **at least 837/1,627
    (51.4%)**. This is a lower bound, because 4 groups were solved greedily.

  Source: `EXPERIMENTS/results/agenteval_scoring_audit_v1/aggregate.json` (local, uncommitted at time of writing).
- **Dev headroom audit (2026-12-16, dev 573 only, test not read):**
  - all 334 dev misses are one missing gold passage whose identical copy is already in the top 8, with the same title,
    document type and position in its document;
  - each such passage has at least 5 copies;
  - the gold copy's rank showed no detectable ordering signal by document ID, corpus order or chunk ID (χ² 5.61, df 4,
    p = 0.23).

  No inference-visible signal identifies the gold copy, so no variant was run.
  Source: `EXPERIMENTS/results/agenteval_dev_headroom_v1/aggregate.json` (local, uncommitted at time of writing).
- **How to state 698:** it is the best verified label-free result, **not a proven ceiling**. The audits show no
  credible label-free route past it with the methods and signals examined. They do not prove that no method could
  exceed it, and the oracle shows that at least 837/1,627 is reachable with labels.

### 4.3 heldout_v1 (fictional, now development data)

- **Setup:** hybrid + rerank vs GraphRAG on 30 multi-hop, 8 single-source and 10 unsupported questions, with a local
  stand-in for embedding and reranking.
- **Multi-hop factually correct:** 17/30 vs 22/30 (exact McNemar p = 0.180).
- **Fully attributed:** 15/30 vs 19/30 (p = 0.289).
- **Unsupported:** refusal-shaped responses 10/10 in each arm.

Source: `EXPERIMENTS/heldout_v1_paired/paired_results.json`.

### 4.4 heldout_v2 (fictional, sealed before any run)

- **Setup:** 250 fictional documents and 140 questions per arm (280 outputs), 0 technical failures. Blind
  language-model grading under a fixed rubric, with the arm hidden until labels were locked.
- **Multi-hop fully correct (100):** hybrid + rerank 80 (Wilson 0.711–0.867), GraphRAG 76 (0.668–0.833). Discordant
  16 vs 12, exact McNemar p = 0.57, not significant.
- **Fully attributed:** 71/100 each on multi-hop; 91/120 each over all answerable questions.
- **Single-source:** 20/20 in both arms.
- **False refusals on multi-hop:** 16 vs 23.
- **Unsupported (20 per arm):** strict literal refusal prefix 15 vs 16. After the owner accepted 9 case-mismatched
  prefixes, 20 vs 20; the grader's locked labels are kept unchanged.

Sources: `EXPERIMENTS/heldout_v2_paired/PAIRED_RESULTS.md`, `EXPERIMENTS/RESULTS_SUMMARY.md`.

### 4.5 Product acceptance test (2026-12-16)

- **Setup:** real browser, local demo, hybrid + rerank, a fresh fictional 3-page PDF with the key fact on page 2, and
  one-off approved hosted calls.
- **Results:** upload and indexing PASS, grounded answer PASS, citation opens the correct document and page 2 PASS,
  unsupported question gives a clear refusal PASS.
- **Known cosmetic points:**
  - the mode selector defaults to GraphRAG;
  - citations show the PDF's metadata title;
  - the stream request is logged as aborted after each complete answer, with no console errors.
- **Defense backup:** a 36-second video **reconstructed from saved screenshots** of that run and labelled as such. It
  is not a live screen recording.

Source: `.agents/NEXT_ACTIONS.md`, commits `fa901aa` and `2ed83d3`.

## 5. Limitations (as of 2026-12-16)

- **No significant GraphRAG effect:** neither held-out suite shows a significant GraphRAG vs hybrid + rerank
  difference, and that comparison on MultiHop-RAG was never run.
- **Stand-in models in the held-out suites:** they used local stand-in embedding and reranking, and language-model
  grading.
- **AgentEval:** no answers were generated. Title routing is a dataset-specific heuristic. Exact-ID scoring is
  dominated by duplicate copies.
- **Hosting:** the published static frontend is not evidence that the hosted backend works.
- **Branches not merged:** the acceptance-v3 fixes and the two retrieval settings sit on unmerged branches.
- **Paid calls:** no hosted calls since 2026-12-15 except the one approved acceptance check.

## Thesis synthesis and writing guide

The following synthesis complements the engineering chronology with report wording, experimental boundaries and a revision plan.

### Research question and defensible conclusion
**Question:** Does adding an evidence-linked Neo4j knowledge graph to hybrid retrieval with reranking improve grounded multi-document question answering? RAGIFY is a working research prototype for enterprise-style document QA: upload a document, ask a natural-language question, inspect the cited passage, and receive an explicit refusal when evidence is insufficient.

**Conclusion:** Hybrid reranking improved document retrieval on public MultiHop-RAG. In a separate paired fictional benchmark, adding the graph did not produce a statistically significant difference in multi-hop correctness. Graph expansion worked on a targeted positive control, which demonstrates the mechanism, not an overall graph advantage. The working local browser demo passed four checks. Hosted end-to-end readiness remains unverified.

#### Executive summary for the thesis
On 2,105 answerable MultiHop-RAG test questions, hybrid retrieval with reranking obtained 82.6% mean document Recall@8, against 76.7% without reranking (+5.9 percentage points, paired 95% CI +5.1 to +6.8, Holm-adjusted p = 0.0003). The GraphRAG arm and test-set answer accuracy were not measured in that run. Separately, on 100 paired multi-hop questions from a frozen fictional corpus, fully correct answers were 80 for hybrid with reranking and 76 for GraphRAG (exact two-sided McNemar p = 0.572); both arms provided full citation support on 71 questions. An offline AgentEval study improved complete exact-passage retrieval in the top eight from 193 to 698 of 2,200 labeled rows, but repeated question strings and duplicate passage text limited interpretability. These measurements address different questions and are not combined into a single accuracy score.

### Chapter map
| Chapter | What to write | Source |
|---|---|---|
| 1 Introduction | Document search problem, QHSE motivation, research question, deliverables and scope | Draft introduction and this handover |
| 2 Related work | RAG, sparse/dense retrieval, fusion, reranking, GraphRAG, citation and abstention evaluation | Draft bibliography and reading shortlist below |
| 3 Requirements & methods | User workflow, reproducibility, fixed inputs, evaluation datasets and endpoints | Protocol and dataset notes |
| 4 Architecture | Ingestion, indexes, retrieval graph, evidence and citation flow, provider boundaries | Architecture design and implementation records |
| 5 Implementation | Six retrieval modes, parsing/metadata, extract/validate/store graph, retrieval and streaming, UI | Source map below |
| 6 Engineering timeline | What failed, what was fixed, which run or test verified it | Draft timeline, project history and results sources |
| 7 Evaluation | Separate MultiHop-RAG, AgentEval, synthetic paired evaluation and demo | Results summary, figures, audit and paired results |
| 8 Discussion | Tradeoffs, provenance ambiguity, model grader, sample/domain limits, public GraphRAG gap | Audit, paired results and caveats below |
| 9 Conclusion | Answer the research question, show what works, name future work without claiming delivery | This handover |

### Additional evaluation detail

- **MultiHop-RAG:** 8,420 test retrieval records, zero errors. Reranking raised mean retrieval latency from 0.39 s to 0.85 s. In the separate automatic development QA check with eight passages, 84/150 answerable questions were scored correct and 47/50 unsupported questions correctly refused, for 131/200 combined. The 16-passage arm had ten technical failures versus five at eight. These are separate from the blinded evaluation.
- **AgentEval:** the 2,200 labeled rows came from competition training data, with a local question-grouped split (573 development, 1,627 fixed test). This is not the competition’s unlabeled test or a leaderboard result. The final change moved development 236→239 and fixed test 455→459. The retrospective scoring audit left the published full-set 31.7% unchanged. Among test rows from consistent question groups 238/331 (71.9%) matched all exact IDs; for conflicting groups 221/1,296 (17.1%). The source-preserving target was missed by 355 rows. Neither text matching nor exact-ID evidence establishes answer accuracy.
- **Synthetic paired QA:** heldout_v2 used top 4, 8 candidates, 2,048 context tokens, 768 output tokens, temperature 0, Qwen 2.5 14B and deterministic retrieval adapters. Arm order alternated by case. The low and medium reasoning grading calibration agreed on nine cases, not a full human reliability study. Applied to the 100 primary pairs, both correct 64, hybrid only 16, GraphRAG only 12, neither 8. All answerable fully correct 100/120 vs 96/120. The nine capitalization-only refusal adjudications did not change the primary endpoint.
- **Mechanism vs efficacy:** a targeted seven-document fictional positive control recovered a missing second source through a bridge entity; disabling graph expansion removed the effect. This tests the mechanism, not whether GraphRAG wins on general QA. Choose hybrid + reranking for the defense demo as a practical default, not a statistically proven winner.
- **Demo:** the local pass is evidence of a working browser workflow. It does not imply a working hosted backend or a production-ready release. The backup is a reconstruction, not a fresh live run.

### Thesis writing checklist
1. Open the Dec 14 English or French compiled draft. Replace the abstract, final evaluation/discussion, conclusion and any summary tables using this history. Old drafts in TRASH are archival, not the current sources.
2. ISO 9001 was retired on Dec 15. Remove it as a main experiment; if you need the development history, mention it as an excluded internal pilot without redistributing material. Do not reuse the unsupported 78/91 grade, old-key correctness, or confuse the corrected evidence-check counts with answers.
3. Use Figure 2 for public retrieval, Figure 4 for paired answer outcomes, Figure 3 as a generalization warning. Figure 1 is an **earlier content-versus-ID comparison** ending at 691; use it only if captioned as such, or use the published four-step chart for progress. Do not describe graph performance as proven better or worse; rewrite Figure 4’s headline neutrally if reusing it.
4. Fix or remove the dedication placeholder; confirm the defense date with the school (the old cover’s dates are not a confirmed slot). Check supervisor/title, AI-use disclosure against school requirements, references, French/English numerical parity, captions, section numbering and PDF rendering.
5. Rehearse the demo and make one backup. Only then spend time on styling. Do not block submission on another AgentEval record.

### Evidence map

Enrollment or personal paperwork and source corpora are not part of this public record. Local evidence references in this file are filenames to locate in the project archive, not promises that the files are publicly downloadable. Use the [README progress chart](README.md#agenteval-retrieval-progress) for the published benchmark progression. For academic references, start with Lewis et al. (RAG, arXiv:2005.11401), Nogueira and Cho (reranking, 1901.04085), Edge et al. (GraphRAG, 2404.16130), Tang and Yang (MultiHop-RAG, 2401.15391), Es et al. (RAGAS, 2309.15217), and Saad-Falcon et al. (ARES, 2311.09476). Cite original publications and dataset terms in the thesis.

## Dated results log

### 2026-12-16: Baselines and defense evidence consolidated
- **AgentEval:** 698/2,200 exact-ID complete evidence@8; 459/1,627 on the fixed test. The source-preserving rescore does not improve it; the dev headroom audit identifies duplicate-copy ambiguity and no retriever variant was promoted.
- **Synthetic QA:** hybrid with reranking 80/100 vs GraphRAG 76/100 multi-hop fully correct, exact McNemar p = 0.5716; 71/100 fully attributed in either arm.
- **Defense demo:** 4/4 local acceptance checks passed; labeled screenshot reconstruction prepared. Hosted end-to-end readiness still open.

### 2026-12-17: AgentEval development answer comparison

Six local setups generated answers on the same 573 AgentEval development questions (395 single-passage and 178 two-passage), with eight retrieved passages per question. The table compares plain BM25 with the bundled BM25 setup that adds title routing, neighboring passages, and same-title alternates.

| Metric (development only) | Plain BM25 | BM25 with title and neighbor rules |
| --- | ---: | ---: |
| All required exact passage IDs in top 8 | 73/573 (12.7%) | 239/573 (41.7%) |
| All required passage text in top 8, any source | 136/573 (23.7%) | 573/573 (100%) |
| Passed sentence-level citation check | 399/573 (69.6%) | 566/573 (98.8%) |
| Same-model judge marked correct | 178/573 (31.1%) | 526/573 (91.8%) |
| Exact gold phrase present | 32/573 (5.6%) | 25/573 (4.4%) |

The citation check verifies references to supplied passages, not whether those passages support each claim. The same local Qwen 3.5 9B generated and judged the answers; neither its score nor exact phrase matching establishes independent answer accuracy. Identical text from any source does not verify document provenance. The comparison is exploratory: it compares bundled setups and does not isolate the effect of title routing.

The earlier “no answers were generated” note describes the Dec 16 snapshot. This run generated answers on the development split only, not on the 1,627-question fixed test split. Exact-ID retrieval remains **459/1,627 (28.2%)** on that split and **698/2,200 (31.7%)** overall.

Source: [published six-setup comparison and aggregate results](https://github.com/AhmedkhalilDAOUDI/RAGIFY/commit/e30433cc07221e41166729f632dd4bca0ecf04c7). Status: exploratory; frozen retrieval results unchanged.

## How to update this file

Append one dated entry per change, newest last, using this shape:

```
### YYYY-MM-DD: <short title>
- What changed or was measured: <one or two lines>
- Metric type: exact-ID complete evidence | mean Recall@k | content recall | answer correctness | attribution | refusal | acceptance
- Result: <x/n (pct)> on <dataset, split, denominator>; comparison and test (<name>, p) if paired
- Method and freeze: <label-free? chosen on dev? test scored once?>
- Source: <aggregate/result file path> and commit <hash> (or "local, uncommitted")
- Status: kept | rejected | open
```

Only add independently verified outcomes. Publish aggregate-only facts in this file; do not upload raw benchmark rows, restricted documents, credentials, private logs, draft reports or the video. Do not push a local branch just to update this document.

Rules for entries:
- never overwrite an earlier figure; supersede it with a new entry that names the old one;
- keep denominators explicit;
- do not merge metric types in one number.
