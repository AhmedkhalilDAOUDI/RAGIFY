"""Grounded NIM generation, with source and token accounting."""

from dataclasses import dataclass
import re
import time
from typing import Iterator

from backend.nim.client import NimResponseError, NimTokenBudgetError

from .citations import CitationResult, parse_citations
from .context import ContextResult, Dropped, Source, build_context
from .prompts import INSUFFICIENT_EVIDENCE, PROMPT_VERSION, grounded_messages


@dataclass(frozen=True)
class GenerationSettings:
    context_token_budget: int = 4096
    # The answer model reasons before it writes; 1,024 / 2,048 ran out on real questions. These match the
    # MultiHop-RAG runs (131/200), so the product answers under the setting it was measured with.
    max_tokens: int = 4096
    retry_max_tokens: int = 8192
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


def _abstains(text: str) -> bool:
    # models vary the token's case or replace the underscore; the abstention is the same
    return bool(re.match(r"\s*insufficient[_ ]evidence\b", text, re.IGNORECASE))


def _result(text: str, context: ContextResult, usage: dict, latency: float, model: str | None,
            failure: str | None = None) -> AnswerResult:
    insufficient = _abstains(text)
    citations = parse_citations(text, context.sources)
    return AnswerResult(citations.text, citations, context.sources, context.dropped, insufficient, usage, latency, PROMPT_VERSION,
                        model, failure)


def _empty(context: ContextResult, model: str | None) -> AnswerResult:
    return _result(f"{INSUFFICIENT_EVIDENCE} Relevant source material is missing.", context, {}, 0.0, model)


_COMMON = {"about", "after", "before", "could", "does", "every", "from", "have", "into", "only",
           "project", "source", "that", "their", "there", "these", "those", "under", "used", "uses",
           "were", "what", "when", "where", "which", "with", "would"}


def _terms(text: str) -> set[str]:
    return {word for word in re.findall(r"\w+", text.casefold()) if len(word) >= 4 and word not in _COMMON}


def _needs_citation_retry(result: AnswerResult) -> bool:
    """Request correction for a visibly uncited sentence or a likely uncited source contribution, never add a citation."""
    if not result.text.strip() or _abstains(result.text):
        return False
    if any(not sentence.cited for sentence in result.citations.sentences):
        return True
    if len(result.sources) < 2:
        return False
    cited = set(result.citations.chunk_ids)
    response = _terms(result.text)
    source_terms = [_terms(source.candidate.text) for source in result.sources]
    for index, source in enumerate(result.sources):
        if source.candidate.chunk_id in cited:
            continue
        other = set().union(*(terms for i, terms in enumerate(source_terms) if i != index))
        if len((source_terms[index] - other) & response) >= 2:
            return True
    return False


def _correction_messages(messages: list[dict[str, str]], text: str) -> list[dict[str, str]]:
    return [*messages, {"role": "assistant", "content": text}, {"role": "user", "content":
        "Check every factual step against the numbered sources. Keep only supported claims. "
        "If one sentence joins facts from separate sources, cite each contributing source with adjacent [1][2]. "
        "Never add a citation to a source that does not support that step. "
        "If a required step is unsupported, answer INSUFFICIENT_EVIDENCE. Return only the revised answer."}]


def _correction_failed(initial: AnswerResult, context: ContextResult, usage: dict, reason: str, start: float,
                       model: str | None) -> AnswerResult:
    """The correction call failed. Keep the first answer only if every sentence already carried a valid citation;
    an answer the correction was meant to repair is reported as a technical failure, never as a success."""
    usage = {**usage, "citation_retry_error": reason}
    if initial.citations.chunk_ids and all(sentence.cited for sentence in initial.citations.sentences):
        return _result(initial.text, context, usage, time.monotonic() - start, model)
    return _result(f"{INSUFFICIENT_EVIDENCE} The model response could not be completed.", context,
                   {**usage, "error": "citation_retry_error"}, time.monotonic() - start, model, failure="citation_retry_error")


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
            initial = _result(result.text, context, usage, time.monotonic() - start, model)
            if not _needs_citation_retry(initial):
                return initial
            try:
                revised = client.chat(_correction_messages(messages, initial.text), model=model,
                                      max_tokens=settings.retry_max_tokens)
            except NimResponseError as exc:
                return _correction_failed(initial, context, usage, type(exc).__name__, start, model)
            if not revised.text.strip():
                return _correction_failed(initial, context, usage, "empty_response", start, model)
            return _result(revised.text, context, {**revised.usage, "reasoning_tokens": revised.reasoning_tokens,
                                                  "citation_retry": True}, time.monotonic() - start, model)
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
            initial = _result("".join(deltas), context, usage, time.monotonic() - start, model)
            if _needs_citation_retry(initial):
                yield StreamReset("citation_retry")
                revised: list[str] = []
                try:
                    for delta in client.chat_stream(_correction_messages(messages, initial.text), model=model,
                                                    max_tokens=settings.retry_max_tokens):
                        revised.append(delta)
                        yield delta
                    if not "".join(revised).strip():
                        yield _correction_failed(initial, context, usage, "empty_response", start, model)
                        return
                    metadata = client.last_metadata
                    retry_usage = dict(metadata.usage) if metadata else {}
                    retry_details = retry_usage.get("completion_tokens_details") or {}
                    retry_usage["reasoning_tokens"] = retry_details.get("reasoning_tokens", 0)
                    retry_usage["citation_retry"] = True
                    yield _result("".join(revised), context, retry_usage, time.monotonic() - start, model)
                except NimResponseError as exc:
                    if revised:
                        yield StreamReset("citation_retry_error")
                    yield _correction_failed(initial, context, usage, type(exc).__name__, start, model)
                return
            yield initial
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
