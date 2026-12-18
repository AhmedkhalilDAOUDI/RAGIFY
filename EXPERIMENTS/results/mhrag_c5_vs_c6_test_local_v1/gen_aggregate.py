"""Aggregate gen.py output: answer accuracy (300 answerable), abstention on 100 null questions, citations, C6 vs C5.

Scoring is the product's evaluation.report.generation_metrics (reference answer contained in the reply; yes/no gold
compared with the first yes/no word). Technical failures (evaluation.report.technical_failure, or a pipeline error row)
are counted on their own, never as refusals; for accuracy they count as wrong, as the protocol specifies.
Paired test: exact two-sided McNemar on answerable accuracy and on null-question correct abstention.
Usage: python gen_aggregate.py <gen dir>   (writes gen_aggregate.json there; no model calls)
"""
from collections import defaultdict
from math import comb
from pathlib import Path
import json, statistics, sys

repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import generation_metrics, technical_failure

run = Path(sys.argv[1])
_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
last = {}
for r in map(json.loads, (run / 'raw.jsonl').read_text().splitlines()):
    last[(r['qid'], r['mode'])] = r
cfg = json.loads((run / 'config.json').read_text())
MODES = cfg['modes']
qids = sorted({q for q, _ in last})


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


arms, per = {}, defaultdict(dict)
for m in MODES:
    tf, pipe_err, refus = defaultdict(int), 0, 0
    for q in qids:
        r = last.get((q, m))
        if r is None:
            continue
        if 'error' in r:
            pipe_err += 1; per[m][q] = dict(accuracy=0 if qm[q].type != 'null_query' else None, correct_abstention=0 if qm[q].type == 'null_query' else None, tf=r['error'])
            continue
        g = generation_metrics(r, qm[q], doc_map); f = technical_failure(r)
        if f:
            tf[f] += 1
        per[m][q] = dict(g, tf=f)
    ans = [per[m][q] for q in qids if q in per[m] and qm[q].type != 'null_query']
    nul = [per[m][q] for q in qids if q in per[m] and qm[q].type == 'null_query']
    cp = [x['citation_precision'] for x in ans if x.get('citation_precision') is not None]
    cr = [x['citation_recall'] for x in ans if x.get('citation_recall') is not None]
    by_type = defaultdict(list)
    for q in qids:
        if q in per[m] and qm[q].type != 'null_query':
            by_type[qm[q].type].append(per[m][q]['accuracy'])
    arms[m] = dict(
        answerable=dict(n=len(ans), correct=sum(x['accuracy'] for x in ans),
                        refusals=sum(bool(x.get('false_abstention')) for x in ans),
                        technical_failures=sum(bool(x['tf']) for x in ans)),
        null=dict(n=len(nul), correct_abstentions=sum(x['correct_abstention'] for x in nul),
                  technical_failures=sum(bool(x['tf']) for x in nul)),
        technical_failures_by_kind=dict(tf), pipeline_error_rows=pipe_err,
        citation_precision_mean=round(statistics.mean(cp), 4) if cp else None, citation_precision_n=len(cp),
        citation_recall_mean=round(statistics.mean(cr), 4) if cr else None, citation_recall_n=len(cr),
        accuracy_by_type={t: dict(n=len(v), correct=sum(v)) for t, v in sorted(by_type.items())})

c5, c6 = 'hybrid_rerank', 'graphrag'
both = [q for q in qids if q in per[c5] and q in per[c6]]
pa = [q for q in both if qm[q].type != 'null_query']
pn = [q for q in both if qm[q].type == 'null_query']
b = sum(per[c6][q]['accuracy'] == 1 and per[c5][q]['accuracy'] == 0 for q in pa)
c = sum(per[c6][q]['accuracy'] == 0 and per[c5][q]['accuracy'] == 1 for q in pa)
bn = sum(per[c6][q]['correct_abstention'] == 1 and per[c5][q]['correct_abstention'] == 0 for q in pn)
cn = sum(per[c6][q]['correct_abstention'] == 0 and per[c5][q]['correct_abstention'] == 1 for q in pn)
out = dict(questions=len(qids), models=cfg['models'], arms=arms,
           paired=dict(answerable=dict(n=len(pa), c6_only_correct=b, c5_only_correct=c, mcnemar_exact_p=round(mcnemar(b, c), 4)),
                       null=dict(n=len(pn), c6_only_abstained=bn, c5_only_abstained=cn, mcnemar_exact_p=round(mcnemar(bn, cn), 4))),
           note='technical failures count as wrong for accuracy and are reported separately; refusals are INSUFFICIENT_EVIDENCE '
                'answers without a technical failure')
(run / 'gen_aggregate.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
