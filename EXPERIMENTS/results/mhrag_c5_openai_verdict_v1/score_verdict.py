"""Score an OpenAI VERDICT run against the local Qwen 3.5 9B C5 answers on the same 400 test_gen questions.

Two scorers on the OpenAI answers:
  auto     the product's evaluation.report.generation_metrics, unchanged (the scorer behind 208/300 for the 9B)
  strict   verdict, and any INSUFFICIENT_EVIDENCE reply to an answerable question counts as wrong
           (the auto scorer can pass a refusal that names the gold entity or contains the word yes or no)
  verdict  line-1 parser: a yes/no question is correct only if line 1 is exactly 'VERDICT: Yes|No' and matches the gold;
           named-entity questions keep the auto score (the parser has nothing to read there);
           null questions count as refused only if line 1 starts with INSUFFICIENT_EVIDENCE.
The 9B rows are scored with auto only (they carry no VERDICT line). Technical failures count as wrong.
McNemar: exact two-sided, paired on the 300 answerable questions. The answer-form split is exploratory, unadjusted.
Usage: python score_verdict.py [model]   (writes <model>/summary.json; no API calls)
"""
from collections import Counter
from math import comb
from pathlib import Path
import json, re, statistics, sys

HERE = Path(__file__).resolve().parent
repo = HERE.parents[2]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import generation_metrics

model = sys.argv[1] if len(sys.argv) > 1 else 'gpt-6-luna'
_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
local = {}
for r in map(json.loads, (repo / 'EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/test_gen/raw.jsonl').open()):
    if r['mode'] == 'hybrid_rerank':
        local[r['qid']] = r
api = {}
for r in map(json.loads, (HERE / model / 'raw.jsonl').open()):
    api[r['qid']] = r  # last row per qid counts
assert set(api) == set(local) and len(local) == 400, (len(api), len(local))


def api_record(r):
    """Shape an API row like a pipeline record so the product scorer reads it unchanged."""
    if 'error' in r:
        return dict(mode='hybrid_rerank', answer='', failure=r['error'], insufficient=False, cited_docs=[])
    text = r['answer'] or ''
    by_n = {n: doc for n, _, doc in r['sources']}
    cited = []
    for g in re.findall(r'\[([\d,\s\-–]+)\]', text):
        for n in map(int, re.findall(r'\d+', g)):
            if n in by_n and by_n[n] not in cited:
                cited.append(by_n[n])
    fail = 'token_budget' if r.get('finish_reason') == 'length' else None
    return dict(mode='hybrid_rerank', answer=text, failure=fail, insufficient=text.strip().startswith('INSUFFICIENT_EVIDENCE'),
                cited_docs=cited)


def verdict_line(r):
    line = ((r.get('answer') or '').strip().splitlines() or [''])[0].strip()
    m = re.fullmatch(r'VERDICT:\s*(Yes|No)\.?', line, flags=re.I)
    return m.group(1).lower() if m else None


qids = sorted(local)
ans = [q for q in qids if qm[q].type != 'null_query']; nul = [q for q in qids if qm[q].type == 'null_query']
yn = [q for q in ans if qm[q].answer.strip().lower() in ('yes', 'no')]; ne = [q for q in ans if q not in yn]
L = {q: generation_metrics(local[q], qm[q], doc_map) for q in qids}
A = {q: generation_metrics(api_record(api[q]), qm[q], doc_map) for q in qids}
V = {}
for q in ans:
    V[q] = (int(verdict_line(api[q]) == qm[q].answer.strip().lower()) if q in yn else A[q]['accuracy']) if 'error' not in api[q] else 0
refused = {q for q in ans if (api[q].get('answer') or '').strip().startswith('INSUFFICIENT_EVIDENCE')}
S = {q: 0 if q in refused else V[q] for q in ans}  # strict: a refusal on an answerable question is wrong, whatever it mentions
V_null = sum(int((api[q].get('answer') or '').strip().startswith('INSUFFICIENT_EVIDENCE')) for q in nul)


def block(acc, null_refusals, false_ref):
    return dict(correct=f'{sum(acc[q] for q in ans)}/300', pct=round(100 * sum(acc[q] for q in ans) / 300, 1),
                by_type={t: f'{sum(acc[q] for q in ans if qm[q].type == t)}/100' for t in ('comparison_query', 'inference_query', 'temporal_query')},
                named_entity=f'{sum(acc[q] for q in ne)}/{len(ne)}', yes_no=f'{sum(acc[q] for q in yn)}/{len(yn)}',
                null_refusals=f'{null_refusals}/100', false_refusals=f'{false_ref}/300')


