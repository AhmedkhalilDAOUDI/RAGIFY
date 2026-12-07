# General conclusion and future work

## Conclusion

RAGIFY provides a working way to query a private collection and inspect the cited passages. Hybrid retrieval combines two signals: the words a question uses and the meaning of candidate passages. The graph adds another route to evidence by following a relation extracted from the documents. Conditions C2 to C6 share a citation prompt; C1 receives no passages and uses a separate prompt. RAGIFY checks citation identifiers and measures coverage. It cannot guarantee that every claim carries a citation or that a cited passage supports it.

The tests and targeted end-to-end runs show that the components work together in the cases checked. They do not answer the central research question: when does the graph improve on hybrid retrieval with reranking? The protocol and automated metrics are in place, but the graph index is incomplete and the conditions have not been run on the test data. The graph’s contribution therefore remains an open question.

## Future work

The immediate next step is to complete the evaluation: settle the two departures of the code from the protocol reported in Chapter 7, recompute the graph statuses, retry extraction for the failed articles, run conditions C1 to C6 according to the protocol, then report the results, including if they are null or negative.

The graph can then be improved: measure extraction recall on an annotated sample, resolve coreferences between entities, extend traversal to several hops, and evaluate other ways of using the graph, such as community summaries [@edge2024graphrag] or LightRAG's two-level retrieval [@guo2024lightrag].

Adaptive retrieval, which decides when to retrieve more, could be tested: question rewriting, hypothetical documents [@gao2023hyde] and checking passage quality before generation [@yan2024crag].

Industrialisation would require a backend container, continuous integration, observability and a hosted deployment with persistent Neo4j, then performance measurements under load.

Finally, the evaluation could be extended to a second dataset, documents in French and real users.
