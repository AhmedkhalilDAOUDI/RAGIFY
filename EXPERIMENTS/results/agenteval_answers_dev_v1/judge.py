"""Local LLM judge for answer correctness on the AgentEval dev answers (dev only; test never read).

Judge: the same local model that wrote the answers (Qwen 3.5 9B Uncensored on the RTX desktop, via the SSH tunnel), so
it may be lenient towards its own wording; report that limit with every figure. Fixed rubric below, temperature 0,
thinking off, JSON output. Verdicts stay in the gitignored derived folder; score.py reads them.
Usage: python judge.py   (resumable)
"""
from pathlib import Path
import csv, json, os, re, sys
import httpx
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / 'EXPERIMENTS/results/agenteval_offline_scorer_v1'))
import scorer  # dev key only
ANS = 'answers_dev_v1' if os.environ.get('VARIANT', 'bm25') == 'bm25' else f"answers_dev_v1_{os.environ['VARIANT']}"
MODEL = 'hf.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive:Q8_0'
RUBRIC = (
    "You grade answers to questions. You are given a question, the reference answer and a candidate answer. "
    "The candidate is CORRECT if it states the key facts of the reference answer for this question and contradicts none "
    "of them; different wording, extra detail and citation markers like [1] are fine. It is INCORRECT if it misses a key "
    "fact of the reference, states a different fact, contradicts the reference, or declines to answer. "
    'Reply with JSON only: {"verdict": "correct"} or {"verdict": "incorrect"}.'
)
der = repo / 'EXPERIMENTS/data/agenteval-v1-derived'
qtext = {r['question_id']: r['question'] for r in csv.DictReader(open(repo / 'EXPERIMENTS/data/agenteval-v1/questions/train_questions.csv', encoding='utf-8-sig'))}
recs = {x['question_id']: x for x in map(json.loads, (der / ANS / 'raw.jsonl').open())}
outp = der / ANS / 'judge.jsonl'
done = {json.loads(l)['question_id'] for l in outp.open()} if outp.exists() else set()
http = httpx.Client(timeout=300)
with outp.open('a') as f:
    for q, g in scorer.key.items():
        if q in done:
            continue
        reply = ' '.join(re.sub(r'\[\s*\d+(?:\s*[,-]\s*\d+)*\s*\]', ' ', recs[q]['text']).split())
        msg = f"Question: {qtext[q]}\nReference answer: {g['answer']}\nCandidate answer: {reply}"
        r = http.post('http://127.0.0.1:11435/api/chat', json={
            'model': MODEL, 'stream': False, 'think': False, 'format': 'json',
            'options': {'temperature': 0, 'num_ctx': 4096, 'num_predict': 32},
            'messages': [{'role': 'system', 'content': RUBRIC}, {'role': 'user', 'content': msg}]})
        r.raise_for_status()
        try:
            v = json.loads(r.json()['message']['content'])['verdict'].strip().lower()
        except (ValueError, KeyError, AttributeError):
            v = 'unparsed'
        f.write(json.dumps({'question_id': q, 'verdict': v if v in ('correct', 'incorrect') else 'unparsed'}) + '\n'); f.flush()
print('judged', sum(1 for _ in outp.open()))
