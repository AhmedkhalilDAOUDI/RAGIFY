# Decision log

Each entry: context, decision, alternatives, consequences, status. "Proposed" entries await evidence or user approval.

## D-001 Codex integration through the official Codex plugin, not MCP — Accepted (2026-12-02)
Codex CLI 0.173.0 has no `mcp-server` subcommand. The official `codex@openai-codex` Claude Code plugin drives Codex via `codex app-server` with background jobs, status and results. Codex runs in `workspace-write` sandbox per git worktree. See `docs/agent-collaboration.md`.

## D-002 Repository layout per directive section 8 — Accepted (2026-12-02)
Application code in `RAG/CODE/<stage>/` as top-level Python packages, imported with `RAG/CODE` as root. The original cover page and specification image stay untracked at the root until the public/private publication decision.

## D-003 OCR runs on hosted `nvidia/nemotron-ocr-v1`, not Tesseract — Accepted (2026-12-02)
The specification says "OCR" without naming an engine. Tesseract 4+ is an LSTM neural network, so running it locally breaks the hosted-inference rule. `nvidia/nemotron-ocr-v1` answered correctly in a live probe (0.41 s, confidence 0.99 on Arabic text); `baidu/paddleocr` was less accurate on the same image. OCR applies only to pages without a text layer.

## D-004 GraphRAG and Neo4j are in scope, not future work — Accepted (2026-12-02, confirmed by the student)
Directive section 11 treats GraphRAG as future work "unless specified in the technology stack". The specification image explicitly lists GraphRAG, Neo4j and LangGraph and describes a knowledge-graph platform ("unlike a classic RAG system, the platform will exploit the relations between pieces of knowledge"). Therefore GraphRAG is a core, evaluated component. Proposed experimental conditions: (1) LLM without retrieval, (2) dense RAG, (3) sparse (BM25) RAG, (4) hybrid RRF, (5) hybrid + NIM reranking, (6) hybrid + reranking + graph expansion (GraphRAG). This keeps the directive's comparative design and adds the specified graph component as the final condition.

## D-005 Neo4j for vectors and graph; BM25 in the backend — Accepted (2026-12-02)
Evidence (official Neo4j docs, fetched 2026-12-02): vector indexes exist in Community Edition (embeddings as LIST<FLOAT>), dimensions 1–4096, cosine/euclidean, HNSW; current release 2026.10 with `SEARCH` as the preferred query syntax. Full-text indexes are Lucene and return "a Lucene relevance score", but the page does not state BM25 or expose its parameters. Codex's review reached the same conclusion ("BM25-style", not proven parity). Decision: pin `neo4j:2026.10.2` (Community) for documents, chunks, vectors and the knowledge graph; implement BM25 in the backend with explicit k1/b so research mode and the report show real, explainable scores. Neo4j full-text may be compared as an extra lexical baseline. Rejected: a separate vector database (duplicated data, extra service on an 8 GB machine, not in the specification).

## D-007 Backend: Python + FastAPI — Accepted (2026-12-02)
LangGraph (specified) is Python-first; FastAPI gives typed request validation, async I/O for NIM calls and SSE streaming. Alternatives: Flask (no native async/validation), Node (LangGraph.js less mature for this use).

## D-006 Provisional NIM models — Proposed (pending experiments)
Embeddings `nvidia/nemotron-3.5-embed-1b` (2048-d), reranking `nvidia/nemotron-3.5-rerank-1b`, generation `nvidia/nemotron-3.5-super-vl-120b-a12b`, judge from a different family. Evidence: `DETAILS/NVIDIA_NIM_MODELS.txt`.

## D-008 Entity extraction model: nemotron-3.5-bolt-e4b by default — Accepted (2026-12-02)
Extraction runs once per chunk at upload. On one test chunk the generator model (super-vl-120b) took 30 s and 3,630
completion tokens (3,145 reasoning) and extracted 8 entities / 7 relations; bolt-e4b took 4.8 s with no reasoning
tokens and kept 7 / 5 (missed a team entity and one EXPERT_IN). A 100-chunk document would take ~50 min vs ~8 min.
Configurable via NVIDIA_EXTRACTION_MODEL. Single-chunk comparison only: extraction recall is a threat to validity
for the GraphRAG condition and is reported as such (EXPERIMENTS/results/smoke/2026-12-02_api_graphrag_smoke.md).

## D-009 GraphRAG selection: graph-reached chunks get reserved slots in a fixed-size context — Accepted (2026-12-02)
Graph expansion starts from the chunks hybrid retrieval would return (fused top min(top_k, 5)), adds the chunks reached
through shared or one-hop-related entities (hub entities damped by 1/ln(2+df)), reranks the union, then reserves up to
min(2, top_k // 2) of the top_k sources for the best graph-reached chunks, replacing the lowest-ranked ones. The source
count stays equal across conditions, so differences are not explained by more context. Observed limit: at top_k = 2 a
slot can displace the chunk that bridges question and graph fact. Alternative kept for evaluation/future work: pass
the traversed relation facts (with their evidence quotes) to the generator as an additional source.

