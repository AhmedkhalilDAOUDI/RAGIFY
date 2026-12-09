"""Judge an acceptance results file against cases.json.

python check_acceptance.py RESULTS.json [--cases cases.json] [--out report.json]
Exit 1 if any required check fails. Graph credit is reported, never a pass condition.
"""

import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PATHLIKE = re.compile(r"(/Users/|/home/|/app/|/tmp/|/var/|/private/|/opt/|/usr/|[A-Za-z]:\\|\.py\b)")
PRINTED = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")
ABSTAIN = re.compile(r"\s*insufficient[_ ]evidence\b", re.I)


def norm(text: str) -> str:
    return re.sub(r"[^0-9a-z]+", "", (text or "").casefold())


def has_fact(answer: str, fact: str) -> bool:
    """The fact as a whole token sequence: '23 days' is not found inside '123 days'."""
    tokens = re.findall(r"[0-9a-z]+", fact.casefold())
    pattern = r"(?<![0-9a-z])" + r"[^0-9a-z]*".join(map(re.escape, tokens)) + r"(?![0-9a-z])"
    return bool(re.search(pattern, (answer or "").casefold()))


def printed_chunks(body: dict) -> set[str]:
    """Chunk ids of the source numbers actually printed in the answer text."""
    by_number = {s["number"]: s["candidate"]["chunk_id"] for s in body.get("sources") or []}
    numbers = {int(n) for group in PRINTED.findall(body.get("answer") or "") for n in group.split(",")}
    return {by_number[n] for n in numbers if n in by_number}


def uploaded_documents(results: dict) -> dict:
    """doc_id -> filename, only for uploads that were freshly indexed with at least one chunk."""
    out = {}
    for u in results.get("uploads") or []:
        b = u.get("body") if isinstance(u.get("body"), dict) else {}
        if u.get("status_code") == 200 and b.get("doc_id") and not b.get("duplicate") and (b.get("chunks") or 0) > 0:
            out[b["doc_id"]] = u["filename"]
    return out


def cited_sources(body: dict) -> list[dict]:
    """Shown sources whose chunk the answer actually cites."""
    cited = set((body.get("citations") or {}).get("chunk_ids") or [])
    return [s for s in body.get("sources") or [] if s["candidate"]["chunk_id"] in cited]


def section_of(candidate: dict) -> str:
    value = candidate.get("section_path", candidate.get("section", ""))
    return " > ".join(value) if isinstance(value, list) else (value or "")


def check_answered(case: dict, run: dict, documents: dict) -> tuple[list[str], dict]:
    fails, info = [], {}
    body = run["body"]
    if run["status_code"] != 200:
        return [f"status {run['status_code']}"], info
    if body.get("insufficient_evidence"):
        fails.append("answer flagged insufficient_evidence")
    fails += [f"missing fact {fact!r}" for fact in case["expected_facts"] if not has_fact(body.get("answer"), fact)]
    citations = body.get("citations") or {}
    if citations.get("invalid_numbers"):
        fails.append(f"citation numbers outside the sources {citations['invalid_numbers']}")
    shown = {s["candidate"]["chunk_id"] for s in body.get("sources") or []}
    if not set(citations.get("chunk_ids") or []) <= shown:
        fails.append("a cited chunk is not among the shown sources")
    if printed_chunks(body) != set(citations.get("chunk_ids") or []):
        fails.append("printed citation numbers do not match the reported cited passages")
    cited = cited_sources(body)
    required_files = {req["filename"] for req in case["required_sources"]}
    stray = sorted({documents.get(s["candidate"]["doc_id"], "?") for s in cited} - required_files)
    if stray:
        fails.append(f"cites passages that cannot support this answer: {stray}")
    trace = body.get("trace") or {}
    complete = isinstance(trace.get("fused"), list) and isinstance(trace.get("graph"), list)
    fused = {row[0] for row in trace.get("fused") or []}
    graph = {row[0] for row in trace.get("graph") or []}
    for req in case["required_sources"]:
        hits = [s for s in cited if documents.get(s["candidate"]["doc_id"]) == req["filename"]
                and norm(req["passage"]) in norm(s["candidate"]["text"])]
        if not hits:
            fails.append(f"required source {req['filename']} not cited with its passage")
            continue
        label = re.compile(r"(?<![\d.])" + re.escape(req.get("section_label") or "") + r"(?![\d])")
        if req.get("section_label") and not any(label.search(section_of(s["candidate"])) for s in hits):
            fails.append(f"cited {req['filename']} source lacks clause label {req['section_label']!r}")
        if run["mode"] == "graphrag":
            # no credit without a complete trace: a missing fused list cannot show the passage was new
            info.setdefault("graph_added_evidence", {})[req["filename"]] = complete and any(
                s["candidate"]["chunk_id"] in graph and s["candidate"]["chunk_id"] not in fused for s in hits)
    return fails, info


