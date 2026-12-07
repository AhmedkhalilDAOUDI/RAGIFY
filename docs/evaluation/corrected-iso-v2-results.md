# Corrected ISO benchmark (v2)

7 December 2026. The prior ISO benchmark and results remain frozen. A versioned key was rebuilt solely from the locally held French PDF and the frozen benchmark, without using any model outputs. The audit located 94 numbered headings on source pages, checked the hashes and boundaries of all 115 reference spans, corrected the clause numbers in 62 of 100 answerable questions, and corrected stored reference clause metadata on 63 rows. Questions, evidence text and offsets were preserved apart from the question's clause numbers; all 20 original unsupported questions were retained unchanged. The private key, source and case records stay local.

The same native-parser chunk inventory, BM25 settings, context budget, evidence checker and local Qwen2.5 14B configuration were used in the v2 repeat. Only the benchmark clause numbers and reference metadata were corrected. These are exposed development cases. Comparisons reflect dataset repair, not gains from tuning the model.

| Metric | Prior key | Corrected key |
| --- | ---: | ---: |
| Answerable: all reference spans in top 8 | 91/100 | 95/100 |
| Answerable: all reference spans in packed context | 90/100 | 94/100 |
| Answerable: evidence gate accepted on packed-input replay | 29/100 | 60/100 |
| Answerable: clean generated reply | 66/100 | 96/100 |
| Answerable: clear generation refusal | 28/100 | 3/100 |
| Answerable: mixed/flagged generation | 6/100 | 1/100 |
| Unsupported: gate rejected and generation refused | 20/20 | 20/20 |

All 120 v2 cases completed without a technical error. The gate and generation were measured separately on the same packed context, not wired as a serial veto; 60 clean replies also passed the gate, and 36 did not. V1 supplemental probes are not included in v2. A reply is not verified correctness. V2 answer content and citation grounding still require semantic scoring; v1 manual grades do not transfer to edited questions.

Among 40 answerable gate rejections, 6 did not contain all the expected reference spans in the packed model input. Of the remaining 34, 32 lacked the exact parser-derived clause label on at least one overlapping source fragment, while 2 had appropriately labeled reference overlap in the checker shortlist. This is a follow-up diagnostic, not a claim that all 32 would pass if labels changed.
