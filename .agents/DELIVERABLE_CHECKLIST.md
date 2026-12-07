# Deliverable checklist

Statuses: Not started, In progress, Implemented, Tested, Reviewed, Verified, Blocked. Verified requires evidence.

## Collaboration & coordination

| Deliverable | Status | Evidence |
|---|---|---|
| AGENTS.md | Implemented |  |
| CLAUDE.md | Implemented |  |
| .agents/MASTER_DIRECTIVE.md | Verified | extracted verbatim from session transcript, 38 sections |
| .agents/PROJECT_STATE.md | Implemented |  |
| .agents/TASKS.md | Implemented |  |
| .agents/STATUS.md | Implemented |  |
| .agents/NEXT_ACTIONS.md | Implemented |  |
| .agents/BLOCKERS.md | Implemented |  |
| scripts/agents/agents.sh | Tested | used for chunker, skeleton, p1-nim tasks |
| Parallel execution validated | Verified | Codex job task-mx687wv2 ran while Claude built claude/skeleton; .agents/logs/codex/chunker.md |
| Cross-review validated | Verified | .agents/reviews/skeleton.codex-review.md (Codex review of Claude branch); Claude fuzz review of codex/chunker (20,000 cases) |

## Architecture & stack

| Deliverable | Status | Evidence |
|---|---|---|
| DETAILS/TECHNOLOGY_STACK.txt | Reviewed | reconciled with .agents/reviews/p1-stack.codex-review.md |  |
| DETAILS/TECHNOLOGY_SELECTION_AND_JUSTIFICATION.txt | Implemented |  |
| docs/TECHNOLOGY_MATRIX.md | Implemented |  |
| docs/ARCHITECTURE.md | Implemented | Phase 1 baseline |  |
| docs/DECISIONS.md | In progress |  |
| docs/REQUIREMENTS.md | Not started |  |
| docs/TRACEABILITY_MATRIX.md | Not started |  |
| docs/ROADMAP.md | In progress |  |
| DETAILS/NVIDIA_NIM_MODELS.txt | Implemented | live probes; doc-limits still TO VERIFY |  |
| DETAILS/PIPELINE_RESPONSIBILITY_MATRIX.txt | Not started |  |

## Application (RAG/CODE)

| Deliverable | Status | Evidence |
|---|---|---|
| NIM client (embed/rerank/chat/OCR) | Verified | 25 tests pass; live run of scripts/nim_discovery.py: all 5 operations 200 OK (EXPERIMENTS/results/nim_discovery/client_live_2026-12-02.json); reviewed by Claude, 1 fix round |
| Document ingestion (PDF/DOCX/MD/TXT) | Verified | 44 tests; Claude review round 1 fixed hidden Pillow dep, zip-bomb check, strict PDF parsing; live scanned-PDF ingest via NIM OCR returned exact text |
| Hosted OCR for scanned pages | Verified | live: image-only PDF -> nemotron-ocr-v1 -> exact text, 0.54 s |
| Preprocessing | Tested | normalize.py tests incl. idempotence |
| Chunking | Reviewed | 3 strategies (fixed/recursive/structure), invariant tests; reviewed by Claude |
| Embeddings + indexing (Neo4j) | Done (code) | retrieval/indexing.py + store.py; per-owner isolation, dedup/reindex; live Neo4j integration tests pass |
| Dense retrieval | Done (code) | Neo4j vector index with in-index owner filter; live smoke run recorded |
| Sparse retrieval (BM25) | Reviewed | own Okapi BM25 with per-term contributions, hand-computed tests; reviewed by Claude |
| Hybrid retrieval (RRF) | Done (code) | pipeline/service.py fuses dense + per-owner BM25 with RRF; live smoke run |
| Reranking | Done (code) | NIM reranker over the fused pool (never fewer than top_k); live smoke run |
| Knowledge-graph construction | Done (code) | graph/extraction.py (Codex p6-kgx) + retrieval/graph_store.py; evidence-validated relations, per-document status with retry; live extraction checked (D-008). Per-passage outcome fix (empty vs invalid/failed; failed retries keep earlier facts) merged into main as 658c38b, 157 tests pass with an isolated Neo4j |
| GraphRAG retrieval | Done (code) | entity/one-hop expansion with hub damping, reserved slots in a fixed-size context (D-009); live run works end to end; benefit not yet measured |
| Context construction | Done (code) | generation/context.py: dedup, token budget, drop reasons |
| Grounded generation + citations | Done (code) | generation/ (Codex p3-gen, 1 review round); live check coverage 1.0, real streaming |
| LangGraph orchestration | Done (code) | retrieval stages as a LangGraph state graph (parallel dense/BM25); generation streams after it |
| Backend API | Done (code) | FastAPI (Codex p5-api, 1 review round): upload, library, delete, query, SSE stream; scripts/serve.sh; live HTTP run |
| Frontend (landing, upload, library, chat, citations, research mode) | Verified | Director's Cut home page + /workspace/ + 28-variant gallery published as 21a8bc9; acceptance 28/28 desktop and 28/28 mobile, frontend tests 17/17 (2026-12-03) |
| Authentication + document isolation | Done (code) | scrypt accounts + hashed bearer sessions in Neo4j, login and query rate limits, owner-scoped queries; cross-user access checked live |
| Observability | Not started |  |
| Dockerfile + compose | Not started |  |
| CI/CD (.github) | Not started |  |
| RAG/CODE/.env.example + root .env.example | Implemented |  |

## Testing

