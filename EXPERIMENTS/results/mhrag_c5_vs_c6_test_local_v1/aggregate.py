"""Aggregate a run.py directory: aggregate.json, paired_stats.json, graph_traces.jsonl, run_manifest.json.

Metrics come from the product's evaluation code (report.retrieval_metrics: document level, first occurrence of each
article, gold = evidence URLs) and evaluation/stats.py (bootstrap 10,000, paired sign-flip 10,000, Holm), seed 20261202.
The last row per (qid, mode) counts; a mode whose last row is an error is a technical failure for that question.
Paired statistics use questions where both C5 and C6 succeeded.
Holm families (stated because this run cannot join the protocol's 4-test family, whose other arms used hosted models):
  overall: C6 - C5 on the two primary metrics, Recall@8 and nDCG@8 (2 tests); Hit@8 and MRR@8 are reported unadjusted;
  per type: for each metric, C6 - C5 across the 3 question types (3 tests).
Usage: python aggregate.py <run dir>   (writes into <run dir>; no model calls)
"""
from collections import defaultdict
from pathlib import Path
import json, statistics, sys, time

repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import SEED, retrieval_metrics
from evaluation.stats import bootstrap_ci, holm_bonferroni, paired_bootstrap_diff, paired_randomization_test

run = Path(sys.argv[1])
cfg = json.loads((run / 'config.json').read_text())
_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
rows = [json.loads(l) for l in (run / 'raw.jsonl').read_text().splitlines()]
last = {}
for r in rows:
    last[(r['qid'], r['mode'])] = r
qids = sorted({q for q, _ in last})
assert len(qids) == cfg['queries'], (len(qids), cfg['queries'])
METRICS = ('recall@8', 'ndcg@8', 'hit@8', 'mrr')
r3 = lambda x: None if x is None else round(x, 4)

ok, failures, met = defaultdict(set), defaultdict(list), defaultdict(dict)
for (q, m), r in last.items():
    if 'error' in r:
        failures[m].append(dict(qid=q, technical_failure=r['error'], detail=r.get('detail')))
    else:
        ok[m].add(q)
        met[m][q] = retrieval_metrics(r, set(qm[q].evidence_urls), doc_map)

agg = dict(split=cfg['split'], questions=len(qids), metric_note='document level; mrr = MRR@8 (rankings hold 8 results)',
           arms={})
for m in cfg['modes']:
    a = dict(n=len(ok[m]), technical_failures=len(failures[m]))
    for k in METRICS:
        v = [met[m][q][k] for q in sorted(ok[m])]
        lo, hi = bootstrap_ci(v, seed=SEED)
        a[k] = dict(mean=r3(statistics.mean(v)) if v else None, ci95=[r3(lo), r3(hi)])
    by_type = defaultdict(list)
    for q in ok[m]:
        by_type[qm[q].type].append(met[m][q])
    a['by_type'] = {t: dict(n=len(v), **{k: r3(statistics.mean(x[k] for x in v)) for k in METRICS}) for t, v in sorted(by_type.items())}
    agg['arms'][m] = a
agg['technical_failure_rows'] = {m: failures[m] for m in cfg['modes']}

both = sorted(ok['graphrag'] & ok['hybrid_rerank'])


def paired(qs, k):
    a = [met['graphrag'][q][k] for q in qs]; b = [met['hybrid_rerank'][q][k] for q in qs]
    lo, hi = paired_bootstrap_diff(a, b, seed=SEED)
    d = [x - y for x, y in zip(a, b)]
    return dict(n=len(qs), c6=r3(statistics.mean(a)), c5=r3(statistics.mean(b)), diff=r3(statistics.mean(d)), diff_ci95=[r3(lo), r3(hi)],
                p=r3(paired_randomization_test(a, b, seed=SEED)), c6_better=sum(x > 0 for x in d), c5_better=sum(x < 0 for x in d),
                ties=sum(x == 0 for x in d))


