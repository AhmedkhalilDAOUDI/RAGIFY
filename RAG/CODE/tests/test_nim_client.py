import base64
import json
import sys

import httpx
import pytest
import respx

from backend.nim import (
    NimAuthError, NimClient, NimRateLimitError, NimResponseError, NimSettings,
    NimTokenBudgetError, NimUnavailableError,
)


KEY = "sensitive-test-key"
BASE = "https://integrate.api.nvidia.com/v1"
RERANK = "https://ai.api.nvidia.com/v1/retrieval/nvidia/nemotron-3.5-rerank-1b/reranking"


def settings(**overrides):
    return NimSettings(api_key=KEY, llm_model="llm", embedding_model="embed", reranking_model="rerank", **overrides)


def test_settings_redaction_and_env(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", KEY)
    monkeypatch.setenv("NVIDIA_RERANKING_URL", "https://example.test/retrieval")
    monkeypatch.setenv("NVIDIA_CV_URL", "https://example.test/cv")
    monkeypatch.setenv("NVIDIA_OCR_MODEL", "vendor/ocr")
    monkeypatch.setenv("NVIDIA_MAX_RETRY_DELAY", "2.5")
    configured = NimSettings.from_env()
    assert configured.api_key == KEY
    assert configured.reranking_url == "https://example.test/retrieval"
    assert configured.cv_url == "https://example.test/cv" and configured.ocr_model == "vendor/ocr"
    assert configured.max_retry_delay == 2.5
    assert KEY not in repr(configured) and KEY not in str(configured)
    monkeypatch.delenv("NVIDIA_API_KEY")
    with pytest.raises(ValueError) as exc:
        NimSettings.from_env()
    assert KEY not in str(exc.value)


@respx.mock
def test_models_chat_usage_and_metadata():
    respx.get(BASE + "/models").mock(return_value=httpx.Response(200, json={"data": [{"id": "a"}, {"id": "b"}]}))
    route = respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={"choices": [{"message": {"content": "hello"}}], "usage": {"total_tokens": 4}}))
    with NimClient(settings()) as client:
        assert client.list_models() == ["a", "b"]
        result = client.chat([{"role": "user", "content": "hi"}])
        assert result.text == "hello"
        assert result.usage == {"total_tokens": 4}
        assert result.metadata.latency_seconds >= 0
        assert result.metadata.status_code == 200
        assert route.calls[0].request.headers["Authorization"] == "Bearer " + KEY
        assert route.calls[0].request.content and b'"stream":false' in route.calls[0].request.content


@respx.mock
def test_embedding_batching_order_and_dimensions():
    route = respx.post(BASE + "/embeddings")
    route.side_effect = [
        httpx.Response(200, json={"data": [{"index": 1, "embedding": [3.0, 4.0]}, {"index": 0, "embedding": [1.0, 2.0]}]}),
        httpx.Response(200, json={"data": [{"index": 0, "embedding": [5.0, 6.0]}]}),
    ]
    with NimClient(settings(batch_size=2)) as client:
        assert client.embed(["a", "b", "c"], "passage") == [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
        assert len(route.calls) == 2
        assert b'"input_type":"passage"' in route.calls[0].request.content
        assert b'"truncate":"END"' in route.calls[0].request.content
        assert b'"encoding_format":"float"' in route.calls[0].request.content


@respx.mock
def test_embedding_shape_failures():
    route = respx.post(BASE + "/embeddings")
    route.mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "embedding": [1]}, {"index": 1, "embedding": [1, 2]}]}))
    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="dimensions"):
        client.embed(["a", "b"], "query")
    route.mock(return_value=httpx.Response(200, json={"data": []}))
    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="count"):
        client.embed(["a"], "query")


@respx.mock
def test_rerank_original_indices_and_scores():
    route = respx.post(RERANK).mock(return_value=httpx.Response(200, json={"rankings": [{"index": 1, "logit": -0.5}, {"index": 0, "logit": 2.3}]}))
    with NimClient(settings()) as client:
        assert client.rerank("question", ["good", "bad"], "nvidia/nemotron-3.5-rerank-1b") == [(0, 2.3), (1, -0.5)]
        assert b'"query":{"text":"question"}' in route.calls[0].request.content


