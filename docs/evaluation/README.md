# RAGIFY evaluation: keyword, dense and hybrid retrieval

![Side-by-side evaluation of retrieval, expected-page citations and unsupported refusals](evaluation-comparison.svg)

[Download the aggregate data (CSV)](evaluation-comparison.csv)

## Same questions, three retrieval methods

All three methods used the same exploratory set (24 answerable questions and 8 unsupported controls) and the same downstream evidence rules. The source was a single private French-language standards document. The question set, source, per-question results and evidence excerpts are not published.

| Retrieval method | Expected page in top 8 | Expected page cited | Citation mismatches | Answerable refused | Unsupported correctly refused |
|---|---:|---:|---:|---:|---:|
| Keyword (BM25) | 24/24 | 14/24 | 2/24 | 8/24 | 8/8 |
| Dense (local embeddings) | 12/24 | 8/24 | 2/24 | 14/24 | 8/8 |
| Hybrid (RRF) | 23/24 | 12/24 | 3/24 | 9/24 | 8/8 |

- **Page hit vs. citation:** A page hit means at least one expected evidence page was among the first eight retrieved results. The citation column counts answers that cited an expected page. Neither metric verifies a complete, factually correct answer.
- **Finding:** Keyword search led this run. It found an expected page for all 24 answerable questions but cited one for only 14. The evidence rules refused eight answerable questions and two answered questions cited a different page.
- **Limits:** The page labels are provisional, the set is not a blind independent benchmark, and the local dense encoder was not retrieval-trained. These numbers do not show that keyword search is always better or that GraphRAG improves on classic RAG.
- **Next test:** Freeze the retrieval output and change only the evidence check. Evaluate unnecessary refusals, unsupported answers, and wrong citations independently.

## Earlier benchmark, separate protocol

The academic report documents a separate offline keyword-retrieval run: **75.11% evidence Recall@8**, at least one expected source retrieved for **149/150** supported questions, and all expected sources retrieved for **73/150**. The 50 unsupported controls are separate from those denominators. These counts are not directly comparable to the single-document experiment above and do not establish a live GraphRAG advantage. No verified end-to-end GraphRAG result is included here.
