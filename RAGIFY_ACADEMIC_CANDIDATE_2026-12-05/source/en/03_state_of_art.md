# State of the art

This chapter presents the work RAGIFY builds on. It follows the evolution of retrieval methods, from lexical retrieval to dense and hybrid retrieval, then describes retrieval-augmented generation, reranking, knowledge-graph approaches and evaluation methods. It ends with the gaps identified and the positioning of the project.

## Traditional information retrieval and lexical retrieval

Classical retrieval systems represent documents by the terms they contain and rank documents with a weighting function. The probabilistic relevance framework led to BM25, which remains a strong baseline more than thirty years after its introduction [@robertson2009bm25]. BM25 combines three ideas: a term that is rare in the collection is more informative (IDF); repeating a term in a document raises the score, but with saturation (parameter k₁); and a long document mechanically contains more terms, which justifies length normalisation (parameter b).

Lexical retrieval is fast, explainable (one can say which terms contributed to the score) and effective on proper names, references and codes. Its weakness is vocabulary mismatch: a passage that says "reimbursed" will not be found by a question that says "paid back". The BEIR benchmark showed that BM25 remains hard to beat outside the training domain of neural models, which justifies keeping it as a baseline condition [@thakur2021beir].

## Dense retrieval

Dense retrieval represents questions and passages by embeddings and retrieves the closest passages. Sentence-BERT showed that a BERT-type encoder trained on sentence pairs produces embeddings that can be compared by cosine similarity [@reimers2019sbert]. Dense Passage Retrieval (DPR) trained two encoders, one for questions and one for passages, and outperformed BM25 on open-domain question answering [@karpukhin2020dpr]. ColBERT introduced late interaction: each token is represented by a vector and relevance is computed through token-to-token matches, which improves precision at the cost of a larger index [@khattab2020colbert; @santhanam2022colbertv2].

The MTEB leaderboard compares embedding models across many tasks [@muennighoff2023mteb]. NVIDIA's work on NV-Embed and NV-Retriever describes how embedding models are trained for retrieval [@lee2024nvembed; @moreira2024nvretriever]. RAGIFY uses an NVIDIA-hosted embedding model, `nvidia/nemotron-3.5-embed-1b`, chosen from the models available on the service (Chapter 4); these papers do not describe that specific model. It produces distinct representations for queries and passages.

To scale, dense retrieval relies on approximate nearest-neighbour indexes. HNSW organises vectors into a multi-level proximity graph and allows sub-linear search with high recall [@malkov2018hnsw]. It is the structure behind the Neo4j vector indexes used by RAGIFY.

## Retrieval-augmented generation

REALM integrated a retrieval module into the pre-training of a language model [@guu2020realm]. Lewis et al. coined the term RAG for a model that generates an answer conditioned on passages retrieved by DPR [@lewis2020rag]. Fusion-in-Decoder showed that a generator makes better use of many passages when it encodes them separately and then combines them in the decoder [@izacard2021fid].

With instruction-following large language models, RAG has become an assembly architecture: an independent retrieval module, then a general-purpose model to which the passages are passed in the prompt. The survey by Gao et al. distinguishes "naive" RAG (index, retrieve, generate), "advanced" RAG (optimisations before and after retrieval: query rewriting, reranking, context compression) and "modular" RAG (interchangeable components and adaptive flows) [@gao2023ragsurvey]. Several works add a form of self-assessment: Self-RAG trains the model to decide when to retrieve and to critique its own outputs [@asai2024selfrag]; Corrective RAG assesses the quality of retrieved passages and triggers a corrective search when they are insufficient [@yan2024crag]; HyDE generates a hypothetical document and retrieves the passages close to it [@gao2023hyde].

A recurring concern is how the model uses the context. Liu et al. showed that performance drops when the relevant information sits in the middle of a long context [@liu2024lostmiddle]. This argues for passing a few well-ranked passages rather than a maximal context.

## Hybrid retrieval

Lexical and dense retrieval fail on different cases, hence the interest in combining them. The difficulty is that their scores are not comparable: a BM25 score has no fixed scale, whereas a cosine similarity lies between −1 and 1. There are two families of fusion: score fusion, after normalisation (for example min-max), and rank fusion. Reciprocal rank fusion (RRF), by Cormack et al., ignores scores and sums, for each document, the inverse of its rank in each list, offset by a constant k [@cormack2009rrf]:

Equation: RRF(d) = Σ_r w_r / (k + rank_r(d)) | eq-rrf

where rankᵣ(d) is the rank (starting at 1) of document d in list r, wᵣ a weight (1 by default) and k a constant, usually 60. A document absent from a list contributes nothing from it. RRF is simple, has no parameter to learn and is robust; it is RAGIFY's default fusion, with min-max fusion also implemented.