@respx.mock
def test_rerank_base_url_override_and_model_path():
    route = respx.post("https://example.test/retrieval/vendor/custom/reranking").mock(
        return_value=httpx.Response(200, json={"rankings": [{"index": 0, "logit": 1}]})
    )
    with NimClient(settings(reranking_url="https://example.test/retrieval/")) as client:
        assert client.rerank("q", ["p"], "vendor/custom") == [(0, 1.0)]
        assert route.called
        with pytest.raises(ValueError, match="model identifier"):
            client.rerank("q", ["p"], "https://bad.example")


@respx.mock
def test_retry_after_and_no_retry_for_auth(monkeypatch):
    delays = []
    monkeypatch.setattr("backend.nim.client.time.sleep", delays.append)
    route = respx.get(BASE + "/models")
    route.side_effect = [httpx.Response(429, headers={"Retry-After": "2", "X-Error": KEY}), httpx.Response(200, json={"data": []})]
    with NimClient(settings(max_retries=1)) as client:
        assert client.list_models() == []
        assert delays == [2.0]
        assert len(route.calls) == 2
    route.side_effect = None
    route.mock(return_value=httpx.Response(401, text=KEY))
    with NimClient(settings(max_retries=2)) as client, pytest.raises(NimAuthError) as exc:
        client.list_models()
    assert len(route.calls) == 3
    assert KEY not in str(exc.value) and exc.value.status_code == 401
    assert delays == [2.0]


@respx.mock
def test_rate_limit_unavailable_and_malformed_response(monkeypatch):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: None)
    route = respx.get(BASE + "/models")
    route.mock(return_value=httpx.Response(429, text=KEY))
    with NimClient(settings(max_retries=0)) as client, pytest.raises(NimRateLimitError) as exc:
        client.list_models()
    assert KEY not in str(exc.value)
    route.mock(side_effect=httpx.ConnectError(KEY))
    with NimClient(settings(max_retries=0)) as client, pytest.raises(NimUnavailableError) as exc:
        client.list_models()
    assert KEY not in str(exc.value)
    route.mock(return_value=httpx.Response(200, json={"data": ["bad"]}))
    with NimClient(settings()) as client, pytest.raises(NimResponseError):
        client.list_models()


@respx.mock
def test_sse_stream_and_chat_stream_flag():
    events = 'data: {"choices":[{"delta":{"content":"hel"}}]}\n\ndata: {"choices":[{"delta":{"content":"lo"}}]}\n\ndata: {"choices":[{"delta":{}}],"usage":{"total_tokens":2}}\n\ndata: [DONE]\n'
    route = respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, text=events, headers={"content-type": "text/event-stream"}))
    with NimClient(settings()) as client:
        assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == ["hel", "lo"]
        assert client.last_metadata.usage == {"total_tokens": 2}
        assert list(client.chat([{"role": "user", "content": "hi"}], stream=True)) == ["hel", "lo"]
        assert b'"stream":true' in route.calls[0].request.content


@respx.mock
def test_nonretryable_status_and_chat_shape(monkeypatch):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: pytest.fail("unexpected retry"))
    route = respx.post(BASE + "/chat/completions")
    for status in (400, 403, 404):
        route.mock(return_value=httpx.Response(status, text=KEY))
        with NimClient(settings()) as client, pytest.raises(NimResponseError) as exc:
            client.chat([{"role": "user", "content": "hi"}])
        assert exc.value.status_code == status and KEY not in str(exc.value)
    assert len(route.calls) == 3
    route.mock(return_value=httpx.Response(200, json={"choices": []}))
    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="chat response"):
        client.chat([{"role": "user", "content": "hi"}])


@respx.mock
def test_server_retry_and_timeout(monkeypatch):
    delays = []
    monkeypatch.setattr("backend.nim.client.time.sleep", delays.append)
    route = respx.get(BASE + "/models")
    route.side_effect = [httpx.Response(503, text=KEY), httpx.Response(200, json={"data": []})]
    with NimClient(settings(max_retries=1)) as client:
        assert client.list_models() == []
    assert len(delays) == 1 and delays[0] >= 0.5
    route.side_effect = [httpx.ReadTimeout(KEY), httpx.Response(200, json={"data": []})]
    with NimClient(settings(max_retries=1)) as client:
        assert client.list_models() == []
    assert len(delays) == 2


