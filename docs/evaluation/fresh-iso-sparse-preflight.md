# Fresh PDF ingestion and sparse retrieval preflight

December 7, 2026. A fresh, disposable local index was built with RAGIFY's updated PDF parser and structure-aware chunker. The only corpus document was the pinned, privately held French ISO 9001:2015 PDF. The retrieval mode was sparse BM25, with 40 candidates and a final top 8. No expected answers or benchmark clause labels were used to assign chunk metadata or run retrieval; frozen references were checked after retrieval. The hosted index was not touched.

| Metric | Result |
|---|---:|
| PDF pages | 42 |
| Native section headings | 66 |
| Chunks with source-derived section metadata | 78 / 208 |
| Answerable cases with all frozen reference spans covered in top 8 | 91 / 100 |
| Answerable cases retaining all frozen reference spans after prompt packing | 90 / 100 |
| Unsupported cases retaining a labeled source in the packed context | 18 / 20 |

All checked source and heading offsets matched the extracted text. The opening-heading diagnostic flagged zero conflicts; one previously misaligned regression case now retrieved its full reference span and the overlapping chunk matched the explicit local heading. Unlabeled chunks were not assigned guessed headings.

There were 100 answerable questions, 20 unsupported questions and 8 supplemental probe queries in preflight. The focused parser/scorer rerun passed 24 tests. No generation was run. Reference span coverage measures retrieval and context retention, not evidence sufficiency, answer accuracy, or abstention. The probe queries were freshly retrieved, not forced to use their prior exact excerpts. This offline result does not measure hosted hybrid retrieval (no external embeddings, graph, reranker, or hosted database), and is not directly comparable to the prior 28% and 82% fixed-excerpt reply rates.

Next: verify the existing local RTX inference route, run generation on the frozen fresh contexts, then assess unsupported refusal and claim-level citation support separately. No source PDF, excerpts, questions, raw results or secrets are included in this note.
