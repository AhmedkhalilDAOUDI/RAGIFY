# Codex Review

Target: branch diff against main

The production entry point cannot run from the declared package, and a transient extraction failure can leave an uploaded document without recoverable graph data. Startup configuration and session lookup also need correction.

Full review comments:

- [P1] Include the graph package in the installed application — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p6-integrate/RAG/CODE/backend/main.py:15-15
  When the application is installed from its wheel rather than run from the source tree, this import fails with `ModuleNotFoundError: graph`. `RAG/CODE/pyproject.toml` lists packages for setuptools discovery but omits `graph*`. Include it so the new production entry point can start from an installed package.

- [P1] Make failed graph extraction recoverable — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p6-integrate/RAG/CODE/backend/main.py:35-38
  If a hosted extraction call fails during upload, `RagPipeline.index` has already persisted the document and chunks, but the upload fails before graph facts are written. Retrying the same file is treated as a duplicate and skips extraction, leaving its graph permanently incomplete. Make graph construction retryable or track and resume incomplete extraction.

- [P2] Load the documented environment file before startup — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p6-integrate/RAG/CODE/backend/main.py:3-4
  If an operator fills in `.env` and runs the documented `uvicorn backend.main:build_app --factory` command, startup fails because neither Uvicorn nor this factory loads that file; `NimSettings.from_env()` sees no `NVIDIA_API_KEY`. Load the file or document an explicit export/`--env-file` step. The repository specifies the key as an environment variable supplied in `.env` ([AGENTS.md:13](AGENTS.md#L13)).

- [P2] Avoid a global session cleanup on every authenticated request — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p6-integrate/RAG/CODE/backend/users_neo4j.py:48-51
  With a growing session table, every authenticated request executes an expired-session delete across all sessions before looking up its token. Only `token_hash` is indexed, so this adds a database scan and write to every request. Check expiry for the requested token and move global cleanup to a separate task or indexed operation.
