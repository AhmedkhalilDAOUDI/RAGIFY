"""Release-readiness checks against any running RAGIFY (local or hosted), over HTTP only.

python release_check.py --base URL --phase before  --state state.json --out before.json
(restart the service)
python release_check.py --base URL --phase after   --state state.json --out after.json

Two accounts are needed. Credentials come from the environment and are never written:
  RC_USER_A, RC_PASS_A, RC_USER_B, RC_PASS_B
With --register the script creates them (only works where registration is enabled).
The state file holds document ids and filenames, never credentials or tokens.
Covers checklist items 3 (auth, logout, unauthenticated and cross-user blocks), 4 at the API level (two documents,
cited multi-document answer), 5 (abstention; the provider-failure half needs a fault the host cannot be made to
produce safely, so it is covered by the local acceptance suite) and 6 (persistence after restart).
"""

import argparse
import json
import os
from pathlib import Path
import sys

import httpx

HERE = Path(__file__).resolve().parent
DOCS = {
    "harbor.md": "# Harbor Finch survey\n\nThe Harbor Finch survey is led by Odile Marsh.\nIt counts seabird nests on the east jetty.\n",
    "marsh.md": "# Contractor card: Odile Marsh\n\nOdile Marsh is registered under contractor code ZR-5803.\nShe is based in Pellow Quay.\n",
}
MULTI = "What contractor code is the leader of the Harbor Finch survey registered under?"
FACT = "ZR-5803"
ABSENT = "What is the annual budget of the Harbor Finch survey?"


class Checks:
    def __init__(self):
        self.rows = []

    def add(self, item, name, ok, detail=""):
        self.rows.append({"item": item, "check": name, "pass": bool(ok), "detail": detail})
        print(f"{'PASS' if ok else 'FAIL'}  [{item}] {name}  {detail}", flush=True)


def login(http, user, pw):
    r = http.post("/api/auth/login", json={"username": user, "password": pw})
    r.raise_for_status()
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def ask(http, auth, question, mode):
    r = http.post("/api/query", headers=auth, json={"question": question, "mode": mode, "research": True})
    return r.status_code, (r.json() if r.headers.get("content-type", "").startswith("application/json") else {})


def cited_files(body, files):
    cited = set((body.get("citations") or {}).get("chunk_ids") or [])
    return {files.get(s["candidate"]["doc_id"]) for s in body.get("sources") or [] if s["candidate"]["chunk_id"] in cited}


def answered_with_both(c, item, label, status, body, files):
    both = {"harbor.md", "marsh.md"} <= cited_files(body, files)
    c.add(item, f"{label}: 200, fact present, cites both documents",
          status == 200 and FACT.casefold() in (body.get("answer") or "").casefold() and both
          and not body.get("insufficient_evidence"), f"status {status}; answer {(body.get('answer') or '')[:90]!r}")


def before(http, args, c):
    ua, pa, ub, pb = (os.environ[k] for k in ("RC_USER_A", "RC_PASS_A", "RC_USER_B", "RC_PASS_B"))
    if args.register:
        for u, p in ((ua, pa), (ub, pb)):
            http.post("/api/auth/register", json={"username": u, "password": p})
    for method, path in (("get", "/api/documents"), ("post", "/api/query"), ("get", "/api/graph"),
                         ("get", "/api/auth/me"), ("delete", "/api/documents/x")):
        r = getattr(http, method)(path, **({"json": {"question": "x"}} if method == "post" else {}))
        c.add(3, f"unauthenticated {method.upper()} {path} is refused", r.status_code == 401, f"status {r.status_code}")
    r = http.post("/api/auth/login", json={"username": ua, "password": pa + "x"})
    c.add(3, "wrong password is refused", r.status_code == 401, f"status {r.status_code}")

    a = login(http, ua, pa)
    c.add(3, "sign-in works (/api/auth/me)", http.get("/api/auth/me", headers=a).json().get("username") == ua)
    files = {}
    for name, text in DOCS.items():
        r = http.post("/api/documents", headers=a, files={"file": (name, text.encode())})
        c.add(4, f"upload {name}", r.status_code == 200, f"status {r.status_code}")
        if r.status_code == 200:
            files[r.json()["doc_id"]] = name
    listed = {d["doc_id"] for d in http.get("/api/documents", headers=a).json()}
    c.add(4, "both documents listed for their owner", set(files) <= listed)
    for mode in ("hybrid_rerank", "graphrag"):
        answered_with_both(c, 4, f"user A {mode} two-document question", *ask(http, a, MULTI, mode), files)
    status, body = ask(http, a, ABSENT, "graphrag")
    c.add(5, "absent fact: abstains with no citations", status == 200 and body.get("insufficient_evidence") is True
          and not (body.get("citations") or {}).get("chunk_ids"), f"status {status}; answer {(body.get('answer') or '')[:90]!r}")

    b = login(http, ub, pb)
    b_docs = {d["doc_id"] for d in http.get("/api/documents", headers=b).json()}
    c.add("tenant", "user B does not see user A's documents", not (b_docs & set(files)))
    status, body = ask(http, b, MULTI, "graphrag")
    leaked = {s["candidate"]["doc_id"] for s in body.get("sources") or []} & set(files)
    c.add("tenant", "user B's query gets none of user A's passages", status == 200 and not leaked,
          f"status {status}; leaked {len(leaked)}")
    graph = http.get("/api/graph", headers=b).json()
    c.add("tenant", "user B's graph has none of user A's entities", "odile marsh" not in json.dumps(graph).casefold())
    some = next(iter(files), "missing")
    r = http.delete(f"/api/documents/{some}", headers=b)
    c.add("tenant", "user B cannot delete user A's document", r.status_code == 404, f"status {r.status_code}")
    c.add("tenant", "user A's document survives B's delete attempt",
          some in {d["doc_id"] for d in http.get("/api/documents", headers=a).json()})

    r = http.post("/api/auth/logout", headers=a)
    c.add(3, "logout succeeds", r.status_code == 200, f"status {r.status_code}")
    r = http.get("/api/auth/me", headers=a)
    c.add(3, "old token refused after logout", r.status_code == 401, f"status {r.status_code}")
    args.state.write_text(json.dumps({"base": args.base, "documents": files}, indent=1))


def after(http, args, c):
    state = json.loads(args.state.read_text())
    files = state["documents"]
    a = login(http, os.environ["RC_USER_A"], os.environ["RC_PASS_A"])
    listed = {d["doc_id"] for d in http.get("/api/documents", headers=a).json()}
    c.add(6, "after restart: sign-in still works and documents are still listed", set(files) <= listed)
    answered_with_both(c, 6, "after restart: graphrag two-document question", *ask(http, a, MULTI, "graphrag"), files)
    http.post("/api/auth/logout", headers=a)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--phase", choices=("before", "after"), required=True)
    ap.add_argument("--state", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--register", action="store_true")
    args = ap.parse_args()
    c = Checks()
    with httpx.Client(base_url=args.base.rstrip("/"), timeout=900) as http:
        (before if args.phase == "before" else after)(http, args, c)
    args.out.write_text(json.dumps({"base": args.base, "phase": args.phase, "rows": c.rows}, indent=1))
    print(f"{sum(r['pass'] for r in c.rows)}/{len(c.rows)} passed")
    return 0 if all(r["pass"] for r in c.rows) else 1


if __name__ == "__main__":
    sys.exit(main())
