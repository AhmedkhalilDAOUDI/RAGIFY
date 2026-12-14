// RAGIFY workspace: ask with a living orb, streamed cited answers, hover popovers, history rail,
// documents slide-over, drop-anywhere upload, research replay and the knowledge graph.
import { applyI18n, getLang, mountLangSwitch, t } from './i18n.mjs';
import './i18n-workspace.mjs';
import './i18n-app.mjs';
import { apiRequest, mapApiError } from './api.mjs';
import { createSSEParser } from './sse.mjs';
import { tokenizeCitations } from './citations.mjs';
import { buildResearchView, passageText } from './research.mjs';
import { createOrb, mountOrbs } from './orb.mjs';
import { createLivingOrb } from './living-orb.mjs';
import { prefetch, warpIn, warpOut } from './warp.mjs';
import { play, setSound, soundOn } from './sound.mjs';
import { cleanAnswer, exampleQuestions, historyEntry, pushHistory, readHistory, replaySteps, writeHistory } from './workspace-logic.mjs';

const $ = id => document.getElementById(id);
const el = (tag, className, text) => {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = String(text);
  return node;
};
const orbCanvas = (className, dots) => { const c = el('canvas', className); c.setAttribute('aria-hidden', 'true'); c.dataset.dots = dots; return c; };

let documents = [];
let graphNodes = [];
let history = readHistory(localStorage);
let busy = false;
let maxBytes = 25 * 1024 * 1024;
let pendingDelete = null;
let emptyOrb = null;
const ALLOWED = /\.(pdf|docx|md|txt)$/i;
const sizeText = () => `${Math.round(maxBytes / 1024 / 1024)} ${getLang() === 'fr' ? 'Mo' : 'MB'}`;

document.documentElement.lang = getLang();
applyI18n();
mountLangSwitch(document.querySelector('.lang'));
mountOrbs(document);
const brandOrb = $('brand-orb').orb;
const uploadOrb = $('upload-orb').orb;

/* ---------- Working state: beams and the logo orb ---------- */
let working = 0;
function work(delta) {
  working = Math.max(0, working + delta);
  const on = String(working > 0);
  $('bar').dataset.busy = on;
  $('field').dataset.busy = on;
  brandOrb?.setState(working ? 'searching' : 'brand');
}

/* ---------- Toasts ---------- */
function toast(text, bad = false) {
  const item = el('div', `toast${bad ? ' bad' : ''}`, text);
  $('toasts').append(item);
  setTimeout(() => item.remove(), 5200);
}

/* ---------- Empty state ---------- */
function renderEmpty() {
  emptyOrb?.destroy?.();
  const box = el('div', 'empty');
  const canvas = orbCanvas('', 360);
  box.append(canvas, el('h1', '', t('app.emptyTitle')), el('p', '', documents.length ? t('app.emptyText') : t('app.noDocsText')));
  const list = el('div', 'suggestions');
  for (const q of exampleQuestions(documents, graphNodes, t)) {
    const button = el('button', '', q);
    button.type = 'button';
    button.addEventListener('click', () => submit(q));
    list.append(button);
  }
  if (documents.length) box.append(list);
  $('thread').replaceChildren(box);
  emptyOrb = createLivingOrb(canvas, { dots: 500 });
  markHistory(null);
}
const listen = () => {
  if (!emptyOrb || !document.contains(document.querySelector('.empty'))) return;
  emptyOrb.setState(document.activeElement === $('question') || $('question').value ? 'listening' : 'idle');
};
for (const type of ['focus', 'blur', 'input']) $('question').addEventListener(type, listen);

