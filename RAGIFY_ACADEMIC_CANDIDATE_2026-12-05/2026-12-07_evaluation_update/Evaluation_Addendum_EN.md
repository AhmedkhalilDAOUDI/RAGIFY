# Fresh ISO 9001 evaluation

Evaluation addendum | 7 December 2026

| Measure | Result |
| --- | --- |
| Input PDF | 42 pages |
| Section headings extracted | 66 |
| Chunks with a source-derived section label | 78 of 208 |
| Full reference coverage in the top eight results | 91 of 100 |
| Full reference coverage in the packed model context | 90 of 100 |

## What was tested

RAGIFY rebuilt a disposable index from one private French ISO 9001:2015 PDF. It ranked chunks with BM25 and retained the top eight. The benchmark comprised 100 answerable and 20 unsupported questions. Eight additional probes were prepared separately.

## How to read the results

Full reference coverage means that every frozen reference span was present. References were checked after retrieval; the parser did not receive benchmark clause labels. A matching span does not establish that an answer is correct or that its citations support every claim.

## What is still unknown

No model answers were generated for the fresh run. Accuracy, citation grounding and refusal behavior remain unmeasured. The earlier 28% and 82% values measured reply rates on fixed excerpts, not accuracy or fresh retrieval performance.

## Software verification

The backend suite produced 152 passes and 13 skips in the compatible cached environment. The fresh evaluation did not use the hosted index, external embeddings, reranking or graph search.
