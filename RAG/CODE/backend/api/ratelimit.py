"""Per-owner request budget."""

import math
from threading import Lock
import time


class TokenBucket:
    # shortcut: process-local state resets on restart and is not shared across workers; use a shared store for multi-worker deployment.
    def __init__(self, capacity: int, per_minute: float):
        self.capacity = capacity
        self.refill_per_second = per_minute / 60
        self._buckets: dict[str, tuple[float, float]] = {}
        self._lock = Lock()

    def take(self, owner: str) -> int | None:
        now = time.monotonic()
        with self._lock:
            tokens, updated = self._buckets.get(owner, (float(self.capacity), now))
            tokens = min(self.capacity, tokens + (now - updated) * self.refill_per_second)
            if tokens < 1:
                self._buckets[owner] = (tokens, now)
                return max(1, math.ceil((1 - tokens) / self.refill_per_second))
            self._buckets[owner] = (tokens - 1, now)
            return None
