// Landing scroll story: one worked example of the whole RAG pipeline, drawn on a 2D canvas.
// Every frame is a function of scroll progress, so each rail step shows exactly what its text says.
import { typeColor } from './graph.mjs';

export const W = 1000;
export const H = 700;
export const INTRO = .05;
export const SPAN = .095;
export const STAGE_COUNT = 10;
export const stageAt = p => (p < INTRO ? 0 : Math.min(STAGE_COUNT, 1 + Math.floor((p - INTRO) / SPAN)));
export const stageStart = stage => INTRO + (stage - 1) * SPAN;

const clamp01 = x => Math.max(0, Math.min(1, x));
const smooth = x => (x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2);
const seg = (t, a, b) => smooth(clamp01((t - a) / (b - a)));
const lerp = (a, b, t) => a + (b - a) * t;
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/* ---------- The worked example ---------- */

export const DOCS = [
  { name: 'Q3 operations report.pdf', x: 70, scanned: true },
  { name: 'Supplier contract.docx', x: 390 },
  { name: 'Team handbook.md', x: 710 },
];

export const CHUNKS = [
  ['Q3 summary: on-time delivery fell to 81% in September, the lowest this year.', 1, 190, 260],
  ['Lisbon deliveries were delayed by 9 days after the Porto warehouse switched to RouteOne.', 2, 250, 300],
  ['RouteOne re-planned every route overnight; drivers had no training on the new system.', 2, 215, 345],
  ['Fuel costs rose 4% on the previous quarter, mostly on long-haul routes.', 3, 330, 215],
  ['Nortrans supplies pallets to the Porto warehouse every Monday morning.', 1, 400, 400],
  ['In September, Nortrans missed two shipments because of a strike.', 2, 455, 385],
  ['Clause 7: late shipments get a 5-day grace period before penalties apply.', 4, 470, 460],
  ['The contract renews each January unless cancelled in writing.', 6, 410, 480],
  ['Annual leave must be requested at least two weeks in advance.', 1, 150, 500],
  ['Any new system needs a half-day training session before go-live.', 2, 215, 470],
  ['Remote work is allowed up to two days per week.', 3, 175, 560],
  ['Safety briefings take place every Monday at the Lisbon depot.', 5, 250, 545],
].map(([text, page, x, y], i) => ({ i, doc: Math.floor(i / 4), k: i % 4, text, page, x, y }));

export const CLUSTERS = [
  { name: 'Deliveries', members: [0, 1, 2, 3] },
  { name: 'Supplier contracts', members: [4, 5, 6, 7] },
  { name: 'People and policies', members: [8, 9, 10, 11] },
];

export const QUESTION = 'Why were Lisbon deliveries delayed in September?';
export const QUERY = { x: 265, y: 330 };
export const RADIUS = 108;
export const TERMS = ['Lisbon', 'delayed', 'September'];

const containing = term => CHUNKS.filter(c => c.text.toLowerCase().includes(term.toLowerCase())).map(c => c.i);
// Dense search: passages within RADIUS of the question in the vector space, nearest first.
export const DENSE = CHUNKS.filter(c => dist(c, QUERY) <= RADIUS).sort((a, b) => dist(a, QUERY) - dist(b, QUERY)).map(c => c.i);
// Keyword search: passages containing the question's terms, most terms first.
export const SPARSE = Object.fromEntries(TERMS.map(term => [term, containing(term)]));
const termHits = i => TERMS.filter(term => SPARSE[term].includes(i)).length;
export const SPARSE_RANK = CHUNKS.map(c => c.i).filter(termHits).sort((a, b) => termHits(b) - termHits(a) || a - b);
export function rrf(...rankings) {
  const score = new Map();
  rankings.forEach(ranking => ranking.forEach((id, rank) => score.set(id, (score.get(id) || 0) + 1 / (61 + rank))));
  return [...score.keys()].sort((a, b) => score.get(b) - score.get(a) || a - b);
}
export const HYBRID = rrf(DENSE, SPARSE_RANK);

export const ENTITIES = [
  { name: 'Lisbon', type: 'LOCATION', x: 690, y: 215, from: [1, 11] },
  { name: 'Porto warehouse', type: 'ORGANIZATION', x: 800, y: 320, from: [1, 4] },
  { name: 'RouteOne', type: 'PRODUCT', x: 910, y: 215, from: [1, 2] },
  { name: 'Nortrans', type: 'ORGANIZATION', x: 730, y: 450, from: [4, 5] },
  { name: 'Clause 7', type: 'CONCEPT', x: 890, y: 520, from: [6] },
];
export const RELATIONS = [[1, 0, 'delivers to'], [1, 2, 'uses'], [3, 1, 'supplies'], [4, 3, 'covers']];
// Graph expansion: from a retrieved passage, through entities, to a passage no search found.
export const PATH = [{ chunk: 1 }, { entity: 1 }, { entity: 3 }, { entity: 4 }, { chunk: 6 }];
export const GRAPH = [6];
export const FUSION = [...HYBRID, ...GRAPH];
// shortcut: illustrative reranker scores for the example, not model output.
export const RERANK = [[1, .95], [5, .87], [6, .74], [2, .58], [0, .36], [11, .11]];
export const KEPT = RERANK.slice(0, 3).map(([i]) => i);
export const KEYWORDS = ['lisbon', 'september', 'delayed', 'routeone', 'nortrans', 'shipments', 'training']
  .map(term => [term, containing(term)]);