| Deliverable | Status | Evidence |
|---|---|---|
| Unit tests | In progress | release 21a8bc9: 145 passed, 14 skipped (no Neo4j); p17-eval: 156 passed with a throwaway Neo4j; frontend 17/17 (2026-12-03) |
| Integration tests (live NIM, marked) | Not started |  |
| API tests | Not started |  |
| Security tests | Not started |  |
| End-to-end tests | Not started |  |
| Deployment smoke tests | Not started |  |

## Research

| Deliverable | Status | Evidence |
|---|---|---|
| RESEARCH PAPERS/Papers | Implemented | 27 arXiv PDFs downloaded (gitignored, not redistributed) |
| RESEARCH PAPERS/LITERATURE_REVIEW.md | Not started |  |
| RESEARCH PAPERS/PAPER_SUMMARIES.md | Not started |  |
| RESEARCH PAPERS/REFERENCES.bib | In progress | build_bib.py ready; waiting for Semantic Scholar venue data (rate-limited) |
| RESEARCH PAPERS/RESEARCH_INDEX.md | Implemented | first pass from abstracts; full reading pending |
| RESEARCH PAPERS/RESEARCH_MATRIX.md | Not started |  |
| Problem statement, RQs, hypotheses | Not started |  |

## Experiments

| Deliverable | Status | Evidence |
|---|---|---|
| EXPERIMENTS/EXPERIMENTAL_METHODOLOGY.md | Not started |  |
| EXPERIMENTS/dataset_metadata | Not started |  |
| EXPERIMENTS/configurations | Not started |  |
| EXPERIMENTS/results | Not started |  |
| EXPERIMENTS/charts | Not started |  |
| EXPERIMENTS/notebooks | Not started |  |

## Academic deliverables

| Deliverable | Status | Evidence |
|---|---|---|
| Final_Report.docx | Not started |  |
| Final_Report.pdf | Not started |  |
| Final_Presentation.pptx | Not started |  |
| Final_Presentation.pdf | Not started |  |
| Presentation_Speaker_Notes.pdf | Not started |  |
| Defense_Demonstration_Guide.pdf | Not started |  |

## Supervisor meetings

| Deliverable | Status | Evidence |
|---|---|---|
| MEETING/00_SUPERVISOR_ROADMAP | Not started |  |
| MEETING/01_PROJECT_DEFINITION | Not started |  |
| MEETING/02_LITERATURE_REVIEW | Not started |  |
| MEETING/03_SYSTEM_ARCHITECTURE | Not started |  |
| MEETING/04_DOCUMENT_INGESTION | Not started |  |
| MEETING/05_CHUNKING_AND_EMBEDDINGS | Not started |  |
| MEETING/06_RETRIEVAL | Not started |  |
| MEETING/07_ADVANCED_RETRIEVAL | Not started |  |
| MEETING/08_GENERATION | Not started |  |
| MEETING/09_EVALUATION | Not started |  |
| MEETING/10_INTERFACE_AND_DEPLOYMENT | Not started |  |
| MEETING/11_FINAL_DEFENSE_PREPARATION | Not started |  |

## Jury

| Deliverable | Status | Evidence |
|---|---|---|
| JURY/JURY_QUESTIONS_AND_ANSWERS.pdf | Not started |  |
| JURY/DEFENSE_CHEAT_SHEET.pdf | Not started |  |
| JURY/MOCK_DEFENSE.pdf | Not started |  |

## Educational

| Deliverable | Status | Evidence |
|---|---|---|
| DETAILS/RAGIFY_COMPLETE_EXPLANATION.txt | Not started |  |
| DETAILS/RAGIFY_COMPLETE_COURSE.pdf | Not started |  |
| DETAILS/IMPLEMENTATION_JOURNAL.txt | In progress |  |
| DETAILS/CODE_WALKTHROUGH.txt | Not started |  |
| DETAILS/GLOSSARY.txt | Not started |  |
| DETAILS/INSTALLATION_GUIDE.txt | Not started |  |
| DETAILS/DEPLOYMENT_GUIDE.txt | Not started |  |
| DETAILS/TROUBLESHOOTING_GUIDE.txt | Not started |  |
| DETAILS/LEARNING_ROADMAP.txt | Not started |  |

## Diagrams

| Deliverable | Status | Evidence |
|---|---|---|
| DIAGRAMS/RAGIFY_WORKFLOW.png | Not started |  |
| DIAGRAMS/RAGIFY_KEYWORDS.png | Not started |  |
| DIAGRAMS/SYSTEM_ARCHITECTURE.png | Not started |  |
| DIAGRAMS/DATA_FLOW.png | Not started |  |
| DIAGRAMS/SEQUENCE_DIAGRAM.png | Not started |  |
| DIAGRAMS/DOCUMENT_LIFECYCLE.png | Not started |  |
| DIAGRAMS/NVIDIA_NIM_INTEGRATION.png | Not started |  |
| DIAGRAMS/DEPLOYMENT_ARCHITECTURE.png | Not started |  |
| DIAGRAMS/sources | Not started |  |

## Publication & deployment

| Deliverable | Status | Evidence |
|---|---|---|
| README.md | Not started |  |
| OTHER IDEAS.md | Not started |  |
| Secret scan | In progress | pattern scan of each pushed diff (keys, tokens, private keys, credentials), no hits for 21a8bc9; no dedicated scanner (gitleaks) installed |
| GitHub repository published + verified | Verified (public) | Clean snapshot, AhmedkhalilDAOUDI/RAGIFY, public by the student's choice; main = 21a8bc9 confirmed via GitHub API; no workflows, Pages, webhooks, deployments or linked Vercel project |
| Production deployment verified | Not started |  |