/* ---------- Citation popovers (hover; keyboard focus too) ---------- */
const pop = $('popover');
function showPopover(button, source) {
  pop.replaceChildren(
    el('strong', '', `[${source.number}] ${source.title || t('documents.untitled')}`),
    el('small', '', [source.page != null ? t('app.page', { page: source.page }) : null, source.section || null].filter(Boolean).join(' · ')),
    el('p', '', passageText(source.text)),
  );
  pop.classList.add('show');
  const r = button.getBoundingClientRect();
  const w = pop.offsetWidth;
  const h = pop.offsetHeight;
  const left = Math.min(innerWidth - w - 12, Math.max(12, r.left + r.width / 2 - w / 2));
  const top = r.top - h - 10 > 8 ? r.top - h - 10 : r.bottom + 10;
  pop.style.left = `${left}px`;
  pop.style.top = `${top}px`;
}
const hidePopover = () => pop.classList.remove('show');

const flatSource = source => {
  const c = source.candidate ?? source;
  return { number: source.number, title: c.title ?? null, page: c.page ?? null,
    section: Array.isArray(c.section_path) ? c.section_path.join(' › ') : c.section_path ?? c.section ?? null, text: c.text ?? '' };
};

function renderAnswer(container, text, sources) {
  const byNumber = new Map(sources.map(source => [Number(source.number), flatSource(source)]));
  container.replaceChildren();
  for (const part of tokenizeCitations(text)) {
    if (part.type === 'text') { container.append(document.createTextNode(part.value)); continue; }
    const found = part.numbers.filter(n => byNumber.has(n));
    if (!found.length) { container.append(document.createTextNode(part.label)); continue; }
    found.forEach(n => {
      const source = byNumber.get(n);
      const button = el('button', 'cite', n);
      button.type = 'button';
      button.setAttribute('aria-label', t('app.source', { number: n }));
      button.addEventListener('pointerenter', () => showPopover(button, source));
      button.addEventListener('focus', () => showPopover(button, source));
      button.addEventListener('pointerleave', hidePopover);
      button.addEventListener('blur', hidePopover);
      container.append(button);
    });
  }
}

/* ---------- Asking ---------- */
function stepLabel(node, key) { node.textContent = t(key); node.dataset.key = key; }

function failure(turn, kind, retry) {
  turn.querySelector('.thinking, .answer-row')?.remove();
  const box = el('div', 'failure');
  const canvas = orbCanvas('', 160);
  const message = { busy: 'app.err.busy', mode: 'app.err.mode', ended: 'app.err.ended' }[kind] ?? 'app.err.failed';
  const action = el('button', 'button', t(kind === 'mode' ? 'app.openSettings' : 'app.tryAgain'));
  action.type = 'button';
  action.addEventListener('click', () => {
    if (kind === 'mode') { openSettings(true); $('mode').value = 'hybrid_rerank'; return; }
    box.remove();
    retry();
  });
  box.append(canvas, el('p', '', t(message)), action);
  turn.append(box);
  createLivingOrb(canvas, { state: 'failed', dots: 160 });
  play('failed');
}

function errorKind(error) {
  if (error?.status === 429 || error?.status === 503 || error?.status >= 500) return 'busy';
  if (error?.status === 409) return 'mode';
  if (error?.kind) return error.kind;
  return 'failed';
}

function answerBlock(turn) {
  turn.querySelector('.thinking')?.remove();
  const row = el('div', 'answer-row');
  const canvas = orbCanvas('', 70);
  const body = el('div');
  const status = el('span', 'answer-status');
  const answer = el('div', 'answer');
  body.append(status, answer);
  row.append(canvas, body);
  turn.append(row);
  return { row, status, answer, orb: createLivingOrb(canvas, { state: 'composing', dots: 70 }) };
}

