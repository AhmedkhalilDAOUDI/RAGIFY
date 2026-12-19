import { addStrings, applyI18n, getLang, mountLangSwitch, setLang, t } from './i18n.mjs';
import './i18n-workspace.mjs';
import { apiRequest, mapApiError } from './api.mjs';
import { createSSEParser } from './sse.mjs';
import { tokenizeCitations } from './citations.mjs';
import { buildResearchView, passageText } from './research.mjs';
import { mountLogo } from './logo.mjs';
import { mountGraph } from './graph.mjs';
import { createOrb, mountOrbs } from './orb.mjs';
import { mountGoo, mountMosaic, revealWave } from './fx.mjs';
import { visi, mountVisi } from './visi.mjs';
import { mountGuide } from './guide.mjs';
import { mountBackdrop } from './backdrop.mjs';
import { mountGooSelect } from './goo-select.mjs';

const $ = id => document.getElementById(id);
const node = (tag, className, content) => {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (content != null) element.textContent = String(content);
  return element;
};
let pendingDelete = null;
let busy = false;

document.documentElement.lang = getLang();
applyI18n();
mountLangSwitch(document.querySelector('[data-lang-switch]'));
const logos = [...document.querySelectorAll('[data-logo]')].map(mountLogo);
const graph = mountGraph($('graph-view'), {
  request: path => apiRequest(path),
  onAsk: question => { openAssistant(); askAssistant(question); },
});
let currentDocuments = null;
let documentsOffline = false;
let requestOffline = false;
const reviewStrings = {
  en: {
    'review.documents': 'Documents +', 'review.loading': 'Checking documents…',
    'review.offline': 'Server unavailable. Your question cannot be sent right now.',
    'review.empty': 'Add a document to start.', 'review.indexing': 'Indexing documents…',
    'review.ready.one': '{count} document ready', 'review.ready.other': '{count} documents ready',
    'review.close': 'Close source', 'review.source': 'Source passage',
  },
  fr: {
    'review.documents': 'Documents +', 'review.loading': 'Vérification des documents…',
    'review.offline': 'Serveur indisponible. Votre question ne peut pas être envoyée.',
    'review.empty': 'Ajoutez un document pour commencer.', 'review.indexing': 'Indexation des documents…',
    'review.ready.one': '{count} document prêt', 'review.ready.other': '{count} documents prêts',
    'review.close': 'Fermer la source', 'review.source': 'Passage source',
  },
};
addStrings(reviewStrings);
applyI18n(document);
function updateReadiness() {
  const status = $('workspace-readiness');
  const offline = documentsOffline || requestOffline;
  status.classList.toggle('offline', offline);
  $('send').disabled = busy || offline;
  const ready = currentDocuments?.filter(doc => !doc.status || doc.status === 'indexed' || doc.status === 'ready').length || 0;
  const indexing = uploading || currentDocuments?.some(doc => ['uploading', 'indexing', 'processing', 'pending'].includes(doc.status));
  const key = offline ? 'offline' : indexing ? 'indexing' : !currentDocuments ? 'loading' : !ready ? 'empty' : ready === 1 ? 'ready.one' : 'ready.other';
  localized(status, 'review.' + key, { count: ready });
}
function candidateFilename(candidate) {
  return candidate.filename || currentDocuments?.find(doc => doc.doc_id === (candidate.doc_id || candidate.document_id))?.filename;
}
const researchResults = new WeakMap();
const sourceCards = new WeakMap();
function localized(element, key, vars = {}) {
  element.dataset.i18nDynamic = key;
  element.dataset.i18nVars = JSON.stringify(vars);
  element.textContent = t(key, vars);
  return element;
}
// A small orb plus a label that names the pipeline step running now.
function orbStatus(state) {
  const wrap = node('div', 'orb-status');
  const canvas = document.createElement('canvas');
  canvas.className = 'orb-dot';
  canvas.setAttribute('aria-hidden', 'true');
  const label = node('span', 'orb-label');
  wrap.append(canvas, label);
  const orb = createOrb(canvas, { state, dots: 110 });
  const set = (next, key = `orb.${next}`) => { orb.setState(next); wrap.dataset.state = next; localized(label, key); };
  set(state);
  return { el: wrap, set };
}
// The empty conversation: a short invitation; Visi itself is the guide that travels the workspace.
function emptyChat(key) {
  const box = node('div', 'chat-empty');
  box.append(localized(node('p'), key));
  return box;
}
const listen = () => {
  if (answering) return;
  if (document.activeElement === $('question') || $('question').value) visi.listen(); else visi.idle();
};
function warningNode(warning) {
  const page = /^Page (\d+) has little or no extractable text; OCR was not provided\.$/.exec(warning);
  return page ? localized(node('p', 'error'), 'documents.ocrWarning', { page: page[1] }) : node('p', 'error', warning);
}
// There are no accounts: everyone who opens the workspace shares it.
async function showWorkspace() {
  $('workspace').hidden = false;
  window.scrollTo(0, 0);
  guide.greet();
  await loadDocuments();
}

