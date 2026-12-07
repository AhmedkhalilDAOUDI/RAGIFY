"""End-to-end OFFLINE acceptance harness for the sealed one-document pilot. Not a live executor.

Real, unchanged code: evaluation.graph_pilot_gate (sealed gate), operator_proof/prototype/pilot_guard.py
(guard, ledger, GuardedTransport), backend.nim.client.NimClient and graph.extraction.extract_document.
Fake: only the injected HTTP transport (reserved .invalid host) and the FAKE snapshot. Sockets are
disabled; the ledger lives in a temporary directory that is deleted at exit.

Run from RAG/CODE:
  env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 \
    uv run --no-project --with httpx python ../../EXPERIMENTS/Offline_Readiness_20261204/operator_proof/e2e_offline/run_e2e.py
Exit 0 only if all three steps hold.
"""

import copy
import json
from pathlib import Path
import socket
import sys
import tempfile

HERE = Path(__file__).resolve().parent
READY = HERE.parents[1]
CODE = READY.parents[1] / "RAG" / "CODE"
sys.path[:0] = [str(CODE), str(READY / "operator_proof" / "prototype")]


def _no_network(*a, **k):
    raise RuntimeError("network disabled in offline harness")


socket.socket.connect = _no_network
socket.create_connection = _no_network

import httpx  # noqa: E402

from backend.nim.client import NimClient  # noqa: E402
from backend.nim.config import NimSettings  # noqa: E402
from graph.extraction import extract_document  # noqa: E402
from pilot_guard import BudgetExceeded, GuardedTransport, open_guard  # noqa: E402

SEALED = json.loads((READY / "GRAPH_PILOT_ONE_SEALED.json").read_text())
FAKE = json.loads((READY / "operator_demo" / "FAKE_attested_snapshot.json").read_text())
SEALED_IDS = SEALED["manifest"]["documents"][0]["chunk_ids"]
FIRST_TOKENS = 4096  # build_index.py passes max_tokens=4096; extraction retries once at 8192


class FakeProvider:
    """Synthetic provider: truncates every 4096-token request, answers every 8192-token retry."""

    def __init__(self):
        self.calls = []

    def __call__(self, request):
        tokens = json.loads(request.content)["max_tokens"]
        self.calls.append(tokens)
        if tokens == FIRST_TOKENS:
            body = {"choices": [{"message": {"content": ""}, "finish_reason": "length"}], "usage": {}}
        else:
            text = json.dumps({"entities": [{"name": "Acme", "type": "ORGANIZATION", "description": "synthetic"}],
                               "relations": []})
            body = {"choices": [{"message": {"content": text}, "finish_reason": "stop"}], "usage": {}}
        return httpx.Response(200, json=body)


def client(guard, fake):
    settings = NimSettings(api_key="offline-placeholder", base_url="https://nim.example.invalid/v1",
                           max_retries=3, max_retry_delay=0.001)
    return NimClient(settings, http_client=httpx.Client(transport=GuardedTransport(guard, httpx.MockTransport(fake))))


def chunks():
    return [(cid, f"Synthetic passage for {cid}: Acme reported results.") for cid in SEALED_IDS]


def ledger_ops(ledger_dir):
    files = list(ledger_dir.glob("*.jsonl"))
    assert len(files) == 1, files
    return [json.loads(x) for x in files[0].read_text().splitlines()]


def main() -> int:
    fake = FakeProvider()
    with tempfile.TemporaryDirectory(prefix="ragify-e2e-") as tmp:
        ledger_dir = Path(tmp) / "ledger"

        # 1. Mismatched attestation: rejected before any transport call or ledger file.
        bad = copy.deepcopy(FAKE)
        bad["endpoint"]["observed_identity"] = "some-other-database"
        try:
            with open_guard(SEALED, bad, ledger_dir, "out_first") as guard:
                extract_document(chunks(), client(guard, fake), model="fake-model", max_tokens=FIRST_TOKENS)
            raise AssertionError("mismatched attestation was accepted")
        except ValueError as exc:
            reason = str(exc)
        assert fake.calls == [] and not ledger_dir.exists()
        print(f"1 PASS  mismatched attestation rejected: {reason}")
        print("        transport calls 0, ledger directory created: no")

        # 2. Exact six sealed chunks, one token retry each: all succeed in exactly 12 physical attempts.
        with open_guard(SEALED, FAKE, ledger_dir, "out_first") as guard:
            results = extract_document(chunks(), client(guard, fake), model="fake-model", max_tokens=FIRST_TOKENS)
        assert [r.chunk_id for r in results] == SEALED_IDS
        assert [r.outcome for r in results] == ["ok"] * 6 and all(len(r.entities) == 1 for r in results)
        assert fake.calls == [FIRST_TOKENS, 2 * FIRST_TOKENS] * 6
        ops = ledger_ops(ledger_dir)
        assert [r["op"] for r in ops] == ["reserve", "settle"] * 12
        assert sum(r["tokens"] for r in ops if r["op"] == "reserve") == 73728
        print("2 PASS  6 of 6 sealed chunks extracted (outcome ok, 1 entity each)")
        print(f"        physical attempts {len(fake.calls)} (6 x 4096 truncated + 6 x 8192 ok), "
              f"requested tokens {sum(fake.calls)}, ledger 12 reserved / 12 settled")

        # 3. A distinct output directory on the same ledger: attempt 13 refused before the callback.
        try:
            with open_guard(SEALED, FAKE, ledger_dir, "out_repeat") as guard:
                extract_document(chunks()[:1], client(guard, fake), model="fake-model", max_tokens=FIRST_TOKENS)
            raise AssertionError("attempt 13 was allowed")
        except BudgetExceeded as exc:
            reason = str(exc)
        assert len(fake.calls) == 12
        assert ledger_ops(ledger_dir) == ops  # no 13th reservation written
        print(f"3 PASS  repeat run from out_repeat refused: {reason}")
        print("        transport calls still 12, ledger unchanged (no 13th reservation)")
    print("OFFLINE ACCEPTANCE: 3/3. Fake transport and fake snapshot; no live authorization.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
