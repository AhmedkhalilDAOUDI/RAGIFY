import copy
import json
from pathlib import Path

import pytest

from evaluation.graph_pilot_gate import main, make_plan


SEALED = Path(__file__).resolve().parents[3] / "EXPERIMENTS/Offline_Readiness_20261204/GRAPH_PILOT_ONE_SEALED.json"


def _inputs():
    sealed = json.loads(SEALED.read_text())
    doc = sealed["manifest"]["documents"][0]
    snapshot = {
        "endpoint": {"uri": "bolt+s://evaluation.example.invalid:7687",
                     "verification_method": "independent_remote_identity",
                     "expected_identity": "approved-target-1", "observed_identity": "approved-target-1"},
        "owner": "eval-mhrag", "label_prefix": "Eval",
        "documents": [{"document_id": doc["document_id"], "graph_status": "failed",
                       "chunk_ids": list(reversed(doc["chunk_ids"]))}],
    }
    return sealed, snapshot


def test_exact_seal_and_snapshot_make_non_authorizing_plan(tmp_path, capsys):
    sealed, snapshot = _inputs()
    plan = make_plan(sealed, snapshot)
    assert plan["manifest_sha256"] == sealed["manifest_sha256"]
    assert plan["chunk_ids"] == sealed["manifest"]["documents"][0]["chunk_ids"]
    assert plan["request_caps"]["max_extraction_requests_if_one_token_retry"] == 12
    assert (plan["provider_calls"], plan["database_writes"], plan["live_run_authorized"]) == (0, 0, False)
    snapshot_file = tmp_path / "snapshot.json"
    snapshot_file.write_text(json.dumps(snapshot))
    assert main(["--sealed", str(SEALED), "--snapshot", str(snapshot_file)]) == 0
    assert json.loads(capsys.readouterr().out) == plan
    assert list(tmp_path.iterdir()) == [snapshot_file]


@pytest.mark.parametrize("change", [
    lambda s: s["endpoint"].update(uri="bolt://localhost:7687"),
    lambda s: s["endpoint"].update(uri="bolt://127.0.0.1:7687"),
    lambda s: s["endpoint"].update(verification_method="ssh_listener"),
    lambda s: s["endpoint"].update(observed_identity="other-target"),
    lambda s: s.pop("endpoint"),
    lambda s: s.update(owner="other"),
    lambda s: s["documents"][0].update(document_id="other"),
    lambda s: s["documents"][0]["chunk_ids"].pop(),
    lambda s: s["documents"][0]["chunk_ids"].append("foreign"),
    lambda s: s["documents"][0]["chunk_ids"].__setitem__(0, s["documents"][0]["chunk_ids"][1]),
    lambda s: s["documents"][0].update(graph_status="done"),
])
def test_refuses_unverified_or_drifted_snapshot(change):
    sealed, snapshot = _inputs()
    change(snapshot)
    with pytest.raises(ValueError):
        make_plan(sealed, snapshot)


def test_refuses_resealed_tampering():
    sealed, snapshot = _inputs()
    bad = copy.deepcopy(sealed)
    bad["manifest"]["work_if_exact_live_chunks_match"]["max_extraction_requests_if_one_token_retry"] = 13
    with pytest.raises(ValueError, match="digest"):
        make_plan(bad, snapshot)
    bad["manifest_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="digest"):
        make_plan(bad, snapshot)