def mcnemar(x, sub):
    b = sum(x[q] == 1 and L[q]['accuracy'] == 0 for q in sub); c = sum(x[q] == 0 and L[q]['accuracy'] == 1 for q in sub)
    n = b + c
    p = 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
    return dict(n=len(sub), only_api_correct=b, only_9b_correct=c, p=round(p, 4))


ok = [api[q] for q in qids if 'error' not in api[q]]
usage = dict(input_tokens=sum(r['usage'].get('prompt_tokens', 0) for r in ok), output_tokens=sum(r['usage'].get('completion_tokens', 0) for r in ok),
             cached_input_tokens=sum((r['usage'].get('prompt_tokens_details') or {}).get('cached_tokens', 0) for r in ok),
             reasoning_tokens=sum((r['usage'].get('completion_tokens_details') or {}).get('reasoning_tokens', 0) for r in ok),
             usd=round(sum(r.get('cost_usd', 0) for r in api.values()), 4))
cp = [A[q]['citation_precision'] for q in ans if A[q]['citation_precision'] is not None]
cr = [A[q]['citation_recall'] for q in ans if A[q]['citation_recall'] is not None]
lcp = [L[q]['citation_precision'] for q in ans if L[q]['citation_precision'] is not None]
lcr = [L[q]['citation_recall'] for q in ans if L[q]['citation_recall'] is not None]
out = dict(
    model=model, usage=usage,
    technical=dict(api_errors=sum('error' in api[q] for q in qids), token_cap_hits=sum(api[q].get('finish_reason') == 'length' for q in qids),
                   served_models=dict(Counter(api[q].get('served_model') for q in qids)),
                   yes_no_without_verdict_line=sum(verdict_line(api[q]) is None for q in yn),
                   verdict_line_on_named_entity=sum(verdict_line(api[q]) is not None for q in ne)),
    local_9b_auto=block({q: L[q]['accuracy'] for q in ans}, sum(L[q]['correct_abstention'] for q in nul), sum(L[q]['false_abstention'] for q in ans)),
    api_auto=block({q: A[q]['accuracy'] for q in ans}, sum(A[q]['correct_abstention'] for q in nul), sum(A[q]['false_abstention'] for q in ans)),
    api_verdict_parser=block(V, V_null, sum(A[q]['false_abstention'] for q in ans)),
    api_strict=block(S, V_null, len(refused)),
    refusal_artifacts=dict(refusals_auto_scored_correct=sum(A[q]['accuracy'] for q in refused),
                           answered=len(ans) - len(refused), api_correct_when_answered=sum(S[q] for q in ans),
                           local_9b_correct_on_same=sum(L[q]['accuracy'] for q in ans if q not in refused),
                           local_9b_correct_where_api_refused=sum(L[q]['accuracy'] for q in refused),
                           yes_no_answered=sum(1 for q in yn if q not in refused), yes_no_verdict_correct_when_answered=sum(S[q] for q in yn)),
    citations=dict(api=dict(precision=round(statistics.mean(cp), 4), recall=round(statistics.mean(cr), 4)),
                   local_9b=dict(precision=round(statistics.mean(lcp), 4), recall=round(statistics.mean(lcr), 4))),
    median_words_answerable=dict(api=statistics.median(len((api[q].get('answer') or '').split()) for q in ans),
                                 local_9b=statistics.median(len(local[q]['answer'].split()) for q in ans)),
    mcnemar_vs_9b=dict(auto=mcnemar({q: A[q]['accuracy'] for q in ans}, ans), verdict=mcnemar(V, ans), strict=mcnemar(S, ans),
                       exploratory_yes_no_strict=mcnemar(S, yn), exploratory_named_entity_strict=mcnemar(S, ne),
                       exploratory_yes_no_auto=mcnemar({q: A[q]['accuracy'] for q in ans}, yn),
                       exploratory_named_entity_auto=mcnemar({q: A[q]['accuracy'] for q in ans}, ne)),
    three_outcomes=dict(api=dict(correct=sum(S[q] for q in ans), refused=len(refused), wrong=len(ans) - len(refused) - sum(S[q] for q in ans)),
                        local_9b=dict(correct=sum(L[q]['accuracy'] for q in ans), refused=sum(L[q]['false_abstention'] for q in ans),
                                      wrong=len(ans) - sum(L[q]['accuracy'] for q in ans) - sum(L[q]['false_abstention'] for q in ans))),
    answered_by_api=dict(all=mcnemar(S, [q for q in ans if q not in refused]), yes_no=mcnemar(S, [q for q in yn if q not in refused]),
                         named_entity=mcnemar(S, [q for q in ne if q not in refused]),
                         correct=dict(api=sum(S[q] for q in ans if q not in refused), local_9b=sum(L[q]['accuracy'] for q in ans if q not in refused))),
    disagreements_auto_vs_verdict=[q for q in yn if A[q]['accuracy'] != V[q]])
(HERE / model / 'summary.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
