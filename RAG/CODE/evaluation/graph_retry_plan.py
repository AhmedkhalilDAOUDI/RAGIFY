"""Read-only graph checkpoint inspection. Never starts Neo4j or calls an inference provider."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


def make_plan(doc_map: dict[str, str], log: bytes, limit: int = 25) -> dict:
    """Use the latest complete row per expected URL. A torn final line may be ignored."""
    if not 1 <= limit <= 609:
        raise ValueError("limit must be between 1 and 609")
    if len(set(doc_map.values())) != len(doc_map):
        raise ValueError("document map has duplicate URLs")
    expected = {url: doc_id for doc_id, url in doc_map.items()}
    rows = log.splitlines()
    latest, counts, ignored = {}, Counter(), 0
    for i, row in enumerate(rows):
        if not row.strip():
            continue
        try:
            rec = json.loads(row)
        except (ValueError, UnicodeError) as e:
            if i == len(rows) - 1 and not log.endswith(b"\n"):
                ignored += 1
                continue
            raise ValueError(f"invalid JSON on checkpoint row {i+1}") from e
        if not isinstance(rec, dict) or "url" not in rec:
            raise ValueError(f"missing URL on checkpoint row {i+1}")
        url = rec["url"]
        if url not in expected:
            counts["other_url"] += 1
            continue
        if rec.get("doc_id") != expected[url]:
            raise ValueError(f"checkpoint document ID mismatch on row {i+1}")
        latest[url] = rec
        counts["recorded_attempts"] += 1
    candidates = []
    for url, doc_id in sorted(expected.items()):
        row = latest.get(url)
        if row is None:
            status = "unseen"
        elif row.get("error"):
            status = "technical_error"
        else:
            status = row.get("graph_status")
        if status == "done":
            counts["historical_done_needs_live_revalidation"] += 1
            continue
        if status not in {"unseen", "technical_error", "failed", "pending", "running"}:
            status = "unknown"
        counts[status] += 1
        candidates.append({"doc_id": doc_id, "url": url, "latest": status})
    return {"kind": "historical_dry_run", "live_verified": False,
            "checkpoint_sha256": sha256(log).hexdigest(), "documents": len(expected),
            "counts": dict(sorted(counts.items())), "candidate_count": len(candidates),
            "batch_limit": limit, "candidates": candidates[:limit],
            "torn_tail_rows_ignored": ignored,
            "note": "Historical done statuses are not proof of live coverage. Revalidate them against corrected state before evaluating."}


def verify_pilot(plan: dict, doc_map: dict[str, str], data: Path) -> dict:
    """Check the historical candidates against the frozen corpus without opening a service."""
    from evaluation.multihop_rag import doc_id, load

    articles, _ = load(data)  # Checks both frozen dataset hashes before reading.
    actual = {doc_id(article): article.url for article in articles}
    if len(actual) != len(articles) or doc_map != actual:
        raise ValueError("historic document map does not match the verified frozen corpus")
    return {
        **plan,
        "kind": "historical_pilot_preflight",
        "corpus_checksum_verified": True,
        "pilot_document_count": len(plan["candidates"]),
        "vendor_calls": 0,
        "database_writes": 0,
        "live_run_authorized": False,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--index", type=Path, required=True, help="folder containing doc_map.json and index_log.jsonl")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--pilot-data", type=Path, help="preflight a bounded pilot against the frozen dataset; no writes")
    ap.add_argument("--summary-only", action="store_true", help="omit document identities from output")
    a = ap.parse_args(argv)
    if a.pilot_data is not None and a.limit > 5:
        ap.error("pilot preflight requires an explicit --limit of 1 to 5")
    try:
        docs = json.loads((a.index / "doc_map.json").read_text())
        plan = make_plan(docs, (a.index / "index_log.jsonl").read_bytes(), a.limit)
        if a.pilot_data is not None:
            plan = verify_pilot(plan, docs, a.pilot_data)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    if a.summary_only:
        plan.pop("candidates")
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
