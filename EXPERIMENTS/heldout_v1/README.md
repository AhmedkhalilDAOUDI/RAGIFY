# Sealed held-out synthetic comparison

Status: **prepared, not run**. The fictional 80-document / 48-question fixture and final rubric are frozen outside this candidate directory. No held-out retrieval or model output has been inspected. The candidate patch changes only shared generation citation handling, the shared grounded prompt, and their development-only tests; both `hybrid_rerank` and `graphrag` use exactly this same candidate.

The copied product path performs Markdown ingestion, chunking, deterministic local embedding/reranking, Neo4j graph extraction and expansion, and grounded generation. This adapter is not production NVIDIA embedding/reranking parity. The runner uses only a labelled empty disposable Neo4j server and the pinned restricted loopback RTX Qwen endpoint. It fails closed if either identity differs. It records selected and actually shown sources separately, graph trace and selected graph evidence, response shapes, citation IDs, retries, errors, and per-stage and total latency. It does not automatically score factual correctness or attribution.

Offline checks from `/private/tmp/ragify-graph-citation-candidate`:

```sh
/private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python EXPERIMENTS/heldout_v1/run.py check
/private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python -m pytest -q RAG/CODE/tests EXPERIMENTS/heldout_v1/test_run.py
```

When the independent RTX job is idle, use an approved local shell. Verify the repo-pinned Neo4j image is already present; do not pull it or reuse the existing application container. Supply a new disposable password only via `RAGIFY_COMPARE_NEO4J_PASSWORD` in that shell:

```sh
docker image inspect neo4j:2026.10.2 --format '{{.Id}}'
test -n "$RAGIFY_COMPARE_NEO4J_PASSWORD"
export NEO4J_AUTH="neo4j/${RAGIFY_COMPARE_NEO4J_PASSWORD}"
docker run --pull=never --rm -d --name ragify-graph-heldout-v1 --label ragify.compare=synthetic-multihop-heldout-v1 -p 127.0.0.1:17688:7687 --memory=1200m -e NEO4J_AUTH neo4j:2026.10.2
RAGIFY_COMPARE_CONTAINER=ragify-graph-heldout-v1 RAGIFY_COMPARE_NEO4J_URI=bolt://127.0.0.1:17688 /private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python EXPERIMENTS/heldout_v1/run.py run
```

The run is one sequential job. A partial run has case checkpoints but no quality aggregate; do not combine checkpoints from a rebuilt graph with an earlier run. Keep the fixture, outputs and model-visible excerpts local. After 96/96 records and `aggregate.json` exist, run `build_blind_review.py`, give an arm-blinded reviewer `review_v1/rows.private.json` and the frozen rubric, and enter all 96 judgments in `labels.private.json` using the generated template plus reviewer identity and sealed hashes. Then run `tally_review.py`. The tally rejects missing rows and never awards correctness from citation presence alone. The citation fix enforces bound alias syntax and one bounded correction request; semantic support and full attribution still require review.
