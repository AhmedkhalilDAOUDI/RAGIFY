"""Score the hand-graded graph audit: precision of entities and relations, and recall on the 20 recall chunks.

Precision = correct / graded, with a Wilson 95% CI; 'generic' is reported apart and counted as not correct.
Recall (estimate, chunks G01-G20) = all extracted items x that chunk's sampled precision / (that + missed items listed),
where missed items are separated by ';'. Usage: python score_graph_audit.py [graded.csv] [recall.csv]  (writes graph_audit_scores.json)
"""
from math import sqrt
from pathlib import Path
import csv, json, sys

HERE = Path(__file__).resolve().parent
sheet = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'graph_audit_sheet.csv'
recall_sheet = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'graph_recall_sheet.csv'
rows = list(csv.DictReader(sheet.open()))
for r in rows:
    r['grade'] = r['grade'].strip().lower()
    assert r['grade'] in ('correct', 'wrong', 'generic', ''), f"{r['item']}: grade must be correct, wrong or generic"


def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 3), round(c + h, 3)]


out = {}
for kind in ('entity', 'relation'):
    g = [r for r in rows if r['kind'] == kind and r['grade']]
    k = sum(r['grade'] == 'correct' for r in g)
    out[kind] = dict(graded=len(g), ungraded=sum(r['kind'] == kind and not r['grade'] for r in rows), correct=k,
                     wrong=sum(r['grade'] == 'wrong' for r in g), generic=sum(r['grade'] == 'generic' for r in g),
                     precision=round(k / len(g), 3) if g else None, precision_ci95=wilson(k, len(g)))
sample = {c['chunk']: c for c in json.loads((HERE / 'sample.json').read_text())['chunks']}
rec = {'entity': [0.0, 0], 'relation': [0.0, 0]}
for r in csv.DictReader(recall_sheet.open()):
    c = sample[r['chunk']]
    for kind, col, total in (('entity', 'missed_entities', 'entities_total'), ('relation', 'missed_relations', 'relations_total')):
        g = [x for x in rows if x['chunk'] == r['chunk'] and x['kind'] == kind and x['grade']]
        if not g:
            continue
        rec[kind][0] += c[total] * sum(x['grade'] == 'correct' for x in g) / len(g)
        rec[kind][1] += len([m for m in r[col].split(';') if m.strip()])
for kind, (found, missed) in rec.items():
    out[kind]['recall_estimate_g01_g20'] = round(found / (found + missed), 3) if found + missed else None
    out[kind]['recall_missed_listed'] = missed
(HERE / 'graph_audit_scores.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