async function ask(question, settings, turn) {
  const thinking = el('div', 'thinking');
  const canvas = orbCanvas('', 300);
  const step = el('p', 'step');
  thinking.append(canvas, step);
  turn.append(thinking);
  const llmOnly = settings.mode === 'llm_only';
  const orb = createLivingOrb(canvas, { state: llmOnly ? 'composing' : 'searching', dots: 300 });
  stepLabel(step, llmOnly ? 'app.step.thinking' : 'app.step.searching');
  thinking.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });

  let block = null;
  let partial = '';
  let done = false;
  const parser = createSSEParser(({ event, data }) => {
    if (event === 'retrieved') { orb.setState('ranking'); stepLabel(step, 'app.step.reading'); }
    if (event === 'delta') {
      if (!block) { block = answerBlock(turn); stepLabel(block.status, 'app.step.writing'); }
      partial += data;
      block.answer.textContent = partial;
    }
    if (event === 'reset') {
      partial = '';
      if (block) { block.answer.textContent = ''; block.orb.setState('verifying'); stepLabel(block.status, 'app.step.retrying'); }
    }
    if (event === 'error') { const e = new Error(data?.detail || 'error'); e.kind = 'failed'; throw e; }
    if (event === 'final') {
      done = true;
      block ??= answerBlock(turn);
      const insufficient = Boolean(data.insufficient_evidence);
      const sources = data.sources ?? [];
      const text = cleanAnswer(data.answer, insufficient) || (insufficient ? t('app.insufficientText') : '');
      block.orb.setState(insufficient ? 'failed' : 'done');
      block.status.className = `answer-status${insufficient ? '' : ' ok'}`;
      stepLabel(block.status, insufficient ? 'app.insufficient' : sources.length ? 'app.done' : 'app.doneNoSources');
      block.answer.classList.toggle('insufficient', insufficient);
      renderAnswer(block.answer, text, sources);
      if (settings.research && data.trace) turn.append(replay(data));
      play(insufficient ? 'failed' : 'ready');
      const entry = historyEntry({ question, answer: text, sources, insufficient, mode: settings.mode });
      turn.dataset.historyId = entry.id;
      history = pushHistory(history, entry);
      writeHistory(localStorage, history);
      renderHistory();
      markHistory(entry.id);
    }
  });

  try {
    const response = await apiRequest('/api/query/stream', {
      method: 'POST', raw: true,
      body: { question, mode: settings.mode, top_k: settings.topK, research: settings.research },
    });
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    for (;;) {
      const { value, done: end } = await reader.read();
      if (end) break;
      parser.push(decoder.decode(value, { stream: true }));
    }
    parser.push(decoder.decode());
    parser.finish();
    if (!done) { const e = new Error('ended'); e.kind = 'ended'; throw e; }
  } catch (error) {
    failure(turn, errorKind(error), () => ask(question, settings, turn));
  }
}

function currentSettings() {
  return { mode: $('mode').value, topK: Number($('top-k').value), research: $('research').checked };
}

async function submit(text) {
  const question = (text ?? $('question').value).trim();
  if (!question || busy) return;
  busy = true;
  $('send').disabled = true;
  $('question').value = '';
  autosize();
  openSettings(false);
  if (document.querySelector('.empty') || $('thread').dataset.view === 'history') { $('thread').replaceChildren(); delete $('thread').dataset.view; }
  emptyOrb = null;
  const turn = el('article', 'turn');
  turn.append(el('h2', 'turn-question', question));
  $('thread').append(turn);
  work(1);
  try { await ask(question, currentSettings(), turn); } finally {
    work(-1);
    busy = false;
    $('send').disabled = false;
  }
}

$('ask-form').addEventListener('submit', event => { event.preventDefault(); submit(); });
function autosize() { const q = $('question'); q.style.height = 'auto'; q.style.height = `${Math.min(180, q.scrollHeight)}px`; }
$('question').addEventListener('input', autosize);
$('question').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) { event.preventDefault(); submit(); }
});

