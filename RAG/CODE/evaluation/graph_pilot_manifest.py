"""Emit an exact, content-addressed historical retry manifest; never runs the pilot."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path

from evaluation.graph_retry_plan import make_plan
from evaluation.multihop_rag import FILES, article_filename, article_markdown, doc_id, load
from ingestion.pipeline import ingest
from preprocessing.strategies import chunk_document
from retrieval.indexing import IndexingSettings

MAX_DOCUMENTS = 3
MAX_CHUNKS = 24
MAX_FIRST_COMPLETION = 4096
EMBED_BATCH_SIZE = 32


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def make_manifest(doc_map, log, articles, limit):
    if type(limit) is not int or not 1 <= limit <= MAX_DOCUMENTS:
        raise ValueError("choose 1 to 3 pilot documents")
    plan = make_plan(doc_map, log, limit)
    if plan["torn_tail_rows_ignored"]:
        raise ValueError("repair the torn historical checkpoint before sealing a pilot")
    lookup = {doc_id(a): a for a in articles}
    if len(lookup) != len(articles) or {k: a.url for k, a in lookup.items()} != doc_map:
        raise ValueError("historical document map does not match the verified frozen corpus")
    eligible = plan["candidates"]
    if len(eligible) != limit or any(row["latest"] != "failed" for row in eligible):
        raise ValueError("requested pilot must consist of exact historical failed IDs")
    entries = []
    settings = IndexingSettings()
    for row in eligible:
        article = lookup[row["doc_id"]]
        filename = article_filename(article)
        parsed = ingest(article_markdown(article), filename)
        chunks = chunk_document(parsed, settings.strategy, settings.chunk_size, settings.chunk_overlap)
        if not chunks:
            raise ValueError("selected document has no extractable chunks")
        entries.append({"document_id": parsed.doc_id, "filename": filename,
                        "chunk_ids": [c.chunk_id for c in chunks], "historical_status": row["latest"]})
    count = sum(len(e["chunk_ids"]) for e in entries)
    if count > MAX_CHUNKS:
        raise ValueError("historical pilot exceeds 24 local chunks; select a smaller reviewed pilot")
    payload = {
        "schema": "ragify-historical-retry-pilot-v1",
        "historical_checkpoint_sha256": plan["checkpoint_sha256"], "dataset_sha256": FILES,
        "owner": "eval-mhrag", "label_prefix": "Eval", "local_chunking": asdict(settings),
        "documents": entries,
        "work_if_exact_live_chunks_match": {
            "local_chunks": count, "first_extraction_requests": count,
            "max_extraction_requests_if_one_token_retry": 2 * count,
            "max_requested_completion_tokens_with_token_retry": 3 * MAX_FIRST_COMPLETION * count,
            "embed_batch_size_assumed": EMBED_BATCH_SIZE,
            "fallback_reembedding_batches_if_all_documents_missing": sum(
                (len(e["chunk_ids"]) + EMBED_BATCH_SIZE - 1) // EMBED_BATCH_SIZE for e in entries),
            "generic_indexer_dimension_probe_if_used": 1,
            "vendor_transport_retries_assumed": 0,
        },
        "live_verified": False, "live_executor_present": False,
    }
    return {"manifest": payload, "manifest_sha256": sha256(_canonical(payload)).hexdigest()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", required=True, type=Path)
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--limit", required=True, type=int)
    parser.add_argument("--verify", type=Path, help="verify a previously sealed file against current inputs")
    parser.add_argument("--expected-sha256", help="separately recorded approved digest, required with --verify")
    args = parser.parse_args(argv)
    if bool(args.verify) != bool(args.expected_sha256):
        parser.error("--verify and --expected-sha256 must be supplied together")
    if not 1 <= args.limit <= MAX_DOCUMENTS:
        parser.error("choose 1 to 3 pilot documents")
    try:
        articles, _ = load(args.data)
        result = make_manifest(json.loads((args.index / "doc_map.json").read_text()),
                               (args.index / "index_log.jsonl").read_bytes(), articles, args.limit)
        if args.verify:
            if (result["manifest_sha256"] != args.expected_sha256
                    or json.loads(args.verify.read_text()) != result):
                raise ValueError("sealed pilot does not match the expected digest and current inputs")
            print(f"verified {result['manifest_sha256']}; no live operation")
        else:
            print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
