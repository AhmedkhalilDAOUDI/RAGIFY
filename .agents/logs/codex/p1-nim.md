# Codex result: p1-nim

## Codex final message
## Handoff: p1-nim

**Objective / Agent / Dependencies:** Applied the six corrections from the live probe review in the p1-nim worktree.

**Files changed:** [NIM client](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/RAG/CODE/backend/nim/client.py), [configuration](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/RAG/CODE/backend/nim/config.py), [exports](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/RAG/CODE/backend/nim/__init__.py), [discovery CLI](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/RAG/CODE/scripts/nim_discovery.py), and [tests](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/RAG/CODE/tests/test_nim_client.py). The updated [stack review](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/agent-out/p1-stack.codex-review.md) and [handoff file](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p1-nim/agent-out/p1-nim.handoff.md) are under `agent-out/`.

**Decisions:** Reranking now uses `{base}/{model}/reranking`; chat reports finish reason and reasoning-token count without returning reasoning text; exhausted output raises `NimTokenBudgetError`. Retry sleeps are capped, embeddings request float encoding, and OCR uses the hosted model route.

**Tests run:** **25 passed** with cached offline packages. CLI help smoke check passed; `git diff --check` was clean.

**Known limitations / open questions:** The documented `uv` command could not fetch packages in this sandbox. No new live NIM calls were made here.

**Next actions:** Run discovery with representative OCR input in a network-enabled environment and cross-review the diff.

Skipped live quality and quota checks. The successful OCR probe establishes basic access, not production suitability.

Codex session ID: 01a23738-d422-74f1-a1d4-acd085452057
Resume in Codex: codex resume 01a23738-d422-74f1-a1d4-acd085452057

