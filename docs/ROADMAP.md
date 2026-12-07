# RAGIFY roadmap and master task graph

Phases follow directive section 32. Owner: C = Claude Code, X = Codex. `->` = depends on. Tasks in the same wave with disjoint files run in parallel.

## Phase 0 — Environment and coordination (done 2026-12-02)
- P0-1 C Codex integration, worktrees, orchestration script — Verified
- P0-2 C+X Parallel execution test (chunker / skeleton) with cross-review — Verified
- P0-3 C Directive saved, layout, coordination files, checklist — Implemented

## Phase 1 — Technology validation and NVIDIA discovery (in progress)
- P1-1 C Live NIM discovery: models, endpoints, formats — Implemented (`DETAILS/NVIDIA_NIM_MODELS.txt`)
- P1-2 X Independent stack review + NIM client module with mocked tests (task `p1-nim`) — In progress
- P1-3 C Reconcile Claude/Codex stack findings -> TECHNOLOGY_MATRIX, SELECTION_AND_JUSTIFICATION, ARCHITECTURE  (-> P1-2)
- P1-4 C Verify NIM client against live API (-> P1-2)
- P1-5 C Official-doc verification: rate limits, context lengths, Neo4j vector/full-text capabilities

## Phase 2 — Academic research (parallel with Phase 3 wave 1)
- P2-1 C Literature search, verified BibTeX, paper downloads (legal only)
- P2-2 C Problem statement, research questions, hypotheses, protocol (frozen before final results)
- P2-3 X Methodology validation review (-> P2-2)
- P2-4 C Meetings 01–03 materials (-> P2-2, P1-3)
- P2-5 C Dataset selection with licences and relevance judgments

## Phase 3 — Core pipeline (wave 1 parallel)
- P3-1 X Ingestion: PDF/DOCX/MD/TXT parsing, metadata, duplicate detection, hosted OCR path (-> P1-2)
- P3-2 C Neo4j schema, Docker compose, indexing (vector + full-text) (-> P1-3)
- P3-3 X Chunking strategies for experiments (fixed, recursive, structure-aware) extending `preprocessing/chunking.py`
- P3-4 C Dense retrieval + grounded generation baseline with citations (-> P3-2)
- P3-5 X Retrieval/generation test suites (-> P3-1, P3-4)

## Phase 4 — Advanced retrieval
- P4-1 X BM25 retrieval + RRF fusion; P4-2 C reranking stage; P4-3 C knowledge-graph extraction (LLM) + GraphRAG expansion; P4-4 C LangGraph pipeline

## Phases 5–11
Platform (backend API, frontend, research mode) -> production engineering (auth, isolation, threat model, CI/CD, Docker) -> final experiments and charts -> report, presentation, meetings 04–11, jury -> course and explanations -> GitHub + deployment (approvals required) -> independent audits by both agents.
Documentation, journal and the first-principles explanation are updated in every phase.
