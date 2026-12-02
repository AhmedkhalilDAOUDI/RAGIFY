# Research index

Status: Phase 2, first pass. Every paper below exists and its title/authors/date were checked against the arXiv API or Semantic Scholar (`REFERENCE_VERIFICATION.md`). One-line descriptions are written from the abstracts; full summaries (method, mathematics, limitations) are added to `PAPER_SUMMARIES.md` after full reading. Local PDFs (arXiv, not redistributed) are in `Papers/`.

Reading priority: **P1** read fully before the methodology is frozen · **P2** read the method and results sections · **P3** skim / reference only.

## Foundational
| Key | Paper | RAGIFY component | Priority | Implemented in RAGIFY? |
|---|---|---|---|---|
| vaswani2017attention | Attention Is All You Need (2017) | Background for every neural model used (embedding, reranker, LLM) | P2 | Background only |
| devlin2019bert | BERT (2018/2019) | Background for encoders and cross-encoder reranking | P3 | Background only |
| robertson2009bm25 | The Probabilistic Relevance Framework: BM25 and Beyond (2009) | Sparse retrieval formula and parameters k1, b | P1 | Yes (task p4-bm25) |
| cormack2009rrf | Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods (SIGIR 2009) | Hybrid fusion formula | P1 | Yes (task p4-bm25) |
| lewis2020rag | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020) | Defines the RAG paradigm (parametric + non-parametric memory, provenance) | P1 | Pattern adopted (hosted LLM, no joint training) |
| karpukhin2020dpr | Dense Passage Retrieval for Open-Domain QA (EMNLP 2020) | Dense retrieval with a dual encoder vs BM25 | P1 | Pattern adopted (NIM embeddings) |
| reimers2019sbert | Sentence-BERT (EMNLP 2019) | Why bi-encoders make cosine-similarity search feasible | P2 | Concept adopted |

## Implementation references
| Key | Paper | RAGIFY component | Priority | Implemented? |
|---|---|---|---|---|
| malkov2018hnsw | HNSW graphs for approximate nearest neighbour search (TPAMI) | Neo4j vector index algorithm | P2 | Used via Neo4j |
| nogueira2019rerank | Passage Re-ranking with BERT (2019) | Cross-encoder reranking stage | P2 | Concept; NIM reranker |
| khattab2020colbert | ColBERT (SIGIR 2020) | Late interaction: middle ground between bi- and cross-encoders | P3 | No (discussed as alternative) |
| edge2024graphrag | From Local to Global: A Graph RAG Approach to Query-Focused Summarization (2024) | LLM-built entity graph + community summaries; targets global questions | P1 | Partly: entity graph + expansion (proposed D-004) |
| lee2024nvembed | NV-Embed (2024) | Background on LLM-based embedding models of the NVIDIA family | P3 | Related to hosted embedding model |
| moreira2024nvretriever | NV-Retriever (2024) | Background on NVIDIA retrieval embedding training | P3 | Related to hosted embedding model |

## Evaluation references
| Key | Paper | Use | Priority |
|---|---|---|---|
| thakur2021beir | BEIR (NeurIPS Datasets & Benchmarks 2021) | Finding that BM25 is a robust zero-shot baseline and reranking helps at a cost; candidate datasets | P1 |
| muennighoff2023mteb | MTEB (2022/2023) | Embedding model comparison context | P3 |
| es2024ragas | Ragas (2023/2024) | Reference-free faithfulness / answer relevance / context metrics | P1 |
| saadfalcon2024ares | ARES (2023/2024) | LLM judges calibrated with a small human-labelled set (prediction-powered inference) | P2 |
| liu2024lostmiddle | Lost in the Middle (2023/2024) | Context ordering and length effects in generation | P1 |

## Supporting research
gao2023ragsurvey (RAG survey: naive / advanced / modular RAG) P2 · huang2023hallucination (hallucination taxonomy) P2 · guu2020realm (retrieval during pre-training) P3 · izacard2021fid (more passages help generative readers) P3 · santhanam2022colbertv2 P3 · peng2024graphragsurvey (GraphRAG survey) P2.

## Future directions (not implemented unless stated)
asai2024selfrag (Self-RAG) · yan2024crag (Corrective RAG) · gao2023hyde (HyDE) · guo2024lightrag (LightRAG, graph + vector dual-level retrieval) · gutierrez2024hipporag (HippoRAG, knowledge graph + Personalized PageRank).

## Gaps to fill in the next pass
- Chunking studies (chunk size/overlap effects on retrieval quality).
- Knowledge-graph construction with LLMs (entity/relation extraction quality) and expert finding (the specification asks to "identify domain experts").
- Statistical testing for IR evaluation (paired tests, bootstrap) for small query sets.
- Prompt-injection risks in RAG (security chapter).