/* ---------- Search settings popover ---------- */
function openSettings(open) {
  $('settings-pop').hidden = !open;
  $('settings').setAttribute('aria-expanded', String(open));
}
$('settings').addEventListener('click', () => openSettings($('settings-pop').hidden));
document.addEventListener('pointerdown', event => {
  if (!$('settings-pop').hidden && !$('settings-pop').contains(event.target) && !$('settings').contains(event.target)) openSettings(false);
});
const setTopK = value => { $('top-k').value = String(Math.max(1, Math.min(40, value))); $('top-k').textContent = $('top-k').value; };
$('fewer').addEventListener('click', () => setTopK(Number($('top-k').value) - 1));
$('more').addEventListener('click', () => setTopK(Number($('top-k').value) + 1));
$('mode').addEventListener('change', () => {
  const noSearch = $('mode').value === 'full_context' || $('mode').value === 'llm_only';
  $('fewer').disabled = $('more').disabled = noSearch;
});

/* ---------- Research replay ---------- */
function replay(result) {
  const view = buildResearchView(result);
  const steps = replaySteps(view);
  const box = el('section', 'replay');
  const rail = el('div', 'replay-rail');
  const card = el('div', 'replay-card');
  const buttons = [];
  const show = index => {
    buttons.forEach((b, i) => b.setAttribute('aria-pressed', String(i === index)));
    const s = steps[index];
    card.replaceChildren();
    const head = el('h4', '', t(`app.replay.${s.key}`));
    head.append(el('small', '', s.ran ? `${s.rows.length} ${t(`app.replay.${s.key}Text`)}` : t('app.replay.notRun')));
    card.append(head);
    for (const row of s.rows) {
      const line = el('div', 'replay-row');
      const what = el('span', '', [row.title || row.chunkId, row.section].filter(Boolean).join(' · '));
      if (row.excerpt) what.append(el('small', '', passageText(row.excerpt)));
      if (row.detail) what.append(el('em', '', row.detail));
      const bar = el('div');
      if (row.bar != null) {
        const track = el('div', 'score');
        const fill = el('i');
        fill.style.width = `${Math.round(Math.max(0.04, row.bar) * 100)}%`;
        track.append(fill);
        bar.append(track, el('small', '', `${row.score} ${s.unit ?? ''}`));
      }
      line.append(el('b', '', row.rank), what, bar);
      card.append(line);
    }
    if (index === 3) {
      const seconds = Object.values(result.timings_s ?? {}).reduce((a, b) => a + (Number(b) || 0), 0).toFixed(1);
      card.append(el('p', 'replay-meta', t('app.replay.meta', { model: view.model ?? '—', prompt: view.promptVersion ?? '—', seconds })));
    }
  };
  steps.forEach((s, index) => {
    const b = el('button');
    b.type = 'button';
    b.disabled = !s.ran;
    const c = orbCanvas('', 80);
    b.append(c, el('span', '', `${t(`app.replay.${s.key}`)} · ${s.rows.length}`));
    b.addEventListener('click', () => show(index));
    rail.append(b);
    if (index < steps.length - 1) rail.append(el('i'));
    buttons.push(b);
    requestAnimationFrame(() => createOrb(c, { state: s.ran ? s.orb : 'idle', dots: 80 }));
  });
  box.append(rail, card);
  const first = steps.findIndex(s => s.key === 'rerank' && s.ran);
  show(first >= 0 ? first : Math.max(0, steps.findIndex(s => s.ran)));
  return box;
}

