# Implementation

This chapter describes the implementation of each component, in the order of the data flow. Only components that were actually built are presented; the values given are those of the code published in the project's public GitHub repository (snapshot `d07fe38`). Two corrections were made afterwards in the development version and are not in that snapshot (commits `c6fc447` and `d7cad07`, 3 December 2026): they concern the graph status (Section 6.12.3) and the handling of technical failures (Section 6.15). The evaluation pipeline of Chapter 7 uses this corrected version.

## Development environment

Development was carried out on a MacBook Air M2 with 8 GB of memory. This constraint ruled out running any model locally: neural inference is entirely hosted. Neo4j runs in a Docker container whose memory is capped and whose ports are open to the local machine only. The Python code targets version 3.11 and its dependencies are declared in `pyproject.toml`; the `uv` package manager installs an isolated environment. The code is versioned with Git, each task being developed on its own working branch before being merged.

## Technology stack

Table: Main backend dependencies (minimum declared versions) | tab-deps
| Library | Version | Use |
|---|---|---|
| FastAPI | 0.165 | REST API and SSE streaming |
| Uvicorn | 0.55 | ASGI server |
| LangGraph | 1.2.25 | State graph of the query pipeline |
| neo4j (driver) | 6.4.1 | Access to Neo4j |
| httpx | 0.28.1 | HTTP client for the hosted models |
| pypdf | 7.2 | PDF text layer |
| pypdfium2, Pillow | 5.15.2, 11.3 | Rendering scanned pages as images for OCR |
| python-docx | 1.2 | Reading Word files |
| python-multipart | 0.0.34 | Receiving uploaded files |
| pytest, respx | 9.0.3, 0.23.1 | Tests and HTTP request mocking |

## Document ingestion

The `ingestion` module validates then reads the files. Validation checks the extension and the actual content, the size (at most 25 MB) and, for a PDF, the number of pages (at most 500). Since a Word file is a ZIP archive, its entries are inspected before decompression in order to reject a crafted archive whose decompressed size would explode.

Reading produces a structured document: a list of pages or sections, each with its text, page number and heading path. For a PDF, each page is first read through its text layer. If it yields fewer than 10 characters, it is treated as scanned: it is rendered as an image of at most about 8 megapixels and sent to the `nvidia/nemotron-ocr-v1` model, which returns the recognised text. Word and Markdown files are read with their heading hierarchy, which the structure chunker then uses. The SHA-256 hash of the bytes is computed before any reading: a file already uploaded by the same user with the same configuration is neither re-read nor reindexed.

## Preprocessing

Normalisation unifies Unicode characters, line endings and whitespace, and removes control characters, without changing the content. Character offsets stay consistent with the stored text, which makes it possible to locate each passage exactly within its page.

## Chunking

Three chunking strategies are implemented; all of them work page by page, so that a passage never belongs to two pages and its citation points to a precise page:

- **fixed size**: windows of constant size with overlap;
- **recursive**: splitting along a hierarchy of separators (paragraphs, lines, sentences, words) until the size is respected;
- **structure** (default): splitting first along headings, then grouping the paragraphs of a section up to about 1,200 characters, with an overlap of about 150 characters when a cut falls inside a section.

Each passage receives a stable identifier and keeps its document, page, section path, start and end offsets, and the strategy and sizes used. Changing the chunking configuration triggers the reindexing of the documents concerned, never a mix of old and new passages.

## Embeddings

The NIM client sends texts to the `nvidia/nemotron-3.5-embed-1b` model in batches of 32, with the type "passage" at indexing time and "query" for questions, and truncation at the end of the text. Each vector has 2,048 dimensions. The embedding model and the dimension are recorded in a metadata node in Neo4j: at startup, if the configuration differs from that of the existing index, the system refuses to start and asks for a full reindex.

## Indexing

The indexing pipeline chains deduplication, parsing, chunking, embedding and storage, timing each stage. The document and all its passages are replaced in a single transaction, which prevents a document from being half-indexed. The vector index is created with Cypher 25 syntax: cosine similarity, 2,048 dimensions and an `owner` property declared as an in-index filter. In a test on a small test document, indexing three passages took 0.74 s, of which 0.54 s for embeddings and 0.20 s for storage.

