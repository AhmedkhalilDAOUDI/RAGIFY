"""AgentEval dev answer run: the product's grounded generation over the frozen spare_round top 8 (698 baseline).

Generation uses the deploy line's own code unchanged (generation.generate.answer: context selection with duplicate
removal, prompt grounded-v2-citations, citation parsing and the one citation-correction retry). Only the chat transport
is swapped for a local Ollama server on the RTX desktop, reached through the SSH tunnel on 127.0.0.1:11435.
Model: Qwen 3.5 9B Uncensored (HauhauCS, Q8_0), thinking off, temperature 0, 8,192-token context.
Raw outputs and predictions stay in the gitignored derived folder; this folder only gets counts (aggregate.json).
Usage: python run.py [limit]   (resumable; a limit runs only the first N dev questions, for a smoke test)
"""
from pathlib import Path
import csv, hashlib, json, os, re, sys, time
import httpx
repo = Path(__file__).resolve().parents[3]
code = repo / '.worktrees/fresh-ui/RAG/CODE'
V = os.environ.get('VARIANT', 'bm25')  # bm25 = the frozen 698 rankings; others from agenteval_retrievers_dev_v1
RES = Path(__file__).parent if V == 'bm25' else repo / f'EXPERIMENTS/results/agenteval_retrievers_dev_v1/{V}'
ANS = 'answers_dev_v1' if V == 'bm25' else f'answers_dev_v1_{V}'
sys.path.insert(0, str(code))
from backend.nim.client import ChatResult, NimResponseError, NimTokenBudgetError
from generation.context import Candidate
from generation.generate import GenerationSettings, answer
from generation.prompts import PROMPT_VERSION

MODEL = 'hf.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive:Q8_0'
OLLAMA = 'http://127.0.0.1:11435'
d = repo / 'EXPERIMENTS/data/agenteval-v1'
out = d.parent / 'agenteval-v1-derived' / ANS; out.mkdir(parents=True, exist_ok=True); RES.mkdir(parents=True, exist_ok=True)
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))


class OllamaChat:
    """The two members generation.generate.answer uses: settings.llm_model and chat(messages, model, max_tokens)."""
    def __init__(self):
        self.settings = type('S', (), {'llm_model': MODEL})()
        self.http = httpx.Client(timeout=600)

    def chat(self, messages, model=None, temperature=0.0, max_tokens=1024):
        r = self.http.post(f'{OLLAMA}/api/chat', json={'model': model or MODEL, 'messages': messages, 'stream': False,
                           'think': False, 'options': {'temperature': temperature, 'num_ctx': 8192, 'num_predict': max_tokens}})
        if r.status_code != 200:
            raise NimResponseError(f'Ollama returned {r.status_code}', r.status_code)
        j = r.json()
        if j.get('done_reason') == 'length':
            raise NimTokenBudgetError('token budget exhausted', 200)
        usage = {'prompt_tokens': j.get('prompt_eval_count'), 'completion_tokens': j.get('eval_count')}
        return ChatResult(j['message']['content'], usage, None, j.get('done_reason'), 0)


tags = httpx.get(f'{OLLAMA}/api/tags', timeout=10).json()['models']
digest = next(m['digest'] for m in tags if m['name'] == MODEL)  # stops here if the model is missing
corpus = {c['chunk_id']: c for c in rd(d / 'corpus/corpus.csv')}
split = {r['question_id']: r['split'] for r in rd(d.parent / 'agenteval-v1-derived/split_v1.csv')}
dev = [r for r in rd(d / 'questions/train_questions.csv') if split[r['question_id']] == 'dev']  # questions only, no key
if V == 'bm25':
    blob = (d.parent / 'agenteval-v1-derived/second_source_v1/rankings.json').read_bytes()
    assert hashlib.sha256(blob).hexdigest() == json.loads((repo / 'EXPERIMENTS/results/agenteval_second_source_v1/aggregate.json').read_text())['rankings_sha256']
    top8 = {t: v['baseline'] for t, v in json.loads(blob).items()}
else:
    blob = (d.parent / 'agenteval-v1-derived/retrievers_dev_v1/rankings.json').read_bytes()
    assert hashlib.sha256(blob).hexdigest() == json.loads((repo / 'EXPERIMENTS/results/agenteval_retrievers_dev_v1/retrieval_config.json').read_text())['rankings_sha256']
    top8 = json.loads(blob)[V]
limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(dev)
raw = out / 'raw.jsonl'
done = {json.loads(l)['question_id'] for l in raw.open()} if raw.exists() else set()
client, settings = OllamaChat(), GenerationSettings(model=MODEL)
with raw.open('a') as f:
    for r in dev[:limit]:
        if r['question_id'] in done:
            continue
        cands = [Candidate(x, corpus[x]['doc_id'], corpus[x]['title'], None, '', corpus[x]['chunk_text'], {}) for x in top8[r['question']]]
        t = time.monotonic()
        try:
            res = answer(r['question'], cands, client, settings)
            rec = dict(question_id=r['question_id'], text=res.text, cited=res.citations.chunk_ids,
                       insufficient=res.insufficient_evidence, failure=res.failure, sources=len(res.sources),
                       dropped=len(res.dropped), usage=res.usage)
        except (NimResponseError, httpx.HTTPError) as e:
            rec = dict(question_id=r['question_id'], text='', cited=[], insufficient=False, failure=type(e).__name__)
        rec['seconds'] = round(time.monotonic() - t, 2)
        f.write(json.dumps(rec) + '\n'); f.flush()
recs = [json.loads(l) for l in raw.open()]
with (out / 'predictions.csv').open('w', newline='') as f:
    w = csv.writer(f); w.writerow(['question_id', 'answer', 'cited_chunk_ids'])
    for x in recs:  # the answer is scored without its [n] markers
        w.writerow([x['question_id'], ' '.join(re.sub(r'\[\s*\d+(?:\s*[,-]\s*\d+)*\s*\]', ' ', x['text']).split()), json.dumps(x['cited'])])
(RES / 'run_config.json').write_text(json.dumps(dict(
    variant=V, model=MODEL, model_digest=digest, prompt_version=PROMPT_VERSION, think=False, temperature=0, num_ctx=8192,
    code_commit='809c329 (release/fresh-ui)', rankings_sha256=hashlib.sha256(blob).hexdigest(), questions=len(recs),
    failures=sum(bool(x['failure']) for x in recs), abstentions=sum(x['insufficient'] for x in recs),
    median_seconds=sorted(x['seconds'] for x in recs)[len(recs) // 2]), indent=2) + '\n')
print('done', len(recs))
