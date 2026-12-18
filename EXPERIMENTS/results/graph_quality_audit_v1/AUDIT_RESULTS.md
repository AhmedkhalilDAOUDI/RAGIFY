# Graph-quality audit: DeepSeek extraction on MultiHop-RAG

A hand-graded check of the knowledge graph that C6 uses (EvalDs, owner `eval-mhrag`: 7,485 chunks, 29,414 entities, 50,705 relations, extracted by `deepseek-chat` on 15 Dec 2026). The graph was read from Neo4j and not changed. There is no blinding: there is only one graph, so there was nothing to hide from the grader.

## Sample and grading

- **Sample:** 50 chunks drawn at random (seed 20261218). From each chunk, up to 5 extracted entities and 5 relations, also drawn with the seed: 465 items (242 entities, 223 relations). On average the 50 chunks had 8.9 entities and 6.9 relations extracted.
- **Precision grades,** judged from the chunk text only:
  - `correct`: stated or directly implied by the chunk;
  - `wrong`: not supported, wrong type or wrong direction;
  - `generic`: true but too vague to help (counted as not correct).
- **Recall:** for chunks G01–G20 the grader listed the important entities and relations the extraction missed.
  - Recall = (extracted items × that chunk's sampled precision) / (that + missed items).

## Results

| | Graded | Correct | Wrong | Generic | Precision [95% Wilson CI] | Recall estimate (G01–G20) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Entities | 242 | 222 | 14 | 6 | 0.917 [0.876, 0.946] | 0.81 (44 missed) |
| Relations | 223 | 176 | 35 | 12 | 0.789 [0.731, 0.838] | 0.66 (69 missed) |

- **Entities are mostly right; relations are weaker.** About one sampled relation in five is wrong or too vague.
- **Most relations are untyped.** 134 of the 223 sampled relations (60%) are the generic `RELATED_TO`. Those are correct 114/134 (85%) but say little. The typed relations (`MEMBER_OF`, `LOCATED_IN`, `WORKS_ON`, …) are correct only 62/89 (70%).
- **A recurring error is outside knowledge.** The extractor sometimes adds facts the chunk does not state, such as completing a surname into a full name (G09: "Sweet" → "Brad Sweet") or placing a player in his country. These were graded `wrong` under the chunk-only rule.
- **Wrong items are spread out:** 24 of the 50 chunks have at least one; the worst have 5–6 (G09, G17, G21).

## What it means for C6

The graph's entities are reliable enough to seed traversal, but its relations are sparse in meaning and miss about a third of the important links in a chunk. That is consistent with the retrieval result: graph expansion reached many new articles (963) but few gold ones (47). The audit measures the quality of the graph, not its effect on retrieval; it does not by itself prove the cause of C6's lower Recall@8.

## Caveats

- One grader, no second annotator, so no agreement figure.
- The recall estimate depends on what the grader judged important. Many missed "relations" were listed as factual statements rather than triples, so relation recall is conservative.
- The precision CIs treat items as independent; items from the same chunk are correlated, so the true intervals are somewhat wider.

## Files

- `make_graph_audit.py`: draws the sample from Neo4j (read only).
- `sample.json`: the sampled chunk IDs and extraction counts.
- The chunk texts and the blank and graded sheets are kept locally: they quote the news articles, which belong to their publishers. `make_graph_audit.py` rebuilds the sheets from the graph.
- `score_graph_audit.py`: scoring; writes `graph_audit_scores.json`.
