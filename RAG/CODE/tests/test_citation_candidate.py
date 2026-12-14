"""Development-only fictional cases, separate from the frozen held-out suite."""
from types import SimpleNamespace

from backend.nim.client import ChatResult, NimUnavailableError, RequestMetadata
from generation.citations import parse_citations
from generation.context import Candidate, build_context
from generation.generate import GenerationSettings, StreamReset, answer, answer_stream
from generation.prompts import grounded_messages


def source(id, text):
    return Candidate(id, id, id, 1, '', text, {})


def context():
    return build_context([source('a', 'Alpha explains the first step.'),
                          source('b', 'Beta explains the second step.')], 10000).sources


def test_unambiguous_prefixed_aliases_are_bound_and_canonicalized():
    result = parse_citations('Claim [n1][N2]. Another [n=1, n=2].', context())
    assert result.text == 'Claim [1][2]. Another [1][2].'
    assert result.chunk_ids == ['a', 'b'] and result.invalid_numbers == []


def test_ambiguous_or_out_of_range_aliases_never_gain_citation_credit():
    ambiguous = parse_citations('Claim [n1,2].', context())
    assert ambiguous.text == 'Claim [n1,2].' and ambiguous.chunk_ids == []
    invalid = parse_citations('Claim [n1,n9].', context())
    assert invalid.chunk_ids == [] and invalid.invalid_numbers == [9]


def test_code_structured_data_and_links_are_not_rewritten_as_citations():
    text = 'Prose [n1]. Inline `[n2]`.\n```json\n{"source":"[n2]"}\n```\nLink [n2](https://example.test).'
    result = parse_citations(text, context())
    assert result.chunk_ids == ['a']
    assert '`[n2]`' in result.text and '"[n2]"' in result.text
    assert '[n2](https://example.test)' in result.text
    for value in ('{"source":"[n1]"}', 'key: [n1]\nother: [n2]',
                  '- source: [n1]\n- note: [n2]', 'source: [n1]'):
        structured = parse_citations(value, context())
        assert structured.text == value and structured.chunk_ids == []
    numeric = parse_citations('Prose [1]. Inline `[2]`.\n```\n[2]\n```', context())
    assert numeric.chunk_ids == ['a'] and '`[2]`' in numeric.text


def test_shared_prompt_requests_each_supported_step_and_adjacent_citations():
    system = grounded_messages('question', context())[0]['content']
    assert '[1][2]' in system and 'each independently' in system.lower()
    assert 'do not cite' in system.lower()


class Client:
    def __init__(self, replies=(), streams=()):
        self.replies = iter(replies)
        self.streams = iter(streams)
        self.calls = []
        self.settings = SimpleNamespace(llm_model='fictional-dev')
        self.last_metadata = RequestMetadata(0.1, {'completion_tokens': 8}, 200)

    def chat(self, messages, model=None, max_tokens=None):
        self.calls.append((messages, max_tokens))
        return ChatResult(next(self.replies), {'completion_tokens': 8}, self.last_metadata, 'stop', 0)

    def chat_stream(self, messages, model=None, max_tokens=None):
        self.calls.append((messages, max_tokens))
        yield from next(self.streams)


def bridge_sources():
    return [source('a', 'The Oriole plan uses the Birch chip.'),
            source('b', 'The Birch chip support ends in 2040.')]


def test_missing_bridge_citation_gets_one_model_correction_not_auto_filled():
    initial = 'The chip for the Oriole plan ends support in 2040 [2].'
    corrected = 'The chip for the Oriole plan ends support in 2040 [1][2].'
    client = Client([initial, corrected])
    result = answer('When does support end for the chip used by the Oriole plan?',
                    bridge_sources(), client, GenerationSettings(max_tokens=64, retry_max_tokens=96))
    assert len(client.calls) == 2 and result.text == corrected
    assert result.citations.chunk_ids == ['a', 'b']
    assert 'Oriole plan' in client.calls[1][0][-2]['content']


def test_valid_single_source_answer_and_refusal_are_not_retried():
    sources = [source('a', 'The Maple clock rings at noon.'),
               source('b', 'The Willow train arrives at dusk.')]
    client = Client(['The Maple clock rings at noon [1].'])
    result = answer('When does the Maple clock ring?', sources, client, GenerationSettings())
    assert result.citations.chunk_ids == ['a'] and len(client.calls) == 1
    refusal = Client(['INSUFFICIENT_EVIDENCE No relevant source gives a price.'])
    result = answer('What is the price?', sources, refusal, GenerationSettings())
    assert result.insufficient_evidence and len(refusal.calls) == 1


