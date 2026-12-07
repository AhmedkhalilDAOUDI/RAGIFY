# Offline pilot guard prototype (not a live executor)

`pilot_guard.py` is an isolated prototype for the gaps shown in `../RESULTS.md`. It does not verify a real endpoint, open Neo4j or call a provider, and nothing in the backend uses it.

- **Gate first.** `open_guard` calls the real `evaluation.graph_pilot_gate.make_plan` before it creates the ledger, takes the lock or allows any transport call.
- **One ledger per target.** The ledger and lock are keyed on the canonical target (scheme, lower-case host, port, identity claim), owner, label prefix and seal digest, so every output directory shares one budget and one lock.
- **Reserve before each attempt.** `GuardedTransport` wraps the transport under a real `NimClient`. Before every physical HTTP attempt, retries included, it appends a reservation and fsyncs it, counted against the seal caps: 12 chat attempts and 73,728 requested tokens; 2 embedding attempts. After the response it appends a settlement.
- **Restart.** A reservation without a settlement, or a torn last line, makes `open_guard` raise `AmbiguousSpend`. Nothing is refunded or retried automatically.

From `RAG/CODE`:

```bash
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 bash scripts/test.sh -v -p no:cacheprovider ../../EXPERIMENTS/Offline_Readiness_20261204/operator_proof/prototype/test_pilot_guard.py
```

Result on 4 December 2026: **6 passed** (0.52 s). All proof tests together with the gate tests: 30 passed.

| Test | Shows |
|---|---|
| wrong target | Localhost URI, mismatched identity and a missing chunk are each refused by the gate: 0 fake provider calls, no ledger directory created |
| cap despite retries | Real `NimClient` with 3 transport retries and real extraction token retry: stopped at 12 physical attempts and 65,536 requested tokens (unguarded, the same script makes 48 and 294,912). Restart keeps the spend |
| token cap | A 9 × 8,192 = 73,728 reservation fills the cap; 1 more token is refused |
| contention | A child process holds the target (upper-case host, same canonical key); a second output directory is refused. Sequentially, `out_a` uses 8 attempts and `out_b` is stopped after the remaining 4 |
| restart, ambiguous spend | A child process dies inside the request after reserving (exit 9). Reopening raises `AmbiguousSpend`; 0 calls; ledger bytes unchanged |
| torn record | A partial last line is refused |

## Limits and blockers

- The snapshot is still a JSON claim. Real identity verification and a fresh read-only snapshot in the same connection are not implemented.
- The guard is not wired into `evaluation/build_index.py` (lines 39, 65, 74, 88, 127) or `backend/nim/client.py`. Wiring it in means changing backend files owned elsewhere.
- Settlement records the HTTP status only. A fake 503 still uses an attempt, on purpose. Whether the provider billed a request is not known.
- The lock is `fcntl.flock` on one machine. It does not coordinate across hosts.
- Clearing an ambiguous reservation needs a manual, documented operator decision; no tool for it exists, by design.