export const ANSWER = [
  ['Lisbon deliveries slipped 9 days after the Porto warehouse switched to RouteOne', 1],
  [', and Nortrans missed two shipments in September', 2],
  ['. Clause 7 gives Nortrans a 5-day grace period before penalties apply', 3],
  ['.', 0],
];

// Each passage's two nearest neighbours: the links of the vector index.
const INDEX_EDGES = (() => {
  const pairs = new Set();
  CHUNKS.forEach(a => CHUNKS.filter(b => b !== a).sort((b, c) => dist(a, b) - dist(a, c)).slice(0, 2)
    .forEach(b => pairs.add([Math.min(a.i, b.i), Math.max(a.i, b.i)].join(':'))));
  return [...pairs].map(pair => pair.split(':').map(Number));
})();

// Deterministic pseudo-random vector components in [-1, 1], one list per passage.
const vector = (seed, n) => Array.from({ length: n }, (_, j) => Math.sin(seed * 12.9898 + j * 78.233) * .5
  + Math.sin(seed * 3.1 + j * 1.7) * .5);

const COLORS = {
  paper: '#f7f8fa', surface: '#ffffff', ink: '#16202c', slate: '#5a6575', faint: '#8a93a1',
  rule: '#dee2e8', soft: '#eceff3', blue: '#2b59c3', amber: '#c08a00', marker: '#f5d547',
  markerSoft: '#fff1b8', green: '#2f7d4f',
};
const SANS = 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif';
const BODY = 11.5;
const LINE = 14;
const TEXT_W = 204;

/* ---------- Drawing ---------- */

function painter(ctx, scale) {
  const wraps = new Map();
  const font = (size, weight = 400) => { ctx.font = `${weight} ${size}px ${SANS}`; };
  // A label never renders below `min` screen pixels.
  const fit = (size, min = 0) => Math.max(size, min / scale);
  const wrap = (text, width, size, weight = 400) => {
    const key = `${size}|${weight}|${width}|${text}`;
    if (!wraps.has(key)) {
      font(size, weight);
      const lines = [];
      let line = '';
      for (const word of text.split(' ')) {
        const next = line ? `${line} ${word}` : word;
        if (line && ctx.measureText(next).width > width) { lines.push(line); line = word; } else line = next;
      }
      if (line) lines.push(line);
      wraps.set(key, lines);
    }
    return wraps.get(key);
  };
  const text = (value, x, y, { size = 12, weight = 400, color = COLORS.ink, align = 'left', base = 'alphabetic', min = 0 } = {}) => {
    font(fit(size, min), weight);
    ctx.fillStyle = color;
    ctx.textAlign = align;
    ctx.textBaseline = base;
    ctx.fillText(value, x, y);
  };
  // Body copy turns into grey lines when it would be too small to read.
  const body = (lines, x, y, { size = BODY, color = COLORS.slate, reveal = Infinity } = {}) => {
    const legible = size * scale >= 6.5;
    font(size);
    lines.forEach((line, n) => {
      const top = y + n * LINE;
      if (top - y >= reveal) return;
      if (legible) text(line, x, top + size, { size, color });
      else {
        ctx.fillStyle = COLORS.rule;
        ctx.fillRect(x, top + 4, ctx.measureText(line).width, 5);
      }
    });
  };
  const box = (x, y, w, h, r, { fill, stroke, width = 1, dash } = {}) => {
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2));
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) {
      ctx.strokeStyle = stroke;
      ctx.lineWidth = width;
      ctx.setLineDash(dash || []);
      ctx.stroke();
      ctx.setLineDash([]);
    }
  };
  const line = (x1, y1, x2, y2, { color = COLORS.rule, width = 1, dash, progress = 1 } = {}) => {
    if (progress <= 0) return;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(lerp(x1, x2, progress), lerp(y1, y2, progress));
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.setLineDash(dash || []);
    ctx.stroke();
    ctx.setLineDash([]);
  };
  const dot = (x, y, r, { fill, stroke, width = 1.5 } = {}) => {
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = width; ctx.stroke(); }
  };
  const bars = (values, x, y, width, height, color = COLORS.blue, alt = COLORS.faint) => {
    const step = width / values.length;
    values.forEach((v, j) => {
      ctx.fillStyle = v >= 0 ? color : alt;
      const h = Math.max(1, Math.abs(v) * height);
      ctx.fillRect(x + j * step, v >= 0 ? y - h : y, Math.max(1, step - 1.2), h);
    });
  };
  const alpha = (value, draw) => {
    if (value <= .005) return;
    const before = ctx.globalAlpha;
    ctx.globalAlpha = before * value;
    draw();
    ctx.globalAlpha = before;
  };
  return { font, fit, wrap, text, body, box, line, dot, bars, alpha, ctx };
}

// Geometry shared by several stages.
const linesOf = (g, chunk) => g.wrap(chunk.text, TEXT_W, BODY);
function sheetLayout(g, doc) {
  const chunks = CHUNKS.filter(c => c.doc === doc);
  let y = 122 + 46;
  const blocks = chunks.map(c => {
    const h = linesOf(g, c).length * LINE + 6;
    const block = { x: DOCS[doc].x + 8, y, w: TEXT_W, h };
    y += h + 6;
    return block;
  });
  return { x: DOCS[doc].x, y: 122, w: 220, h: y - 122 + 6, blocks };
}
const cardRect = (g, c) => ({ x: DOCS[c.doc].x, y: 150 + c.k * 92, w: 220, h: 26 + linesOf(g, c).length * LINE + 4 });
const entityPoint = e => ENTITIES[e];
const rowRect = index => ({ x: 560, y: 172 + index * 62, w: 400, h: 52 });
const sourceRect = k => ({ x: 40, y: 168 + k * 116, w: 420, h: 100 });
const tagFor = c => `#${c.i + 1}, p. ${c.page}`;
const found = i => [DENSE.includes(i) && COLORS.blue, SPARSE_RANK.includes(i) && COLORS.amber, GRAPH.includes(i) && COLORS.green].filter(Boolean);

