"""Grounded NIM generation, with source and token accounting."""

from dataclasses import dataclass
import time
from typing import Iterator

from backend.nim.client import NimResponseError, NimTokenBudgetError

from .citations import CitationResult, parse_citations
from .context import ContextResult, Dropped, Source, build_context
from .prompts import INSUFFICIENT_EVIDENCE, PROMPT_VERSION, grounded_messages


@dataclass(frozen=True)
class GenerationSettings:
    context_token_budget: int = 4096
    max_tokens: int = 1024
    retry_max_tokens: int = 2048
    model: str | None = None

    def __post_init__(self) -> None:
        if self.context_token_budget < 0 or self.max_tokens <= 0 or self.retry_max_tokens <= self.max_tokens:
            raise ValueError("invalid generation token budgets")


@dataclass(frozen=True)
class AnswerResult:
    text: str
    citations: CitationResult
    sources: list[Source]
    dropped: list[Dropped]
    insufficient_evidence: bool
    usage: dict
    latency_seconds: float
    prompt_version: str
    model: str | None
    # Set when no real answer was produced for a technical reason ("token_budget", "stream_error").
    # The text still starts with INSUFFICIENT_EVIDENCE for the reader, but it is not an evidence-based abstention.
    failure: str | None = None


@dataclass(frozen=True)
class StreamReset:
    reason: str


def _result(text: str, context: ContextResult, usage: dict, latency: float, model: str | None,
            failure: str | None = None) -> AnswerResult:
    insufficient = text.strip().startswith(INSUFFICIENT_EVIDENCE)
    citations = parse_citations(text, context.sources)
    return AnswerResult(citations.text, citations, context.sources, context.dropped, insufficient, usage, latency, PROMPT_VERSION,
                        model, failure)


def _empty(context: ContextResult, model: str | None) -> AnswerResult:
    return _result(f"{INSUFFICIENT_EVIDENCE} Relevant source material is missing.", context, {}, 0.0, model)


def answer(question: str, candidates: list, client: object, settings: GenerationSettings) -> AnswerResult:
    start = time.monotonic()
    context = build_context(candidates, settings.context_token_budget)
    model = settings.model or client.settings.llm_model
    if not context.sources:
        return _empty(context, model)
    messages = grounded_messages(question, context.sources)
    for max_tokens in (settings.max_tokens, settings.retry_max_tokens):
        try:
            result = client.chat(messages, model=model, max_tokens=max_tokens)
            usage = dict(result.usage)
            usage["reasoning_tokens"] = result.reasoning_tokens
            return _result(result.text, context, usage, time.monotonic() - start, model)
        except NimTokenBudgetError:
            continue
    return _result(f"{INSUFFICIENT_EVIDENCE} The model's answer exceeded the token budget.", context, {"error": "token_budget"},
                   time.monotonic() - start, model, failure="token_budget")


def answer_stream(question: str, candidates: list, client: object, settings: GenerationSettings) -> Iterator[str | StreamReset | AnswerResult]:
    start = time.monotonic()
    context = build_context(candidates, settings.context_token_budget)
    model = settings.model or client.settings.llm_model
    if not context.sources:
        yield _empty(context, model)
        return
    messages = grounded_messages(question, context.sources)
    max_tokens = settings.max_tokens
    for attempt in range(2):
        deltas: list[str] = []
        try:
            for delta in client.chat_stream(messages, model=model, max_tokens=max_tokens):
                deltas.append(delta)
                yield delta
            metadata = client.last_metadata
            usage = dict(metadata.usage) if metadata else {}
            details = usage.get("completion_tokens_details") or {}
            usage["reasoning_tokens"] = details.get("reasoning_tokens", 0)
            yield _result("".join(deltas), context, usage, time.monotonic() - start, model)
            return
        except NimTokenBudgetError:
            reason = "token_budget"
            max_tokens = settings.retry_max_tokens
        except NimResponseError:
            reason = "stream_error"
        if deltas:
            yield StreamReset(reason)
        if attempt == 1:
            message = "The model's answer exceeded the token budget." if reason == "token_budget" else "The model response could not be completed."
            yield _result(f"{INSUFFICIENT_EVIDENCE} {message}", context, {"error": reason}, time.monotonic() - start, model,
                          failure=reason)
