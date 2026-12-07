# Blocker register

| ID | Blocked task | Cause | Evidence | Impact | Required user action | Work that continues |
|---|---|---|---|---|---|---|
| B-003 | `.claude/settings.json` (pre-approved commands) | Auto-mode classifier refused self-permission change | session record 2026-12-02 | More approval prompts only | Optional: add it yourself | All |
| B-004 | Live calls from Codex | Codex `workspace-write` sandbox has no network | AGENTS.md | Codex cannot run live NIM/web checks | None (by design; Claude runs live calls) | All |

## Resolved
- B-005 (2026-12-02): Codex quota reset at 19:28; both reviews ran, findings fixed, p7-harness and p8-frontend merged.
- B-006 (2026-12-02): graph extraction failed for 628 indexing attempts with HTTP 429 (NVIDIA per-minute limit on the extraction model; 3 retries spanning ~3.5 s were shorter than the window). Indexer restarted with `NVIDIA_MAX_RETRIES=8` (backoff to ~90 s, Retry-After honoured); every document since extracts. No code change.
- B-001 (2026-12-02): student confirmed the degree name "Executive Master Data Engineering" (matches the cover page).
- B-002 (2026-12-02): student confirmed GraphRAG as an evaluated condition; D-004 accepted.

## 2026-12-03 p14 landing variants: Codex usage limit
- 05:5x UTC: all 21 Codex jobs (p14-codex-*) failed with "You've hit your usage limit ... try again at 6:15 AM".
  Round-1 reworks of 5 redesigns and 10 new variants stopped within 1-5 min; 6 new variants stopped mid-build
  (partial files in their worktrees, uncommitted). The merged versions on agent/claude/p13-claude are round 0.
- Earlier (~04:2x UTC) the Claude 5-hour limit stopped 5 Claude subagents; all resumed after reset.
- Plan: resume in priority order after 06:15 UTC, a few at a time.

## 2026-12-03 06:50 UTC — Codex usage limit again (p14)
Codex hit its usage limit during the p14 round-1 batch; next reset 11:15 UTC. Completed before the cut: redesign reworks (all 6 incl. round 2 for 4), new builds scanner-comparison, lens-grid, neural-pathway, intelligence-layer, experiments-gallery, data-signal; reworks book-library, paper-cupboard, sun-timeline. Cut off mid-work: transform-data, paper-craft. Not started: box-set, infinity-zoom, forge-gate, ai-workflow, halftone-faq reworks. Plan: Claude takes the remaining fixes back and verifies in the browser.
