"""Aggregate 96 human-reviewed fictional outputs; citation presence alone never earns credit."""
import json
from pathlib import Path

import run

HERE = Path(__file__).resolve().parent
REVIEW = HERE / 'review_v1'
FACTUAL = {'fully_correct', 'partial', 'incorrect', 'no_answer', 'technical', 'unresolved', 'not_applicable'}
GROUNDING = {'supported', 'unsupported', 'unresolved', 'not_applicable'}
CITATION = {'complete', 'incomplete', 'unresolved', 'not_applicable'}
CITATION_ISSUES = {'missing_source', 'bad_syntax', 'wrong_source', 'irrelevant_source', 'decorative_marker'}
REFUSAL = {'proper', 'false', 'mixed', 'unresolved', 'not_applicable'}


def read(path):
    return json.loads(path.read_text())


def grade_counts(subset):
    return {'denominator': len(subset),
            'fully_factual': sum(grade['factual'] == 'fully_correct' for _, _, grade in subset),
            'fully_attributed': sum(grade['factual'] == 'fully_correct' and
                                    grade['grounding'] == 'supported' and
                                    grade['citation'] == 'complete' for _, _, grade in subset),
            'partial': sum(grade['factual'] == 'partial' for _, _, grade in subset),
            'incorrect': sum(grade['factual'] == 'incorrect' for _, _, grade in subset),
            'false_refusals': sum(grade['refusal'] == 'false' for _, _, grade in subset),
            'proper_refusals': sum(grade['refusal'] == 'proper' for _, _, grade in subset),
            'missing_source': sum('missing_source' in grade['citation_issues']
                                  for _, _, grade in subset),
            'bad_syntax': sum('bad_syntax' in grade['citation_issues']
                              for _, _, grade in subset),
            'wrong_source': sum('wrong_source' in grade['citation_issues']
                                for _, _, grade in subset),
            'irrelevant_source': sum('irrelevant_source' in grade['citation_issues']
                                     for _, _, grade in subset),
            'decorative_marker': sum('decorative_marker' in grade['citation_issues']
                                     for _, _, grade in subset),
            'technical': sum(grade['factual'] == 'technical' for _, _, grade in subset),
            'unresolved': sum('unresolved' in (grade['factual'], grade['grounding'],
                                               grade['citation'], grade['refusal'])
                              for _, _, grade in subset)}


def main():
    cases, _ = run.validate_lock()
    result = read(HERE/'results'/'aggregate.json')
    metadata = read(REVIEW/'metadata.json')
    key = read(REVIEW/'key.private.json')
    labels = read(REVIEW/'labels.private.json')
    if result['lock_sha256'] != run.sha(run.LOCK) or \
       metadata['aggregate_sha256'] != run.sha(HERE/'results'/'aggregate.json') or \
       labels['lock_sha256'] != run.sha(run.LOCK) or \
       labels['rows_sha256'] != run.sha(REVIEW/'rows.private.json'):
        raise ValueError('Review inputs differ from the sealed run')
    if len(key) != 96 or len(labels['labels']) != 96 or not labels.get('reviewer'):
        raise ValueError('All 96 rows require a named reviewer')
    grades = {}
    for item in labels['labels']:
        blind = item['blind_id']
        if blind not in key or blind in grades or not item.get('reason') or \
           item['factual'] not in FACTUAL or item['grounding'] not in GROUNDING or \
           item['citation'] not in CITATION or item['refusal'] not in REFUSAL:
            raise ValueError('Missing, duplicate or invalid review judgment')
        issues = item.get('citation_issues')
        if not isinstance(issues, list) or len(issues) != len(set(issues)) or \
           not set(issues) <= CITATION_ISSUES or \
           (item['citation'] in ('complete', 'not_applicable') and issues) or \
           (item['citation'] == 'incomplete' and not issues):
            raise ValueError('Citation issues are missing or inconsistent')
        grades[blind] = item
    if set(grades) != set(key):
        raise ValueError('Review is not exhaustive')
    per_arm = {}
    case_by_id = {case['id']: case for case in cases['cases']}
    for arm in run.ARMS:
        rows = []
        for blind, identity in key.items():
            if identity['arm'] != arm:
                continue
            case = case_by_id[identity['case_id']]
            saved = read(HERE/'results'/f"{case['id']}.{arm}.json")
            grade = grades[blind]
            if saved['shape'] == 'technical' and grade['factual'] != 'technical':
                raise ValueError('Technical failure cannot receive a factual grade')
            rows.append((case, saved, grade))
        if len(rows) != 48:
            raise ValueError('Arm denominator changed')
        answerable = [row for row in rows if row[0]['kind'] != 'unsupported']
        unsupported = [row for row in rows if row[0]['kind'] == 'unsupported']
        if len(answerable) != 38 or len(unsupported) != 10:
            raise ValueError('Category denominator changed')
        per_arm[arm] = {'all_answerable': grade_counts(answerable),
                        'multihop': grade_counts([row for row in answerable
                                            if row[0]['kind'] == 'answerable_multihop']),
                        'single_source': grade_counts([row for row in answerable
                                                 if row[0]['kind'] == 'answerable_single']),
                        'unsupported': grade_counts(unsupported),
                        'retrieval_and_latency': result['arms'][arm]}
    output = {'run_lock_sha256': run.sha(run.LOCK),
              'labels_sha256': run.sha(REVIEW/'labels.private.json'),
              'reviewer': labels['reviewer'], 'blinded_to_arm': bool(labels.get('blinded_to_arm')),
              'population': result['population'], 'arms': per_arm,
              'graph_proof': result['graph'],
              'rule': 'Fully attributed requires full factual correctness, shown-source entailment and complete relevant citations; no automatic upgrade from citation presence.'}
    run.atomic(REVIEW/'aggregate.json', output)
    print({'reviewed_rows': 96, 'answerable_per_arm': 38, 'unsupported_per_arm': 10,
           'unresolved': {arm: per_arm[arm]['all_answerable']['unresolved'] +
                          per_arm[arm]['unsupported']['unresolved'] for arm in run.ARMS}})


if __name__ == '__main__':
    main()
