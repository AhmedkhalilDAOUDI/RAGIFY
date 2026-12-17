"""Top-8 rankings for the AgentEval dev questions under the product's retrieval modes, with local models only.

Mirrors pipeline/service.py (deploy line) and its PipelineSettings defaults; the hosted NIM embedder and reranker are
replaced by models served by Ollama on the RTX desktop (nothing runs or is stored on the Mac), and the Neo4j graph by an in-memory copy of the same expansion rule (graph_store.expand).
  dense          MiniLM cosine, top 8
  hybrid         RRF (k 60) of dense top 40 and BM25 top 40, top 8
  hybrid_rerank  hybrid fused top 40 reranked by the local cross-encoder, top 8
  graphrag       hybrid fused list; seeds = fused top 5; graph expansion (entry entities of the seeds plus entities named
                 in the question, one RELATED hop, weights 1.0 / 0.5 / ln(2 + df), cap 50 neighbours, 10 chunks);
                 fused top 40 + graph chunks reranked; 2 of the 8 slots reserved for graph-reached chunks
No title routing or neighbour expansion (those belong to the BM25 baseline). Reads corpus, questions and split only;
the key is never opened. Ties (identical copies score the same) keep corpus order.
Usage: RAG/CODE/.venv/bin/python retrieve.py   (embeddings and reranking run on the RTX through Ollama)
"""
from collections import defaultdict
from pathlib import Path
import csv, hashlib, json, math, os, re, sys
import httpx
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / '.worktrees/fresh-ui/RAG/CODE'))
from retrieval.bm25 import BM25Index
from retrieval.fusion import rrf

OLLAMA = 'http://127.0.0.1:11435'  # RTX desktop through the SSH tunnel; no model files on the Mac
EMB = 'all-minilm:22m'  # all-MiniLM-L6-v2 in Ollama
RER = 'hf.co/QuantFactory/Qwen3-Reranker-0.6B-GGUF:Q8_0'  # dedicated reranker, run by Ollama on the RTX
RTPL = ('<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the Instruct provided. '
        'Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n<Instruct>: Given a web search query, '
        'retrieve relevant passages that answer the query\n<Query>: {q}\n<Document>: {d}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n')
# The model card's yes/no scoring. The dengcao/Qwen3-Reranker-0.6B build returned a flat distribution in Ollama and is not used.
http = httpx.Client(timeout=600)
CAND, TOP, RRF_K, DEPTH, SEEDS, GLIMIT, GSLOTS, WD, WN, MAXN = 40, 8, 60, 40, 5, 10, 2, 1.0, 0.5, 50
d = repo / 'EXPERIMENTS/data/agenteval-v1'; der = d.parent / 'agenteval-v1-derived'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
norm = lambda s: ' '.join(s.casefold().split())
corpus = rd(d / 'corpus/corpus.csv'); ids = [c['chunk_id'] for c in corpus]; text = {c['chunk_id']: c['chunk_text'] for c in corpus}
split = {r['question_id']: r['split'] for r in rd(der / 'split_v1.csv')}
dev = [r for r in rd(d / 'questions/train_questions.csv') if split[r['question_id']] == 'dev']
qs = list(dict.fromkeys(r['question'] for r in dev))


def embed(texts, bs=64):
    out = []
    for i in range(0, len(texts), bs):
        r = http.post(f'{OLLAMA}/api/embed', json={'model': EMB, 'input': texts[i:i + bs]}); r.raise_for_status()
        out += r.json()['embeddings']
    return [[a / math.sqrt(sum(b * b for b in v)) for a in v] for v in out]  # unit length; no numpy on the Mac


_rcache = {}
def rscore(q, t):
    """P(yes) / (P(yes) + P(no)) for the first answer token; identical texts are scored once per question."""
    k = (q, norm(t))
    if k not in _rcache:
        r = http.post(f'{OLLAMA}/api/generate', json={'model': RER, 'prompt': RTPL.format(q=q, d=t), 'raw': True, 'stream': False,
                      'logprobs': True, 'top_logprobs': 20, 'options': {'num_predict': 1, 'temperature': 0, 'num_ctx': 4096}})
        r.raise_for_status(); y = n = 0.0
        for x in r.json()['logprobs'][0]['top_logprobs']:  # case variants summed; a token outside the top 20 counts as 0
            w = x['token'].strip().lower()
            y += math.exp(x['logprob']) if w == 'yes' else 0.0; n += math.exp(x['logprob']) if w == 'no' else 0.0
        y, n = (y, n) if y + n else (1.0, 1.0)
        _rcache[k] = y / (y + n)
    return _rcache[k]