/* ---------- History rail ---------- */
function markHistory(id) {
  for (const b of $('history-list').querySelectorAll('button')) b.setAttribute('aria-current', String(b.dataset.id === id));
}
function renderHistory() {
  $('history-list').replaceChildren(...history.map(entry => {
    const li = el('li');
    const b = el('button', '', entry.question);
    b.type = 'button';
    b.dataset.id = entry.id;
    b.title = entry.question;
    b.addEventListener('click', () => showEntry(entry));
    li.append(b);
    return li;
  }));
  $('history-empty').hidden = history.length > 0;
  $('clear-history').hidden = history.length === 0;
}
function showEntry(entry) {
  if (busy) return;
  hidePopover();
  const turn = el('article', 'turn');
  turn.append(el('h2', 'turn-question', entry.question));
  const block = answerBlock(turn);
  block.orb.setState(entry.insufficient ? 'failed' : 'done');
  block.status.className = `answer-status${entry.insufficient ? '' : ' ok'}`;
  stepLabel(block.status, entry.insufficient ? 'app.insufficient' : entry.sources.length ? 'app.done' : 'app.doneNoSources');
  renderAnswer(block.answer, entry.answer, entry.sources);
  $('thread').replaceChildren(turn);
  $('thread').dataset.view = 'history';
  emptyOrb = null;
  markHistory(entry.id);
}
$('new-question').addEventListener('click', () => { if (!busy) { delete $('thread').dataset.view; renderEmpty(); $('question').focus(); } });
$('clear-history').addEventListener('click', () => {
  history = [];
  writeHistory(localStorage, history);
  renderHistory();
  if ($('thread').dataset.view === 'history') renderEmpty();
});

/* ---------- Documents slide-over ---------- */
function openDocs(open) {
  $('docs').classList.toggle('open', open);
  $('docs').setAttribute('aria-hidden', String(!open));
  $('docs').inert = !open;
  $('scrim').classList.toggle('show', open);
  $('docs-toggle').setAttribute('aria-expanded', String(open));
  if (open) $('docs-close').focus();
}
$('docs-toggle').addEventListener('click', () => openDocs(!$('docs').classList.contains('open')));
$('docs-close').addEventListener('click', () => openDocs(false));
$('scrim').addEventListener('click', () => openDocs(false));

const kindOf = doc => (String(doc.filename || '').match(/\.(\w+)$/)?.[1] ?? 'doc').toUpperCase().slice(0, 4);
function renderDocs() {
  const passages = documents.reduce((sum, doc) => sum + (doc.chunks ?? 0), 0);
  $('docs-count').textContent = String(documents.length);
  $('docs-summary').textContent = !documents.length ? t('app.docsSummary.none')
    : documents.length === 1 ? t('app.docsSummary.one', { passages }) : t('app.docsSummary', { files: documents.length, passages });
  $('drop-rules').textContent = $('drop-overlay-rules').textContent = t('app.dropRules', { size: sizeText() });
  $('doc-list').replaceChildren(...documents.map(doc => {
    const li = el('li');
    const name = doc.title || doc.filename || t('documents.untitled');
    const info = el('div');
    const date = doc.indexed_at ? new Date(doc.indexed_at).toLocaleDateString(getLang() === 'fr' ? 'fr-FR' : 'en-GB', { day: 'numeric', month: 'short' }) : '';
    const pages = doc.pages == null ? '' : doc.pages === 1 ? t('app.pages.one') : t('app.pages', { count: doc.pages });
    info.append(el('strong', '', name), el('small', '', t('app.docMeta', { pages, passages: doc.chunks ?? 0, date }).replace(/^ · | · $/g, '')));
    for (const warning of doc.warnings ?? []) info.append(el('small', 'warn', typeof warning === 'string' ? warning : warning.message ?? ''));
    const remove = el('button', 'icon');
    remove.type = 'button';
    remove.setAttribute('aria-label', t('app.deleteFile', { name }));
    remove.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M10 7V5h4v2M7 7l1 12h8l1-12"/></svg>';
    remove.addEventListener('click', () => {
      pendingDelete = doc;
      $('delete-message').textContent = t('app.deleteMessage', { name, passages: doc.chunks ?? 0 });
      $('delete-dialog').showModal();
    });
    li.append(el('span', 'kind', kindOf(doc)), info, remove);
    return li;
  }));
}

