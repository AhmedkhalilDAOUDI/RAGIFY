# Recheck of the v1 review findings: self-check by the pipeline owner

The independent recheck stopped one minute in, on a provider usage limit, without producing findings. Everything
below was run by the pipeline owner. It is **not** independent sign-off, which remains pending.

Candidate: 8bf6d84 (product/verify-fixes). Pipeline code is the same as 5908d01; only tests were added.

| Finding | Check | Shipped 6e68849 | Candidate |
|---|---|---|---|
| Labelled lines lose citations | `Lead: Odile Marsh [1].` / `Code: ZR-5803 [2].` | 0 ids, 100% coverage | ids a, b; coverage 1.0 |
| Structured data must stay protected | `key: [1]`, JSON string, fenced code | protected | protected (0 ids, 0.0 coverage) |
| Alias after inline code | ``Run `make` [n=1].`` | unbound | bound |
| Correction-stage outage | real API app, fake provider: uncited first answer, then a 503 on the correction | JSON 200 with the uncited answer | JSON 502; SSE ends with `error`, no `final` |
| `llm_only` refusal case | `Insufficient_Evidence …` | not flagged | flagged |
| Checker false passes | the 8 tests in `test_check_acceptance_verify.py` | 8 fail | 8 pass |

Each new pipeline test was run against an exported copy of 6e68849. All three citation and outage tests in
`test_citation_candidate.py`, and the API test, **fail on the shipped code** and pass on the candidate.

Suites on the candidate:
- unit: 246 passed, 21 skipped
- checker tests: 28/28

Live runs (local live, `results_v2/`):
- shipped: 15/15
- candidate: 15/15 twice
- positive control: 2/2
- release checks: 20/20 before restart, 2/2 after restart
- browser flow: 6/6

Not done: new adversarial falsifications by someone other than the author, and a live hosted run.
