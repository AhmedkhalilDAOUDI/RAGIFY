"""Offline fault-injection proof for the graph pilot path.

Code under test is real: evaluation.build_index (main, eval_pipeline, _run_articles),
evaluation.index_checkpoint.pin_index_checkpoint, evaluation.graph_pilot_gate,
graph.extraction.extract_document and backend.nim.client.NimClient (retry loop).
Faked boundaries only: the HTTP transport (httpx.MockTransport on a reserved .invalid
host), the Neo4j store, and `git rev-parse`. No socket is opened.

Assertions record what the code does today, including gaps. A passing test here
is not a passing acceptance criterion; see RESULTS.md for the verdict per question.
"""

import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import textwrap

import httpx
import pytest
from neo4j.exceptions import ServiceUnavailable

from backend.nim.client import NimClient, NimUnavailableError
from backend.nim.config import NimSettings
from evaluation import build_index, graph_pilot_gate
from evaluation.index_checkpoint import pin_index_checkpoint
from graph.extraction import extract_document

CODE = Path(build_index.__file__).resolve().parents[1]
DATA = CODE.parents[1] / "EXPERIMENTS" / "data" / "multihop-rag"
BASE = "https://nim.example.invalid/v1"  # reserved domain; only MockTransport ever sees it
CHUNKS = [(f"c{i}", f"Synthetic passage {i}. Acme acquired Beta in 2020.") for i in range(6)]
OK_JSON = json.dumps({"entities": [], "relations": []})


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(*a, **k):
        raise RuntimeError("network disabled in offline proof")
    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)


class Transport:
    """Records every HTTP attempt the real NimClient makes; replies from a script."""

    def __init__(self, reply):
        self.reply, self.attempts = reply, []

    def __call__(self, request):
        body = json.loads(request.content or b"{}")
        self.attempts.append((request.url.path, body.get("max_tokens")))
        return self.reply(request.url.path, body, self.attempts)


def chat(content, finish="stop"):
    return httpx.Response(200, json={"choices": [{"message": {"content": content}, "finish_reason": finish}],
                                     "usage": {"completion_tokens": 1}})


def client(transport, retries):
    settings = NimSettings(api_key="offline-placeholder", base_url=BASE, embedding_model="fake-embed",
                           max_retries=retries, max_retry_delay=0.001)
    return NimClient(settings, http_client=httpx.Client(transport=httpx.MockTransport(transport)))


# Q1: does a wrong target fail before any work? -------------------------------------------

def test_q1_wrong_target_reaches_provider_and_writes_checkpoint_before_any_gate(tmp_path, monkeypatch):
    events, gate_calls = [], []
    transport = Transport(lambda path, body, _: httpx.Response(
        200, json={"data": [{"index": 0, "embedding": [0.0] * 4}], "usage": {}}))

    def real_client_fake_transport(settings):
        events.append("nim_client_created")
        return client(transport, settings.max_retries)

    class WrongTargetStore:
        def __init__(self, uri, *a, **k):
            events.append(f"neo4j_store:{uri}:after_{len(transport.attempts)}_provider_attempts")
            raise ServiceUnavailable("simulated: localhost SSH listener is not the approved target")

    monkeypatch.setattr(build_index, "NimClient", real_client_fake_transport)
    monkeypatch.setattr(build_index, "Neo4jStore", WrongTargetStore)
    monkeypatch.setattr(build_index.subprocess, "run",
                        lambda *a, **k: subprocess.CompletedProcess(a, 0, stdout="0" * 40, stderr=""))
    monkeypatch.setattr(graph_pilot_gate, "make_plan", lambda *a: gate_calls.append(a))
    monkeypatch.setenv("NEO4J_URI", "bolt://localhost:7687")
    monkeypatch.setenv("NEO4J_PASSWORD", "offline-placeholder")
    monkeypatch.setenv("NVIDIA_API_KEY", "offline-placeholder")
    monkeypatch.setenv("NVIDIA_EMBEDDING_MODEL", "fake-embed")
    out = tmp_path / "out"

    with pytest.raises(ServiceUnavailable):  # escapes main(): eval_pipeline runs outside the per-article try
        build_index.main(["--data", str(DATA), "--out", str(out), "--limit", "1"])

    assert gate_calls == []                                   # the sealed gate is never consulted
    assert transport.attempts == [("/v1/embeddings", None)]   # dimension probe sent before the target is touched
    assert events == ["nim_client_created", "neo4j_store:bolt://localhost:7687:after_1_provider_attempts"]
    assert sorted(p.name for p in out.iterdir()) == [".index.lock", "doc_map.json", "index_config.json"]
    assert not (out / "index_log.jsonl").exists()             # the provider attempt is not logged anywhere


# Q2: do all request attempts, including retries, count under the caps? ---------------------

SEAL_CAPS = {"max_extraction_requests_if_one_token_retry": 12,
             "max_requested_completion_tokens_with_token_retry": 73728}


def worst_case(path, body, attempts):
    # Per logical request: 3 transient 503s, then the 4th attempt answers.
    # At 4096 tokens the answer is truncated (forces the token retry); at 8192 it succeeds.
    same = [a for a in attempts if a[1] == body["max_tokens"]]
    if len(same) % 4:
        return httpx.Response(503)
    return chat("", "length") if body["max_tokens"] == 4096 else chat(OK_JSON)


