# Technology matrix

Origin: **S** = specified in the user's image, **I** = introduced during development. Full per-technology justification: `DETAILS/TECHNOLOGY_SELECTION_AND_JUSTIFICATION.txt`. Versions are pinned when dependencies are added; "—" = not pinned yet.

| Technology | Origin | Version | Category | Pipeline position | Input → Output | Runs on | Implementation | Status |
|---|---|---|---|---|---|---|---|---|
| LLM (`nvidia/nemotron-3.5-super-vl-120b-a12b`, provisional) | S | hosted | Generative model | Generation, graph extraction, query rewrite | prompt → text | NVIDIA | `backend/nim/client.py` `chat` | client verified live |
| RAG | S | — | Architecture pattern | Whole online pipeline | question → cited answer | Backend + NVIDIA | `generation/`, `retrieval/` | planned |
| LangGraph | S | — | Orchestration library | Query pipeline control flow | state → state | Backend | `backend/` (planned) | planned |
| GraphRAG | S | — | Retrieval method | Graph expansion after reranking | chunks → related chunks/entities | Neo4j + backend | `retrieval/` (planned) | planned |
| OCR (`nvidia/nemotron-ocr-v1`) | S (engine: I) | hosted | Neural OCR | Ingestion, scanned pages only | page image → text + boxes | NVIDIA | `backend/nim/client.py` `ocr` | client verified live |
| Neo4j Community | S | 2026.10.2 | Graph DB + vector index | Storage, dense retrieval, graph traversal | nodes/vectors → ranked nodes | Docker | `configs/`, `retrieval/` (planned) | docs verified |
| Docker | S | — | Containers | Dev + deployment | images → services | Mac / CPU host | `RAG/CODE/Dockerfile` (planned) | Docker running |
| NVIDIA NIM hosted APIs | I (mandatory) | hosted | Inference service | All neural steps | HTTPS JSON → JSON | NVIDIA | `backend/nim/` | key + endpoints verified |
| Embeddings `nvidia/nemotron-3.5-embed-1b` | I | hosted | Embedding model | Indexing + query encoding | text → 2048-d vector | NVIDIA | `backend/nim/client.py` `embed` | endpoint verified |
| Reranker `nvidia/nemotron-3.5-rerank-1b` | I | hosted | Cross-encoder reranker | After fusion | query + passages → logits | NVIDIA | `backend/nim/client.py` `rerank` | endpoint verified |
| Python | I | 3.11+ (3.14 on dev Mac) | Language | Backend, pipeline, evaluation | — | Backend | `RAG/CODE/` | in use |
| FastAPI | I | — | Web framework | Backend API, SSE | HTTP → JSON/SSE | Backend | `backend/` (planned) | decided (D-007) |
| BM25 (own implementation) | I | — | Ranking algorithm | Sparse retrieval | query + chunk stats → scores | Backend | `retrieval/` (planned) | decided (D-005) |
| Reciprocal Rank Fusion | I | — | Rank fusion algorithm | Hybrid retrieval | ranked lists → fused list | Backend | `retrieval/` (planned) | planned |
| Chunker | I | — | Algorithm | Preprocessing | text → chunks with offsets | Backend | `preprocessing/chunking.py` | tested |
| httpx | I | 0.29.0 (tests) | HTTP client | NIM calls | request → response | Backend | `backend/nim/client.py` | in review |
| pytest + respx | I | 7.4 / 0.23.1 | Testing | All | — | Dev/CI | `RAG/CODE/tests/` | in use |
| uv | I | installed | Env/deps | Dev | — | Dev/CI | — | in use |
| Frontend framework | I | — | UI | Interface | — | Browser | `frontend/` | Phase 5 |
| Document parsers (PDF/DOCX/MD) | I | — | Libraries | Ingestion | file → text + pages | Backend | `ingestion/` | Phase 3 |
| Tesseract | — | — | Local neural OCR | — | — | — | not used: local neural inference forbidden (D-003) | rejected |
