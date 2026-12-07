# Phase 1 independent technology review

Source inspected directly: `image-1796220487598.png` in the p1-nim worktree. This review separates the pictured brief from later project requirements. Official documentation supports capability claims; it does not establish account access.

## 1. Technologies and requirements visible in the image

The title is **“Knowledge Graph + LLM”**. The summary calls for a **“plateforme intelligente de gestion des connaissances basée sur un Knowledge Graph enrichi par un LLM.”** The image lists these capabilities, verbatim where legible:

- “collecter automatiquement les connaissances de l'entreprise”
- “construire un graphe de connaissances”
- “identifier les relations entre les concepts”
- “répondre aux questions complexes en langage naturel”
- “expliquer ses réponses à partir du graphe”
- “identifier les experts d'un domaine”
- “recommander des documents, procédures ou projets similaires”
- “extrait les connaissances des documents”
- “construit automatiquement un graphe de connaissances”
- “répond aux questions complexes”
- “identifie les experts d'un domaine”
- “visualise les relations entre concepts”

The summary says: “Contrairement à un système RAG classique, la plateforme exploitera les relations entre les connaissances afin d'améliorer la qualité des réponses.” **Technologies & Outils** lists **LLM, RAG, LangGraph, GraphRAG, OCR, Neo4j, Docker**. **Dataset** is **“Document d’entreprise”**. The image does not specify a programming language, UI framework, model provider or ID, embedding/reranking model, OCR engine, Neo4j version, Docker image, dataset size, hosting provider, or evaluation metric.

## 2. Intended architecture and technology roles

