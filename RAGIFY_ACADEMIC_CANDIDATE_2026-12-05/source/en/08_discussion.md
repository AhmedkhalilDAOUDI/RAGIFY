# Discussion

In the absence of comparative results, this chapter settles none of the research questions. It distinguishes what the project establishes, what remains to be established and what can reasonably be expected, marking the latter as hypotheses.

## What the project establishes

The six retrieval modes run end to end against real services: upload with OCR, page-local chunking, embeddings, BM25, RRF fusion, reranking, an evidence-validated graph, a bounded context, streamed generation and checked citations. The test suite of the published snapshot (`d07fe38`: 145 passing Python tests, 17 interface tests) and the end-to-end runs show this.

Every citation points to a stored passage, with its document and page; invalid source numbers are rejected; citation coverage is measured for every answer. In research mode, users see the ranks in each list, the contributions of BM25 terms, the reranking scores and the graph paths. This level of transparency addresses the lack of traceability noted in Chapter 3.

The runs checked that a user retrieves no passage of another user and cannot delete their documents, and that an instruction injected into a document was ignored by the extraction models tested. The latter rests on a single run: it shows that the protections work in this case, not that they resist every attack.

C2 to C6 share the grounded prompt and source limit, with graph slots reserved within that limit for C6; their retrieval stages differ by condition. C1 has no sources, a separate prompt and a larger initial output limit. These controls support paired comparisons, while the differing C1 prompt and budget and variable actual context length must be considered when interpreting them. The protocol was frozen before any test-data run.

## What remains to be established

The four research questions remain open:

- **RQ1.** The relative ranking of the retrieval conditions on MultiHop-RAG has not been measured.
- **RQ2.** The effect of retrieval on correctness, citations, faithfulness and abstention has not been measured.
- **RQ3.** The runs give an order of magnitude (generation dominates latency, BM25 is negligible, graph extraction is the most expensive indexing stage), but no systematic measurement.
- **RQ4.** Sensitivity to the number of passages and to their size has not been measured.

## Hypotheses to test

The following expectations are based on the literature; they are hypotheses, which the evaluation will confirm or refute.

- Hybrid fusion should match or exceed the better of the two single retrievals, since BM25 and dense retrieval fail on different cases [@thakur2021beir; @cormack2009rrf].
- Reranking should mainly improve the top ranks [@nogueira2019rerank].
- The effect of the graph is uncertain. Comparison questions, which relate entities from several articles, are those where it could help. But its effect depends on extraction recall, and the reserved slots can also replace a relevant passage with a less useful one. A null or negative result for C6 against C5 would be a valid result, and would be reported as such.

## Cost of building the graph

On the evaluation set, graph extraction took about two minutes per article at the median, against less than a second for chunking, embedding and storage (Figure fig-indexcost): this is the clearest measurement of the project. In addition, 251 of 609 articles had a failed status, recorded before the graph-status fix (Section 7.7). Choosing a fast extraction model cut this cost by a factor of about six on a test passage, at the price of possibly lower recall. Any gain from GraphRAG will therefore have to be weighed against this cost, and RAGIFY's evaluation plans to measure both.

## Limitations

- **No comparative experimental results**, which is the main limitation of the work.
- **One-hop expansion.** Graph traversal is limited to direct neighbours; questions that require several hops between entities are not covered beyond that.
- **Per-passage extraction.** Entities are extracted passage by passage and merged by normalised name, without coreference resolution: two forms of the same name can yield two entities.
- **Token estimation.** The context budget estimates one token per four characters; the actual number of tokens can differ, especially in French.
- **Dependence on hosted services.** Availability, latency and model versions are outside the project's control.
- **Local deployment.** The system is not deployed in production, and its performance under load has not been measured.
- **Display of failures.** The API sends no failure field: in the interface, a technical generation failure is displayed as a lack of evidence. Only the corrected evaluation pipeline tells the two cases apart.
- **Duplicate rule.** A passage is dropped from the context if it shares more than 90% of its words with a passage already kept, the share being computed on the shorter of the two. A passage reduced to a heading, if kept first, can therefore cause a longer passage containing the same words to be dropped.
- **Stopwords.** The BM25 index does not remove stopwords; a stopword that is rare in the corpus can favour an off-topic passage.

## Chapter summary

The relative value of the retrieval modes, particularly the graph, remains to be measured. The main systematic measurement here is the indexing cost of graph extraction, about two minutes per article at the median; the small end-to-end runs provide timings but cannot establish comparative performance.
