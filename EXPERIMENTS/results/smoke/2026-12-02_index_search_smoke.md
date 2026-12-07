# Smoke run (illustrative, not an experiment) — 2026-12-02

Purpose: verify the offline indexing pipeline and dense/BM25 retrieval end to end with live services.
Setup: 3-section synthetic handbook written for this test (Markdown), strategy=structure, size=300, overlap=40;
embeddings nvidia/nemotron-3.5-embed-1b (2048-d, passage/query); Neo4j 2026.10.2 Community vector index (cosine);
backend BM25 (k1=1.2, b=0.75). Branch agent/claude/p3-store.

Indexing: 3 chunks; timings parse 0.000 s, chunk 0.000 s, embed 0.536 s, store 0.202 s, total 0.742 s.

Q1 "How long until my travel costs are paid back?"
  dense: Expense reimbursement 0.711, Leave policy 0.563, IT security 0.552
  BM25 : Expense chunk 2.26 (terms: travel, are), Leave chunk 0.95 (paid)
Q2 "Do I need two-factor login when working from home?"
  dense: IT security 0.691, Leave policy 0.564, Expense reimbursement 0.536
  BM25 : IT chunk 1.06 (factor), Leave chunk 0.95 (two — matched "two weeks")
Isolation: a different owner's dense search returned 0 hits. Cleanup: document and chunks deleted.

Observation (n=2, not a result): dense retrieval matched paraphrases ("paid back" ~ "reimbursed",
"working from home" ~ "remote access"); BM25 matched surface terms, including a spurious "two".
