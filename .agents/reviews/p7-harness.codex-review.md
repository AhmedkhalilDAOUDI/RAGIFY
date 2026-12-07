# Codex Review

Target: branch diff against main

The harness can report results from an incomplete graph or a mixed-configuration run, and its headline retrieval comparison does not match the generator’s retrieval depth. These issues can materially distort the evaluation.

Full review comments:

- [P1] Fail indexing when graph extraction remains incomplete — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p7-harness/RAG/CODE/evaluation/build_index.py:69-71
  When extraction fails, `RagPipeline.index()` returns a warning rather than raising, so this loop records the article as indexed and `build_index` can exit successfully with an incomplete graph. A subsequent GraphRAG evaluation then measures a partially built index without warning. Count a non-`done` graph status as a failure when graph building is enabled.

- [P1] Use the generation retrieval depth for headline Recall@8 — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p7-harness/RAG/CODE/evaluation/run.py:38-40
  For retrieval runs, `top_k=16` makes GraphRAG reserve its graph slots at positions 15–16, whereas generation uses `top_k=8` and reserves them at positions 7–8. Thus the headline Recall@8 and nDCG@8 do not measure the retrieval list actually supplied to generation, potentially hiding the graph's effect. Evaluate the eight-source ranking separately from the top-16 sensitivity run.

- [P2] Reject resume runs with a different configuration — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p7-harness/RAG/CODE/evaluation/run.py:87-91
  If an existing output directory is reused with a different split, kind, modes, model, or pipeline settings, this overwrites `config.json` but skips previously successful `(qid, mode)` records. The resulting report attributes old results to the new configuration and can mix incompatible conditions. Compare the existing configuration before resuming or require a new output directory.

- [P2] Preserve failed attempts separately from final run errors — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p7-harness/RAG/CODE/evaluation/report.py:188-189
  On a resumed run, failed `(qid, mode)` pairs are retried and may succeed, but their earlier error records remain in `raw.jsonl`. The report counts every historical error even after the successful record replaces it in `per_query`, so its error total contradicts the reported sample. Deduplicate attempts by `(qid, mode)` for final outcomes and report retry history separately.
