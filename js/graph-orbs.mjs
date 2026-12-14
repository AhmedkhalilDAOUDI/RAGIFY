// Knowledge graph as orb clusters: one turning dot-orb per document, its entities orbiting it,
// entities shared by several documents sitting between them with dashed bridges.
import { t } from './i18n.mjs';
import { passageText } from './research.mjs';

const ICE = '127, 214, 255';
const SILVER = '214, 220, 230';
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const sphere = Array.from({ length: 90 }, (_, i) => {
  const y = 1 - (2 * (i + 0.5)) / 90;
  const r = Math.sqrt(1 - y * y);
  const a = i * 2.39996;
  return [Math.cos(a) * r, y, Math.sin(a) * r];
});

let state = null;

/** Positions for documents (on an ellipse) and entities (orbiting, or between their documents). Pure; tested. */
export function layout(docIds, nodes, width, height) {
  const cx = width / 2;
  const cy = height / 2;
  const n = docIds.length;
  const rx = n > 1 ? Math.min(width * 0.32, 420) : 0;
  const ry = n > 1 ? Math.min(height * 0.3, 260) : 0;
  const docs = new Map(docIds.map((id, i) => {
    const a = -Math.PI / 2 + (i / Math.max(1, n)) * Math.PI * 2;
    return [id, { id, x: cx + Math.cos(a) * rx, y: cy + Math.sin(a) * ry }];
  }));
  const ring = Math.max(70, Math.min(150, Math.min(width, height) / (n > 2 ? 6 : 4)));
  const perDoc = new Map();
  const entities = nodes.map((node, i) => {
    const own = (node.docs ?? []).filter(id => docs.has(id));
    const seed = ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1;
    if (own.length === 1) {
      const k = perDoc.get(own[0]) ?? 0;
      perDoc.set(own[0], k + 1);
      return { ...node, home: own[0], shared: false, angle: k * 2.39996, radius: ring * (0.55 + 0.45 * seed), speed: 0.00006 + seed * 0.00008 };
    }
    const anchors = own.length ? own.map(id => docs.get(id)) : [...docs.values()];
    const x = anchors.reduce((s, d) => s + d.x, 0) / Math.max(1, anchors.length);
    const y = anchors.reduce((s, d) => s + d.y, 0) / Math.max(1, anchors.length);
    // Entities shared by the same documents fan out across the line between them, so labels do not stack.
    const group = own.join('|') || '*';
    const k = perDoc.get(group) ?? 0;
    perDoc.set(group, k + 1);
    const [p, q] = anchors.length > 1 ? anchors : [{ x: 0, y: 0 }, { x: 1, y: 0 }];
    const len = Math.hypot(q.x - p.x, q.y - p.y) || 1;
    const step = (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 30;
    return { ...node, home: null, shared: own.length > 1, anchors: own,
      x: x - ((q.y - p.y) / len) * step, y: y + ((q.x - p.x) / len) * step };
  });
  return { docs, entities };
}

function position(entity, docs, time) {
  if (!entity.home) return { x: entity.x, y: entity.y };
  const d = docs.get(entity.home);
  const a = entity.angle + time * entity.speed;
  return { x: d.x + Math.cos(a) * entity.radius, y: d.y + Math.sin(a) * entity.radius * 0.62 };
}

function draw(time) {
  const { g, w, h, docs, entities, edges, selected, titles } = state;
  g.clearRect(0, 0, w, h);
  const where = new Map(entities.map(e => [e.id, position(e, docs, time)]));
  state.where = where;
  g.lineWidth = 1;
  for (const edge of edges) {
    const a = where.get(edge.source);
    const b = where.get(edge.target);
    if (!a || !b) continue;
    const lit = selected && (edge.source === selected || edge.target === selected);
    g.strokeStyle = lit ? `rgba(${ICE}, .8)` : `rgba(${SILVER}, .07)`;
    g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke();
  }
  g.setLineDash([3, 5]);
  g.strokeStyle = `rgba(${ICE}, .22)`;
  for (const e of entities) {
    if (!e.shared) continue;
    const p = where.get(e.id);
    for (const id of e.anchors) { const d = docs.get(id); g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(d.x, d.y); g.stroke(); }
  }
  g.setLineDash([]);
  for (const d of docs.values()) {
    const rot = time / 2600 + d.x * 0.01;
    for (const [x, y, z] of sphere) {
      const X = x * Math.cos(rot) - z * Math.sin(rot);
      const Z = x * Math.sin(rot) + z * Math.cos(rot);
      g.fillStyle = `rgba(${SILVER}, ${0.25 + 0.75 * (Z + 1) / 2})`;
      g.beginPath(); g.arc(d.x + X * 34, d.y + y * 34, 1.4, 0, 7); g.fill();
    }
    g.fillStyle = state.selectedDoc === d.id ? `rgb(${ICE})` : '#eef1f6';
    g.font = '600 12.5px ui-rounded, system-ui, sans-serif';
    g.textAlign = 'center';
    g.fillText(titles.get(d.id) ?? d.id.slice(0, 8), d.x, d.y + 54);
  }
  for (const e of entities) {
    const p = where.get(e.id);
    const on = e.id === selected;
    const r = on ? 5.5 : 1.8 + Math.min(3, Math.sqrt(e.degree ?? 1) * 0.6);
    g.fillStyle = e.shared || on ? `rgb(${ICE})` : `rgba(${SILVER}, .85)`;
    if (on) { g.shadowColor = `rgb(${ICE})`; g.shadowBlur = 16; }
    g.beginPath(); g.arc(p.x, p.y, r, 0, 7); g.fill();
    g.shadowBlur = 0;
    if (on || (e.shared && (e.degree ?? 0) > 2)) {
      g.fillStyle = on ? '#fff' : `rgba(${SILVER}, .8)`;
      g.font = `${on ? 650 : 500} 11.5px ui-rounded, system-ui, sans-serif`;
      g.textAlign = 'left';
      g.fillText(e.name, p.x + r + 6, p.y + 4);
      g.textAlign = 'center';
    }
  }
}

function loop(time) {
  if (!state || state.hidden) return;
  draw(reduced() ? 0 : time);
  if (!reduced()) state.frame = requestAnimationFrame(loop);
}

function resize() {
  const c = state.canvas;
  const ratio = devicePixelRatio || 1;
  state.w = c.clientWidth;
  state.h = c.clientHeight;
  c.width = state.w * ratio;
  c.height = state.h * ratio;
  state.g.setTransform(ratio, 0, 0, ratio, 0, 0);
  const { docs, entities } = layout(state.docIds, state.nodes, state.w, state.h);
  state.docs = docs;
  state.entities = entities;
  if (reduced()) draw(0);
}

const el = (tag, text) => { const n = document.createElement(tag); if (text != null) n.textContent = String(text); return n; };

async function selectEntity(entity) {
  state.selected = entity.id;
  state.selectedDoc = null;
  const info = state.root.querySelector('#graph-info');
  info.hidden = false;
  info.replaceChildren(el('strong', entity.name), el('small', [entity.type, t('app.graph.mentions', { count: entity.mentions ?? 0 }),
    entity.shared ? t('app.graph.shared', { count: entity.anchors.length }) : null].filter(Boolean).join(' · ')));
  if (reduced()) draw(0);
  try {
    const detail = await state.request(`/api/graph/entities/${encodeURIComponent(entity.id)}`);
    if (state.selected !== entity.id) return;
    if (detail.description) info.append(el('p', detail.description));
    if (detail.neighbours?.length) {
      info.append(el('p', t('app.graph.relations')));
      const list = el('ul');
      for (const n of detail.neighbours.slice(0, 8)) list.append(el('li', n.direction === 'out' ? `${n.relation} → ${n.name}` : `${n.name} → ${n.relation}`));
      info.append(list);
    }
    if (detail.passages?.length) {
      info.append(el('p', t('app.graph.passages')));
      const list = el('ul');
      for (const p of detail.passages.slice(0, 3)) list.append(el('li', `${p.title ?? ''}: ${passageText(p.excerpt).slice(0, 160)}…`));
      info.append(list);
    }
  } catch { /* the summary above is enough */ }
}

function selectDoc(id) {
  state.selected = null;
  state.selectedDoc = id;
  const mine = state.entities.filter(e => e.home === id || e.anchors?.includes(id));
  const shared = mine.filter(e => e.shared).length;
  const info = state.root.querySelector('#graph-info');
  info.hidden = false;
  info.replaceChildren(el('strong', state.titles.get(id) ?? id), el('small', t('app.graph.docEntities', { count: mine.length, shared })));
  if (reduced()) draw(0);
}

function click(event) {
  if (!state?.where) return;
  const r = state.canvas.getBoundingClientRect();
  const x = event.clientX - r.left;
  const y = event.clientY - r.top;
  let best = null;
  let dist = 12;
  for (const e of state.entities) {
    const p = state.where.get(e.id);
    const d = Math.hypot(p.x - x, p.y - y);
    if (d < dist) { dist = d; best = e; }
  }
  if (best) return selectEntity(best);
  for (const d of state.docs.values()) if (Math.hypot(d.x - x, d.y - y) < 40) return selectDoc(d.id);
  state.selected = null;
  state.selectedDoc = null;
  state.root.querySelector('#graph-info').hidden = true;
  if (reduced()) draw(0);
}

export async function showGraph(root, { request, documents }) {
  const canvas = root.querySelector('canvas');
  const status = root.querySelector('#graph-status');
  if (!state) {
    state = { root, canvas, g: canvas.getContext('2d'), request, docIds: [], nodes: [], edges: [], titles: new Map() };
    canvas.addEventListener('click', click);
    addEventListener('resize', () => state && !state.hidden && resize());
  }
  state.request = request;
  state.hidden = false;
  status.textContent = t('app.graph.loading');
  root.querySelector('#graph-legend').replaceChildren(...[[SILVER, 'app.graph.single'], [ICE, 'app.graph.sharedLegend']].map(([rgb, key]) => {
    const item = el('span', t(key));
    const dot = el('i');
    dot.style.background = `rgb(${rgb})`;
    item.prepend(dot);
    return item;
  }));
  try {
    const data = await request('/api/graph?limit=150');
    const nodes = data.nodes ?? [];
    const ids = [...new Set([...(documents ?? []).map(d => d.doc_id), ...nodes.flatMap(n => n.docs ?? [])])].filter(Boolean);
    state.titles = new Map((documents ?? []).map(d => [d.doc_id, d.title || d.filename]));
    state.docIds = ids;
    state.nodes = nodes;
    state.edges = data.edges ?? [];
    status.textContent = nodes.length
      ? t('app.graph.stats', { docs: ids.length, entities: data.stats?.entities ?? nodes.length, relations: data.stats?.relations ?? state.edges.length })
      : t(ids.length ? 'app.graph.noEntities' : 'app.graph.empty');
  } catch (error) {
    status.textContent = error?.status === 503 || error?.status === 409 ? t('app.graph.unavailable') : error.message;
    state.docIds = [];
    state.nodes = [];
    state.edges = [];
  }
  resize();
  cancelAnimationFrame(state.frame);
  state.frame = requestAnimationFrame(loop);
}

export function hideGraph() {
  if (!state) return;
  state.hidden = true;
  cancelAnimationFrame(state.frame);
}