My interpretation: company documents enter ingestion; parsing/OCR extracts text; extraction identifies concepts, experts and relations; Neo4j persists a knowledge graph with links to source passages. RAG retrieves relevant source content; GraphRAG adds graph relationships and provenance for complex questions and explanations; an LLM performs remote extraction/reasoning/answer generation. LangGraph orchestrates the steps as application state, nodes and edges, rather than performing inference itself ([LangGraph Graph API](https://langchain-ai.github.io/langgraph/concepts/low_level/)). Docker packages the CPU application and Neo4j. A frontend would present questions, source-backed answers and a graph view. Recommendations and expert identification require explicit entity/relation schemas, provenance, ranking rules and evaluation. **GraphRAG** names an approach in this image, not a specific library or algorithm.

## 3. Compatibility, gaps and hosted-inference conflicts

The later project directive requires **all neural inference on NVIDIA-hosted NIM**. Hosted embeddings, reranking and chat are documented, but use different endpoint families: [embedding API](https://docs.api.nvidia.com/nim/reference/nvidia-nv-embedqa-e5-v5-infer), [model-specific reranking API](https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3_5-rerank-8b-infer), [LLM APIs](https://docs.api.nvidia.com/nim/reference/llm-apis). Authenticated probes in the main checkout (`EXPERIMENTS/results/nim_discovery/*.json`, 2026-12-02) returned HTTP 200 for `nvidia/nemotron-3.5-embed-1b`, `nvidia/nemotron-3.5-embed-8b`, `nvidia/nemotron-3.5-rerank-1b` at its model-specific route, and multiple chat models. They do not establish sustained quota or production entitlement. The embedding API specifies query/passage input types and truncation. Its API reference states an 8192-token maximum for E5, while the [model card](https://docs.api.nvidia.com/nim/reference/nvidia-nv-embedqa-e5-v5) states a 512-token context; resolve by model-specific live testing before choosing chunk size. The image itself does not prescribe embeddings or reranking, but they are reasonable RAG components under the directive.

**OCR is the main conflict.** Tesseract 4+ commonly uses a neural LSTM engine; CPU execution does not make it compliant with remote-neural-only inference. `--oem 0` selects a non-neural legacy engine only with compatible legacy trained data; its quality needs measurement ([Tesseract engine options](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html)). NVIDIA documents a hosted [NeMo Retriever OCR model](https://build.nvidia.com/nvidia/nemoretriever-ocr/modelcard) and [API page](https://build.nvidia.com/nvidia/nemoretriever-ocr/apireference). The 2026-12-02 main-checkout probe instead returned HTTP 200 for hosted `nvidia/nemotron-ocr-v1`; the earlier `nvidia/nemoretriever-ocr-v1` probe returned 410. This establishes access for a minimal image, not document-scale quality, limits or production entitlement. Native text extraction for text PDFs is compatible. Neural entity extraction, graph-assisted LLM operations and model-based evaluation must likewise use hosted NIM. Local deterministic parsing, chunking, search, graph algorithms and scoring remain compatible. I did not make a live API call in this worktree.

## 4. One Neo4j instance for vector, lexical and graph search

**Yes, with qualifications.** Neo4j documents [vector indexes](https://neo4j.com/docs/cypher-manual/current/indexes/search-indexes/vector-indexes/) for approximate nearest-neighbor retrieval, [full-text indexes](https://neo4j.com/docs/cypher-manual/current/indexes/search-indexes/full-text-indexes/) for analyzed lexical retrieval, and Cypher graph traversal. Its [hybrid guide](https://neo4j.com/developer/genai-ecosystem/hybrid-search/) combines vector and full-text rankings before graph traversal. Full-text scores come from Lucene; [Neo4j Labs describes its full-text retriever as BM25](https://neo4j.com/labs/genai-ecosystem/ms-agent-framework/). That supports **BM25-style** search, but does not prove score parity with another BM25 engine using different analyzers, fields or corpus statistics. Record analyzer and version when evaluating retrieval.

One instance reduces services, synchronization and operational complexity on a small corpus. Separate stores allow independent scaling and tuning but duplicate data, add synchronization failure modes and consume more memory. A single Neo4j instance concentrates vector, Lucene and traversal load; benchmark against real corpus and query sizes. Pin the Neo4j version before choosing Cypher: current documentation includes newer `SEARCH` syntax, while older Neo4j 5 uses `db.index.vector.queryNodes` and `db.index.fulltext.queryNodes`.

## 5. Security and deployment implications

CPU-only hosting is compatible with remote NIM inference. An 8 GB development Mac must fit the OS, application, Docker, Neo4j heap/page cache and filesystem cache for indexes. Start with one small database instance, explicit container limits and bounded batch/concurrency sizes; size production deployment from workload measurements ([Neo4j memory configuration](https://neo4j.com/docs/operations-manual/current/performance/memory-configuration/), [vector index memory](https://neo4j.com/docs/operations-manual/current/performance/vector-index-memory-configuration/)).

Keep `NVIDIA_API_KEY` exclusively server-side, absent from browser code, logs, reports and exception details. Configure outbound NIM hosts on the server and avoid user-supplied endpoint URLs. Company documents require authentication, document-level access control, file size/type limits, safe parsing, retention/deletion rules and backups. Use application rate limits, upload limits, candidate and output-token caps, and concurrency limits: provider rate limits alone do not prevent users or abusers exhausting the NVIDIA allowance. An unrestricted public upload service is unsafe until tenant isolation and quotas are tested. Graph explanations require source provenance; generated prose is not proof of graph grounding.

## 6. Unsupported assumptions and evidence needed

| Assumption | Evidence needed |
| --- | --- |
| Tested hosted models remain available and within allowance for the intended workload | Repeat authenticated probes and inspect current account terms, limits, latency and usage; redact secrets |
| Documented E5 token limit matches the live hosted endpoint | Boundary probes; reconcile API reference with model card |
| Hosted OCR accepts intended scans and is accurate enough | Labeled scanned-document benchmark and documented payload limits |
| Neo4j lexical rankings equal a separate BM25 baseline | Same corpus, analyzer and fields; measured retrieval metrics |
| One 8 GB machine handles the intended corpus and concurrency | Corpus/index size, memory sizing, ingestion and query load tests |
| Automatic extraction yields correct entities, relations, experts and explanations | Human-reviewed ontology and labeled extraction/provenance evaluation |
| GraphRAG improves over ordinary RAG | Controlled baseline with fixed corpus/questions and grounded-answer metrics |
| Company documents may be sent to hosted inference | Data-owner authorization, privacy terms, retention policy and classification |

Next: run a small representative document/query benchmark, including OCR accuracy and quota measurement. No specified technology has been replaced in this review.
