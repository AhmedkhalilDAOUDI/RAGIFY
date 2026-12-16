"""Offline approximation of the AgentEval Part I score, for the dev split only.

The competition describes its metric only qualitatively: the answer matches the gold answer, the correct evidence chunks
are cited, the answer stays faithful to what is cited, and citing many chunks is penalised. Its formula and weights are
not public to us, so every number here is an approximation and must be reported as one:
  answer      token F1 and containment against the gold answer (RAG/CODE/evaluation: token_f1, answer_correct)
  citations   exact chunk-ID precision, recall and F1 per question (precision is what penalises "cite everything")
              plus a text-level F1 (diagnostic: identical text from any copy counts) to show the duplicate-copy gap
  faithful    lexical proxy: share of normalised answer tokens that occur in the cited chunks' text; not a judge
  composite   unweighted mean of answer F1, citation F1 and the faithfulness proxy (illustrative only)
Input: a CSV in the competition's submission format (question_id, answer, cited_chunk_ids).
Usage: python scorer.py [predictions.csv]   (no argument: score the citation-only baselines below and save aggregate.json)
"""
from collections import Counter
from pathlib import Path
import ast, csv, hashlib, json, sys
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.answers import normalize_answer, token_f1
from evaluation.report import answer_correct
d = repo / 'EXPERIMENTS/data/agenteval-v1'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
text = {c['chunk_id']: c['chunk_text'] for c in rd(d / 'corpus/corpus.csv')}
ntext = {k: ' '.join(v.casefold().split()) for k, v in text.items()}
split = {r['question_id']: r['split'] for r in rd(d.parent / 'agenteval-v1-derived/split_v1.csv')}
key = {r['question_id']: r for r in rd(d / 'key/train_key.csv') if split[r['question_id']] == 'dev'}  # test rows never loaded
assert len(key) == 573


def prf(cited, gold, same):
    hit = sum((Counter(map(same, cited)) & Counter(map(same, gold))).values())  # one-to-one matching
    p = hit / len(cited) if cited else 0.0
    r = hit / len(gold)
    return p, r, 2 * p * r / (p + r) if p + r else 0.0


def score(preds):
    """preds: {question_id: (answer, [cited chunk ids])}; every dev question must be present."""
    assert set(preds) == set(key), 'predictions must cover exactly the 573 dev questions'
    rows = []
    for q, g in key.items():
        ans, cited = preds[q]; gold = ast.literal_eval(g['gold_chunk_ids'])
        cited = list(dict.fromkeys(cited))
        assert all(c in text for c in cited), 'unknown chunk id cited'
        p, r, f = prf(cited, gold, lambda x: x)
        tf = prf(cited, gold, ntext.get)[2]
        toks = normalize_answer(ans).split(); ctx = set(normalize_answer(' '.join(text[c] for c in cited)).split())
        faith = sum(t in ctx for t in toks) / len(toks) if toks else 0.0
        af = token_f1(ans, g['answer']) if toks else 0.0
        rows.append(dict(answer_f1=af, answer_contains=answer_correct(ans, g['answer']), cite_p=p, cite_r=r, cite_f1=f,
                         cite_f1_text=tf, faithful=faith, n_cited=len(cited), composite=(af + f + faith) / 3))
    return {k: round(sum(x[k] for x in rows) / len(rows), 4) for k in rows[0]} | {'n': len(rows)}


if __name__ == '__main__':
    if len(sys.argv) > 1:
        preds = {r['question_id']: (r['answer'], ast.literal_eval(r['cited_chunk_ids'] or '[]')) for r in rd(sys.argv[1])}
        print(json.dumps(score(preds), indent=1)); sys.exit()
    # Self-checks on the scorer itself (these read gold, by design, and are not results).
    gold = score({q: (g['answer'], ast.literal_eval(g['gold_chunk_ids'])) for q, g in key.items()})
    assert gold['answer_f1'] == 1 and gold['cite_f1'] == 1 and gold['cite_f1_text'] == 1
    empty = score({q: ('', []) for q in key})
    assert empty['composite'] == 0
    # Citation-only baselines from the frozen spare_round top 8 (label-free, no answers generated).
    qtext = {r['question_id']: r['question'] for r in rd(d / 'questions/train_questions.csv')}
    blob = (d.parent / 'agenteval-v1-derived/second_source_v1/rankings.json').read_bytes()
    assert hashlib.sha256(blob).hexdigest() == json.loads((repo / 'EXPERIMENTS/results/agenteval_second_source_v1/aggregate.json').read_text())['rankings_sha256']
    top8 = {t: v['baseline'] for t, v in json.loads(blob).items()}
    base = {f'cite_top{k}_no_answer': score({q: ('', top8[qtext[q]][:k]) for q in key}) for k in (1, 2, 3, 8)}
    out = dict(note='Approximate offline AgentEval score on dev (573). Formula and weights unknown; components reported separately. '
                    'No answers have been generated yet, so the baselines score citations only.',
               self_check_gold_submission=gold, self_check_empty_submission=empty, dev_baselines=base)
    Path(__file__).with_name('aggregate.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=1))