def test_stream_correction_resets_partial_before_revised_answer():
    initial = 'The chip for the Oriole plan ends support in 2040 [2].'
    corrected = 'The chip for the Oriole plan ends support in 2040 [1][2].'
    client = Client(streams=[[initial], [corrected]])
    events = list(answer_stream('When does support end for the chip used by the Oriole plan?',
                                bridge_sources(), client, GenerationSettings(max_tokens=64, retry_max_tokens=96)))
    assert events[0] == initial and StreamReset('citation_retry') in events
    assert events[-1].text == corrected and len(client.calls) == 2


def test_empty_correction_keeps_initial_answer_without_inventing_citations():
    initial = 'The chip for the Oriole plan ends support in 2040 [2].'
    client = Client([initial, ''])
    result = answer('When does support end for the chip used by the Oriole plan?',
                    bridge_sources(), client, GenerationSettings())
    assert result.text == initial and result.citations.chunk_ids == ['b']
    assert result.usage['citation_retry_error'] == 'empty_response'


def test_retry_never_auto_fills_a_source_the_model_still_omits():
    incomplete = 'The chip for the Oriole plan ends support in 2040 [2].'
    client = Client([incomplete, incomplete])
    result = answer('When does support end for the chip used by the Oriole plan?',
                    bridge_sources(), client, GenerationSettings())
    assert len(client.calls) == 2 and result.citations.chunk_ids == ['b']
    assert result.usage['citation_retry'] is True


def test_labelled_lines_with_citations_keep_their_bindings():
    result = parse_citations('Lead: Alpha [1].\nCode: Beta [2].', context())
    assert result.chunk_ids == ['a', 'b'] and result.coverage == 1.0
    alias = parse_citations('Lead: Alpha [n=1].\nCode: Beta [n=2].', context())
    assert alias.chunk_ids == ['a', 'b']


def test_protected_structured_text_reports_no_coverage():
    result = parse_citations('key: [1]\nother: [2]', context())
    assert result.chunk_ids == [] and result.coverage == 0.0


def test_alias_right_after_inline_code_is_bound():
    result = parse_citations('Run `make` [n=1].', context())
    assert result.chunk_ids == ['a'] and result.text == 'Run `make` [1].'


class FailingCorrection(Client):
    def chat(self, messages, model=None, max_tokens=None):
        if self.calls:
            self.calls.append((messages, max_tokens))
            raise NimUnavailableError('down', 503)
        return super().chat(messages, model, max_tokens)

    def chat_stream(self, messages, model=None, max_tokens=None):
        if self.calls:
            self.calls.append((messages, max_tokens))
            raise NimUnavailableError('down', 503)
        return super().chat_stream(messages, model, max_tokens)


def test_outage_while_correcting_an_uncited_answer_is_a_technical_failure():
    sources = [source('a', 'The boiler is serviced every 23 days.')]
    result = answer('How often?', sources, FailingCorrection(['Every 23 days.']), GenerationSettings())
    assert result.failure == 'citation_retry_error' and result.citations.chunk_ids == []
    events = list(answer_stream('How often?', sources, FailingCorrection(streams=[['Every 23 days.']]),
                                GenerationSettings()))
    assert events[-1].failure == 'citation_retry_error'


def test_outage_while_correcting_a_fully_cited_answer_keeps_it():
    initial = 'The chip for the Oriole plan ends support in 2040 [2].'
    result = answer('When?', bridge_sources(), FailingCorrection([initial]), GenerationSettings())
    assert result.failure is None and result.text == initial
    assert result.usage['citation_retry_error'] == 'NimUnavailableError'


def test_yaml_comments_quoted_scalars_reference_definitions_and_fences_earn_no_citation():
    for text in ('ids: [1] # selected IDs\nbackup: [2]', 'ids: [1]\nmessage: "literal [n=2]"',
                 'A fact.\n\n[n=2]: /reference', '```text\nAlpha. Beta [1]. Gamma.\n```'):
        result = parse_citations(text, context())
        assert (result.text, result.chunk_ids, result.coverage) == (text, [], 0.0), text


def test_cited_prose_around_a_fence_still_counts():
    result = parse_citations('Alpha holds [1].\n```\nx [2].\n```\nBeta holds [2].', context())
    assert result.chunk_ids == ['a', 'b']
    assert [s.cited for s in result.sentences] == [True, False, True]
