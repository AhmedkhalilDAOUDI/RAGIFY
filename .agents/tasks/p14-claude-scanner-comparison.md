# p14 brief: claude-scanner-comparison

Folder you own: `RAG/CODE/frontend/variants/claude-scanner-comparison/` (write nothing else).

Read: `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-present-spec.md` (the contract), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p13-variants-spec.md` (page rules), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-directions.md` (all directions; yours must stay distinct from every other row).

## Your direction
A side-by-side evidence scanner runs hybrid + rerank and GraphRAG on the same question; only the extra passage the graph found is highlighted (passage 6 via `PATH`). Worked example only: no scores, no benchmark claims.

## Scope
A new, complete landing page in this direction: header, hero, How it works (your own renderer on the shared story controller), retrieval modes, closing call to action, footer, Present mode. Follow p13-variants-spec.md for content and page rules, and p14-present-spec.md for the story and Present.

## Verification
Serve: the app already runs at http://127.0.0.1:8768/ from this worktree (`.worktrees/p13-claude`). Check in headless Chrome or the browser tools per "Done means". Commit nothing.
