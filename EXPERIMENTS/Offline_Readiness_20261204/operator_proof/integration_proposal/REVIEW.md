# Integration proposal: guarded one-document graph pilot runner (unapplied)

`graph_pilot_run.diff` (SHA-256 `1e79be5e…f9f0`, 402 lines) applies to `RAG/CODE` with `patch -p1`. It has not been applied to the repository. Before writing it, I checked that no such integration exists: no Python file outside the gate and its own tests imports `graph_pilot_gate`, and nothing uses `pilot_guard`.

## What the diff adds

It adds three new files and modifies no existing file:

| File | Content |
|---|---|
| `evaluation/pilot_guard.py` | The offline prototype guard, unchanged except its first docstring line. Evidence: 6 prototype tests and the end-to-end harness, `../e2e_offline/run_e2e.py` (3/3, six sealed chunks in exactly 12 attempts, then attempt 13 refused). |
| `evaluation/graph_pilot_run.py` | A dedicated pilot runner, separate from `build_index.py`. |
| `tests/test_graph_pilot_run.py` | 15 offline tests. |

The runner works in this order and fails closed at each step:

1. **Offline `preflight`.** It opens no socket, client, driver or ledger.
   - Runs the real sealed gate on the supplied snapshot.
   - Requires an approval JSON that binds the endpoint identity (equal to the snapshot's `expected_identity`), the extraction model (equal to `NVIDIA_EXTRACTION_MODEL`), `extraction_max_tokens` = 4096, the seal digest, the exact reviewed caps, and a complete spend authorization (positive ceiling, currency, `approved_by`, `approved_at`).
   - Re-derives the chunk IDs from the checksummed dataset and requires exactly the six sealed IDs, in order.
2. **`attested_session`: HYPOTHETICAL ADAPTER.** It must return a driver and a fresh snapshot from one connection whose server identity was checked against the approved identity. It is not implemented and raises `NotImplementedError`, so every run stops here, before any ledger, provider client or database driver exists.
3. **Unreachable, untested sketch.** The gate runs again on the live snapshot, which must give the same plan. Then the shared ledger lock is taken, and `guarded_nim_client` routes every physical HTTP attempt through `GuardedTransport`. Indexing the single sealed document is a second `NotImplementedError`, also marked HYPOTHETICAL.

## Tested offline (isolated copy, never the repository)

A pristine copy of `RAG/CODE` was patched in a scratch folder; the patched copy is byte-identical to the proposal. Tests imported the copy's modules (checked: `graph_pilot_run` imported from the scratch path). Credentials were removed from the environment and the network was not used.

- **`tests/test_graph_pilot_run.py`: 15 passed.**
  - Preflight accepts the complete synthetic inputs.
  - Nine approval defects are refused: empty or other identity, other model, token limit 8192, other seal, altered cap, missing spend authorization, zero ceiling, empty approver.
  - A missing approval, a localhost snapshot and chunk drift are refused.
  - `run` stops at the hypothetical adapter with 0 client, 0 transport and 0 ledger constructions; a preflight refusal does the same.
  - The command line without an approval file exits with code 2 and creates no ledger.
  - `guarded_nim_client` with a fake transport extracts all six sealed chunks in 12 attempts (73,728 requested tokens). A second output directory is then refused at attempt 13 with no extra call.
- **Full suite in the patched copy: 168 passed, 13 skipped**, which is the 153 previous passes plus the 15 new tests. `tests/test_graph_pilot_gate.py` was left out of the copy run because it locates the seal relative to its own path. It passes unchanged in the repository: 13 passed.

## Not tested, not working

- Endpoint identity verification and the live snapshot (`attested_session`): not implemented.
- Everything after the adapter: the live gate re-check, the ledger together with a real `httpx.HTTPTransport`, store and graph construction on the attested driver, and indexing of the one document.
- Any provider or Neo4j behavior, billing, or a real spend ceiling. The synthetic approval in the tests was approved by nobody.
- Database writes are not budgeted by the ledger. Only provider HTTP attempts are.

## To review before applying

- Where the guard should live (`evaluation/` is proposed) and who owns these files, given that Codex owns the evaluation backend.
- The approval JSON format and who signs it.
- Whether embedding attempts (cap 2: one probe plus one batch) are enough for `pipe.index` on one document. The dimension probe and the chunk batch would use both.

Remaining real gate: an implemented, reviewed `attested_session`, together with Khalil's real approval of an endpoint identity and a spend ceiling. Until both exist, the proposed runner refuses every live run.
