"""Compare a filled audit_sheet.csv with the auto-scorer and unblind C5 vs C6 on the audited items.

Usage, from the repository root:
  python EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/human_audit/compare_audit.py <filled.csv> [--out <file.json>]
Reads human_audit_key/key.json. Prints a JSON report; writes it to --out if given (refuses to overwrite).
"Agreement" compares the four labels exactly; "agreement_pass_fail" collapses them to pass (correct, proper_refusal)
versus fail (wrong, bad_refusal), the distinction the auto-scorer is built to make.
"""
from collections import Counter, defaultdict
from pathlib import Path
import argparse, csv, json, sys

LABELS = {'correct', 'wrong', 'proper_refusal', 'bad_refusal'}
PASS = {'correct', 'proper_refusal'}
KEY = Path(__file__).resolve().parent.parent / 'human_audit_key/key.json'

ap = argparse.ArgumentParser()
ap.add_argument('sheet')
ap.add_argument('--out')
args = ap.parse_args()
key = json.loads(KEY.read_text())['items']
rows = {r['item_id'].strip(): r for r in csv.DictReader(open(args.sheet, newline='', encoding='utf-8-sig'))}

problems = [f'{i}: missing' for i in key if i not in rows]
problems += [f'{i}: not in key' for i in rows if i not in key]
for i, r in rows.items():
    v = (r.get('human_verdict') or '').strip().lower()
    if i in key and v not in LABELS:
        problems.append(f'{i}: human_verdict {v!r} is not one of {sorted(LABELS)}')
if problems:
    sys.exit('Sheet not ready:\n  ' + '\n  '.join(problems))

items = []
for i, k in sorted(key.items()):
    h = rows[i]['human_verdict'].strip().lower()
    items.append(dict(item=i, type=k['question_type'].replace('_query', ''), condition=k['condition'], human=h,
                      auto=k['auto_verdict'], technical_failure=k['technical_failure'], notes=rows[i].get('notes', '').strip()))


def rate(xs, f):
    return dict(agree=sum(map(f, xs)), n=len(xs), rate=round(sum(map(f, xs)) / len(xs), 3) if xs else None)


exact = lambda x: x['human'] == x['auto']  # noqa: E731
pf = lambda x: (x['human'] in PASS) == (x['auto'] in PASS)  # noqa: E731
by_type = defaultdict(list)
for x in items:
    by_type[x['type']].append(x)

arms = {}
for c in ('C5', 'C6'):
    xs = [x for x in items if x['condition'] == c]
    arms[c] = dict(n=len(xs),
                   human=dict(Counter(x['human'] for x in xs)), auto=dict(Counter(x['auto'] for x in xs)),
                   human_pass=sum(x['human'] in PASS for x in xs), auto_pass=sum(x['auto'] in PASS for x in xs),
                   by_type={t: dict(n=sum(x['type'] == t for x in xs),
                                    human_pass=sum(x['type'] == t and x['human'] in PASS for x in xs),
                                    auto_pass=sum(x['type'] == t and x['auto'] in PASS for x in xs)) for t in sorted(by_type)})

report = dict(
    items=len(items),
    agreement=rate(items, exact), agreement_pass_fail=rate(items, pf),
    by_type={t: dict(exact=rate(xs, exact), pass_fail=rate(xs, pf)) for t, xs in sorted(by_type.items())},
    confusion_human_vs_auto={f'{h} / {a}': n for (h, a), n in sorted(Counter((x['human'], x['auto']) for x in items).items())},
    discrepancies=[x for x in items if not exact(x)],
    unblinded=arms,
    note='One answer per question, 25 per arm, so C5 and C6 answered different questions here: the arm counts are '
         'unpaired and too small for a significance test; they check the auto-scorer, not the arms.')
text = json.dumps(report, indent=1)
print(text)
if args.out:
    out = Path(args.out)
    if out.exists():
        sys.exit(f'{out} exists; not overwriting')
    out.write_text(text + '\n')