function handleError(error, target) {
  if (target) target.textContent = error?.message || t('api.failed');
}

function showView(name) {
  const graphView = name === 'graph';
  $('ask-view').hidden = graphView;
  $('graph-view').hidden = !graphView;
  for (const tab of document.querySelectorAll('.view-switch [role="tab"]')) {
    const isGraph = tab.id === 'view-graph' || tab.dataset.view === 'graph';
    tab.setAttribute('aria-selected', String(isGraph === graphView));
  }
  if (graphView) graph.show().catch(error => handleError(error));
}
$('view-ask').addEventListener('click', () => showView('ask'));
$('view-graph').addEventListener('click', () => showView('graph'));
for (const tab of document.querySelectorAll('[data-view]')) tab.addEventListener('click', () => showView(tab.dataset.view));

function renderDocuments(documents) {
  const list = $('document-list');
  list.replaceChildren();
  delete $('library-status').dataset.i18nDynamic;
    $('library-status').textContent = documents.length
      ? t(documents.length === 1 ? 'documents.count.one' : 'documents.count.other', { count: documents.length })
      : t('documents.none');
    for (const document of documents) {
      const card = node('article', 'document-card');
      card.append(node('h3', '', document.title || document.filename || t('documents.untitled')));
      card.append(node('p', '', document.filename || ''));
      const facts = [
        document.pages != null ? t('documents.pages', { count: document.pages }) : null,
        document.chunks != null ? t('documents.chunks', { count: document.chunks }) : null,
        document.indexed_at ? new Date(document.indexed_at).toLocaleDateString(getLang() === 'fr' ? 'fr-FR' : undefined) : null,
      ].filter(Boolean);
      card.append(node('p', '', facts.join(', ')));
      if (document.status) card.append(node('p', '', document.status === 'indexed' ? t('documents.status.indexed') : document.status));
      for (const warning of document.warnings || []) card.append(warningNode(warning));
      const remove = node('button', '', t('documents.delete'));
      remove.type = 'button';
      remove.addEventListener('click', () => {
        pendingDelete = document.doc_id;
        if (document.title || document.filename) {
          delete $('delete-message').dataset.i18nDynamic;
          $('delete-message').textContent = document.title || document.filename;
        } else localized($('delete-message'), 'documents.this');
        $('delete-dialog').showModal();
      });
      card.append(remove);
      list.append(card);
    }
}
async function loadDocuments() {
  currentDocuments = null;
  localized($('library-status'), 'documents.loading');
  $('document-list').replaceChildren();
  try {
    const documents = await apiRequest('/api/documents');
    currentDocuments = documents;
    documentsOffline = requestOffline = false;
    renderDocuments(documents);
  } catch (error) { documentsOffline = true; delete $('library-status').dataset.i18nDynamic; handleError(error, $('library-status')); }
  updateReadiness();
}
$('refresh-docs').addEventListener('click', loadDocuments);
$('cancel-delete').addEventListener('click', () => $('delete-dialog').close());
$('confirm-delete').addEventListener('click', async () => {
  if (!pendingDelete) return;
  const button = $('confirm-delete');
  button.disabled = true;
  try {
    await apiRequest(`/api/documents/${encodeURIComponent(pendingDelete)}`, { method: 'DELETE' });
    $('delete-dialog').close();
    pendingDelete = null;
    await loadDocuments();
  } catch (error) { handleError(error, $('library-status')); $('delete-dialog').close(); }
  finally { button.disabled = false; }
});

