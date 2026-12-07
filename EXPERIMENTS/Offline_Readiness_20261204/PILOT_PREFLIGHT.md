# Three-document graph retry preflight — 2026-12-04

Safe and reproducible from `RAG/CODE`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m evaluation.graph_retry_plan \
  --index ../../EXPERIMENTS/results/index_mhrag \
  --pilot-data ../../EXPERIMENTS/data/multihop-rag \
  --limit 3 --summary-only
```

This checks both frozen input checksums and rederives the exact content-based document IDs for every historical map entry. It refuses pilot sizes outside 1–5, omits identifiers in summary mode, touches no endpoint, and writes nothing. The executed drill found 609 mapped corpus documents, 1,166 logged attempts, 358 historically marked done pending revalidation and 251 failed; it validated the first 3 of the latter. No truncated rows. These are not Neo4j counts or a benchmark result.

A process named SSH listens on the configured local Bolt port, but no trusted project record matched its actual forwarding destination to the evaluation database. No database connection was attempted. Before live work: verify endpoint identity, run a read-only aggregate scoped to the evaluation owner, authorize a small write/call budget, and record the exact candidate IDs plus their expected provider work in an immutable new pilot checkpoint. The generic indexer's `--limit 3` selects the first three **corpus** documents, not these historical retry candidates; do not substitute it for a targeted pilot. Continue only if the corrected graph status and failure handling pass that pilot. Time and provider cost are not measured or guaranteed by this preflight.

Full offline Python regression after adding the preflight: 152 passed, 13 skipped; no provider or Neo4j tests were run.
