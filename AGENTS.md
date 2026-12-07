# AGENTS.md — RAGIFY

Shared engineering instructions for every agent on this repository. Codex reads this file; Claude Code reads `CLAUDE.md`, which defers to this one. The full user directive is `.agents/MASTER_DIRECTIVE.md` and wins over anything here.

## Project
RAGIFY is a Master's final-year project (PFE): a scientifically evaluated, production-grade Retrieval-Augmented Generation platform for intelligent document processing.
- Student: Daoudi Ahmed Khalil. Supervisor: Dr. Abdelali El Bouchti. Degree: Executive Master Data Engineering (confirmed by the student 2026-12-02; use this exact name, not "MDSE"). Academic year 2025/2026. Institution: École Hassania des Travaux Publics (EHTP), from the official cover page.
- Language of every deliverable: English.
- Technology specification: `image-1796220487598.png` (project brief: Knowledge Graph + LLM; LLM, RAG, LangGraph, GraphRAG, OCR, Neo4j, Docker). Do not replace a specified technology without a documented justification; significant substitutions need user approval.

## Hard constraints
- All neural inference (embeddings, reranking, LLM, model-based evaluation, neural OCR) runs on NVIDIA-hosted NIM APIs. No Ollama, LM Studio, local Hugging Face models, local weights, self-hosted NIM containers or local GPU use.
- API key comes only from the env var `NVIDIA_API_KEY` (in `.env`, gitignored). Never hardcode, print, log or commit it, and never send it to the frontend.
- No paid services, installs, auth changes, publication or destructive git operations without user approval.
- Never fabricate results, tests, citations, Codex participation, supervisor feedback, deployments or dates.
- Never mention Claude, Codex, Anthropic, OpenAI tooling or AI co-authorship in code, commits or public text. No Co-authored-by trailers. Commit identity: repo-local config (Khalil Daoudi).
- The Mac has 8 GB RAM: keep containers small.

## Layout
- Application code: `RAG/CODE/` (`backend`, `frontend`, `ingestion`, `preprocessing`, `retrieval`, `generation`, `evaluation`, `tests`, `scripts`, `configs`). Python packages are imported with `RAG/CODE` as the root (e.g. `from preprocessing.chunking import chunk_text`).
- Academic and educational deliverables: `RAPPORT ET PRESENTATION/`, `DETAILS/`, `RESEARCH PAPERS/`, `MEETING/`, `JURY/`, `DIAGRAMS/`, `EXPERIMENTS/`, `docs/`.
- Coordination: `.agents/` (see below). Orchestration CLI: `scripts/agents/agents.sh`.
- Test command: `RAG/CODE/scripts/test.sh` (wraps `uv run` with the declared dependencies; the default `python3` has no pytest). Add new dependencies to both `RAG/CODE/pyproject.toml` and this script.

## Parallel work rules
- One task = one worktree `.worktrees/<id>` on branch `agent/<owner>/<id>`, created from current `main`. Never edit another task's worktree or `main` directly while tasks run.
- Each brief in `.agents/tasks/<id>.md` lists the files the task owns. Two running tasks never own the same file.
- Codex does not commit, push or change git config; Claude reviews and commits.
- Codex's sandbox treats `.agents/` as read-only. Codex writes its reviews and handoffs to `agent-out/` in its worktree; Claude moves them into `.agents/` and deletes `agent-out/` before merging.
- Codex's sandbox has no network. Tasks needing live HTTP (NVIDIA API, web) are split: Codex writes the code/tests with mocks; Claude runs the live calls and feeds back real output.

## Coordination files (`.agents/`)
| File | Writer | Content |
|---|---|---|
| `MASTER_DIRECTIVE.md` | user | Full directive, read-only |
| `PROJECT_STATE.md` | Claude | Current phase, verified checkpoint, decisions pending |
| `STATUS.md` | Claude | Short status per workstream |
| `NEXT_ACTIONS.md` | Claude | Ordered next steps |
| `TASKS.md` | `agents.sh` | Append-only task ledger |
| `DELIVERABLE_CHECKLIST.md` | Claude | Every deliverable with status + evidence |
| `BLOCKERS.md` | Claude | Blocker register |
| `tasks/<id>.md` | Claude | Task brief |
| `handoffs/<id>.md` | task owner | Handoff (format below) |
| `reviews/<id>.<reviewer>-review.md` | reviewer | Review findings |
| `logs/claude/`, `logs/codex/` | per agent | Execution logs, never written by the other agent |

Statuses: Not started, In progress, Implemented, Tested, Reviewed, Verified, Blocked. "Verified" needs evidence (command + result, file, URL).

## Handoff format (end of every task)
```
## Handoff: <task-id>
Objective / Agent / Dependencies:
Files changed:
Decisions (and alternatives rejected):
Tests run: <command> -> <actual result>
Known limitations / open questions:
Next actions:
```

## Session start (every agent, every session)
Read `MASTER_DIRECTIVE.md`, `PROJECT_STATE.md`, `NEXT_ACTIONS.md`, `TASKS.md`; run `git status` and `git log --oneline -15`; resume from the last verified checkpoint.

## Review
Significant work gets one cross-review: Claude reviews Codex diffs before merge; Codex reviews Claude branches (`agents.sh review <id>`). At most two fix rounds; unresolved significant trade-offs go to the user.
