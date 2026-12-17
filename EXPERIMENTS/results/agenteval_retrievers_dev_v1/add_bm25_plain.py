"""Adds the plain BM25 variant to the dev rankings: the product's BM25 index (k1 1.2, b 0.75, no stopwords) over all
3,600 passages, top 8, with none of the baseline's extra rules (no title routing, no neighbour expansion, no same-title
alternates; all three rely on titles or document structure). Reads corpus, questions and split only."""
from pathlib import Path
import csv, hashlib, json, sys
repo = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(repo / '.worktrees/fresh-ui/RAG/CODE'))
from retrieval.bm25 import BM25Index
d = repo / 'EXPERIMENTS/data/agenteval-v1'; der = d.parent / 'agenteval-v1-derived'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
split = {r['question_id']: r['split'] for r in rd(der / 'split_v1.csv')}
qs = list(dict.fromkeys(r['question'] for r in rd(d / 'questions/train_questions.csv') if split[r['question_id']] == 'dev'))
bm = BM25Index()
for c in rd(d / 'corpus/corpus.csv'):
    bm.add_document(c['chunk_id'], c['chunk_text'])
path = der / 'retrievers_dev_v1/rankings.json'; runs = json.loads(path.read_bytes())
runs['bm25_plain'] = {q: [h.id for h in bm.search(q, 8)] for q in qs}
blob = json.dumps(runs, sort_keys=True).encode(); tmp = path.with_suffix('.tmp'); tmp.write_bytes(blob)
cp = Path(__file__).with_name('retrieval_config.json'); cfg = json.loads(cp.read_text())
cfg['rankings_sha256'] = hashlib.sha256(blob).hexdigest(); cfg['bm25_plain'] = 'BM25 k1 1.2, b 0.75, top 8, no title routing or neighbour expansion'
tmp.replace(path); cp.write_text(json.dumps(cfg, indent=2) + '\n')
print(len(runs['bm25_plain']), sorted(runs))
