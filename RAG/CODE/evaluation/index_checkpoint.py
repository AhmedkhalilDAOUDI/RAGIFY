"""Pin an index output directory before opening Neo4j or an inference client."""

from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path

import fcntl


def _write_exclusive(path: Path, payload: dict) -> None:
    with path.open("x", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())


def file_set_digest(root: Path, relatives: list[str]) -> str:
    """Digest only the explicit source paths, never credential or run folders."""
    h = sha256()
    for relative in sorted(relatives):
        h.update(relative.encode() + b"\0")
        h.update(sha256((root / relative).read_bytes()).digest())
    return h.hexdigest()


@contextmanager
def pin_index_checkpoint(out: Path, contract: dict, doc_map: dict[str, str], started: str):
    """Acquire an exclusive process lock and reject mismatched or legacy checkpoints."""
    out.mkdir(parents=True, exist_ok=True)
    with (out / ".index.lock").open("a") as lock:
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ValueError("this output directory is already being indexed") from exc
        config_file, map_file, log_file = (out / p for p in ("index_config.json", "doc_map.json", "index_log.jsonl"))
        contract = json.loads(json.dumps(contract))
        if config_file.exists() or map_file.exists() or log_file.exists():
            if not config_file.is_file() or not map_file.is_file():
                raise ValueError("incomplete checkpoint metadata; preserve the original and use a new output directory")
            old = json.loads(config_file.read_text())
            if "contract" not in old:
                raise ValueError("legacy checkpoint has no pinned contract; preserve it and use a new output directory")
            old_contract = old["contract"]
            if old_contract != contract:
                keys = set(old_contract) | set(contract)
                changed = sorted(k for k in keys if old_contract.get(k) != contract.get(k))
                raise ValueError(f"index configuration changed ({', '.join(changed)}); use a new output directory")
            if json.loads(map_file.read_text()) != doc_map:
                raise ValueError("checkpoint document map changed; use a new output directory")
            if log_file.is_file() and log_file.stat().st_size:
                with log_file.open("rb") as log:
                    log.seek(-1, os.SEEK_END)
                    if log.read(1) != b"\n":
                        raise ValueError("checkpoint log ends in a partial record; preserve it and inspect before rerunning")
        else:
            _write_exclusive(config_file, {"started": started, "contract": contract})
            _write_exclusive(map_file, doc_map)
        yield log_file