@respx.mock
def test_stream_usage_only_event_and_bad_shape():
    route = respx.post(BASE + "/chat/completions")
    route.mock(return_value=httpx.Response(200, text='data: {"choices":[],"usage":{"total_tokens":1}}\n\ndata: [DONE]\n'))
    with NimClient(settings()) as client:
        assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == []
        assert client.last_metadata.usage == {"total_tokens": 1}
    route.mock(return_value=httpx.Response(200, text='data: {"bad":"shape"}\n'))
    with NimClient(settings()) as client, pytest.raises(NimResponseError, match="chat stream"):
        list(client.chat_stream([{"role": "user", "content": "hi"}]))


@respx.mock
def test_reasoning_chat_exposes_counts_without_reasoning_text():
    secret_reasoning = "private reasoning text"
    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={
        "choices": [{"message": {"content": "answer", "reasoning_content": secret_reasoning},
                     "finish_reason": "stop"}],
        "usage": {"completion_tokens_details": {"reasoning_tokens": 375}},
    }))
    with NimClient(settings()) as client:
        result = client.chat([{"role": "user", "content": "hi"}])
    assert result.text == "answer"
    assert result.finish_reason == "stop" and result.reasoning_tokens == 375
    assert secret_reasoning not in repr(result) and secret_reasoning not in result.text


@respx.mock
def test_reasoning_exhausts_chat_budget():
    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={
        "choices": [{"message": {"content": None, "reasoning_content": "secret"},
                     "finish_reason": "length"}],
        "usage": {"completion_tokens_details": {"reasoning_tokens": 1024}},
    }))
    with NimClient(settings()) as client, pytest.raises(NimTokenBudgetError, match="budget exhausted") as exc:
        client.chat([{"role": "user", "content": "hi"}], max_tokens=1024)
    assert exc.value.status_code == 200 and "secret" not in str(exc.value)
    assert client.last_metadata.usage["completion_tokens_details"]["reasoning_tokens"] == 1024


@respx.mock
def test_stream_ignores_reasoning_and_reports_exhaustion():
    events = ('data: {"choices":[{"delta":{"reasoning_content":"secret"}}]}\n\n'
              'data: {"choices":[{"delta":{},"finish_reason":"length"}]}\n\n'
              'data: {"choices":[],"usage":{"completion_tokens_details":{"reasoning_tokens":8}}}\n\n'
              'data: [DONE]\n')
    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, text=events))
    with NimClient(settings()) as client, pytest.raises(NimTokenBudgetError):
        list(client.chat_stream([{"role": "user", "content": "hi"}]))
    assert client.last_metadata.usage["completion_tokens_details"]["reasoning_tokens"] == 8


@respx.mock
def test_retry_after_cap_and_backoff_cap(monkeypatch):
    sleeps = []
    monkeypatch.setattr("backend.nim.client.time.sleep", sleeps.append)
    route = respx.get(BASE + "/models")
    route.mock(return_value=httpx.Response(429, headers={"Retry-After": "31"}))
    with NimClient(settings(max_retries=1)) as client, pytest.raises(NimRateLimitError) as exc:
        client.list_models()
    assert exc.value.status_code == 429 and not sleeps and len(route.calls) == 1
    route.side_effect = [httpx.Response(503), httpx.Response(200, json={"data": []})]
    with NimClient(settings(max_retries=1, max_retry_delay=0.1)) as client:
        assert client.list_models() == []
    assert sleeps == [0.1]


@respx.mock
def test_stream_retry_after_cap(monkeypatch):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: pytest.fail("unexpected sleep"))
    route = respx.post(BASE + "/chat/completions").mock(
        return_value=httpx.Response(429, headers={"Retry-After": "31"}))
    with NimClient(settings(max_retries=1)) as client, pytest.raises(NimRateLimitError):
        list(client.chat_stream([{"role": "user", "content": "hi"}]))
    assert len(route.calls) == 1


@respx.mock
def test_ocr_request_and_response_shape():
    route = respx.post("https://ai.api.nvidia.com/v1/cv/nvidia/nemotron-ocr-v1").mock(
        return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [
            {"text_prediction": {"text": "Invoice", "confidence": 0.96},
             "bounding_box": {"points": [{"x": 1, "y": 2}, {"x": 3, "y": 4}]}}
        ]}]}))
    with NimClient(settings()) as client:
        result = client.ocr(b"image-data", "image/png")
        assert result == [("Invoice", 0.96, [{"x": 1, "y": 2}, {"x": 3, "y": 4}])]
        assert client.last_metadata.status_code == 200
    body = json.loads(route.calls[0].request.content)
    assert body == {"input": [{"type": "image_url", "url": "data:image/png;base64," + base64.b64encode(b"image-data").decode()}]}


