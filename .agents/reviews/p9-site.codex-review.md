# Codex Review

Target: branch diff against main

The new graph and assistant flows can expose account-specific content after an account change or session expiry. The eight frontend logic tests pass, but they do not cover these asynchronous session transitions.

Full review comments:

- [P1] Discard graph responses after an account change — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p9-site/RAG/CODE/frontend/js/graph.mjs:341-346
  If a user signs out while `/api/graph` is in flight, `reset()` clears the graph but the old `load()` can still resolve and repopulate it with that user's entities. A subsequent user on the same tab can then see the prior account's graph. Guard the response with a request generation or abort it on reset before applying the payload.

- [P1] Clear assistant turns when authentication expires — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p9-site/RAG/CODE/frontend/js/main.mjs:49-51
  When an API request returns 401, `handleError()` calls `showLanding()` without removing assistant turns; only the explicit sign-out handler removes them. Opening the floating assistant after expiry still exposes the previous account's questions and answers, including if another person uses the same tab. Clear the log in the shared landing/account-reset path.
