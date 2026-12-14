import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createSSEParser } from '../js/sse.mjs';
import { tokenizeCitations } from '../js/citations.mjs';
import { ApiError, apiRequest, mapApiError } from '../js/api.mjs';
import { buildResearchView, formatScore, graphText, passageText, termText } from '../js/research.mjs';
import { setLang, t } from '../js/i18n.mjs';
import { workspaceStrings } from '../js/i18n-workspace.mjs';

test('workspace translations have the same nonempty keys in English and French', () => {
  assert.deepEqual(Object.keys(workspaceStrings.en).sort(), Object.keys(workspaceStrings.fr).sort());
  for (const language of ['en', 'fr']) {
    for (const value of Object.values(workspaceStrings[language])) assert.ok(value.trim());
  }
});

test('workspace translations fill named placeholders', () => {
  assert.equal(t('graph.askAbout', { name: 'Neo4j' }), 'Ask about Neo4j');
  assert.equal(t('upload.indexed', { pages: 2, chunks: 12 }), 'Indexed: 2 pages, 12 chunks');
});

test('French strings and known API details switch with the language', () => {
  const previous = globalThis.document;
  globalThis.document = { documentElement: {}, querySelectorAll: () => [], dispatchEvent: () => {} };
  try {
    setLang('fr');
    assert.equal(t('graph.askAbout', { name: 'Neo4j' }), 'Poser une question sur Neo4j');
    assert.equal(mapApiError(429, 'Rate limit exceeded.').message, t('api.rateExceeded'));
    assert.equal(mapApiError(413, 'Unrecognized server detail.').message, t('api.tooLarge'));
  } finally {
    setLang('en');
    if (previous === undefined) delete globalThis.document;
    else globalThis.document = previous;
  }
});

