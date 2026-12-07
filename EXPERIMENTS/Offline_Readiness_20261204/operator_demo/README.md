# Offline operator demo: sealed one-document pilot gate

`run_demo.py` passes the hand-written `FAKE_attested_snapshot.json` to the existing gate (`RAG/CODE/evaluation/graph_pilot_gate.py`, uncommitted) together with `../GRAPH_PILOT_ONE_SEALED.json`. It prints the work a future guarded executor would be allowed to attempt and checks that the gate refuses a localhost SSH listener and a drifted chunk list. Sockets are disabled during the run and nothing is written.

The snapshot is fake. Its host is in the reserved `.invalid` domain and its identity is a placeholder. An accepted result shows only that the gate logic works on a matching claim. It says nothing about the real evaluation database, which has not been queried. No live executor exists, and the plan carries `live_run_authorized: false`.

From `RAG/CODE`:

    python3 ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/run_demo.py

Test (offline):

    UV_OFFLINE=1 bash scripts/test.sh -q -p no:cacheprovider ../../EXPERIMENTS/Offline_Readiness_20261204/operator_demo/test_run_demo.py
