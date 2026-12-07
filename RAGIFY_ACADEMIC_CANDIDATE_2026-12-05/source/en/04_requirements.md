# Requirements and methodology

This chapter states what the system must do and under which constraints, then describes the approach followed: research method, choice of technologies, experimental design and development process.

## Functional requirements

The functional requirements derive from the project specification. They are summarised in the following table, with their status.

Table: Functional requirements and implementation status | tab-fr
| No. | Requirement | Status |
|---|---|---|
| FR1 | Sign in with an account created by the administrator, and sign out; each user sees only their own documents | Implemented |
| FR2 | Upload PDF, DOCX, Markdown and plain-text documents | Implemented |
| FR3 | Read scanned pages without a text layer by OCR | Implemented |
| FR4 | Detect a file that was already uploaded and not reindex it | Implemented |
| FR5 | List and delete one's documents, deletion also removing the passages and the graph facts | Implemented |
| FR6 | Ask a question in natural language and receive a streamed answer | Implemented |
| FR7 | Show the answer's citations, each linked to its source passage, with document and page | Implemented |
| FR8 | Answer "insufficient evidence" when the sources do not support an answer | Implemented |
| FR9 | Choose among six retrieval modes (LLM only, dense, lexical, hybrid, hybrid with reranking, GraphRAG) | Implemented |
| FR10 | Research mode: show the rankings, scores and timings of each stage | Implemented |
| FR11 | Explore the knowledge graph extracted from one's documents | Implemented |
| FR12 | Evaluate the modes on a public dataset with reproducible metrics | Tooling built, campaign not run |

## Non-functional requirements

Table: Non-functional requirements | tab-nf
| No. | Requirement | Implementation |
|---|---|---|
| NFR1 | Security of the model access key | Key read on the server only, never sent to the browser or stored in the repository |
| NFR2 | Data isolation | Every storage and graph query is filtered by the owner's identifier, derived from the session and never from the request |
| NFR3 | Untrusted documents | Passages are presented to the model as data; the prompt forbids following instructions they contain |
| NFR4 | Protection of the inference quota | Limits on upload size (25 MB), question length (4,000 characters) and rate (token bucket, 10 requests per minute) |
| NFR5 | Limited resources | Development machine with 8 GB of memory: no local inference, memory-capped Neo4j |
| NFR6 | Explainability | Every score displayed is a real computed value; every citation points to a stored passage |
| NFR7 | Reproducibility | Versioned prompts, model identifiers and parameters recorded with every evaluation run |
| NFR8 | Accessibility and bilingualism | Interface in French and English, reduced-motion mode, mobile layout |
| NFR9 | Testability | Unit and integration tests for each module; external services mocked in unit tests |

## Research methodology

The project belongs to engineering research: it builds an artefact, then evaluates it in a controlled way. The approach has four stages:

1. **Scoping.** Reading the specification, surveying the literature (a bibliography of 29 references, each checked against arXiv and Semantic Scholar metadata, plus the MultiHop-RAG dataset paper), checking the available hosted models with real calls.
2. **Construction.** Building the system incrementally, each component delivered with its tests and checked against real services.
3. **Preregistration.** Writing an evaluation protocol frozen before any run on the test data: research questions, conditions, metrics, data split, statistical tests.
4. **Evaluation and analysis.** Running the conditions on the dataset, then a paired analysis. This stage has not been carried out yet (Chapter 7).

## Choice of technologies

The technologies were selected from the project specification (which names LangGraph, Neo4j and GraphRAG), the resource constraints, and documentary and experimental checks. Each choice is recorded in the project's decision log.

