# Blind audit of the C5 vs C6 answers

## Sample

50 of the 400 test-gen questions, drawn by `make_audit.py` with seed 20261218 and stratified by type: 15 inference, 13 comparison, 12 temporal and 10 null. Each question contributes one answer, 25 from C5 and 25 from C6. The grader saw `audit_sheet.csv` and `audit_passages.md`, with no arm and no auto-scorer verdict. Both are kept in `../human_audit_key/key.json`.

## Grader

One human grader, blind to the arm and to the auto-scorer's verdict: `audit_sheet_human_review.numbers`, exported to `audit_sheet_human_review.csv`.

## Agreement with the auto-scorer

The auto-scorer is the repository's `generation_metrics`, as used in `gen_aggregate.py`.

| Type | Agree | Rate |
| --- | ---: | ---: |
| Inference | 14 / 15 | 93% |
| Null | 9 / 10 | 90% |
| Comparison | 11 / 13 | 85% |
| Temporal | 9 / 12 | 75% |
| **All** | **43 / 50** | **86% (Wilson 95% CI 74% to 93%)** |

Exact four-label agreement and pass/fail agreement are the same here: every disagreement crosses pass and fail.

The auto-scorer passed 36 answers and the human grader passed 37.

It was too generous on 3 items:
- **A07, temporal:** the question asks whether there was *no* change, and the reply's prose gives the opposite of the gold answer.
- **A19, comparison:** the reply starts with "Yes" but relies on the wrong outlet.
- **A29, comparison:** the yes/no word is right but the comparison is wrong.

It was too strict on 4 items:
- **A11 and A45, temporal:** the yes/no answer is correct but given only in prose.
- **A48, inference:** "Everton" against the gold "Everton Football Club".
- **A23, null:** a refusal without the `INSUFFICIENT_EVIDENCE` prefix.

No answerable question was refused by either arm, according to both the human grader and the auto-scorer.

## C5 vs C6 on the audited items

| | C5 (n = 25) | C6 (n = 25) |
| --- | ---: | ---: |
| Pass by the human grader | 20 | 17 |
| Pass by the auto-scorer | 20 | 16 |

All 7 disagreements are C6 items. The arms answered different questions here, so these counts are unpaired and too small for a significance test.

## Files

- **Report:** `human_review_comparison.json`, from `compare_audit.py`.
- **Not published:** the sheets contain MultiHop-RAG text and stay local.
