# Synthetic RAG / GraphRAG comparison

`fixture.json`, `RUBRIC.md`, `FREEZE.json`, and `RUN_LOCK.json` were sealed before any comparison query. The 24 documents and 12 cases are fictional. This is an isolated configuration: product parsing, indexing, Neo4j graph extraction, graph expansion, retrieval pipeline, and grounded generation, with the same deterministic non-neural embedding/reranker in both arms. It is not a production NIM parity test.

Run the offline checks from `/private/tmp/ragify-rag-graph-compare`:

```sh
/private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python -m pytest -q RAG/CODE/tests/test_pipeline.py RAG/CODE/tests/test_graph_extraction.py RAG/CODE/tests/test_graph_store_integration.py EXPERIMENTS/synthetic_multihop_v1/test_compare.py
/private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python EXPERIMENTS/synthetic_multihop_v1/compare.py check
```

The product store hard-codes the Neo4j database `neo4j`, so a label prefix in an existing server is insufficient isolation. In an approved local shell with Docker access, check that the repo-pinned image is already present, then start only a **new** disposable container:

```sh
docker image inspect neo4j:2026.10.2 --format '{{.Id}}'
test -n "$RAGIFY_COMPARE_NEO4J_PASSWORD"
export NEO4J_AUTH="neo4j/${RAGIFY_COMPARE_NEO4J_PASSWORD}"
docker run --pull=never --rm -d --name ragify-graph-compare-v1 --label ragify.compare=synthetic-multihop-v1 -p 127.0.0.1:17687:7687 --memory=1200m -e NEO4J_AUTH neo4j:2026.10.2
```

Do not reuse `ragify-neo4j` or point this harness to an existing index. The runner verifies the container label, loopback port, an empty database, the pinned restricted SSH tunnel, and the exact Qwen model digest before indexing or inference. Wait for the independent ISO grading job to finish before using the shared RTX model. With the approved tunnel still listening and only the synthetic corpus in use:

```sh
RAGIFY_COMPARE_CONTAINER=ragify-graph-compare-v1 RAGIFY_COMPARE_NEO4J_URI=bolt://127.0.0.1:17687 /private/tmp/p18-uv-cache/archive-v0/f42JUN-ig_2s0rq33dT7H/bin/python EXPERIMENTS/synthetic_multihop_v1/compare.py run
```

The password remains in the `RAGIFY_COMPARE_NEO4J_PASSWORD` environment variable. The runner writes checkpoints and an aggregate under `results/`. A real graph comparison requires persisted attributed edges, a graph trace, and selected graph-scored evidence. The aggregate reports mechanical answer candidates; review full factual support and citations under `RUBRIC.md` before calling any answer correct. Existing product graph integration tests skip without a configured Neo4j server.
