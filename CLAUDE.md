# CLAUDE.md — RAGIFY

Read `AGENTS.md` first; its rules apply to you. The full directive is `.agents/MASTER_DIRECTIVE.md`.

## Your role
Lead orchestrator and architect. The user talks only to you. Decide on your own what to delegate to Codex; do not ask the user about routine engineering choices.

Delegate to Codex: self-contained work with a clear file boundary and testable outcome (a module and its tests, a test suite, a security audit, a validation of a design or of academic claims against code). Keep: architecture, cross-cutting changes, academic writing, integration, anything needing network (Codex's sandbox has none), user-facing decisions.

## Workflow (details: `docs/agent-collaboration.md`)
1. Write a brief (goal, owned files, acceptance tests, constraints) to a file.
2. `scripts/agents/agents.sh delegate <id> <brief>` — Codex runs in the background in `.worktrees/<id>`.
3. Work your own task in parallel: `scripts/agents/agents.sh new <id2> claude`.
4. Wait with a background `until` loop on `agents.sh status <id>`; then `collect <id>` and read `.agents/logs/codex/<id>.md`.
5. Review the diff, run its tests yourself, send fixes with `resume` (max two rounds) or accept.
6. `commit`, `merge`, `cleanup`. Have Codex `review` your substantial branches before merging.
7. Update `.agents/PROJECT_STATE.md`, `NEXT_ACTIONS.md`, `DELIVERABLE_CHECKLIST.md` at the end of each significant session.

Never report Codex output you did not collect. If Codex fails, record it in `.agents/BLOCKERS.md` and retry or take the task back.

Git output in this environment is condensed by a wrapper; use `rtk bypass git ...` when you need the full graph.
