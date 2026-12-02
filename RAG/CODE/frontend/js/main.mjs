import { initStory } from './story.mjs';
import { apiRequest, mapApiError } from './api.mjs';
import { createSSEParser } from './sse.mjs';
import { tokenizeCitations } from './citations.mjs';
import { buildResearchView, passageText } from './research.mjs';
import { mountLogo } from './logo.mjs';
import { mountGraph } from './graph.mjs';

const $ = id => document.getElementById(id);
const node = (tag, className, content) => {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (content != null) element.textContent = String(content);
  return element;
};
let token = sessionStorage.getItem('ragify-token');
let registerMode = false;
let pendingDelete = null;
let busy = false;

initStory($('hero-canvas'));
const logos = [...document.querySelectorAll('[data-logo]')].map(mountLogo);
const graph = mountGraph($('graph-view'), {
  request: path => apiRequest(path, { token }),
  onAsk: question => { openAssistant(); askAssistant(question); },
});
for (const id of ['nav-signin', 'hero-signin', 'footer-signin']) $(id).addEventListener('click', () => $('auth-dialog').showModal());
$('close-auth').addEventListener('click', () => $('auth-dialog').close());
$('auth-dialog').addEventListener('close', () => { $('auth-error').textContent = ''; });
$('register-switch').addEventListener('click', () => {
  registerMode = !registerMode;
  $('auth-title').textContent = registerMode ? 'Create an account' : 'Sign in';
  $('auth-form').querySelector('.primary').textContent = registerMode ? 'Create account' : 'Sign in';
  $('register-switch').textContent = registerMode ? 'I already have an account' : 'Create an account';
  $('auth-password').autocomplete = registerMode ? 'new-password' : 'current-password';
  $('auth-error').textContent = '';
});

function showLanding() {
  token = null;
  sessionStorage.removeItem('ragify-token');
  $('workspace').hidden = true;
  $('landing').hidden = false;
  // Account-specific state must not survive into the next session on this tab.
  for (const id of ['upload-list', 'document-list']) $(id).replaceChildren();
  $('library-status').textContent = '';
  $('account').hidden = true;
  $('nav-signin').hidden = false;
  graph.reset();
  // Questions and answers belong to the account that asked them; clear them on sign-out and on session expiry.
  $('conversation').replaceChildren(node('div', 'chat-empty', 'Ask a question to begin.'));
  $('assistant-log').querySelectorAll('.turn').forEach(turn => turn.remove());
  showView('ask');
  setAssistantSignedIn(false);
  window.scrollTo(0, 0);
}

async function showWorkspace(user) {
  $('username').textContent = user.username;
  $('landing').hidden = true;
  $('workspace').hidden = false;
  $('account').hidden = false;
  $('nav-signin').hidden = true;
  $('auth-dialog').close();
  setAssistantSignedIn(true);
  window.scrollTo(0, 0);
  await loadDocuments();
}

function handleError(error, target) {
  if (error?.status === 401 && token) {
    showLanding();
    $('auth-dialog').showModal();
  }
  if (target) target.textContent = error?.message || 'The request could not be completed.';
}

$('auth-form').addEventListener('submit', async event => {
  event.preventDefault();
  const username = $('auth-user').value.trim();
  const password = $('auth-password').value;
  const button = $('auth-form').querySelector('.primary');
  button.disabled = true;
  $('auth-error').textContent = '';
  try {
    if (registerMode) {
      await apiRequest('/api/auth/register', { method: 'POST', body: { username, password } });
      $('register-switch').click();
    }
    const result = await apiRequest('/api/auth/login', { method: 'POST', body: { username, password } });
    token = result.access_token;
    sessionStorage.setItem('ragify-token', token);
    $('auth-password').value = '';
    await showWorkspace(await apiRequest('/api/auth/me', { token }));
  } catch (error) {
    if (registerMode && error.status === 403) { $('register-switch').click(); $('register-switch').hidden = true; }
    handleError(error, $('auth-error'));
  } finally { button.disabled = false; }
});