def rerank(q, pool):
    """Stable sort, so identical copies keep their fused order."""
    sc = [rscore(q, text[x]) for x in pool]
    return [pool[i] for i in sorted(range(len(pool)), key=lambda i: -sc[i])]


uniq = list(dict.fromkeys(norm(t) for t in text.values()))
first_text = {}
for x in ids:
    first_text.setdefault(norm(text[x]), text[x])
U = embed([first_text[u] for u in uniq]); row = {u: i for i, u in enumerate(uniq)}
row_of = [row[norm(text[x])] for x in ids]  # identical copies share one vector
bm = BM25Index()
for x in ids:
    bm.add_document(x, text[x])

# graph: each passage inherits the extraction of its text
ext = {r['text_key']: r for r in map(json.loads, (der / 'retrievers_dev_v1/graph_extractions.jsonl').open())}
assert len(ext) == len(uniq), f'graph covers {len(ext)} of {len(uniq)} texts'
mentions = {x: {k for k, _ in ext[norm(text[x])]['entities']} for x in ids}
name = {k: n for r in ext.values() for k, n in r['entities']}
df = defaultdict(int)
for x in ids:
    for k in mentions[x]:
        df[k] += 1
nbrs = defaultdict(set)
for r in ext.values():
    for s, t, _ in r['relations']:
        nbrs[s].add(t); nbrs[t].add(s)
by_entity = defaultdict(list)
for x in ids:
    for k in mentions[x]:
        by_entity[k].append(x)


def expand(q, seeds):
    qq = ' ' + ' '.join(re.sub(r'[^\w]+', ' ', q.casefold()).split()) + ' '
    direct = set().union(*(mentions[s] for s in seeds)) | {k for k, n in name.items() if len(n) >= 3 and f' {n.casefold()} ' in qq}
    if not direct:
        return []
    hop = sorted({n for k in sorted(direct) for n in nbrs[k] if n not in direct})[:MAXN]
    score = defaultdict(float)
    for k in sorted(direct) + hop:
        w = (WD if k in direct else WN) / math.log(2 + df[k])
        for x in by_entity[k]:
            if x not in seeds:
                score[x] += w
    return [x for x, _ in sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))[:GLIMIT]]


def select(ranking, graph_ids):  # service._select
    slots = min(GSLOTS, TOP // 2, len(graph_ids)); picks = ranking[:TOP - slots]
    extra = [c for c in graph_ids if c not in picks and c in ranking][:slots]
    rest = [c for c in ranking if c not in picks and c not in extra]
    return picks + extra + rest[:TOP - len(picks) - len(extra)]


Q = embed(qs)
runs = {m: {} for m in ('dense', 'hybrid', 'hybrid_rerank', 'graphrag')}
for qi, q in enumerate(qs):
    us = [sum(a * b for a, b in zip(u, Q[qi])) for u in U]; sims = [us[j] for j in row_of]; dense = [ids[i] for i in sorted(range(len(ids)), key=lambda i: -sims[i])[:CAND]]
    sparse = [h.id for h in bm.search(q, CAND)]
    fused = [h.id for h in rrf([dense, sparse], k=RRF_K)]
    runs['dense'][q] = dense[:TOP]
    runs['hybrid'][q] = fused[:TOP]
    if True:  # reranked variants
        runs['hybrid_rerank'][q] = rerank(q, fused[:DEPTH])[:TOP]
        g = expand(q, fused[:min(SEEDS, TOP)]); pool = fused[:DEPTH]; pool += [x for x in g if x not in pool]
        runs['graphrag'][q] = select(rerank(q, pool), g)
runs = {m: v for m, v in runs.items() if v}
assert all(len(x) == TOP for v in runs.values() for x in v.values())
blob = json.dumps(runs, sort_keys=True).encode()
(der / 'retrievers_dev_v1/rankings.json').write_bytes(blob)
cfg = dict(questions=len(qs), embedder=f'{EMB} (Ollama on the RTX)', reranker=f'{RER}, P(yes) / (P(yes) + P(no)) (Ollama on the RTX)', rerank_calls=len(_rcache),
           candidates=CAND, top_k=TOP, rrf_k=RRF_K, rerank_depth=DEPTH, graph_seeds=SEEDS, graph_limit=GLIMIT, graph_slots=GSLOTS,
           graph=dict(texts=len(ext), entities=len(name), relations=sum(len(r['relations']) for r in ext.values()),
                      failed_texts=sum(r['outcome'] != 'ok' for r in ext.values())),
           rankings_sha256=hashlib.sha256(blob).hexdigest())
Path(__file__).with_name('retrieval_config.json').write_text(json.dumps(cfg, indent=2) + '\n')
print(json.dumps(cfg, indent=1))