const allowed = /\.(pdf|docx|md|txt)$/i;
let maxBytes = 25 * 1024 * 1024;
const uploadSize = () => `${Math.round(maxBytes / 1024 / 1024)} ${getLang() === 'fr' ? 'Mo' : 'MB'}`;
const updateDropText = () => { document.querySelector('[data-i18n="workspace.drop"]').textContent = t('workspace.drop', { size: uploadSize() }); };
updateDropText();
const uploadLimitReady = apiRequest('/api/health').then(health => {
  if (Number.isInteger(health.max_upload_bytes) && health.max_upload_bytes > 0) maxBytes = health.max_upload_bytes;
}).catch(() => {}).then(updateDropText);
function uploadFiles(files) { for (const file of files) uploadFile(file); }
async function uploadFile(file) {
  await uploadLimitReady;
  const card = node('div', 'upload-card');
  uploading++; updateReadiness(); $('dropzone').dataset.beam = 'on';
  const settle = () => { uploading = Math.max(0, uploading - 1); updateReadiness(); if (!uploading) $('dropzone').dataset.beam = 'off'; };
  const step = orbStatus('reading');
  step.el.querySelector('.orb-label').remove();
  card.append(step.el, node('strong', '', file.name));
  const state = localized(node('p'), 'upload.uploading');
  const progress = node('progress');
  progress.max = 100;
  progress.value = 0;
  card.append(state, progress);
  $('upload-list').prepend(card);
  const id = Symbol(file.name);
  const tell = (info) => guide.status(id, { name: file.name, ...info });
  if (!allowed.test(file.name) || file.size > maxBytes) {
    card.classList.add('failed');
    step.set('failed');
    localized(state, !allowed.test(file.name) ? 'upload.unsupported' : 'upload.tooLarge', { size: uploadSize() });
    tell({ state: 'failed', key: !allowed.test(file.name) ? 'upload.unsupported' : 'upload.tooLarge', vars: { size: uploadSize() } });
    progress.remove();
    settle();
    return;
  }
  const request = new XMLHttpRequest();
  request.open('POST', '/api/documents');
  request.upload.onprogress = event => {
    if (event.lengthComputable) progress.value = Math.round(event.loaded / event.total * 100);
    tell({ state: 'busy', key: 'upload.uploading', progress: progress.value });
  };
  request.upload.onload = () => { step.set('embedding'); localized(state, 'upload.indexing'); progress.value = 100; tell({ state: 'busy', key: 'upload.indexing' }); };
  request.onload = async () => {
    settle();
    progress.remove();
    if (request.status >= 200 && request.status < 300) {
      try {
        const report = JSON.parse(request.responseText);
        card.classList.add('done');
        step.set('done');
        localized(state, report.duplicate ? 'upload.duplicate' : 'upload.indexed', { pages: report.pages, chunks: report.chunks });
        tell({ state: 'done', key: report.duplicate ? 'upload.duplicate' : 'upload.indexed', vars: { pages: report.pages, chunks: report.chunks } });
        for (const warning of report.warnings || []) card.append(warningNode(warning));
        await loadDocuments();
      } catch (_) { localized(state, 'upload.reportError'); tell({ state: 'failed', key: 'upload.reportError' }); }
    } else {
      let detail;
      try { detail = JSON.parse(request.responseText).detail; } catch (_) { /* Generic message below. */ }
      const error = mapApiError(request.status, detail, request.getResponseHeader('Retry-After'));
      card.classList.add('failed');
      step.set('failed');
      delete state.dataset.i18nDynamic; state.textContent = error.message;
      tell({ state: 'failed', message: error.message });
      handleError(error);
    }
  };
  request.onerror = () => { settle(); progress.remove(); step.set('failed'); card.classList.add('failed'); localized(state, 'upload.failed'); tell({ state: 'failed', key: 'upload.failed' }); };
  tell({ state: 'busy', key: 'upload.uploading', progress: 0 });
  const body = new FormData();
  body.append('file', file);
  request.send(body);
}
$('file-input').addEventListener('change', event => { uploadFiles(event.target.files); event.target.value = ''; });
for (const name of ['dragenter', 'dragover']) $('dropzone').addEventListener(name, event => { event.preventDefault(); $('dropzone').classList.add('drag'); });
for (const name of ['dragleave', 'drop']) $('dropzone').addEventListener(name, event => { event.preventDefault(); $('dropzone').classList.remove('drag'); });
$('dropzone').addEventListener('drop', event => uploadFiles(event.dataTransfer.files));