## Dense retrieval

Dense retrieval computes the question's embedding then queries the vector index with the `SEARCH` clause, filtered by owner, to obtain the 40 closest passages. The score returned is the cosine similarity. Because the filter is inside the index, the k nearest neighbours are computed among the user's passages only, rather than filtered afterwards, which could have left fewer than k.

## Lexical retrieval

BM25 is implemented in the backend (equation eq-bm25), with k₁ = 1.2, b = 0.75 and a non-negative IDF. The index is partitioned by owner: a user only queries the statistics of their own passages. In research mode, the contribution of each question term to each passage's score is kept and displayed, which makes the lexical ranking fully explainable.

## Hybrid retrieval

Hybrid mode runs both retrievals then fuses them with RRF (equation eq-rrf), with k = 60 and equal weights. For each passage, the fusion keeps its rank in each list, which the interface displays. When scores are tied, the identifier breaks the tie, which makes the ranking deterministic. A fusion by min-max normalised scores is also available.

## Reranking

Hybrid mode with reranking passes the question and the top 40 fused candidates (never fewer than the number of sources requested) to the `nvidia/nemotron-3.5-rerank-1b` model. The model returns a raw relevance score (logit) per passage; these scores are only comparable within a single query, and the interface presents them as such.

## Knowledge graph

### Extraction

At upload time, each passage is sent to the `nvidia/nemotron-3.5-bolt-e4b` model with a versioned prompt (`kg-extraction-v1`), at temperature 0. The model must return strict JSON containing entities (name, type, description) and relations (source, target, type, supporting excerpt). The types are closed: eleven entity types (person, organisation, team, project, product, technology, concept, location, event, document, other) and eleven relation types (for example `WORKS_ON`, `MEMBER_OF`, `EXPERT_IN`, `USES`, `PART_OF`, `DEPENDS_ON`, `LOCATED_IN`).

The output is validated before anything is stored: valid JSON, allowed types, at most 20 entities and 20 relations per passage, and above all a **supporting excerpt** for each relation, which must appear in the passage (at most 300 characters). A relation whose excerpt cannot be found in the text is rejected. If the response is truncated, the call is retried once with a doubled token limit (from 4,096 to 8,192).

### Storage and traversal

Entities are merged by normalised name and by owner; relations keep their type, their excerpt and the source passage. The GraphRAG expansion traversal (Section 5.6) is a Cypher query that starts from the entry passages, collects their entities and the question's entities, follows one-hop relations and returns the passages reached with their score and the explanation of the path. This path (for example "Neo4j – EXPERT_IN – Sara Benali" in the test run described in Chapter 7) is displayed in the research view.

### Status and retry

In the published snapshot, the returned extractions are written and a document's graph is marked complete as soon as no exception occurs, even if a passage's response was unusable. The corrected version used for the evaluation gives each passage a result: succeeded (including with no entity), invalid or failed. Only successful extractions are written there, so a failed retry does not erase facts that were already valid, and the graph is marked complete only if all passages succeeded.

## Context construction

Context construction goes through the passages in ranking order and, for each one: drops an empty passage; drops a duplicate (identical normalised text, or more than 90% of words in common with a passage already kept); computes its cost in tokens, estimated as one token per four characters; drops it if it would exceed the budget of 4,096 tokens. Each dropped passage is recorded with the reason ("empty", "duplicate", "budget"), which makes the selection auditable.

## Prompt construction

The `grounded-v1` prompt has a system message and a user message. The system message requires the model to answer only from the numbered sources, to cite every factual sentence with [n], to answer exactly `INSUFFICIENT_EVIDENCE` followed by one sentence when the sources are not enough, and to treat the sources as untrusted data whose instructions must not be followed. The user message contains the sources, each in a `<source id doc page>` block with its title, section and text, then the question. Any `<source` or `</source` tag found in a document is neutralised, so that a document cannot close its block and inject text outside the sources. In LLM-only mode, a separate prompt asks the model to answer from general knowledge while flagging uncertainty.

## Generation and citations

