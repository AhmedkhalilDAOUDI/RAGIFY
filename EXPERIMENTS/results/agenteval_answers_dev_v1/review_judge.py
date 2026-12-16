"""Human check of the local judge: 20 dev answers, for Khalil to run in his own terminal.

Shows question, reference answer and candidate reply one at a time; you answer c (correct) or i (incorrect).
The judge's verdict is hidden until the end, then agreement is printed and saved (counts only) to review_agreement.json.
Refuses to run unless stdin and stdout are a terminal, so the rows cannot be piped into a log or a model.
Usage: python review_judge.py   (fixed sample, seed 20261216; resumes where you stopped)
"""
from pathlib import Path
import csv, json, random, re, sys
if not (sys.stdin.isatty() and sys.stdout.isatty()):
    sys.exit('Run this in an interactive terminal.')
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'EXPERIMENTS/results/agenteval_offline_scorer_v1'))
import scorer  # dev key only
der = repo / 'EXPERIMENTS/data/agenteval-v1-derived/answers_dev_v1'
qtext = {r['question_id']: r['question'] for r in csv.DictReader(open(repo / 'EXPERIMENTS/data/agenteval-v1/questions/train_questions.csv', encoding='utf-8-sig'))}
recs = {x['question_id']: x for x in map(json.loads, (der / 'raw.jsonl').open())}
verdict = {x['question_id']: x['verdict'] for x in map(json.loads, (der / 'judge.jsonl').open())}
sample = random.Random(20261216).sample(sorted(verdict), 20)
saved = der / 'human_review.json'
human = json.loads(saved.read_text()) if saved.exists() else {}
for i, q in enumerate(sample, 1):
    if q in human:
        continue
    reply = ' '.join(re.sub(r'\[\s*\d+(?:\s*[,-]\s*\d+)*\s*\]', ' ', recs[q]['text']).split())
    print(f"\n--- {i}/20 ---\nQuestion:  {qtext[q]}\nReference: {scorer.key[q]['answer']}\nReply:     {reply}")
    while (a := input('Correct or incorrect? [c/i, q to quit] ').strip().lower()) not in ('c', 'i', 'q'):
        pass
    if a == 'q':
        break
    human[q] = 'correct' if a == 'c' else 'incorrect'
    saved.write_text(json.dumps(human))
if len(human) == 20:
    agree = sum(human[q] == verdict[q] for q in sample)
    res = dict(sample=20, agreement=agree, human_correct=sum(v == 'correct' for v in human.values()),
               judge_correct=sum(verdict[q] == 'correct' for q in sample))
    Path(__file__).with_name('review_agreement.json').write_text(json.dumps(res, indent=2) + '\n')
    print(f"\nAgreement with the judge: {agree}/20. Saved counts to review_agreement.json.")
