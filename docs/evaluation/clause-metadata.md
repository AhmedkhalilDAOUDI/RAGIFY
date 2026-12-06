# Clause metadata and answer-generation behavior

This is a controlled comparison over **120 frozen French ISO 9001:2015 questions**: 100 provisionally answerable and 20 provisionally unsupported. It measures **whether the model replied**, not whether a reply is correct. It is not an end-to-end retrieval benchmark or a change to the deployed app.

![Vertical grouped bar chart: without labels 28 replies, 65 refusals, 7 flagged; with labels 82 replies, 16 refusals, 2 flagged](clause-metadata-comparison.svg)

| Question group | Outcome | Without clause labels | With verified clause labels |
|---|---|---:|---:|
| Answerable (100) | Reply without a refusal marker | 28 | 82 |
| Answerable (100) | Clear refusal | 65 | 16 |
| Answerable (100) | Flagged for review | 7 | 2 |
| Unsupported (20) | Clear refusal | 20 | 20 |
| All (120) | Technical error | 0 | 0 |

## What changed

Both arms ran the same Qwen2.5 14B model locally, using the same generation instruction, questions, selected excerpt bodies, source order, citation IDs, and decoding settings. The treatment filled the source section field with 96 authenticated clause labels across 89 answerable cases. Provenance was verified against saved evidence records, not inferred from the question or reference answer. The other 31 cases were unchanged controls. No new retrieval was run.

Of the treated pairs, **48 clear refusals and 6 flagged replies became replies without a refusal marker**. One refusal became flagged, six stayed refusals, and 28 remained replies. All 31 untreated controls kept the same outcome category between arms.

## What this does not show

- The rise from **28% to 82%** is a **54-percentage-point increase in reply rate**, not an accuracy result. In the treated arm, 80 of 82 replies contained structurally valid citation IDs. That only establishes that the IDs bind to supplied sources, not that the cited text supports the claims.
- All 20 unsupported cases were refused in both arms, but **none received a clause label**. This does not test robustness to misleading or incorrect labels.
- A verified clause label identifies where an excerpt belongs; it cannot restore a missing sentence or qualifier. Independent review of claim correctness and citation support is pending.

Only aggregate results are published. The standard, questions, excerpts, and per-case outputs are not included.
