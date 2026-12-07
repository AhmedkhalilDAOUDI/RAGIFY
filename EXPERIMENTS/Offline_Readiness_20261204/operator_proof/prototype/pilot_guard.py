"""OFFLINE PROTOTYPE, NOT A LIVE EXECUTOR. Guard for the sealed one-document graph pilot.

What it adds around the real gate (evaluation.graph_pilot_gate.make_plan):
- gate first: the seal and snapshot are validated before the ledger is touched or any
  callback/transport can run;
- one ledger per canonical (target identity, host, owner, label prefix, seal), shared by
  every output directory, held under an exclusive lock for the guard's lifetime;
- a durable reservation (append + fsync) before every physical HTTP attempt, retries
  included, counted against the seal caps for attempts and requested tokens;
- fail closed on restart: a reservation without a settlement, or a torn last line, means
  spend is unknown. The guard refuses to open; it never refunds or retries by itself.

It does not verify a real endpoint, open Neo4j, or call a provider. The snapshot is still
a JSON claim. Use only with fake transports in tests.
"""

from contextlib import contextmanager
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

import httpx

from evaluation.graph_pilot_gate import make_plan


class AmbiguousSpend(RuntimeError):
    pass


class BudgetExceeded(RuntimeError):
    pass


def caps_from_plan(plan: dict) -> dict:
    c = plan["request_caps"]
    return {"chat": {"attempts": c["max_extraction_requests_if_one_token_retry"],
                     "tokens": c["max_requested_completion_tokens_with_token_retry"]},
            # shortcut: embeddings capped at fallback batch + dimension probe, no token cap; refine with the executor.
            "embeddings": {"attempts": c["fallback_reembedding_batches_if_all_documents_missing"]
                           + c["generic_indexer_dimension_probe_if_used"], "tokens": None}}


def canonical_key(plan: dict, snapshot: dict) -> str:
    u = urlsplit(snapshot["endpoint"]["uri"])
    target = {"scheme": u.scheme, "host": (u.hostname or "").lower(), "port": u.port or 7687,
              "identity": plan["endpoint_identity_claim"], "owner": snapshot["owner"],
              "label_prefix": snapshot["label_prefix"], "seal": plan["manifest_sha256"]}
    return sha256(json.dumps(target, sort_keys=True).encode()).hexdigest()


class Guard:
    def __init__(self, ledger: Path, lock_fd: int, caps: dict, out_dir: str):
        self.ledger, self._lock_fd, self.caps, self.out_dir = ledger, lock_fd, caps, out_dir
        self.used = {k: {"attempts": 0, "tokens": 0} for k in caps}
        self._next = 0
        for rec in self._records():
            if rec["op"] == "reserve":
                self.used[rec["kind"]]["attempts"] += 1
                self.used[rec["kind"]]["tokens"] += rec["tokens"]
                self._next = max(self._next, rec["n"] + 1)

    def _records(self) -> list[dict]:
        if not self.ledger.exists():
            return []
        raw = self.ledger.read_bytes()
        if raw and not raw.endswith(b"\n"):
            raise AmbiguousSpend("ledger ends in a torn record; inspect manually, nothing refunded")
        records = [json.loads(line) for line in raw.splitlines()]
        settled = {r["n"] for r in records if r["op"] == "settle"}
        pending = [r["n"] for r in records if r["op"] == "reserve" and r["n"] not in settled]
        if pending:
            raise AmbiguousSpend(f"reservation(s) {pending} never settled; spend unknown, refusing to continue")
        return records

    def _append(self, rec: dict) -> None:
        fd = os.open(self.ledger, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            os.write(fd, (json.dumps(rec, sort_keys=True) + "\n").encode())
            os.fsync(fd)
        finally:
            os.close(fd)

    def reserve(self, kind: str, tokens: int) -> int:
        cap, used = self.caps[kind], self.used[kind]
        if used["attempts"] + 1 > cap["attempts"]:
            raise BudgetExceeded(f"{kind} attempt cap {cap['attempts']} reached")
        if cap["tokens"] is not None and used["tokens"] + tokens > cap["tokens"]:
            raise BudgetExceeded(f"{kind} requested-token cap {cap['tokens']} would be exceeded")
        n, self._next = self._next, self._next + 1
        self._append({"op": "reserve", "n": n, "kind": kind, "tokens": tokens, "out_dir": self.out_dir})
        used["attempts"] += 1
        used["tokens"] += tokens
        return n

    def settle(self, n: int, outcome: str) -> None:
        self._append({"op": "settle", "n": n, "outcome": outcome})


@contextmanager
def open_guard(sealed: dict, snapshot: dict, ledger_dir: Path, out_dir: str):
    plan = make_plan(sealed, snapshot)  # gate first: raises before any file or callback is touched
    key = canonical_key(plan, snapshot)
    ledger_dir.mkdir(parents=True, exist_ok=True)
    lock_fd = os.open(ledger_dir / f"{key}.lock", os.O_RDWR | os.O_CREAT, 0o600)
    try:
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("this target/owner/seal is already in use by another run") from None
        yield Guard(ledger_dir / f"{key}.jsonl", lock_fd, caps_from_plan(plan), out_dir)
    finally:
        os.close(lock_fd)


class GuardedTransport(httpx.BaseTransport):
    """Wraps the transport under a real NimClient so every physical attempt is reserved first."""

    def __init__(self, guard: Guard, inner: httpx.BaseTransport):
        self.guard, self.inner = guard, inner

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path
        kind = "chat" if path.endswith("/chat/completions") else "embeddings" if path.endswith("/embeddings") else None
        if kind is None:
            raise BudgetExceeded(f"unbudgeted endpoint {path}")
        tokens = int(json.loads(request.content or b"{}").get("max_tokens") or 0)
        n = self.guard.reserve(kind, tokens)
        response = self.inner.handle_request(request)  # a crash here leaves the reservation pending
        self.guard.settle(n, str(response.status_code))
        return response
