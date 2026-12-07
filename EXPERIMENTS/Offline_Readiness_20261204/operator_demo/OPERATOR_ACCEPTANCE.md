# Operator acceptance and STOP checklist: sealed one-document graph pilot

Written 4 December 2026, offline. This checklist runs nothing and authorizes nothing. No live pilot has been run, and no program that could run one exists yet (the sealed manifest says `live_executor_present: false`).

## 1. Fake acceptance is not live authorization

| | Fake acceptance (available now) | Live authorization (not granted) |
|---|---|---|
| Input | `FAKE_attested_snapshot.json`, hand-written, host `*.example.invalid`, placeholder identity | A fresh read-only snapshot taken by an authorized reader from the verified real endpoint |
| What "accepted" shows | The gate logic accepts a claim that matches the seal and rejects claims that do not | Nothing by itself: the gate checks a supplied JSON claim and cannot prove identity or freshness |
| Output flag | `live_run_authorized: false`, `provider_calls: 0`, `database_writes: 0` | Needs Khalil's explicit, written approval for one capped write/provider run, plus an executor that does not exist yet |

Passing the demo or the gate tests never counts as permission for live work.

## 2. Reproduce the fake demo and the tests (offline)

From `RAG/CODE`, with no credentials in the environment:

```bash
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI PYTHONDONTWRITEBYTECODE=1 python3 ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/run_demo.py
```

Expected: exit code 0, `Gate result     ACCEPTED`, `provider calls 0, database writes 0`, `live_run_authorized=False; sealed live_executor_present=False`, and two `REFUSED:` lines. Any `NOT REFUSED` line, or exit code 1, is a gate defect: STOP.

```bash
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 bash scripts/test.sh -q -p no:cacheprovider ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/test_run_demo.py tests/test_graph_pilot_gate.py
```

Expected on 4 December 2026: `14 passed` (1 demo test, 13 gate tests). Dependency deprecation warnings are expected.

Gate CLI on its own, with the fake snapshot:

```bash
python3 -m evaluation.graph_pilot_gate --sealed ../../EXPERIMENTS/Offline_Readiness_20261204/GRAPH_PILOT_ONE_SEALED.json --snapshot ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/FAKE_attested_snapshot.json
```

Expected: a JSON plan with `"live_run_authorized": false`. With an invalid or unreadable input, the CLI prints `error: <reason>` and exits through argparse with a non-zero code.

Precondition: `RAG/CODE/evaluation/graph_pilot_gate.py` and `graph_pilot_manifest.py` are uncommitted work by Codex. If they change, re-run both commands before relying on this checklist.

## 3. Gate refusal scenarios and expected messages

Each row was checked offline on 4 December 2026 by changing one field of the fake snapshot (or the seal) and calling `make_plan`. Every case raised `ValueError`.

| Change to the snapshot | Expected message |
|---|---|
| `uri` is `bolt://localhost:7687` or `bolt://127.0.0.1:7687` | `unknown or unverified endpoint identity; localhost SSH listener is insufficient` |
| `uri` is remote but unencrypted (`bolt://…`, not `bolt+s` / `neo4j+s`) | same as above |
| `verification_method` is anything other than `independent_remote_identity` | same as above |
| `observed_identity` differs from `expected_identity` | same as above |
| `endpoint` missing | `missing verified endpoint evidence` |
| `owner` is not `eval-mhrag`, or `label_prefix` is not `Eval` | `live snapshot owner or label mismatch` |
| Other `document_id`; 5 or 7 chunks; a duplicated chunk; `graph_status` not `failed`; two documents | `live snapshot does not match the exact document and six chunks` |
| Any edit to the sealed manifest | `sealed manifest digest mismatch` |

Chunk order does not matter: the fake snapshot lists the six sealed chunks in reverse and is accepted.

## 4. What independently identifies the real endpoint

None of the following counts as identity evidence:
- a listener on `localhost:7687` (on this Mac it is an SSH process, not Neo4j);
- a matching `NEO4J_URI` setting, a successful login, or an old "done" flag;
- any value typed into the snapshot JSON, including `observed_identity`.

Acceptable evidence, to be fixed by Khalil before any connection:
1. An operator-approved, immutable target identity written down in advance (for example the server's TLS certificate fingerprint, or the hosted database instance ID shown in the provider console), recorded with who approved it and when.
2. A connection over `bolt+s` or `neo4j+s` to a non-loopback host, in which the identity presented by the server is compared with the approved value before any query.
3. The read-only snapshot taken in that same verified connection.

## 5. Evidence the authorized reader must collect before any limited pilot

Read-only only. Each item is stored in a new file in a new folder; the historical index folder stays untouched.

- [ ] Written approval from Khalil for the read-only step, naming the endpoint identity from §4.
- [ ] Endpoint record: URI, approved identity, observed identity, method, UTC time.
- [ ] Owner-scoped (`eval-mhrag`, label prefix `Eval`) read-only aggregate: total documents and counts per graph status. Compare with the historical log (609 documents; 358 marked done and 251 failed before the fixes). Write down any difference; do not explain it away.
- [ ] Snapshot of the sealed document `d64c1cb2…bab8`: its graph status and all chunk IDs, which must be exactly the six sealed IDs.
- [ ] Gate output on that real snapshot, plus the SHA-256 of the snapshot file.
- [ ] SHA-256 of the seal (`73b902a4…6ee4`), the historical log (`98956368…5761`) and the two dataset files, re-checked unchanged.
- [ ] A reviewed executor that re-checks the endpoint and the snapshot in the same connection, enforces the caps in §6 and aborts on any drift. It does not exist today.
- [ ] Separate written approval from Khalil for one capped write/provider run, stating the caps in §6 and a cost ceiling in money.

## 6. Estimates versus actual cost

These come from the seal and the historical log. They are not measurements of a future run.

| Item | Ceiling or estimate | Source |
|---|---|---|
| Extraction requests | 6, at most 12 with one token retry | seal (cap) |
| Requested completion tokens | at most 73,728 | seal (cap) |
| Embedding | at most 1 batch of 32, plus 1 dimension probe if the generic indexer is used | seal (cap) |
| Transport retries | 0 assumed | seal (assumption) |
| Time | about 70 s for 6 passages at the historical median of 11.63 s per passage | historical log (estimate) |
| Money | not estimated; no price has been measured or recorded | none |

Requested tokens are an upper limit on what is asked for, not tokens billed. Actual cost is known only from the provider's own usage records after a run, and must be recorded next to these estimates.

## 7. STOP conditions

Stop and report; do not retry around the problem:
- the demo or tests deviate from §2, or any §3 case is accepted;
- the endpoint can only be reached through the localhost tunnel, or the identity cannot be compared with an approved value;
- the owner aggregate or the sealed document differs from the seal or the historical log in a way nobody can explain;
- the snapshot has no current status for the document, or anything other than the exact six chunks;
- any hash in §5 changed;
- a step would write, call a provider, or touch the historical index folder without the written approval in §5;
- a cap in §6 would be exceeded, or a provider or database error occurs during an approved run (the indexer stops at the first one);
- no executor exists. This is true today.

## Remaining hard blocker

The real endpoint identity has not been fixed or verified, no read-only snapshot exists, and no guarded executor exists. Until Khalil approves an identity and an executor is written and reviewed, the pilot stays at fake acceptance only.
