# General introduction

## Context

In most organisations, the knowledge needed for daily work is not stored in a structured database. It lives in documents: activity reports, supplier contracts, internal manuals, meeting minutes, technical specifications. These documents are numerous and come in many formats, some are scanned without a text layer, and their content overlaps. Finding a precise piece of information often means opening several files and connecting scattered facts by hand.

Keyword search returns documents rather than answers, and it can miss a passage that does not use the same words as the question. Since the arrival of large language models (LLMs), one can ask a question in natural language and receive a written answer. An LLM used alone, however, does not know an organisation's private documents, and it can produce plausible, false answers, which is called hallucination [@huang2023hallucination].

Retrieval-augmented generation (RAG) combines the two approaches: a retrieval module selects relevant passages from a collection of documents, then a language model writes the answer from those passages [@lewis2020rag; @gao2023ragsurvey]. This architecture makes it possible to query a private document collection with an LLM without retraining the model.

## Motivation

A generated answer is useful in a professional setting only if it can be checked. A user needs to know which document and page support its claims. The project therefore instructs the grounded generator to cite each factual sentence and to say when evidence is insufficient. The system checks whether cited source numbers refer to retained passages and measures citation coverage; it does not establish that every claim is supported.

A second motivation concerns so-called multi-hop questions, whose answer depends on several facts located in different documents. For example, to understand why deliveries were delayed, one may need to connect an operations report (a warehouse's software change), a contract (the clause covering delays by that warehouse's supplier) and an exchange of messages. A retrieval method that treats each passage in isolation may find the first fact and miss the others, because they share neither the words nor the general meaning of the question. GraphRAG approaches propose to use the relations between entities to reach these passages [@edge2024graphrag; @peng2024graphragsurvey].

## Problem statement

The project starts from the following question: how can one build a platform that lets users query their own documents in natural language, with answers that can be checked passage by passage, and how can one measure, under equal conditions, what each retrieval technique (dense, lexical, hybrid, reranking, knowledge graph) contributes to answer quality?

It first calls for engineering work: designing and building a complete system, from file upload to the display of citations, under security constraints (isolating each user's documents, protecting the key that gives access to the models) and resource constraints (a development machine with 8 GB of memory, fully hosted inference). It then calls for a protocol: comparable conditions, metrics and statistical tests that limit bias when comparing the contribution of each component.

## Research questions

The evaluation protocol (Chapter 7) formalises four research questions:

- **RQ1 (retrieval).** On multi-hop questions over a closed corpus, how do dense retrieval, BM25, hybrid RRF fusion, hybrid fusion followed by reranking, and hybrid fusion with reranking and knowledge-graph expansion compare in recovering the gold evidence documents?
- **RQ2 (generation).** Does retrieval lead to more correct, better-cited and more faithful answers than an LLM without retrieval, using the same generator but a separate no-source prompt for the LLM-only baseline? Does the system abstain on unanswerable questions?
- **RQ3 (cost).** What latency and token cost does each stage add (embedding, reranking, graph expansion, generation)?
- **RQ4 (sensitivity, secondary).** How sensitive is retrieval quality to the number of retrieved passages and to passage size?

## Objectives

The objectives of the project are the following:

1. Build a web platform for uploading PDF, Word, Markdown and plain-text documents, including scanned pages, and querying them in natural language.
2. Implement a complete and explainable RAG pipeline: chunking, embeddings, vector index, BM25 lexical index, fusion, reranking, knowledge graph, context construction and generation with citations.
3. Provide traceability for citations that appear: each valid citation points to a stored passage, with its document and page; instruct the generator to report insufficient evidence when sources do not support an answer and measure how often it cites sentences.
4. Make the six retrieval modes selectable to compare their effects, and expose in "research" mode the actual rankings and scores of each stage.
5. Define and implement a reproducible evaluation protocol on a public dataset, with retrieval, generation and cost metrics.
6. Respect the security and resource constraints: API key on the server only, data isolation per user, hosted inference, no local model execution.

## Methodology

The work followed an incremental approach. A scoping phase fixed the technologies from the project specification and from documentary checks (Chapter 4). The system was then built step by step, in the order of the data flow: inference client, ingestion, preprocessing, storage and retrieval, generation, pipeline orchestration, knowledge graph, API, interface, then evaluation tooling. Each component was delivered with its tests, then checked by an end-to-end run against the real services (Neo4j database and hosted models). Structural choices are recorded in a decision log, and the evaluation protocol was written and frozen before any run on the test data, so that no parameter would be tuned on the results.

## Contributions

The contributions of this project are:

- a working platform for querying documents with cited answers, from file upload to the display of sources;
- a single pipeline in which the six experimental conditions are selectable modes sharing the same corpus and generator, and, from C2 to C6, the same prompt, so that the modes are compared under equal conditions;
- a method for reserving graph passages within the same source limit used by the retrieval modes, while recording the actual context selected; this controls the source cap but does not ensure equal context lengths;
- an extraction of entities and relations in which every relation kept must quote an exact excerpt of the passage that states it;
- a preregistered evaluation protocol, with metrics, paired statistical tests and reproducibility rules, and the code that runs it.

## Organisation of the report

Chapter 2 presents the theoretical foundations: language models, Transformers, embeddings and information retrieval. Chapter 3 reviews the state of the art in lexical and dense retrieval, RAG, hybrid retrieval, reranking, GraphRAG and evaluation, then positions RAGIFY. Chapter 4 states the requirements and the methodology, including the choice of technologies. Chapter 5 describes the architecture, and Chapter 6 the implementation of each component. Chapter 7 presents the experimental protocol and the current state of the evaluation. Chapter 8 discusses the contributions and limitations, and Chapter 9 concludes and outlines future work.
