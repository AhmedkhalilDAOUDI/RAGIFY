"""Score C1 (llm_only) and pair it with the existing C5/C6 answers on the same 400 test_gen questions.

Scoring is identical to ../mhrag_c5_vs_c6_test_local_v1/gen_aggregate.py (evaluation.report.generation_metrics;
technical failures count as wrong and are reported separately). Exact two-sided McNemar on answerable accuracy.
C1's prompt has no INSUFFICIENT_EVIDENCE rule, so its null-question abstention is reported but not tested.
Usage: python aggregate_c1.py   (writes c1_aggregate.json; no model calls)
"""
from collections import defaultdict
from math import comb
from pathlib import Path
import json, sys

HERE = Path(__file__).resolve().parent
repo = HERE.parents[2]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import generation_metrics, technical_failure

_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
last = {}
for f in (HERE / 'test_gen/raw.jsonl', HERE.parent / 'mhrag_c5_vs_c6_test_local_v1/test_gen/raw.jsonl'):
    for r in map(json.loads, f.read_text().splitlines()):
        last[(r['qid'], r['mode'])] = r


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def score(mode):
    out = {}
    for (q, m), r in last.items():
        if m != mode:
            continue
        null = qm[q].type == 'null_query'
        if 'error' in r:
            out[q] = dict(accuracy=None if null else 0, correct_abstention=0 if null else None, tf=r['error']); continue
        out[q] = dict(generation_metrics(r, qm[q], doc_map), tf=technical_failure(r))
    return out


per = {m: score(m) for m in ('llm_only', 'hybrid_rerank', 'graphrag')}
qids = sorted(per['llm_only'])
assert len(qids) == 400 and all(q in per['hybrid_rerank'] and q in per['graphrag'] for q in qids), 'incomplete run'
ans = [q for q in qids if qm[q].type != 'null_query']; nul = [q for q in qids if qm[q].type == 'null_query']
arms = {}
for m, p in per.items():
    by_type = defaultdict(list)
    for q in ans:
        by_type[qm[q].type].append(p[q]['accuracy'])
    arms[m] = dict(answerable_correct=sum(p[q]['accuracy'] for q in ans), answerable_n=len(ans),
                   answerable_technical_failures=sum(bool(p[q]['tf']) for q in ans),
                   null_correct_abstentions=sum(p[q]['correct_abstention'] for q in nul), null_n=len(nul),
                   null_technical_failures=sum(bool(p[q]['tf']) for q in nul),
                   accuracy_by_type={t: f'{sum(v)}/{len(v)}' for t, v in sorted(by_type.items())})
paired = {}
for other in ('hybrid_rerank', 'graphrag'):
    b = sum(per[other][q]['accuracy'] == 1 and per['llm_only'][q]['accuracy'] == 0 for q in ans)
    c = sum(per[other][q]['accuracy'] == 0 and per['llm_only'][q]['accuracy'] == 1 for q in ans)
    paired[f'{other}_vs_llm_only'] = dict(n=len(ans), only_retrieval_correct=b, only_llm_only_correct=c, mcnemar_exact_p=mcnemar(b, c))
# Exploratory (chosen after seeing the results): split by gold-answer form, yes/no vs a named entity.
by_form = {}
for form, sub in (('yes_no', [q for q in ans if qm[q].answer.strip().lower() in ('yes', 'no')]),
                  ('entity', [q for q in ans if qm[q].answer.strip().lower() not in ('yes', 'no')])):
    for other in ('hybrid_rerank', 'graphrag'):
        b = sum(per[other][q]['accuracy'] == 1 and per['llm_only'][q]['accuracy'] == 0 for q in sub)
        c = sum(per[other][q]['accuracy'] == 0 and per['llm_only'][q]['accuracy'] == 1 for q in sub)
        by_form[f'{form}_{other}_vs_llm_only'] = dict(n=len(sub), llm_only_correct=sum(per['llm_only'][q]['accuracy'] for q in sub),
                                                      retrieval_correct=sum(per[other][q]['accuracy'] for q in sub),
                                                      only_retrieval_correct=b, only_llm_only_correct=c, mcnemar_exact_p=mcnemar(b, c))
words = {m: sorted(len(last[(q, m)].get('answer', '').split()) for q in ans) for m in per}
res = dict(questions=len(qids), arms=arms, paired_answerable=paired, exploratory_by_answer_form=by_form,
           median_answer_words={m: w[len(w) // 2] for m, w in words.items()},
           note='technical failures (token budget, transport) count as wrong; C1 prompt has no abstention rule')
(HERE / 'c1_aggregate.json').write_text(json.dumps(res, indent=1) + '\n')
print(json.dumps(res, indent=1))
