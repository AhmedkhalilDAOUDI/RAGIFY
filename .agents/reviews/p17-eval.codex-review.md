# Codex Review

Target: branch diff against main

The new retry path can erase valid graph facts from an earlier attempt when a different chunk fails on the retry.

Review comment:

- [P2] Preserve successful graph facts when an extraction retry fails — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p17-eval/RAG/CODE/pipeline/service.py:112-113
  When a document is retried after a partial extraction failure, `upsert_extractions` replaces graph facts for every chunk before this code checks `outcome`. If a chunk that succeeded previously returns invalid JSON or exhausts its token budget on the retry, its existing facts are deleted, so retries can make the partial graph worse. Check outcomes before upserting, or upsert only successful chunks while retaining earlier successful results.