$('signout').addEventListener('click', async () => {
  try { await apiRequest('/api/auth/logout', { method: 'POST', token }); } catch (_) { /* Local token must still be cleared. */ }
  showLanding();
});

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

async function loadDocuments() {
  const list = $('document-list');
  $('library-status').textContent = 'Loading documents…';
  list.replaceChildren();
  try {
    const documents = await apiRequest('/api/documents', { token });
    $('library-status').textContent = documents.length
      ? `${documents.length} document${documents.length === 1 ? '' : 's'}`
      : 'No documents yet. Add one above.';
    for (const document of documents) {
      const card = node('article', 'document-card');
      card.append(node('h3', '', document.title || document.filename || 'Untitled document'));
      card.append(node('p', '', document.filename || ''));
      const facts = [
        document.pages != null ? `${document.pages} pages` : null,
        document.chunks != null ? `${document.chunks} chunks` : null,
        document.indexed_at ? new Date(document.indexed_at).toLocaleDateString() : null,
      ].filter(Boolean);
      card.append(node('p', '', facts.join(', ')));
      if (document.status) card.append(node('p', '', document.status));
      for (const warning of document.warnings || []) card.append(node('p', 'error', warning));
      const remove = node('button', '', 'Delete');
      remove.type = 'button';
      remove.addEventListener('click', () => {
        pendingDelete = document.doc_id;
        $('delete-message').textContent = document.title || document.filename || 'This document';
        $('delete-dialog').showModal();
      });
      card.append(remove);
      list.append(card);
    }
  } catch (error) { handleError(error, $('library-status')); }
}
$('refresh-docs').addEventListener('click', loadDocuments);
$('cancel-delete').addEventListener('click', () => $('delete-dialog').close());
$('confirm-delete').addEventListener('click', async () => {
  if (!pendingDelete) return;
  const button = $('confirm-delete');
  button.disabled = true;
  try {
    await apiRequest(`/api/documents/${encodeURIComponent(pendingDelete)}`, { token, method: 'DELETE' });
    $('delete-dialog').close();
    pendingDelete = null;
    await loadDocuments();
  } catch (error) { handleError(error, $('library-status')); $('delete-dialog').close(); }
  finally { button.disabled = false; }
});