## Diff vs main
```diff
 RAG/CODE/backend/nim/__init__.py   |  16 ++
 RAG/CODE/backend/nim/client.py     | 319 +++++++++++++++++++++++++++++++++++++
 RAG/CODE/backend/nim/config.py     |  43 +++++
 RAG/CODE/scripts/nim_discovery.py  |  67 ++++++++
 RAG/CODE/tests/test_nim_client.py  | 308 +++++++++++++++++++++++++++++++++++
 agent-out/p1-nim.handoff.md        |  20 +++
 agent-out/p1-stack.codex-review.md |  59 +++++++
 image-1796220487598.png            | Bin 0 -> 501619 bytes
 8 files changed, 832 insertions(+)
diff --git a/RAG/CODE/backend/nim/__init__.py b/RAG/CODE/backend/nim/__init__.py
new file mode 100644
index 0000000..7c576e3
--- /dev/null
+++ b/RAG/CODE/backend/nim/__init__.py
@@ -0,0 +1,16 @@
+from .client import (
+    ChatResult,
+    NimAuthError,
+    NimClient,
+    NimRateLimitError,
+    NimResponseError,
+    NimTokenBudgetError,
+    NimUnavailableError,
+    RequestMetadata,
+)
+from .config import NimSettings
+
+__all__ = [
+    "ChatResult", "NimAuthError", "NimClient", "NimRateLimitError",
+    "NimResponseError", "NimSettings", "NimTokenBudgetError", "NimUnavailableError", "RequestMetadata",
+]
diff --git a/RAG/CODE/backend/nim/client.py b/RAG/CODE/backend/nim/client.py
new file mode 100644
index 0000000..97631fa
--- /dev/null
+++ b/RAG/CODE/backend/nim/client.py
@@ -0,0 +1,319 @@
+"""Small, server-side client for NVIDIA-hosted NIM APIs."""
+
+import base64
+from dataclasses import dataclass
+from datetime import datetime, timezone
+from email.utils import parsedate_to_datetime
+import json
+import random
+import re
+import time
+from typing import Iterator, Literal
+
+import httpx
+
+from .config import NimSettings
+
+
+class NimResponseError(Exception):
+    def __init__(self, message: str, status_code: int | None = None):
+        self.status_code = status_code
+        super().__init__(message)
+
+
+class NimAuthError(NimResponseError):
+    pass
+
+
+class NimRateLimitError(NimResponseError):
+    pass
+
+
+class NimUnavailableError(NimResponseError):
+    pass
+
+
+class NimTokenBudgetError(NimResponseError):
+    pass
+
+
+@dataclass(frozen=True)
+class RequestMetadata:
+    latency_seconds: float
+    usage: dict
+    status_code: int | None
+
+
+@dataclass(frozen=True)
+class ChatResult:
+    text: str
+    usage: dict
+    metadata: RequestMetadata
+    finish_reason: str | None
+    reasoning_tokens: int
+
+
+class NimClient:
+    def __init__(self, settings: NimSettings, http_client: httpx.Client | None = None):
+        self.settings = settings
+        self._client = http_client or httpx.Client(timeout=settings.timeout)
+        self._owns_client = http_client is None
+        self.last_metadata: RequestMetadata | None = None
+
+    def __enter__(self) -> "NimClient":
+        return self
+
+    def __exit__(self, *_: object) -> None:
+        self.close()
+
+    def close(self) -> None:
+        if self._owns_client:
+            self._client.close()
+
+    def _url(self, path: str) -> str:
+        return self.settings.base_url.rstrip("/") + path
+
+    def _headers(self) -> dict[str, str]:
+        return {"Authorization": f"Bearer {self.settings.api_key}", "Content-Type": "application/json"}
+
+    @staticmethod
+    def _error(response: httpx.Response) -> NimResponseError:
+        status = response.status_code
+        message = f"NVIDIA API returned HTTP {status}"
+        if status in (401, 403):
+            return NimAuthError(message, status)
+        if status == 429:
+            return NimRateLimitError(message, status)
+        if status >= 500:
+            return NimUnavailableError(message, status)
+        return NimResponseError(message, status)
+
+    def _delay(self, attempt: int, retry_after: str | None, status_code: int | None = None) -> float:
+        if retry_after:
+            try:
+                delay = max(0.0, float(retry_after))
+            except ValueError:
+                try:
+                    parsed = parsedate_to_datetime(retry_after)
+                    delay = max(0.0, (parsed - datetime.now(timezone.utc)).total_seconds())
+                except (ValueError, TypeError, OverflowError):
+                    delay = None
+            if delay is not None:
+                if delay > self.settings.max_retry_delay:
+                    raise NimRateLimitError("NVIDIA API retry delay exceeds configured maximum", status_code)
+                return delay
+        return min(self.settings.max_retry_delay, 0.5 * 2**attempt + random.uniform(0, 0.25))
+
+    @staticmethod
+    def _model_path(model: str) -> str:
+        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", model) or "//" in model or ".." in model:
+            raise ValueError("invalid model identifier")
+        return model
+
+    def _request(self, method: str, url: str, body: dict | None = None) -> dict:
+        start = time.monotonic()
+        for attempt in range(self.settings.max_retries + 1):
+            try:
+                response = self._client.request(
+                    method, url, headers=self._headers(), json=body, timeout=self.settings.timeout
+                )
+            except (httpx.ConnectError, httpx.TimeoutException):
+                if attempt == self.settings.max_retries:
+                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, None)
+                    raise NimUnavailableError("NVIDIA API connection or timeout failure") from None
+                time.sleep(self._delay(attempt, None))
+                continue
+            self.last_metadata = RequestMetadata(time.monotonic() - start, {}, response.status_code)
+            if response.is_error:
+                if (response.status_code == 429 or response.status_code >= 500) and attempt < self.settings.max_retries:
+                    time.sleep(self._delay(attempt, response.headers.get("Retry-After"), response.status_code))
+                    continue
+                raise self._error(response)
+            try:
+                data = response.json()
+            except ValueError:
+                raise NimResponseError("NVIDIA API returned invalid JSON", response.status_code) from None
+            if not isinstance(data, dict):
+                raise NimResponseError("NVIDIA API returned an invalid response shape", response.status_code)
+            usage = data.get("usage", {})
+            if not isinstance(usage, dict):
+                raise NimResponseError("NVIDIA API returned invalid usage", response.status_code)
+            self.last_metadata = RequestMetadata(time.monotonic() - start, usage, response.status_code)
+            return data
+        raise AssertionError("retry loop exhausted")
+
+    def list_models(self) -> list[str]:
+        data = self._request("GET", self._url("/models"))
+        models = data.get("data")
+        if not isinstance(models, list) or any(not isinstance(x, dict) or not isinstance(x.get("id"), str) for x in models):
+            raise NimResponseError("NVIDIA API returned invalid models", self.last_metadata.status_code)
+        return [x["id"] for x in models]
+
+    def embed(self, texts: list[str], input_type: Literal["query", "passage"], model: str | None = None) -> list[list[float]]:
+        if input_type not in ("query", "passage") or not isinstance(texts, list) or any(not isinstance(x, str) for x in texts):
+            raise ValueError("texts must be strings and input_type must be query or passage")
+        if not texts:
+            return []
+        model_id = model or self.settings.embedding_model
+        if not model_id:
+            raise ValueError("embedding model is required")
+        vectors: list[list[float]] = []
+        dimension: int | None = None
+        for offset in range(0, len(texts), self.settings.batch_size):
+            batch = texts[offset:offset + self.settings.batch_size]
+            data = self._request("POST", self._url("/embeddings"), {
+                "model": model_id, "input": batch, "input_type": input_type,
+                "truncate": "END", "encoding_format": "float"
+            })
+            items = data.get("data")
+            if not isinstance(items, list) or len(items) != len(batch):
+                raise NimResponseError("NVIDIA API returned wrong embedding count", self.last_metadata.status_code)
+            ordered: list[list[float] | None] = [None] * len(batch)
+            for item in items:
+                if not isinstance(item, dict) or type(item.get("index")) is not int or not 0 <= item["index"] < len(batch):
+                    raise NimResponseError("NVIDIA API returned invalid embedding index", self.last_metadata.status_code)
+                vector = item.get("embedding")
+                if ordered[item["index"]] is not None or not isinstance(vector, list) or not vector or any(type(v) not in (int, float) for v in vector):
+                    raise NimResponseError("NVIDIA API returned invalid embedding", self.last_metadata.status_code)
+                if dimension is not None and len(vector) != dimension:
+                    raise NimResponseError("NVIDIA API returned inconsistent embedding dimensions", self.last_metadata.status_code)
+                dimension = len(vector)
+                ordered[item["index"]] = vector
+            if any(v is None for v in ordered):
+                raise NimResponseError("NVIDIA API returned incomplete embeddings", self.last_metadata.status_code)
+            vectors.extend(ordered)
+        return vectors
+
+    def rerank(self, query: str, passages: list[str], model: str | None = None) -> list[tuple[int, float]]:
+        if not isinstance(query, str) or not isinstance(passages, list) or any(not isinstance(p, str) for p in passages):
+            raise ValueError("query and passages must be strings")
+        if not passages:
+            return []
+        model_id = model or self.settings.reranking_model
+        if not model_id:
+            raise ValueError("reranking model is required")
+        url = self.settings.reranking_url.rstrip("/") + "/" + self._model_path(model_id) + "/reranking"
+        data = self._request("POST", url, {
+            "model": model_id, "query": {"text": query}, "passages": [{"text": p} for p in passages]
+        })
+        rankings = data.get("rankings")
+        if not isinstance(rankings, list) or len(rankings) != len(passages):
+            raise NimResponseError("NVIDIA API returned invalid ranking count", self.last_metadata.status_code)
+        scores = []
+        seen = set()
+        for item in rankings:
+            if not isinstance(item, dict) or type(item.get("index")) is not int or not 0 <= item["index"] < len(passages) or item["index"] in seen or type(item.get("logit")) not in (int, float):
+                raise NimResponseError("NVIDIA API returned invalid ranking", self.last_metadata.status_code)
+            seen.add(item["index"])
+            scores.append((item["index"], float(item["logit"])))
+        return sorted(scores, key=lambda pair: pair[1], reverse=True)
+
+    def ocr(self, image_bytes: bytes, mime: str, model: str | None = None) -> list[tuple[str, float, list[dict]]]:
+        if not isinstance(image_bytes, bytes) or not image_bytes or not isinstance(mime, str) or not re.fullmatch(r"image/[A-Za-z0-9.+-]+", mime):
+            raise ValueError("nonempty image bytes and an image MIME type are required")
+        model_id = self._model_path(model or self.settings.ocr_model)
+        url = self.settings.cv_url.rstrip("/") + "/" + model_id
+        image_url = f"data:{mime};base64,{base64.b64encode(image_bytes).decode('ascii')}"
+        data = self._request("POST", url, {"input": [{"type": "image_url", "url": image_url}]})
+        items = data.get("data")
+        if not isinstance(items, list) or len(items) != 1 or not isinstance(items[0], dict) or type(items[0].get("index")) is not int or items[0]["index"] != 0:
+            raise NimResponseError("NVIDIA API returned invalid OCR response", self.last_metadata.status_code)
+        detections = items[0].get("text_detections")
+        if not isinstance(detections, list):
+            raise NimResponseError("NVIDIA API returned invalid OCR detections", self.last_metadata.status_code)
+        result = []
+        for detection in detections:
+            if not isinstance(detection, dict):
+                raise NimResponseError("NVIDIA API returned invalid OCR detection", self.last_metadata.status_code)
+            prediction = detection.get("text_prediction")
+            box = detection.get("bounding_box")
+            if not isinstance(prediction, dict) or not isinstance(prediction.get("text"), str) or type(prediction.get("confidence")) not in (int, float) or not isinstance(box, dict):
+                raise NimResponseError("NVIDIA API returned invalid OCR detection", self.last_metadata.status_code)
+            points = box.get("points")
+            if not isinstance(points, list) or not points or any(not isinstance(point, dict) or type(point.get("x")) not in (int, float) or type(point.get("y")) not in (int, float) for point in points):
+                raise NimResponseError("NVIDIA API returned invalid OCR bounding box", self.last_metadata.status_code)
+            result.append((prediction["text"], float(prediction["confidence"]), points))
+        return result
+
+    def chat(self, messages: list[dict], model: str | None = None, temperature: float = 0.0, max_tokens: int = 1024, stream: bool = False) -> ChatResult | Iterator[str]:
+        if stream:
+            return self.chat_stream(messages, model, temperature, max_tokens)
+        body = self._chat_body(messages, model, temperature, max_tokens, False)
+        data = self._request("POST", self._url("/chat/completions"), body)
+        try:
+            choice = data["choices"][0]
+            content = choice["message"]["content"]
+            finish_reason = choice.get("finish_reason")
+            if finish_reason is not None and not isinstance(finish_reason, str):
+                raise TypeError
+            details = self.last_metadata.usage.get("completion_tokens_details") or {}
+            if not isinstance(details, dict):
+                raise TypeError
+            reasoning_tokens = details.get("reasoning_tokens", 0)
+            if type(reasoning_tokens) is not int or reasoning_tokens < 0:
+                raise TypeError
+        except (KeyError, IndexError, TypeError):
+            raise NimResponseError("NVIDIA API returned invalid chat response", self.last_metadata.status_code) from None
+        if finish_reason == "length":
+            raise NimTokenBudgetError("NVIDIA API token budget exhausted", self.last_metadata.status_code)
+        if not isinstance(content, str):
+            raise NimResponseError("NVIDIA API returned invalid chat response", self.last_metadata.status_code)
+        return ChatResult(content, self.last_metadata.usage, self.last_metadata, finish_reason, reasoning_tokens)
+
+    def _chat_body(self, messages: list[dict], model: str | None, temperature: float, max_tokens: int, stream: bool) -> dict:
+        model_id = model or self.settings.llm_model
+        if not model_id or not isinstance(messages, list) or not messages or any(not isinstance(m, dict) or not isinstance(m.get("role"), str) or not isinstance(m.get("content"), str) for m in messages) or max_tokens <= 0:
+            raise ValueError("model, messages with role/content, and positive max_tokens are required")
+        return {"model": model_id, "messages": messages, "temperature": temperature, "max_tokens": max_tokens, "stream": stream}
+
+    def chat_stream(self, messages: list[dict], model: str | None = None, temperature: float = 0.0, max_tokens: int = 1024) -> Iterator[str]:
+        body = self._chat_body(messages, model, temperature, max_tokens, True)
+        start = time.monotonic()
+        emitted = False
+        exhausted = False
+        for attempt in range(self.settings.max_retries + 1):
+            try:
+                with self._client.stream("POST", self._url("/chat/completions"), headers=self._headers(), json=body, timeout=self.settings.timeout) as response:
+                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, response.status_code)
+                    if response.is_error:
+                        if (response.status_code == 429 or response.status_code >= 500) and attempt < self.settings.max_retries:
+                            time.sleep(self._delay(attempt, response.headers.get("Retry-After"), response.status_code))
+                            continue
+                        raise self._error(response)
+                    for line in response.iter_lines():
+                        if not line.startswith("data:"):
+                            continue
+                        payload = line[5:].strip()
+                        if payload == "[DONE]":
+                            if exhausted:
+                                raise NimTokenBudgetError("NVIDIA API token budget exhausted", response.status_code)
+                            return
+                        try:
+                            event = json.loads(payload)
+                            choices = event["choices"]
+                            if not isinstance(choices, list):
+                                raise TypeError
+                            delta = choices[0]["delta"].get("content") if choices else None
+                            if choices and choices[0].get("finish_reason") == "length":
+                                exhausted = True
+                            if delta is not None and not isinstance(delta, str):
+                                raise TypeError
+                            usage = event.get("usage")
+                            if usage is not None:
+                                if not isinstance(usage, dict):
+                                    raise TypeError
+                                self.last_metadata = RequestMetadata(time.monotonic() - start, usage, response.status_code)
+                        except (ValueError, KeyError, IndexError, TypeError, AttributeError):
+                            raise NimResponseError("NVIDIA API returned invalid chat stream", response.status_code) from None
+                        if delta:
+                            emitted = True
+                            yield delta
+                    if exhausted:
+                        raise NimTokenBudgetError("NVIDIA API token budget exhausted", response.status_code)
+                    return
+            except (httpx.ConnectError, httpx.TimeoutException):
+                if emitted or attempt == self.settings.max_retries:
+                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, None)
+                    raise NimUnavailableError("NVIDIA API connection or timeout failure") from None
+                time.sleep(self._delay(attempt, None))
+        raise AssertionError("retry loop exhausted")
diff --git a/RAG/CODE/backend/nim/config.py b/RAG/CODE/backend/nim/config.py
new file mode 100644
index 0000000..efddd40
--- /dev/null
+++ b/RAG/CODE/backend/nim/config.py
@@ -0,0 +1,43 @@
+"""Server-side configuration for NVIDIA hosted inference."""
+
+from dataclasses import dataclass, field
+import os
+
+
+@dataclass(frozen=True)
+class NimSettings:
+    api_key: str = field(repr=False)
+    base_url: str = "https://integrate.api.nvidia.com/v1"
+    llm_model: str = ""
+    embedding_model: str = ""
+    reranking_model: str = ""
+    reranking_url: str = "https://ai.api.nvidia.com/v1/retrieval"
+    cv_url: str = "https://ai.api.nvidia.com/v1/cv"
+    ocr_model: str = "nvidia/nemotron-ocr-v1"
+    timeout: float = 30.0
+    max_retries: int = 3
+    max_retry_delay: float = 30.0
+    batch_size: int = 32
+
+    def __post_init__(self) -> None:
+        if not self.api_key:
+            raise ValueError("NVIDIA_API_KEY is required")
+        if self.timeout <= 0 or self.max_retries < 0 or self.batch_size <= 0 or self.max_retry_delay <= 0:
+            raise ValueError("timeout, batch_size and max_retry_delay must be positive; max_retries must be nonnegative")
+
+    @classmethod
+    def from_env(cls) -> "NimSettings":
+        return cls(
+            api_key=os.environ.get("NVIDIA_API_KEY", ""),
+            base_url=os.environ.get("NVIDIA_BASE_URL", cls.base_url),
+            llm_model=os.environ.get("NVIDIA_LLM_MODEL", ""),
+            embedding_model=os.environ.get("NVIDIA_EMBEDDING_MODEL", ""),
+            reranking_model=os.environ.get("NVIDIA_RERANKING_MODEL", ""),
+            reranking_url=os.environ.get("NVIDIA_RERANKING_URL", cls.reranking_url),
+            cv_url=os.environ.get("NVIDIA_CV_URL", cls.cv_url),
+            ocr_model=os.environ.get("NVIDIA_OCR_MODEL", cls.ocr_model),
+            timeout=float(os.environ.get("NVIDIA_TIMEOUT", "30")),
+            max_retries=int(os.environ.get("NVIDIA_MAX_RETRIES", "3")),
+            max_retry_delay=float(os.environ.get("NVIDIA_MAX_RETRY_DELAY", "30")),
+            batch_size=int(os.environ.get("NVIDIA_EMBEDDING_BATCH_SIZE", "32")),
+        )
diff --git a/RAG/CODE/scripts/nim_discovery.py b/RAG/CODE/scripts/nim_discovery.py
new file mode 100644
index 0000000..f28d83a
--- /dev/null
+++ b/RAG/CODE/scripts/nim_discovery.py
@@ -0,0 +1,67 @@
+"""Probe configured hosted NIM models without printing credentials or document text."""
+
+import argparse
+import json
+import mimetypes
+from pathlib import Path
+import sys
+
+sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+
+from backend.nim import NimClient, NimResponseError, NimSettings
+
+
+def main() -> None:
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("--embedding-model", required=True)
+    parser.add_argument("--reranking-model", required=True)
+    parser.add_argument("--llm-model", required=True)
+    parser.add_argument("--ocr-image", type=Path)
+    parser.add_argument("--ocr-model")
+    args = parser.parse_args()
+    report = {}
+    with NimClient(NimSettings.from_env()) as client:
+        operations = {
+            "models": (None, client.list_models),
+            "embedding": (args.embedding_model, lambda: client.embed(["A short test passage."], "passage", args.embedding_model)),
+            "reranking": (args.reranking_model, lambda: client.rerank("test", ["A short test passage."], args.reranking_model)),
+            "chat": (args.llm_model, lambda: client.chat([{"role": "user", "content": "Say hello."}], args.llm_model)),
+        }
+        if args.ocr_image:
+            operations["ocr"] = (args.ocr_model or client.settings.ocr_model,
+                                 lambda: client.ocr(args.ocr_image.read_bytes(),
+                                                    mimetypes.guess_type(args.ocr_image.name)[0] or "application/octet-stream",
+                                                    args.ocr_model))
+        for name, (model_id, operation) in operations.items():
+            entry = {"model_id": model_id, "ok": False, "status_code": None,
+                     "latency_seconds": None, "usage": {}}
+            client.last_metadata = None
+            try:
+                result = operation()
+                entry["ok"] = True
+                if name == "embedding":
+                    entry["embedding_dim"] = len(result[0])
+                if name == "models":
+                    entry["model_count"] = len(result)
+                if name == "chat":
+                    entry["finish_reason"] = result.finish_reason
+                    entry["reasoning_tokens"] = result.reasoning_tokens
+                if name == "ocr":
+                    entry["detection_count"] = len(result)
+            except NimResponseError as exc:
+                entry["error"] = type(exc).__name__
+                entry["status_code"] = exc.status_code
+            except ValueError:
+                entry["error"] = "ConfigurationError"
+            except OSError:
+                entry["error"] = "InputError"
+            if client.last_metadata:
+                entry["status_code"] = client.last_metadata.status_code
+                entry["latency_seconds"] = client.last_metadata.latency_seconds
+                entry["usage"] = client.last_metadata.usage
+            report[name] = entry
+    print(json.dumps(report, sort_keys=True))
+
+
+if __name__ == "__main__":
+    main()
diff --git a/RAG/CODE/tests/test_nim_client.py b/RAG/CODE/tests/test_nim_client.py
new file mode 100644
index 0000000..b234241
--- /dev/null
+++ b/RAG/CODE/tests/test_nim_client.py
@@ -0,0 +1,308 @@
+import base64
+import json
+import sys
+
+import httpx
+import pytest
+import respx
+
+from backend.nim import (
+    NimAuthError, NimClient, NimRateLimitError, NimResponseError, NimSettings,
+    NimTokenBudgetError, NimUnavailableError,
+)
+
+
+KEY = "sensitive-test-key"
+BASE = "https://integrate.api.nvidia.com/v1"
+RERANK = "https://ai.api.nvidia.com/v1/retrieval/nvidia/nemotron-3.5-rerank-1b/reranking"
+
+
+def settings(**overrides):
+    return NimSettings(api_key=KEY, llm_model="llm", embedding_model="embed", reranking_model="rerank", **overrides)
+
+
+def test_settings_redaction_and_env(monkeypatch):
+    monkeypatch.setenv("NVIDIA_API_KEY", KEY)
+    monkeypatch.setenv("NVIDIA_RERANKING_URL", "https://example.test/retrieval")
+    monkeypatch.setenv("NVIDIA_CV_URL", "https://example.test/cv")
+    monkeypatch.setenv("NVIDIA_OCR_MODEL", "vendor/ocr")
+    monkeypatch.setenv("NVIDIA_MAX_RETRY_DELAY", "2.5")
+    configured = NimSettings.from_env()
+    assert configured.api_key == KEY
+    assert configured.reranking_url == "https://example.test/retrieval"
+    assert configured.cv_url == "https://example.test/cv" and configured.ocr_model == "vendor/ocr"
+    assert configured.max_retry_delay == 2.5
+    assert KEY not in repr(configured) and KEY not in str(configured)
+    monkeypatch.delenv("NVIDIA_API_KEY")
+    with pytest.raises(ValueError) as exc:
+        NimSettings.from_env()
+    assert KEY not in str(exc.value)
+
+
+@respx.mock
+def test_models_chat_usage_and_metadata():
+    respx.get(BASE + "/models").mock(return_value=httpx.Response(200, json={"data": [{"id": "a"}, {"id": "b"}]}))
+    route = respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={"choices": [{"message": {"content": "hello"}}], "usage": {"total_tokens": 4}}))
+    with NimClient(settings()) as client:
+        assert client.list_models() == ["a", "b"]
+        result = client.chat([{"role": "user", "content": "hi"}])
+        assert result.text == "hello"
+        assert result.usage == {"total_tokens": 4}
+        assert result.metadata.latency_seconds >= 0
+        assert result.metadata.status_code == 200
+        assert route.calls[0].request.headers["Authorization"] == "Bearer " + KEY
+        assert route.calls[0].request.content and b'"stream":false' in route.calls[0].request.content
+
+
+@respx.mock
+def test_embedding_batching_order_and_dimensions():
+    route = respx.post(BASE + "/embeddings")
+    route.side_effect = [
+        httpx.Response(200, json={"data": [{"index": 1, "embedding": [3.0, 4.0]}, {"index": 0, "embedding": [1.0, 2.0]}]}),
+        httpx.Response(200, json={"data": [{"index": 0, "embedding": [5.0, 6.0]}]}),
+    ]
+    with NimClient(settings(batch_size=2)) as client:
+        assert client.embed(["a", "b", "c"], "passage") == [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
+        assert len(route.calls) == 2
+        assert b'"input_type":"passage"' in route.calls[0].request.content
+        assert b'"truncate":"END"' in route.calls[0].request.content
+        assert b'"encoding_format":"float"' in route.calls[0].request.content
+
+
+@respx.mock
+def test_embedding_shape_failures():
+    route = respx.post(BASE + "/embeddings")
+    route.mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "embedding": [1]}, {"index": 1, "embedding": [1, 2]}]}))
+    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="dimensions"):
+        client.embed(["a", "b"], "query")
+    route.mock(return_value=httpx.Response(200, json={"data": []}))
+    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="count"):
+        client.embed(["a"], "query")
+
+
+@respx.mock
+def test_rerank_original_indices_and_scores():
+    route = respx.post(RERANK).mock(return_value=httpx.Response(200, json={"rankings": [{"index": 1, "logit": -0.5}, {"index": 0, "logit": 2.3}]}))
+    with NimClient(settings()) as client:
+        assert client.rerank("question", ["good", "bad"], "nvidia/nemotron-3.5-rerank-1b") == [(0, 2.3), (1, -0.5)]
+        assert b'"query":{"text":"question"}' in route.calls[0].request.content
+
+
+@respx.mock
+def test_rerank_base_url_override_and_model_path():
+    route = respx.post("https://example.test/retrieval/vendor/custom/reranking").mock(
+        return_value=httpx.Response(200, json={"rankings": [{"index": 0, "logit": 1}]})
+    )
+    with NimClient(settings(reranking_url="https://example.test/retrieval/")) as client:
+        assert client.rerank("q", ["p"], "vendor/custom") == [(0, 1.0)]
+        assert route.called
+        with pytest.raises(ValueError, match="model identifier"):
+            client.rerank("q", ["p"], "https://bad.example")
+
+
+@respx.mock
+def test_retry_after_and_no_retry_for_auth(monkeypatch):
+    delays = []
+    monkeypatch.setattr("backend.nim.client.time.sleep", delays.append)
+    route = respx.get(BASE + "/models")
+    route.side_effect = [httpx.Response(429, headers={"Retry-After": "2", "X-Error": KEY}), httpx.Response(200, json={"data": []})]
+    with NimClient(settings(max_retries=1)) as client:
+        assert client.list_models() == []
+        assert delays == [2.0]
+        assert len(route.calls) == 2
+    route.side_effect = None
+    route.mock(return_value=httpx.Response(401, text=KEY))
+    with NimClient(settings(max_retries=2)) as client, pytest.raises(NimAuthError) as exc:
+        client.list_models()
+    assert len(route.calls) == 3
+    assert KEY not in str(exc.value) and exc.value.status_code == 401
+    assert delays == [2.0]
+
+
+@respx.mock
+def test_rate_limit_unavailable_and_malformed_response(monkeypatch):
+    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: None)
+    route = respx.get(BASE + "/models")
+    route.mock(return_value=httpx.Response(429, text=KEY))
+    with NimClient(settings(max_retries=0)) as client, pytest.raises(NimRateLimitError) as exc:
+        client.list_models()
+    assert KEY not in str(exc.value)
+    route.mock(side_effect=httpx.ConnectError(KEY))
+    with NimClient(settings(max_retries=0)) as client, pytest.raises(NimUnavailableError) as exc:
+        client.list_models()
+    assert KEY not in str(exc.value)
+    route.mock(return_value=httpx.Response(200, json={"data": ["bad"]}))
+    with NimClient(settings()) as client, pytest.raises(NimResponseError):
+        client.list_models()
+
+
+@respx.mock
+def test_sse_stream_and_chat_stream_flag():
+    events = 'data: {"choices":[{"delta":{"content":"hel"}}]}\n\ndata: {"choices":[{"delta":{"content":"lo"}}]}\n\ndata: {"choices":[{"delta":{}}],"usage":{"total_tokens":2}}\n\ndata: [DONE]\n'
+    route = respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, text=events, headers={"content-type": "text/event-stream"}))
+    with NimClient(settings()) as client:
+        assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == ["hel", "lo"]
+        assert client.last_metadata.usage == {"total_tokens": 2}
+        assert list(client.chat([{"role": "user", "content": "hi"}], stream=True)) == ["hel", "lo"]
+        assert b'"stream":true' in route.calls[0].request.content
+
+
+@respx.mock
+def test_nonretryable_status_and_chat_shape(monkeypatch):
+    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: pytest.fail("unexpected retry"))
+    route = respx.post(BASE + "/chat/completions")
+    for status in (400, 403, 404):
+        route.mock(return_value=httpx.Response(status, text=KEY))
+        with NimClient(settings()) as client, pytest.raises(NimResponseError) as exc:
+            client.chat([{"role": "user", "content": "hi"}])
+        assert exc.value.status_code == status and KEY not in str(exc.value)
+    assert len(route.calls) == 3
+    route.mock(return_value=httpx.Response(200, json={"choices": []}))
+    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="chat response"):
+        client.chat([{"role": "user", "content": "hi"}])
+
+
+@respx.mock
+def test_server_retry_and_timeout(monkeypatch):
+    delays = []
+    monkeypatch.setattr("backend.nim.client.time.sleep", delays.append)
+    route = respx.get(BASE + "/models")
+    route.side_effect = [httpx.Response(503, text=KEY), httpx.Response(200, json={"data": []})]
+    with NimClient(settings(max_retries=1)) as client:
+        assert client.list_models() == []
+    assert len(delays) == 1 and delays[0] >= 0.5
+    route.side_effect = [httpx.ReadTimeout(KEY), httpx.Response(200, json={"data": []})]
+    with NimClient(settings(max_retries=1)) as client:
+        assert client.list_models() == []
+    assert len(delays) == 2
+
+
+@respx.mock
+def test_stream_usage_only_event_and_bad_shape():
+    route = respx.post(BASE + "/chat/completions")
+    route.mock(return_value=httpx.Response(200, text='data: {"choices":[],"usage":{"total_tokens":1}}\n\ndata: [DONE]\n'))
+    with NimClient(settings()) as client:
+        assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == []
+        assert client.last_metadata.usage == {"total_tokens": 1}
+    route.mock(return_value=httpx.Response(200, text='data: {"bad":"shape"}\n'))
+    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="chat stream"):
+        list(client.chat_stream([{"role": "user", "content": "hi"}]))
+
+
+@respx.mock
+def test_reasoning_chat_exposes_counts_without_reasoning_text():
+    secret_reasoning = "private reasoning text"
+    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={
+        "choices": [{"message": {"content": "answer", "reasoning_content": secret_reasoning},
+                     "finish_reason": "stop"}],
+        "usage": {"completion_tokens_details": {"reasoning_tokens": 375}},
+    }))
+    with NimClient(settings()) as client:
+        result = client.chat([{"role": "user", "content": "hi"}])
+    assert result.text == "answer"
+    assert result.finish_reason == "stop" and result.reasoning_tokens == 375
+    assert secret_reasoning not in repr(result) and secret_reasoning not in result.text
+
+
+@respx.mock
+def test_reasoning_exhausts_chat_budget():
+    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={
+        "choices": [{"message": {"content": None, "reasoning_content": "secret"},
+                     "finish_reason": "length"}],
+        "usage": {"completion_tokens_details": {"reasoning_tokens": 1024}},
+    }))
+    with NimClient(settings()) as client, pytest.raises(NimTokenBudgetError, match="budget exhausted") as exc:
+        client.chat([{"role": "user", "content": "hi"}], max_tokens=1024)
+    assert exc.value.status_code == 200 and "secret" not in str(exc.value)
+    assert client.last_metadata.usage["completion_tokens_details"]["reasoning_tokens"] == 1024
+
+
+@respx.mock
+def test_stream_ignores_reasoning_and_reports_exhaustion():
+    events = ('data: {"choices":[{"delta":{"reasoning_content":"secret"}}]}\n\n'
+              'data: {"choices":[{"delta":{},"finish_reason":"length"}]}\n\n'
+              'data: {"choices":[],"usage":{"completion_tokens_details":{"reasoning_tokens":8}}}\n\n'
+              'data: [DONE]\n')
+    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, text=events))
+    with NimClient(settings()) as client, pytest.raises(NimTokenBudgetError):
+        list(client.chat_stream([{"role": "user", "content": "hi"}]))
+    assert client.last_metadata.usage["completion_tokens_details"]["reasoning_tokens"] == 8
+
+
+@respx.mock
+def test_retry_after_cap_and_backoff_cap(monkeypatch):
+    sleeps = []
+    monkeypatch.setattr("backend.nim.client.time.sleep", sleeps.append)
+    route = respx.get(BASE + "/models")
+    route.mock(return_value=httpx.Response(429, headers={"Retry-After": "31"}))
+    with NimClient(settings(max_retries=1)) as client, pytest.raises(NimRateLimitError) as exc:
+        client.list_models()
+    assert exc.value.status_code == 429 and not sleeps and len(route.calls) == 1
+    route.side_effect = [httpx.Response(503), httpx.Response(200, json={"data": []})]
+    with NimClient(settings(max_retries=1, max_retry_delay=0.1)) as client:
+        assert client.list_models() == []
+    assert sleeps == [0.1]
+
+
+@respx.mock
+def test_stream_retry_after_cap(monkeypatch):
+    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: pytest.fail("unexpected sleep"))
+    route = respx.post(BASE + "/chat/completions").mock(
+        return_value=httpx.Response(429, headers={"Retry-After": "31"}))
+    with NimClient(settings(max_retries=1)) as client, pytest.raises(NimRateLimitError):
+        list(client.chat_stream([{"role": "user", "content": "hi"}]))
+    assert len(route.calls) == 1
+
+
+@respx.mock
+def test_ocr_request_and_response_shape():
+    route = respx.post("https://ai.api.nvidia.com/v1/cv/nvidia/nemotron-ocr-v1").mock(
+        return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [
+            {"text_prediction": {"text": "Invoice", "confidence": 0.96},
+             "bounding_box": {"points": [{"x": 1, "y": 2}, {"x": 3, "y": 4}]}}
+        ]}]}))
+    with NimClient(settings()) as client:
+        result = client.ocr(b"image-data", "image/png")
+        assert result == [("Invoice", 0.96, [{"x": 1, "y": 2}, {"x": 3, "y": 4}])]
+        assert client.last_metadata.status_code == 200
+    body = json.loads(route.calls[0].request.content)
+    assert body == {"input": [{"type": "image_url", "url": "data:image/png;base64," + base64.b64encode(b"image-data").decode()}]}
+
+
+@respx.mock
+def test_ocr_override_validation_and_redacted_errors():
+    route = respx.post("https://example.test/cv/vendor/ocr").mock(
+        return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [
+            {"text_prediction": {"text": KEY, "confidence": 0.9}, "bounding_box": {"points": []}}
+        ]}]}))
+    with NimClient(settings(cv_url="https://example.test/cv/")) as client:
+        with pytest.raises(NimResponseError) as exc:
+            client.ocr(b"img", "image/jpeg", "vendor/ocr")
+        assert route.called and KEY not in str(exc.value)
+        with pytest.raises(ValueError):
+            client.ocr(b"img", "text/plain")
+
+
+@respx.mock
+def test_discovery_ocr_report_contains_no_image_text(tmp_path, monkeypatch, capsys):
+    from scripts.nim_discovery import main
+
+    image = tmp_path / "page.png"
+    image.write_bytes(b"image-data")
+    monkeypatch.setenv("NVIDIA_API_KEY", KEY)
+    monkeypatch.setattr(sys, "argv", ["nim_discovery.py", "--embedding-model", "embed",
+                                     "--reranking-model", "nvidia/nemotron-3.5-rerank-1b",
+                                     "--llm-model", "llm", "--ocr-image", str(image)])
+    respx.get(BASE + "/models").mock(return_value=httpx.Response(200, json={"data": []}))
+    respx.post(BASE + "/embeddings").mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "embedding": [1.0]}]}))
+    respx.post(RERANK).mock(return_value=httpx.Response(200, json={"rankings": [{"index": 0, "logit": 1.0}]}))
+    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={"choices": [{"message": {"content": "hello", "reasoning_content": "secret-reasoning"}, "finish_reason": "stop"}], "usage": {"completion_tokens_details": {"reasoning_tokens": 4}}}))
+    respx.post("https://ai.api.nvidia.com/v1/cv/nvidia/nemotron-ocr-v1").mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [{"text_prediction": {"text": "private-document-text", "confidence": 1.0}, "bounding_box": {"points": [{"x": 0, "y": 0}]}}]}]}))
+    main()
+    output = capsys.readouterr().out
+    report = json.loads(output)
+    assert all(entry["ok"] for entry in report.values())
+    assert report["ocr"]["detection_count"] == 1
+    assert report["chat"]["reasoning_tokens"] == 4
+    assert report["reranking"]["model_id"] == "nvidia/nemotron-3.5-rerank-1b"
+    assert KEY not in output and "private-document-text" not in output and "secret-reasoning" not in output
diff --git a/agent-out/p1-nim.handoff.md b/agent-out/p1-nim.handoff.md
new file mode 100644
index 0000000..9821751
--- /dev/null
+++ b/agent-out/p1-nim.handoff.md
@@ -0,0 +1,20 @@
+## Handoff: p1-nim
+
+Objective / Agent / Dependencies: Correct hosted NIM client behavior from the 2026-12-02 authenticated probe evidence in `EXPERIMENTS/results/nim_discovery/*.json` in the main checkout. Task owner: p1-nim worktree. No live API access in this sandbox.
+
+Files changed:
+- `RAG/CODE/backend/nim/__init__.py`
+- `RAG/CODE/backend/nim/client.py`
+- `RAG/CODE/backend/nim/config.py`
+- `RAG/CODE/scripts/nim_discovery.py`
+- `RAG/CODE/tests/test_nim_client.py`
+- `agent-out/p1-stack.codex-review.md` (stack review updated with live probe evidence)
+- `agent-out/p1-nim.handoff.md`
+
+Decisions (and alternatives rejected): Treat `NVIDIA_RERANKING_URL` as a base and append the model-specific route; the former generic route returned 404 in the live probe. Raise `NimTokenBudgetError` for chat `finish_reason=length`; never surface `reasoning_content`. Bound sleep to `NVIDIA_MAX_RETRY_DELAY`, failing fast when a server `Retry-After` exceeds it. Preserve OCR bounding-box points from the hosted response without transforming coordinates. The discovery report includes counts and usage, not OCR or reasoning text.
+
+Tests run: `PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -c 'import sys,glob; sys.path[:0]=glob.glob("/Users/khalildaoudi/.cache/uv/archive-v0/*"); import pytest; raise SystemExit(pytest.main(["-q"]))'` from `RAG/CODE` -> 25 passed in 0.62 s. Discovery CLI `--help` smoke check -> success. `git diff --check` -> clean. The documented `uv run --no-project --with pytest --with httpx --with respx python -m pytest -q` cannot resolve dependencies in this network-restricted sandbox; its default cache is also not writable here.
+
+Known limitations / open questions: No new live NIM calls; live endpoint evidence is from the main-checkout reports. The OCR probe proves a minimal request succeeded, not scanned-document quality or sustained entitlement. No application-level upload size limit is in this module.
+
+Next actions: Run the discovery CLI with chosen model IDs and a representative OCR image in a network-enabled environment. Cross-review the diff, then place the stack review and handoff at their coordination paths when writable.
diff --git a/agent-out/p1-stack.codex-review.md b/agent-out/p1-stack.codex-review.md
new file mode 100644
index 0000000..89d71b9
--- /dev/null
+++ b/agent-out/p1-stack.codex-review.md
@@ -0,0 +1,59 @@
+# Phase 1 independent technology review
+
+Source inspected directly: `image-1796220487598.png` in the p1-nim worktree. This review separates the pictured brief from later project requirements. Official documentation supports capability claims; it does not establish account access.
+
+## 1. Technologies and requirements visible in the image
+
+The title is **“Knowledge Graph + LLM”**. The summary calls for a **“plateforme intelligente de gestion des connaissances basée sur un Knowledge Graph enrichi par un LLM.”** The image lists these capabilities, verbatim where legible:
+
+- “collecter automatiquement les connaissances de l'entreprise”
+- “construire un graphe de connaissances”
+- “identifier les relations entre les concepts”
+- “répondre aux questions complexes en langage naturel”
+- “expliquer ses réponses à partir du graphe”
+- “identifier les experts d'un domaine”
+- “recommander des documents, procédures ou projets similaires”
+- “extrait les connaissances des documents”
+- “construit automatiquement un graphe de connaissances”
+- “répond aux questions complexes”
+- “identifie les experts d'un domaine”
+- “visualise les relations entre concepts”
+
+The summary says: “Contrairement à un système RAG classique, la plateforme exploitera les relations entre les connaissances afin d'améliorer la qualité des réponses.” **Technologies & Outils** lists **LLM, RAG, LangGraph, GraphRAG, OCR, Neo4j, Docker**. **Dataset** is **“Document d’entreprise”**. The image does not specify a programming language, UI framework, model provider or ID, embedding/reranking model, OCR engine, Neo4j version, Docker image, dataset size, hosting provider, or evaluation metric.
+
+## 2. Intended architecture and technology roles
+
+My interpretation: company documents enter ingestion; parsing/OCR extracts text; extraction identifies concepts, experts and relations; Neo4j persists a knowledge graph with links to source passages. RAG retrieves relevant source content; GraphRAG adds graph relationships and provenance for complex questions and explanations; an LLM performs remote extraction/reasoning/answer generation. LangGraph orchestrates the steps as application state, nodes and edges, rather than performing inference itself ([LangGraph Graph API](https://langchain-ai.github.io/langgraph/concepts/low_level/)). Docker packages the CPU application and Neo4j. A frontend would present questions, source-backed answers and a graph view. Recommendations and expert identification require explicit entity/relation schemas, provenance, ranking rules and evaluation. **GraphRAG** names an approach in this image, not a specific library or algorithm.
+
+## 3. Compatibility, gaps and hosted-inference conflicts
+
+The later project directive requires **all neural inference on NVIDIA-hosted NIM**. Hosted embeddings, reranking and chat are documented, but use different endpoint families: [embedding API](https://docs.api.nvidia.com/nim/reference/nvidia-nv-embedqa-e5-v5-infer), [model-specific reranking API](https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3_5-rerank-8b-infer), [LLM APIs](https://docs.api.nvidia.com/nim/reference/llm-apis). Authenticated probes in the main checkout (`EXPERIMENTS/results/nim_discovery/*.json`, 2026-12-02) returned HTTP 200 for `nvidia/nemotron-3.5-embed-1b`, `nvidia/nemotron-3.5-embed-8b`, `nvidia/nemotron-3.5-rerank-1b` at its model-specific route, and multiple chat models. They do not establish sustained quota or production entitlement. The embedding API specifies query/passage input types and truncation. Its API reference states an 8192-token maximum for E5, while the [model card](https://docs.api.nvidia.com/nim/reference/nvidia-nv-embedqa-e5-v5) states a 512-token context; resolve by model-specific live testing before choosing chunk size. The image itself does not prescribe embeddings or reranking, but they are reasonable RAG components under the directive.
+
+**OCR is the main conflict.** Tesseract 4+ commonly uses a neural LSTM engine; CPU execution does not make it compliant with remote-neural-only inference. `--oem 0` selects a non-neural legacy engine only with compatible legacy trained data; its quality needs measurement ([Tesseract engine options](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html)). NVIDIA documents a hosted [NeMo Retriever OCR model](https://build.nvidia.com/nvidia/nemoretriever-ocr/modelcard) and [API page](https://build.nvidia.com/nvidia/nemoretriever-ocr/apireference). The 2026-12-02 main-checkout probe instead returned HTTP 200 for hosted `nvidia/nemotron-ocr-v1`; the earlier `nvidia/nemoretriever-ocr-v1` probe returned 410. This establishes access for a minimal image, not document-scale quality, limits or production entitlement. Native text extraction for text PDFs is compatible. Neural entity extraction, graph-assisted LLM operations and model-based evaluation must likewise use hosted NIM. Local deterministic parsing, chunking, search, graph algorithms and scoring remain compatible. I did not make a live API call in this worktree.
+
+## 4. One Neo4j instance for vector, lexical and graph search
+
+**Yes, with qualifications.** Neo4j documents [vector indexes](https://neo4j.com/docs/cypher-manual/current/indexes/search-indexes/vector-indexes/) for approximate nearest-neighbor retrieval, [full-text indexes](https://neo4j.com/docs/cypher-manual/current/indexes/search-indexes/full-text-indexes/) for analyzed lexical retrieval, and Cypher graph traversal. Its [hybrid guide](https://neo4j.com/developer/genai-ecosystem/hybrid-search/) combines vector and full-text rankings before graph traversal. Full-text scores come from Lucene; [Neo4j Labs describes its full-text retriever as BM25](https://neo4j.com/labs/genai-ecosystem/ms-agent-framework/). That supports **BM25-style** search, but does not prove score parity with another BM25 engine using different analyzers, fields or corpus statistics. Record analyzer and version when evaluating retrieval.
+
+One instance reduces services, synchronization and operational complexity on a small corpus. Separate stores allow independent scaling and tuning but duplicate data, add synchronization failure modes and consume more memory. A single Neo4j instance concentrates vector, Lucene and traversal load; benchmark against real corpus and query sizes. Pin the Neo4j version before choosing Cypher: current documentation includes newer `SEARCH` syntax, while older Neo4j 5 uses `db.index.vector.queryNodes` and `db.index.fulltext.queryNodes`.
+
+## 5. Security and deployment implications
+
+CPU-only hosting is compatible with remote NIM inference. An 8 GB development Mac must fit the OS, application, Docker, Neo4j heap/page cache and filesystem cache for indexes. Start with one small database instance, explicit container limits and bounded batch/concurrency sizes; size production deployment from workload measurements ([Neo4j memory configuration](https://neo4j.com/docs/operations-manual/current/performance/memory-configuration/), [vector index memory](https://neo4j.com/docs/operations-manual/current/performance/vector-index-memory-configuration/)).
+
+Keep `NVIDIA_API_KEY` exclusively server-side, absent from browser code, logs, reports and exception details. Configure outbound NIM hosts on the server and avoid user-supplied endpoint URLs. Company documents require authentication, document-level access control, file size/type limits, safe parsing, retention/deletion rules and backups. Use application rate limits, upload limits, candidate and output-token caps, and concurrency limits: provider rate limits alone do not prevent users or abusers exhausting the NVIDIA allowance. An unrestricted public upload service is unsafe until tenant isolation and quotas are tested. Graph explanations require source provenance; generated prose is not proof of graph grounding.
+
+## 6. Unsupported assumptions and evidence needed
+
+| Assumption | Evidence needed |
+| --- | --- |
+| Tested hosted models remain available and within allowance for the intended workload | Repeat authenticated probes and inspect current account terms, limits, latency and usage; redact secrets |
+| Documented E5 token limit matches the live hosted endpoint | Boundary probes; reconcile API reference with model card |
+| Hosted OCR accepts intended scans and is accurate enough | Labeled scanned-document benchmark and documented payload limits |
+| Neo4j lexical rankings equal a separate BM25 baseline | Same corpus, analyzer and fields; measured retrieval metrics |
+| One 8 GB machine handles the intended corpus and concurrency | Corpus/index size, memory sizing, ingestion and query load tests |
+| Automatic extraction yields correct entities, relations, experts and explanations | Human-reviewed ontology and labeled extraction/provenance evaluation |
+| GraphRAG improves over ordinary RAG | Controlled baseline with fixed corpus/questions and grounded-answer metrics |
+| Company documents may be sent to hosted inference | Data-owner authorization, privacy terms, retention policy and classification |
+
+Next: run a small representative document/query benchmark, including OCR accuracy and quota measurement. No specified technology has been replaced in this review.
diff --git a/image-1796220487598.png b/image-1796220487598.png
new file mode 100644
index 0000000..4fa520e
Binary files /dev/null and b/image-1796220487598.png differ
```
