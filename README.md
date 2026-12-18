# RAGIFY

[Try RAGIFY](https://lets-ragify.vercel.app/) · [Project page, evaluation and reports](https://daoudiahmedkhalil.com/RAGIFY/)

The live demo is a prototype that runs from the author's machine, so it is online only part of the time. It has no accounts: visitors share one workspace, limited to 10 documents of up to 5 MB.

Question answering over your own documents, with every answer linked to the passages it was written from.
RAGIFY indexes PDF, Word, Markdown and text files, builds a Neo4j knowledge graph of the entities and relations
they mention, and compares six retrieval strategies, from keyword search to GraphRAG.


## Evaluation at a glance

### AgentEval: retrieval progress

![Bar chart: plain keyword search found all evidence for 193 of 2,200 questions (8.8%); adding neighboring passages raised this to 540 (24.5%); title routing raised it to 691 (31.4%); using spare slots for same-title alternatives raised it to 698 (31.7%).](docs/evaluation/agenteval-retrieval-progress.svg)

| Retrieval setup | What changed | All required evidence in the top 8 |
| --- | --- | ---: |
| BM25 | Baseline keyword search over passage text. | 193 / 2,200 (8.8%) |
| BM25 + neighboring passages | After a hit, include nearby passages from the same document. | 540 / 2,200 (24.5%) |
| BM25 + neighbors + title routing | Prioritize documents whose titles the question explicitly names, then fill remaining slots as before. | 691 / 2,200 (31.4%) |
| Title routing + same-title alternates | Use spare slots for passages from alternate documents with the same title, rather than filling them all from one document. | 698 / 2,200 (31.7%) |

All four runs use the same 2,200 labeled questions from the [AgentEval benchmark](https://www.kaggle.com/competitions/agent-eval-part-i-grounded-rag-benchmark). These are offline retrieval results on the labeled set, which includes development questions. They are **not answer-accuracy or Kaggle leaderboard scores**. Title routing benefits this dataset because many questions name their source documents. The final row is a small experimental improvement (+7 overall); on the fixed 1,627-question test split, the same change moved all-evidence retrieval from 455 to 459.

### AgentEval: answers on the development split (BM25 retrieval)

![Grouped bar chart, BM25 retrieval, for Simple RAG (395 questions) and Multi-hop RAG (178 questions): retrieval by exact passage ID 46.8% and 30.3%, by text level 100% for both; evidence check passed 99.7% and 96.6%; correct answers by the local self-judge 96.5% and 81.5% (strict match 6.3% and 0.0%).](EXPERIMENTS/results/agenteval_answers_dev_v1/fig_agenteval_dev_three_metrics.png)

| Question type (BM25) | Retrieval, exact passage ID | Retrieval, text level | Evidence check passed | Correct (local self-judge) | Correct (strict match) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Simple RAG (one gold passage) | 185 / 395 (46.8%) | 395 / 395 (100%) | 394 / 395 (99.7%) | 381 / 395 (96.5%) | 25 / 395 (6.3%) |
| Multi-hop RAG (two gold passages) | 54 / 178 (30.3%) | 178 / 178 (100%) | 172 / 178 (96.6%) | 145 / 178 (81.5%) | 0 / 178 (0.0%) |
| All | 239 / 573 (41.7%) | 573 / 573 (100%) | 566 / 573 (98.8%) | 526 / 573 (91.8%) | 25 / 573 (4.4%) |

**Every figure in this section uses BM25 retrieval:** RAGIFY's BM25 keyword index with neighbour expansion and title routing (the frozen 698-result setup above), top 8 passages. No embeddings, reranker or knowledge graph were used, so this is not the product's hybrid or GraphRAG mode. Answers came from a local Qwen 3.5 9B model on the 573 development questions; the test split was not used.

*Simple* and *Multi-hop* are question types, not systems: a simple question has one gold passage, a multi-hop question needs two. Both rows come from the same BM25 run; the Multi-hop row is not GraphRAG.

- **Retrieval, two scorings.** *Exact passage ID* is the benchmark's own rule: every gold passage ID must be in the top 8. The corpus holds many word-for-word copies of the same document under different IDs, and nothing in the text, title or metadata tells them apart. *Text level* counts a retrieved copy with identical text as the gold passage. On this split every exact-ID miss was such a copy, so the gap reflects duplicate documents, not missed evidence. Both figures are reported.
- **Evidence check** means the reply passed RAGIFY's citation check: every sentence cites a passage that was provided.
- **Correct answers.** *Strict match* requires the gold answer word for word inside the reply, which almost never happens with full-sentence replies. The *local self-judge* is the same 9B model grading each reply against the gold answer with a fixed rubric. It graded its own answers and looks lenient, so treat these figures as an upper estimate until a hand check of a 20-reply sample is done.

Scripts, counts and the chart are in [`EXPERIMENTS/results/agenteval_answers_dev_v1`](EXPERIMENTS/results/agenteval_answers_dev_v1). The benchmark data, replies and judge verdicts are not published, under the competition's terms.

### AgentEval: retrieval setups compared (development split)

![Grouped bar chart comparing six retrieval setups on 395 simple and 178 multi-hop AgentEval development questions: retrieval by exact ID and text level, evidence check, and correctness by local self-judge and strict match. The BM25 baseline with title rules leads every retrieval and correctness measure; the other five setups find the gold text for about a third of simple questions and almost no multi-hop questions.](EXPERIMENTS/results/agenteval_retrievers_dev_v1/fig_agenteval_dev_retrievers.png)

| Question type | Setup | Retrieval, exact ID | Retrieval, text level | Evidence check passed | Correct (local self-judge) | Correct (strict match) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Simple (395) | BM25 + title rules (baseline) | 46.8% | 100.0% | 99.7% | 96.5% | 6.3% |
|  | BM25 plain | 17.5% | 33.4% | 100.0% | 35.9% | 8.1% |
|  | Dense | 15.4% | 31.4% | 97.0% | 33.2% | 8.1% |
|  | Hybrid | 17.0% | 32.9% | 97.2% | 33.7% | 8.1% |
|  | Hybrid + reranker | 17.5% | 33.4% | 100.0% | 34.2% | 7.8% |
|  | GraphRAG | 17.2% | 34.9% | 100.0% | 35.4% | 7.8% |
| Multi-hop (178) | BM25 + title rules (baseline) | 30.3% | 100.0% | 96.6% | 81.5% | 0.0% |
|  | BM25 plain | 2.2% | 2.2% | 2.2% | 20.2% | 0.0% |
|  | Dense | 0.0% | 0.6% | 3.4% | 12.9% | 0.0% |
|  | Hybrid | 0.0% | 0.6% | 0.6% | 14.6% | 0.0% |
|  | Hybrid + reranker | 0.0% | 0.6% | 5.6% | 12.9% | 0.0% |
|  | GraphRAG | 0.0% | 0.6% | 8.4% | 11.2% | 0.0% |

Every setup answered the same 573 development questions with the top 8 passages, the same answer prompt and the same local Qwen 3.5 9B model, which also graded the answers. Everything ran locally on one RTX desktop; no AgentEval text went to a hosted service.

- **BM25 + title rules (baseline):** the BM25 result above, with title routing, neighbour expansion and same-title alternates.
- **BM25 plain:** the same BM25 index (k1 1.2, b 0.75), top 8, with none of those rules.
- **Dense:** cosine search over all-MiniLM-L6-v2 embeddings (served by Ollama).
- **Hybrid:** reciprocal rank fusion (k 60) of the dense and BM25 top 40, as in RAGIFY's hybrid mode.
- **Hybrid + reranker:** the fused top 40 reordered by Qwen3-Reranker-0.6B (yes/no relevance probability).
- **GraphRAG:** hybrid plus RAGIFY's knowledge-graph expansion, then reranked, with 2 of the 8 slots kept for graph-reached passages. The graph was extracted by the 9B with RAGIFY's own extractor from the 308 distinct passage texts.

The product normally uses NVIDIA-hosted embedding and reranking models; these runs swap in small local models to keep the benchmark data local, so they show what those small models do, not the hosted ones.

**Conclusion.**
- **The baseline's lead comes almost entirely from its title rules.** Without them, plain BM25 lands where the other setups do: about a third of simple questions retrieved at text level, against 100% with the rules. AgentEval questions often name their source documents, which those rules exploit.
- **The reranker and the graph improve grounding, not retrieval.** They raise the simple-question evidence check to 100% and reduce multi-hop refusals, but they can only reorder or extend what search already found, so retrieval stays at the plain-search level.
- **No setup solves multi-hop questions.** Without the title rules, at most 4 of 178 questions get both gold passages into the top 8.
- **The self-judge figures are inflated.** The judge is the model that wrote the answers and is lenient; strict match stays at 6–8% for simple questions and 0% for multi-hop in every setup. Treat self-judge correctness as an upper estimate until a hand check is done.

Scripts, counts and charts are in [`EXPERIMENTS/results/agenteval_retrievers_dev_v1`](EXPERIMENTS/results/agenteval_retrievers_dev_v1). Rankings, replies, graph extractions and judge verdicts contain benchmark text and are not published, under the competition's terms.

### Held-out benchmark: Regular RAG vs. GraphRAG

Both systems answered the same **48 questions** over **80 fictional documents**. The set was frozen before the run, and neither system was tuned on it before this run; it has been used for development since, so later changes cannot be scored on it. The **96 responses** were graded by an automated reviewer that did not know which system wrote each response; no human grading was done. Regular RAG used hybrid retrieval with reranking; GraphRAG added graph-based expansion. Both used the same local Qwen2.5 14B model and passed only the top 2 passages (from 4 candidates) to it, a tighter setting than the product's default of 8.

| Result | Regular RAG | GraphRAG |
| --- | ---: | ---: |
| Fully correct, all answerable questions | 65.8% (25/38) | 78.9% (30/38) |
| Fully correct, multi-hop questions | 56.7% (17/30) | 73.3% (22/30) |
| Both required sources shown, multi-hop questions | 60.0% (18/30) | 76.7% (23/30) |
| Fully correct, supported, and fully cited, multi-hop questions | 50.0% (15/30) | 63.3% (19/30) |
| False refusals, all answerable questions (lower is better) | 28.9% (11/38) | 21.1% (8/38) |

Both systems declined all **10 unsupported questions**. Of those refusals, **3/10** for Regular RAG and **5/10** for GraphRAG were confirmed as proper under the grading rubric; the remainder were unresolved.

GraphRAG led on this set, but the difference is not statistically significant: on the 30 paired multi-hop questions, GraphRAG alone was right on 7 and Regular RAG alone on 2 (exact McNemar test, **p = 0.180**). At this effect size, about 91 paired multi-hop questions would be needed for 80% power. This is a synthetic, controlled benchmark using local deterministic embedding and reranking, not a measure of production accuracy.

### MultiHop-RAG test split: reranked hybrid (C5) vs. GraphRAG (C6), local models

Both arms ran through the product pipeline on all **2,105 test questions**, with the top 8 passages in each case. Then **400 stratified questions** (100 per type, including 100 with no answer) were answered by each arm, 800 answers in total. Every model ran locally on the RTX desktop:

- embeddings: all-MiniLM
- reranker: Qwen3-Reranker-0.6B
- answers: Qwen 3.5 9B at temperature 0

C6 adds a knowledge graph built from the 609 articles: 29,414 entities (people, companies, products), 50,705 links between related entities, and 66,945 links from passages to the entities they mention. DeepSeek extracted it on 15 Dec; this run only read it. For each question, C6 starts from the top 5 hybrid passages, follows their entities to other passages, and can give up to 2 of the top 8 places to graph passages. No paid or hosted model calls were made. All runs completed with 0 technical failures and 0 pipeline errors.

![Left: Recall@8, nDCG@8, Hit@8 and MRR@8 with 95% CIs for hybrid, C5 and C6 on 2,105 test questions; C5 leads on Recall@8 (0.796 vs 0.770) and nDCG@8 (0.761 vs 0.746). Right: C6 minus C5 by question type, all negative, Holm p < 0.001.](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/fig_mhrag_c5_c6_retrieval.png)

| Retrieval, n = 2,105 | Hybrid | C5 | C6 | C6 − C5 [95% CI] | p (Holm) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Recall@8 | 0.686 | 0.796 | 0.770 | −0.027 [−0.033, −0.021] | 0.0002 |
| nDCG@8 | 0.641 | 0.761 | 0.746 | −0.014 [−0.018, −0.011] | 0.0002 |
| Hit@8 | 0.968 | 0.996 | 0.992 | −0.004 [−0.008, −0.001] | 0.032 (unadjusted) |
| MRR@8 | 0.777 | 0.871 | 0.870 | −0.001 [−0.002, 0.001] | 0.35 (unadjusted) |

![Answers on 400 test questions: correct answers 208/300 (C5) vs 203/300 (C6), correct abstentions on no-answer questions 62/100 vs 60/100, with per-type results.](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/fig_mhrag_c5_c6_answers.png)

| Answers, 400 questions | C5 | C6 | Exact McNemar p |
| --- | ---: | ---: | ---: |
| Correct, answerable questions (n = 300) | 208 (69.3%) | 203 (67.7%) | 0.36 |
| Correct abstentions, no-answer questions (n = 100) | 62 | 60 | 0.77 |
| Answerable questions refused | 0 | 0 | |

**Result:** adding the graph lowered Recall@8 by 2.7 points. The drop is significant overall and within each of the three question types (Holm p ≤ 0.0003). The graph added 963 documents that C5 had not retrieved, of which only 47 were gold, and it displaced a gold document C5 had kept on 232 questions. Answer accuracy did not differ significantly. Answers were graded automatically; a hand-graded sample is in progress.

**Caveats:**
- The embedding model and reranker are local stand-ins. The hosted NVIDIA run reached C5 Recall@8 0.826 on the same split, so only the gap within this run is comparable.
- The graph was extracted by DeepSeek, not by a local model, so C6 mixes a hosted-model graph with local retrieval.
- This test sits outside the protocol's original family of four Holm-corrected comparisons.

[Setup, by-type tables and files](EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/RESULTS.md)

### Retrieval metrics: keyword search on MultiHop-RAG (development split)

BM25 keyword search alone, on the public MultiHop-RAG benchmark: 150 answerable development questions, 609 articles, 7,485 chunks, no provider calls.

| k | Recall | MRR | nDCG | Precision (articles) | Precision (chunks) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8 | 0.751 | 0.839 | 0.704 | 0.234 | 0.474 |
| 16 | 0.842 | 0.840 | 0.744 | 0.133 | 0.375 |

A chunk counts as relevant if it comes from one of the question's evidence articles (2.6 per question on average), so article precision at k = 8 cannot exceed about 0.33. These are development-split figures for the keyword retriever only, not the full hybrid or GraphRAG pipeline and not test-split results. [Run, denominators and limitations](EXPERIMENTS/Offline_BM25_Development_20261204/RESULTS.md) · [Precision and nDCG addendum](EXPERIMENTS/Offline_BM25_Development_20261204/precision_ndcg_addendum/RESULTS.md)

### Clause metadata: fixed-evidence comparison

On 120 frozen questions, adding verified clause labels raised the reply rate from **28% to 82%** on the 100 answerable cases. This measures response behavior, not answer accuracy. [See the protocol, all counts, and limitations](docs/evaluation/clause-metadata.md).

### ISO 9001 benchmark: synchronized run (10 Dec)

![RAGIFY ISO 9001 benchmark: 6 Dec vs. 10 Dec response categories, and the 10 Dec run by stage](docs/evaluation/iso-synchronized-run.svg)

One run on the corrected answer key covered retrieval, the evidence check and the saved answers, using the deployed code and a local Qwen2.5 14B model. It had 100 answerable and 20 unsupported questions.

| Stage | Result | Precision | Recall | F1 | Accuracy |
| --- | --- | ---: | ---: | ---: | ---: |
| Retrieval (top 8) | all reference evidence for 95/100; 94/100 after context packing | 13.8% of chunks* | 95% of questions, 95.7% of passages | 24.0%* | n/a |
| Evidence check | passed 91/100 answerable, 0/20 unsupported | 100% | 91% | 95.3% | 92.5% (111/120) |
| Answered correctly, provisional | 19 correct, 61 partial, 15 wrong, 5 refused | 20.0% strict, 84.2% lenient | 19% strict, 80% lenient | 19.5% strict, 82.1% lenient | 32.5% strict, 83.3% lenient |

\* Each question has about 1.15 reference passages, so chunk precision at 8 cannot exceed about 14%, and retrieval F1 (from chunk precision and passage recall) is held down by that ceiling, not by missed evidence. MRR at 8 is 0.857.

**Compared with the 6 Dec clause-metadata comparison above**, replies rose from 82 to 95 per 100 answerable questions, clear refusals fell from 16 to 5, and review flags from 2 to 0. All 20 unsupported questions were refused in both. The two runs differ in more than one way: the 6 Dec comparison used the prior answer key and fixed evidence, while the 10 Dec run used the corrected key and the current parser and generator. The gap is a before-and-after record, not the effect of a single change.

The answered-correctly figures come from a local automated judge that has not been calibrated against human grades. They are provisional until human grading. "Strict" counts only correct answers; "lenient" also counts partial ones. These are development questions, and the clause-heading parser behind the evidence-check result was developed on the same document.

### ISO 9001 work from 4 to 10 Dec

![Every measured ISO 9001 result from 4 to 10 Dec, coloured by question set](docs/evaluation/iso-progress-dec4-10.svg)

Every measured run from 4 to 10 Dec, coloured by question set. Only the teal line is one benchmark tracked over time: the 120-question set (100 answerable), first scored with the earlier answer key (hollow dots) and then with the corrected one. The other colours are separate, smaller sets with different questions, labels and methods, so their points cannot be compared with each other or with the teal line. The 19 correct answers on 10 Dec come from an uncalibrated local judge and are provisional.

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
```

## Continuous integration

Every push and pull request runs the Python suite both offline from Neo4j and against a fresh Neo4j instance, runs the frontend tests on Node LTS, builds the Docker image, and scans the full Git history with Gitleaks.

## Data

Datasets are not included. MultiHop-RAG (ODC-BY) is downloaded separately; see `EXPERIMENTS/DATASETS.md`.

## Reports and evaluation

- [Academic report (English)](docs/reports/Final_Report_EN.pdf)
- [Rapport académique (français)](docs/reports/Final_Report_FR.pdf)
- [Engineering walkthrough: from CRAG to clause provenance](docs/reports/RAGIFY_From_CRAG_to_Clause_Provenance.pdf)

## Deploy

Build with `docker build -f RAG/CODE/Dockerfile .` and deploy the `render.yaml` web service on Render. Set the listed unsynced environment variables in Render, using an AuraDB `neo4j+s://` URI. The web app and `/api` share one origin. Anyone who can reach the service shares its one workspace, so put it behind your own access control if the documents are private. This live prototype is separate from the PFE evaluation.
