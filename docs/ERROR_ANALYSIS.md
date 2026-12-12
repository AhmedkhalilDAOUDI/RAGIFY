# Error analysis: ISO 9001 benchmark, wrong answers

Run analysed: the synchronized ISO 9001 run of 10 December 2026 on the deployed code (`1885ef1`),
100 answerable and 20 unsupported French questions, top 8 retrieval.

## Starting point

The judge, ChatGPT 6 Astra (`gpt-6.2-astra`, high reasoning effort), graded the 95 answers that
were not refusals: **57 correct, 6 partial, 32 wrong**. All 20 unsupported questions were refused.

## Method

For each of the 32 wrong answers, the same judge was given the question, the reference answer,
the system's answer and the passages retrieved for it, and asked to name the main cause.
The ISO standard is private, so no question, passage or answer text is reproduced here.

## Results

| Cause | What it means | Answers |
|---|---|---:|
| Judge too strict | The answer gives the reference point in other words | 18 |
| Evidence misread | The right passage was in the prompt but was read wrongly | 7 |
| Answer incomplete | The right passage was in the prompt but part of the question was left unanswered | 4 |
| Evidence not retrieved | A reference passage was outside the top 8 | 3 |
| Lost in context packing | Retrieved, then dropped when the prompt was assembled | 0 |
| **Total** | | **32** |

## What this shows

- **Retrieval is not the main problem.** Only 3 wrong answers lacked a reference passage in the
  top 8, and none lost one during context packing. All 3 are questions that ask two things in
  meaning, so one of the two needed passages ranked below the cut-off.
- **11 answers are generation errors with the right evidence in the prompt** (7 misread,
  4 incomplete). Generation used a local 14B model at temperature 0 with a 2,048-token context
  budget. These errors point at the answer model and its prompt.
- **18 answers may have been graded too harshly**, according to the judge itself.

## Caveat

The model that graded the answers also diagnosed them, so it was reviewing its own grades, and
no person has checked the 18 "too strict" cases. The headline result stays at **57 correct**.
No re-scored figure is reported until those cases are checked independently.

## Planned fix

1. Use a larger local answer model in place of the 14B model.
2. Add a prompt variant that asks the model to answer every part of the question (off by default).
3. Measure the change first on held-out questions, keeping a sealed held-out set untouched for
   the final measurement.
4. Rerun the 120-question ISO benchmark with the chosen setting.
5. Check a sample of the 18 "too strict" cases against human grades.

The thesis covers the same analysis in Chapter 7 (Section 7.3.4), with the limitation in
Chapter 8 and the fix in Chapter 9.
