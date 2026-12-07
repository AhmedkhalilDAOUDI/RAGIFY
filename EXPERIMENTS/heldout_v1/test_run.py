"""Offline harness checks; no held-out retrieval, model call or graph write."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run
import tally_review


def test_frozen_population_and_code_tree_are_known():
    data = run.fixture()
    assert len(data['documents']) == 80 and len(data['cases']) == 48
    assert 'generation/citations.py' in run.product_hashes()
    assert 'generation/generate.py' in run.product_hashes()


def test_required_passage_checks_keep_retrieval_and_shown_context_separate():
    case = {'kind': 'answerable_multihop', 'gold_docs': ['left', 'right']}
    record = {'error': None, 'shape': 'reply', 'retrieved_docs': ['left', 'right'],
              'shown_docs': ['right']}
    score = run.score_case(case, record)
    assert score['top2_full_gold'] and not score['shown_full_gold']
    assert not score['abstention']


def test_unsupported_error_is_not_a_refusal():
    case = {'kind': 'unsupported', 'gold_docs': []}
    assert run.score_case(case, {'error': None, 'shape': 'refusal'})['abstention']
    assert not run.score_case(case, {'error': 'transport', 'shape': 'technical'})['abstention']


def test_disposable_target_must_be_explicit(monkeypatch):
    monkeypatch.delenv('RAGIFY_COMPARE_CONTAINER', raising=False)
    with pytest.raises(RuntimeError, match='Dedicated disposable'):
        run.verify_disposable_container()


def test_sealed_run_rejects_candidate_drift(monkeypatch):
    run.validate_lock()
    monkeypatch.setattr(run, 'product_hashes', lambda: {})
    with pytest.raises(ValueError, match='Locked input, code or runtime changed'):
        run.validate_lock()


def test_factual_credit_and_citation_issues_are_independent():
    def grade(factual, citation, issues):
        return ({}, {}, {'factual': factual, 'grounding': 'supported', 'citation': citation,
                         'citation_issues': issues, 'refusal': 'not_applicable'})
    counts = tally_review.grade_counts([
        grade('fully_correct', 'incomplete', ['missing_source', 'bad_syntax']),
        grade('incorrect', 'complete', []),
        grade('fully_correct', 'complete', []),
    ])
    assert counts['fully_factual'] == 2 and counts['fully_attributed'] == 1
    assert counts['missing_source'] == 1 and counts['bad_syntax'] == 1
