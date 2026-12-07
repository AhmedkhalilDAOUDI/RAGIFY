# Agent collaboration: mechanism, configuration, commands, limits

## Mechanism
- Codex CLI `@openai/codex` 0.173.0 at `~/.local/bin/codex`, signed in with the ChatGPT account (`codex login status` → "Logged in using ChatGPT"). No API key is used.
- Delegation goes through the official Codex plugin for Claude Code (`codex@openai-codex`, v1.0.6). Its `codex-companion.mjs` starts Codex through `codex app-server`, runs jobs in the background, and tracks each job (status, log, final message, thread id) per workspace.
- MCP: Codex 0.173 has no `codex mcp-server` subcommand (only `codex mcp` to manage Codex's own MCP clients, and the experimental `app-server`). The plugin's app-server route is the supported one, so no MCP server is configured.
- Isolation: every task gets a git worktree `.worktrees/<id>` on branch `agent/<owner>/<id>`. Codex runs there with sandbox `workspace-write` and approval policy `never`: it can read, edit and run tests inside its worktree, but cannot write elsewhere. No sandbox bypass flags are used.
- Codex cannot write the shared `.git` directory from inside its sandbox, so it does not commit; Claude reviews and commits.

## Configuration (all project-level)
| File | Purpose |
|---|---|
| `AGENTS.md` | Shared rules (Codex reads it) |
| `CLAUDE.md` | Orchestrator rules for Claude Code |
| `scripts/agents/agents.sh` | Orchestration CLI |
| `.agents/TASKS.md` | Append-only task ledger |
| `.agents/tasks/<id>.md` | Task brief (the handoff to Codex) |
| `.agents/logs/codex/<id>.md` | Collected Codex final message + diff; reviews in `.agents/reviews/` |
| `.gitignore` | Ignores `.worktrees/` |

Nothing was changed in `~/.codex/config.toml` or global Claude settings. Repo-local git identity is set to Khalil Daoudi.

## Commands
```bash
scripts/agents/agents.sh delegate <id> brief.md   # Codex starts in background
scripts/agents/agents.sh new <id> claude          # Claude's own parallel worktree
scripts/agents/agents.sh status [id]
scripts/agents/agents.sh collect <id>             # writes .agents/logs/codex/<id>.md
scripts/agents/agents.sh resume <id> "fix X"      # follow-up on the same Codex thread
scripts/agents/agents.sh review <id>              # Codex reviews a branch vs main
scripts/agents/agents.sh commit <id> "message"
scripts/agents/agents.sh merge <id>
scripts/agents/agents.sh cleanup <id>
```
Plugin slash commands also work inside Claude Code: `/codex:status`, `/codex:result`, `/codex:cancel`, `/codex:review`.

## Failure recovery
- Job failed or stalled: `status <id>` shows it; `cancel <id>`, then `resume <id> "..."` or delegate again with a sharper brief.
- Bad result: the worktree branch is never merged; `cleanup <id>` and `git branch -D agent/codex/<id>`.
- Session restart: state lives in git branches, `.agents/`, and the plugin's job store; `status` with no id lists every worktree.

## Limits
- Codex usage counts against the ChatGPT plan's Codex limits.
- Network inside the Codex sandbox follows Codex's defaults (normally off in `workspace-write`): dependency installs may need to be done by Claude in the worktree first.
- Job state is keyed by worktree path; after `cleanup` the job's status is no longer listed by `status`, but `.agents/logs/` keeps the result.
- The companion plugin path is versioned; `agents.sh` picks the newest installed version.
