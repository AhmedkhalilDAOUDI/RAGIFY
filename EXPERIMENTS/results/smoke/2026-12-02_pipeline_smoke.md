# Query pipeline smoke run (illustrative, not an experiment)

Date: 2026-12-02. Live Neo4j 2026.10.2 (isolated `Smoke*` labels, deleted afterwards) and hosted NVIDIA NIM
(configured embedding, reranking and chat models). Two hand-written Markdown documents (5 chunks, structure strategy,
size 500, overlap 50). Question: "How does the system find passages that use different words than my question?"
top_k = 3, candidates = 10.

| Mode | Top-1 section | Citation coverage | Retrieval (s) | Total (s) |
|---|---|---|---|---|
| llm_only | (none) | 0.0 (no sources, generic answer) | - | 8.41 |
| dense | Dense retrieval | 1.0 | 0.37 | 3.84 |
| sparse | Dense retrieval | 1.0 | 0.10 | 17.15 |
| hybrid | Dense retrieval | 1.0 | 0.23 | 2.84 |
| hybrid_rerank | Dense retrieval | 1.0 | 0.54 | 3.79 |

- Streaming (hybrid_rerank): `retrieved`, 13 `delta` events, `final`.
- A different owner querying the same index retrieved 0 chunks and received the insufficient-evidence answer.
- graphrag not run: the knowledge-graph index is not built yet (the pipeline raises GraphIndexMissing).

Single run on 5 chunks; latency is dominated by hosted generation and varies with endpoint load (the 17 s sparse
run is generation time, BM25 took 0.2 ms). Not evidence for any research question.
