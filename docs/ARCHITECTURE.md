# RAGIFY architecture (Phase 1 baseline)

Status: baseline agreed after independent extraction by both agents (Claude: `DETAILS/TECHNOLOGY_STACK.txt`; Codex: `.agents/reviews/p1-stack.codex-review.md`). Components marked *planned* are not implemented yet. Updated as implementation lands.

## 1. Principles
- RAGIFY orchestrates the whole pipeline. NVIDIA NIM only performs neural inference (embedding, reranking, generation, OCR, judging) when RAGIFY calls it.
- All neural inference is hosted on NVIDIA; everything else (parsing, chunking, BM25, fusion, graph queries, context building, citations, evaluation metrics) runs on CPU in the RAGIFY backend or in Neo4j.
- Every displayed score is a real computed value. Every answer sentence that cites a source must map to a stored chunk.

## 2. Components
| Component | Technology | Where it runs | Status |
|---|---|---|---|
| Frontend | Web UI (framework decided in Phase 5) | Browser | planned |
| Backend API | Python 3.11+, FastAPI (REST + SSE streaming) | CPU container | planned |
| Pipeline orchestration | LangGraph (specified) | Backend | planned |
| NIM client | `RAG/CODE/backend/nim/` (httpx) | Backend | in review (task p1-nim) |
| Ingestion | Parsers for PDF/DOCX/MD/TXT; hosted OCR for pages without text | Backend + NIM | planned |
| Preprocessing & chunking | `RAG/CODE/preprocessing/` | Backend | chunker implemented |
| Storage | Neo4j Community `neo4j:2026.10.2` (specified) | Docker container | planned |
| Dense retrieval | Neo4j vector index (HNSW, cosine, LIST<FLOAT> 2048-d) | Neo4j | planned |
| Sparse retrieval | BM25 implemented in the backend (explicit k1, b; scores shown in research mode) | Backend | planned |
| Fusion | Reciprocal Rank Fusion | Backend | planned |
| Reranking | `nvidia/nemotron-3.5-rerank-1b` | NVIDIA | endpoint verified |
| Knowledge graph | LLM entity/relation extraction -> Neo4j nodes/edges with provenance to chunks | NVIDIA + Neo4j | planned |
| GraphRAG expansion | Cypher traversal from retrieved chunks' entities to related chunks/entities | Neo4j + backend | planned |
| Generation | `nvidia/nemotron-3.5-super-vl-120b-a12b` (provisional) | NVIDIA | endpoint verified |
| Evaluation | Retrieval metrics (backend), LLM-as-judge (NVIDIA, different family) | Backend + NVIDIA | planned |

## 3. Offline indexing pipeline
```
User uploads file (browser)
 -> backend validates type/size, hashes content (duplicate detection), stores file
 -> parser extracts text per page/section  |  page without text layer -> NIM OCR (nemotron-ocr-v1)
 -> preprocessing normalizes text, keeps page/section metadata
 -> chunker splits into chunks with character offsets
 -> NIM embeddings (input_type=passage) per batch
 -> Neo4j: (:Document)-[:HAS_CHUNK]->(:Chunk {text, offsets, page, embedding}) + vector index
 -> backend BM25 statistics updated from chunk text
 -> NIM LLM extracts entities/relations per chunk -> (:Entity)-[:REL]->(:Entity), (:Chunk)-[:MENTIONS]->(:Entity)
 -> document status = indexed (embedding model id stored on the index; model change => reindex)
```

## 4. Online query pipeline (LangGraph state graph)
```
question -> [optional rewrite (NIM LLM)]
 -> dense: NIM embedding (input_type=query) -> Neo4j vector SEARCH top-k
 -> sparse: backend BM25 top-k
 -> fusion: RRF
 -> rerank: NIM reranker over fused candidates
 -> graph expansion (GraphRAG condition): entities of top chunks -> related chunks via Neo4j
 -> context builder: dedupe, order, token budget, numbered sources
 -> NIM LLM grounded generation (answer only from context, cite [n], "insufficient evidence" otherwise)
 -> citation mapping [n] -> chunk -> document/page -> streamed to browser with sources and pipeline trace
```

## 5. Experimental conditions (proposed, D-004)
1 LLM only · 2 dense · 3 BM25 · 4 hybrid RRF · 5 hybrid + rerank · 6 hybrid + rerank + graph expansion. Generator, prompt and corpus fixed across retrieval conditions.

## 6. Security boundaries (summary; full threat model in Phase 6)
API key server-side only; uploaded documents are untrusted (prompt-injection-resistant prompt layout, no instruction-following from context); authentication and per-user document isolation in Neo4j queries; upload type/size limits; application rate limits and token caps protect the NVIDIA allowance; documents are sent to NVIDIA for inference, so only documents the owner authorizes may be indexed.

## 7. Open points
- Frontend framework and the visual reference (directive section 16) — Phase 5.
- Exact NIM context limits and rate limits — verify from model cards.
- Whether reasoning can be disabled on the generation model (latency/token cost).
- Deployment target with persistent Neo4j on CPU hosting — Phase 10.
