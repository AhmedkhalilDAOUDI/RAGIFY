"""C1-C6 on MultiHop-RAG with local models: retrieval (2,105 test questions) and answers (400 test_gen questions).

Reads this folder's C2/C3/C4 rows and, read only, the existing C1 (../mhrag_c1_llm_only_test_local_v1) and C5/C6
(../mhrag_c5_vs_c6_test_local_v1) rows. Scoring is the product's evaluation.report (retrieval_metrics,
generation_metrics, technical_failure), the same as every earlier aggregate. Technical failures count as wrong.
Paired tests: exact two-sided McNemar on answerable accuracy. The split by gold-answer form is exploratory
(chosen after the C1 results), p-values unadjusted. Usage: python aggregate_c1_c6.py  (writes summary.json)
"""
from math import comb
from pathlib import Path
import json, statistics, sys

HERE = Path(__file__).resolve().parent
repo = HERE.parents[2]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import generation_metrics, retrieval_metrics, technical_failure

_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
ARM = {'llm_only': 'C1', 'dense': 'C2', 'sparse': 'C3', 'hybrid': 'C4', 'hybrid_rerank': 'C5', 'graphrag': 'C6'}
C56 = HERE.parent / 'mhrag_c5_vs_c6_test_local_v1'


def rows(path, modes):
    last = {}
    for r in map(json.loads, path.read_text().splitlines()):
        if r['mode'] in modes:
            last[(r['qid'], r['mode'])] = r
    return last


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


# --- retrieval ---------------------------------------------------------------------------------------------------
ret = {**rows(HERE / 'retrieval/raw.jsonl', ('dense', 'sparse', 'hybrid')),
       **rows(C56 / 'test/raw.jsonl', ('hybrid_rerank', 'graphrag'))}
old_c4 = rows(C56 / 'test/raw.jsonl', ('hybrid',))
retrieval = {}
for m in ('dense', 'sparse', 'hybrid', 'hybrid_rerank', 'graphrag'):
    rs = {q: r for (q, mm), r in ret.items() if mm == m}
    ok = [q for q, r in rs.items() if 'error' not in r]
    met = [retrieval_metrics(rs[q], set(qm[q].evidence_urls), doc_map) for q in ok]
    retrieval[ARM[m]] = dict(n=len(ok), technical_failures=len(rs) - len(ok),
                             **{k: round(statistics.mean(x[k] for x in met), 4) for k in ('recall@8', 'ndcg@8', 'hit@8', 'mrr')})
same = sum([c[0] for c in ret[(q, 'hybrid')]['ranked']] == [c[0] for c in r['ranked']]
           for (q, _), r in old_c4.items() if (q, 'hybrid') in ret and 'error' not in r)
retrieval['C4_reproduces_C5C6_run_hybrid'] = f'{same}/{len(old_c4)} identical top-8 rankings'

# --- answers -----------------------------------------------------------------------------------------------------
gen = {**rows(HERE.parent / 'mhrag_c1_llm_only_test_local_v1/test_gen/raw.jsonl', ('llm_only',)),
       **rows(HERE / 'test_gen/raw.jsonl', ('dense', 'sparse', 'hybrid')),
       **rows(C56 / 'test_gen/raw.jsonl', ('hybrid_rerank', 'graphrag'))}
qids = sorted({q for q, _ in gen})
per = {}
for m, a in ARM.items():
    per[a] = {}
    for q in qids:
        r = gen[(q, m)]; null = qm[q].type == 'null_query'
        if 'error' in r:
            per[a][q] = dict(accuracy=None if null else 0, correct_abstention=0 if null else None, false_abstention=None,
                             transport=1, overflow=0, words=0)
            continue
        g = generation_metrics(r, qm[q], doc_map)
        tf = technical_failure(r)
        per[a][q] = dict(g, transport=int(bool(tf) and tf != 'token_budget'), overflow=int(tf == 'token_budget'), words=len(r['answer'].split()))
assert len(qids) == 400 and all(len(per[a]) == 400 for a in per), 'incomplete run'
ans = [q for q in qids if qm[q].type != 'null_query']; nul = [q for q in qids if qm[q].type == 'null_query']
forms = {'named_entity': [q for q in ans if qm[q].answer.strip().lower() not in ('yes', 'no')],
         'yes_no': [q for q in ans if qm[q].answer.strip().lower() in ('yes', 'no')]}
mean = lambda v: round(statistics.mean(v), 4) if v else None
answers = {}
for a, p in per.items():
    cp = [p[q]['citation_precision'] for q in ans if p[q].get('citation_precision') is not None]
    cr = [p[q]['citation_recall'] for q in ans if p[q].get('citation_recall') is not None]
    answers[a] = dict(
        answerable_correct=sum(p[q]['accuracy'] for q in ans), answerable_n=len(ans),
        by_type={t: sum(p[q]['accuracy'] for q in ans if qm[q].type == t) for t in ('comparison_query', 'inference_query', 'temporal_query')},
        null_correct_refusals=sum(p[q]['correct_abstention'] for q in nul), null_n=len(nul),
        false_refusals_answerable=sum(bool(p[q].get('false_abstention')) for q in ans),
        token_overflows=sum(p[q]['overflow'] for q in qids), transport_errors=sum(p[q]['transport'] for q in qids),
        citation_precision=mean(cp), citation_recall=mean(cr),
        median_words_answerable=statistics.median(p[q]['words'] for q in ans),
        by_form={f: f'{sum(p[q]["accuracy"] for q in s)}/{len(s)}' for f, s in forms.items()})


def pair(x, y, sub):
    b = sum(per[x][q]['accuracy'] == 1 and per[y][q]['accuracy'] == 0 for q in sub)
    c = sum(per[x][q]['accuracy'] == 0 and per[y][q]['accuracy'] == 1 for q in sub)
    return dict(n=len(sub), only_first_correct=b, only_second_correct=c, mcnemar_exact_p=round(mcnemar(b, c), 4))


PAIRS = [('C5', 'C4'), ('C4', 'C2'), ('C4', 'C3'), ('C2', 'C1'), ('C3', 'C1'), ('C4', 'C1'), ('C6', 'C4')]
out = dict(retrieval_test_2105=retrieval, answers_test_gen_400=answers,
           paired_answerable={f'{x} vs {y}': pair(x, y, ans) for x, y in PAIRS},
           exploratory_by_answer_form={f: {f'{x} vs {y}': pair(x, y, s) for x, y in PAIRS} for f, s in forms.items()},
           note='technical failures count as wrong; C1 has no abstention rule and no sources (citations undefined)')
(HERE / 'summary.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
