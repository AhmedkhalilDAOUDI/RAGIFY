# Release-readiness checks

Release commit: `b3da9b5` (deploy/ragify-demo on GitHub; CI run 48358641627 green, all 6 jobs).
Status: Self-check by the pipeline owner. Not independently verified.

## Results
Local results come from the same app code, run with the local model and a disposable Neo4j database. No paid calls.

| # | Item | Local live | Hosted |
|---|---|---|---|
| 1 | Clean build and final-commit regression | **PASS**: CI green; `acceptance14.json` 14/14; `positive_run1/2.json` PASS | n/a (commit-level) |
| 2 | Hosted wiring (FastAPI, Neo4j, model provider) | n/a | **BLOCKED**: no approved host |
| 3 | Sign-in, wrong password, logout, unauthenticated access refused | **PASS** (`local_before.json`, 9 checks) | BLOCKED |
| 4 | Two uploads, multi-document citations, highlight in the browser | **PASS**: API (`local_before.json`) and browser (`local_browser/`, 6/6, recorded) | BLOCKED |
| 5 | Abstains on an absent fact; provider failure is a technical error | **PASS**: abstention in `local_before.json`; outage = 503 and SSE error in acceptance case `fail-01` | Abstention: BLOCKED. Outage cannot be safely injected on a live host, so it is covered locally only |
| 6 | Document still queryable after a restart | **PASS** (`local_after.json`, after a full process restart on the same database) | BLOCKED |
| + | Tenant isolation: user B cannot see, query, browse in the graph or delete user A's documents | **PASS** (`local_before.json`, 5 checks) | BLOCKED |
| + | Fallback recording | `local_browser/flow.webm` (local live run of item 4) | |

## Rerun on a host
Create two accounts with `backend/manage.py`, because registration is off on the host. Then:
```
export RC_USER_A=... RC_PASS_A=... RC_USER_B=... RC_PASS_B=...
python release_check.py --base https://HOST --phase before --state state.json --out host_before.json
# restart the service from the host dashboard
python release_check.py --base https://HOST --phase after --state state.json --out host_after.json
python browser_flow.py --base https://HOST --out host_browser      # uploads the same two documents as user B
```
Order matters: run `release_check.py --phase before` first. Its isolation checks expect user B to have no documents,
and `browser_flow.py` then uploads documents as user B.
Each hosted query costs model calls.

Checksums: `RESULTS.sha256`.