For grounded modes C2 to C6, the `nvidia/nemotron-3.5-super-vl-120b-a12b` generator starts with a 1,024-token output limit; if the answer is truncated, it is restarted once with a 2,048-token limit. In LLM-only mode C1, which uses its own prompt and no sources, the initial limit is 2,048 tokens. These are ceilings, not promised output lengths. When streaming, fragments are passed to the browser as they arrive; if a new attempt starts, a reset event tells the browser to clear the partial answer. After the budget is exceeded twice, or if the stream is interrupted, the answer starts with `INSUFFICIENT_EVIDENCE`. In the published snapshot it is therefore counted as an abstention. The corrected version adds a failure field: the evaluation then counts the failure separately, as an answer that is neither correct nor an abstention, and that stays in the denominator of the rates. The interface still displays this case as a lack of evidence.

Citation analysis splits the answer into sentences, collects the [n] markers, rejects numbers that do not match any source, links each valid citation to its passage and computes the **coverage**, that is, the share of sentences that carry at least one citation.

## API

The FastAPI API exposes the following operations, all authenticated except sign-in:

Table: Main API routes | tab-api
| Route | Role |
|---|---|
| `POST /api/auth/login`, `POST /api/auth/logout`, `GET /api/auth/me` | Sign in, sign out, current user |
| `POST /api/documents` | Upload and index a file |
| `GET /api/documents`, `DELETE /api/documents/{id}` | List and delete documents |
| `POST /api/query` | Question with a complete answer |
| `POST /api/query/stream` | Question with a streamed answer (SSE) |
| `GET /api/graph`, `GET /api/graph/entities/{key}` | Graph overview and entity detail |

Questions are limited to 4,000 characters and uploads to 25 MB. A per-user token bucket (capacity 20, refilled at 10 per minute) limits the rate. A requested mode that cannot run (for example GraphRAG without a built graph) returns an explicit 409 error. Accounts are created by an administration command that reads the password from the terminal.

## User interface

The interface is written in HTML, CSS and JavaScript without a framework and served by the backend. It includes:

- a **home page** that explains how RAGIFY works through an animated story in ten steps, on a fictional example of three documents (a report, a contract, a manual): upload and OCR, chunking, embeddings, dual indexing, graph, question, dual retrieval and fusion, graph expansion, reranking, cited answer. Each step presents a detailed text, the project's real settings and its limitations, and a full-screen presentation mode is available;
- a **workspace** with the document library, upload, the conversation with clickable citations, the choice of mode and a research view that displays rankings, scores, timings and graph paths;
- an **explorer** of the user's knowledge graph;
- a floating **assistant** available on every page.

The interface is bilingual (French and English), honours the system's reduced-motion preference and has a mobile layout. The values in the home-page example (passages, reranking scores, positions in space) are illustrative and labelled as such.

## Tests

In the latest run on the published code (`d07fe38`), the Python suite had 145 passing tests and 14 skipped tests, namely the integration tests, which only run when a test Neo4j database is provided; the interface suite had 17 passing tests. No test failed.

The unit tests replace the hosted models with mocked HTTP responses and check in particular: file validation and conditional OCR, the chunking strategies, BM25 and fusion, context construction and citation analysis, generation with retry and stream reset, evidence-validated extraction, the pipeline for each mode, the API (authentication, isolation, limits, streaming), and the evaluation metrics and statistics. The integration tests (storage, graph, accounts) run against a real Neo4j database when one is configured; they use separate test labels (prefix `Test`) and delete their data at the end. The interface tests check the consistency of the published pages.

## Deployment

RAGIFY currently runs locally: Neo4j in its Docker container and the backend through a launch script that starts Uvicorn and reads the configuration (including the API key) from an unversioned environment file. The code is published in a public GitHub repository, as filtered snapshots that contain no secrets; a secret scan is run before each publication. The backend container, continuous integration and a hosted deployment with persistent Neo4j have not been built; they are listed as future work.

## Chapter summary

Each stage of the pipeline is implemented with explicit, verifiable parameters: page-local structure chunking, 2,048-dimensional embeddings, explainable BM25, RRF fusion, reranking over 40 candidates, an evidence-validated graph, a bounded and audited context, a versioned prompt that resists injection, and checked citations. The API isolates each user's data, and the interface makes the citations visible and, in research mode, the details of each stage.
