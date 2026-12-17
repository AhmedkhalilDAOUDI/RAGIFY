"""Knowledge graph for the AgentEval GraphRAG variant, built locally (no hosted model).

The product's own extractor (graph.extraction.extract_chunk, unchanged) runs once per distinct passage text (308 of the
3,600 passages; the rest are word-for-word copies) on the RTX desktop's Qwen 3.5 9B through the SSH tunnel. Results go
to the gitignored derived folder; retrieve.py maps each text's entities back to every passage with that text.
Usage: python build_graph.py   (resumable; reads the corpus only, never the key)
"""
from pathlib import Path
import csv, json, sys
import httpx
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / '.worktrees/fresh-ui/RAG/CODE'))
from backend.nim.client import ChatResult, NimResponseError, NimTokenBudgetError
from graph.extraction import extract_chunk

MODEL = 'hf.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive:Q8_0'
OLLAMA = 'http://127.0.0.1:11435'


class OllamaChat:  # same transport as agenteval_answers_dev_v1/run.py
    def __init__(self):
        self.http = httpx.Client(timeout=600)

    def chat(self, messages, model=None, temperature=0.0, max_tokens=1024):
        r = self.http.post(f'{OLLAMA}/api/chat', json={'model': model or MODEL, 'messages': messages, 'stream': False,
                           'think': False, 'options': {'temperature': temperature, 'num_ctx': 8192, 'num_predict': max_tokens}})
        if r.status_code != 200:
            raise NimResponseError(f'Ollama returned {r.status_code}', r.status_code)
        j = r.json()
        if j.get('done_reason') == 'length':
            raise NimTokenBudgetError('token budget exhausted', 200)
        return ChatResult(j['message']['content'], {'prompt_tokens': j.get('prompt_eval_count'), 'completion_tokens': j.get('eval_count')}, None, j.get('done_reason'), 0)


norm = lambda s: ' '.join(s.casefold().split())
corpus = list(csv.DictReader(open(repo / 'EXPERIMENTS/data/agenteval-v1/corpus/corpus.csv', encoding='utf-8-sig', newline='')))
first = {}
for c in corpus:
    first.setdefault(norm(c['chunk_text']), c)
assert len(first) == 308, len(first)
out = repo / 'EXPERIMENTS/data/agenteval-v1-derived/retrievers_dev_v1'; out.mkdir(parents=True, exist_ok=True)
path = out / 'graph_extractions.jsonl'
done = {json.loads(l)['text_key'] for l in path.open()} if path.exists() else set()
client = OllamaChat()
with path.open('a') as f:
    for k, c in first.items():
        if k in done:
            continue
        x = extract_chunk(c['chunk_id'], c['chunk_text'], client, MODEL)
        f.write(json.dumps({'text_key': k, 'outcome': x.outcome,
                            'entities': [[e.key, e.name] for e in x.entities],
                            'relations': [[r.source_key, r.target_key, r.type] for r in x.relations]}) + '\n'); f.flush()
rows = [json.loads(l) for l in path.open()]
print('texts', len(rows), 'ok', sum(r['outcome'] == 'ok' for r in rows), 'entities', sum(len(r['entities']) for r in rows),
      'relations', sum(len(r['relations']) for r in rows))
