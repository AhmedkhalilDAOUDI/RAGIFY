# Codex Review

Target: branch diff against main

The indexing path can expose cross-owner sparse results and mishandles duplicate uploads and configuration changes. The test runner could not run in this read-only environment because uv could not initialize its cache.

Full review comments:

- [P1] Isolate BM25 entries by owner — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-store/RAG/CODE/retrieval/indexing.py:56-58
  If one BM25 instance indexes documents for multiple owners, these unqualified chunk IDs are added to a shared index, and `BM25Index.search()` can return another owner's chunks. The Neo4j path filters by owner, but this sparse path does not. Partition BM25 indexes by owner or use owner-qualified IDs with an owner filter at search time.

- [P2] Check for duplicates before invoking OCR — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-store/RAG/CODE/retrieval/indexing.py:42-44
  For a scanned PDF uploaded again by the same owner, `ingest()` runs hosted OCR before `find_by_sha256()` detects the duplicate. Repeated uploads therefore make unnecessary NIM calls and incur latency even though indexing is skipped. Validate and hash the bytes, check the store, then parse and OCR only if the document is new.

- [P2] Allow reindexing when indexing settings change — /Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-store/RAG/CODE/retrieval/indexing.py:44-46
  If an existing document is submitted with a different chunk strategy, size, or overlap, the SHA-only duplicate check returns immediately and leaves its old chunks and embeddings in the store. The new settings never take effect. Compare the stored indexing configuration before skipping, or provide an explicit reindex path.