ps = dict(comparison='C6 (graphrag) - C5 (hybrid_rerank), local models', n_pairs=len(both), seed=SEED, resamples=10000,
          test='two-sided paired sign-flip (Monte Carlo, +1 correction); CI = paired percentile bootstrap',
          holm_families=dict(overall='recall@8 and ndcg@8 (2 tests); hit@8 and mrr unadjusted',
                             per_type='per metric, across the 3 question types (3 tests)'),
          overall={k: paired(both, k) for k in METRICS})
hp = holm_bonferroni({k: ps['overall'][k]['p'] for k in ('recall@8', 'ndcg@8')})
for k, v in hp.items():
    ps['overall'][k]['p_holm'] = r3(v)
types = sorted({qm[q].type for q in both})
ps['by_type'] = {t: {k: paired([q for q in both if qm[q].type == t], k) for k in METRICS} for t in types}
for k in METRICS:
    for t, v in holm_bonferroni({t: ps['by_type'][t][k]['p'] for t in types}).items():
        ps['by_type'][t][k]['p_holm'] = r3(v)

# graph traces: what the graph put in C6's top 8 that neither C5 nor hybrid had
url = lambda d: doc_map.get(d, d)
tr, tot = [], defaultdict(int)
for q in both:
    c6, c5 = last[(q, 'graphrag')], last[(q, 'hybrid_rerank')]
    hy = last.get((q, 'hybrid'))
    docs = lambda r: {url(x[1]) for x in r['ranked']} if r and 'error' not in r else set()
    chunks = lambda r: {x[0] for x in r['ranked']} if r and 'error' not in r else set()
    gold = set(qm[q].evidence_urls)
    novel_docs = sorted(docs(c6) - docs(c5) - docs(hy))
    graph_chunks = [x[0] for x in c6['ranked'] if 'graph' in x[2]]
    novel_chunks = [x[0] for x in c6['ranked'] if x[0] not in chunks(c5) | chunks(hy)]
    lost_gold = sorted((docs(c5) & gold) - docs(c6))
    tr.append(dict(qid=q, type=qm[q].type, graph_found=len(c6.get('graph') or []), graph_scored_in_top8=len(graph_chunks),
                   novel_chunks_in_top8=novel_chunks, novel_docs_in_top8=novel_docs,
                   novel_gold_docs=sorted(set(novel_docs) & gold), gold_docs_lost_vs_c5=lost_gold, graph=c6.get('graph')))
    tot['questions'] += 1
    tot['with_novel_doc'] += bool(novel_docs)
    tot['novel_docs'] += len(novel_docs)
    tot['novel_gold_docs'] += len(set(novel_docs) & gold)
    tot['with_novel_gold_doc'] += bool(set(novel_docs) & gold)
    tot['with_gold_doc_lost_vs_c5'] += bool(lost_gold)
    tot['gold_docs_lost_vs_c5'] += len(lost_gold)
    tot['graph_found_sum'] += len(c6.get('graph') or [])
(run / 'graph_traces.jsonl').write_text(''.join(json.dumps(t) + '\n' for t in tr))
ps['graph_effect'] = dict(tot, note='novel = in the C6 top 8 but in neither the C5 nor the hybrid top 8 (document level)')

man = dict(cfg, aggregated=time.strftime('%Y-%m-%dT%H:%M:%S%z'), raw_rows=len(rows),
           first_row_wall_s_total=round(sum(r.get('wall_s', 0) for r in rows), 1),
           files=dict(raw='raw.jsonl', traces='graph_traces.jsonl', aggregate='aggregate.json', paired='paired_stats.json'))
for name, obj in (('aggregate.json', agg), ('paired_stats.json', ps), ('run_manifest.json', man)):
    (run / name).write_text(json.dumps(obj, indent=1, default=str) + '\n')
print(json.dumps(dict(arms={m: {k: agg['arms'][m][k] for k in ('n', 'technical_failures', 'recall@8', 'ndcg@8')} for m in agg['arms']},
                      overall=ps['overall'], graph_effect=ps['graph_effect']), indent=1))
