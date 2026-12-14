// Pure helpers of the workspace, kept apart from the DOM so they can be tested with node --test.

export const HISTORY_KEY = 'ragify-history';
export const HISTORY_CAP = 30;
const EXCERPT = 700;

// One history entry keeps the passages it cited, because a cited document can be deleted later.
export function historyEntry({ question, answer, sources, insufficient, mode, at = Date.now() }) {
  return {
    id: `${at.toString(36)}-${Math.random().toString(36).slice(2, 7)}`,
    question: String(question).slice(0, 4000),
    answer: String(answer ?? ''),
    insufficient: Boolean(insufficient),
    mode,
    at,
    sources: (sources ?? []).map(source => {
      const c = source.candidate ?? source;
      return { number: source.number, title: c.title ?? null, page: c.page ?? null,
        section: Array.isArray(c.section_path) ? c.section_path.join(' › ') : c.section_path ?? c.section ?? null,
        text: String(c.text ?? '').slice(0, EXCERPT) };
    }),
  };
}

// Newest first, capped; an entry with the same id replaces the old one.
export function pushHistory(list, entry, cap = HISTORY_CAP) {
  return [entry, ...list.filter(item => item.id !== entry.id)].slice(0, cap);
}

export function readHistory(storage) {
  try {
    const list = JSON.parse(storage.getItem(HISTORY_KEY) ?? '[]');
    return Array.isArray(list) ? list.filter(item => item && typeof item.question === 'string') : [];
  } catch { return []; }
}

export function writeHistory(storage, list) {
  try { storage.setItem(HISTORY_KEY, JSON.stringify(list)); return true; } catch { return false; }
}

// Three example questions from document titles and the most-connected graph entities; no model call.
export function exampleQuestions(documents, nodes, t) {
  const names = (nodes ?? []).filter(node => node?.name).sort((a, b) => (b.degree ?? 0) - (a.degree ?? 0)).map(node => node.name);
  const title = (documents ?? []).map(doc => doc.title || doc.filename).find(Boolean);
  const out = [];
  if (title) out.push(t('app.example.1', { title }));
  if (names[0]) out.push(t('app.example.2', { entity: names[0] }));
  if (names[1] && names[2]) out.push(t('app.example.3', { a: names[1], b: names[2] }));
  for (const key of ['app.fallback.1', 'app.fallback.2', 'app.fallback.3']) if (out.length < 3) out.push(t(key));
  return out.slice(0, 3);
}

// The answer text without the generator's insufficient-evidence sentinel.
export const cleanAnswer = (text, insufficient) => (insufficient ? String(text ?? '').replace(/^\s*INSUFFICIENT_EVIDENCE[:.\s]*/, '') : String(text ?? ''));

// Replay steps from the research view: rows with a 0..1 bar relative to the stage's best score.
export function replaySteps(view) {
  const stage = key => view.stages.find(item => item.key === key);
  const pick = (...keys) => keys.map(stage).find(item => item?.ran) ?? stage(keys[0]);
  const bars = rows => {
    const values = rows.map(row => Number(row.score)).filter(Number.isFinite);
    const max = Math.max(...values, 0);
    const min = Math.min(...values, 0);
    return rows.map(row => ({ ...row, bar: Number.isFinite(Number(row.score)) && max > min ? (Number(row.score) - min) / (max - min) : 1 }));
  };
  const search = pick('fused', 'dense', 'sparse');
  return [
    { key: 'search', orb: 'searching', ran: Boolean(search?.ran), rows: bars(search?.rows ?? []), unit: search?.unit },
    { key: 'graph', orb: 'linking', ran: Boolean(stage('graph')?.ran), rows: bars(stage('graph')?.rows ?? []), unit: 'graph' },
    { key: 'rerank', orb: 'ranking', ran: Boolean(stage('rerank')?.ran), rows: bars(stage('rerank')?.rows ?? []), unit: 'logit' },
    { key: 'write', orb: 'composing', ran: view.selected.length > 0,
      rows: view.selected.map((item, index) => ({ rank: item.number ?? index + 1, title: item.title, section: Array.isArray(item.section_path) ? item.section_path.join(' › ') : item.section_path, excerpt: item.text, score: '', bar: null })) },
  ];
}
