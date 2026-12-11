# Project state

Last updated: 2026-12-08
Current work: prepare a fresh English PFE report and defense deck. Local main was at `5d2faff` during the audit, with existing uncommitted changes.

## Academic reset

On 8 December 2026, the student chose to retire the previous report and presentation drafts and start anew. See D-010. All old drafts are now in `TRASH/`, which is git-ignored. They were moved, not deleted, in two steps:

- **4 December 2026, 21:53 local time:** the 24 `Final_Report_{EN,FR}.{docx,pdf}` exports.
- **8 December 2026:** everything else, at the student's request.
  - 161 more files from `RAPPORT ET PRESENTATION/`: the defense deck and rehearsal notes, the supervisor summary and dashboard PDFs, the sources and build scripts, and the review notes and backups. They now sit in `TRASH/RAPPORT ET PRESENTATION/` (187 files in all).
  - The whole of `RAGIFY_ACADEMIC_CANDIDATE_2026-12-05/` (100 files), now at `TRASH/RAGIFY_ACADEMIC_CANDIDATE_2026-12-05/`.
  - The three old supervisor notes from `STATUS/` (`CHECKLIST_ENVOI_ENCADRANT_2026-12-04.md` and `STATUT_ENCADRANT_2026-12-04.md`/`.pdf`), now in `TRASH/STATUS/`.

**Checks:** `TRASH/` holds 290 files, matching the file counts before the move, with no name collisions. The two original folders are gone. Nothing was tracked by git, so git records no change.

**What stays outside `TRASH/`:**
- the official cover template `Page_de_garde_Rapport_PP_MSDE-ed7.docx`;
- in `STATUS/`: `FINAL_ACADEMIC_HANDOFF_2026-12-05.md`, kept as an evidence pointer, plus the 7 and 8 December audit, briefing and outline files.

**Protected folders are intact,** with no tracked deletions: `RAG/CODE/`, `EXPERIMENTS/`, `RESEARCH PAPERS/` and `DETAILS/RAGIFY_COURSE/` (20 files). No Codex moved-paths list existed; this inventory comes from the files on disk. The uncommitted code changes in `RAG/CODE` predate this audit.

**Where the evidence lives.** On 8 December 2026, byte-identical copies were made in `EVIDENCE_ARCHIVE/2026-12-08/` (git-ignored; SHA-256 manifest included). It holds: the sealed held-out run (sealed hashes unchanged, key preserved but not inspected); the frozen synthetic corpora, questions and rubric; the ISO 9001 aggregate JSON files only, with no ISO text or per-case files; and the full WCAG 2.1 benchmark. The temporary originals are untouched.

## Evidence for the new English deliverables

| Track | Verified scope and reporting boundary |
| --- | --- |
| Private ISO 9001 | Sealed local sparse retrieval aggregate: full reference evidence at top 8 for 95/100, after packing for 94/100, and evidence-gate passes for 91/100. The 20 unsupported controls had zero gate passes. These measure retrieval and checker behavior. Primary full-subset grading record for the reported 78/91: `NOT_FOUND` in the local audit. Exclude the figure. The 66-response prompt retest has 11/13 answerable reply shapes and 20/20 unsupported refusal shapes in each arm, with zero semantic judgments in its aggregate. |
| ISO evidence gate figures (10 Dec) | Current: 91/100 answerable gate passes, 0/20 unsupported (8 Dec sealed run, corrected key, native clause-heading parser; record in `EVIDENCE_ARCHIVE/2026-12-08/iso9001_aggregates/sealed/`). 29/100 = prior key, 7 Dec labels; 60/100 = corrected key, 7 Dec labels; the 60->91 gain is parser commit bd44e77, written on this document after the 60 run (development-set result, partly circular with the heading-derived key). 32/100 = 10 Dec replay on the prior key, superseded. Remaining 9 failures: 6 retrieval/packing, 2 gate design, 1 paraphrase; no key error or proven checker bug (key-joined self-check, Codex recheck pending). bd44e77 cherry-picked onto local main as 51113ee (181 passed, 13 skipped); not pushed. Details: iso120-rerun `benchmark_120_20261206/results/EVIDENCE_GATE_FIGURES_2026-12-10.md`. |
| ISO 120 rerun (9 Dec) | Same frozen questions on deploy 9a6fc9e: answerable replies 49/100 against 66/100 on 7 Dec. Refusals rose from 28 to 50. Unsupported questions: 20/20 refused in both runs. d550ac9 changed the prompt as well as adding the retry, so the drop has two confounded causes. Paired local test (10 Dec, same model, passages and cached first draft; only the retry varies; retry-on arm reproduced v2 exactly 120/120): retry off 63 replies, 5 flagged, 31 refusals, 1 error; retry on 49 / 0 / 50 / 1. The retry fired on 40 answerable cases (14 reply->refusal, 5 flagged->refusal, 21 reworded) and on no unsupported case. Correctness is ungraded: blind A/B page in `results/retry_ab/` awaits the owner's grades; no retry policy decision yet. Details are in the private `benchmark_120_20261206/results/RERUN_2026-12-09.md` (iso120-rerun worktree). |
| French WCAG 2.1 | Local sparse retrieval on public source material: provisional exact-span coverage 88/100 at top 8 and 85/100 after packing. The separate semantic context audit has 89 sufficient, 8 insufficient and 3 uncertain answerable contexts. No product gate or generation score was measured. |
| Synthetic `heldout_v1` | Matched `hybrid_rerank` and `graphrag` comparison on 30 multi-hop, 8 single-source and 10 unsupported questions. Multi-hop required documents shown: 18/30 vs 23/30. Factual completeness: 17/30 vs 22/30. Fully attributed: 15/30 vs 19/30. Exact paired p-values are 0.180, 0.180 and 0.289, respectively. No statistically significant difference was established. The run used a deterministic local embedding and reranking adapter. Both arms had 10/10 unsupported refusal-shaped responses, with strict refusal judgments unresolved for some rows. Query median/p95 in seconds: 0.596/1.532 vs 0.645/1.435. Report graph construction separately. See `EXPERIMENTS/heldout_v1_paired/PAIRED_RESULTS.md`. |
| Acceptance v3 (10 Dec) | The independent recheck of 7b3bc95 withheld sign-off (18 failing tests: 13 checker false passes, 1 false rejection, 4 citation-parser cases). Fixed in product/verify-fixes 5db3dce: all 46 checker tests pass, pipeline suite 248 passed / 21 skipped, saved v2 captures still 15/15, parser output identical on 276 saved answers. Not merged into deploy, not pushed; a second independent recheck is pending. |
| MultiHop-RAG | Frozen six-condition protocol in `EXPERIMENTS/PROTOCOL.md`. The offline BM25 development baseline covered 150 answerable questions and reported 75.11% evidence Recall@8, 149/150 with any evidence and 73/150 with all evidence. Addendum (`precision_ndcg_addendum/`): MRR@8 0.839, nDCG@8 0.704, article Precision@8 0.234 (ceiling about 0.33 with 2.6 relevant articles), chunk Precision@8 0.474; @16: Recall 0.842, nDCG 0.744. BM25 only, dev split: not pipeline or test figures. The comparative test-split run remains incomplete. Historical graph statuses need revalidation. |

## Historical engineering checkpoints

The following engineering notes record earlier snapshots. The earlier p9-site checkpoint reported 159 Python tests including live Neo4j and 8 frontend tests, alongside browser checks at desktop and mobile sizes.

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
