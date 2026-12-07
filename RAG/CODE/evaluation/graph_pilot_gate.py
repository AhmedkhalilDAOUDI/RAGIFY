"""Offline gate for the one-document historical graph pilot. No services are opened.

Snapshot JSON contract: ``endpoint`` contains ``uri``, ``verification_method``
(``independent_remote_identity``), ``expected_identity``, and ``observed_identity``;
``owner`` and ``label_prefix`` match the seal; ``documents`` is one row with
``document_id``, ``graph_status``, and every ``chunk_id`` from a read-only live
query. An SSH listener at localhost:7687 is not endpoint identity evidence.

This gate only checks a supplied claim; JSON cannot prove the database identity
or freshness. A future guarded executor must independently authenticate the
remote endpoint against an operator-approved immutable target identity, obtain
a fresh owner/label-scoped read-only snapshot in that same connection, compare
the document and all six chunks again, pin the seal and request caps, obtain
explicit live-write/provider authorization, and abort on any drift or exceeded
budget before a write or provider call. This module grants no such authority.
"""

import argparse
from hashlib import sha256
import ipaddress
import json
from pathlib import Path
from urllib.parse import urlsplit

from evaluation.graph_pilot_manifest import _canonical, MAX_CHUNKS, MAX_DOCUMENTS

SEALED_SHA256 = "73b902a4eb2a5b114f154dcdb32259eba067c1b433312fe39fa69a31a78f6ee4"


def make_plan(sealed: dict, snapshot: dict) -> dict:
    if not isinstance(sealed, dict) or set(sealed) != {"manifest", "manifest_sha256"}:
        raise ValueError("invalid sealed manifest envelope")
    manifest = sealed["manifest"]
    if (not isinstance(manifest, dict) or sealed["manifest_sha256"] != SEALED_SHA256
            or sha256(_canonical(manifest)).hexdigest() != SEALED_SHA256):
        raise ValueError("sealed manifest digest mismatch")
    docs = manifest.get("documents")
    if (manifest.get("schema") != "ragify-historical-retry-pilot-v1"
            or manifest.get("owner") != "eval-mhrag" or manifest.get("label_prefix") != "Eval"
            or manifest.get("live_verified") is not False or manifest.get("live_executor_present") is not False
            or not isinstance(docs, list) or len(docs) != 1 or len(docs) > MAX_DOCUMENTS):
        raise ValueError("invalid sealed pilot scope")
    doc = docs[0]
    ids = doc.get("chunk_ids") if isinstance(doc, dict) else None
    caps = manifest.get("work_if_exact_live_chunks_match")
    if (not isinstance(doc, dict) or doc.get("historical_status") != "failed"
            or not isinstance(ids, list) or len(ids) != 6
            or not all(isinstance(chunk_id, str) for chunk_id in ids)
            or len(set(ids)) != 6 or len(ids) > MAX_CHUNKS
            or not isinstance(caps, dict)
            or caps.get("local_chunks") != 6 or caps.get("first_extraction_requests") != 6
            or caps.get("max_extraction_requests_if_one_token_retry") != 12
            or caps.get("max_requested_completion_tokens_with_token_retry") != 73728
            or caps.get("embed_batch_size_assumed") != 32
            or caps.get("fallback_reembedding_batches_if_all_documents_missing") != 1
            or caps.get("generic_indexer_dimension_probe_if_used") != 1
            or caps.get("vendor_transport_retries_assumed") != 0):
        raise ValueError("invalid sealed pilot caps or chunk scope")
    if not isinstance(snapshot, dict):
        raise ValueError("invalid live snapshot")
    endpoint = snapshot.get("endpoint")
    if not isinstance(endpoint, dict):
        raise ValueError("missing verified endpoint evidence")
    uri = endpoint.get("uri")
    try:
        parsed = urlsplit(uri)
        host = parsed.hostname
    except (TypeError, ValueError):
        host = None
    try:
        local = host == "localhost" or ipaddress.ip_address(host).is_loopback
    except (TypeError, ValueError):
        local = False
    if (not host or local or parsed.scheme not in {"bolt+s", "neo4j+s"}
            or endpoint.get("verification_method") != "independent_remote_identity"
            or not isinstance(endpoint.get("expected_identity"), str)
            or not endpoint["expected_identity"]
            or endpoint.get("observed_identity") != endpoint["expected_identity"]):
        raise ValueError("unknown or unverified endpoint identity; localhost SSH listener is insufficient")
    if snapshot.get("owner") != manifest["owner"] or snapshot.get("label_prefix") != manifest["label_prefix"]:
        raise ValueError("live snapshot owner or label mismatch")
    rows = snapshot.get("documents")
    if (not isinstance(rows, list) or len(rows) != 1 or not isinstance(rows[0], dict)
            or rows[0].get("document_id") != doc["document_id"]
            or rows[0].get("graph_status") != "failed"
            or not isinstance(rows[0].get("chunk_ids"), list)
            or len(rows[0]["chunk_ids"]) != 6
            or not all(isinstance(chunk_id, str) for chunk_id in rows[0]["chunk_ids"])
            or set(rows[0]["chunk_ids"]) != set(ids)):
        raise ValueError("live snapshot does not match the exact document and six chunks")
    return {"kind": "graph_pilot_offline_plan", "manifest_sha256": SEALED_SHA256,
            "document_id": doc["document_id"], "chunk_ids": ids,
            "request_caps": caps, "endpoint_identity_claim": endpoint["observed_identity"],
            "provider_calls": 0, "database_writes": 0, "live_run_authorized": False}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sealed", required=True, type=Path)
    parser.add_argument("--snapshot", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        plan = make_plan(json.loads(args.sealed.read_text()), json.loads(args.snapshot.read_text()))
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(plan, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