test('workspace markup and script translation keys exist in both languages', () => {
  const files = ['js/graph.mjs', 'js/research.mjs', 'js/api.mjs'];
  for (const file of files) {
    const source = readFileSync(new URL(`../${file}`, import.meta.url), 'utf8');
    const keys = [
      ...[...source.matchAll(/\bt\('([^']+)'/g)].map(match => match[1]),
      ...[...source.matchAll(/data-i18n="([^"]+)"/g)].map(match => match[1]),
      ...[...source.matchAll(/data-i18n-attr="[^"]+?:([^";]+)"/g)].map(match => match[1]),
    ];
    for (const key of keys) {
      if (!/^(workspace|assistant|auth|delete|documents|upload|source|research|answer|graph|api)\./.test(key)) continue;
      assert.ok(workspaceStrings.en[key], `${file}: missing English ${key}`);
      assert.ok(workspaceStrings.fr[key], `${file}: missing French ${key}`);
    }
  }
});

test('SSE handles split lines, CRLF, multiline data, and a final unterminated event', () => {
  const events = [];
  const parser = createSSEParser(event => events.push(event));
  for (const chunk of [
    ': heartbeat\r\nev', 'ent: retrieved\r\ndata: [1,\r\n', 'data: 2]\r\n\r\n',
    'event: delta\ndata: "partial"\n\n', 'event: reset\ndata: "token_budget"\n\n',
    'event: final\ndata: {"answer":"done"}',
  ]) parser.push(chunk);
  parser.finish();
  assert.deepEqual(events, [
    { event: 'retrieved', data: [1, 2] },
    { event: 'delta', data: 'partial' },
    { event: 'reset', data: 'token_budget' },
    { event: 'final', data: { answer: 'done' } },
  ]);
});

test('citation tokenizer preserves text and expands the supported markers', () => {
  assert.deepEqual(tokenizeCitations('A [1], B [1, 2], C [2-3].'), [
    { type: 'text', value: 'A ' },
    { type: 'citation', label: '[1]', numbers: [1] },
    { type: 'text', value: ', B ' },
    { type: 'citation', label: '[1, 2]', numbers: [1, 2] },
    { type: 'text', value: ', C ' },
    { type: 'citation', label: '[2-3]', numbers: [2, 3] },
    { type: 'text', value: '.' },
  ]);
  assert.deepEqual(tokenizeCitations('plain'), [{ type: 'text', value: 'plain' }]);
  assert.deepEqual(tokenizeCitations('[1-999999]')[0].numbers, []);
});

test('API errors map conflict, upload, rate and service responses', async () => {
  const details = new Map([[403, 'Forbidden.'], [409, 'Graph index missing.'], [413, 'Too big.'], [429, 'Rate limit exceeded.'], [503, 'secret internal error']]);
  for (const [status, detail] of details) {
    await assert.rejects(apiRequest('/api/query', {
      fetchImpl: async () => new Response(JSON.stringify({ detail }), {
        status, headers: { 'Content-Type': 'application/json', 'Retry-After': '12' },
      }),
    }), error => error instanceof ApiError && error.status === status
      && error.message === (status >= 500 ? 'The service is temporarily unavailable.' : detail)
      && error.retryAfter === '12');
  }
  assert.match(mapApiError(409).message, /Hybrid/);
});

test('API client sends JSON or multipart to same-origin paths with no credentials', async () => {
  const calls = [];
  const fetchImpl = async (...args) => {
    calls.push(args);
    return new Response('{"ok":true}', { headers: { 'Content-Type': 'application/json' } });
  };
  assert.deepEqual(await apiRequest('/api/documents', { fetchImpl }), { ok: true });
  assert.equal(calls[0][0], '/api/documents');
  assert.equal(calls[0][1].headers.Authorization, undefined);
  const form = new FormData();
  form.append('file', new Blob(['x']), 'a.txt');
  await apiRequest('/api/documents', { method: 'POST', body: form, fetchImpl });
  assert.equal(calls[1][1].body, form);
  assert.equal('Content-Type' in calls[1][1].headers, false);
  await assert.rejects(apiRequest('https://example.com/api/query'), /same-origin/);
});

test('research view uses exact trace rows and marks absent stages not run', () => {
  const view = buildResearchView({
    question: 'What?', trace: {
      sparse: [['c1', 2.5, { what: 2.5, why: 0.25 }]],
      graph: [['c2', 0.7, { entities: ['Neo4j'], paths: ['Neo4j -USES- Cypher'] }]],
      rerank: [['c2', -1.23456]],
      context_dropped: [['c3', 'budget']],
      chunks: { c1: { title: 'Source', section: 'Intro > Scope', excerpt: 'Fact' }, c2: { title: 'Graph doc', section: '' } },
    },
    sources: [{ number: 1, candidate: { chunk_id: 'c1', title: 'Source', text: 'Fact' } }],
    timings_s: { bm25: 0.04, total: 0.3 }, citations: { coverage: 0.5 },
    prompt_version: 'v1', model: 'hosted-model',
  });
  assert.deepEqual(view.stages.map(stage => stage.ran), [false, true, false, true, true]);
  assert.deepEqual(view.stages[1].rows[0], {
    rank: 1, chunkId: 'c1', title: 'Source', section: 'Intro > Scope', excerpt: 'Fact', score: '2.500', detail: 'what 2.500, why 0.250',
  });
  assert.equal(view.stages[3].rows[0].detail, 'Entities: Neo4j. Paths: Neo4j -USES- Cypher');
  assert.equal(view.stages[3].rows[0].section, null);
  assert.equal(view.stages[4].unit, 'logit');
  assert.equal(view.stages[4].rows[0].score, '-1.235');
  assert.deepEqual(view.selected[0], { number: 1, chunk_id: 'c1', title: 'Source', text: 'Fact' });
  assert.deepEqual(view.dropped, [{ chunkId: 'c3', title: null, reason: 'budget' }]);
  assert.deepEqual(view.timings[0], { stage: 'bm25', seconds: '0.040' });
  assert.equal(view.coverage, 0.5);
  assert.deepEqual(buildResearchView({}).stages.map(stage => stage.ran), [false, false, false, false, false]);
});

test('research formatters handle missing and odd values', () => {
  assert.equal(formatScore(null), '—');
  assert.equal(formatScore(NaN), '—');
  assert.equal(termText(undefined), '');
  assert.equal(graphText(null), '');
  assert.equal(graphText({ path: ['A', 'B'] }), 'path: A → B');
  assert.equal(passageText('# Platform team\n\nSara leads it.'), 'Sara leads it.');
  assert.equal(passageText('# Atlas notes'), '# Atlas notes');
  assert.equal(passageText(undefined), '');
});

test('story stages and the worked example are consistent with what the captions say, in both languages', async () => {
  const { stageAt, stageStart, STAGE_COUNT, QUERY, RADIUS, GRAPH, RERANK, PATH, example } = await import('../js/story.mjs');
  assert.equal(stageAt(0), 0);
  assert.equal(stageAt(stageStart(1)), 1);
  assert.equal(stageAt(stageStart(7) + .01), 7);
  assert.equal(stageAt(1), STAGE_COUNT);
  for (const lang of ['en', 'fr']) {
    const { chunks, dense, sparse, text, hybrid, fusion, kept, entities, relations, keywords } = example(lang);
    const near = chunks.filter(c => Math.hypot(c.x - QUERY.x, c.y - QUERY.y) <= RADIUS).map(c => c.i);
    assert.deepEqual([...dense].sort(), near.sort(), `${lang}: dense hits are exactly the points inside the search ring`);
    for (const term of text.terms) {
      assert.ok(text.question.includes(term), `${lang}: ${term} is in the question`);
      for (const c of chunks) assert.equal(sparse[term].includes(c.i), c.text.toLowerCase().includes(term.toLowerCase()));
    }
    assert.deepEqual(hybrid, [1, 0, 2, 5, 11], `${lang}: reciprocal rank fusion of the dense and keyword rankings`);
    assert.ok(GRAPH.every(i => !hybrid.includes(i)), 'graph expansion adds passages the searches missed');
    assert.deepEqual(RERANK.map(([i]) => i).sort(), [...fusion].sort(), 'the reranker scores every candidate');
    assert.ok(RERANK.every(([, s], n) => n === 0 || s <= RERANK[n - 1][1]));
    assert.ok(kept.every(i => fusion.includes(i)));
    const linked = (a, b) => (a.chunk != null ? entities[b.entity].from.includes(a.chunk)
      : b.chunk != null ? entities[a.entity].from.includes(b.chunk)
        : relations.some(([x, y]) => (x === a.entity && y === b.entity) || (x === b.entity && y === a.entity)));
    PATH.slice(1).forEach((node, k) => assert.ok(linked(PATH[k], node), `path step ${k} follows a real link`));
    assert.equal(PATH.at(-1).chunk, GRAPH[0]);
    for (const entity of entities) for (const i of entity.from) {
      assert.ok(chunks[i].text.toLowerCase().includes(entity.name.split(' ')[0].toLowerCase()), `${lang}: ${entity.name} is stated in #${i + 1}`);
    }
    for (const [term, ids] of keywords) assert.ok(ids.length > 0, `${lang}: keyword ${term} points at a passage`);
    assert.deepEqual(text.answer.filter(([, n]) => n).map(([, n]) => n), kept.map((_, k) => k + 1), `${lang}: the answer cites every kept passage`);
  }
});

test('graph layout separates nodes, pulls linked nodes together and keeps pinned nodes still', async () => {
  const { step, nodeRadius, typeColor } = await import('../js/graph.mjs');
  const make = (x, y) => ({ x, y, vx: 0, vy: 0, r: 5 });
  const nodes = [make(0, 0), make(1, 0), make(400, 0), make(-50, 80)];
  nodes[3].fixed = true;
  const edges = [{ a: nodes[0], b: nodes[2], weight: 1 }];
  for (let i = 0; i < 200; i++) step(nodes, edges, .5);
  assert.ok(Math.hypot(nodes[0].x - nodes[1].x, nodes[0].y - nodes[1].y) > 20, 'overlapping nodes are pushed apart');
  assert.ok(Math.hypot(nodes[0].x - nodes[2].x, nodes[0].y - nodes[2].y) < 200, 'an edge pulls its ends together');
  assert.deepEqual([nodes[3].x, nodes[3].y], [-50, 80]);
  assert.ok(nodes.every(node => Number.isFinite(node.x) && Number.isFinite(node.y)));
  assert.ok(nodeRadius(0) < nodeRadius(50) && nodeRadius(10000) === 16);
  assert.equal(typeColor('person'), typeColor('PERSON'));
  assert.equal(typeColor(undefined), typeColor('unknown'));
});

test('stageProgress runs 0..1 inside each stage and stays clamped', async () => {
  const { stageProgress, stageStart, SPAN, STAGE_COUNT } = await import('../js/story.mjs');
  for (let stage = 1; stage <= STAGE_COUNT; stage++) {
    assert.equal(stageProgress(stageStart(stage), stage), 0);
    assert.ok(Math.abs(stageProgress(stageStart(stage) + SPAN / 2, stage) - .5) < 1e-9);
    assert.equal(stageProgress(stageStart(stage) + SPAN * 2, stage), 1);
  }
  assert.equal(stageProgress(0, 0), 0);
  assert.equal(stageProgress(1, 0), 1);
});

test('living orb: a slash finds the dots along the stroke and which side they are on', async () => {
  const { segmentDistance } = await import('../js/living-orb.mjs');
  const above = segmentDistance(5, -3, 0, 0, 10, 0);
  const below = segmentDistance(5, 4, 0, 0, 10, 0);
  assert.equal(above.d, 3); assert.equal(below.d, 4);
  assert.notEqual(above.side, below.side);
  assert.equal(segmentDistance(15, 0, 0, 0, 10, 0).d, 5); // past the end of the stroke
});
