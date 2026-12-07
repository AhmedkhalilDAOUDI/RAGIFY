# System design and architecture

This chapter describes RAGIFY's architecture: its components, the two pipelines (offline indexing and online querying), the lifecycle of a document, the storage model, the integration of the hosted models and the security choices. It ends with the main design decisions.

## Guiding principles

Three principles guide the architecture:

1. **RAGIFY orchestrates, the hosted models infer.** Everything that is not neural inference (reading files, chunking, BM25, fusion, graph queries, context construction, citation analysis, metrics) runs in the backend or in Neo4j. The NVIDIA NIM models are called only for embeddings, reranking, generation, entity extraction and OCR.
2. **Everything displayed is real.** Every score shown to the user is a computed value, and every citation points to a stored passage.
3. **Each user's data is isolated.** Every stored node carries its owner's identifier, and every query filters on that identifier.

## Overall architecture

Figure: archi.png | Overall architecture of RAGIFY: browser, FastAPI backend, Neo4j and NVIDIA NIM hosted models | fig-archi

RAGIFY has four blocks (Figure fig-archi). The **browser** displays the home page, the workspace (upload, library, conversation with citations, research view) and the graph explorer. The Python **backend** exposes a REST API and an SSE stream; it contains ingestion, preprocessing, retrieval, the graph, generation and the LangGraph pipeline. **Neo4j** stores users and sessions, documents, passages and their vectors, the vector index and the knowledge graph. The **NVIDIA NIM hosted models** are called by the backend alone, with a key that never leaves the server.

## Component architecture

The code is organised in packages that follow the data flow:

Table: Backend packages and responsibilities | tab-packages
| Package | Responsibility |
|---|---|
| `backend/nim` | HTTP client for the hosted models: embeddings, reranking, generation (with streaming), OCR; retries and rate-limit handling |
| `ingestion` | File validation, reading PDF, DOCX, Markdown and text, OCR of pages without text |
| `preprocessing` | Text normalisation and three chunking strategies (fixed size, recursive, structure) |
| `retrieval` | BM25, tokenisation, RRF and min-max fusion, Neo4j storage with vector index, indexing pipeline, graph storage |
| `graph` | LLM extraction of entities and relations, with evidence validation |
| `generation` | Context construction, versioned prompt, streaming generation, citation analysis |
| `pipeline` | Service contract and LangGraph pipeline for the six modes |
| `backend/api` | FastAPI API: accounts, sessions, rate limits, upload, querying, graph |
| `evaluation` | MultiHop-RAG loading, resumable indexing, running the conditions, metrics, statistics, report |
| `frontend` | Static pages: home, workspace, graph explorer, assistant |

The API depends only on one interface, `RagService`, which defines the operations for indexing, listing, deleting, querying (single response or stream) and reading the graph. All these operations receive an owner identifier that the API derives from the authenticated user, never from a request field. The API tests use a fake implementation of this interface.

## Offline indexing pipeline

Figure: indexing.png | Indexing pipeline: from the uploaded file to passages, vectors and graph facts | fig-index

Indexing (Figure fig-index) turns a file into searchable passages:

1. **Validation.** The type and size are checked (at most 25 MB, at most 500 pages for a PDF; a Word file is inspected as an archive to reject a decompression bomb).
2. **Deduplication.** A SHA-256 hash of the bytes is computed. If the same owner has already uploaded this file with the same configuration, the existing index is kept.
3. **Parsing.** Each PDF page is read through its text layer; a page that yields fewer than 10 characters is rendered as an image (at most 8 megapixels) and sent to the OCR model. Word and Markdown files are read with their headings.
4. **Preprocessing and chunking.** The text is normalised then split into passages, which keep their document, page, section path and character offsets.
5. **Embedding.** The passages are sent in batches to the embedding model with the type "passage".
6. **Storage.** The document and all its passages are replaced in a single Neo4j transaction, with their vectors; the owner's BM25 statistics are updated.
7. **Graph.** The extraction model reads each passage and returns entities and relations, which are validated then written to the graph with their source passage.

## Online query pipeline

