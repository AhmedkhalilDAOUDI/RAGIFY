# Acceptance work: gaps found and fixed (pipeline owner)

Baseline candidate: `2acfe25` (deploy/ragify-demo). Fix commits: d550ac9, d9bec8f, ba2e4e1.
Environment for every run below: **local live**, real HTTP API (uvicorn, loopback), disposable Neo4j 2026.10.2,
generation and graph extraction by qwen2.5:14b (digest 7cdf5a01…) on the RTX machine, deterministic local embedding
and term-overlap reranking. Not the hosted NIM configuration. No paid calls.
Smoke corpus: the pipeline owner's own (orchard.md, vell.md, kettle.txt, manual.pdf, broken.pdf), not the
independent acceptance cases.

| Gap (proven on baseline) | Fix | Commit |
|---|---|---|
| Model writes `[n=1]`; parser finds no citation; answer returned as supported with 0 citations | Citation fix already evaluated in the held-out runs (alias markers, v2 prompt, one citation retry) | d550ac9 |
| Provider outage on the stream path (the UI path) returned a `final` INSUFFICIENT_EVIDENCE refusal | API returns 502 / SSE `error` when the answer has a technical `failure` (stream_error, token_budget) | d9bec8f |
| Refusal written `INSUFFICIENT_Evidence` scored as an answer (`insufficient_evidence: false`) | Abstention token matched case-insensitively, `_` or space | ba2e4e1 |

Not changed (by design, documented): PDF clause headings with a one-word title shorter than 7 letters need bold-font
evidence (guard against false headings); a hand-made PDF without bold fonts loses those labels.
Graph credit: on the smoke corpus, regular retrieval already found every needed passage; graph expansion added no
graph-only evidence (trace `graph` ⊆ `fused` or empty).

After fixes (ba2e4e1): unit suite 239 passed / 21 skipped; browser e2e 2/2; frontend 17/17.
Local live UI check (signed-in workspace on the fixed app): sign-in → upload 2 files → GraphRAG two-document
question → answer cites [1] and [2] → clicking [2] highlights the staff-note passage.