function sourceCard(source) {
  const candidate = source.candidate || source;
  const number = source.number;
  const card = node('article', 'source-card');
  card.id = `source-${number}-${Math.random().toString(36).slice(2)}`;
  card.tabIndex = -1;
  card.dataset.sourceNumber = String(number);
  sourceCards.set(card, source);
  card.append(node('h4', '', `[${number}] ${candidate.title || candidateFilename(candidate) || t('documents.untitled')}`));
  const section = Array.isArray(candidate.section_path) ? candidate.section_path.join(' › ') : candidate.section_path;
  card.append(node('p', 'source-meta', [candidateFilename(candidate), candidate.page != null ? t('source.page', { page: candidate.page }) : null, section || null].filter(Boolean).join(', ')));
  card.append(node('p', '', candidate.text || ''));
  return card;
}
function renderAnswer(container, text, sources) {
  container.replaceChildren();
  for (const part of tokenizeCitations(text)) {
    if (part.type === 'text') { container.append(document.createTextNode(part.value)); continue; }
    const targets = part.numbers.map(number => ({ number, card: sources.querySelector(`[data-source-number="${number}"]`) })).filter(item => item.card);
    if (!targets.length) { container.append(document.createTextNode(part.label)); continue; }
    container.append(document.createTextNode('['));
    targets.forEach(({ number, card }, index) => {
      if (index) container.append(document.createTextNode(', '));
      const button = node('button', 'citation', number);
      button.type = 'button';
      button.dataset.sourceNumber = String(number);
      button.setAttribute('aria-label', t('source.show', { number }));
      button.addEventListener('click', () => {
        const panel = container.parentElement.querySelector('.evidence-preview');
        const content = sourceCard(sourceCards.get(card));
        const close = localized(node('button', 'evidence-close'), 'review.close');
        close.type = 'button';
        close.addEventListener('click', () => { panel.hidden = true; panel.parentElement.classList.remove('has-evidence'); button.focus(); });
        panel.replaceChildren(close, content);
        panel.hidden = false;
        panel.parentElement.classList.add('has-evidence');
        content.focus({ preventScroll: true });
      });
      container.append(button);
    });
    container.append(document.createTextNode(']'));
  }
}
function sourceCell(row) {
  const cell = node('td', 'trace-source');
  cell.append(node('strong', '', row.title || row.chunkId));
  if (row.section) cell.append(node('span', 'trace-section', row.section));
  if (row.excerpt) cell.append(node('span', 'trace-excerpt', passageText(row.excerpt)));
  return cell;
}

function stageTable(stage) {
  const table = node('table', 'trace-table');
  const head = node('tr');
  for (const label of ['#', t('research.source'), stage.unit, ...(stage.key === 'sparse' || stage.key === 'graph' ? [t('research.why')] : [])]) {
    head.append(node('th', '', label));
  }
  table.append(node('thead'));
  table.tHead.append(head);
  const body = node('tbody');
  for (const row of stage.rows) {
    const tr = node('tr');
    tr.append(node('td', 'trace-rank', row.rank), sourceCell(row), node('td', 'trace-score', row.score));
    if (stage.key === 'sparse' || stage.key === 'graph') tr.append(node('td', 'trace-detail', row.detail || '—'));
    body.append(tr);
  }
  table.append(body);
  return table;
}

