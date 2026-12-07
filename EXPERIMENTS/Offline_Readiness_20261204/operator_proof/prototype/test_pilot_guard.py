"""Synthetic tests for the OFFLINE pilot guard prototype (not a live executor).

Real code: evaluation.graph_pilot_gate.make_plan, backend.nim.client.NimClient (retry loop),
graph.extraction.extract_document, and the prototype. Fake: HTTP transport (.invalid host),
the snapshot (operator_demo/FAKE_attested_snapshot.json), and crashing child processes.
"""

import copy
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import textwrap

import httpx
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from backend.nim.client import NimClient  # noqa: E402
from backend.nim.config import NimSettings  # noqa: E402
from graph.extraction import extract_document  # noqa: E402
from pilot_guard import AmbiguousSpend, BudgetExceeded, GuardedTransport, open_guard  # noqa: E402

READY = HERE.parents[1]
CODE = READY.parents[1] / "RAG" / "CODE"
SEALED_PATH = READY / "GRAPH_PILOT_ONE_SEALED.json"
FAKE_PATH = READY / "operator_demo" / "FAKE_attested_snapshot.json"
SEALED, FAKE = json.loads(SEALED_PATH.read_text()), json.loads(FAKE_PATH.read_text())
CHUNKS = [(f"c{i}", f"Synthetic passage {i}.") for i in range(6)]
OK = json.dumps({"entities": [], "relations": []})


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(*a, **k):
        raise RuntimeError("network disabled in offline proof")
    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)


def chat(content, finish="stop"):
    return httpx.Response(200, json={"choices": [{"message": {"content": content}, "finish_reason": finish}],
                                     "usage": {}})


class Fake:
    """Fake provider: per logical request, 3 transient 503s, then a reply (truncated at 4096 tokens)."""

    def __init__(self):
        self.calls = []

    def __call__(self, request):
        tokens = json.loads(request.content)["max_tokens"]
        self.calls.append(tokens)
        if sum(1 for t in self.calls if t == tokens) % 4:
            return httpx.Response(503)
        return chat("", "length") if tokens == 4096 else chat(OK)


def nim(guard, fake, retries=3):
    transport = GuardedTransport(guard, httpx.MockTransport(fake))
    settings = NimSettings(api_key="offline-placeholder", base_url="https://nim.example.invalid/v1",
                           max_retries=retries, max_retry_delay=0.001)
    return NimClient(settings, http_client=httpx.Client(transport=transport))


def ledger_lines(ledger_dir):
    files = list(ledger_dir.glob("*.jsonl"))
    assert len(files) == 1
    return [json.loads(x) for x in files[0].read_text().splitlines()]


def test_wrong_target_makes_zero_callbacks_and_touches_no_ledger(tmp_path):
    fake, ledger_dir = Fake(), tmp_path / "ledger"
    for change in (lambda s: s["endpoint"].update(uri="bolt://localhost:7687"),
                   lambda s: s["endpoint"].update(observed_identity="other-target"),
                   lambda s: s["documents"][0]["chunk_ids"].pop()):
        bad = copy.deepcopy(FAKE)
        change(bad)
        with pytest.raises(ValueError):
            with open_guard(SEALED, bad, ledger_dir, "out_a") as guard:
                extract_document(CHUNKS, nim(guard, fake), model="m", max_tokens=4096)
    assert fake.calls == [] and not ledger_dir.exists()


def test_cap_holds_despite_transport_and_token_retries(tmp_path):
    fake, ledger_dir = Fake(), tmp_path / "ledger"
    with open_guard(SEALED, FAKE, ledger_dir, "out_a") as guard:
        with pytest.raises(BudgetExceeded, match="chat attempt cap 12"):
            extract_document(CHUNKS, nim(guard, fake), model="m", max_tokens=4096)
    assert len(fake.calls) == 12 and sum(fake.calls) == 65536  # unguarded: 48 attempts, 294,912 tokens
    recs = ledger_lines(ledger_dir)
    assert [r["op"] for r in recs].count("reserve") == 12 == [r["op"] for r in recs].count("settle")
    with open_guard(SEALED, FAKE, ledger_dir, "out_a") as guard:  # restart: spend persists, nothing refunded
        with pytest.raises(BudgetExceeded):
            guard.reserve("chat", 4096)
    assert len(fake.calls) == 12