Figure: query.png | LangGraph query pipeline: branches per mode, from the question to the cited answer | fig-query

Querying is a LangGraph state graph (Figure fig-query). The state holds the question, the owner, the settings (mode, number of sources, number of candidates), the rankings of each stage and the measured timings. Depending on the mode, the graph takes a different branch:

- **LLM only**: no retrieval; the model answers with a general-knowledge prompt.
- **Dense**: embedding of the question (type "query"), then retrieval of the 40 closest passages from the vector index, filtered by owner.
- **Lexical**: BM25 retrieval over the owner's passages.
- **Hybrid**: both retrievals, then RRF fusion (k = 60).
- **Hybrid with reranking**: fusion, then reranking of the top 40 candidates by the cross-encoder.
- **GraphRAG**: fusion, then graph expansion from the best fused passages, then reranking of the union, then selection with reserved slots.

All retrieval branches end with the same generation step: context construction, generation with the `grounded-v1` prompt, citation analysis. LLM-only mode goes straight to the generator, with its own prompt.

## Graph expansion process

The expansion in GraphRAG mode proceeds as follows (decision D-009):

1. **Entry points.** It starts from the passages hybrid retrieval would return: the top min(k, 5) fused passages, where k is the number of sources.
2. **Entities.** It collects the entities mentioned by these passages, as well as the entities named in the question.
3. **Traversal.** It follows these entities and their one-hop neighbours to the other passages that mention them.
4. **Weighting.** A passage that directly mentions an entry entity receives a weight of 1; a passage reached through a relation receives 0.5. Each contribution is divided by ln(2 + df), where df is the number of passages that mention the entity, so that an entity present everywhere weighs little.
5. **Reranking the union.** At most 10 passages reached through the graph join the candidates, and the whole set is reranked by the cross-encoder.
6. **Selection.** Among the k final sources, up to min(2, k/2) slots are reserved for the best passages reached through the graph, replacing the lowest-ranked ones.

The maximum number of sources is k in retrieval modes C2 to C6; C1 receives none. Reserving graph slots within that limit controls the source cap when comparing GraphRAG with hybrid reranking, but duplicate removal and the context token limit can leave different numbers or lengths of passages. With very few sources, a reserved slot can also evict the passage that linked the question to the graph fact, as observed in a test run.

## Generation process

For C2 to C6, generation (Sections 6.13 to 6.15) receives selected passages in ranking order. Context construction removes duplicates and applies a 4,096-token estimated limit, then numbers the retained sources from [1] to [n] and places them in tagged blocks. The `grounded-v1` prompt instructs the model to answer only from these sources, cite each factual sentence and return `INSUFFICIENT_EVIDENCE` with an explanation when evidence is insufficient. The citation parser rejects source numbers absent from the retained context and measures the share of answer sentences carrying a citation; this does not verify that every claim is supported or guarantee full coverage. C1 uses a separate no-source prompt.

## Sequence diagram of a question

Figure: sequence.png | Sequence diagram of a question in GraphRAG mode | fig-sequence

Figure fig-sequence shows the exchanges for a question in GraphRAG mode. The browser sends the question to the API with its session token. The API checks the session and the rate limit, then calls the pipeline with the owner's identifier. The pipeline asks the hosted model for the question's embedding, queries the vector index and the BM25 index, fuses, queries the graph, requests reranking, then calls the generator in streaming mode. The API relays to the browser a `retrieved` event (the sources), `delta` events (fragments of the answer), possibly a `reset` event if generation is restarted, then a `final` event (answer, citations, timings).

## Document lifecycle

A document goes through the following states: uploaded, validated, parsed, chunked, indexed (passages and vectors stored), then graph in progress, graph complete or graph failed. In case of failure, the document remains searchable by the modes without a graph and the user is asked to upload the file again to restart extraction. In the corrected version used for the evaluation (Section 6.12.3), a document's graph is marked "complete" only if extraction succeeded for each of its passages, a valid but empty extraction counting as a success, and only successfully extracted facts are written. Deleting a document removes its passages and exactly the graph facts that came from it. A GraphRAG evaluation refuses to start while any document in the index lacks a complete graph.

