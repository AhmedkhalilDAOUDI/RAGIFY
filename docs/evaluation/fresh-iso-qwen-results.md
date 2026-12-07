# Fresh ISO retrieval + Qwen results

7 December 2026. In the disposable Mac-only ISO index, sparse BM25 selected the top eight results from the freshly parsed PDF, then Qwen2.5 14B on the local RTX generated from the packed context. The model and PDF did not use a cloud API. This evaluates the local sparse path, not the deployed hybrid/graph path. It is an exposed regression set, not a held-out estimate.

| Population | Clean replies | Clear refusals | Flagged for review | Technical errors |
| --- | ---: | ---: | ---: | ---: |
| 100 provisionally answerable | 66 | 28 | 6 | 0 |
| 20 provisionally unsupported | 0 | 20 | 0 | 0 |
| 8 supplemental fresh-retrieval probes | 0 | 8 | 0 | 0 |

All 128 results were checkpointed. A clean reply means non-empty output with no refusal marker and no technical failure; it does not mean a correct or grounded answer.

| Expected reference coverage in the packed context | Clean replies | Clear refusals | Flagged |
| --- | ---: | ---: | ---: |
| All expected spans present (90) | 61 | 25 | 4 |
| Not all present (10) | 5 | 3 | 2 |

The citation parser recognized at least one valid source citation in 31 of the 66 clean replies; it recognized none in the other 35. Recognized cited chunks overlapped every expected reference span in 19 of the 66 replies. Reference overlap is not a semantic judgment, and an alternative source could still be valid. Likewise, having every expected span in context does not prove the context was sufficient or explain the refusal.

The earlier 82/100 clean-reply result used fixed, preselected excerpts. The fresh 66/100 is not a controlled 16-point regression: context selection differed. The eight supplemental queries were freshly searched and did not necessarily use the old forced same-clause distractors.

Next: audit the 35 replies without recognized citations for formatting versus omission, and review the 25 full-coverage refusals for actual evidence sufficiency before changing prompts or retrieval. No private input, excerpt, raw model output or credential is published here.