def test_q2_default_transport_retries_exceed_sealed_caps_and_nothing_enforces_them():
    transport = Transport(worst_case)
    results = extract_document(CHUNKS, client(transport, retries=3), model="fake-model", max_tokens=4096)
    requested = sum(t for _, t in transport.attempts)
    assert [r.outcome for r in results] == ["ok"] * 6        # the run "succeeds"
    assert len(transport.attempts) == 48                     # 6 chunks x 2 token sizes x 4 HTTP attempts
    assert requested == 294912                               # vs sealed 73,728
    assert len(transport.attempts) > SEAL_CAPS["max_extraction_requests_if_one_token_retry"]
    assert requested > SEAL_CAPS["max_requested_completion_tokens_with_token_retry"]


def test_q2_seal_arithmetic_holds_only_with_transport_retries_disabled():
    transport = Transport(lambda p, body, a: chat("", "length") if body["max_tokens"] == 4096 else chat(OK_JSON))
    extract_document(CHUNKS, client(transport, retries=0), model="fake-model", max_tokens=4096)
    assert len(transport.attempts) == 12
    assert sum(t for _, t in transport.attempts) == 73728


def test_q2_default_env_retry_setting_is_three_not_the_sealed_zero(monkeypatch):
    monkeypatch.delenv("NVIDIA_MAX_RETRIES", raising=False)
    monkeypatch.setenv("NVIDIA_API_KEY", "offline-placeholder")
    assert NimSettings.from_env().max_retries == 3            # build_index uses from_env (build_index.py:38)


def test_q2_persistent_outage_stops_after_one_logical_request():
    transport = Transport(lambda *a: httpx.Response(503))
    with pytest.raises(NimUnavailableError):
        extract_document(CHUNKS, client(transport, retries=3), model="fake-model", max_tokens=4096)
    assert len(transport.attempts) == 4                       # first chunk only; the driver would then pause


# Q3: crash and restart -------------------------------------------------------------------

def contract(**over):
    return {"version": 1, "owner": "eval-mhrag", "limit": 1, **over}


def test_q3_crash_mid_document_leaves_provider_attempts_unlogged(tmp_path, monkeypatch):
    transport = Transport(lambda *a: chat(OK_JSON))
    nim = client(transport, retries=0)

    class CrashingPipe:
        def index(self, *a):
            extract_document(CHUNKS, nim, model="fake-model", max_tokens=4096)
            raise RuntimeError("simulated process crash after extraction, before the log write")

    class Store:
        def close(self):
            pass

    monkeypatch.setattr(build_index, "eval_pipeline", lambda no_graph: (CrashingPipe(), Store(), None, nim, "m"))
    article = build_index.load(DATA)[0][0]
    log = tmp_path / "index_log.jsonl"
    with pytest.raises(RuntimeError):
        build_index._run_articles([article], log, no_graph=False)
    assert len(transport.attempts) == 6
    assert not log.exists() or log.read_text() == ""         # restart sees no record of those 6 requests


def test_q3_partial_log_record_blocks_restart(tmp_path):
    out = tmp_path / "out"
    with pin_index_checkpoint(out, contract(), {"d": "u"}, "t0") as log:
        log.write_text('{"i": 1, "doc_id": "d", "graph_status": "done"}\n{"i": 2, "doc_')
    with pytest.raises(ValueError, match="partial record"):
        with pin_index_checkpoint(out, contract(), {"d": "u"}, "t1"):
            pass


def test_q3_clean_restart_accepted_and_changed_settings_refused(tmp_path):
    out = tmp_path / "out"
    with pin_index_checkpoint(out, contract(), {"d": "u"}, "t0") as log:
        log.write_text('{"i": 1}\n')
    with pin_index_checkpoint(out, contract(), {"d": "u"}, "t1") as log:
        assert log.read_text() == '{"i": 1}\n'
    with pytest.raises(ValueError, match="configuration changed \\(limit\\)"):
        with pin_index_checkpoint(out, contract(limit=2), {"d": "u"}, "t2"):
            pass


HOLDER = textwrap.dedent("""
    import sys, time
    sys.path.insert(0, sys.argv[1])
    from pathlib import Path
    from evaluation.index_checkpoint import pin_index_checkpoint
    with pin_index_checkpoint(Path(sys.argv[2]), {"version": 1, "owner": "eval-mhrag", "limit": 1}, {"d": "u"}, "t"):
        print("locked", flush=True)
        time.sleep(60)
""")


def hold_lock(out):
    proc = subprocess.Popen([sys.executable, "-c", HOLDER, str(CODE), str(out)], stdout=subprocess.PIPE, text=True,
                            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    assert proc.stdout.readline().strip() == "locked"
    return proc


def test_q3_sigkill_releases_lock_and_restart_resumes(tmp_path):
    out = tmp_path / "out"
    proc = hold_lock(out)
    proc.send_signal(signal.SIGKILL)
    proc.wait(timeout=10)
    with pin_index_checkpoint(out, contract(), {"d": "u"}, "t1"):
        pass


# Q4: concurrent attempts -----------------------------------------------------------------

def test_q4_second_runner_on_same_output_directory_is_refused(tmp_path):
    out = tmp_path / "out"
    proc = hold_lock(out)
    try:
        with pytest.raises(ValueError, match="already being indexed"):
            with pin_index_checkpoint(out, contract(), {"d": "u"}, "t1"):
                pass
    finally:
        proc.kill()
        proc.wait(timeout=10)


def test_q4_runner_on_a_different_output_directory_is_not_refused(tmp_path):
    proc = hold_lock(tmp_path / "out_a")
    try:
        with pin_index_checkpoint(tmp_path / "out_b", contract(), {"d": "u"}, "t1"):
            pass                                              # same owner, same document, no shared lock
    finally:
        proc.kill()
        proc.wait(timeout=10)
