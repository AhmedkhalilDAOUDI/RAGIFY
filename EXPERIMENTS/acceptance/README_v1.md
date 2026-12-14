# Acceptance: upload to cited answer through the real API

**Authorship.** The pipeline owner wrote this suite as a takeover. The independent verifier assigned to it ran out
of quota before producing anything. Every result here is a **self-check by the pipeline owner**, not an independent sign-off.
Independent verification is still pending (see "Independent verification").

## What the cases prove (fictional corpus from `build_corpus.py`)
| Case | Question type | Expected fact | Required cited passage(s) |
|---|---|---|---|
| single-01 | one document | 23 days | boiler.txt "serviced every 23 days" |
| multi-01 | two documents (bridge: Odile Marsh) | ZR-5803 | harbor.md "led by Odile Marsh" + marsh.md "contractor code ZR-5803" |
| multi-02 | two documents (bridge: Tessaline 9) | 47 minutes | depot.md "supplied by the freight line Tessaline 9" + tessaline.txt "departs every 47 minutes" |
| absent-01 | not in the corpus | refusal (`insufficient_evidence`, no citations) | none |
| fail-01 | simulated provider outage | `/api/query` non-200, and the stream sends an `error` event and no `final` | none |
| pdf-01 | numbered PDF clause | thirty-one months | text of handbook.pdf clause 6.2; the cited source's section must carry "6.2" |
| uploads | broken.pdf, notes.exe | 400 with a clear detail, no traceback or file path | |

Every case runs in both `hybrid_rerank` and `graphrag`. A correct answer that leaves out a required citation fails.
`graph_added` is reported for each required source. It is true only when that source's chunk appears in
`trace.graph` and not in `trace.fused`, so graph expansion gets no credit for passages regular retrieval already
found. It is reported, not a pass condition.

## Run
```
python build_corpus.py /tmp/acorpus
# runner: EXPERIMENTS/acceptance/run.sh on the fix branch (needs NEO4J_URI, NEO4J_PASSWORD and the RTX tunnel)
run.sh --corpus /tmp/acorpus --cases cases.json --out results.json
python check_acceptance.py results.json --out report.json
pytest test_check_acceptance.py        # checker unit tests (20)
```

## Results
Every run used the same environment, labelled **local live**:
- the real HTTP API, served by uvicorn on loopback
- a disposable Neo4j 2026.10.2 database
- qwen2.5:14b on the RTX machine for answers and graph extraction
- deterministic local embedding and term-overlap reranking
- no paid calls

| Run | Code | Checks passed |
|---|---|---|
| results/accept_baseline.json | 2acfe25 (deploy/ragify-demo) | 2/14 (only the upload rejections) |
| results/accept_candidate.json | a35d624 (the fix branch) | 14/14 |
| results/accept_candidate_rep2.json | a35d624, repeat run | 14/14 |

On this corpus, graph expansion added no evidence that regular retrieval had not already found, in any graphrag run.
Hosted run: blocked (no approved host, and hosted inference calls are not approved).

## Independent verification
Pending. When the verifier's quota resets, it will:
- review the corpus, cases and checker against the task
- rerun the checker on the result files
- run the checker's unit tests
- review the three pipeline fixes

It cannot run the live runner, because its sandbox has no network and no Neo4j.
