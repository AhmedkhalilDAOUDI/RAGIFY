# Fresh ISO stage audit

7 December 2026. The same 100 provisionally answerable cases were used throughout. No cloud model calls or new Qwen generation were made for this audit.

| Stage | Result | Meaning |
|---|---:|---|
| Retrieval | 91/100 | All annotated reference spans in the top eight. That is reference coverage, not semantic correctness. |
| Model input | 90/100 | All annotated reference spans survived context packing. |
| Evidence gate | 29/100 | The frozen local checker returned extractive proof in an offline replay on the packed input, with the historical checker settings and only source-derived numbered sections eligible. This did not change what Qwen saw in the existing run. All 20 unsupported and 8 supplemental cases were rejected. |
| Answer generation | 66 clean replies, 28 refusals, 6 flagged | Existing Qwen results over all 100. Clean is a formatting/status category, not correctness. |

## Answer-key integrity and strict semantic review

The stored answer spans were compared against explicit numbered headings derived from their source chunks, pairing parts of two-clause questions in order and allowing descendants of a question's named parent clause. Explicit headings aligned for 32 of 100 questions, conflicted for 38, and were indeterminate for 30. A conflict is a label-audit flag rather than a blanket claim that a question is unanswerable: the heading and reference need adjudication, and an alternate valid answer can exist. The original 100 labels were not edited or silently dropped.

For the 32 explicitly aligned cases, a manual semantic comparison scored the requested content against the frozen reference. A paraphrase was allowed if it retained the subject, required actions, material modifiers and every requested part. Missing a required action or part was partial. A conflicting or off-target provision was incorrect. Citation formatting was scored separately from answer content.

| Result on the 32 explicitly aligned cases | Count |
|---|---:|
| Correct, complete answer to the expected content | 21 |
| Partial | 6 |
| Incorrect or off-target | 3 |
| Clear refusal | 1 |
| Mixed or flagged reply | 1 |

Of the 21 correct cases, 20 also passed the replayed evidence gate. This intersection is an audit metric, not the result of rerunning generation with a filtering gate. **21/100 were confirmed correct under this audit; 68 require answer-key review before an honest full-set accuracy can be stated.** The 21/32 score is descriptive only and is not representative: this subset was selected for reference-heading alignment.

Next: verify the 38 flagged clause assignments and 30 cases without a definitive assignment against native document context, preserve the original benchmark, and score a newly versioned answer key. No questions, source text, individual labels or outputs are published here.
