# RAGIFY

**Does GraphRAG Beat Hybrid Reranking? Design and Controlled Evaluation of RAGIFY**

[Try RAGIFY](https://lets-ragify.vercel.app/) · [Project page, evaluation and reports](https://daoudiahmedkhalil.com/RAGIFY/)

The live demo is a prototype that runs from the author's machine, so it is online only part of the time. It has no accounts: visitors share one workspace, limited to 10 documents of up to 5 MB.

RAGIFY answers questions over your own documents (PDF, Word, Markdown and text files) and links every answer to the passages it was written from. When the passages do not support an answer, it says so. It indexes documents into Neo4j (a vector index and a knowledge graph of the entities and relations they mention) alongside a BM25 keyword index, and compares six retrieval strategies, from keyword search to GraphRAG.

**Key takeaway:** hybrid search with reranking (C5) performed best in evaluation. In the largest controlled test (2,105 MultiHop-RAG test questions for retrieval, 800 generated answers), adding GraphRAG's knowledge-graph expansion (C6) significantly lowered retrieval recall and did not change answer accuracy. The app's default mode is still GraphRAG.

## Evaluation at a glance

### MultiHop-RAG test split: main benchmark

Condition names follow the evaluation protocol (`EXPERIMENTS/PROTOCOL.md`): C2 dense, C3 sparse (BM25), C4 hybrid (reciprocal rank fusion), C5 hybrid with reranking, C6 GraphRAG.

**Hosted NVIDIA models, retrieval only (15 Dec, 2,105 answerable test questions, 0 errors).** This run covered C2 to C5. A hosted C6 run was started but stopped after 7 questions when the hosted reranker became unavailable.

| Setup | Recall@8 | nDCG@8 | Hit@8 | MRR@8 |
| --- | ---: | ---: | ---: | ---: |
| C2 dense | 0.752 | 0.702 | 0.983 | 0.808 |
| C3 sparse (BM25) | 0.725 | 0.689 | 0.980 | 0.825 |
| C4 hybrid | 0.767 | 0.724 | 0.988 | 0.836 |
| **C5 hybrid + reranking** | **0.826** | **0.802** | **0.996** | **0.905** |

![Bar chart, hosted NVIDIA models, MultiHop-RAG test split, 2,105 questions per mode: Recall@8 and nDCG@8 with 95% CIs for dense (0.752, 0.702), sparse (0.725, 0.689), hybrid (0.767, 0.724) and hybrid + rerank (0.826, 0.802).](EXPERIMENTS/charts/fig2_multihop_retrieval_modes.png)

Reranking added 0.059 Recall@8 over hybrid (95% CI 0.051 to 0.068, Holm p = 0.0003).
Inference questions were the hardest type for every setup: C5 reached Recall@8 0.764 on them, against 0.876 on comparison and 0.841 on temporal questions.

**Local models, paired C5 vs. C6 (separate run, 0 errors).** Retrieval on the same 2,105 questions, then answers on a stratified 400-question subset:

| Metric | C5 | C6 | C6 − C5 | p |
| --- | ---: | ---: | ---: | ---: |
| Recall@8 (n = 2,105) | **0.796** | 0.770 | −0.027 | 0.0002 (Holm) |
| nDCG@8 (n = 2,105) | **0.761** | 0.746 | −0.014 | 0.0002 (Holm) |
| Hit@8 (n = 2,105) | **0.996** | 0.992 | −0.004 | 0.032 (unadjusted) |
| MRR@8 (n = 2,105) | 0.871 | 0.870 | −0.001 | 0.35 (unadjusted) |
| Correct answers (n = 300 answerable) | 208 (69.3%) | 203 (67.7%) | −5 | 0.36 (exact McNemar) |
| Correct abstentions (n = 100 with no answer) | 62 | 60 | −2 | 0.77 (exact McNemar) |
| Answerable questions refused | 0 | 0 | | |

The local run's absolute scores are not comparable with the hosted run's: it used small local stand-in models (details and charts below). Only the C5−C6 gap within that run is a fair comparison.

#### Local C5 vs. C6 run: setup, charts and caveats

Both arms ran through the product pipeline on all **2,105 test questions**, with the top 8 passages in each case. Then **400 stratified questions** (100 per type, including 100 with no answer) were answered by each arm, 800 answers in total. Every model ran locally on the RTX desktop:

- embeddings: all-MiniLM
- reranker: Qwen3-Reranker-0.6B
- answers: Qwen 3.5 9B at temperature 0

C6 adds a knowledge graph built from the 609 articles: 29,414 entities (people, companies, products), 50,705 links between related entities, and 66,945 links from passages to the entities they mention. DeepSeek extracted it on 15 Dec; this run only read it. For each question, C6 starts from the top 5 hybrid passages, follows their entities to other passages, and can give up to 2 of the top 8 places to graph passages. This run made no paid or hosted model calls. All runs completed with 0 technical failures and 0 pipeline errors.

![Left: Recall@8, nDCG@8, Hit@8 and MRR@8 with 95% CIs for hybrid, C5 and C6 on 2,105 test questions; C5 leads on Recall@8 (0.796 vs 0.770) and nDCG@8 (0.761 vs 0.746). Right: C6 minus C5 by question type, all negative, Holm p < 0.001.](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/fig_mhrag_c5_c6_retrieval.png)

![Answers on 400 test questions: correct answers 208/300 (C5) vs 203/300 (C6), correct abstentions on no-answer questions 62/100 vs 60/100, with per-type results.](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/fig_mhrag_c5_c6_answers.png)

**Result:** adding the graph lowered Recall@8 by 2.7 points. The drop is significant overall and within each of the three question types (Holm p ≤ 0.0003). The graph added 963 documents that C5 had not retrieved, of which only 47 were gold, and it displaced a gold document C5 had kept on 232 questions. Answer accuracy did not differ significantly. Answers were graded automatically. In a blind human audit of 50 answers (stratified by type, 25 per arm), the human grader agreed with the auto-scorer on 43 (86%, 95% CI 74% to 93%). The auto-scorer passed 36 and the human 37; its errors go both ways and come mostly from yes/no answers given only in prose. [Audit results](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/human_audit/AUDIT_RESULTS.md)

**Caveats:**
- The embedding model and reranker are local stand-ins. The hosted NVIDIA run reached C5 Recall@8 0.826 on the same split, so only the gap within this run is comparable.
- The graph was extracted by DeepSeek, not by a local model, so C6 mixes a hosted-model graph with local retrieval.
- This test sits outside the protocol's original family of four Holm-corrected comparisons.

[Setup, by-type tables and files](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/RESULTS.md)

**No-retrieval baseline (C1):** the same answer model, given no passages, answered 200 of the 300 answerable questions. That is not significantly fewer than C5's 208 (exact McNemar p = 0.28) or C6's 203 (p = 0.78). Split by answer form (exploratory, chosen after the results), retrieval helps on the 120 questions with a named answer: 113 correct for C5 against 102 for C1 (p = 0.0074). On the 180 yes/no questions every arm is close to a coin flip (49% to 54%). C1's score is likely inflated: the articles are late-2023 news the model may already know, and the scorer only checks that the answer appears in the reply, which favours C1's replies (median 349 words, against 159 for C5). [C1 results](EXPERIMENTS/results/mhrag_c1_llm_only_test_local_v1/RESULTS.md)

**Graph quality:** a hand-graded audit of the DeepSeek graph checked 465 extracted items from 50 random passages against the passage text. Entity precision was 0.917 (95% CI 0.876 to 0.946) and relation precision 0.789 (0.731 to 0.838). 60% of the sampled relations were the untyped `RELATED_TO`. On 20 of the passages, estimated recall was 0.81 for entities and 0.66 for relations, so about a third of the important links never became edges. One grader, no second annotator. [Audit results](EXPERIMENTS/results/graph_quality_audit_v1/AUDIT_RESULTS.md)

**All six conditions (C1 to C6):** dense (C2), BM25 (C3) and hybrid (C4) were added on the same questions with the same local models, so every condition is now compared on one footing. Retrieval Recall@8 on the 2,105 test questions: C2 0.586, C3 0.726, C4 0.686, C5 0.796, C6 0.770. With the small local embedder, dense retrieval is weak and fusing it with BM25 scores below BM25 alone. Answers correct out of 300: C1 200, C2 172, C3 198, C4 185, C5 208, C6 203, so answer accuracy follows retrieval quality. After Holm correction over seven paired tests, two differences hold: reranking beats plain fusion (C5 vs C4, 36 against 13, adjusted p = 0.0098), and dense-only retrieval answers worse than no retrieval at all (C2 vs C1, 32 against 60, adjusted p = 0.028). No retrieval arm beats C1 significantly. [C1 to C6 results](EXPERIMENTS/results/mhrag_c2_c3_c4_testgen_local_v1/summary.md)

**Stronger answer model on the same passages:** the C5 answers were regenerated by `gpt-6-luna` through the OpenAI API (temperature 0, no reasoning, $0.11 in total), on the exact passages the local model saw, with a prompt that puts `VERDICT: Yes` or `VERDICT: No` on the first line of yes/no answers. On the 300 answerable questions it was correct on 159, refused 116 and was wrong on 25, against 208 correct, 0 refused and 92 wrong for the local model. On the 184 questions it answered, it was right on 159 (86%) against 135 (73%) for the local model on the same questions (p = 0.0005), and its yes/no verdicts were right 82% of the time against 58%, so the near-chance yes/no score above comes mainly from the small answer model. For 92 of its 116 refusals at least one of the question's gold fact sentences was missing from the passages. Another 13 came from passages that do not say which outlet published them or when: only 38% of passages carry that line, while the questions name outlets and dates. Single run, one prompt. [Results and refusal analysis](EXPERIMENTS/results/mhrag_c5_openai_verdict_v1/summary.md)

#### Other MultiHop-RAG findings

- **Development split, hosted models, 150 answerable questions:** Recall@8 was 0.831 for C5, 0.783 for hybrid, 0.759 for dense and 0.751 for BM25. All gold articles reached the top 8 for 95, 83, 79 and 73 questions. For C5, the share of questions with every gold article retrieved grows with depth: 21% at 2 passages, 43% at 4, 63% at 8, 67% at 12 and 74% at 16.
- **Retrieval depth, development split (200 questions, 50 with no answer, C5, hosted answer model):** passing 16 passages instead of 8 did not help: 129 against 131 correct (exact McNemar p = 0.86).
- **Sibling chunks and title weighting (BM25, 2,105 test questions):** both lowered Recall@8. Title weighting cost 0.025, and adding neighbouring chunks cost 0.135 to 0.208 (all Holm p = 0.0004). Both stay off. Routing by document title, which helps on AgentEval, changed no ranking on MultiHop-RAG.
- **Excluded:** a development answer run testing article dates was invalid and is not reported.

### Earlier synthetic paired suites

Both suites used fictional documents, a local Qwen2.5 14B model, a deterministic local embedding and reranking adapter, and the top 4 passages or fewer, so they are controlled tests, not measures of production accuracy. Both were inconclusive.

- **heldout_v1** (48 questions over 80 documents, frozen before the run and used for development since): on the 30 multi-hop questions, C5 answered 17 fully correctly and C6 22 (exact McNemar p = 0.180). An automated reviewer graded the answers without knowing which system wrote them.
- **heldout_v2** (140 questions over 250 documents, frozen before the run, primary endpoint preregistered): on the 100 multi-hop questions, C5 answered 80 correctly and C6 76 (exact McNemar p = 0.5716). A language-model grader labelled all answers blind to the system.
- **heldout_v1 with more passages** (development rerun, same model and graph): with 4 passages from 8 candidates instead of 2 from 4, both arms answered 23 of 30 multi-hop questions correctly, so most of GraphRAG's earlier lead came from the very small context. With 6 passages the result was 24 against 25.
- **Answer prompt** (heldout_v1, 48 questions, hosted NVIDIA answer model): the citation prompt v2 and a parts-based prompt v3 both answered 35 of 48 correctly (exact McNemar p = 1.0), so v2 stayed.

### AgentEval

**AgentEval** (Kaggle grounded-RAG benchmark, 2,200 labelled questions): BM25 with neighbouring passages and title routing put all required evidence in the top 8 for 698 questions (31.7%), against 193 (8.8%) for plain BM25. Without the title rules, every setup, GraphRAG included, retrieves both gold passages for at most 4 of 178 multi-hop development questions. A dev audit found that every remaining miss is a word-for-word twin of a passage already retrieved, with nothing in the text to tell them apart, so 698 stays the final figure. A diagnosis showed why the graph cannot help there: none of the 178 multi-hop gold passage pairs share an entity, because the questions link the two passages only by naming the documents' titles. [Answers on the development split](EXPERIMENTS/results/agenteval_answers_dev_v1) · [Six retrieval setups compared](EXPERIMENTS/results/agenteval_retrievers_dev_v1)

![Bar chart: plain keyword search found all evidence for 193 of 2,200 questions (8.8%); adding neighboring passages raised this to 540 (24.5%); title routing raised it to 691 (31.4%); using spare slots for same-title alternatives raised it to 698 (31.7%).](docs/evaluation/agenteval-retrieval-progress.svg)

![Grouped bar chart, BM25 retrieval, for Simple RAG (395 questions) and Multi-hop RAG (178 questions): retrieval by exact passage ID 46.8% and 30.3%, by text level 100% for both; evidence check passed 99.7% and 96.6%; correct answers by the local self-judge 96.5% and 81.5% (strict match 6.3% and 0.0%).](EXPERIMENTS/results/agenteval_answers_dev_v1/fig_agenteval_dev_three_metrics.png)

![Grouped bar chart comparing six retrieval setups on 395 simple and 178 multi-hop AgentEval development questions: retrieval by exact ID and text level, evidence check, and correctness by local self-judge and strict match. The BM25 baseline with title rules leads every retrieval and correctness measure; the other five setups find the gold text for about a third of simple questions and almost no multi-hop questions.](EXPERIMENTS/results/agenteval_retrievers_dev_v1/fig_agenteval_dev_retrievers.png)

The AgentEval answer figures use the same local Qwen 3.5 9B model for answers and for grading, which is lenient, so treat the correctness figures as an upper estimate.

### Other evaluations

- **Clause metadata:** on 120 frozen questions, adding verified clause labels raised the reply rate from 28% to 82% on the 100 answerable cases. This measures response behaviour, not answer accuracy. [Protocol, counts and limitations](docs/evaluation/clause-metadata.md)
- **French WCAG 2.1** (public accessibility guidelines, French text, keyword retrieval): the exact supporting span was in the top 8 for 88 of 100 answerable questions, and 85 after context packing. A separate audit judged 89 contexts sufficient, 8 insufficient and 3 uncertain. These figures are provisional and measure retrieval only.

### Acceptance and controls

These are self-checks by the author unless stated otherwise.

- **Acceptance suite** (14 cases through the real API: upload, cited answer, refusal, rejected files, provider outage): the starting version passed 2 of 14; after the fixes, 14 of 14. Two independent reviews withheld sign-off and found checker false passes and citation-parser cases; all were fixed, and the 46 checker tests pass. [Cases, reviews and fix log](EXPERIMENTS/acceptance/README.md)
- **Release check:** clean build, multi-document citations in the browser, abstention, restart persistence and tenant isolation all passed locally; the hosted checks were not run because no host was approved. [Results](EXPERIMENTS/release_check/README.md)
- **Graph positive control:** with a bridge entity linking two synthetic documents, graph expansion added the passage that plain retrieval missed, and the answer cited both. This tests the mechanism only. [Protocol](EXPERIMENTS/positive_control/README.md)
- **Known limitation, negative control:** with the bridge fact removed, C5 and C6 (with and without graph expansion) answered with the bridge person's name instead of abstaining, in 6 of 6 runs. No general fix was found that is safe, so it is documented, not fixed.
- **Local demo check (16 Dec):** upload of a fictional PDF, grounded answer, citation to the correct page and refusal of an unsupported question: 4 of 4 passed.

## What it does

- **Ingestion**: PDF, DOCX, MD and TXT up to 25 MB; scanned pages go through hosted OCR. Documents are split into
  passages that keep their section headings and page numbers. Duplicate uploads are detected.
- **Indexing**: passages are embedded and stored in a Neo4j vector index; a BM25 index is kept per user. A language
  model extracts entities and relations from each passage into an owner-scoped knowledge graph, with each fact
  linked to the passage that states it.
- **Six retrieval modes**: GraphRAG (hybrid search, graph expansion, reranking), hybrid with reranking, hybrid
  (reciprocal rank fusion), dense, sparse (BM25), and an LLM-only baseline.
- **Grounded answers**: the model sees only the selected passages and cites them; citations are validated and the
  answer streams over server-sent events. When the passages do not support an answer, it says so.
- **Research mode**: every ranking, score, dropped passage and timing behind an answer.
- **Web app**: a landing page with MORE, an animated walkthrough of the eleven steps from upload to written
  answer; a workspace with a document drawer, chat with clickable citations and a knowledge-graph view; English
  and French. There are no accounts.
- **Evaluation harness**: MultiHop-RAG loader, resumable indexer, retrieval and generation runs, metrics and report
  (protocol in `EXPERIMENTS/PROTOCOL.md`).

All models are called from the server through NVIDIA NIM APIs (any NIM-compatible endpoint via `NVIDIA_BASE_URL`); no key reaches the browser.

## Layout

```
RAG/CODE/
  backend/        FastAPI app, rate limits, NIM client
  ingestion/      validation and parsing (PDF, DOCX, MD, TXT, OCR)
  preprocessing/  normalisation and chunking strategies
  retrieval/      Neo4j store, BM25, fusion, knowledge-graph store
  graph/          entity and relation extraction
  generation/     context selection, prompts, citations, streaming
  pipeline/       retrieval graph (LangGraph) and the six modes
  evaluation/     dataset loader, indexer, run and report CLIs
  frontend/       static web app (no build step)
  tests/          unit, API and Neo4j integration tests
  configs/        docker-compose for Neo4j
docs/             architecture, decisions, technology matrix
DETAILS/          technology stack, model selection, NIM model notes
EXPERIMENTS/      datasets, protocol, results
RESEARCH PAPERS/  verified bibliography
```

## Run locally

Requirements: Python 3.11+, [uv](https://docs.astral.sh/uv/), Docker (for Neo4j), an NVIDIA API key.

```bash
cp .env.example .env            # fill in the NVIDIA key and a Neo4j password
docker compose --env-file .env -f RAG/CODE/configs/docker-compose.yml up -d
RAG/CODE/scripts/serve.sh       # http://127.0.0.1:8000
```

There are no accounts: everyone who opens the app shares one workspace, so run it locally or behind your own
access control. Upload size, document count, rate limits and allowed origins are read from `RAGIFY_*` variables
in `RAG/CODE/backend/api/settings.py`.

## Run locally with Docker

For first-time setup, copy `.env.example` to `.env` in the repository root. Fill in the NVIDIA API key and model settings, and set `NEO4J_PASSWORD` to a password of at least eight characters.
Run `docker compose up --build -d --wait`, then open <http://127.0.0.1:8000>. Use `docker compose down` to stop the stack. Neo4j data persists in a named volume.

## Tests

```bash
RAG/CODE/scripts/test.sh                      # Python suite; Neo4j tests run when NEO4J_* is set
node --test RAG/CODE/frontend/tests/          # frontend logic
RAG/CODE/scripts/e2e.sh                       # browser end-to-end test: open the workspace, upload, ask, cite
```

The Python suite includes security tests (no account routes, rate limits by address, input and upload limits, unsafe filenames, generic error messages, security headers and CORS) and observability tests (request IDs, logs without document content, per-query summaries, readiness and liveness checks).

## Continuous integration

Every push and pull request runs the Python suite both offline from Neo4j and against a fresh Neo4j instance, runs the frontend tests on Node LTS, builds the Docker image, and scans the full Git history with Gitleaks.

## Data

Datasets are not included. MultiHop-RAG (ODC-BY) is downloaded separately; see `EXPERIMENTS/DATASETS.md`.

## Reports and evaluation

These reports are earlier drafts (5 and 6 Dec), written before the C5 vs. C6 results and while the retired ISO 9001 benchmark was still in use. The README above is current.

- [Academic report (English)](docs/reports/Final_Report_EN.pdf)
- [Rapport académique (français)](docs/reports/Final_Report_FR.pdf)
- [Engineering walkthrough: from CRAG to clause provenance](docs/reports/RAGIFY_From_CRAG_to_Clause_Provenance.pdf)

## Deploy

Build with `docker build -f RAG/CODE/Dockerfile .` and deploy the `render.yaml` web service on Render. Set the listed unsynced environment variables in Render, using an AuraDB `neo4j+s://` URI. The web app and `/api` share one origin. Anyone who can reach the service shares its one workspace, so put it behind your own access control if the documents are private. This live prototype is separate from the PFE evaluation.