Table: Technologies and status | tab-tech
| Role | Technology | Main justification | Status |
|---|---|---|---|
| Language and API | Python 3.11, FastAPI | LangGraph is designed for Python first; FastAPI provides typed validation, asynchronous I/O and SSE streaming | Implemented |
| Orchestration | LangGraph | Named in the specification; the pipeline is a state graph with one branch per mode | Implemented |
| Storage, vectors and graph | Neo4j 2026.10.2 Community | One service for documents, passages, HNSW vector index and knowledge graph; no separate vector database on an 8 GB machine | Implemented |
| Lexical retrieval | BM25 implemented in the backend | Neo4j's full-text index returns a Lucene score whose parameters the documentation does not expose; an own implementation makes k₁, b and each term's contribution visible | Implemented |
| Fusion | RRF (k = 60), min-max | RRF is robust and needs no training [@cormack2009rrf] | Implemented |
| Embeddings | `nvidia/nemotron-3.5-embed-1b` (2,048 dimensions) | Available and checked with a real call; lower latency and storage than the 8B model | Implemented |
| Reranking | `nvidia/nemotron-3.5-rerank-1b` | Only reranking model accessible at the time of the check | Implemented |
| Generation | `nvidia/nemotron-3.5-super-vl-120b-a12b` | Correct, cited answer in the tests; provisional choice to be confirmed by the evaluation | Implemented |
| Graph extraction | `nvidia/nemotron-3.5-bolt-e4b` | About six times faster than the generator on a test passage, with no reasoning tokens | Implemented |
| OCR | `nvidia/nemotron-ocr-v1` | Hosted inference; Tesseract, a local neural network, would have broken the hosted-inference rule | Implemented |
| Interface | HTML, CSS and JavaScript without a framework | Static pages served by the backend, with no build step | Implemented |
| Neo4j containerisation | Docker Compose | Ports bound to the local machine, capped memory | Implemented |
| Learned fusion, ColBERT | — | Considered; not needed for the protocol | Considered |
| Query rewriting, HyDE, self-correction | — | Considered as adaptive improvements | Future work |
| Backend container, continuous integration, observability | — | Not started | Future work |

Two choices deserve more detail. **Hosted OCR**: the specification requires OCR without naming an engine. Tesseract, the usual tool, has relied on an LSTM neural network since version 4; running it locally would have contradicted the rule that all neural inference is hosted. The `nvidia/nemotron-ocr-v1` model answered correctly in a real test. **The extraction model**: on the same test passage, the generative model took 30 s and produced 3,630 tokens, 3,145 of them reasoning, to extract 8 entities and 7 relations; the `bolt-e4b` model took 4.8 s without reasoning and kept 7 entities and 5 relations. On a 100-passage document this means about 8 minutes instead of 50. This comparison covers a single passage; extraction recall is therefore a threat to the validity of the GraphRAG condition, discussed in Chapter 7.

## Experimental design

The evaluation compares six conditions that correspond to the system's six modes (decision D-004):

- **C1 LLM only**: the model answers without documents;
- **C2 dense**: embedding-based retrieval;
- **C3 lexical**: BM25 retrieval;
- **C4 hybrid**: RRF fusion of C2 and C3;
- **C5 hybrid with reranking**: C4 followed by the cross-encoder;
- **C6 GraphRAG**: C5 with knowledge-graph expansion.

The corpus, structure chunking (1,200 characters, 150 overlap), generator model and temperature 0 are common to the conditions. C2 to C6 also use the `grounded-v1` prompt, a 4,096-token context limit, an eight-source limit and a 40-candidate limit. C1 has no retrieved sources, uses a separate general-knowledge prompt and starts with a 2,048-token output limit; grounded modes start at 1,024 and retry once at 2,048 if truncated. Embedding and reranking settings are shared where those stages apply. These limits do not guarantee that every question supplies the same number or length of passages. The primary comparison is C6 against C5: does the graph add anything to the best pipeline without a graph? The secondary comparisons are C5 against C4 (reranking), C4 against C2 and C3 (fusion), and retrieval against C1 (whose prompt and initial output limit differ). The protocol is detailed in Chapter 7.

## Evaluation methodology

Retrieval metrics are computed at document level: a retrieved passage is relevant if its article is among the question's gold evidence articles. Generation metrics measure answer correctness, citation precision and recall, and the abstention rate on unanswerable questions. Faithfulness is measured by an LLM judge, as a secondary metric validated by a manual check. Comparisons are paired by question, with bootstrap confidence intervals and permutation tests corrected with the Holm-Bonferroni method.

## Development approach

Development is incremental, test-driven and organised in short tasks, each developed on its own working branch, reviewed, then merged. Unit tests replace external services with mocks (simulated HTTP requests for the hosted models), and integration tests run against a real Neo4j database. Every major step was followed by an end-to-end run against the real services, recorded in a dated note, presented explicitly as illustrative and not as an experimental result.

## Chapter summary

The requirements cover uploading and querying documents with citations, selecting retrieval modes and evaluation, under security, isolation and resource constraints. The technologies chosen follow the specification and real checks. The experimental design holds common settings fixed where applicable; C1's no-source prompt and output limit are explicit exceptions, and actual context length may vary.