@respx.mock
def test_ocr_override_validation_and_redacted_errors():
    route = respx.post("https://example.test/cv/vendor/ocr").mock(
        return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [
            {"text_prediction": {"text": KEY, "confidence": 0.9}, "bounding_box": {"points": []}}
        ]}]}))
    with NimClient(settings(cv_url="https://example.test/cv/")) as client:
        with pytest.raises(NimResponseError) as exc:
            client.ocr(b"img", "image/jpeg", "vendor/ocr")
        assert route.called and KEY not in str(exc.value)
        with pytest.raises(ValueError):
            client.ocr(b"img", "text/plain")


@respx.mock
def test_discovery_ocr_report_contains_no_image_text(tmp_path, monkeypatch, capsys):
    from scripts.nim_discovery import main

    image = tmp_path / "page.png"
    image.write_bytes(b"image-data")
    monkeypatch.setenv("NVIDIA_API_KEY", KEY)
    monkeypatch.setattr(sys, "argv", ["nim_discovery.py", "--embedding-model", "embed",
                                     "--reranking-model", "nvidia/nemotron-3.5-rerank-1b",
                                     "--llm-model", "llm", "--ocr-image", str(image)])
    respx.get(BASE + "/models").mock(return_value=httpx.Response(200, json={"data": []}))
    respx.post(BASE + "/embeddings").mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "embedding": [1.0]}]}))
    respx.post(RERANK).mock(return_value=httpx.Response(200, json={"rankings": [{"index": 0, "logit": 1.0}]}))
    respx.post(BASE + "/chat/completions").mock(return_value=httpx.Response(200, json={"choices": [{"message": {"content": "hello", "reasoning_content": "secret-reasoning"}, "finish_reason": "stop"}], "usage": {"completion_tokens_details": {"reasoning_tokens": 4}}}))
    respx.post("https://ai.api.nvidia.com/v1/cv/nvidia/nemotron-ocr-v1").mock(return_value=httpx.Response(200, json={"data": [{"index": 0, "text_detections": [{"text_prediction": {"text": "private-document-text", "confidence": 1.0}, "bounding_box": {"points": [{"x": 0, "y": 0}]}}]}]}))
    main()
    output = capsys.readouterr().out
    report = json.loads(output)
    assert all(entry["ok"] for entry in report.values())
    assert report["ocr"]["detection_count"] == 1
    assert report["chat"]["reasoning_tokens"] == 4
    assert report["reranking"]["model_id"] == "nvidia/nemotron-3.5-rerank-1b"
    assert KEY not in output and "private-document-text" not in output and "secret-reasoning" not in output


@respx.mock
@pytest.mark.parametrize("error", [httpx.RemoteProtocolError, httpx.ReadError, httpx.WriteError])
def test_dropped_connections_are_retried(monkeypatch, error):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: None)
    route = respx.get(BASE + "/models")
    route.side_effect = [error(KEY), httpx.Response(200, json={"data": [{"id": "m"}]})]
    with NimClient(settings(max_retries=1)) as client:
        assert client.list_models() == ["m"]
    route.side_effect = error(KEY)
    with NimClient(settings(max_retries=1)) as client, pytest.raises(NimUnavailableError) as exc:
        client.list_models()
    assert KEY not in str(exc.value) and route.call_count == 4


@respx.mock
def test_configuration_errors_are_not_retried(monkeypatch):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: None)
    route = respx.get(BASE + "/models").mock(side_effect=httpx.UnsupportedProtocol("bad"))
    with NimClient(settings(max_retries=3)) as client, pytest.raises(httpx.UnsupportedProtocol):
        client.list_models()
    assert route.call_count == 1


@respx.mock
def test_chat_stream_retries_a_drop_before_any_text(monkeypatch):
    monkeypatch.setattr("backend.nim.client.time.sleep", lambda _: None)
    events = 'data: {"choices":[{"delta":{"content":"ok"}}]}\n\ndata: [DONE]\n'
    route = respx.post(BASE + "/chat/completions")
    route.side_effect = [httpx.RemoteProtocolError("drop"),
                         httpx.Response(200, text=events, headers={"content-type": "text/event-stream"})]
    with NimClient(settings(max_retries=1)) as client:
        assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == ["ok"]
    assert route.call_count == 2
