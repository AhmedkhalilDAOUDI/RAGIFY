#!/usr/bin/env bash
# Claude <-> Codex orchestration for RAGIFY.
# Codex runs through the official Codex companion (Claude Code plugin "codex@openai-codex"),
# sandboxed to workspace-write inside its own git worktree on branch codex/<id>.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
WT_DIR="$ROOT/.worktrees"
TASKS="$ROOT/.agents/tasks"
LOGS="$ROOT/.agents/logs/codex"
REVIEWS="$ROOT/.agents/reviews"
HANDOFFS="$ROOT/.agents/handoffs"
LEDGER="$ROOT/.agents/TASKS.md"
BASE="${BASE:-main}"

companion() {
  local c
  c="$(ls -d "$HOME"/.claude/plugins/cache/openai-codex/codex/*/scripts/codex-companion.mjs 2>/dev/null | sort -V | tail -1)"
  [ -n "$c" ] || { echo "Codex plugin not found. Install it in Claude Code: codex@openai-codex" >&2; exit 1; }
  node "$c" "$@"
}

die() { echo "error: $*" >&2; exit 1; }
need_id() { [[ "${1:-}" =~ ^[a-z0-9][a-z0-9-]*$ ]] || die "task id must match [a-z0-9-]+"; }
ledger() { printf '| %s | %s | %s | %s |\n' "$(date '+%Y-%m-%d %H:%M')" "$1" "$2" "$3" >> "$LEDGER"; }

usage() {
  cat <<'EOF'
scripts/agents/agents.sh new <id> <owner:claude|codex>   create worktree .worktrees/<id> on branch agent/<owner>/<id>
scripts/agents/agents.sh delegate <id> <brief-file|->     new codex worktree + background Codex task from a brief
scripts/agents/agents.sh status [id]                      Codex job status (all codex worktrees if no id)
scripts/agents/agents.sh collect <id>                     save Codex result + diff to .agents/logs/codex/<id>.md
scripts/agents/agents.sh resume <id> <prompt>             send follow-up to the same Codex thread (fix review findings)
scripts/agents/agents.sh review <id>                      Codex reviews branch of worktree <id> against main (use for Claude's work)
scripts/agents/agents.sh commit <id> <message>            commit the worktree's changes on its branch (as Khalil)
scripts/agents/agents.sh merge <id>                       merge branch into main (--no-ff) after review
scripts/agents/agents.sh cancel <id>                      cancel the running Codex job
scripts/agents/agents.sh cleanup <id>                     remove worktree (branch kept)
EOF
}

cmd="${1:-}"; shift || true
case "$cmd" in
  new)
    need_id "${1:-}"; id="$1"; owner="${2:-}"
    [[ "$owner" == claude || "$owner" == codex ]] || die "owner must be claude or codex"
    [ -e "$WT_DIR/$id" ] && die "worktree $id exists"
    git -C "$ROOT" worktree add -q -b "agent/$owner/$id" "$WT_DIR/$id" "$BASE"
    ledger "$id" "$owner" "created"
    echo "$WT_DIR/$id"
    ;;
  delegate)
    need_id "${1:-}"; id="$1"; src="${2:-}"
    [ -n "$src" ] || die "brief required (file path or - for stdin)"
    brief="$TASKS/$id.md"
    if [ "$src" = "-" ]; then cat > "$brief"; elif [ "$(cd "$(dirname "$src")" && pwd)/$(basename "$src")" != "$brief" ]; then cp "$src" "$brief"; fi
    "$0" new "$id" codex >/dev/null
    # SHARE="file1 file2": copy untracked inputs (e.g. the spec PNG) into the worktree
    for f in ${SHARE:-}; do cp "$ROOT/$f" "$WT_DIR/$id/"; done
    prompt="$(cat "$brief")

Rules: work only inside this directory. Do not commit, push or touch git config.
Run the relevant tests before finishing. End with a handoff: files changed, tests run and results, open issues."
    companion task --background --write --cwd "$WT_DIR/$id" "$prompt"
    ledger "$id" codex "delegated"
    ;;
  status)
    if [ -n "${1:-}" ]; then companion status --cwd "$WT_DIR/$1"
    else for d in "$WT_DIR"/*/; do [ -d "$d" ] || continue; echo "== $(basename "$d")"; companion status --cwd "$d" 2>&1 | head -20; done; fi
    ;;
  collect)
    need_id "${1:-}"; id="$1"; wt="$WT_DIR/$id"; out="$LOGS/$id.md"
    {
      echo "# Codex result: $id"; echo
      echo "## Codex final message"; companion result --cwd "$wt" 2>&1; echo
      echo "## Diff vs $BASE"; echo '```diff'
      mb="$(git -C "$wt" merge-base "$BASE" HEAD)"; git -C "$wt" add -A -N . && git -C "$wt" diff "$mb" --stat && git -C "$wt" diff "$mb"
      echo '```'
    } > "$out"
    ledger "$id" codex "collected -> .agents/logs/codex/$id.md"
    echo "$out"
    ;;
  resume)
    need_id "${1:-}"; id="$1"; shift
    companion task --background --write --resume-last --cwd "$WT_DIR/$id" "$*"
    ledger "$id" codex "resumed with follow-up"
    ;;
  review)
    need_id "${1:-}"; id="$1"
    companion review --wait --base "$BASE" --scope branch --cwd "$WT_DIR/$id" | tee "$REVIEWS/$id.codex-review.md"
    ledger "$id" codex "reviewed -> .agents/reviews/$id.codex-review.md"
    ;;
  commit)
    need_id "${1:-}"; id="$1"; shift; wt="$WT_DIR/$id"
    git -C "$wt" add -A && git -C "$wt" commit -q -m "$*" && git -C "$wt" log --oneline -1
    ;;
  merge)
    need_id "${1:-}"; id="$1"
    br="$(git -C "$WT_DIR/$id" branch --show-current)"
    [ -z "$(git -C "$WT_DIR/$id" status --porcelain)" ] || die "uncommitted changes in $id; run commit first"
    git -C "$ROOT" merge --no-ff -q -m "Merge $br" "$br"
    o="${br#agent/}"; ledger "$id" "${o%%/*}" "merged into $BASE"
    ;;
  cancel)  need_id "${1:-}"; companion cancel --cwd "$WT_DIR/$1"; ledger "$1" codex "cancelled" ;;
  cleanup) need_id "${1:-}"; git -C "$ROOT" worktree remove "$WT_DIR/$1"; ledger "$1" - "worktree removed" ;;
  *) usage ;;
esac
