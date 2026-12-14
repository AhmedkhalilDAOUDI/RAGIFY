import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { appStrings } from '../js/i18n-app.mjs';
import { cleanAnswer, exampleQuestions, historyEntry, pushHistory, readHistory, replaySteps, writeHistory, HISTORY_KEY } from '../js/workspace-logic.mjs';
import { layout } from '../js/graph-orbs.mjs';

const t = (key, vars = {}) => `${key}:${Object.values(vars).join('|')}`;

test('app strings exist in English and French, and every app.* key used is defined', () => {
  assert.deepEqual(Object.keys(appStrings.en).sort(), Object.keys(appStrings.fr).sort());
  for (const file of ['workspace/index.html', 'js/workspace.mjs', 'js/graph-orbs.mjs']) {
    const source = readFileSync(new URL(`../${file}`, import.meta.url), 'utf8');
    for (const [, key] of source.matchAll(/['":](app\.[A-Za-z.]+[A-Za-z])/g)) {
      if (key.endsWith('.')) continue;
      assert.ok(appStrings.en[key] || /\$\{/.test(key), `${file}: ${key}`);
    }
  }
});

test('history keeps cited passages, newest first, capped and deduplicated', () => {
  const e = historyEntry({ question: 'Q?', answer: 'A [1]', sources: [{ number: 1, candidate: { title: 'Doc', page: 2, section_path: ['S', 'T'], text: 'x'.repeat(900) } }], mode: 'graphrag', at: 1 });
  assert.equal(e.sources[0].section, 'S › T');
  assert.equal(e.sources[0].text.length, 700);
  let list = [];
  for (let i = 0; i < 40; i++) list = pushHistory(list, { ...e, id: String(i) }, 30);
  assert.equal(list.length, 30);
  assert.equal(list[0].id, '39');
  assert.equal(pushHistory(list, { ...list[5], question: 'new' })[0].question, 'new');
  const store = new Map();
  const storage = { getItem: k => store.get(k) ?? null, setItem: (k, v) => store.set(k, v) };
  writeHistory(storage, list);
  assert.equal(readHistory(storage).length, 30);
  store.set(HISTORY_KEY, '{broken');
  assert.deepEqual(readHistory(storage), []);
});

test('example questions use titles and top entities, then fall back', () => {
  const qs = exampleQuestions([{ title: 'Contract' }], [{ name: 'B', degree: 1 }, { name: 'A', degree: 9 }, { name: 'C', degree: 3 }], t);
  assert.deepEqual(qs, ['app.example.1:Contract', 'app.example.2:A', 'app.example.3:C|B']);
  assert.deepEqual(exampleQuestions([], [], t), ['app.fallback.1:', 'app.fallback.2:', 'app.fallback.3:']);
});

test('the insufficient-evidence sentinel is stripped only when flagged', () => {
  assert.equal(cleanAnswer('INSUFFICIENT_EVIDENCE: none', true), 'none');
  assert.equal(cleanAnswer('INSUFFICIENT_EVIDENCE: none', false), 'INSUFFICIENT_EVIDENCE: none');
});

test('replay steps scale bars to each stage and mark stages not run', () => {
  const view = { stages: [
    { key: 'dense', ran: true, rows: [{ score: '0.900' }] }, { key: 'sparse', ran: false, rows: [] },
    { key: 'fused', ran: true, rows: [{ score: '0.030' }, { score: '0.010' }], unit: 'RRF' },
    { key: 'graph', ran: false, rows: [] }, { key: 'rerank', ran: true, rows: [{ score: '4.000' }, { score: '-2.000' }] },
  ], selected: [{ number: 1, title: 'D', text: 'x' }] };
  const steps = replaySteps(view);
  assert.deepEqual(steps.map(s => s.ran), [true, false, true, true]);
  assert.deepEqual(steps[0].rows.map(r => r.bar.toFixed(2)), ['1.00', '0.33']);
  assert.deepEqual(steps[2].rows.map(r => r.bar), [1, 0]);
});

test('graph layout orbits single-document entities and puts shared ones between documents', () => {
  const nodes = [{ id: 'a', docs: ['d1'] }, { id: 'b', docs: ['d1', 'd2'] }, { id: 'c', docs: [] }];
  const { docs, entities } = layout(['d1', 'd2'], nodes, 1000, 700);
  assert.equal(docs.size, 2);
  assert.equal(entities[0].home, 'd1');
  assert.equal(entities[1].shared, true);
  const mid = (docs.get('d1').y + docs.get('d2').y) / 2;
  assert.ok(Math.abs(entities[1].y - mid) <= 30);
  assert.equal(entities[2].shared, false);
});

test('landing strings exist in both languages and the story maps scroll to all ten steps', async () => {
  const { homeStrings, STEPS } = await import('../js/home.mjs');
  assert.deepEqual(Object.keys(homeStrings.en).sort(), Object.keys(homeStrings.fr).sort());
  const page = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
  for (const [, key] of page.matchAll(/data-i18n(?:-attr="[^"]*?:|=")(home\.[\w.]+)/g)) assert.ok(homeStrings.en[key], key);
  for (const [key] of STEPS) assert.ok(homeStrings.en[`home.step.${key}.text`], key);
});

test('MORE: upload then the ten steps in pipeline order, strings in both languages, rerank sorts by score', async () => {
  const { SCENES, DURATION, SCORES, rerankOrder, moreStrings } = await import('../js/more.mjs');
  const { STEPS } = await import('../js/home.mjs');
  assert.deepEqual(SCENES, ['upload', ...STEPS.map(([key]) => key)]);
  for (const key of SCENES) assert.ok(moreStrings.en[`more.def.${key}`] && moreStrings.fr[`more.def.${key}`], key);
  for (const key of SCENES) assert.ok(DURATION[key] > 0, key);
  assert.deepEqual(Object.keys(moreStrings.fr).sort(), Object.keys(moreStrings.en).sort());
  const order = rerankOrder(SCORES);
  assert.equal(order.length, SCORES.length);
  for (let k = 1; k < order.length; k += 1) assert.ok(SCORES[order[k - 1]] >= SCORES[order[k]]);
});

test('landing: every translated key on the page exists in English and French', async () => {
  const { readFileSync } = await import('node:fs');
  const dicts = await Promise.all(['home.mjs', 'more.mjs', 'i18n-app.mjs', 'i18n-workspace.mjs'].map(f => import(`../js/${f}`)));
  const all = lang => Object.assign({}, ...dicts.flatMap(m => Object.values(m).filter(v => v && v.en && v.fr).map(v => v[lang])));
  const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
  const keys = [...html.matchAll(/data-i18n(?:-attr="[\w-]+:|=")([\w.]+)"/g)].map(m => m[1]);
  assert.ok(keys.includes('home.title.more'));
  for (const lang of ['en', 'fr']) { const dict = all(lang); for (const key of keys) assert.ok(dict[key], `${lang} ${key}`); }
});