function renderResearch(result) {
  const data = buildResearchView(result);
  const section = node('section', 'research-view');
  section.append(node('h4', '', t('research.trace')));
  for (const stage of data.stages.filter(item => item.ran)) {
    const details = node('details', 'stage');
    details.append(node('summary', '', `${stage.label} (${stage.rows.length})`));
    details.append(stageTable(stage));
    section.append(details);
  }
  const skipped = data.stages.filter(item => !item.ran).map(item => item.label);
  if (skipped.length) section.append(node('p', 'trace-note', t('research.skipped', { stages: skipped.join(', ') })));

  const selected = node('details', 'stage');
  selected.append(node('summary', '', t('research.context', { count: data.selected.length })));
  const selectedList = node('ol');
  for (const item of data.selected) {
    selectedList.append(node('li', '', `[${item.number}] ${item.title || item.chunk_id}`));
  }
  selected.append(selectedList);
  section.append(selected);

  if (data.dropped.length) {
    const dropped = node('details', 'stage');
    dropped.append(node('summary', '', t('research.dropped', { count: data.dropped.length })));
    const droppedList = node('ol');
    for (const item of data.dropped) droppedList.append(node('li', '', `${item.title || item.chunkId}: ${item.reason}`));
    dropped.append(droppedList);
    section.append(dropped);
  }

  const coverage = data.coverage == null ? t('research.notReturned') : `${Math.round(data.coverage * 100)}%`;
  section.append(node('p', 'trace-note', t('research.coverage', { coverage, prompt: data.promptVersion ?? t('research.notReturned'), model: data.model ?? t('research.notReturned') })));
  const timings = data.timings.map(item => `${item.stage} ${item.seconds}`).join(', ');
  section.append(node('p', 'trace-note', t('research.timings', { timings: timings || t('research.notReturned') })));
  researchResults.set(section, result);
  return section;
}