## Reranking

Reranking applies a more expensive model to a small number of candidates. Nogueira and Cho showed that a BERT cross-encoder that reads the question and the passage together clearly improves the ranking of the top results [@nogueira2019rerank]. The "fast retrieval then reranking" pattern has become standard in advanced RAG pipelines [@gao2023ragsurvey]. In RAGIFY, a hosted reranking model receives the question and up to 40 candidates and returns a relevance score for each.

## Knowledge graphs and GraphRAG

A knowledge graph represents entities (people, organisations, products, places) and the typed relations that connect them. GraphRAG approaches use such a graph, often extracted automatically from the documents by an LLM, to improve retrieval or generation. The survey by Peng et al. distinguishes graph-based indexing, graph-guided retrieval and graph-enhanced generation [@peng2024graphragsurvey].

Microsoft's GraphRAG builds an entity graph, partitions it into communities and generates community summaries to answer global questions about a whole corpus [@edge2024graphrag]. LightRAG combines a graph and vectors with two-level retrieval (specific entities and general themes) and incremental updates [@guo2024lightrag]. HippoRAG draws on human memory and runs a personalised PageRank on the graph from the entities in the question [@gutierrez2024hipporag]. These works show the value of relations between entities for questions that require connecting several facts, but they rely on LLM extraction that is costly and of variable quality.

## Evaluating RAG systems

Evaluating a RAG system covers two levels. **Retrieval** is measured with classical metrics based on relevance judgements: recall and precision at the top k results, hit rate (at least one relevant document), mean reciprocal rank (MRR) and nDCG, which penalises relevant documents ranked low [@thakur2021beir]. **Generation** is measured by answer correctness against a reference answer, faithfulness to the sources (does the answer only state what the passages support?) and answer relevance.

RAGAS proposes reference-free metrics, computed by an LLM judge, for faithfulness, answer relevance and context quality [@es2024ragas]. ARES trains lightweight judges and uses a small annotated set to calibrate the estimates [@saadfalcon2024ares]. An LLM judge may be biased, in particular when it belongs to the same family as the model being evaluated; this bias is not measured in this work, and a human check makes it possible to assess it.

For multi-hop questions, the MultiHop-RAG dataset provides a closed corpus of news articles, questions whose evidence spans two to four articles, the gold evidence articles and unanswerable questions [@tang2024multihoprag]. It matches RAGIFY's setting: a closed corpus queried with questions that require connecting several documents.

## Gaps identified

Reviewing these works reveals several gaps with respect to the project's goal:

- **Like-for-like comparisons.** GraphRAG studies often compare complete systems that also differ in model, prompt or amount of context. It is then hard to attribute a difference to the graph itself.
- **Cost of extraction.** Building the graph with an LLM is costly, and its quality depends on the extraction model; for RAGIFY, any gain from the graph will have to be weighed against this cost, measured at indexing time (Section 7.7).
- **Traceability in a usable product.** Research prototypes rarely show end users, sentence by sentence, which passage each claim comes from, nor the actual scores of each stage.
- **Abstention.** The ability to answer "insufficient evidence" is measured less often than correctness.

## Positioning of RAGIFY

RAGIFY belongs to the family of advanced and modular RAG. It does not propose a new retrieval algorithm; it combines established techniques (BM25, HNSW dense retrieval, RRF, cross-encoder reranking, graph expansion) in a usable platform and organises them into six comparable conditions. Compared with the works cited:

- RAGIFY's graph expansion is local and passage-driven: it starts from the passages hybrid retrieval would return and follows the entities they mention, without community summaries;
- C2 to C6 use the same maximum number of sources, with slots reserved for graph passages in C6; C1 receives no sources, and the actual number and length of selected passages can vary;
- every extracted relation must be justified by an excerpt of the passage, and each user's data is isolated in the graph;
- the interface exposes the citations and, in research mode, the actual rankings and scores of each stage.

Adaptive approaches (Self-RAG, Corrective RAG, HyDE) and other ways of using the graph (community summaries in Microsoft's GraphRAG, LightRAG's two-level retrieval, HippoRAG's personalised PageRank) are future work for RAGIFY: they were considered but not implemented.

## Chapter summary

Lexical and dense retrieval are complementary, and rank fusion is a simple and robust way to combine them. Cross-encoder reranking improves the top results. GraphRAG exploits relations between entities, but at a high extraction cost, and its gains are hard to isolate in published comparisons. RAGIFY assembles these techniques into a traceable platform and makes them comparable on equal terms.
