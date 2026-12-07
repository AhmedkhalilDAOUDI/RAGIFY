"""Offline operator demo for the sealed one-document graph pilot gate.

Feeds a FAKE attested snapshot to evaluation.graph_pilot_gate.make_plan and
prints what a future guarded executor would be allowed to attempt. It then
shows the gate refusing two unsafe snapshots (a localhost SSH listener and a
drifted chunk list). Sockets are disabled for the whole run, nothing is
written, and the printed plan authorizes nothing.

Run from RAG/CODE:  python3 ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/run_demo.py
"""

import copy
import json
from pathlib import Path
import socket
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEALED = HERE.parent / "GRAPH_PILOT_ONE_SEALED.json"
FAKE = HERE / "FAKE_attested_snapshot.json"


class _NoNetwork(socket.socket):
    def __init__(self, *args, **kwargs):
        raise RuntimeError("network disabled in offline demo")


def _refusal(make_plan, sealed, snapshot, change):
    bad = copy.deepcopy(snapshot)
    change(bad)
    try:
        make_plan(sealed, bad)
    except ValueError as exc:
        return str(exc)
    return None


def main() -> int:
    socket.socket = _NoNetwork  # any accidental connection attempt fails loudly
    sys.path.insert(0, str(ROOT / "RAG" / "CODE"))
    from evaluation.graph_pilot_gate import make_plan

    sealed = json.loads(SEALED.read_text())
    snapshot = json.loads(FAKE.read_text())
    plan = make_plan(sealed, snapshot)
    caps = plan["request_caps"]

    print("RAGIFY sealed pilot gate, OFFLINE DEMO with a FAKE snapshot")
    print("Nothing below was read from a database or sent to a provider.\n")
    print(f"Seal            {plan['manifest_sha256']}")
    print(f"Snapshot        {FAKE.name} (fake, identity claim: {plan['endpoint_identity_claim']})")
    print("Gate result     ACCEPTED (the fake claim matches the seal; this proves nothing about a real database)\n")
    print("What a future guarded executor WOULD be allowed to attempt (not run here):")
    print(f"  document        {plan['document_id']}")
    print(f"  chunks          {len(plan['chunk_ids'])} (exact sealed set)")
    print(f"  extraction      {caps['first_extraction_requests']} requests, at most "
          f"{caps['max_extraction_requests_if_one_token_retry']} with one token retry")
    print(f"  token ceiling   {caps['max_requested_completion_tokens_with_token_retry']} requested completion tokens")
    print(f"  embeddings      at most {caps['fallback_reembedding_batches_if_all_documents_missing']} batch "
          f"(size {caps['embed_batch_size_assumed']}), plus "
          f"{caps['generic_indexer_dimension_probe_if_used']} dimension probe if the generic indexer is used")
    print(f"  transport retries assumed  {caps['vendor_transport_retries_assumed']}\n")
    print(f"Executed now    provider calls {plan['provider_calls']}, database writes {plan['database_writes']}")
    print(f"Authorized      live_run_authorized={plan['live_run_authorized']}; "
          f"sealed live_executor_present={sealed['manifest']['live_executor_present']}\n")

    checks = {
        "localhost SSH listener as endpoint": lambda s: s["endpoint"].update(uri="bolt://localhost:7687"),
        "one chunk replaced by a foreign id": lambda s: s["documents"][0]["chunk_ids"].__setitem__(0, "foreign"),
    }
    failed = False
    print("Refusal checks:")
    for name, change in checks.items():
        reason = _refusal(make_plan, sealed, snapshot, change)
        failed |= reason is None
        print(f"  {name:38} {'REFUSED: ' + reason if reason else 'NOT REFUSED (gate defect)'}")
    print("\nNext real step needs: a verified remote identity, a fresh read-only owner-scoped snapshot,")
    print("an executor that does not exist yet, and Khalil's explicit write/provider authorization.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
