# Codex Review

Target: branch diff against main

The new frontend retains one user's upload details across account switches, and research-only trace hydration adds avoidable work to ordinary queries. The six frontend logic tests pass, but they do not cover these cases.

Full review comments:

- [P1] Clear upload history when signing out — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p8-frontend/RAG/CODE/frontend/js/main.mjs:84-88
  If a second user signs in on the same browser tab, the previous user's upload cards remain in `#upload-list`, exposing document filenames and warnings across accounts. Sign-out clears the conversation but not this list. Clear account-specific UI state when ending the session, as required by [.agents/MASTER_DIRECTIVE.md:1625-1632](.agents/MASTER_DIRECTIVE.md#L1625-L1632).

- [P2] Avoid hydrating research-only chunks for every query — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p8-frontend/RAG/CODE/pipeline/service.py:253-258
  For a normal sparse or hybrid query with more matches than `top_k`, this hydrates every traced hit—including unselected hits—from Neo4j even when `research` is false and the API omits the trace. That adds an unnecessary database read to ordinary queries. Make trace labeling conditional on research mode or defer it until the trace is requested.