async function ask(question, mode, topK, research, conversation = $('conversation')) {
  if (conversation.querySelector('.chat-empty')) conversation.replaceChildren();
  conversation.querySelectorAll('.assistant-empty').forEach(item => { item.hidden = true; });
  const turn = node('article', 'turn');
  turn.append(node('h3', 'user-question', question));
  const status = orbStatus(mode === 'llm_only' ? 'composing' : 'searching');
  turn.append(status.el);
  const answer = node('div', 'answer');
  answer.setAttribute('aria-live', 'polite');
  answer.setAttribute('aria-atomic', 'false');
  const sources = node('div', 'source-list');
  const layout = node('div', 'evidence-layout');
  const preview = node('aside', 'evidence-preview');
  preview.hidden = true;
  preview.setAttribute('aria-label', t('review.source'));
  layout.append(answer, preview);
  turn.append(layout);
  conversation.append(turn);
  conversation.scrollTop = conversation.scrollHeight;
  let partial = '';
  let completed = false;
  visi.think();
  backdrop.pulse();
  const parser = createSSEParser(({ event, data }) => {
    if (event === 'retrieved') status.set('composing'); // retrieval and reranking are finished; the model is reading
    if (event === 'delta') { if (!partial) { status.set('composing', 'orb.writing'); visi.speak(); } partial += data; delete answer.dataset.i18nDynamic; answer.textContent = partial; conversation.scrollTop = conversation.scrollHeight; }
    if (event === 'reset') { partial = ''; answer.textContent = ''; status.set('verifying', 'orb.retrying'); }
    if (event === 'error') throw new Error(`${getLang() === 'fr' ? t('answer.failed') : data.detail || t('answer.failed')} ${t('answer.modeHint')}`);
    if (event === 'final') {
      completed = true;
      status.set(data.insufficient_evidence ? 'failed' : 'done', data.insufficient_evidence ? 'orb.insufficient' : 'orb.done');
      visi.idle();
      if (data.insufficient_evidence) visi.feel('unsure', { hold: 3 });
      else { visi.feel('delighted', { hold: 2 }); visi.accent('soft-nod'); }
      answer.classList.toggle('insufficient', Boolean(data.insufficient_evidence));
      sources.replaceChildren(...(data.sources || []).map(sourceCard));
      // The insufficient-evidence flag carries the meaning; the generator's sentinel token is not for readers.
      const text = data.insufficient_evidence ? (data.answer || '').replace(/^\s*INSUFFICIENT_EVIDENCE[:.\s]*/, '') : data.answer;
      delete answer.dataset.i18nDynamic;
      renderAnswer(answer, text || t('answer.insufficient'), sources);
      if (!text) {
        answer.dataset.i18nDynamic = 'answer.insufficient';
        answer.dataset.i18nVars = '{}';
      }
      if (research) turn.append(renderResearch(data));
    }
  });
  try {
    const response = await apiRequest('/api/query/stream', {
      method: 'POST', body: { question, mode, top_k: topK, research }, raw: true,
    });
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      parser.push(decoder.decode(value, { stream: true }));
    }
    parser.push(decoder.decode());
    parser.finish();
    if (!completed) throw new Error(t('answer.streamEnded'));
  } catch (error) {
    if (error.status >= 500 || error instanceof TypeError) { requestOffline = true; updateReadiness(); }
    status.set('failed');
    visi.idle();
    visi.feel('deflated', { hold: 3 });
    delete answer.dataset.i18nDynamic;
    answer.textContent = error.message || t('answer.failed');
    answer.classList.add('answer-error');
    if (error.status === 409) answer.append(document.createTextNode(t('answer.shortHint')));
    handleError(error);
  }
}
$('query-form').addEventListener('submit', async event => {
  event.preventDefault();
  if (busy || documentsOffline || requestOffline) return;
  const question = $('question').value.trim();
  const topK = Number($('top-k').value);
  if (!question || !Number.isInteger(topK) || topK < 1 || topK > 40) { $('top-k').reportValidity(); return; }
  busy = true;
  $('send').disabled = true;
  $('question').value = '';
  $('question-field').dataset.beam = 'on';
  answering++; brandState();
  await ask(question, $('mode').value, topK, $('research-toggle').checked);
  answering--; brandState();
  $('question-field').dataset.beam = 'off';
  busy = false;
  updateReadiness();
});
mountGooSelect($('mode'), document.querySelector('label[for="mode"]'));
$('mode').addEventListener('change', () => {
  $('top-k').disabled = $('mode').value === 'full_context';
});
for (const type of ['focus', 'blur', 'input']) $('question').addEventListener(type, listen);
mountOrbs(document);
// Effects: the brand orb speeds up on hover and while an answer is written; tabs are liquid; the graph loads as a pixel mosaic.
const brandOrb = document.querySelector('.brand-orb')?.orb;
let answering = 0;
const brandState = () => brandOrb?.setState(answering ? 'searching' : 'brand');
document.querySelector('.brand')?.addEventListener('pointerenter', () => brandOrb?.setState('searching'));
document.querySelector('.brand')?.addEventListener('pointerleave', brandState);
document.querySelectorAll('.view-switch').forEach(mountGoo);
mountMosaic($('graph-view').querySelector('.graph-stage'), $('graph-view'));
mountVisi(document.querySelector('[data-visi]'));
// The documents drawer: opened from Visi, closed with its button, Escape or a click elsewhere.
function setLibrary(open = !$('library').classList.contains('open'), focus = false) {
  if ($('library').classList.contains('open') === open) return false;
  $('library').classList.toggle('open', open);
  if (open && focus) $('close-library').focus({ preventScroll: true });
  if (!open && $('library').contains(document.activeElement)) $('visi-button').focus({ preventScroll: true });
  return true;
}
$('close-library').addEventListener('click', () => setLibrary(false));
$('library').addEventListener('keydown', event => { if (event.key === 'Escape') { event.stopPropagation(); setLibrary(false); } });
document.addEventListener('pointerdown', event => {
  if (!$('library').classList.contains('open')) return;
  if (event.target.closest('#library, #guide, dialog')) return;
  setLibrary(false);
});
const backdrop = mountBackdrop($('backdrop'), () => !$('workspace').hidden);
const guide = mountGuide($('guide'), {
  library: setLibrary,
  upload: () => { setLibrary(true); $('file-input').click(); },
  lang: () => setLang(getLang() === 'en' ? 'fr' : 'en'),
  view: name => { if (name === 'graph') setLibrary(false); showView(name); },
  focusQuestion: () => $('question').focus(),
  research: () => { $('research-toggle').checked = !$('research-toggle').checked; return $('research-toggle').checked; },
  chat: () => openAssistant(),
  closeChat: () => { if ($('assistant').classList.contains('open')) closeAssistant(); },
});
revealWave();
let uploading = 0;
$('question').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    $('query-form').requestSubmit();
  }
});

