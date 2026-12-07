# Codex Review

Target: branch diff against main

The pipeline has actionable retrieval and streaming regressions under valid requests and failure conditions. The included tests do not cover these cases.

Full review comments:

- [P2] Preserve enough candidates to satisfy top_k after reranking — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p5-pipeline/RAG/CODE/pipeline/service.py:181-182
  When `top_k` exceeds the default `rerank_depth` of 40, `hybrid_rerank` and `graphrag` discard candidates before reranking, so a valid request such as `top_k=80, candidates=100` can return at most 40 chunks even when more are available. Keep at least `top_k` candidates in the rerank pool, or reject settings that cannot satisfy the request.

- [P2] Emit a final event when LLM-only streaming fails — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p5-pipeline/RAG/CODE/pipeline/service.py:250-253
  If the NIM stream exhausts its token budget or fails after emitting a delta, the `llm_only` branch propagates the exception and leaves consumers with a partial answer but no `reset` or `final` event. Grounded streaming already handles these failures through `answer_stream`; apply equivalent recovery to this branch so the stream has a defined outcome.

- [P2] Deduplicate graph-expanded chunk IDs before reranking — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p5-pipeline/RAG/CODE/pipeline/service.py:167-171
  If graph expansion reaches the same chunk through multiple paths, each occurrence is appended to `added` because the check only tests the original ranking. The reranker then receives duplicate passages and the result can contain duplicate sources. Deduplicate returned IDs while retaining the intended graph score or explanation.