export function drawStory(ctx, view, p, now = 0) {
  const { scale } = view;
  const g = painter(ctx, scale);
  const hits = [];
  const t = Array.from({ length: STAGE_COUNT + 1 }, (_, s) => (s ? clamp01((p - stageStart(s)) / SPAN) : 0));
  const float = i => Math.sin(now * .0012 + i * 1.7) * 1.4;

  ctx.save();
  ctx.setTransform(view.dpr * scale, 0, 0, view.dpr * scale, view.dpr * view.ox, view.dpr * view.oy);

  // Backdrop fades as the story narrows to the candidates, then to the answer.
  const backdrop = (1 - .88 * seg(t[9], 0, .25)) * (1 - seg(t[10], 0, .2));

  /* 1 Upload: documents land and are read; the scanned PDF goes through OCR. */
  const sheetsGone = seg(t[2], .25, .5);
  const zone = 1 - seg(t[2], 0, .3);
  g.alpha(zone * .9, () => {
    g.box(40, 96, 920, 430, 14, { stroke: COLORS.rule, width: 1.2, dash: [6, 6] });
    g.text('Your documents', 60, 118, { size: 12, weight: 600, color: COLORS.faint, min: 9 });
  });
  DOCS.forEach((doc, d) => {
    const layout = sheetLayout(g, d);
    const land = seg(t[1], d * .06, .36 + d * .06);
    const scan = seg(t[1], .4 + d * .12, .62 + d * .12);
    const fan = { x: 390 + (d - 1) * 34, y: 150 + d * 10, rot: (d - 1) * .09 };
    const x = lerp(fan.x, layout.x, land);
    const y = lerp(fan.y, layout.y, land);
    const rot = fan.rot * (1 - land);
    g.alpha(1 - sheetsGone, () => {
      ctx.save();
      ctx.translate(x + layout.w / 2, y + layout.h / 2);
      ctx.rotate(rot);
      ctx.translate(-layout.w / 2, -layout.h / 2);
      g.box(0, 0, layout.w, layout.h, 8, { fill: COLORS.surface, stroke: COLORS.rule });
      g.text(doc.name, 12, 26, { size: 12, weight: 700, min: 8 });
      if (doc.scanned) {
        const read = scan > 0;
        g.font(g.fit(12, 8), 700);
        // On small screens the enlarged title leaves no room, so the pill drops below it.
        const py = 12 + ctx.measureText(doc.name).width > layout.w - 60 ? 31 : 12;
        g.box(layout.w - 54, py, 44, 18, 9, { fill: read ? COLORS.markerSoft : COLORS.soft });
        g.text(scan >= 1 ? 'OCR' : 'scan', layout.w - 32, py + 13, { size: 10, weight: 700, color: COLORS.slate, align: 'center', min: 7 });
      }
      const scanY = 40 + scan * (layout.h - 40);
      CHUNKS.filter(c => c.doc === d).forEach((c, k) => {
        const block = layout.blocks[k];
        const top = block.y - layout.y;
        const lines = linesOf(g, c);
        lines.forEach((value, n) => {
          const lineY = top + 3 + n * LINE;
          const read = lineY + LINE <= scanY;
          if (read && t[2] <= 0) g.body([value], 8, lineY, { color: COLORS.ink });
          else if (!read) {
            g.font(BODY);
            ctx.fillStyle = COLORS.soft;
            ctx.fillRect(8, lineY + 4, ctx.measureText(value).width, 6);
          }
        });
      });
      if (scan > 0 && scan < 1) g.line(4, scanY, layout.w - 4, scanY, { color: COLORS.blue, width: 2 });
      ctx.restore();
    });
  });

  /* 2 Split: cut lines between passages, then each passage becomes its own card. */
  const cut = seg(t[2], .05, .3);
  if (t[2] > 0 && t[2] < .55) {
    DOCS.forEach((_, d) => {
      const layout = sheetLayout(g, d);
      layout.blocks.slice(1).forEach(block => g.alpha(1 - sheetsGone, () => g.line(layout.x, block.y - 3, layout.x + layout.w, block.y - 3,
        { color: COLORS.blue, width: 1.4, dash: [5, 4], progress: cut })));
    });
  }

  /* 3 Embed (and every later stage): passages travel from cards to points in the vector space. */
  const morph = c => seg(t[3], .3 + c.i * .02, .62 + c.i * .02);
  const fingerprint = seg(t[3], .12, .3);
  const focus = seg(t[3], 0, .15) * (1 - seg(t[4], 0, .2));
  const candidateIndex = i => FUSION.indexOf(i);
  CHUNKS.forEach(c => {
    if (t[2] <= 0) return;
    const layout = sheetLayout(g, c.doc);
    const block = layout.blocks[c.k];
    const card = cardRect(g, c);
    const split = seg(t[2], .3 + c.k * .04, .7 + c.k * .04);
    const m = morph(c);
    if (m >= 1) return;
    const r = {
      x: lerp(lerp(block.x - 8, card.x, split), c.x - 7, m),
      y: lerp(lerp(block.y - 3, card.y, split), c.y - 7, m),
      w: lerp(lerp(block.w + 16, card.w, split), 14, m),
      h: lerp(lerp(block.h, card.h, split), 14, m),
    };
    const lines = linesOf(g, c);
    const chrome = split * (1 - seg(m, 0, .3));
    g.alpha(Math.max(split, 1 - sheetsGone), () => {
      g.box(r.x, r.y, r.w, r.h, lerp(4, 7, m), {
        fill: m > .5 ? COLORS.slate : COLORS.surface,
        stroke: c.i === 1 && focus > 0 ? COLORS.blue : chrome > .02 || m > 0 ? COLORS.rule : null,
        width: c.i === 1 ? 1 + focus : 1,
      });
      const inside = 1 - seg(m, 0, .25);
      g.alpha(inside, () => {
        const textY = lerp(r.y + 3, r.y + 26, split);
        g.body(lines, r.x + 8, textY, { color: COLORS.ink });
        g.alpha(seg(t[2], .6, .8), () => g.text(tagFor(c), r.x + 8, r.y + 17, { size: 10.5, weight: 700, color: COLORS.blue, min: 7 }));
        g.alpha(fingerprint, () => g.bars(vector(c.i, 12), r.x + r.w - 58, r.y + 14, 48, 7));
      });
    });
    if (split > .9 && m < .2) hits.push({ ...r, tip: `${tagFor(c)} in ${DOCS[c.doc].name}: ${c.text}` });
  });
  g.alpha(focus, () => {
    const card = cardRect(g, CHUNKS[1]);
    const m = morph(CHUNKS[1]);
    const values = vector(1, 40);
    g.line(lerp(card.x + card.w / 2, CHUNKS[1].x, m), lerp(card.y, CHUNKS[1].y - 8, m), 450, 126, { color: COLORS.blue, width: 1.2, dash: [3, 3] });
    g.bars(values, 300, 112, 300, 14);
    g.text('[0.12, −0.48, 0.91, …]  2,048 numbers', 610, 116, { size: 12, weight: 600, color: COLORS.blue, min: 8 });
  });

  // The vector space and its clusters.
  const space = seg(t[3], .7, .9) * backdrop;
  g.alpha(space, () => {
    CLUSTERS.forEach((cluster, n) => {
      const members = cluster.members.map(i => CHUNKS[i]);
      const cx = members.reduce((s, c) => s + c.x, 0) / members.length;
      const cy = members.reduce((s, c) => s + c.y, 0) / members.length;
      const rx = Math.max(...members.map(c => Math.abs(c.x - cx))) + 34;
      const ry = Math.max(...members.map(c => Math.abs(c.y - cy))) + 30;
      ctx.beginPath();
      ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2);
      ctx.fillStyle = ['rgba(43,89,195,.06)', 'rgba(192,138,0,.07)', 'rgba(47,125,79,.06)'][n];
      ctx.fill();
      g.text(cluster.name, cx, cy - ry - 6, { size: 12, weight: 600, color: COLORS.slate, align: 'center', min: 8.5 });
    });
  });

  /* 4 Index: a vector index over the points, a keyword index over the words. */
  const indexIn = seg(t[4], 0, .2) * backdrop;
  g.alpha(indexIn, () => {
    g.box(40, 140, 575, 480, 14, { stroke: COLORS.rule, width: 1.2 });
    g.box(52, 152, 104, 22, 11, { fill: COLORS.soft });
    g.text('Vector index', 104, 167, { size: 11, weight: 700, color: COLORS.slate, align: 'center', min: 8 });
  });
  INDEX_EDGES.forEach(([a, b], e) => g.alpha(backdrop * .9, () => g.line(CHUNKS[a].x, CHUNKS[a].y, CHUNKS[b].x, CHUNKS[b].y,
    { color: COLORS.rule, width: 1.2, progress: seg(t[4], .05 + e * .012, .35 + e * .012) })));
  const panel = seg(t[4], .2, .35) * (1 - seg(t[5], 0, .2));
  g.alpha(panel, () => {
    g.box(640, 150, 320, 300, 12, { fill: COLORS.surface, stroke: COLORS.rule });
    g.text('Keyword index', 660, 180, { size: 13, weight: 700, min: 9 });
    g.text('BM25', 940, 180, { size: 11, weight: 600, color: COLORS.faint, align: 'right', min: 8 });
    KEYWORDS.forEach(([term, ids], r) => g.alpha(seg(t[4], .3 + r * .065, .45 + r * .065), () => {
      const y = 212 + r * 33;
      g.text(term, 660, y, { size: 12.5, weight: 600, min: 8 });
      ids.forEach((id, n) => {
        const x = 790 + n * 46;
        g.box(x, y - 13, 40, 18, 9, { fill: COLORS.markerSoft });
        g.text(`#${id + 1}`, x + 20, y, { size: 11, weight: 700, color: COLORS.ink, align: 'center', min: 7 });
      });
    }));
  });

  /* 5 Link: entities named in the passages, their relations, and where each fact came from. */
  const pathOn = seg(t[8], 0, .1);
  const inPath = e => PATH.some(stepAt => stepAt.entity === e);
  ENTITIES.forEach((entity, e) => {
    const show = seg(t[5], .15 + e * .1, .3 + e * .1);
    if (show <= 0) return;
    const fade = backdrop * (inPath(e) ? 1 : 1 - .7 * pathOn);
    entity.from.forEach(i => g.alpha(fade * lerp(.9, .35, seg(t[5], .55, .75)), () => g.line(CHUNKS[i].x, CHUNKS[i].y, entity.x, entity.y,
      { color: typeColor(entity.type), width: 1.1, dash: [3, 4], progress: show })));
  });
  RELATIONS.forEach(([a, b, label], r) => {
    const show = seg(t[5], .6 + r * .06, .75 + r * .06);
    const fade = backdrop * (inPath(a) && inPath(b) ? 1 : 1 - .7 * pathOn);
    const A = entityPoint(a);
    const B = entityPoint(b);
    g.alpha(fade, () => {
      g.line(A.x, A.y, B.x, B.y, { color: COLORS.slate, width: 1.4, progress: show });
      g.alpha(seg(show, .6, 1), () => {
        const mx = (A.x + B.x) / 2;
        const my = (A.y + B.y) / 2;
        g.font(g.fit(10.5, 7.5), 600);
        const w = ctx.measureText(label).width + 10;
        g.box(mx - w / 2, my - 9, w, 17, 8, { fill: COLORS.paper });
        g.text(label, mx, my + 3.5, { size: 10.5, weight: 600, color: COLORS.slate, align: 'center', min: 7.5 });
      });
    });
  });

  /* Points: drawn above the index and the provenance lines. */
  const dense = seg(t[7], .25, .4);
  const sparse = seg(t[7], .6, .7);
  const graphHit = seg(t[8], .75, .85);
  const toRows = seg(t[9], .05, .4);
  CHUNKS.forEach(c => {
    if (morph(c) < 1) return;
    const candidate = candidateIndex(c.i) >= 0 && (c.i !== 6 || t[8] > .75);
    if (candidate && toRows > 0) return;
    const y = c.y + float(c.i);
    let fill = COLORS.slate;
    if (DENSE.includes(c.i) && dense > 0) fill = dense > .5 ? COLORS.blue : COLORS.slate;
    if (GRAPH.includes(c.i) && graphHit > .5) fill = COLORS.green;
    const source = ENTITIES.findIndex((entity, e) => entity.from.includes(c.i) && seg(t[5], .15 + e * .1, .3 + e * .1) > 0
      && seg(t[5], .15 + e * .1, .3 + e * .1) < 1);
    g.alpha(backdrop, () => {
      if (source >= 0) g.dot(c.x, y, 12, { fill: 'rgba(43,89,195,.12)' });
      g.dot(c.x, y, 7, { fill });
      if (SPARSE_RANK.includes(c.i) && sparse > 0) g.dot(c.x, y, 10, { stroke: COLORS.amber, width: 2 * sparse });
      if (candidate && seg(t[7], .7, .82) > 0) g.dot(c.x, y, 14, { stroke: COLORS.ink, width: 1.2 * seg(t[7], .7, .82) });
      if (GRAPH.includes(c.i) && graphHit > 0) g.dot(c.x, y, 14, { stroke: COLORS.green, width: 2 * graphHit });
    });
    if (backdrop > .5) hits.push({ x: c.x - 10, y: y - 10, w: 20, h: 20, tip: `${tagFor(c)} in ${DOCS[c.doc].name}: ${c.text}` });
  });

  ENTITIES.forEach((entity, e) => {
    const show = seg(t[5], .15 + e * .1, .3 + e * .1);
    if (show <= 0) return;
    const fade = backdrop * (inPath(e) ? 1 : 1 - .7 * pathOn);
    const color = typeColor(entity.type);
    g.alpha(fade * show, () => {
      const size = g.fit(12.5, 8.5);
      g.font(size, 700);
      const w = ctx.measureText(entity.name).width + 30;
      const h = size + 13;
      const grow = lerp(.6, 1, show);
      ctx.save();
      ctx.translate(entity.x, entity.y);
      ctx.scale(grow, grow);
      g.box(-w / 2, -h / 2, w, h, h / 2, { fill: COLORS.surface, stroke: color, width: 1.6 });
      g.dot(-w / 2 + 11, 0, 4, { fill: color });
      g.text(entity.name, -w / 2 + 20, size * .36, { size: 12.5, weight: 700, min: 8.5 });
      ctx.restore();
      if (fade > .5) hits.push({ x: entity.x - w / 2, y: entity.y - h / 2, w, h,
        tip: `${entity.name} (${entity.type.toLowerCase()}), stated in ${entity.from.map(i => `#${i + 1}`).join(' and ')}` });
    });
  });

  /* 6 Ask: the question is embedded with the same model and lands among the passages. */
  const bubbleIn = seg(t[6], 0, .15) * backdrop;
  const typed = Math.round(QUESTION.length * seg(t[6], .05, .4));
  const words = [];
  g.alpha(bubbleIn, () => {
    const size = g.fit(16, 10);
    g.font(size, 600);
    // The bubble grows with the text when small screens enforce a larger font.
    g.box(60, 64, Math.max(530, ctx.measureText(QUESTION).width + 48), 50, 25, { fill: COLORS.ink });
    g.font(size, 600);
    let x = 84;
    for (const word of QUESTION.split(' ')) {
      const w = ctx.measureText(`${word} `).width;
      words.push({ word: word.replace(/[^\w]/g, ''), x, w: ctx.measureText(word.replace(/[^\w]/g, '')).width });
      x += w;
    }
    g.text(QUESTION.slice(0, typed), 84, 94, { size: 16, weight: 600, color: COLORS.surface, min: 10 });
    // 7: the question's keywords, marked where they are matched.
    const mark = seg(t[7], .4, .55);
    words.filter(w => TERMS.includes(w.word)).forEach(w => g.line(w.x, 102, w.x + w.w, 102, { color: COLORS.marker, width: 3, progress: mark }));
  });
  const collapse = seg(t[6], .55, .65);
  const fly = seg(t[6], .62, .85);
  g.alpha(seg(t[6], .4, .5) * (1 - collapse) * backdrop, () => {
    const values = vector(99, 16);
    const width = lerp(200, 8, collapse);
    g.bars(values, 325 - width / 2, 130, width, 12);
  });
  if (fly > 0) {
    const qx = lerp(325, QUERY.x, fly);
    const qy = lerp(130, QUERY.y, fly) - Math.sin(fly * Math.PI) * 40;
    g.alpha(backdrop, () => {
      g.dot(qx, qy, 9, { fill: COLORS.blue, stroke: COLORS.surface, width: 2.5 });
      g.alpha(seg(t[6], .8, .9), () => g.text('question', qx + 14, qy + 4, { size: 12, weight: 700, color: COLORS.blue, min: 8.5 }));
    });
    hits.push({ x: qx - 12, y: qy - 12, w: 24, h: 24, tip: `Your question as a vector: "${QUESTION}"` });
  }

  /* 7 Search: nearest in meaning, plus shared keywords, merged by rank. */
  const ring = seg(t[7], 0, .3) * (1 - seg(t[8], 0, .2));
  g.alpha(ring * backdrop, () => {
    ctx.beginPath();
    ctx.arc(QUERY.x, QUERY.y, RADIUS * ring, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(43,89,195,.06)';
    ctx.fill();
    g.dot(QUERY.x, QUERY.y, RADIUS * ring, { stroke: COLORS.blue, width: 1.2 });
    g.alpha(seg(t[7], .3, .45), () => g.text('nearest in meaning', QUERY.x + RADIUS * .72, QUERY.y + RADIUS * .82,
      { size: 11.5, weight: 700, color: COLORS.blue, min: 8 }));
  });
  const wires = seg(t[7], .5, .7) * (1 - seg(t[8], 0, .2));
  words.filter(w => TERMS.includes(w.word)).forEach(w => SPARSE[w.word].forEach(i => g.alpha(backdrop * .85, () =>
    g.line(w.x + w.w / 2, 106, CHUNKS[i].x, CHUNKS[i].y, { color: COLORS.amber, width: 1.3, dash: [4, 4], progress: wires }))));
  const fused = seg(t[7], .75, .88) * (1 - seg(t[8], .75, .85));
  g.alpha(fused * backdrop, () => g.text(`Merged by rank fusion: ${HYBRID.length} candidates`, 60, 604, { size: 12.5, weight: 700, min: 8.5 }));

  /* 8 Expand: follow entities from a result to a passage the search missed. */
  const hops = PATH.slice(1).map((to, k) => {
    const from = PATH[k];
    const point = node => (node.chunk != null ? CHUNKS[node.chunk] : entityPoint(node.entity));
    return [point(from), point(to), seg(t[8], .1 + k * .17, .27 + k * .17)];
  });
  hops.forEach(([a, b, k]) => g.alpha(backdrop * (1 - seg(t[9], 0, .2)), () => {
    g.line(a.x, a.y, b.x, b.y, { color: COLORS.green, width: 3, progress: k });
    if (k > 0 && k < 1) g.dot(lerp(a.x, b.x, k), lerp(a.y, b.y, k), 5, { fill: COLORS.green });
  }));
  g.alpha(seg(t[8], .8, .9) * backdrop, () => g.text(`Graph adds ${GRAPH.length}: ${FUSION.length} candidates`, 60, 604,
    { size: 12.5, weight: 700, color: COLORS.green, min: 8.5 }));

  /* 9 Rerank: every candidate scored against the question; only the best are kept. */
  const order = seg(t[9], .45, .7);
  const scored = seg(t[9], .5, .75);
  const cutLine = seg(t[9], .75, .85);
  const dropped = seg(t[9], .8, .95);
  const toSources = seg(t[10], .05, .35);
  const rows = FUSION.map(i => {
    const rank = RERANK.findIndex(([id]) => id === i);
    return { c: CHUNKS[i], from: rowRect(candidateIndex(i)), to: rowRect(rank), rank, score: RERANK[rank][1] };
  });
  g.alpha(seg(t[9], .1, .3) * (1 - seg(t[10], 0, .15)), () => {
    [['meaning', COLORS.blue], ['keywords', COLORS.amber], ['graph', COLORS.green]].forEach(([label, color], n) => {
      g.dot(568 + n * 104, 146, 5, { fill: color });
      g.text(label, 580 + n * 104, 150, { size: 11.5, weight: 600, color: COLORS.slate, min: 8 });
    });
  });
  rows.forEach(row => {
    if (toRows <= 0) return;
    const { c } = row;
    const kept = row.rank < KEPT.length;
    if (!kept && t[10] > .2) return;
    const own = seg(t[9], .05 + candidateIndex(c.i) * .04, .3 + candidateIndex(c.i) * .04);
    const slot = { x: row.from.x, y: lerp(row.from.y, row.to.y, order), w: row.from.w, h: row.from.h };
    const target = kept ? sourceRect(row.rank) : slot;
    const r = {
      x: lerp(lerp(c.x - 7, slot.x, own), target.x, toSources),
      y: lerp(lerp(c.y - 7, slot.y, own), target.y, toSources),
      w: lerp(lerp(14, slot.w, own), target.w, toSources),
      h: lerp(lerp(14, slot.h, own), target.h, toSources),
    };
    const fade = (kept ? 1 : 1 - .65 * dropped) * (kept ? 1 : 1 - seg(t[10], 0, .2));
    g.alpha(fade, () => {
      g.box(r.x, r.y, r.w, r.h, lerp(7, 8, own), { fill: own > .4 ? COLORS.surface : COLORS.slate, stroke: COLORS.rule });
      const inner = seg(own, .6, 1);
      // Row view (rerank) and source view (answer) crossfade.
      g.alpha(inner * (1 - toSources), () => {
        found(c.i).forEach((color, n) => g.dot(r.x + 14 + n * 11, r.y + r.h / 2, 4.5, { fill: color }));
        g.text(`#${c.i + 1}`, r.x + 42, r.y + 31, { size: 12.5, weight: 700, min: 8 });
        g.font(12);
        let snippet = c.text;
        while (ctx.measureText(snippet).width > 200 && snippet.length > 4) snippet = `${snippet.slice(0, -2).trimEnd()}…`.replace(/……$/, '…');
        if (12 * scale >= 6.5) g.text(snippet, r.x + 74, r.y + 31, { size: 12, color: COLORS.slate });
        g.box(r.x + 290, r.y + 22, 70, 8, 4, { fill: COLORS.soft });
        g.alpha(scored, () => {
          g.box(r.x + 290, r.y + 22, 70 * row.score * scored, 8, 4, { fill: kept ? COLORS.blue : COLORS.faint });
          g.text(row.score.toFixed(2), r.x + r.w - 10, r.y + 31, { size: 12, weight: 700, align: 'right', min: 8 });
        });
      });
      g.alpha(toSources, () => {
        const n = row.rank + 1;
        g.box(r.x + 12, r.y + 12, 26, 20, 4, { fill: COLORS.markerSoft });
        g.text(`[${n}]`, r.x + 25, r.y + 26.5, { size: 12, weight: 700, align: 'center', min: 8 });
        g.text(`${DOCS[c.doc].name}, p. ${c.page}`, r.x + 46, r.y + 26.5, { size: 12, weight: 700, color: COLORS.slate, min: 8 });
        g.body(g.wrap(c.text, 390, 12.5), r.x + 14, r.y + 42, { size: 12.5, color: COLORS.ink });
      });
    });
    if (own > .9) hits.push({ ...r, tip: `${tagFor(c)} in ${DOCS[c.doc].name}: ${c.text}` });
  });
  g.alpha(cutLine * (1 - seg(t[10], 0, .15)), () => {
    const y = rowRect(KEPT.length).y - 5;
    g.line(560, y, 960, y, { color: COLORS.ink, width: 1.2, dash: [6, 5], progress: cutLine });
    g.text('kept', 548, y - 8, { size: 11.5, weight: 700, color: COLORS.blue, align: 'right', min: 8 });
    g.text('dropped', 548, y + 18, { size: 11.5, weight: 700, color: COLORS.faint, align: 'right', min: 8 });
  });

  /* 10 Answer: written from the kept passages only, each claim cited. */
  const card = seg(t[10], .25, .4);
  g.alpha(card, () => {
    const x = 490;
    const y = 168;
    const w = 470;
    const size = g.fit(15, 9);
    const lineH = size * 1.55;
    const right = x + w - 24;
    // Lay out the full answer first, so the card fits however large small screens make the text.
    const pieces = [];
    let cx = x + 24;
    let cy = y + 72 + size;
    let offset = 0;
    ANSWER.forEach(([part, cite]) => {
      g.font(size);
      part.split(/(?<= )/).forEach(token => {
        if (cx + ctx.measureText(token.trimEnd()).width > right && cx > x + 24) { cx = x + 24; cy += lineH; }
        pieces.push({ token, x: cx, y: cy, start: offset });
        cx += ctx.measureText(token).width;
        offset += token.length;
      });
      if (!cite) return;
      g.font(size, 700);
      const cw = ctx.measureText(`[${cite}]`).width + 8;
      if (cx + cw > right) { cx = x + 24; cy += lineH; }
      pieces.push({ cite, x: cx, y: cy, w: cw, start: offset });
      cx += cw + 3;
    });
    const typed = Math.round(offset * seg(t[10], .35, .85));
    g.box(x, y, w, Math.max(236, cy - y + 28), 14, { fill: COLORS.surface, stroke: COLORS.rule });
    g.body(g.wrap(QUESTION, w - 48, 14, 700), x + 24, y + 18, { size: 14 });
    g.line(x + 24, y + 58, x + w - 24, y + 58, { color: COLORS.rule });
    pieces.forEach(piece => {
      if (piece.start >= typed) return;
      if (!piece.cite) {
        g.text(piece.token.slice(0, typed - piece.start), piece.x, piece.y, { size: 15, color: COLORS.ink, min: 9 });
        return;
      }
      g.box(piece.x + 2, piece.y - size + 1, piece.w, size + 5, 3, { fill: COLORS.markerSoft });
      g.text(`[${piece.cite}]`, piece.x + 6, piece.y, { size: 15, weight: 700, min: 9 });
      // Connector from the source card to the answer card, at the line that cites it.
      const src = sourceRect(piece.cite - 1);
      const ty = piece.y - size * .35;
      ctx.beginPath();
      ctx.moveTo(src.x + src.w, src.y + 22);
      ctx.bezierCurveTo(src.x + src.w + 18, src.y + 22, x - 18, ty, x, ty);
      ctx.strokeStyle = COLORS.marker;
      ctx.lineWidth = 1.8;
      ctx.stroke();
      g.dot(x, ty, 3, { fill: COLORS.marker });
    });
  });

  ctx.restore();
  return hits;
}

/* ---------- Mounting ---------- */

export function initStory(canvas) {
  if (!canvas) return () => {};
  const ctx = canvas.getContext('2d');
  const track = canvas.closest('.hero');
  const pin = canvas.closest('.hero-pin');
  const art = canvas.closest('.hero-art');
  const media = matchMedia('(prefers-reduced-motion: reduce)');
  const tip = document.createElement('div');
  tip.className = 'story-tip';
  tip.hidden = true;
  art?.append(tip);

  const travel = () => (track ? track.offsetHeight - window.innerHeight : 0);
  const progress = () => {
    const distance = travel();
    return distance > 0 ? clamp01(-track.getBoundingClientRect().top / distance) : 1;
  };
  let view = { scale: 1, ox: 0, oy: 0, dpr: 1 };
  let shown = progress();
  let fixedStage = 1;
  let hits = [];
  let frame = 0;
  let last = 0;
  let visible = true;
  const reduced = () => media.matches;
  const target = () => (reduced() ? stageStart(fixedStage) + SPAN * .999 : progress());

  let shownStage = -1;
  const syncStage = stage => {
    if (!pin) return;
    pin.classList.toggle('reduced', reduced());
    pin.style.setProperty('--story', progress().toFixed(3));
    if (stage === shownStage) return;
    shownStage = stage;
    pin.dataset.stage = String(stage);
    pin.querySelectorAll('.story li').forEach((item, index) => {
      const active = index + 1 === stage;
      item.classList.toggle('active', active);
      item.querySelector('button')?.setAttribute('aria-current', active ? 'step' : 'false');
    });
  };

  const paint = (now = performance.now()) => {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    hits = drawStory(ctx, view, shown, reduced() ? 0 : now);
  };
  const resize = () => {
    const bounds = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.round(bounds.width * dpr));
    canvas.height = Math.max(1, Math.round(bounds.height * dpr));
    // The scene's content spans x 30..970; portrait screens pin it to the top instead of centring it.
    const scale = Math.min(bounds.width / (W - 60), bounds.height / H);
    const portrait = bounds.height > bounds.width;
    view = { scale, dpr, ox: (bounds.width - W * scale) / 2, oy: portrait ? -40 * scale : (bounds.height - H * scale) / 2 };
    paint();
  };
  const loop = now => {
    frame = 0;
    if (document.hidden || !visible) return;
    const dt = Math.min((now - (last || now)) / 1000, .05);
    last = now;
    const goal = target();
    shown += (goal - shown) * Math.min(1, dt * 7);
    if (Math.abs(goal - shown) < .0002) shown = goal;
    syncStage(reduced() ? fixedStage : stageAt(progress()));
    paint(now);
    frame = requestAnimationFrame(loop);
  };
  const start = () => { if (!frame && !reduced() && visible && !document.hidden) { last = 0; frame = requestAnimationFrame(loop); } };
  const showFixed = () => {
    shown = target();
    syncStage(fixedStage);
    paint();
  };

  const jumpTo = stage => {
    if (reduced()) { fixedStage = stage; showFixed(); return; }
    if (!track) return;
    const top = track.getBoundingClientRect().top + window.scrollY + travel() * (stageStart(stage) + SPAN * .9);
    window.scrollTo({ top, behavior: 'smooth' });
  };
  pin?.querySelectorAll('.story button').forEach((button, index) => button.addEventListener('click', () => jumpTo(index + 1)));
  document.querySelectorAll('[data-story-start]').forEach(link => link.addEventListener('click', event => {
    event.preventDefault();
    jumpTo(1);
  }));

  const onPointer = event => {
    const bounds = canvas.getBoundingClientRect();
    const x = (event.clientX - bounds.left - view.ox) / view.scale;
    const y = (event.clientY - bounds.top - view.oy) / view.scale;
    const hit = [...hits].reverse().find(h => x >= h.x && x <= h.x + h.w && y >= h.y && y <= h.y + h.h);
    tip.hidden = !hit;
    canvas.style.cursor = hit ? 'help' : '';
    if (!hit) return;
    tip.textContent = hit.tip;
    const left = Math.min(event.clientX - bounds.left + 14, bounds.width - tip.offsetWidth - 4);
    tip.style.left = `${Math.max(4, left)}px`;
    tip.style.top = `${event.clientY - bounds.top + 16}px`;
  };
  const onLeave = () => { tip.hidden = true; canvas.style.cursor = ''; };
  const onVisibility = () => start();
  const onMedia = () => { if (reduced()) { cancelAnimationFrame(frame); frame = 0; showFixed(); } else start(); };
  const observer = new IntersectionObserver(entries => { visible = entries[0].isIntersecting; start(); });
  const resizeObserver = new ResizeObserver(resize);

  resize();
  if (reduced()) showFixed();
  else syncStage(stageAt(progress()));
  resizeObserver.observe(canvas);
  observer.observe(canvas);
  canvas.addEventListener('pointermove', onPointer);
  canvas.addEventListener('pointerleave', onLeave);
  document.addEventListener('visibilitychange', onVisibility);
  media.addEventListener('change', onMedia);
  start();
  return () => {
    cancelAnimationFrame(frame);
    observer.disconnect();
    resizeObserver.disconnect();
    canvas.removeEventListener('pointermove', onPointer);
    canvas.removeEventListener('pointerleave', onLeave);
    document.removeEventListener('visibilitychange', onVisibility);
    media.removeEventListener('change', onMedia);
    tip.remove();
  };
}