$('quick-documents').addEventListener('click', () => { setLibrary(true); $('file-input').click(); });
updateReadiness();
showWorkspace();

// Floating assistant: the same streamed, cited answers, on every page.
const SUGGESTIONS = ['assistant.suggestion.1', 'assistant.suggestion.2', 'assistant.suggestion.3'];
let assistantBusy = false;
function openAssistant() {
  $('assistant-panel').hidden = false;
  requestAnimationFrame(() => $('assistant').classList.add('open'));
  $('assistant-question').focus();
}
function closeAssistant() {
  $('assistant').classList.remove('open');
  const panel = $('assistant-panel');
  const finish = () => { if (!$('assistant').classList.contains('open')) panel.hidden = true; };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) finish(); else setTimeout(finish, 160);
  $('visi-button').focus();
}
async function askAssistant(question) {
  if (assistantBusy || !question.trim()) return;
  assistantBusy = true;
  $('assistant-send').disabled = true;
  $('assistant-form').dataset.glow = 'on';
  answering++; brandState();
  await ask(question.trim(), 'hybrid_rerank', 8, false, $('assistant-log'));
  answering--; brandState();
  $('assistant-form').dataset.glow = 'off';
  assistantBusy = false;
  $('assistant-send').disabled = false;
}
function renderSuggestions() {
  $('assistant-suggestions').replaceChildren(...SUGGESTIONS.map(key => {
    const button = node('button', 'assistant-suggestion', t(key));
    button.type = 'button';
    button.addEventListener('click', () => askAssistant(t(key)));
    return button;
  }));
}
renderSuggestions();
$('assistant-close').addEventListener('click', closeAssistant);
$('assistant-panel').addEventListener('keydown', event => { if (event.key === 'Escape') closeAssistant(); });
$('assistant-form').addEventListener('submit', event => {
  event.preventDefault();
  const question = $('assistant-question').value;
  $('assistant-question').value = '';
  $('assistant-question').style.height = '';
  askAssistant(question);
});
$('assistant-question').addEventListener('input', event => {
  event.target.style.height = '';
  event.target.style.height = `${Math.min(event.target.scrollHeight, 140)}px`;
});
$('assistant-question').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); $('assistant-form').requestSubmit(); }
});

document.addEventListener('langchange', () => {
  guide.refresh();
  updateDropText();
  renderSuggestions();
  if (currentDocuments) renderDocuments(currentDocuments);
  for (const element of document.querySelectorAll('[data-i18n-dynamic]')) {
    element.textContent = t(element.dataset.i18nDynamic, JSON.parse(element.dataset.i18nVars));
  }
  for (const card of document.querySelectorAll('.source-card')) {
    const source = sourceCards.get(card);
    if (!source) continue;
    const candidate = source.candidate || source;
    card.querySelector('h4').textContent = `[${source.number}] ${candidate.title || candidateFilename(candidate) || t('documents.untitled')}`;
    const section = Array.isArray(candidate.section_path) ? candidate.section_path.join(' › ') : candidate.section_path;
    card.querySelector('.source-meta').textContent = [candidateFilename(candidate), candidate.page != null ? t('source.page', { page: candidate.page }) : null, section || null].filter(Boolean).join(', ');
  }
  for (const button of document.querySelectorAll('.citation[data-source-number]')) {
    button.setAttribute('aria-label', t('source.show', { number: button.dataset.sourceNumber }));
  }
  for (const section of document.querySelectorAll('.research-view')) {
    const result = researchResults.get(section);
    if (result) section.replaceWith(renderResearch(result));
  }
});
