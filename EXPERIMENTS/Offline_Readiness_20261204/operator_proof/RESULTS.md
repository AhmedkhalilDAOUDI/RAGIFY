# Fault-injection proof for the graph pilot path, run offline on 4 December 2026

`test_fault_injection.py` runs the real index driver (`evaluation/build_index.py`), checkpoint lock (`evaluation/index_checkpoint.py`), extraction retry (`graph/extraction.py`) and NVIDIA client retry loop (`backend/nim/client.py`). Only the external boundaries are fake:
- the HTTP transport, which is `httpx.MockTransport` on a reserved `.invalid` host;
- the Neo4j store;
- `git rev-parse`.

Socket connects are disabled. No credentials are present (placeholder strings only). The dataset files are only read.

From `RAG/CODE`:

```bash
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 bash scripts/test.sh -v -p no:cacheprovider ../../EXPERIMENTS/Offline_Readiness_20261204/operator_proof/test_fault_injection.py
```

Result: **11 passed** in 1.43 s. Each test asserts what the code does today, including the gaps. A passing test does not mean the acceptance criterion is met.

## Verdict per question

| Question | Verdict | Evidence (test) |
|---|---|---|
| Does a wrong target fail before any work? | **No.** The sealed gate is never called by the driver. With `NEO4J_URI=bolt://localhost:7687`, the driver writes `index_config.json` and `doc_map.json` and sends one embedding request (the dimension probe) before it touches the target. The target failure then escapes `main()` as an uncaught `ServiceUnavailable`, and the provider request is logged nowhere. | `test_q1_…` |
| Do all request attempts, including retries, count under the caps? | **No.** Nothing counts or caps requests. With the default `NVIDIA_MAX_RETRIES=3`, a worst case of three transient 503s per request, plus a truncated first answer, makes 48 HTTP attempts and requests 294,912 completion tokens for the 6 sealed chunks. The seal allows 12 attempts and 73,728 tokens, and assumes 0 transport retries. The seal arithmetic holds only with retries set to 0 (12 attempts, 73,728 tokens). A persistent outage stops after 4 attempts on the first chunk. | `test_q2_…` (4 tests) |
| Crash and restart? | **Partly.** These work: a partial last log line blocks restart; a clean restart with the same settings is accepted; changed settings are refused; SIGKILL releases the lock and a restart can proceed. The gap: a crash after extraction but before the log write leaves the 6 provider requests unrecorded, so a restart repeats them without knowing it. | `test_q3_…` (4 tests) |
| Concurrent attempts? | **Partly.** A second runner on the same output directory is refused ("already being indexed"). A runner on a different output directory is not refused, even with the same owner and document. The lock does not cover the target database. | `test_q4_…` (2 tests) |

## Smallest missing integration

A guarded pilot executor does not exist. The gate docstring (`evaluation/graph_pilot_gate.py`, lines 9–15) requires one. The proof shows four concrete places where it must hook in:

1. **Target check before any work.**
   - **Where:** `evaluation/build_index.py:127`, before `pin_index_checkpoint`, and `:65`, before `eval_pipeline`.
   - **Problem:** the driver accepts any `NEO4J_URI` and sends the dimension probe (`:39`) before it connects to the store (`:40`).
   - **Needed:** verify the endpoint against the approved identity, run `graph_pilot_gate.make_plan` on a fresh snapshot from that connection, and restrict the run to the sealed document. Today `--limit` selects a corpus prefix.
2. **Request budget at the HTTP attempt level.**
   - **Where:** `backend/nim/client.py:115–117`, the loop that sends each attempt (the streaming path is at `:274`).
   - **Problem:** extraction retries (`graph/extraction.py:103–105`) multiply with transport retries.
   - **Needed:** a shared counter of attempts and requested tokens, checked before each `self._client.request`, which aborts at the seal caps. Alternatively, force `max_retries=0` and enforce the 12-attempt cap above it.
3. **Write-ahead attempt record.**
   - **Where:** `evaluation/build_index.py:74`; the record is written only at `:88`, after `pipe.index` returns.
   - **Needed:** append an "about to call" record, with a durable flush, before each provider request, so a crash leaves a count that a restart must respect.
4. **Lock on the target, not the folder.**
   - **Where:** `evaluation/index_checkpoint.py:33–35`, which locks `<out>/.index.lock`.
   - **Needed:** a lock keyed on the target identity and owner, so a second output directory cannot run against the same database and document.

None of this was implemented here, because the brief keeps backend and Codex files read-only. Until item 1 exists, no live pilot can start safely.