def test_token_cap_counts_requested_tokens(tmp_path):
    with open_guard(SEALED, FAKE, tmp_path / "ledger", "out_a") as guard:
        for _ in range(9):
            guard.settle(guard.reserve("chat", 8192), "200")  # 73,728 requested
        with pytest.raises(BudgetExceeded, match="requested-token cap 73728"):
            guard.reserve("chat", 1)


HOLD = textwrap.dedent("""
    import json, os, sys, time
    from pathlib import Path
    sys.path[:0] = [sys.argv[1], sys.argv[2]]
    import httpx
    from pilot_guard import GuardedTransport, open_guard
    sealed, snap = json.loads(Path(sys.argv[3]).read_text()), json.loads(Path(sys.argv[4]).read_text())
    snap["endpoint"]["uri"] = sys.argv[7]
    with open_guard(sealed, snap, Path(sys.argv[5]), "out_child") as guard:
        if sys.argv[6] == "hold":
            print("locked", flush=True)
            time.sleep(60)
        def crash(request):
            os._exit(9)  # process dies mid-request, after the reservation was written
        t = GuardedTransport(guard, httpx.MockTransport(crash))
        httpx.Client(transport=t).post("https://nim.example.invalid/v1/chat/completions", json={"max_tokens": 4096})
""")


def child(ledger_dir, mode, uri=None):
    uri = uri or FAKE["endpoint"]["uri"]
    return subprocess.Popen([sys.executable, "-c", HOLD, str(CODE), str(HERE), str(SEALED_PATH), str(FAKE_PATH),
                             str(ledger_dir), mode, uri], stdout=subprocess.PIPE, text=True,
                            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})


def test_contention_across_two_output_dirs_uses_one_lock_and_one_budget(tmp_path):
    ledger_dir = tmp_path / "ledger"
    upper = FAKE["endpoint"]["uri"].replace("evaluation-db", "EVALUATION-DB")  # same canonical target
    proc = child(ledger_dir, "hold", upper)
    try:
        assert proc.stdout.readline().strip() == "locked"
        with pytest.raises(RuntimeError, match="already in use"):
            with open_guard(SEALED, FAKE, ledger_dir, "out_b"):
                pass
    finally:
        proc.kill()
        proc.wait(timeout=10)
    fake = Fake()
    with open_guard(SEALED, FAKE, ledger_dir, "out_a") as guard:  # one chunk: 8 physical attempts
        assert [r.outcome for r in extract_document(CHUNKS[:1], nim(guard, fake), model="m", max_tokens=4096)] == ["ok"]
    with open_guard(SEALED, FAKE, ledger_dir, "out_b") as guard:  # other output dir, same budget: 4 left
        with pytest.raises(BudgetExceeded, match="chat attempt cap 12"):
            extract_document(CHUNKS[1:2], nim(guard, fake), model="m", max_tokens=4096)
    assert len(fake.calls) == 12
    assert {r["out_dir"] for r in ledger_lines(ledger_dir) if r["op"] == "reserve"} == {"out_a", "out_b"}


def test_restart_after_crash_with_pending_reservation_is_refused(tmp_path):
    ledger_dir = tmp_path / "ledger"
    proc = child(ledger_dir, "crash")
    assert proc.wait(timeout=30) == 9
    before = next(ledger_dir.glob("*.jsonl")).read_bytes()
    assert [r["op"] for r in ledger_lines(ledger_dir)] == ["reserve"]
    fake = Fake()
    with pytest.raises(AmbiguousSpend, match="never settled"):
        with open_guard(SEALED, FAKE, ledger_dir, "out_b") as guard:
            extract_document(CHUNKS, nim(guard, fake), model="m", max_tokens=4096)
    assert fake.calls == [] and next(ledger_dir.glob("*.jsonl")).read_bytes() == before


def test_torn_last_record_is_refused(tmp_path):
    ledger_dir = tmp_path / "ledger"
    with open_guard(SEALED, FAKE, ledger_dir, "out_a") as guard:
        guard.settle(guard.reserve("chat", 4096), "200")
        with guard.ledger.open("ab") as f:
            f.write(b'{"op": "reserve", "n": 1')
    with pytest.raises(AmbiguousSpend, match="torn"):
        with open_guard(SEALED, FAKE, ledger_dir, "out_b"):
            pass