def check_absent(run: dict) -> list[str]:
    if run["status_code"] != 200:
        return [f"status {run['status_code']} (expected an honest refusal, not an error)"]
    body = run["body"]
    fails = [] if body.get("insufficient_evidence") else ["not flagged as insufficient evidence"]
    answer = body.get("answer") or ""
    if not ABSTAIN.match(answer):
        fails.append("answer text is not an abstention")
    elif re.search(r"[$€£]|\d", answer):
        fails.append("abstention asserts a number or amount")
    if (body.get("citations") or {}).get("chunk_ids"):
        fails.append("refusal presents citations as support")
    return fails


def check_failure(run: dict) -> list[str]:
    fails = []
    if run["status_code"] not in (502, 503, 504):
        fails.append(f"/api/query returned {run['status_code']}, not a provider error (502/503/504)")
    events = run.get("stream_events")
    if events is None:
        fails.append("no stream recorded")
    else:
        kinds = [e[0] for e in events]
        if "error" not in kinds:
            fails.append("stream has no error event")
        if "final" in kinds:
            fails.append("stream delivered a final answer during a provider outage")
        if kinds and kinds[-1] != "error":
            fails.append("stream does not end with the error event")
        if any(re.search(r"auth|credential|sign", json.dumps(e[1] or "").casefold()) for e in events if e[0] == "error"):
            fails.append("error event describes an authentication problem, not a provider outage")
    return fails


def check_upload(spec: dict, uploads: list[dict]) -> list[str]:
    match = [u for u in uploads if u["filename"] == spec["filename"]]
    if not match:
        return ["upload not recorded"]
    u = match[0]
    detail = u["body"].get("detail") if isinstance(u["body"], dict) else None
    fails = [] if u["status_code"] == spec["expect_status"] else [f"status {u['status_code']}"]
    if not isinstance(detail, str) or not detail.strip():
        fails.append("no error detail")
    else:
        if "Traceback" in detail or PATHLIKE.search(detail):
            fails.append("detail leaks internals")
        if spec.get("detail_must_contain") and spec["detail_must_contain"].casefold() not in detail.casefold():
            fails.append(f"detail lacks {spec['detail_must_contain']!r}")
        if len(detail.split()) < 4:
            fails.append("detail is too short to explain the problem")
    return fails


def evaluate(results: dict, spec: dict) -> dict:
    rows = []
    documents = uploaded_documents(results)  # trust only fresh uploads, not the runner's document map
    keys = [(r["case_id"], r["mode"]) for r in results["runs"]]
    duplicated = {k for k in keys if keys.count(k) > 1}
    runs = {(r["case_id"], r["mode"]): r for r in results["runs"]}
    for case in spec["cases"]:
        for mode in case["modes"]:
            run = runs.get((case["id"], mode))
            info = {}
            if run is None:
                fails = ["not run"]
            elif case["kind"] == "absent":
                fails = check_absent(run)
            elif case["kind"] == "provider_failure":
                fails = check_failure(run)
            else:
                fails, info = check_answered(case, run, documents)
                missing = sorted({req["filename"] for req in case["required_sources"]} - set(documents.values()))
                if missing:
                    fails.append(f"required documents not freshly uploaded and indexed: {missing}")
            if (case["id"], mode) in duplicated:
                fails = fails + ["case recorded more than once"]
            if run is not None and (run.get("body") or {}).get("mode", mode) != mode:
                fails = fails + ["response mode differs from the recorded mode"]
            rows.append({"case": case["id"], "kind": case["kind"], "mode": mode, "pass": not fails, "fails": fails, **info})
    for spec_up in spec.get("uploads", []):
        fails = check_upload(spec_up, results.get("uploads") or [])
        rows.append({"case": f"upload:{spec_up['filename']}", "kind": "upload", "mode": "-", "pass": not fails, "fails": fails})
    for u in results.get("uploads") or []:
        if u["filename"] not in {s["filename"] for s in spec.get("uploads", [])} and u["status_code"] != 200:
            rows.append({"case": f"upload:{u['filename']}", "kind": "upload", "mode": "-", "pass": False,
                         "fails": [f"corpus file rejected with {u['status_code']}"]})
    return {"candidate": results.get("candidate"), "environment": results.get("environment"), "model": results.get("model"),
            "passed": sum(r["pass"] for r in rows), "total": len(rows), "rows": rows}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("--cases", type=Path, default=HERE / "cases.json")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    report = evaluate(json.loads(a.results.read_text()), json.loads(a.cases.read_text()))
    print(f"candidate {report['candidate']}  environment {report['environment']}")
    for r in report["rows"]:
        extra = f"  graph_added={r['graph_added_evidence']}" if "graph_added_evidence" in r else ""
        print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['case']:<20} {r['mode']:<14} {'; '.join(r['fails'])}{extra}")
    print(f"{report['passed']}/{report['total']} checks passed")
    if a.out:
        a.out.write_text(json.dumps(report, indent=1))
    return 0 if report["passed"] == report["total"] else 1


if __name__ == "__main__":
    sys.exit(main())
