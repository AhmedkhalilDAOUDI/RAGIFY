# Graph positive control (mechanism test)

**Question.** Can graph expansion in the real app add a passage that regular retrieval misses, through a Neo4j
bridge entity, and does the answer then cite both supporting passages? This is a test of the mechanism only.
It says nothing about how often the graph helps on real questions (on the acceptance corpus and the held-out runs
it added no graph-only evidence).

**Status.** Self-check by the pipeline owner. It has not been independently verified.

## Frozen before any run (commit c7d53a8)
- `fixture/`: seven synthetic documents. A (`a_trial.md`) holds the question clue and names the bridge entity,
  Ivo Brannagh. B (`b_register.md`) holds the required fact, KT-2290, and shares no word with the question. Five
  distractors share question words but contain neither the bridge nor the fact.
- `expected.json`: the question, the settings, the expected passages, pass criteria P1 to P4, and control C1.
- `FROZEN.sha256`: checksums of the fixture and of `expected.json` (`shasum -a 256 -c FROZEN.sha256`).
- The runner and checker were committed at 3da4624, before the first run. The settings were not changed after any
  output was seen.

## Setup
- Code: commit 3da4624. Its pipeline code is identical to a35d624; `git diff a35d624 3da4624 -- RAG` is empty.
- Environment, **local live**:
  - the real HTTP API (uvicorn on loopback), with register, login, upload and `/api/query`
  - a disposable Neo4j database, wiped before each run
  - qwen2.5:14b on the RTX machine, for graph extraction and answers
  - deterministic token-hash embedding and term-overlap reranking
  - no paid calls
- Query: `top_k=4`, `candidates=4`, `research=true`, with `PipelineSettings()` defaults (graph_seeds 5,
  graph_limit 10, graph_slots 2).
- Three runs on the same index: `hybrid_rerank`, `graphrag` with expansion on, and `graphrag` with expansion off
  (graph_limit 0).

```
NEO4J_URI=... NEO4J_PASSWORD=... ./run.sh "$PWD/results/runN.json"
python check_control.py results/runN.json
```

## Result: PASS, 2 of 2 runs (results/run1.json, results/run2.json)
| Check | Run 1 | Run 2 |
|---|---|---|
| P1 hybrid_rerank misses B: B is in no dense or BM25 candidate and not among the sources | PASS | PASS |
| P2 graphrag adds B: B is in `trace.graph`, not in `trace.fused`, and among the sources | PASS | PASS |
| P3 Neo4j: A's seed chunk and B's chunk both MENTION `Ivo Brannagh`, and the trace explanation names it | PASS | PASS |
| P4 the graphrag answer contains KT-2290 and cites A [1] and B [4] | PASS | PASS |
| C1 graphrag with expansion off: empty graph trace and B not among the sources | PASS | PASS |

Run 1 answers, verbatim:
- graphrag, expansion on: "…is Ivo Brannagh, and his identifier is KT-2290. [1][4]"
- hybrid_rerank and graphrag with expansion off: "…is identified by the name Ivo Brannagh [1]."
  This is a wrong answer that does not abstain. Without B, the model presented the name as the identifier.

The fixture was built so that regular retrieval cannot reach B. It shows that the mechanism works when that
holds, not that the condition is common.

## Original acceptance suite on the same code
`results/acceptance14_recheck.json` with its report: 14/14. Graph expansion again added no graph-only evidence
on that corpus.

Checksums of every result file: `results/RESULTS.sha256`.
