"""Small, server-side client for NVIDIA-hosted NIM APIs."""

import base64
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import random
import re
import time
from typing import Iterator, Literal

import httpx

from .config import NimSettings


# Retried: timeouts, connect/read/write/close failures and connections the server drops mid-response.
# Not retried: configuration errors such as a malformed URL or unsupported protocol.
_TRANSIENT = (httpx.TimeoutException, httpx.NetworkError, httpx.RemoteProtocolError)


class NimResponseError(Exception):
    def __init__(self, message: str, status_code: int | None = None):
        self.status_code = status_code
        super().__init__(message)


class NimAuthError(NimResponseError):
    pass


class NimRateLimitError(NimResponseError):
    pass


class NimUnavailableError(NimResponseError):
    pass


class NimTokenBudgetError(NimResponseError):
    pass


@dataclass(frozen=True)
class RequestMetadata:
    latency_seconds: float
    usage: dict
    status_code: int | None


@dataclass(frozen=True)
class ChatResult:
    text: str
    usage: dict
    metadata: RequestMetadata
    finish_reason: str | None
    reasoning_tokens: int


class NimClient:
    def __init__(self, settings: NimSettings, http_client: httpx.Client | None = None):
        self.settings = settings
        self._client = http_client or httpx.Client(timeout=settings.timeout)
        self._owns_client = http_client is None
        self.last_metadata: RequestMetadata | None = None

    def __enter__(self) -> "NimClient":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def _url(self, path: str) -> str:
        return self.settings.base_url.rstrip("/") + path

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.settings.api_key}", "Content-Type": "application/json"}

    @staticmethod
    def _error(response: httpx.Response) -> NimResponseError:
        status = response.status_code
        message = f"NVIDIA API returned HTTP {status}"
        if status in (401, 403):
            return NimAuthError(message, status)
        if status == 429:
            return NimRateLimitError(message, status)
        if status >= 500:
            return NimUnavailableError(message, status)
        return NimResponseError(message, status)

    def _delay(self, attempt: int, retry_after: str | None, status_code: int | None = None) -> float:
        if retry_after:
            try:
                delay = max(0.0, float(retry_after))
            except ValueError:
                try:
                    parsed = parsedate_to_datetime(retry_after)
                    delay = max(0.0, (parsed - datetime.now(timezone.utc)).total_seconds())
                except (ValueError, TypeError, OverflowError):
                    delay = None
            if delay is not None:
                if delay > self.settings.max_retry_delay:
                    raise NimRateLimitError("NVIDIA API retry delay exceeds configured maximum", status_code)
                return delay
        return min(self.settings.max_retry_delay, 0.5 * 2**attempt + random.uniform(0, 0.25))

    @staticmethod
    def _model_path(model: str) -> str:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", model) or "//" in model or ".." in model:
            raise ValueError("invalid model identifier")
        return model

    def _request(self, method: str, url: str, body: dict | None = None) -> dict:
        start = time.monotonic()
        for attempt in range(self.settings.max_retries + 1):
            try:
                response = self._client.request(
                    method, url, headers=self._headers(), json=body, timeout=self.settings.timeout
                )
            except _TRANSIENT:
                if attempt == self.settings.max_retries:
                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, None)
                    raise NimUnavailableError("NVIDIA API connection or timeout failure") from None
                time.sleep(self._delay(attempt, None))
                continue
            self.last_metadata = RequestMetadata(time.monotonic() - start, {}, response.status_code)
            if response.is_error:
                if (response.status_code == 429 or response.status_code >= 500) and attempt < self.settings.max_retries:
                    time.sleep(self._delay(attempt, response.headers.get("Retry-After"), response.status_code))
                    continue
                raise self._error(response)
            try:
                data = response.json()
            except ValueError:
                raise NimResponseError("NVIDIA API returned invalid JSON", response.status_code) from None
            if not isinstance(data, dict):
                raise NimResponseError("NVIDIA API returned an invalid response shape", response.status_code)
            usage = data.get("usage", {})
            if not isinstance(usage, dict):
                raise NimResponseError("NVIDIA API returned invalid usage", response.status_code)
            self.last_metadata = RequestMetadata(time.monotonic() - start, usage, response.status_code)
            return data
        raise AssertionError("retry loop exhausted")

    def list_models(self) -> list[str]:
        data = self._request("GET", self._url("/models"))
        models = data.get("data")
        if not isinstance(models, list) or any(not isinstance(x, dict) or not isinstance(x.get("id"), str) for x in models):
            raise NimResponseError("NVIDIA API returned invalid models", self.last_metadata.status_code)
        return [x["id"] for x in models]

    def embed(self, texts: list[str], input_type: Literal["query", "passage"], model: str | None = None) -> list[list[float]]:
        if input_type not in ("query", "passage") or not isinstance(texts, list) or any(not isinstance(x, str) for x in texts):
            raise ValueError("texts must be strings and input_type must be query or passage")
        if not texts:
            return []
        model_id = model or self.settings.embedding_model
        if not model_id:
            raise ValueError("embedding model is required")
        vectors: list[list[float]] = []
        dimension: int | None = None
        for offset in range(0, len(texts), self.settings.batch_size):
            batch = texts[offset:offset + self.settings.batch_size]
            data = self._request("POST", self._url("/embeddings"), {
                "model": model_id, "input": batch, "input_type": input_type,
                "truncate": "END", "encoding_format": "float"
            })
            items = data.get("data")
            if not isinstance(items, list) or len(items) != len(batch):
                raise NimResponseError("NVIDIA API returned wrong embedding count", self.last_metadata.status_code)
            ordered: list[list[float] | None] = [None] * len(batch)
            for item in items:
                if not isinstance(item, dict) or type(item.get("index")) is not int or not 0 <= item["index"] < len(batch):
                    raise NimResponseError("NVIDIA API returned invalid embedding index", self.last_metadata.status_code)
                vector = item.get("embedding")
                if ordered[item["index"]] is not None or not isinstance(vector, list) or not vector or any(type(v) not in (int, float) for v in vector):
                    raise NimResponseError("NVIDIA API returned invalid embedding", self.last_metadata.status_code)
                if dimension is not None and len(vector) != dimension:
                    raise NimResponseError("NVIDIA API returned inconsistent embedding dimensions", self.last_metadata.status_code)
                dimension = len(vector)
                ordered[item["index"]] = vector
            if any(v is None for v in ordered):
                raise NimResponseError("NVIDIA API returned incomplete embeddings", self.last_metadata.status_code)
            vectors.extend(ordered)
        return vectors

    def rerank(self, query: str, passages: list[str], model: str | None = None) -> list[tuple[int, float]]:
        if not isinstance(query, str) or not isinstance(passages, list) or any(not isinstance(p, str) for p in passages):
            raise ValueError("query and passages must be strings")
        if not passages:
            return []
        model_id = model or self.settings.reranking_model
        if not model_id:
            raise ValueError("reranking model is required")
        url = self.settings.reranking_url.rstrip("/") + "/" + self._model_path(model_id) + "/reranking"
        data = self._request("POST", url, {
            "model": model_id, "query": {"text": query}, "passages": [{"text": p} for p in passages]
        })
        rankings = data.get("rankings")
        if not isinstance(rankings, list) or len(rankings) != len(passages):
            raise NimResponseError("NVIDIA API returned invalid ranking count", self.last_metadata.status_code)
        scores = []
        seen = set()
        for item in rankings:
            if not isinstance(item, dict) or type(item.get("index")) is not int or not 0 <= item["index"] < len(passages) or item["index"] in seen or type(item.get("logit")) not in (int, float):
                raise NimResponseError("NVIDIA API returned invalid ranking", self.last_metadata.status_code)
            seen.add(item["index"])
            scores.append((item["index"], float(item["logit"])))
        return sorted(scores, key=lambda pair: pair[1], reverse=True)

    def ocr(self, image_bytes: bytes, mime: str, model: str | None = None) -> list[tuple[str, float, list[dict]]]:
        if not isinstance(image_bytes, bytes) or not image_bytes or not isinstance(mime, str) or not re.fullmatch(r"image/[A-Za-z0-9.+-]+", mime):
            raise ValueError("nonempty image bytes and an image MIME type are required")
        model_id = self._model_path(model or self.settings.ocr_model)
        url = self.settings.cv_url.rstrip("/") + "/" + model_id
        image_url = f"data:{mime};base64,{base64.b64encode(image_bytes).decode('ascii')}"
        data = self._request("POST", url, {"input": [{"type": "image_url", "url": image_url}]})
        items = data.get("data")
        if not isinstance(items, list) or len(items) != 1 or not isinstance(items[0], dict) or type(items[0].get("index")) is not int or items[0]["index"] != 0:
            raise NimResponseError("NVIDIA API returned invalid OCR response", self.last_metadata.status_code)
        detections = items[0].get("text_detections")
        if not isinstance(detections, list):
            raise NimResponseError("NVIDIA API returned invalid OCR detections", self.last_metadata.status_code)
        result = []
        for detection in detections:
            if not isinstance(detection, dict):
                raise NimResponseError("NVIDIA API returned invalid OCR detection", self.last_metadata.status_code)
            prediction = detection.get("text_prediction")
            box = detection.get("bounding_box")
            if not isinstance(prediction, dict) or not isinstance(prediction.get("text"), str) or type(prediction.get("confidence")) not in (int, float) or not isinstance(box, dict):
                raise NimResponseError("NVIDIA API returned invalid OCR detection", self.last_metadata.status_code)
            points = box.get("points")
            if not isinstance(points, list) or not points or any(not isinstance(point, dict) or type(point.get("x")) not in (int, float) or type(point.get("y")) not in (int, float) for point in points):
                raise NimResponseError("NVIDIA API returned invalid OCR bounding box", self.last_metadata.status_code)
            result.append((prediction["text"], float(prediction["confidence"]), points))
        return result

    def chat(self, messages: list[dict], model: str | None = None, temperature: float = 0.0, max_tokens: int = 1024, stream: bool = False) -> ChatResult | Iterator[str]:
        if stream:
            return self.chat_stream(messages, model, temperature, max_tokens)
        body = self._chat_body(messages, model, temperature, max_tokens, False)
        data = self._request("POST", self._url("/chat/completions"), body)
        try:
            choice = data["choices"][0]
            content = choice["message"]["content"]
            finish_reason = choice.get("finish_reason")
            if finish_reason is not None and not isinstance(finish_reason, str):
                raise TypeError
            details = self.last_metadata.usage.get("completion_tokens_details") or {}
            if not isinstance(details, dict):
                raise TypeError
            reasoning_tokens = details.get("reasoning_tokens", 0)
            if type(reasoning_tokens) is not int or reasoning_tokens < 0:
                raise TypeError
        except (KeyError, IndexError, TypeError):
            raise NimResponseError("NVIDIA API returned invalid chat response", self.last_metadata.status_code) from None
        if finish_reason == "length":
            raise NimTokenBudgetError("NVIDIA API token budget exhausted", self.last_metadata.status_code)
        if not isinstance(content, str):
            raise NimResponseError("NVIDIA API returned invalid chat response", self.last_metadata.status_code)
        return ChatResult(content, self.last_metadata.usage, self.last_metadata, finish_reason, reasoning_tokens)

    def _chat_body(self, messages: list[dict], model: str | None, temperature: float, max_tokens: int, stream: bool) -> dict:
        model_id = model or self.settings.llm_model
        if not model_id or not isinstance(messages, list) or not messages or any(not isinstance(m, dict) or not isinstance(m.get("role"), str) or not isinstance(m.get("content"), str) for m in messages) or max_tokens <= 0:
            raise ValueError("model, messages with role/content, and positive max_tokens are required")
        return {"model": model_id, "messages": messages, "temperature": temperature, "max_tokens": max_tokens, "stream": stream}

    def chat_stream(self, messages: list[dict], model: str | None = None, temperature: float = 0.0, max_tokens: int = 1024) -> Iterator[str]:
        body = self._chat_body(messages, model, temperature, max_tokens, True)
        start = time.monotonic()
        emitted = False
        exhausted = False
        for attempt in range(self.settings.max_retries + 1):
            try:
                with self._client.stream("POST", self._url("/chat/completions"), headers=self._headers(), json=body, timeout=self.settings.timeout) as response:
                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, response.status_code)
                    if response.is_error:
                        if (response.status_code == 429 or response.status_code >= 500) and attempt < self.settings.max_retries:
                            time.sleep(self._delay(attempt, response.headers.get("Retry-After"), response.status_code))
                            continue
                        raise self._error(response)
                    for line in response.iter_lines():
                        if not line.startswith("data:"):
                            continue
                        payload = line[5:].strip()
                        if payload == "[DONE]":
                            if exhausted:
                                raise NimTokenBudgetError("NVIDIA API token budget exhausted", response.status_code)
                            return
                        try:
                            event = json.loads(payload)
                            choices = event["choices"]
                            if not isinstance(choices, list):
                                raise TypeError
                            delta = choices[0]["delta"].get("content") if choices else None
                            if choices and choices[0].get("finish_reason") == "length":
                                exhausted = True
                            if delta is not None and not isinstance(delta, str):
                                raise TypeError
                            usage = event.get("usage")
                            if usage is not None:
                                if not isinstance(usage, dict):
                                    raise TypeError
                                self.last_metadata = RequestMetadata(time.monotonic() - start, usage, response.status_code)
                        except (ValueError, KeyError, IndexError, TypeError, AttributeError):
                            raise NimResponseError("NVIDIA API returned invalid chat stream", response.status_code) from None
                        if delta:
                            emitted = True
                            yield delta
                    if exhausted:
                        raise NimTokenBudgetError("NVIDIA API token budget exhausted", response.status_code)
                    return
            except _TRANSIENT:
                if emitted or attempt == self.settings.max_retries:
                    self.last_metadata = RequestMetadata(time.monotonic() - start, {}, None)
                    raise NimUnavailableError("NVIDIA API connection or timeout failure") from None
                time.sleep(self._delay(attempt, None))
        raise AssertionError("retry loop exhausted")
