import hashlib
import importlib.util
from pathlib import Path
import socket

HERE = Path(__file__).resolve().parent


def _digest_tree():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(HERE.parent.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def test_demo_accepts_fake_snapshot_refuses_unsafe_and_writes_nothing(capsys):
    before = _digest_tree()
    original_socket = socket.socket
    spec = importlib.util.spec_from_file_location("run_demo", HERE / "run_demo.py")
    demo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(demo)
    try:
        assert demo.main() == 0
    finally:
        socket.socket = original_socket
    out = capsys.readouterr().out
    assert "FAKE snapshot" in out and "Gate result     ACCEPTED" in out
    assert "provider calls 0, database writes 0" in out
    assert "live_run_authorized=False" in out
    assert out.count("REFUSED:") == 2 and "NOT REFUSED" not in out
    assert _digest_tree() == before