async function loadDocuments() {
  $('docs-status').textContent = t('app.loadingDocs');
  try {
    documents = await apiRequest('/api/documents');
    $('docs-status').textContent = '';
  } catch (error) {
    $('docs-status').textContent = error.message;
  }
  renderDocs();
  try { graphNodes = documents.length ? (await apiRequest('/api/graph?limit=30')).nodes ?? [] : []; } catch { graphNodes = []; }
  if (document.querySelector('.empty')) renderEmpty();
}

$('delete-cancel').addEventListener('click', () => $('delete-dialog').close());
$('delete-confirm').addEventListener('click', async () => {
  if (!pendingDelete) return;
  const doc = pendingDelete;
  $('delete-confirm').disabled = true;
  try {
    await apiRequest(`/api/documents/${encodeURIComponent(doc.doc_id)}`, { method: 'DELETE' });
    toast(t('app.deleted', { name: doc.title || doc.filename }));
    await loadDocuments();
  } catch (error) { toast(error.message, true); }
  finally { $('delete-confirm').disabled = false; pendingDelete = null; $('delete-dialog').close(); }
});

/* ---------- Drop anywhere: the file flies into the orb, which narrates indexing ---------- */
let dragDepth = 0;
const hasFiles = event => [...(event.dataTransfer?.types ?? [])].includes('Files');
addEventListener('dragenter', event => { if (!hasFiles(event)) return; event.preventDefault(); dragDepth++; $('drop-overlay').classList.add('show'); });
addEventListener('dragover', event => { if (hasFiles(event)) event.preventDefault(); });
addEventListener('dragleave', () => { dragDepth = Math.max(0, dragDepth - 1); if (!dragDepth) $('drop-overlay').classList.remove('show'); });
addEventListener('drop', event => {
  if (!hasFiles(event)) return;
  event.preventDefault();
  dragDepth = 0;
  $('drop-overlay').classList.remove('show');
  enqueue([...event.dataTransfer.files], { x: event.clientX, y: event.clientY });
});
$('file-input').addEventListener('change', event => {
  const r = $('docs-toggle').getBoundingClientRect();
  enqueue([...event.target.files], { x: r.left, y: r.bottom });
  event.target.value = '';
});

let queue = Promise.resolve();
const enqueue = (files, from) => { for (const file of files) queue = queue.then(() => upload(file, from)); };
const wait = ms => new Promise(resolve => setTimeout(resolve, ms));

function narrator() {
  const empty = document.querySelector('.empty canvas');
  if (empty && emptyOrb && empty.getBoundingClientRect().bottom > 0) {
    const label = document.querySelector('.empty p');
    return { canvas: empty, orb: emptyOrb, say: text => { label.textContent = text; }, end: () => {} };
  }
  $('upload-hud').hidden = false;
  return { canvas: $('upload-orb'), orb: uploadOrb, say: text => { $('upload-step').textContent = text; }, end: () => { $('upload-hud').hidden = true; } };
}

function fly(name, from, target) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return Promise.resolve();
  const card = el('div', 'flying', name);
  document.body.append(card);
  const r = target.getBoundingClientRect();
  const dx = r.left + r.width / 2 - from.x;
  const dy = r.top + r.height / 2 - from.y;
  card.style.left = `${from.x}px`;
  card.style.top = `${from.y}px`;
  return card.animate([
    { transform: 'translate(-50%, -50%) scale(1)', opacity: 1 },
    { transform: `translate(calc(-50% + ${dx}px), calc(-50% + ${dy}px)) scale(0.25)`, opacity: 0 },
  ], { duration: 650, easing: 'cubic-bezier(.5,0,.2,1)' }).finished.then(() => card.remove());
}

