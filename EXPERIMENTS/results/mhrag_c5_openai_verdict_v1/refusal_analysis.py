"""Why gpt-6-luna refused answerable questions: gold-fact coverage of the passages it saw, and passage attribution.

A gold fact (MultiHopRAG.json evidence_list[].fact) counts as present when >= 80% of its 8-word windows occur in the
normalised text of the 8 passages (tolerates chunk edges). Attribution: whether a passage carries the article's
'Source: <outlet>. Published: <date>' line, which the corpus writes once at the top of each article.
The reason sort is a keyword match on the refusal sentence (approximate). Usage: python refusal_analysis.py
"""
from collections import Counter
from pathlib import Path
import json, re, sys, unicodedata

HERE = Path(__file__).resolve().parent; repo = HERE.parents[2]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load
from evaluation.report import answer_correct

_, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}
raw = json.loads((repo / 'EXPERIMENTS/data/multihop-rag/MultiHopRAG.json').read_text())
api = {r['qid']: r for r in map(json.loads, (HERE / 'gpt-6-luna/raw.jsonl').open())}
loc = {r['qid']: r for r in map(json.loads, (repo / 'EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/test_gen/raw.jsonl').open())
       if r['mode'] == 'hybrid_rerank'}
norm = lambda s: re.sub(r'\W+', ' ', unicodedata.normalize('NFKC', s).lower()).strip()


def facts_present(q):
    i = int(q[1:]); assert raw[i]['query'] == qm[q].question, q
    ctx = norm(' '.join(loc[q]['context_text'])); hit = 0
    for f in (e['fact'] for e in raw[i]['evidence_list']):
        w = norm(f).split(); grams = [' '.join(w[j:j + 8]) for j in range(max(1, len(w) - 7))]
        hit += sum(g in ctx for g in grams) / len(grams) >= 0.8
    return hit == len(raw[i]['evidence_list'])


ans = [q for q in sorted(api) if qm[q].type != 'null_query']
ref = {q for q in ans if api[q]['answer'].strip().startswith('INSUFFICIENT_EVIDENCE')}
full = {q: facts_present(q) for q in ans}
ATTR = r"(do not|does not|don't|not) (identify|establish|include|show|attribute|say)[^.]{0,80}(article|report|source|publication|published|dated|date)|come[s]? from|identify (a|the|either)"
attributed = sum(bool(re.search(r'^Source: .+Published:', t, re.M)) for q in ans for t in loc[q]['context_text'])
passages = sum(len(loc[q]['context_text']) for q in ans)
ok = lambda r, q: answer_correct(r[q]['answer'], qm[q].answer)
out = dict(
    refused=dict(n=len(ref), all_facts_present=sum(full[q] for q in ref), fact_missing=sum(not full[q] for q in ref)),
    answered=dict(n=len(ans) - len(ref), all_facts_present=sum(full[q] for q in ans if q not in ref)),
    refusal_rate=dict(all_facts_present=f'{sum(q in ref for q in ans if full[q])}/{sum(full.values())}',
                      fact_missing=f'{sum(q in ref for q in ans if not full[q])}/{sum(not v for v in full.values())}'),
    local_9b_correct_where_luna_refused_fact_missing=sum(ok(loc, q) for q in ref if not full[q]),
    yes_no_among_refused_fact_missing=sum(qm[q].answer.strip().lower() in ('yes', 'no') for q in ref if not full[q]),
    passages_with_outlet_and_date=f'{attributed}/{passages}',
    refusals_citing_attribution=dict(all=sum(bool(re.search(ATTR, api[q]['answer'], re.I)) for q in ref),
                                     all_facts_present=sum(bool(re.search(ATTR, api[q]['answer'], re.I)) for q in ref if full[q])),
    refused_all_facts_present_by_type=dict(Counter(qm[q].type for q in ref if full[q])),
    refused_all_facts_present_qids=sorted(q for q in ref if full[q]))
from math import comb
def verdict_ok(q):  # yes/no answers are scored by their line-1 verdict, as in score_verdict.py's VERDICT parser
    line = ((api[q]['answer'] or '').strip().splitlines() or [''])[0].strip()
    m = re.fullmatch(r'VERDICT:\s*(Yes|No)\.?', line, flags=re.I)
    return int(bool(m) and m.group(1).lower() == qm[q].answer.strip().lower())
yn = {q for q in ans if qm[q].answer.strip().lower() in ('yes', 'no')}
# evidence-aware: a refusal is correct when a gold fact is missing from the passages, wrong when every fact is there
E = {q: int(not full[q]) if q in ref else (verdict_ok(q) if q in yn else int(ok(api, q))) for q in ans}
N = {q: int(ok(loc, q)) for q in ans}  # the 9B never refuses an answerable question, so its score is unchanged
def mc(sub):
    b = sum(E[q] and not N[q] for q in sub); c = sum(N[q] and not E[q] for q in sub); n = b + c
    return dict(n=len(sub), luna=sum(E[q] for q in sub), local_9b=sum(N[q] for q in sub), only_luna=b, only_9b=c,
                p=round(1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n), 4))
out['evidence_aware_score'] = dict(
    rule='refusal correct if a gold fact is missing from the passages, wrong if all are present; answers scored as usual',
    all=mc(ans), **{t: mc([q for q in ans if qm[q].type == t]) for t in ('comparison_query', 'inference_query', 'temporal_query')},
    exploratory_yes_no=mc([q for q in ans if q in yn]), exploratory_named_entity=mc([q for q in ans if q not in yn]),
    luna_breakdown=dict(correct_answers=sum(E[q] for q in ans if q not in ref), justified_refusals=sum(not full[q] for q in ref),
                        unjustified_refusals=sum(full[q] for q in ref), wrong_answers=sum(1 - E[q] for q in ans if q not in ref)))
NW = {q: 1 if q in ref else E[q] for q in ans}  # not wrong: any refusal, or a correct answer
def mc2(sub):
    b = sum(NW[q] and not N[q] for q in sub); c = sum(N[q] and not NW[q] for q in sub); n = b + c
    return dict(n=len(sub), luna_not_wrong=sum(NW[q] for q in sub), luna_answered=sum(q not in ref for q in sub),
                local_9b_not_wrong=sum(N[q] for q in sub), local_9b_answered=len(sub), only_luna=b, only_9b=c,
                p=float('%.2g' % (1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n))))
out['not_wrong'] = dict(rule='correct answer or any refusal; a model that refused everything would score 100%, so report with answered counts',
                        all=mc2(ans), **{t: mc2([q for q in ans if qm[q].type == t]) for t in ('comparison_query', 'inference_query', 'temporal_query')},
                        exploratory_yes_no=mc2([q for q in ans if q in yn]), exploratory_named_entity=mc2([q for q in ans if q not in yn]))
(HERE / 'gpt-6-luna/refusal_analysis.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