## Storage architecture

Figure: datamodel.png | Neo4j data model: documents, passages, entities and relations, all attached to an owner | fig-datamodel

Neo4j holds the model of Figure fig-datamodel:

- `(:Document)-[:HAS_CHUNK]->(:Chunk)`: each document carries its owner, its SHA-256 hash, its title and the chunking configuration it was indexed with; each passage carries its text, page, section path, offsets and vector.
- `(:Chunk)-[:MENTIONS]->(:Entity)`: an entity has a name, a type and a description; its key includes the owner, so two users never share an entity.
- `(:Entity)-[:RELATED {type, evidence, chunk_id}]->(:Entity)`: each relation keeps its type, the excerpt that justifies it and the passage it comes from.
- A metadata node records the embedding model and the dimensions of the index; the system refuses to start if the configured model differs, which prevents mixing two vector spaces.
- Users and sessions are stored in the same database.

The HNSW vector index uses cosine similarity over 2,048 dimensions and declares the owner as an in-index filter property, so the k nearest neighbours are computed only among the user's passages. BM25 statistics are maintained in the backend, per owner. Evaluation data uses separate labels (prefix `Eval`) and never mixes with users' documents.

## NVIDIA NIM integration

The NIM client is the only point of contact with the hosted models. Three endpoints are used: an OpenAI-compatible endpoint for embeddings and generation, a retrieval endpoint for reranking and a vision endpoint for OCR. The client:

- reads the key from the server environment and never writes it to a log;
- sends embeddings in batches of 32 texts;
- retries requests on temporary errors or rate limits (HTTP 429), with an increasing delay that honours the `Retry-After` header;
- when streaming, signals with a reset event that a partial answer must be cleared when a new attempt starts;
- counts reasoning tokens separately when the model reports them.

Discovery runs showed that a model listed by the service is not necessarily callable and that some endpoints are withdrawn over time; the model choices must therefore be checked again before the final evaluation.

## Security considerations

- **API key.** Server side only; never in browser code, the repository or the logs.
- **Authentication.** Accounts created by an administration command; passwords hashed with scrypt and a random salt; random session tokens stored hashed with an expiry date; constant-time verification, including for an unknown username.
- **Isolation.** Owner filter in every query, including inside the vector index; a second user obtains no passage of the first and cannot delete their documents (checked in an end-to-end run).
- **Prompt injection.** Passages are untrusted data: they are wrapped in blocks whose tags are neutralised, and the prompt forbids following the instructions they contain. In a test run, an instruction injected into a document ("output an entity named HACKED") was ignored by the models.
- **Limits.** Upload size, question length and per-user rate, to protect the inference quota.
- **Headers.** The API forbids displaying its pages in a frame (`X-Frame-Options: DENY`).
- **Confidentiality.** Documents are sent to the hosted models for inference; only documents their owner is allowed to share should be uploaded.

## Design decisions

Table: Main design decisions | tab-decisions
| Decision | Choice | Rejected alternative | Reason |
|---|---|---|---|
| D-003 | Hosted OCR | Local Tesseract | Respects the hosted-inference rule |
| D-004 | GraphRAG in scope, evaluated as the sixth condition | GraphRAG as future work | The specification names GraphRAG, Neo4j and LangGraph |
| D-005 | Neo4j for vectors and graph, BM25 in the backend | Separate vector database; Neo4j full-text | A single service; explainable BM25 scores |
| D-007 | Python and FastAPI | Flask, Node | LangGraph in Python; asynchronous I/O and SSE |
| D-008 | Extraction with `bolt-e4b` | Extraction with the generator | About six times faster on the passage tested |
| D-009 | Reserved graph slots, constant number of sources | Add the graph passages to the context | Isolate the effect of the graph from context length |

## Chapter summary

RAGIFY separates orchestration, which runs locally in the backend and Neo4j, from inference, which is delegated to hosted models. An indexing pipeline produces passages, vectors and graph facts; a LangGraph query pipeline offers six modes over a single cited-generation step. A single Neo4j store, filtered by owner, serves dense retrieval, the graph and authentication.
