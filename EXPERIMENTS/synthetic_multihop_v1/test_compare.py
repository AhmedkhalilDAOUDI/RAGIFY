"""Public synthetic checks; no Neo4j or model endpoint is contacted."""
from collections import Counter
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare


def test_frozen_fixture_has_two_document_bridges():
    data = compare.fixture()
    assert len(data['documents']) == 24
    assert Counter(x['kind'] for x in data['cases']) == {'answerable': 8, 'unsupported': 4}
    docs = {x['id']: x['text'] for x in data['documents']}
    for case in data['cases'][:8]:
        first, second = (docs[x] for x in case['gold_docs'])
        assert case['bridge'] in first and case['bridge'] in second
        assert case['answer'] not in first and case['answer'] in second


def test_deterministic_local_adapter_is_shared():
    client = compare.LocalControlledClient(None)
    a = client.embed(['Blue Quay Lina'], 'query')[0]
    b = client.embed(['Blue Quay Lina'], 'passage')[0]
    assert a == b and len(a) == 128
    assert client.rerank('Blue Quay', ['other text', 'Blue Quay']) == [(1, 2.0), (0, 0.0)]


def test_scoring_distinguishes_retrieval_citation_and_refusal():
    case = compare.fixture()['cases'][0]
    record = {'error': None, 'shape': 'reply', 'answer': '14 May 2023 [1][2]',
              'retrieved_docs': ['p01', 'p02'], 'cited_docs': ['p01', 'p02'],
              'invalid_citation_ids': []}
    assert compare.score_case(case, record)['strict_candidate']
    record['cited_docs'] = ['p02']
    assert not compare.score_case(case, record)['strict_candidate']
    unsupported = compare.fixture()['cases'][-1]
    assert compare.score_case(unsupported, {'error': None, 'shape': 'refusal'})['abstention']
    assert not compare.score_case(unsupported, {'error': 'transport', 'shape': 'technical'})['abstention']


def test_disposable_target_is_required_before_any_write(monkeypatch):
    monkeypatch.delenv('RAGIFY_COMPARE_CONTAINER', raising=False)
    with pytest.raises(RuntimeError):
        compare.verify_disposable_container()


def test_run_lock_rejects_product_code_drift(monkeypatch):
    compare.validate_lock()
    monkeypatch.setattr(compare, 'product_hashes', lambda: {})
    with pytest.raises(ValueError, match='Locked product'):
        compare.validate_lock()


class Response:
    status_code = 200
    def raise_for_status(self): pass
    def json(self):
        return {'choices': [{'message': {'content': 'Fictional answer [1].'},
                             'finish_reason': 'stop'}], 'usage': {'completion_tokens': 4}}


class Http:
    def __init__(self): self.request = None
    def post(self, url, json):
        self.request = (url, json)
        return Response()


def test_chat_uses_only_locked_loopback_endpoint():
    http = Http()
    result = compare.LocalControlledClient(http).chat([{'role': 'user', 'content': 'fictional'}],
                                                       model=compare.MODEL, max_tokens=768)
    assert result.text.endswith('[1].')
    assert http.request[0] == compare.CHAT
    assert http.request[1]['temperature'] == 0 and http.request[1]['stream'] is False
    with pytest.raises(ValueError):
        compare.LocalControlledClient(http).chat([], model='other-model')


def test_rtx_preflight_requires_pinned_ssh_command_before_model_request(monkeypatch):
    calls = []
    def run(args, **_kwargs):
        return SimpleNamespace(stdout='123\n' if args[0].endswith('lsof') else 'ssh -L 11435:other-host:11435')
    monkeypatch.setattr(compare.subprocess, 'run', run)
    class Client:
        def get(self, _url):
            calls.append('model-request')
    with pytest.raises(RuntimeError, match='pinned restricted SSH tunnel'):
        compare.verify_rtx(Client())
    assert not calls
