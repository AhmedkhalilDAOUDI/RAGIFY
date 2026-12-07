# Project state

Last updated: 2026-12-03 evening (Claude Code)
Current phase: Phase 5 (evaluation). Site design chosen and published (Infinity Zoom: Director's Cut); evaluator and
graph-status fixes on a local branch; benchmark runs paused.
Last verified checkpoint: main @ merge of p9-site — 159 Python tests (incl. live Neo4j) + 8 frontend tests pass;
site checked in headless Chrome at 1280 px and 390 px, reduced motion, live assistant query.

## Implemented on main
- backend/nim: NIM client (embed, rerank, chat + stream, OCR), live-verified.
- ingestion/: validation + PDF/DOCX/MD/TXT parsing + hosted-OCR path, live-verified.
- preprocessing/: normalize, chunk_text, strategies (fixed/recursive/structure).
- retrieval/: BM25 (own, partitioned per owner), tokenizer, RRF/min-max fusion; Neo4jStore (documents, chunks,
  HNSW vector index with in-index owner filter); indexing pipeline (dedup before parsing, reindex on config change).
- generation/: context selection + dedup + token budget, versioned grounded prompt, citation parsing/coverage,
  streaming with StreamReset and one retry (Codex p3-gen).
- configs/docker-compose.yml: Neo4j 2026.10.2, localhost-only ports, memory-capped; container running.

- pipeline/: contract (RagService, QuerySettings, 6 modes) and RagPipeline (LangGraph retrieval graph, all modes).
- graph/ + retrieval/graph_store.py: evidence-validated entity/relation extraction (bolt-e4b, D-008), owner-scoped
  Neo4j knowledge graph with chunk provenance, graph expansion with reserved context slots (D-009).
- backend/api (FastAPI, accounts, rate limits, SSE), backend/users_neo4j.py, backend/main.py, scripts/serve.sh.
- Graph read API (Codex p9): `GET /api/graph`, `GET /api/graph/entities/{ekey}`, owner-scoped, live-tested.
- evaluation/ (p7): MultiHop-RAG loader, resumable indexer, run harness (top_k 8 headline, config-checked resume),
  metrics and report with superseded-attempt dedup.
- frontend/ (p8, p9): landing with five-stage WebGL scroll story (split, embed, link, retrieve, answer), living SVG
  logo, workspace (upload, library, chat with citations, research trace), knowledge-graph explorer, floating
  assistant on every page; reduced-motion and mobile layouts.

## Not yet started (code)
Observability, Dockerfile for the backend, CI.

## Design: Infinity Zoom: Director's Cut is the official site design (student decision, 2026-12-03)
- Built on branch agent/claude/p15-izdc (63a5424): one camera through one world for hero, How it works and
  Present; per-step title, body, in/does/out/why, example and a "Go deeper" / presenter-notes layer; EN/FR.
- Published release 21a8bc9 on GitHub main (fast-forward from 8cc8dfa), built in .worktrees/p16-publish on top of
  the snapshot lineage (`publish`), so the published backend keeps sign-in:
  - `/` = Director's Cut; `/workspace/` = the app with sign-in unchanged (dialog opens on arrival; cancel or sign
    out returns home); `/#workspace` redirects there; X-Frame-Options DENY kept.
  - `/variants/` gallery links all 28 variants (27 + Director's Cut) and compare-infinity-zoom.html.
  - Published folder names are neutral: template takes `<name>-a` (was claude-*) / `<name>-b` (was codex-*),
    single takes `<name>`, Director's Cut `infinity-zoom-directors-cut`. Gallery labels: Take A / Take B / One take.
  - Only RAG/CODE/frontend changed (165 files); story.mjs gained the custom-renderer hook (83c7934).
- Local main is NOT updated: it still has the old shelf landing and the no-sign-in backend. The local gallery
  branch agent/claude/p13-claude keeps the original folder names.
- Verified before push: variant acceptance 28/28 desktop + 28/28 mobile on 127.0.0.1:8769 (three desktop
  timing failures under load and one hung run passed when re-run alone), root page d/m, frontend tests 17/17,
  Python 145 passed / 14 skipped, gallery and compare links all 200, Open Workspace from root and a variant.

## Evaluation fixes (merged into local main 2026-12-03 as 658c38b; not pushed)
- Technical generation failures (token budget, broken stream) carry `AnswerResult.failure`; run.py records it
  and report.py scores such records as failed answers, never abstentions (also for older raw records, recognised
  by the exact failure sentences); new `technical_failure` metric.
- Graph extraction reports a per-passage outcome (ok / invalid / failed); a document is `done` only when every
  passage is ok, so a valid empty extraction completes while invalid or missing output stays failed and retryable.
- Codex review (P2): a failed retry could erase earlier valid facts; fixed in d7cad07 (only ok extractions are
  written).
- Tests: 157 passed after the fix (156 before), including integration tests run against a throwaway Neo4j container (port 17687, tmpfs,
  removed after). No API calls, no reindex, no benchmark run.

## Pending user decisions
Port the Director's Cut home page into local main? GitHub: clean snapshot published 2026-12-02; the repo is public and the student confirmed on 2026-12-03 that it stays public. B-001 resolved (Executive Master Data Engineering); B-002 resolved (GraphRAG is evaluated condition 6, D-004 accepted).