const allowed = /\.(pdf|docx|md|txt)$/i;
const MAX_BYTES = 25 * 1024 * 1024;
function uploadFiles(files) { for (const file of files) uploadFile(file); }
function uploadFile(file) {
  const card = node('div', 'upload-card');
  card.append(node('strong', '', file.name));
  const state = node('p', '', 'Uploading…');
  const progress = node('progress');
  progress.max = 100;
  progress.value = 0;
  card.append(state, progress);
  $('upload-list').prepend(card);
  if (!allowed.test(file.name) || file.size > MAX_BYTES) {
    card.classList.add('failed');
    state.textContent = !allowed.test(file.name) ? 'Unsupported file type.' : 'File exceeds 25 MB.';
    progress.remove();
    return;
  }
  const request = new XMLHttpRequest();
  request.open('POST', '/api/documents');
  request.setRequestHeader('Authorization', `Bearer ${token}`);
  request.upload.onprogress = event => {
    if (event.lengthComputable) progress.value = Math.round(event.loaded / event.total * 100);
  };
  request.upload.onload = () => { state.textContent = 'Indexing…'; progress.value = 100; };
  request.onload = async () => {
    progress.remove();
    if (request.status >= 200 && request.status < 300) {
      try {
        const report = JSON.parse(request.responseText);
        card.classList.add('done');
        state.textContent = report.duplicate ? 'Already indexed.' : `Indexed: ${report.pages} pages, ${report.chunks} chunks`;
        for (const warning of report.warnings || []) card.append(node('p', 'error', warning));
        await loadDocuments();
      } catch (_) { state.textContent = 'Indexed; could not read the server report.'; }
    } else {
      let detail;
      try { detail = JSON.parse(request.responseText).detail; } catch (_) { /* Generic message below. */ }
      const error = mapApiError(request.status, detail, request.getResponseHeader('Retry-After'));
      card.classList.add('failed');
      state.textContent = error.message;
      handleError(error);
    }
  };
  request.onerror = () => { progress.remove(); card.classList.add('failed'); state.textContent = 'Upload failed. Check your connection and retry.'; };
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
  card.append(node('h4', '', `[${number}] ${candidate.title || 'Untitled document'}`));
  const section = Array.isArray(candidate.section_path) ? candidate.section_path.join(' › ') : candidate.section_path;
  card.append(node('p', 'source-meta', [candidate.page != null ? `Page ${candidate.page}` : null, section || null].filter(Boolean).join(', ')));
  card.append(node('p', '', passageText(candidate.text)));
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
      button.setAttribute('aria-label', `Show source ${number}`);
      button.addEventListener('click', () => {
        const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
        card.scrollIntoView({ behavior: reduced ? 'instant' : 'smooth', block: 'center' });
        card.focus();
        card.classList.add('highlight');
        setTimeout(() => card.classList.remove('highlight'), 1800);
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
  for (const label of ['#', 'Source', stage.unit, ...(stage.key === 'sparse' || stage.key === 'graph' ? ['Why'] : [])]) {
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
  section.append(node('h4', '', 'Pipeline trace'));
  for (const stage of data.stages.filter(item => item.ran)) {
    const details = node('details', 'stage');
    details.append(node('summary', '', `${stage.label} (${stage.rows.length})`));
    details.append(stageTable(stage));
    section.append(details);
  }
  const skipped = data.stages.filter(item => !item.ran).map(item => item.label);
  if (skipped.length) section.append(node('p', 'trace-note', `Not run in this mode: ${skipped.join(', ')}`));

  const selected = node('details', 'stage');
  selected.append(node('summary', '', `Context sent to the model (${data.selected.length})`));
  const selectedList = node('ol');
  for (const item of data.selected) {
    selectedList.append(node('li', '', `[${item.number}] ${item.title || item.chunk_id}`));
  }
  selected.append(selectedList);
  section.append(selected);

  if (data.dropped.length) {
    const dropped = node('details', 'stage');
    dropped.append(node('summary', '', `Dropped from context (${data.dropped.length})`));
    const droppedList = node('ol');
    for (const item of data.dropped) droppedList.append(node('li', '', `${item.title || item.chunkId}: ${item.reason}`));
    dropped.append(droppedList);
    section.append(dropped);
  }

  const coverage = data.coverage == null ? 'not returned' : `${Math.round(data.coverage * 100)}%`;
  section.append(node('p', 'trace-note', `Citation coverage ${coverage}. Prompt ${data.promptVersion ?? 'not returned'}. Model ${data.model ?? 'not returned'}.`));
  const timings = data.timings.map(item => `${item.stage} ${item.seconds}`).join(', ');
  section.append(node('p', 'trace-note', `Timings (s): ${timings || 'not returned'}`));
  return section;
}

async function ask(question, mode, topK, research, conversation = $('conversation')) {
  if (conversation.querySelector('.chat-empty')) conversation.replaceChildren();
  conversation.querySelectorAll('.assistant-empty').forEach(item => { item.hidden = true; });
  const turn = node('article', 'turn');
  turn.append(node('h3', 'user-question', question));
  const answer = node('div', 'answer', 'Searching…');
  answer.setAttribute('aria-live', 'polite');
  answer.setAttribute('aria-atomic', 'false');
  const sources = node('div', 'source-list');
  turn.append(answer, sources);
  conversation.append(turn);
  conversation.scrollTop = conversation.scrollHeight;
  let partial = '';
  let completed = false;
  const parser = createSSEParser(({ event, data }) => {
    if (event === 'retrieved') { /* The final event supplies the selected source list. */ }
    if (event === 'delta') { partial += data; answer.textContent = partial; conversation.scrollTop = conversation.scrollHeight; }
    if (event === 'reset') { partial = ''; answer.textContent = 'Retrying answer…'; }
    if (event === 'error') throw new Error(`${data.detail || 'Query could not be completed.'} Try Hybrid + rerank if this mode is unavailable.`);
    if (event === 'final') {
      completed = true;
      answer.classList.toggle('insufficient', Boolean(data.insufficient_evidence));
      sources.replaceChildren(...(data.sources || []).map(sourceCard));
      // The insufficient-evidence flag carries the meaning; the generator's sentinel token is not for readers.
      const text = data.insufficient_evidence ? (data.answer || '').replace(/^\s*INSUFFICIENT_EVIDENCE[:.\s]*/, '') : data.answer;
      renderAnswer(answer, text || 'The documents do not contain enough evidence to answer this.', sources);
      if (research) turn.append(renderResearch(data));
    }
  });
  try {
    const response = await apiRequest('/api/query/stream', {
      token, method: 'POST', body: { question, mode, top_k: topK, research }, raw: true,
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
    if (!completed) throw new Error('The answer stream ended before completion.');
  } catch (error) {
    answer.textContent = error.message || 'Query could not be completed.';
    answer.classList.add('answer-error');
    if (error.status === 409) answer.append(document.createTextNode(' Try Hybrid + rerank.'));
    handleError(error);
  }
}
$('query-form').addEventListener('submit', async event => {
  event.preventDefault();
  if (busy) return;
  const question = $('question').value.trim();
  const topK = Number($('top-k').value);
  if (!question || !Number.isInteger(topK) || topK < 1 || topK > 40) { $('top-k').reportValidity(); return; }
  busy = true;
  $('send').disabled = true;
  $('question').value = '';
  await ask(question, $('mode').value, topK, $('research-toggle').checked);
  busy = false;
  $('send').disabled = false;
});
$('question').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    $('query-form').requestSubmit();
  }
});

if (token) apiRequest('/api/auth/me', { token }).then(showWorkspace).catch(() => { showLanding(); $('auth-dialog').showModal(); });

// Floating assistant: the same streamed, cited answers, on every page.
const SUGGESTIONS = ['What are the main topics across my documents?', 'Which organisations come up most often?', 'Summarise what my documents say about risks.'];
let assistantBusy = false;
function setAssistantSignedIn(signedIn) {
  $('assistant-guest').hidden = signedIn;
  $('assistant-hello').hidden = !signedIn || Boolean($('assistant-log').querySelector('.turn'));
  $('assistant-form').hidden = !signedIn;
}
function openAssistant() {
  $('assistant-panel').hidden = false;
  $('assistant-toggle').setAttribute('aria-expanded', 'true');
  requestAnimationFrame(() => $('assistant').classList.add('open'));
  (token ? $('assistant-question') : $('assistant-signin')).focus();
}
function closeAssistant() {
  $('assistant').classList.remove('open');
  $('assistant-toggle').setAttribute('aria-expanded', 'false');
  const panel = $('assistant-panel');
  const finish = () => { if (!$('assistant').classList.contains('open')) panel.hidden = true; };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) finish(); else setTimeout(finish, 160);
  $('assistant-toggle').focus();
}
async function askAssistant(question) {
  if (assistantBusy || !token || !question.trim()) return;
  assistantBusy = true;
  $('assistant-send').disabled = true;
  logos.forEach(logo => logo.setEnergy(1));
  await ask(question.trim(), 'hybrid_rerank', 8, false, $('assistant-log'));
  logos.forEach(logo => logo.setEnergy(0));
  assistantBusy = false;
  $('assistant-send').disabled = false;
}
$('assistant-suggestions').append(...SUGGESTIONS.map(text => {
  const button = node('button', 'assistant-suggestion', text);
  button.type = 'button';
  button.addEventListener('click', () => askAssistant(text));
  return button;
}));
$('assistant-toggle').addEventListener('click', () => ($('assistant').classList.contains('open') ? closeAssistant() : openAssistant()));
$('assistant-close').addEventListener('click', closeAssistant);
$('assistant-signin').addEventListener('click', () => $('auth-dialog').showModal());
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
setAssistantSignedIn(Boolean(token));
