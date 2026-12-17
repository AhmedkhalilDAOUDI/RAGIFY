"""Score the AgentEval dev answer run: the three figures per question type (dev only; the test split is never read).

Question type comes from the key: 'simple' has one gold passage, 'multi-hop' has two (AgentEval's own structure).
  retrieval      all gold passage IDs in the frozen top 8 (exact-ID complete evidence; text-level shown alongside)
  evidence check the product's own grounding rule, recomputed offline from the saved answers: not a refusal, no technical
                 failure, and every sentence carries a valid citation (generation.citations, coverage == 1).
                 The context is rebuilt deterministically with generation.context.build_context, as at answer time.
  answered       gold answer contained in the reply (strict, report.answer_correct) and mean token F1 (answers.token_f1);
                 both automatic; plus a local LLM judge (judge.py: the same 9B model that wrote the answers, fixed rubric). Plus the offline scorer's citation precision and F1, by exact chunk ID
                 and by text (identical copies merged: a cited copy of a gold passage's text counts as that passage).
"""
from pathlib import Path
import ast, csv, json, os, sys
repo = Path(__file__).resolve().parents[3]
V = os.environ.get('VARIANT', 'bm25')  # bm25 = the frozen 698 rankings; others from agenteval_retrievers_dev_v1
RES = Path(__file__).parent if V == 'bm25' else repo / f'EXPERIMENTS/results/agenteval_retrievers_dev_v1/{V}'
ANS = 'answers_dev_v1' if V == 'bm25' else f'answers_dev_v1_{V}'
sys.path.insert(0, str(repo / '.worktrees/fresh-ui/RAG/CODE'))
from generation.citations import parse_citations
from generation.context import Candidate, build_context
from generation.generate import GenerationSettings
sys.path.insert(0, str(repo / 'EXPERIMENTS/results/agenteval_offline_scorer_v1'))
import scorer  # dev key, prf, token_f1, answer_correct
d = repo / 'EXPERIMENTS/data/agenteval-v1'; der = d.parent / 'agenteval-v1-derived'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
corpus = {c['chunk_id']: c for c in rd(d / 'corpus/corpus.csv')}
qtext = {r['question_id']: r['question'] for r in rd(d / 'questions/train_questions.csv')}
top8 = ({t: v['baseline'] for t, v in json.loads((der / 'second_source_v1/rankings.json').read_bytes()).items()} if V == 'bm25'
        else json.loads((der / 'retrievers_dev_v1/rankings.json').read_bytes())[V])
recs = {x['question_id']: x for x in map(json.loads, (der / ANS / 'raw.jsonl').open())}
assert set(recs) == set(scorer.key), f'{len(recs)} of 573 dev answers present'
budget = GenerationSettings().context_token_budget
jpath = der / ANS / 'judge.jsonl'
verdict = {x['question_id']: x['verdict'] for x in map(json.loads, jpath.open())} if jpath.exists() else {}
pct = lambda a, n: dict(count=a, n=n, pct=round(100 * a / n, 1))
rows = []
for q, g in scorer.key.items():
    gold = ast.literal_eval(g['gold_chunk_ids']); top = top8[qtext[q]]; x = recs[q]
    ctx = build_context([Candidate(c, corpus[c]['doc_id'], corpus[c]['title'], None, '', corpus[c]['chunk_text'], {}) for c in top], budget)
    cit = parse_citations(x['text'], ctx.sources)
    answer = scorer.normalize_answer(x['text'])  # markers are punctuation-stripped by the SQuAD normalisation
    p, r, f = scorer.prf(x['cited'], gold, lambda y: y)
    tp, tr, tf = scorer.prf(x['cited'], gold, scorer.ntext.get)  # identical copies count as the same passage
    rows.append(dict(
        type='multi-hop' if len(gold) == 2 else 'simple',
        retrieved=set(gold) <= set(top),
        retrieved_text=sum((scorer.Counter(map(scorer.ntext.get, top)) & scorer.Counter(map(scorer.ntext.get, gold))).values()) == len(gold),
        gate=not x['insufficient'] and not x['failure'] and bool(cit.sentences) and cit.coverage == 1,
        contains=bool(scorer.answer_correct(x['text'], g['answer'])),
        f1=scorer.token_f1(x['text'], g['answer']) if answer else 0.0,
        judged=verdict.get(q) == 'correct', unparsed=verdict.get(q) == 'unparsed',
        cite_p=p, cite_f1=f, cite_p_text=tp, cite_f1_text=tf, refused=x['insufficient'], failed=bool(x['failure'])))


def table(rs):
    n = len(rs)
    return dict(retrieval_exact_id=pct(sum(x['retrieved'] for x in rs), n),
                retrieval_text=pct(sum(x['retrieved_text'] for x in rs), n),
                evidence_check_passed=pct(sum(x['gate'] for x in rs), n),
                answered_correctly_contains_gold=pct(sum(x['contains'] for x in rs), n),
                answered_correctly_judge=pct(sum(x['judged'] for x in rs), n) if verdict else None,
                judge_unparsed=sum(x['unparsed'] for x in rs),
                judge_agrees_on_strict_matches=pct(sum(x['judged'] for x in rs if x['contains']), sum(x['contains'] for x in rs)) if verdict and any(x['contains'] for x in rs) else None,
                answer_token_f1_mean=round(sum(x['f1'] for x in rs) / n, 3),
                citation_precision_mean=round(sum(x['cite_p'] for x in rs) / n, 3),
                citation_f1_mean=round(sum(x['cite_f1'] for x in rs) / n, 3),
                citation_precision_text_mean=round(sum(x['cite_p_text'] for x in rs) / n, 3),
                citation_f1_text_mean=round(sum(x['cite_f1_text'] for x in rs) / n, 3),
                refusals=sum(x['refused'] for x in rs), technical_failures=sum(x['failed'] for x in rs))


out = dict(note='AgentEval dev (573), answers from the product grounded generation on the ' + ('frozen 698 BM25 rankings' if V == 'bm25' else f'{V} rankings (agenteval_retrievers_dev_v1)') + '; '
                'local Qwen 3.5 9B Uncensored. Automatic scoring plus a local self-judge (same model). Test split not read.',
           all=table(rows), simple=table([x for x in rows if x['type'] == 'simple']),
           multi_hop=table([x for x in rows if x['type'] == 'multi-hop']),
           variant=V, run=json.loads((RES / 'run_config.json').read_text()))
assert V != 'bm25' or out['all']['retrieval_exact_id']['count'] == 239  # the frozen 698 configuration on dev
(RES / 'aggregate.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({k: out[k] for k in ('all', 'simple', 'multi_hop')}, indent=1))
