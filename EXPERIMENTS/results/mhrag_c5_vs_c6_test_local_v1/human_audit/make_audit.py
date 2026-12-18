"""Blind human-audit sheet for the C5 vs C6 answers (test_gen, 800 answers on 400 questions).

Draws a stratified sample of 50 questions (seed 20261218): 15 inference, 13 comparison, 12 temporal, 10 null.
Each question contributes one answer; the arm is assigned so that C5 and C6 each give 25 answers, balanced within
each type as far as the counts allow. Items are shuffled and numbered A01..A50.

Writes (refuses to overwrite):
  human_audit/audit_sheet.csv       grading sheet: blank human_verdict and notes
  human_audit/audit_passages.md     the same items with the full passages the model saw
  human_audit_key/key.json          arm and auto-scorer verdict per item (do not open while grading)
Usage, from the repository root: RAG/CODE/.venv/bin/python EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/human_audit/make_audit.py
"""
from collections import Counter
from pathlib import Path
import csv, json, random, sys

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
repo = RUN.parents[2]
sys.path.insert(0, str(repo / 'RAG/CODE'))
from evaluation.multihop_rag import load  # noqa: E402
from evaluation.report import generation_metrics, technical_failure  # noqa: E402

SEED = 20261218
STRATA = {'inference_query': 15, 'comparison_query': 13, 'temporal_query': 12, 'null_query': 10}
ARMS = ('hybrid_rerank', 'graphrag')
SHEET, PASSAGES, KEY = HERE / 'audit_sheet.csv', HERE / 'audit_passages.md', RUN / 'human_audit_key/key.json'
for p in (SHEET, PASSAGES, KEY):
    if p.exists():
        sys.exit(f'{p} exists; not overwriting')

A, Q = load(repo / 'EXPERIMENTS/data/multihop-rag'); qm = {q.qid: q for q in Q}; art = {a.url: a for a in A}
doc_map = json.loads((repo / 'EXPERIMENTS/results/index_mhrag_deepseek_2026-12-15/doc_map.json').read_text())
last = {}
for r in map(json.loads, (RUN / 'test_gen/raw.jsonl').read_text().splitlines()):
    last[(r['qid'], r['mode'])] = r
qids = sorted({q for q, _ in last})
assert all((q, a) in last for q in qids for a in ARMS), 'every question needs both arms'


def auto_verdict(r, q):
    """The auto-scorer's call in the sheet's vocabulary (gen_aggregate.py scoring)."""
    if 'error' in r:
        return 'wrong', 'pipeline_error'
    g, f = generation_metrics(r, q, doc_map), technical_failure(r)
    if q.type == 'null_query':
        return ('proper_refusal' if g['correct_abstention'] else 'wrong'), f
    if g['accuracy']:
        return 'correct', f
    return ('bad_refusal' if g['false_abstention'] else 'wrong'), f


rng = random.Random(SEED)
picked, counts = [], Counter()
for t, n in STRATA.items():
    pool = [q for q in qids if qm[q].type == t]
    sample = rng.sample(pool, n)
    first = min(ARMS, key=lambda a: (counts[a], ARMS.index(a)))  # start each type with the arm used less so far
    for i, q in enumerate(sample):  # then alternate arms
        arm = first if i % 2 == 0 else ARMS[1 - ARMS.index(first)]
        counts[arm] += 1
        picked.append((q, arm))
assert counts['hybrid_rerank'] == counts['graphrag'] == 25, counts
rng.shuffle(picked)


def label(doc_id):
    a = art.get(doc_map.get(doc_id, ''))
    return f'{a.title} ({a.source}, {a.published_at[:10]})' if a else doc_id


rows, key, md = [], {}, ['# Blind audit: passages shown to the model', '',
                         'Same items as audit_sheet.csv. Citation numbers [n] in an answer refer to the passages listed under it.', '']
for i, (q, arm) in enumerate(picked, 1):
    item, r, qq = f'A{i:02d}', last[(q, arm)], qm[q]
    ctx = r.get('context_text') or []
    src = r.get('sources') or []
    assert len(src) == len(ctx) and [s[0] for s in src] == list(range(1, len(src) + 1)), item
    sources = ' | '.join(f'[{n}] {label(d)}' for n, _, d in src)
    rows.append(dict(item_id=item, question_type=qq.type.replace('_query', ''), question=qq.question, gold_answer=qq.answer,
                     retrieved_sources=sources, model_answer=r.get('answer', ''), human_verdict='', notes=''))
    verdict, failure = auto_verdict(r, qq)
    key[item] = dict(qid=q, arm=arm, condition='C5' if arm == 'hybrid_rerank' else 'C6', question_type=qq.type,
                     auto_verdict=verdict, technical_failure=failure)
    md += [f'## {item} ({rows[-1]["question_type"]})', '', f'**Question.** {qq.question}', '', f'**Gold answer.** {qq.answer}', '',
           f'**Model answer.** {rows[-1]["model_answer"]}', '']
    md += [f'**[{n}] {label(d)}**\n\n{t.strip()}\n' for (n, _, d), t in zip(src, ctx)] + ['---', '']

assert len(rows) == 50 and Counter(k['question_type'] for k in key.values()) == Counter(STRATA)
with SHEET.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
PASSAGES.write_text('\n'.join(md))
KEY.parent.mkdir(exist_ok=True)
KEY.write_text(json.dumps(dict(seed=SEED, strata=STRATA, items=key), indent=1) + '\n')
print(f'wrote {SHEET.name} and {PASSAGES.name} (50 items); key written separately')
