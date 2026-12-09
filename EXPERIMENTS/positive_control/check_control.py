"""Judge a positive-control results file against expected.json. Usage: python check_control.py RESULTS.json"""

import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent


def norm(t):
    return re.sub(r'[^0-9a-z]+', '', (t or '').casefold())


def evaluate(res, exp):
    run = {r['run']: r for r in res['runs']}
    a_ids, b_ids = set(res['chunks']['a_trial.md']), set(res['chunks']['b_register.md'])
    bridge = norm(exp['bridge_entity'])

    def ids(body, key):
        return {row[0] for row in (body.get('trace') or {}).get(key) or []}

    def sources(body):
        return {s['candidate']['chunk_id'] for s in body.get('sources') or []}

    h, on, off = run['hybrid_rerank']['body'], run['graphrag_on']['body'], run['graphrag_off']['body']
    graph_b = [row for row in (on.get('trace') or {}).get('graph') or [] if row[0] in b_ids]
    # seeds are not traced; the pipeline takes the fused top min(graph_seeds, top_k)
    k = min(res['pipeline_settings']['graph_seeds'], run['graphrag_on']['request']['top_k'])
    seeds = [row[0] for row in (on.get('trace') or {}).get('fused') or []][:k]
    cited = set((on.get('citations') or {}).get('chunk_ids') or [])
    checks = {
        'P1 hybrid misses B (not in fused, not in sources)': not (b_ids & ids(h, 'fused')) and not (b_ids & sources(h)),
        'P2 graphrag adds B (in graph, not in fused, in sources)':
            bool(graph_b) and not (b_ids & ids(on, 'fused')) and bool(b_ids & sources(on)),
        'P3 Neo4j path A-[:MENTIONS]->bridge<-[:MENTIONS]-B and trace explanation names it':
            any(norm(p['entity']) == bridge for p in res['neo4j_bridge_paths'])
            and any(bridge in [norm(e) for e in row[2].get('entities', [])] for row in graph_b)
            and bool(a_ids & set(seeds)),
        'P4 graphrag answer has the fact and cites A and B':
            norm(exp['expected_fact']) in norm(on.get('answer')) and bool(cited & a_ids) and bool(cited & b_ids),
        'C1 control: expansion off has empty graph trace and no B': not ids(off, 'graph') and not (b_ids & sources(off)),
    }
    return checks


def main():
    res = json.loads(Path(sys.argv[1]).read_text())
    checks = evaluate(res, json.loads((HERE / 'expected.json').read_text()))
    for name, ok in checks.items():
        print('PASS' if ok else 'FAIL', name)
    for r in res['runs']:
        b = r['body']
        print(f"\n[{r['run']}] status {r['status_code']} graph_limit {r['graph_limit']}\n  answer: {b.get('answer')!r}\n"
              f"  sources: {[(s['candidate']['chunk_id'][:10], res['documents'].get(s['candidate']['doc_id'])) for s in b.get('sources') or []]}\n"
              f"  cited: {[c[:10] for c in (b.get('citations') or {}).get('chunk_ids') or []]}\n"
              f"  fused: {[c[:10] for c, *_ in (b.get('trace') or {}).get('fused') or []]}\n"
              f"  graph: {[(c[:10], s, w) for c, s, w in (b.get('trace') or {}).get('graph') or []]}")
    print('\nNeo4j bridge paths:', res['neo4j_bridge_paths'])
    verdict = all(v for k, v in checks.items() if k.startswith('P'))
    print('\nVERDICT:', 'PASS' if verdict else 'FAIL', '(C1 control', 'holds)' if checks[list(checks)[-1]] else 'fails)')
    return 0 if verdict else 1


if __name__ == '__main__':
    sys.exit(main())
