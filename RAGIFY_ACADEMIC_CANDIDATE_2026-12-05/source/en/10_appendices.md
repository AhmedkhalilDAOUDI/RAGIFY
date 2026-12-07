# Appendices

## Appendix A: Configuration parameters

Table: Default system parameters | tab-params
| Parameter | Value |
|---|---|
| Default mode | GraphRAG |
| Source limit for retrieval modes C2–C6 (top_k) | 8 (between 1 and the number of candidates); C1 has no sources; actual retained count may be lower |
| Candidates per retrieval | 40 (at most 200) |
| Chunking | structure, 1,200 characters, 150 overlap |
| BM25 | k₁ = 1.2, b = 0.75 |
| Fusion | RRF, k = 60, equal weights |
| Reranking depth | 40 |
| Graph: entry passages, maximum passages reached, reserved slots | 5, 10, 2 (at most half the sources) |
| Graph: weight of a direct / neighbouring entity | 1.0 / 0.5, divided by ln(2 + number of passages of the entity) |
| Extraction: entities and relations per passage | at most 20 |
| Context budget | 4,096 tokens (one token per four characters) |
| Generator output limit | C2–C6: 1,024 initially, then one retry at 2,048 on truncation; C1: 2,048 initially; actual output may be shorter |
| Extraction output tokens | 4,096, then 8,192 on truncation |
| Upload size | 25 MB; 500 pages per PDF |
| OCR threshold | fewer than 10 characters of text on the page |
| Question length | 4,000 characters |
| Rate limit | token bucket of capacity 20, refilled at 10 per minute |
| Embedding batches | 32 texts |

## Appendix B: Hosted models

Table: NVIDIA NIM models used | tab-models
| Role | Identifier |
|---|---|
| Embeddings (2,048 dimensions) | `nvidia/nemotron-3.5-embed-1b` |
| Reranking | `nvidia/nemotron-3.5-rerank-1b` |
| Generation | `nvidia/nemotron-3.5-super-vl-120b-a12b` |
| Graph extraction | `nvidia/nemotron-3.5-bolt-e4b` |
| OCR | `nvidia/nemotron-ocr-v1` |

## Appendix C: Code organisation

Table: Repository organisation (RAG/CODE folder) | tab-tree
| Folder | Content |
|---|---|
| `backend/` | FastAPI application, API routes, NIM client, user management |
| `ingestion/` | File validation and reading, OCR |
| `preprocessing/` | Normalisation and chunking strategies |
| `retrieval/` | Dense retrieval, BM25, fusion and reranking |
| `graph/` | Extraction, validation, storage and traversal of the graph |
| `generation/` | Context construction, prompts, generation and citations |
| `pipeline/` | Indexing and query pipelines (LangGraph) |
| `evaluation/` | Dataset loading, running the conditions, metrics and statistics |
| `frontend/` | Web interface |
| `configs/`, `scripts/` | Configuration and launch scripts |
| `tests/` | Unit and integration tests |
