# Theoretical foundations

This chapter gathers the notions needed to understand RAGIFY. It starts from machine learning and natural language processing, presents the Transformer architecture and large language models, then vector representations and information retrieval. It ends with the limitations of a language model used alone, which motivate the RAG approach.

## Artificial intelligence and machine learning

Artificial intelligence covers the methods that let a machine perform tasks associated with human intelligence, such as understanding a text or answering a question. Machine learning is the branch in which a model learns a function from examples rather than from hand-written rules. A model is a parameterised function; training adjusts its parameters to minimise an error measured on training data.

Deep learning uses neural networks made of many layers. Each layer turns one numerical representation into another; successive layers capture increasingly abstract regularities. These networks, trained on very large text corpora, produce the language models and embedding models used in this project.

## Natural language processing

Natural language processing (NLP) studies how a machine can analyse, represent and produce human language. The tasks that concern RAGIFY directly are retrieving passages relevant to a question, assessing the relevance of a passage, extracting named entities and relations, and generating a written answer.

A text must first be turned into units a model can handle. **Tokenisation** splits the text into tokens. Recent models use subwords: a frequent word forms a single token, a rare word is split into several fragments, which makes it possible to represent any text with a finite vocabulary. The number of tokens determines the cost of a model call and the amount of text it can read at once. In RAGIFY, the size of the context passed to the generator is bounded in tokens (Section 6.13).

RAGIFY's BM25 lexical retrieval uses a simpler, word-level tokenisation: the text is lower-cased, its accents are removed, then it is split on non-alphanumeric characters, without stemming, so that every term that contributes to a score remains identifiable. The difference is deliberate: BM25 compares exact words, whereas neural models compare learned representations.

## Embeddings and vector representations

An embedding is a vector of real numbers that represents a text. An embedding model is trained so that texts with similar meanings have nearby vectors, even when they do not use the same words [@reimers2019sbert; @karpukhin2020dpr]. In RAGIFY, each passage is represented by a 2,048-dimensional vector produced by the hosted model `nvidia/nemotron-3.5-embed-1b`.

The closeness of two vectors is usually measured by cosine similarity, which depends only on the angle between them:

Equation: cos(q, d) = (q · d) / (‖q‖ ‖d‖) | eq-cosine

where q is the question vector, d the passage vector, q · d their dot product and ‖·‖ the Euclidean norm. The value is 1 for two vectors with the same direction and 0 for two orthogonal vectors. Embedding models built for retrieval often distinguish the representation of a query from that of a passage: RAGIFY sends passages with the type "passage" and questions with the type "query", to the same model, and never mixes vectors produced by different models.

## Transformers and the attention mechanism

The Transformer architecture [@vaswani2017attention] underlies today's language and embedding models. Its central element is attention: to build the representation of a token, the model weights the representations of all other tokens in the sequence by their relevance. Scaled dot-product attention is written:

Equation: Attention(Q, K, V) = softmax(Q Kᵀ / √d_k) V | eq-attention

Q, K and V are the query, key and value matrices obtained by linear projections of the input representations, and dₖ is the key dimension; dividing by √dₖ stabilises the gradients. Several attention heads work in parallel on different projections, and their outputs are concatenated. Unlike recurrent networks, attention processes all tokens at once, which makes it possible to train models on very large volumes of text.

Two families of models derive from this architecture. **Encoders**, such as BERT [@devlin2019bert], read the whole sequence in both directions and produce representations; they are used for classification, embedding and reranking. **Decoders** generate text token by token, each token depending on the previous ones; these are the generative large language models.

## Large language models

A large language model is a Transformer decoder with billions of parameters, pre-trained to predict the next token on a very large corpus, then tuned to follow instructions. It can answer a question, summarise a text or extract structured information from a simple instruction in natural language (the prompt).

Some recent models produce, before their answer, an internal reasoning whose tokens are billed but not displayed. Tests carried out during the project showed that several of the hosted models tested are of this kind, with two practical consequences: the output token limit must leave room for this reasoning, and cost measurements must count these tokens separately.

## Information retrieval

Information retrieval consists of finding, in a collection, the documents or passages relevant to a need expressed by a query. There are two main families of methods.

**Lexical** (or sparse) retrieval compares the words of the query with those of the documents. Its reference form is BM25 [@robertson2009bm25], which gives a document d a score for a query q:

Equation: BM25(q, d) = Σ_{t ∈ q} IDF(t) · f(t, d) · (k₁ + 1) / ( f(t, d) + k₁ · (1 − b + b · |d| / avgdl) ) | eq-bm25

f(t, d) is the number of occurrences of term t in d, |d| the length of d in words, avgdl the average document length in the collection, k₁ a parameter that controls term-frequency saturation and b a parameter that controls length normalisation. IDF(t) gives more weight to rare terms. RAGIFY uses k₁ = 1.2, b = 0.75 and a non-negative IDF of the form log(1 + (N − nₜ + 0.5) / (nₜ + 0.5)), where N is the number of passages and nₜ the number of passages that contain t.

**Dense** retrieval compares the embeddings of the query and of the documents (equation eq-cosine). It finds paraphrases, but it is less reliable on proper names, codes and rare terms, which BM25 handles well. To find nearest neighbours quickly among thousands or millions of vectors, approximate indexes are used; RAGIFY relies on Neo4j's HNSW index, a hierarchical proximity graph that offers a good trade-off between speed and recall [@malkov2018hnsw].

## Semantic similarity and relevance

Similarity and relevance are not synonyms. Two texts can deal with the same topic without one answering the other. Bi-encoder embedding models compute the question vector and the passage vector separately, which allows passage vectors to be precomputed but limits how finely they can be compared. A **cross-encoder**, by contrast, reads the question and the passage together and directly produces a relevance score [@nogueira2019rerank]. It is more accurate but much more expensive, because it must be called for each pair. Hence the two-stage organisation used in RAGIFY: a fast retrieval step selects a few dozen candidates, then a cross-encoder reranks them.

## Limitations of a language model used alone

An LLM used alone has several limitations for querying an organisation's documents:

- **Frozen, general knowledge.** Its knowledge stops at its training data and does not include the organisation's private documents.
- **Hallucinations.** It can produce fluent but false answers without signalling its uncertainty [@huang2023hallucination].
- **No traceability.** It cannot say which document a claim comes from.
- **Limited context.** A whole collection cannot be passed to it with every question; and even when the context is long, information placed in the middle of a long context is used less well [@liu2024lostmiddle].

Retrieval-augmented generation addresses these limitations by passing the model only a few selected, numbered passages, and by asking it to answer only from them and to cite them. The next chapter presents the state of the art of this approach.

## Chapter summary

Texts are turned into tokens for neural models and into words for BM25. Embeddings place texts with similar meanings close together in a vector space, which allows retrieval by meaning; BM25 allows retrieval by exact words. Thanks to attention, Transformers provide the embedding models, the reranking cross-encoders and the large generative models. An LLM alone does not know private documents and does not cite its sources; retrieval is what gives it verifiable evidence.
