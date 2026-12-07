"""Retrieve original fictional QMS excerpts using repository BM25, with sockets blocked."""
import hashlib
import json
from pathlib import Path
import socket
import sys


def blocked(*args, **kwargs):
    raise RuntimeError("network disabled in offline QMS demo")


socket.socket.connect = socket.socket.connect_ex = blocked
socket.create_connection = socket.getaddrinfo = blocked
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "RAG" / "CODE"))

from ingestion.pipeline import ingest
from preprocessing.strategies import chunk_document
from retrieval.bm25 import BM25Index
from retrieval.indexing import IndexingSettings


def main():
    settings = IndexingSettings()
    index = BM25Index()
    passages = {}
    documents = {}
    for p in sorted((HERE / "docs").glob("*.md")):
        data = p.read_bytes()
        documents[p.name] = hashlib.sha256(data).hexdigest()
        parsed = ingest(data, p.name)
        for chunk in chunk_document(parsed, settings.strategy, settings.chunk_size, settings.chunk_overlap):
            assert chunk.chunk_id not in passages
            passages[chunk.chunk_id] = (p.name, chunk.text)
            index.add_document(chunk.chunk_id, chunk.text)
    assert documents
    cases = json.loads((HERE / "questions.json").read_text())
    assert len({q["id"] for q in cases}) == len(cases)
    outcomes = []
    for case in cases:
        evidence = set(case["evidence"])
        assert evidence <= documents.keys()
        hits = index.search(case["query"], 3)
        refs = [{"source": passages[h.id][0], "excerpt": passages[h.id][1]} for h in hits]
        retrieved = {r["source"] for r in refs}
        print(f"{case['id']} — {case['query']}")
        for r in refs:
            print(f"  [{r['source']}] {r['excerpt'].strip()}")
        if not hits:
            print("  No lexical match in this fictional corpus; no answer offered.")
        outcomes.append({
            "id": case["id"], "relevant": sorted(evidence), "retrieved": [r["source"] for r in refs],
            "all_evidence_at_3": evidence <= retrieved if evidence else None,
            "no_lexical_match": not hits,
        })
    print(json.dumps({
        "scenario": "Fictional Alder Lantern Works; not the frozen thesis benchmark",
        "documents": documents, "chunks": len(passages), "questions": outcomes,
        "answerable_all_evidence": sum(r["all_evidence_at_3"] is True for r in outcomes),
        "answerable_count": sum(bool(r["relevant"]) for r in outcomes),
        "unanswerable_no_match": sum(not r["relevant"] and r["no_lexical_match"] for r in outcomes),
        "unanswerable_count": sum(not r["relevant"] for r in outcomes),
        "uses_live_services": False,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
