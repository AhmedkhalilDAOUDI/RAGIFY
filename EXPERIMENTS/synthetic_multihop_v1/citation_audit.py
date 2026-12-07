"""Offline diagnostic aliases for saved pilot citations; never changes scoring."""
from collections import Counter
import json
from pathlib import Path
import re

import compare

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'review_v1'
DEST = HERE / 'citation_audit_v1'
ALIAS = re.compile(r'\[\s*n\s*=?\s*(\d+)\s*\]', re.I)


def inspect(row):
    shown = {source['number']: source['doc'] for source in row['shown_sources']}
    alias_numbers = [int(match) for match in ALIAS.findall(row['response'])]
    alias_docs = {shown[n] for n in alias_numbers if n in shown}
    raw_docs = set(row['cited_docs'])
    gold = set(row['reference_docs'])
    return {'alias_present': bool(alias_numbers),
            'alias_in_range': all(n in shown for n in alias_numbers),
            'raw_cited_docs': sorted(raw_docs),
            'diagnostic_cited_docs': sorted(raw_docs | alias_docs),
            'alias_new_gold': bool((alias_docs - raw_docs) & gold),
            'alias_non_gold': bool(alias_docs - gold),
            'raw_full_gold': bool(gold) and gold <= raw_docs,
            'diagnostic_full_gold': bool(gold) and gold <= raw_docs | alias_docs,
            'diagnostic_gold_count': len(gold & (raw_docs | alias_docs))}


def main():
    compare.validate_lock()
    rows = json.loads((SOURCE/'rows.private.json').read_text())
    key = json.loads((SOURCE/'key.private.json').read_text())
    judgments = json.loads((SOURCE/'codex_judgments.private.json').read_text())
    grades = {item['blind_id']: item for item in judgments['labels']}
    if len(rows) != 24 or len(key) != 24 or len(grades) != 24:
        raise ValueError('Pilot review is incomplete')
    details = []
    tally = Counter()
    for row in rows:
        diag = inspect(row)
        identity = key[row['blind_id']]
        details.append({'case_id': identity['case_id'], 'arm': identity['arm'],
                        'kind': row['kind'], 'factual': grades[row['blind_id']]['factual'], **diag})
        if row['kind'] == 'answerable':
            tally['answerable_outputs'] += 1
            for field in ('alias_present', 'alias_in_range', 'alias_new_gold', 'alias_non_gold'):
                if field == 'alias_in_range' and not diag['alias_present']:
                    continue
                tally[field] += bool(diag[field])
            if grades[row['blind_id']]['factual'] == 'fully_correct':
                tally['factually_complete'] += 1
                tally['factually_complete_alias'] += diag['alias_present']
                tally['factually_complete_raw_both'] += diag['raw_full_gold']
                tally['factually_complete_diagnostic_both'] += diag['diagnostic_full_gold']
                tally['factually_complete_diagnostic_one'] += diag['diagnostic_gold_count'] == 1
    if tally['answerable_outputs'] != 16 or tally['factually_complete'] != 9:
        raise ValueError('Pilot counts changed')
    DEST.mkdir(mode=0o700, exist_ok=True)
    compare.atomic(DEST/'details.private.json', sorted(details, key=lambda item:(item['case_id'], item['arm'])))
    compare.atomic(DEST/'aggregate.json', {'run_lock_sha256': compare.sha(compare.LOCK),
        'saved_result_sha256': compare.sha(HERE/'results'/'aggregate.json'),
        'review_sha256': compare.sha(SOURCE/'codex_judgments.private.json'),
        'counts': dict(tally),
        'interpretation': 'Aliases are diagnostic only; product citation syntax and original pilot scores are unchanged.'})
    print(dict(tally))


if __name__ == '__main__':
    main()