async function upload(file, from) {
  if (!ALLOWED.test(file.name)) { toast(t('app.up.unsupported', { name: file.name }), true); play('failed'); return; }
  if (file.size > maxBytes) { toast(t('app.up.tooLarge', { name: file.name, size: sizeText() }), true); play('failed'); return; }
  const n = narrator();
  $('upload-file').textContent = file.name;
  work(1);
  await fly(file.name, from, n.canvas);
  play('absorb');
  n.orb.setState('reading');
  n.say(t('app.up.reading', { name: file.name }));
  try {
    const report = await new Promise((resolve, reject) => {
      const request = new XMLHttpRequest();
      request.open('POST', '/api/documents');
      request.upload.onload = () => { n.orb.setState('embedding'); n.say(t('app.up.embedding')); };
      request.onload = () => {
        let payload = {};
        try { payload = JSON.parse(request.responseText); } catch { /* handled below */ }
        if (request.status >= 200 && request.status < 300) resolve(payload);
        else reject(mapApiError(request.status, payload.detail, request.getResponseHeader('Retry-After')));
      };
      request.onerror = () => reject(mapApiError(0));
      const body = new FormData();
      body.append('file', file);
      request.send(body);
    });
    n.orb.setState('linking');
    n.say(t('app.up.linking'));
    await wait(700);
    n.orb.setState('done');
    n.say(t('app.up.ready'));
    play('ready');
    toast(t(report.duplicate ? 'app.up.duplicate' : 'app.up.done', { name: file.name, passages: report.chunks ?? '?' }));
    await wait(900);
    await loadDocuments();
  } catch (error) {
    n.orb.setState('failed');
    play('failed');
    toast(t('app.up.failed', { name: file.name, reason: error.message }), true);
    await wait(1400);
  } finally {
    n.orb.setState('idle');
    n.end();
    work(-1);
  }
}

/* ---------- Views ---------- */
let graphModule = null;
async function showView(name) {
  const graph = name === 'graph';
  $('ask-view').hidden = graph;
  $('graph-view').hidden = !graph;
  $('view-ask').setAttribute('aria-selected', String(!graph));
  $('view-graph').setAttribute('aria-selected', String(graph));
  hidePopover();
  if (graph) {
    graphModule ??= await import('./graph-orbs.mjs');
    graphModule.showGraph($('graph-view'), { request: path => apiRequest(path), documents });
  } else graphModule?.hideGraph?.();
}
$('view-ask').addEventListener('click', () => showView('ask'));
$('view-graph').addEventListener('click', () => showView('graph'));

/* ---------- Escape closes panels and popovers ---------- */
addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  hidePopover();
  openSettings(false);
  if ($('docs').classList.contains('open')) openDocs(false);
});

/* ---------- Sound toggle ---------- */
function syncSound() {
  $('sound-toggle').setAttribute('aria-pressed', String(soundOn()));
  $('sound-toggle').querySelector('.wave').style.display = soundOn() ? '' : 'none';
  $('sound-toggle').querySelector('.mute').style.display = soundOn() ? 'none' : '';
}
$('sound-toggle').addEventListener('click', () => { setSound(!soundOn()); syncSound(); });
syncSound();

/* ---------- Language changes re-render dynamic text ---------- */
document.addEventListener('langchange', () => {
  renderDocs();
  if (document.querySelector('.empty')) renderEmpty();
  for (const node of document.querySelectorAll('[data-key]')) node.textContent = t(node.dataset.key);
});

renderHistory();
renderEmpty();

/* ---------- Fly-through to and from the landing page (js/warp.mjs) ---------- */
document.documentElement.classList.remove('booting');
warpIn(document.querySelector('.empty canvas'));
prefetch(['/', '/css/home.css', '/js/home.mjs', '/js/more.mjs', '/js/hero-words.mjs']);
document.querySelector('.bar .brand').addEventListener('click', event => {
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.button) return;
  event.preventDefault();
  warpOut(document.querySelector('.empty canvas') ?? $('brand-orb'), event.currentTarget.href);
});
apiRequest('/api/health').then(health => {
  if (Number.isInteger(health?.max_upload_bytes) && health.max_upload_bytes > 0) maxBytes = health.max_upload_bytes;
  renderDocs();
  loadDocuments();
}).catch(() => { renderDocs(); loadDocuments(); });
