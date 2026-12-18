"""Build a hand-grading sheet for the DeepSeek graph extraction on MultiHop-RAG (EvalDs, owner eval-mhrag), read only.

Precision: 50 chunks drawn with seed 20261218; per chunk up to 5 entities and 5 relations extracted from it (drawn with the
same seed). The grader marks each item correct / wrong / generic against the chunk text only.
Recall: the first 20 sampled chunks also get a free-text column for the key entities and relations the extraction missed.
Usage (repository root, NEO4J_PASSWORD exported): RAG/CODE/.venv/bin/python <this>   (no writes to Neo4j)
"""
from pathlib import Path
import csv, json, os, random
from neo4j import GraphDatabase

HERE = Path(__file__).resolve().parent
SEED, CHUNKS, PER_KIND, RECALL_CHUNKS, OWNER = 20261218, 50, 5, 20, 'eval-mhrag'

drv = GraphDatabase.driver(os.environ.get('NEO4J_URI', 'bolt://localhost:7687'),
                           auth=(os.environ.get('NEO4J_USER', 'neo4j'), os.environ['NEO4J_PASSWORD']))
with drv.session(default_access_mode='READ') as s:
    ids = sorted(r['id'] for r in s.run('MATCH (c:EvalDsChunk {owner:$o}) RETURN c.chunk_id AS id', o=OWNER))
    rng = random.Random(SEED)
    picked = rng.sample(ids, CHUNKS)
    rows, chunks = [], []
    for n, cid in enumerate(picked, 1):
        c = s.run('MATCH (c:EvalDsChunk {owner:$o, chunk_id:$c}) RETURN c.text AS text, c.doc_id AS doc', o=OWNER, c=cid).single()
        ents = sorted({(r['name'], r['type']) for r in s.run(
            'MATCH (c:EvalDsChunk {owner:$o, chunk_id:$c})-[:MENTIONS]->(e) RETURN e.name AS name, e.type AS type', o=OWNER, c=cid)})
        rels = sorted({(r['a'], r['t'], r['b']) for r in s.run(
            'MATCH (a)-[r:RELATED {owner:$o, chunk_id:$c}]->(b) RETURN a.name AS a, r.type AS t, b.name AS b', o=OWNER, c=cid)})
        es = rng.sample(ents, min(PER_KIND, len(ents))); rs = rng.sample(rels, min(PER_KIND, len(rels)))
        tag = f'G{n:02d}'
        chunks.append(dict(chunk=tag, chunk_id=cid, doc_id=c['doc'], text=c['text'], entities_total=len(ents),
                           relations_total=len(rels), recall=n <= RECALL_CHUNKS,
                           all_items=[f'{a} [{b}]' for a, b in ents] + [f'{a} --{t}--> {b}' for a, t, b in rels]))
        for i, (name, typ) in enumerate(es, 1):
            rows.append(dict(item=f'{tag}-E{i}', chunk=tag, kind='entity', extracted=f'{name} [{typ}]', grade='', note=''))
        for i, (a, t, b) in enumerate(rs, 1):
            rows.append(dict(item=f'{tag}-R{i}', chunk=tag, kind='relation', extracted=f'{a} --{t}--> {b}', grade='', note=''))
drv.close()

with (HERE / 'graph_audit_sheet.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with (HERE / 'graph_recall_sheet.csv').open('w', newline='') as f:
    w = csv.writer(f); w.writerow(['chunk', 'missed_entities', 'missed_relations'])
    w.writerows([c['chunk'], '', ''] for c in chunks if c['recall'])
md = ['# Graph-quality audit: chunk texts', '',
      'Grade each item in graph_audit_sheet.csv against its chunk below: correct (stated or directly implied by this chunk), '
      'wrong (not supported, wrong type, or wrong direction), generic (true but too vague to help, e.g. "the company").', '',
      f'Chunks G01 to G{RECALL_CHUNKS:02d} also go in graph_recall_sheet.csv: list the important entities and relations the '
      'extraction missed. Judge by the chunk text only; no outside knowledge.', '']
for c in chunks:
    items = [r for r in rows if r['chunk'] == c['chunk']]
    md += [f"## {c['chunk']}" + (' (recall too)' if c['recall'] else ''), '',
           f"Extracted from this chunk in total: {c['entities_total']} entities, {c['relations_total']} relations.", '',
           '```text', c['text'].strip(), '```', '']
    if c['recall']:  # the grader needs the full extraction to judge what is missing
        md += ['Items to grade:', ''] + [f"- {r['item']}: {r['extracted']}" for r in items] + [''] + \
              ['Everything extracted from this chunk (reference for the recall sheet, not graded):', ''] + \
              [f'- {x}' for x in c['all_items']] + ['']
    else:
        md += [f"- {r['item']}: {r['extracted']}" for r in items] + ['']
(HERE / 'graph_audit_chunks.md').write_text('\n'.join(md) + '\n')
(HERE / 'sample.json').write_text(json.dumps(dict(seed=SEED, owner=OWNER, chunks=[{k: v for k, v in c.items() if k not in ('text', 'all_items')} for c in chunks]), indent=1) + '\n')
assert len({r['item'] for r in rows}) == len(rows)
print(f'{len(chunks)} chunks, {len(rows)} items ({sum(r["kind"]=="entity" for r in rows)} entities, '
      f'{sum(r["kind"]=="relation" for r in rows)} relations), {RECALL_CHUNKS} recall chunks')
