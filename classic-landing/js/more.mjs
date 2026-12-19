// MORE: the whole screen is one orb acting out the steps behind a RAGIFY answer, from upload to the cited answer.
// One particle field morphs from scene to scene; every particle eases toward its next target, so the
// motion stays continuous whichever way the visitor moves. The example is made up (a supplier contract).
import { addStrings, t } from './i18n.mjs';

export const SCENES = ['upload', 'read', 'split', 'embed', 'index', 'link', 'ask', 'search', 'expand', 'rerank', 'write'];
export const DURATION = { upload: 7.5, read: 7.5, split: 7, embed: 8, index: 7.5, link: 8.5, ask: 8.5, search: 7.5, expand: 7.5, rerank: 8.5, write: 11 };

// Rerank scores in retrieval order: ten search hits, then six passages reached through the graph.
export const SCORES = [4.1, 6.2, 2.3, 5.8, -0.4, 3.1, 1.2, -1.9, 0.6, 2.8, 5.1, 3.6, -2.4, 4.6, 0.2, -0.9];
/** Candidate indices from best to worst score. */
export const rerankOrder = scores => scores.map((_, j) => j).sort((a, b) => scores[b] - scores[a]);

export const moreStrings = {
  en: {
    'more.link': 'MORE', 'more.label': 'MORE: how RAGIFY answers, step by step', 'more.close': 'Close',
    'more.hint': 'Scroll, click or use the arrow keys. Space pauses.', 'more.paused': 'Paused', 'more.replay': 'Watch again',
    'more.ticks': 'Steps', 'more.dims': 'each passage becomes a long list of numbers',
    'home.step.upload': 'Upload', 'more.checked': 'type and size checked',
    'more.file.0': 'supplier-contract.pdf', 'more.file.1': 'delivery-terms.docx', 'more.file.2': 'meeting-notes.md',
    'more.read.0': 'Supplier contract 2025', 'more.read.1': '§ 4  Delivery', 'more.read.2': '4.2  Late delivery penalties', 'more.read.3': 'page 7',
    'more.term.0': 'delivery', 'more.term.1': 'late', 'more.term.2': 'penalty', 'more.term.3': 'supplier', 'more.term.4': 'invoice', 'more.term.5': 'order',
    'more.vectorNote': 'layers of nearest neighbours', 'more.keywordNote': 'each word, then the passages that contain it',
    'more.def.upload': 'Ingestion: your files are copied into RAGIFY and checked for type and size before anything reads them.',
    'more.def.read': 'Parsing: the plain text, headings and page numbers are pulled out of each file.',
    'more.def.split': 'Chunk: a passage short enough to search and quote, which keeps its document, section and page.',
    'more.def.embed': 'Embedding: a list of numbers that places a passage by meaning, so related passages sit close together.',
    'more.def.index': 'Index: a lookup built ahead of time, a graph of nearest neighbours for meaning and a word-to-passages list for keywords.',
    'more.def.link': 'Knowledge graph: the people, things and rules your documents mention, joined by the relations between them.',
    'more.def.ask': 'Query vector: your question turned into numbers the same way as the passages, so the two can be compared.',
    'more.def.search': 'Hybrid search: passages close in meaning and passages sharing your words, merged into one list.',
    'more.def.expand': 'Graph expansion: following relations from what the search found to passages it would have missed.',
    'more.def.rerank': 'Reranker: a second model that reads the question with each passage and scores how well it answers.',
    'more.def.write': 'Grounded answer: written only from the kept passages, with a number pointing to each source.',
    'more.vectorIndex': 'vector index', 'more.keywordIndex': 'keyword index (BM25)', 'more.queryVector': 'query',
    'more.question': 'What happens when a delivery is late?',
    'more.answer': 'A late delivery costs the supplier 2% of the order value [1], capped at 10% a month [2].',
    'more.entity.0': 'Supplier', 'more.entity.1': 'Contract', 'more.entity.2': 'Penalty clause',
    'more.entity.3': 'Order', 'more.entity.4': 'Delivery window', 'more.entity.5': 'Invoice',
    'more.word.0': 'late', 'more.word.1': 'delivery', 'more.word.2': 'penalty', 'more.word.3': 'late',
    'more.word.4': 'delivery', 'more.word.5': 'supplier',
  },
  fr: {
    'more.link': 'MORE', 'more.label': 'MORE : comment RAGIFY répond, étape par étape', 'more.close': 'Fermer',
    'more.hint': 'Défilez, cliquez ou utilisez les flèches. Espace met en pause.', 'more.paused': 'En pause', 'more.replay': 'Revoir',
    'more.ticks': 'Étapes', 'more.dims': 'chaque passage devient une longue liste de nombres',
    'home.step.upload': 'Importer', 'more.checked': 'type et taille vérifiés',
    'more.file.0': 'contrat-fournisseur.pdf', 'more.file.1': 'conditions-livraison.docx', 'more.file.2': 'notes-reunion.md',
    'more.read.0': 'Contrat fournisseur 2025', 'more.read.1': '§ 4  Livraison', 'more.read.2': '4.2  Pénalités de retard', 'more.read.3': 'page 7',
    'more.term.0': 'livraison', 'more.term.1': 'retard', 'more.term.2': 'pénalité', 'more.term.3': 'fournisseur', 'more.term.4': 'facture', 'more.term.5': 'commande',
    'more.vectorNote': 'couches de plus proches voisins', 'more.keywordNote': 'chaque mot, puis les passages qui le contiennent',
    'more.def.upload': 'Ingestion : vos fichiers sont copiés dans RAGIFY, leur type et leur taille vérifiés avant toute lecture.',
    'more.def.read': 'Analyse : le texte, les titres et les numéros de page sont extraits de chaque fichier.',
    'more.def.split': 'Fragment : un passage assez court pour être cherché et cité, qui garde son document, sa section et sa page.',
    'more.def.embed': 'Plongement : une liste de nombres qui situe un passage par son sens, pour que les passages proches se regroupent.',
    'more.def.index': 'Index : une table construite à l’avance, un graphe de plus proches voisins pour le sens et une liste mot-passages pour les mots-clés.',
    'more.def.link': 'Graphe de connaissances : les personnes, objets et règles cités dans vos documents, reliés par leurs relations.',
    'more.def.ask': 'Vecteur de requête : votre question traduite en nombres comme les passages, pour pouvoir les comparer.',
    'more.def.search': 'Recherche hybride : les passages proches par le sens et ceux qui partagent vos mots, fusionnés en une liste.',
    'more.def.expand': 'Expansion par le graphe : suivre les relations depuis les résultats vers des passages que la recherche aurait manqués.',
    'more.def.rerank': 'Reclassement : un second modèle lit la question avec chaque passage et note à quel point il y répond.',
    'more.def.write': 'Réponse ancrée : rédigée uniquement à partir des passages retenus, avec un numéro renvoyant à chaque source.',
    'more.vectorIndex': 'index vectoriel', 'more.keywordIndex': 'index lexical (BM25)', 'more.queryVector': 'requête',
    'more.question': 'Que se passe-t-il quand une livraison est en retard ?',
    'more.answer': 'Une livraison en retard coûte au fournisseur 2 % de la valeur de la commande [1], plafonnés à 10 % par mois [2].',
    'more.entity.0': 'Fournisseur', 'more.entity.1': 'Contrat', 'more.entity.2': 'Clause de pénalité',
    'more.entity.3': 'Commande', 'more.entity.4': 'Créneau de livraison', 'more.entity.5': 'Facture',
    'more.word.0': 'retard', 'more.word.1': 'livraison', 'more.word.2': 'pénalité', 'more.word.3': 'retard',
    'more.word.4': 'livraison', 'more.word.5': 'fournisseur',
  },
};
addStrings(moreStrings);

const TAU = Math.PI * 2;
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
const smooth = (a, b, x) => { const u = clamp((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u); };
const mix = (a, b, u) => a + (b - a) * u;
const UI = 'ui-rounded, "SF Pro Rounded", system-ui, -apple-system, sans-serif';
const SERIF = '"Iowan Old Style", Charter, "Bitstream Charter", Georgia, serif';
const MONO = 'ui-monospace, "SF Mono", Menlo, monospace';
const ICE = [90, 200, 255];
const SILVER = [218, 224, 234];
const VIOLET = [150, 112, 255];
const AMBER = [255, 170, 64];
const MINT = [64, 224, 160];
const ROSE = [255, 96, 140];
const SKY = [80, 132, 255];
const HUES = [ICE, VIOLET, AMBER, MINT, ROSE, SKY]; // one per topic (embedding cluster) and per chunk
const FILES = [ROSE, SKY, MINT]; // pdf, docx, md
const KEYWORD = AMBER; // the keyword index and keyword hits
const GRAPH = VIOLET; // graph walks and what they reach
/** Writes a violet → ice → mint colour for v in [-1, 1] into out (the colour of text that has been read). */
function aurora(out, v) {
  const u = clamp((v + 1) / 2, 0, 1);
  const [a, b, w] = u < 0.5 ? [VIOLET, ICE, u * 2] : [ICE, MINT, (u - 0.5) * 2];
  out[0] = mix(a[0], b[0], w); out[1] = mix(a[1], b[1], w); out[2] = mix(a[2], b[2], w);
  return out;
}
const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
  };
}

// Fixed layouts every scene draws on: a sphere, a clustered "meaning space", the query and what it finds.
function buildModel(N) {
  const r = rng(11);
  const gauss = () => Math.sqrt(-2 * Math.log(r() || 1e-9)) * Math.cos(TAU * r());
  const m = {
    N, sx: new Float32Array(N), sy: new Float32Array(N), sz: new Float32Array(N), seed: new Float32Array(N),
    kx: new Float32Array(N), ky: new Float32Array(N), kz: new Float32Array(N), cl: new Uint8Array(N), q: new Uint8Array(N),
    dq: new Float32Array(N), nearRank: new Int32Array(N).fill(1e9), keyRank: new Int8Array(N).fill(-1),
    expRank: new Int8Array(N).fill(-1), candRank: new Int8Array(N).fill(-1), hlRank: new Int8Array(N).fill(-1),
  };
  const golden = Math.PI * (3 - Math.sqrt(5));
  const centers = [[-0.42, 0.34, 0.22], [0.5, 0.42, -0.15], [0.12, -0.5, 0.36], [-0.55, -0.3, -0.3], [0.55, -0.22, 0.32], [0.02, 0.12, -0.58]];
  for (let i = 0; i < N; i += 1) {
    const y = 1 - (2 * (i + 0.5)) / N;
    const rr = Math.sqrt(1 - y * y);
    m.sx[i] = Math.cos(i * golden) * rr; m.sy[i] = y; m.sz[i] = Math.sin(i * golden) * rr;
    m.seed[i] = r();
    const c = Math.floor(r() * 6);
    m.cl[i] = c;
    let x = centers[c][0] + gauss() * 0.15; let yy = centers[c][1] + gauss() * 0.15; let z = centers[c][2] + gauss() * 0.15;
    const len = Math.hypot(x, yy, z);
    if (len > 1.02) { x /= len / 1.02; yy /= len / 1.02; z /= len / 1.02; }
    m.kx[i] = x; m.ky[i] = yy; m.kz[i] = z;
    m.q[i] = m.seed[i] < 0.24 ? 1 : 0; // these particles become the question
  }
  m.Q = [centers[0][0] + 0.36, centers[0][1] + 0.1, centers[0][2] + 0.1]; // in open space beside the first cluster, so its links read
  const pool = [];
  for (let i = 0; i < N; i += 1) {
    m.dq[i] = Math.hypot(m.kx[i] - m.Q[0], m.ky[i] - m.Q[1], m.kz[i] - m.Q[2]);
    if (!m.q[i]) pool.push(i);
  }
  m.near = pool.slice().sort((a, b) => m.dq[a] - m.dq[b]);
  m.near.forEach((i, k) => { m.nearRank[i] = k; });
  m.hits = m.near.slice(0, 10);
  const pick = (clusters, count, skip) => pool.filter(i => clusters.includes(m.cl[i]) && !skip.has(i) && m.dq[i] > 0.6)
    .filter((_, k) => k % 7 === 3).slice(0, count);
  m.keys = pick([2, 4], 6, new Set(m.hits));
  m.keys.forEach((i, k) => { m.keyRank[i] = k; });
  m.exp = pick([1, 3, 5], 6, new Set([...m.hits, ...m.keys]));
  m.exp.forEach((i, k) => { m.expRank[i] = k; });
  m.cands = [...m.hits, ...m.exp];
  m.cands.forEach((i, j) => { m.candRank[i] = j; });
  const order = rerankOrder(SCORES);
  m.slot = new Int8Array(SCORES.length);
  order.forEach((j, slot) => { m.slot[j] = slot; });
  m.hl = [0, 1, 2, 3, 4].map(c => pool.find(i => m.cl[i] === c && m.dq[i] > 0.15 && m.seed[i] > 0.6));
  m.hl.forEach((i, k) => { m.hlRank[i] = k; });
  m.vec = m.hl.map(() => [0, 1, 2, 3].map(() => r() * 2 - 1));
  m.qvec = [0.312, -0.118, 0.581, 0.044];
  // Ask compares the query with passages across the cloud: two close ones, four from other topics.
  const far = [1, 2, 3, 4].map(c => pool.find(i => m.cl[i] === c && m.dq[i] > 0.7 && m.seed[i] > 0.55 && m.hlRank[i] < 0));
  m.cmp = [m.near[0], m.near[4], ...far];
  m.cmpRank = new Int8Array(N).fill(-1);
  m.cmp.forEach((i, k) => { m.cmpRank[i] = k; });
  m.sims = m.cmp.map(i => clamp(0.97 - m.dq[i] * 0.52, 0.05, 0.99)); // closer in meaning, higher similarity
  // Index: even particles become a layered nearest-neighbour graph (how a vector index is searched quickly),
  // odd ones the postings of a keyword index (each word, then the passages that contain it).
  m.layer = new Int8Array(N);
  const byLayer = [[], [], []];
  for (let i = 0; i < N; i += 2) {
    m.layer[i] = m.seed[i] < 0.07 ? 2 : m.seed[i] < 0.27 ? 1 : 0;
    if (m.layer[i] || m.seed[i] < 0.42) byLayer[m.layer[i]].push(i);
  }
  m.links = [];
  for (const nodes of byLayer) {
    for (const a of nodes) {
      const near2 = nodes.filter(b => b !== a)
        .map(b => [b, Math.hypot(m.kx[a] - m.kx[b], m.kz[a] - m.kz[b])]).sort((p, q) => p[1] - q[1]).slice(0, 2);
      for (const [b] of near2) m.links.push(a, b);
    }
  }
  m.POSTINGS = [12, 9, 6, 8, 5, 7]; // passages per word
  const slots = [];
  m.POSTINGS.forEach((n, row) => { for (let col = 0; col < n; col += 1) slots.push([row, col]); });
  m.kRow = new Int8Array(N); m.kCol = new Int8Array(N);
  for (let i = 1; i < N; i += 2) { const [row, col] = slots[(i >> 1) % slots.length]; m.kRow[i] = row; m.kCol[i] = col; }
  return m;
}

const NODES = [[-0.3, -0.17], [0, -0.29], [0.3, -0.13], [-0.24, 0.17], [0.07, 0.13], [0.33, 0.22]];
const EDGES = [[0, 1, 'SIGNED'], [1, 2, 'CONTAINS'], [0, 3, 'FULFILS'], [3, 4, 'HAS'], [2, 4, 'APPLIES_TO'], [2, 5, 'DEDUCTED_ON'], [1, 4, 'DEFINES']];
const EXPAND_LABELS = ['MENTIONS', 'PART_OF', 'APPLIES_TO', 'SAME_AS', 'CITES', 'RELATED_TO'];

export function mountMore(root) {
  const canvas = root.querySelector('.more-canvas');
  const g = canvas.getContext('2d');
  const off = document.createElement('canvas');
  const og = off.getContext('2d', { willReadFrequently: true });
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const N = Math.min(innerWidth, innerHeight) < 700 ? 1200 : 1900;
  const m = buildModel(N);
  const P = { x: new Float32Array(N), y: new Float32Array(N), z: new Float32Array(N), b: new Float32Array(N).fill(0.8),
    h: new Float32Array(N), s: new Float32Array(N).fill(1), f: new Float32Array(N),
    cr: new Float32Array(N).fill(ICE[0]), cg: new Float32Array(N).fill(ICE[1]), cb: new Float32Array(N).fill(ICE[2]) };
  for (let i = 0; i < N; i += 1) { P.x[i] = m.sx[i]; P.y[i] = m.sy[i]; P.z[i] = m.sz[i]; }
  const SX = new Float32Array(N);
  const SY = new Float32Array(N);
  const T = { wx: new Float32Array(N), wy: new Float32Array(N), wi: new Float32Array(N), wd: new Float32Array(N) };
  const texts = { ask: null, write: null };
  const o = { x: 0, y: 0, z: 0, b: 0, h: 0, s: 1, f: 0, c: ICE }; // c: the hue a particle leans toward, h: how far
  const tmp = [0, 0, 0];
  let idx = null; // index layout, set on resize
  let W = 0; let H = 0; let R = 1; let cx = 0; let cy = 0; let dpr = 1;
  let step = 0; let lt = 0; let clock = 0; let last = 0; let raf = 0; let playing = !reduced;
  let prev = -1; let prevLt = 0; let prevFade = 0;
  let tilt = 0.3; let yc = 1; let ys = 0;

  /* ---------- Layout helpers ---------- */
  function sphere(i, scale = 1) {
    const x = m.sx[i]; const z = m.sz[i];
    o.x = (x * yc - z * ys) * scale; o.y = m.sy[i] * scale; o.z = (x * ys + z * yc) * scale; o.f = 0;
  }
  function cloud(i, scale = 0.92) {
    const x = m.kx[i]; const z = m.kz[i];
    o.x = (x * yc - z * ys) * scale; o.y = m.ky[i] * scale; o.z = (x * ys + z * yc) * scale; o.f = 0;
  }
  const queryWorld = (scale = 0.92) => [(m.Q[0] * yc - m.Q[2] * ys) * scale, m.Q[1] * scale, (m.Q[0] * ys + m.Q[2] * yc) * scale];
  function proj(x, y, z, f = 0) {
    const a = tilt * (1 - f);
    const ct = Math.cos(a); const st = Math.sin(a);
    const yy = y * ct - z * st; const zz = y * st + z * ct;
    const p = 3.6 / (3.6 - zz * (1 - f));
    return [cx + x * R * p, cy - yy * R * p, zz];
  }

  // Text that particles can form: lines laid out on screen, sampled into points (citations marked).
  function layoutText(text, family, weight, size, maxWidth, centerY) {
    og.font = `${weight} ${size}px ${family}`;
    const lines = [];
    let line = '';
    for (const word of text.split(' ')) {
      const next = line ? `${line} ${word}` : word;
      if (og.measureText(next).width > maxWidth && line) { lines.push(line); line = word; } else line = next;
    }
    if (line) lines.push(line);
    const lineH = size * 1.42;
    const top = centerY - ((lines.length - 1) * lineH) / 2;
    return { family, weight, size, lines: lines.map((l, k) => ({ text: l, y: top + k * lineH, x: cx - og.measureText(l).width / 2 })) };
  }
  function drawText(ctx, L, colorText, colorCite) {
    ctx.font = `${L.weight} ${L.size}px ${L.family}`;
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    for (const line of L.lines) {
      let x = line.x;
      for (const part of line.text.split(/(\[\d+\])/)) {
        if (!part) continue;
        ctx.fillStyle = /^\[\d+\]$/.test(part) ? colorCite : colorText;
        ctx.fillText(part, x, line.y);
        x += ctx.measureText(part).width;
      }
    }
  }
  function samplePoints(L, want) {
    off.width = W; off.height = H;
    og.clearRect(0, 0, W, H);
    drawText(og, L, 'rgb(255,0,0)', 'rgb(0,0,255)');
    const x0 = Math.max(0, Math.floor(Math.min(...L.lines.map(l => l.x)) - 4));
    const x1 = Math.min(W, Math.ceil(W - x0));
    const y0 = Math.max(0, Math.floor(L.lines[0].y - L.size));
    const y1 = Math.min(H, Math.ceil(L.lines.at(-1).y + L.size));
    if (x1 <= x0 || y1 <= y0) return [];
    const data = og.getImageData(x0, y0, x1 - x0, y1 - y0).data;
    const w = x1 - x0;
    let pts = [];
    for (const stepPx of [5, 4, 3, 2]) {
      pts = [];
      for (let y = 0; y < y1 - y0; y += stepPx) {
        for (let x = 0; x < w; x += stepPx) {
          const k = (y * w + x) * 4;
          if (data[k + 3] > 140) pts.push(x0 + x, y0 + y, data[k + 2] > data[k] ? 1 : 0);
        }
      }
      if (pts.length / 3 >= want * 0.9) break;
    }
    return pts;
  }
  // Particles sorted left to right meet points sorted left to right, so paths barely cross.
  function assign(ids, pts) {
    const n = pts.length / 3;
    if (!n) return;
    const order = Array.from({ length: n }, (_, k) => k).sort((a, b) => pts[a * 3] - pts[b * 3]);
    let minX = Infinity; let maxX = -Infinity;
    for (let k = 0; k < n; k += 1) { minX = Math.min(minX, pts[k * 3]); maxX = Math.max(maxX, pts[k * 3]); }
    ids.sort((a, b) => SX[a] - SX[b]);
    ids.forEach((i, j) => {
      const p = order[Math.floor((j * n) / ids.length)];
      const X = pts[p * 3] + (m.seed[i] - 0.5) * 0.8;
      T.wx[i] = (X - cx) / R; T.wy[i] = -(pts[p * 3 + 1] - cy) / R; T.wi[i] = pts[p * 3 + 2];
      T.wd[i] = (pts[p * 3] - minX) / Math.max(1, maxX - minX);
    });
  }
  function prepareAsk() {
    const size = clamp(W / 34, 20, 32);
    texts.ask = layoutText(t('more.question'), MONO, 500, size, Math.min(W * 0.84, 780), Math.max(size * 2 + 40, cy - R * 1.2));
    const ids = [];
    for (let i = 0; i < N; i += 1) if (m.q[i]) ids.push(i);
    assign(ids, samplePoints(texts.ask, ids.length));
  }
  function prepareWrite() {
    const size = clamp(W / 30, 22, 44);
    texts.write = layoutText(t('more.answer'), SERIF, 500, size, Math.min(W * 0.8, 940), cy);
    assign(Array.from({ length: N }, (_, i) => i), samplePoints(texts.write, N));
  }

  /* ---------- The ten scenes ---------- */
  const readScan = x => (x < 0.6 ? 1.4 : x < 4.4 ? 1.1 - (2.2 * (x - 0.6)) / 3.8 : -1.4);
  const readAt = v => 0.6 + ((1.1 - v) * 3.8) / 2.2; // when the scan line passes height v
  const askCrisp = x => smooth(1.7, 2.4, x) * (1 - smooth(3.3, 3.8, x));
  const writeCrisp = x => smooth(4.4, 5.8, x);
  function askQuery(x) { // where the question's particles gather, in world units
    const L = texts.ask;
    const tx = 0; const ty = L ? -(L.lines[0].y + (L.lines.at(-1).y - L.lines[0].y) / 2 - cy) / R : 1.2;
    const q = queryWorld();
    const tr = smooth(4.6, 5.8, x);
    return [mix(tx, q[0], tr), mix(ty, q[1], tr), mix(0, q[2], tr), 1 - tr];
  }
  function nodeWorld(k) { return [(NODES[k][0] * W * 0.95) / R, -(NODES[k][1] * H) / R]; }

  const PAGE = { w: 0.8, h: 1.06 };
  const pageScale = () => (W < 700 ? 0.6 : 1);
  function pagePos(k, x) {
    const ps = pageScale();
    const drop = smooth(0.1 + k * 0.25, 1.4 + k * 0.25, x);
    return [(k - 1) * (W < 700 ? 1.15 : 1.45), mix(3.1, 0.2, drop), ps];
  }
  const S = {
    upload: {
      tilt: 0.3,
      target(i, x) {
        const k = i % 3;
        const at = 3.2 + k * 0.45 + m.seed[i] * 0.5;
        if (x > at) { sphere(i); o.c = FILES[k]; o.h = 0.8; o.b = 0.85; return; }
        const [px, py, ps] = pagePos(k, x);
        const sd = m.seed[i]; const s2 = (sd * 97.31) % 1;
        let u; let v;
        if (s2 < 0.16) { // the page's outline
          const e = (s2 / 0.16) * 2 * (PAGE.w + PAGE.h);
          if (e < PAGE.w) { u = e - PAGE.w / 2; v = PAGE.h / 2; }
          else if (e < PAGE.w + PAGE.h) { u = PAGE.w / 2; v = PAGE.h / 2 - (e - PAGE.w); }
          else if (e < 2 * PAGE.w + PAGE.h) { u = PAGE.w / 2 - (e - PAGE.w - PAGE.h); v = -PAGE.h / 2; }
          else { u = -PAGE.w / 2; v = -PAGE.h / 2 + (e - 2 * PAGE.w - PAGE.h); }
          o.h = 1; o.b = 1;
        } else { // lines of text, the first one a short title
          const row = Math.floor(((s2 - 0.16) / 0.84) * 11);
          const len = row === 0 ? 0.5 : row % 4 === 3 ? 0.55 : 0.72 + 0.28 * ((row * 0.618) % 1);
          u = -PAGE.w / 2 + 0.08 + (PAGE.w - 0.16) * len * sd;
          v = PAGE.h / 2 - 0.13 - row * 0.078;
          o.h = 0.9; o.b = row === 0 ? 1 : 0.8;
        }
        o.x = px + u * ps; o.y = py + v * ps; o.z = 0; o.f = 1; o.c = FILES[k]; o.s = 0.9;
      },
      overlay(x, A) {
        const ps = pageScale();
        g.textAlign = 'center'; g.textBaseline = 'top';
        for (let k = 0; k < 3; k += 1) {
          const [px, py] = pagePos(k, x);
          const a = smooth(0.9 + k * 0.25, 1.4 + k * 0.25, x) * (1 - smooth(2.9 + k * 0.45, 3.3 + k * 0.45, x));
          if (!a) continue;
          const X = cx + px * R; const Y = cy - (py - (PAGE.h / 2) * ps) * R + 14;
          const w = PAGE.w * ps * R;
          g.globalAlpha = A * a;
          g.font = `500 ${W < 700 ? 10.5 : 12.5}px ${UI}`; g.fillStyle = rgba(SILVER, 0.85);
          g.fillText(t(`more.file.${k}`), X, Y);
          const p = smooth(1.2 + k * 0.3, 2.3 + k * 0.3, x);
          g.fillStyle = rgba(SILVER, 0.12); g.fillRect(X - w / 2, Y + 22, w, 1);
          g.fillStyle = rgba(FILES[k], 0.95); g.fillRect(X - w / 2, Y + 22, w * p, 1);
          const ok = smooth(2.3 + k * 0.3, 2.6 + k * 0.3, x);
          if (ok) { g.globalAlpha = A * a * ok; g.font = `${W < 700 ? 10 : 11.5}px ${UI}`; g.fillStyle = rgba(FILES[k], 0.9); g.fillText(t('more.checked'), X, Y + 30); }
        }
      },
    },
    read: {
      tilt: 0.28,
      target(i, x) {
        sphere(i);
        const yy = o.y * Math.cos(tilt) - o.z * Math.sin(tilt);
        const s = readScan(x);
        const scanned = x >= 4.4 || (x >= 0.6 && yy > s);
        const band = Math.exp(-(((yy - s) / 0.05) ** 2));
        if (scanned) { o.c = aurora(tmp, yy + 0.18 * Math.sin(clock * 0.7 + m.seed[i] * 3)); o.h = 0.9; o.b = 0.95; }
        else { o.c = FILES[i % 3]; o.h = 0.3; o.b = 0.26; }
        if (band > 0.05) { o.h = Math.max(o.h * (1 - band), band); o.c = band > 0.5 ? ICE : o.c; o.b = Math.max(o.b, band); }
        o.s = 1 + band * 1.5;
      },
      overlay(x, A) {
        const s = readScan(x);
        if (Math.abs(s) <= 1.15) {
          const Y = cy - s * R;
          const half = R * 1.35;
          const line = g.createLinearGradient(cx - half, 0, cx + half, 0);
          line.addColorStop(0, rgba(ICE, 0)); line.addColorStop(0.5, rgba(ICE, 0.9)); line.addColorStop(1, rgba(ICE, 0));
          g.globalAlpha = A;
          const glow = g.createLinearGradient(0, Y - 26, 0, Y + 26);
          glow.addColorStop(0, rgba(ICE, 0)); glow.addColorStop(0.5, rgba(ICE, 0.1)); glow.addColorStop(1, rgba(ICE, 0));
          g.fillStyle = glow; g.fillRect(cx - half, Y - 26, half * 2, 52);
          g.strokeStyle = line; g.lineWidth = 1; g.beginPath(); g.moveTo(cx - half, Y); g.lineTo(cx + half, Y); g.stroke();
          const rx = Math.sqrt(Math.max(0, 1 - s * s)) * R;
          g.strokeStyle = rgba(ICE, 0.45); g.beginPath(); g.ellipse(cx, Y, Math.max(1, rx), Math.max(1, rx * Math.sin(tilt)), 0, 0, TAU); g.stroke();
        }
        // What reading pulls out: headings and page numbers appear as the line passes them.
        if (W < 700) return;
        g.font = `500 15px ${SERIF}`; g.textAlign = 'left'; g.textBaseline = 'middle';
        [0.72, 0.28, -0.16, -0.6].forEach((v, k) => {
          const a = smooth(readAt(v), readAt(v) + 0.5, x);
          if (!a) return;
          const Y = cy - v * R * Math.cos(tilt);
          const edge = cx + Math.sqrt(1 - v * v) * R + 10;
          const X = cx + R * 1.3;
          const c = aurora(tmp, v);
          g.globalAlpha = A * a;
          g.strokeStyle = rgba(c, 0.55); g.lineWidth = 0.8;
          g.beginPath(); g.moveTo(edge, Y); g.lineTo(X - 10, Y); g.stroke();
          g.fillStyle = rgba(SILVER, 0.9); g.fillText(t(`more.read.${k}`), X, Y);
        });
      },
    },
    split: {
      tilt: 0.14,
      target(i, x) {
        const sep = smooth(1.3, 3.4, x);
        const k = clamp(Math.floor((m.sy[i] + 1) * 3), 0, 5);
        const dir = k % 2 ? 1 : -1;
        const a = dir * sep * Math.max(0, x - 1.3) * 0.35;
        const ca = Math.cos(a); const sa = Math.sin(a);
        sphere(i);
        const px = o.x * ca - o.z * sa; const pz = o.x * sa + o.z * ca;
        o.x = px + dir * sep * 0.12; o.z = pz; o.y = m.sy[i] + (k - 2.5) * sep * 0.17;
        const yb = Math.round((m.sy[i] + 1) * 3) / 3 - 1;
        const edge = Math.abs(yb) < 0.99 ? Math.exp(-(((m.sy[i] - yb) / 0.035) ** 2)) : 0;
        const cut = smooth(0.3, 1.2, x) * (1 - sep);
        o.b = 0.62 + 0.38 * (1 - Math.abs(m.sy[i]));
        if (edge * cut > 0.3) { o.c = ICE; o.h = 1; } else { o.c = HUES[k]; o.h = 0.35 + 0.5 * sep; }
        o.s = 1 + edge * cut;
      },
      overlay(x, A) {
        const fade = 1 - smooth(1.3, 2.2, x);
        if (fade <= 0) return;
        g.lineWidth = 1;
        for (let j = 1; j <= 5; j += 1) {
          const yb = -1 + j / 3;
          const p = smooth(0.2 + 0.1 * j, 0.9 + 0.1 * j, x);
          if (p <= 0) continue;
          const rx = Math.sqrt(1 - yb * yb) * R * 1.18;
          const Y = cy - yb * R * Math.cos(tilt);
          g.globalAlpha = A * fade;
          g.strokeStyle = rgba(ICE, 0.75);
          g.beginPath(); g.moveTo(cx - rx, Y); g.lineTo(cx - rx + rx * 2 * p, Y); g.stroke();
        }
      },
    },
    embed: {
      tilt: 0.3,
      target(i, x) {
        const u = smooth(0.2, 2.4, x);
        sphere(i);
        const ax = o.x; const ay = o.y; const az = o.z;
        cloud(i);
        o.x = mix(ax, o.x, u); o.y = mix(ay, o.y, u); o.z = mix(az, o.z, u);
        o.b = mix(0.8, 0.45 + 0.4 * m.seed[i], u);
        o.c = HUES[m.cl[i]]; o.h = 0.35 + 0.45 * u;
        const k = m.hlRank[i];
        if (k >= 0) { const on = smooth(1.8 + k * 0.55, 2.2 + k * 0.55, x); o.h = Math.max(o.h, on); o.b = mix(o.b, 1, on); o.s = 1 + on * 2.4; }
      },
      overlay(x, A) {
        g.font = `12px ${MONO}`; g.textBaseline = 'middle';
        m.hl.forEach((i, k) => {
          const at = 1.8 + k * 0.55;
          const a = smooth(at, at + 0.4, x);
          if (!a) return;
          const side = SX[i] < cx ? -1 : 1;
          const age = x - at;
          const nums = m.vec[k].map(v => {
            const val = age < 0.7 ? Math.random() * 2 - 1 : v;
            return `${val < 0 ? '−' : ' '}${Math.abs(val).toFixed(3)}`;
          });
          const text = `[${nums.join('  ')}  … ]`;
          const tw = g.measureText(text).width;
          let ax = cx + side * R * 1.45;
          ax = side > 0 ? Math.min(ax, W - 20 - tw) : Math.max(ax, 20 + tw);
          const ay = cy + (k - 2) * R * 0.36;
          g.globalAlpha = A * a;
          g.strokeStyle = rgba(HUES[m.cl[i]], 0.6); g.lineWidth = 0.8;
          g.beginPath(); g.moveTo(SX[i], SY[i]); g.lineTo(ax - side * 16, ay); g.lineTo(ax - side * 6, ay); g.stroke();
          g.fillStyle = rgba(SILVER, 0.88); g.textAlign = side > 0 ? 'left' : 'right';
          g.fillText(text, ax, ay);
          if (k === 0) { g.fillStyle = rgba(SILVER, 0.45); g.font = `12px ${UI}`; g.fillText(t('more.dims'), ax, ay - 18); g.font = `12px ${MONO}`; }
        });
      },
    },
    index: {
      tilt: 0.42,
      vec(i) { // where node i sits on its plate, in world units
        const L = idx;
        const px = m.kx[i] * 0.62 * L.plate; const pz = m.kz[i] * 0.62 * L.plate;
        return [L.vx + px * yc - pz * ys, L.vy + (m.layer[i] - 1) * 0.5 * L.plate, px * ys + pz * yc];
      },
      vecAt: i => 0.3 + m.layer[i] * 0.7 + m.seed[i] * 0.4,
      keyAt: i => 0.6 + m.kRow[i] * 0.3 + m.kCol[i] * 0.05,
      target(i, x) {
        if (i % 2 === 0) {
          if (x < this.vecAt(i)) { cloud(i); o.c = HUES[m.cl[i]]; o.h = 0.7; o.b = 0.5; return; }
          [o.x, o.y, o.z] = this.vec(i); o.f = 0;
          const top = m.layer[i];
          o.c = HUES[m.cl[i]]; o.h = 0.8; o.b = top ? 1 : 0.62; o.s = top ? 1.5 + top * 0.5 : 0.9;
          return;
        }
        if (x < this.keyAt(i)) { cloud(i); o.c = HUES[m.cl[i]]; o.h = 0.7; o.b = 0.5; return; }
        o.x = idx.px0 + m.kCol[i] * idx.pgap + (m.seed[i] - 0.5) * 0.012; o.y = idx.ry0 - m.kRow[i] * idx.rgap; o.z = 0; o.f = 1;
        o.c = KEYWORD; o.h = 0.95; o.b = 0.5; o.s = 1.15;
      },
      overlay(x, A) {
        const L = idx;
        // Vector index: links inside each layer, and a drop line from every upper node to the layer below.
        g.lineWidth = 0.7;
        for (let k = 0; k < m.links.length; k += 2) {
          const a = m.links[k]; const b = m.links[k + 1];
          const on = smooth(Math.max(this.vecAt(a), this.vecAt(b)) + 0.5, Math.max(this.vecAt(a), this.vecAt(b)) + 1.1, x);
          if (!on) continue;
          g.globalAlpha = A * on * (m.layer[a] ? 0.42 : 0.16); g.strokeStyle = rgba(ICE, 1);
          g.beginPath(); g.moveTo(SX[a], SY[a]); g.lineTo(SX[b], SY[b]); g.stroke();
        }
        for (let i = 0; i < N; i += 2) {
          if (m.layer[i] < 2) continue; // drop lines only from the top layer, where a search starts
          const on = smooth(this.vecAt(i) + 0.6, this.vecAt(i) + 1.2, x);
          if (!on) continue;
          const [vx, vy, vz] = this.vec(i);
          const [X, Y] = proj(vx, vy - 1.0 * L.plate, vz);
          g.globalAlpha = A * on * 0.22; g.strokeStyle = rgba(HUES[m.cl[i]], 1);
          g.beginPath(); g.moveTo(SX[i], SY[i]); g.lineTo(X, Y); g.stroke();
        }
        // Keyword index: each word, then its postings.
        g.font = `500 ${W < 700 ? 13 : 15}px ${SERIF}`; g.textAlign = 'right'; g.textBaseline = 'middle';
        m.POSTINGS.forEach((_, row) => {
          const a = smooth(0.4 + row * 0.3, 0.8 + row * 0.3, x);
          if (!a) return;
          g.globalAlpha = A * a; g.fillStyle = rgba(SILVER, 0.92);
          g.fillText(t(`more.term.${row}`), cx + (L.px0 - 0.14) * R, cy - (L.ry0 - row * L.rgap) * R);
        });
        const la = smooth(1.2, 1.9, x);
        if (!la) return;
        g.globalAlpha = A * la; g.textAlign = 'center'; g.textBaseline = 'bottom';
        const [, vTop] = proj(L.vx, L.vy + 0.5 * L.plate + 0.62 * L.plate, 0);
        const kx = cx + ((L.px0 - 0.5 + L.px0 + 11 * L.pgap) / 2) * R; const kTop = cy - (L.ry0 + 0.3) * R;
        for (const [X, Y, title, note] of [[cx + L.vx * R, vTop - 6, 'more.vectorIndex', 'more.vectorNote'], [kx, kTop, 'more.keywordIndex', 'more.keywordNote']]) {
          g.font = `600 13px ${UI}`; g.fillStyle = rgba(SILVER, 0.9); g.fillText(t(title), X, Y - 16);
          g.font = `italic 13px ${SERIF}`; g.fillStyle = rgba(SILVER, 0.55); g.fillText(t(note), X, Y);
        }
      },
    },
    link: {
      tilt: 0.3,
      target(i, x) {
        const k = i % 6;
        const [nx, ny] = nodeWorld(k);
        const a = clock * 0.5 + k;
        const ca = Math.cos(a); const sa = Math.sin(a);
        const r = 0.3 * (1 + 0.06 * this.pulse(k, x));
        o.x = nx + (m.sx[i] * ca - m.sz[i] * sa) * r; o.y = ny + m.sy[i] * r; o.z = (m.sx[i] * sa + m.sz[i] * ca) * r; o.f = 1;
        const p = this.pulse(k, x);
        o.b = 0.7 + 0.3 * p; o.c = HUES[k]; o.h = 0.6 + 0.4 * p; o.s = 1;
      },
      pulse(k, x) { // a node brightens briefly when an edge reaches it
        let p = 0;
        EDGES.forEach(([a, b], e) => {
          if (a !== k && b !== k) return;
          const end = 2.6 + e * 0.5;
          p = Math.max(p, Math.exp(-(((x - end) / 0.25) ** 2)));
        });
        return p;
      },
      overlay(x, A) {
        const rN = 0.36 * R;
        const center = k => [cx + NODES[k][0] * W * 0.95, cy + NODES[k][1] * H];
        g.lineWidth = 1;
        EDGES.forEach(([a, b, rel], e) => {
          const p = smooth(2 + e * 0.5, 2.6 + e * 0.5, x);
          if (!p) return;
          const [ax, ay] = center(a); const [bx, by] = center(b);
          const len = Math.hypot(bx - ax, by - ay) || 1;
          const ux = (bx - ax) / len; const uy = (by - ay) / len;
          const sx = ax + ux * rN; const sy = ay + uy * rN;
          const ex = mix(sx, bx - ux * rN, p); const ey = mix(sy, by - uy * rN, p);
          g.globalAlpha = A; g.strokeStyle = rgba(ICE, 0.5);
          g.beginPath(); g.moveTo(sx, sy); g.lineTo(ex, ey); g.stroke();
          if (p >= 1) {
            const f = (clock * 0.32 + e * 0.23) % 1;
            g.fillStyle = rgba(ICE, 0.95);
            g.beginPath(); g.arc(mix(sx, ex, f), mix(sy, ey, f), 1.8, 0, TAU); g.fill();
          }
          const la = smooth(2.4 + e * 0.5, 2.9 + e * 0.5, x);
          if (la) {
            g.globalAlpha = A * la * 0.6; g.fillStyle = rgba(SILVER, 1); g.font = `10.5px ${MONO}`; g.textAlign = 'center'; g.textBaseline = 'middle';
            g.fillText(rel, (sx + bx - ux * rN) / 2, (sy + by - uy * rN) / 2 - 9);
          }
        });
        g.font = `500 13px ${UI}`; g.textAlign = 'center'; g.textBaseline = 'top';
        NODES.forEach((_, k) => {
          const a = smooth(1 + k * 0.12, 1.6 + k * 0.12, x);
          if (!a) return;
          const [X, Y] = center(k);
          g.globalAlpha = A * a; g.fillStyle = rgba(SILVER, 0.85);
          g.fillText(t(`more.entity.${k}`), X, Y + rN + 8);
        });
      },
    },
    ask: {
      tilt: 0.3,
      enter: prepareAsk,
      target(i, x) {
        if (!m.q[i]) {
          cloud(i);
          const n = m.cmpRank[i];
          const on = n >= 0 ? smooth(5.9 + n * 0.12, 6.3 + n * 0.12, x) * m.sims[n] : 0;
          o.b = 0.36 + on * 0.64; o.c = HUES[m.cl[i]]; o.h = 0.4 + 0.6 * on; o.s = 1 + on * 1.8;
          return;
        }
        if (x < 0.3 + T.wd[i] * 1.4) { cloud(i); o.b = 0.5; return; }
        if (x < 3.6) {
          o.x = T.wx[i]; o.y = T.wy[i]; o.z = 0; o.f = 1;
          o.b = 1 - askCrisp(x) * 0.8; o.h = 0; o.s = 0.9;
          return;
        }
        const c = smooth(3.6, 4.5, x);
        const [qx, qy, qz, qf] = askQuery(x);
        const core = 0.035;
        o.x = mix(T.wx[i], qx, c) + m.sx[i] * core * c; o.y = mix(T.wy[i], qy, c) + m.sy[i] * core * c;
        o.z = mix(0, qz, c) + m.sz[i] * core * c; o.f = mix(1, qf, c);
        o.b = 1; o.h = c; o.s = 1;
      },
      overlay(x, A) {
        const L = texts.ask;
        const crisp = askCrisp(x);
        if (L && crisp) { g.globalAlpha = A * crisp; drawText(g, L, rgba([242, 244, 247], 1), rgba(ICE, 1)); }
        const [qx, qy, qz, qf] = askQuery(x);
        const [QX, QY] = proj(qx, qy, qz, qf);
        const live = smooth(4.3, 4.8, x);
        if (live) {
          const glow = g.createRadialGradient(QX, QY, 0, QX, QY, 30);
          glow.addColorStop(0, rgba(ICE, 0.45)); glow.addColorStop(1, rgba(ICE, 0));
          g.globalAlpha = A * live; g.fillStyle = glow; g.fillRect(QX - 30, QY - 30, 60, 60);
        }
        const la = smooth(4.4, 4.9, x) * (1 - smooth(6, 6.6, x));
        if (la) {
          g.globalAlpha = A * la; g.font = `12px ${MONO}`; g.textAlign = 'center'; g.textBaseline = 'top'; g.fillStyle = rgba(SILVER, 0.85);
          g.fillText(`${t('more.queryVector')}  [${m.qvec.map(v => `${v < 0 ? '−' : ''}${Math.abs(v).toFixed(3)}`).join('  ')}  … ]`, QX, QY + 20);
        }
        g.font = `11px ${MONO}`; g.textAlign = 'center'; g.textBaseline = 'middle';
        for (let n = 0; n < 6; n += 1) {
          const a = smooth(5.9 + n * 0.12, 6.3 + n * 0.12, x);
          if (!a) continue;
          const i = m.cmp[n];
          g.globalAlpha = A * a * mix(0.35, 1, m.sims[n]); g.strokeStyle = rgba(ICE, 0.5); g.lineWidth = 0.8;
          g.beginPath(); g.moveTo(QX, QY); g.lineTo(SX[i], SY[i]); g.stroke();
          const dx = SX[i] - QX; const dy = SY[i] - QY; const len = Math.hypot(dx, dy) || 1;
          const lx = SX[i] + (dx / len) * 20; const ly = SY[i] + (dy / len) * 14 + 8;
          g.fillStyle = rgba(SILVER, 0.9);
          g.fillText((m.sims[n] * smooth(5.9 + n * 0.12, 6.8 + n * 0.12, x)).toFixed(2), lx + 12, ly - 8);
        }
      },
    },
    search: {
      tilt: 0.3,
      wave: x => Math.max(0, (x - 0.4) * 0.62),
      target(i, x) {
        if (m.q[i]) {
          const [qx, qy, qz] = queryWorld();
          o.x = qx + m.sx[i] * 0.035; o.y = qy + m.sy[i] * 0.035; o.z = qz + m.sz[i] * 0.035; o.f = 0; o.b = 1; o.h = 1; o.s = 1;
          return;
        }
        cloud(i);
        const d = m.dq[i] * 0.92;
        const rw = this.wave(x);
        const band = x > 0.4 ? Math.exp(-(((d - rw) / 0.05) ** 2)) : 0;
        const hit = m.nearRank[i] < 10 && rw > d ? 1 : 0;
        const kk = m.keyRank[i];
        const key = kk >= 0 ? smooth(3.6 + kk * 0.28, 3.9 + kk * 0.28, x) : 0;
        o.b = Math.max(0.26, band * 0.9, hit, key); o.s = 1 + Math.max(hit * 1.4, key * 1.4, band * 0.6);
        if (hit) { o.c = ICE; o.h = 1; } else if (key > 0.01) { o.c = KEYWORD; o.h = key; }
        else { o.c = band > 0.3 ? ICE : HUES[m.cl[i]]; o.h = 0.3 + band * 0.7; }
      },
      overlay(x, A) {
        const [qx, qy, qz] = queryWorld();
        const [QX, QY] = proj(qx, qy, qz);
        const glow = g.createRadialGradient(QX, QY, 0, QX, QY, 30);
        glow.addColorStop(0, rgba(ICE, 0.45)); glow.addColorStop(1, rgba(ICE, 0));
        g.globalAlpha = A; g.fillStyle = glow; g.fillRect(QX - 30, QY - 30, 60, 60);
        const rw = this.wave(x);
        if (rw > 0 && rw < 1.9) {
          g.globalAlpha = A * (1 - rw / 1.9) * 0.55; g.strokeStyle = rgba(ICE, 1); g.lineWidth = 1;
          g.beginPath(); g.arc(QX, QY, rw * R, 0, TAU); g.stroke();
        }
        g.lineWidth = 0.7;
        for (const i of m.hits) {
          if (m.dq[i] * 0.92 > rw) continue;
          g.globalAlpha = A * 0.22; g.strokeStyle = rgba(ICE, 1);
          g.beginPath(); g.moveTo(QX, QY); g.lineTo(SX[i], SY[i]); g.stroke();
        }
        g.font = `500 12px ${UI}`; g.textAlign = 'left'; g.textBaseline = 'bottom';
        m.keys.forEach((i, kk) => {
          const a = smooth(3.6 + kk * 0.28, 3.9 + kk * 0.28, x) * (1 - smooth(6.4, 7, x));
          if (!a) return;
          const right = kk % 2 === 0;
          g.globalAlpha = A * a; g.fillStyle = rgba(KEYWORD, 0.95); g.textAlign = right ? 'left' : 'right';
          g.fillText(t(`more.word.${kk}`), SX[i] + (right ? 9 : -9), SY[i] - 4 + ((kk % 3) - 1) * 12);
        });
      },
    },
    expand: {
      tilt: 0.3,
      target(i, x) {
        if (m.q[i]) { S.search.target(i, 9); return; }
        cloud(i);
        const hit = m.nearRank[i] < 10;
        const key = m.keyRank[i] >= 0;
        const e = m.expRank[i];
        if (e >= 0) {
          const on = smooth(1.7 + e * 0.55, 2 + e * 0.55, x);
          o.b = 0.24 + on * 0.76; o.c = on > 0.1 ? GRAPH : HUES[m.cl[i]]; o.h = 0.3 + 0.7 * on; o.s = 1 + on * 1.8;
          return;
        }
        o.b = hit ? 1 : key ? 0.85 : 0.22; o.c = hit ? ICE : key ? KEYWORD : HUES[m.cl[i]]; o.h = hit || key ? 1 : 0.3; o.s = hit || key ? 2.2 : 1;
      },
      overlay(x, A) {
        const [qx, qy, qz] = queryWorld();
        const [QX, QY] = proj(qx, qy, qz);
        const glow = g.createRadialGradient(QX, QY, 0, QX, QY, 30);
        glow.addColorStop(0, rgba(ICE, 0.4)); glow.addColorStop(1, rgba(ICE, 0));
        g.globalAlpha = A; g.fillStyle = glow; g.fillRect(QX - 30, QY - 30, 60, 60);
        m.exp.forEach((dst, k) => {
          const src = k % 2 ? m.keys[k >> 1] : m.hits[k >> 1]; // graph walks start from both kinds of hit
          const start = 0.8 + k * 0.55;
          const p = smooth(start, start + 0.9, x);
          if (!p) return;
          const ax = SX[src]; const ay = SY[src]; const bx = SX[dst]; const by = SY[dst];
          const len = Math.hypot(bx - ax, by - ay) || 1;
          const mx = (ax + bx) / 2 - ((by - ay) / len) * len * 0.22; const my = (ay + by) / 2 + ((bx - ax) / len) * len * 0.22;
          g.globalAlpha = A; g.strokeStyle = rgba(GRAPH, 0.7); g.lineWidth = 1;
          g.beginPath(); g.moveTo(ax, ay);
          let hx = ax; let hy = ay;
          for (let s = 1; s <= 28; s += 1) {
            const u = (s / 28) * p;
            hx = (1 - u) * (1 - u) * ax + 2 * (1 - u) * u * mx + u * u * bx;
            hy = (1 - u) * (1 - u) * ay + 2 * (1 - u) * u * my + u * u * by;
            g.lineTo(hx, hy);
          }
          g.stroke();
          if (p < 1) { g.fillStyle = rgba(GRAPH, 1); g.beginPath(); g.arc(hx, hy, 2.4, 0, TAU); g.fill(); }
          const la = k % 2 ? 0 : smooth(start + 0.9, start + 1.3, x); // every other path named, so names never pile up
          if (la) {
            g.globalAlpha = A * la * 0.6; g.fillStyle = rgba(SILVER, 1); g.font = `10.5px ${MONO}`; g.textAlign = 'center'; g.textBaseline = 'middle';
            g.fillText(EXPAND_LABELS[k], mx, my);
          }
        });
      },
    },
    rerank: {
      tilt: 0.3,
      ring: 1.1,
      target(i, x) {
        if (m.q[i]) {
          const [qx, qy, qz] = queryWorld();
          const u = smooth(0, 1.4, x);
          o.x = mix(qx, 0, u) + m.sx[i] * 0.05; o.y = mix(qy, 0, u) + m.sy[i] * 0.05; o.z = mix(qz, 0, u) + m.sz[i] * 0.05;
          o.f = u; o.b = 1; o.h = 1; o.s = 1;
          return;
        }
        const j = m.candRank[i];
        const shrink = mix(0.92, 0.6, smooth(0, 1.4, x));
        cloud(i, shrink);
        if (j < 0) { o.b = mix(0.4, 0.16, smooth(0, 1.2, x)); o.c = HUES[m.cl[i]]; o.h = 0.25; return; }
        const cx0 = o.x; const cy0 = o.y; const cz0 = o.z;
        const sw = smooth(2.6, 4.2, x);
        const ang = -Math.PI / 2 + (mix(j, m.slot[j], sw) * TAU) / SCORES.length;
        const out = smooth(0.1, 1.5, x);
        const top = m.slot[j] < 8;
        const fall = top ? 0 : smooth(5.4, 6.6, x);
        const k = out * (1 - fall);
        o.x = mix(cx0, Math.cos(ang) * this.ring, k); o.y = mix(cy0, -Math.sin(ang) * this.ring, k); o.z = mix(cz0, 0, k); o.f = k;
        const kept = top ? smooth(4, 4.6, x) : 0;
        o.b = top ? 1 : mix(0.85, 0.2, fall); o.s = mix(1, 3.4, k);
        o.c = kept > 0.5 ? MINT : j < 10 ? ICE : GRAPH; o.h = top ? 1 : 1 - fall;
      },
      overlay(x, A) {
        const ra = smooth(0.8, 1.6, x);
        if (ra) { g.globalAlpha = A * ra * 0.12; g.strokeStyle = rgba(SILVER, 1); g.lineWidth = 1; g.beginPath(); g.arc(cx, cy, this.ring * R, 0, TAU); g.stroke(); }
        const a = smooth(1.8, 2.4, x);
        if (!a) return;
        g.font = `11.5px ${MONO}`; g.textAlign = 'center'; g.textBaseline = 'middle';
        m.cands.forEach((i, j) => {
          const top = m.slot[j] < 8;
          const fade = top ? 1 : 1 - smooth(5.2, 5.8, x);
          if (!fade) return;
          const dx = SX[i] - cx; const dy = SY[i] - cy;
          const len = Math.hypot(dx, dy) || 1;
          const settled = smooth(4, 4.6, x);
          g.globalAlpha = A * a * fade;
          g.fillStyle = top && settled ? rgba(MINT, mix(0.7, 1, settled)) : rgba(SILVER, 0.6);
          g.fillText(SCORES[j].toFixed(1), SX[i] + (dx / len) * 26, SY[i] + (dy / len) * 20);
          if (j >= 10) { // reached through the graph
            g.strokeStyle = rgba(GRAPH, 0.6); g.lineWidth = 0.8;
            g.beginPath(); g.arc(SX[i], SY[i], 7, 0, TAU); g.stroke();
          }
        });
      },
    },
    write: {
      tilt: 0.3,
      rate: 2.4,
      enter: prepareWrite,
      target(i, x) {
        if (x < 0.5 + T.wd[i] * 2.8) {
          sphere(i, mix(1, 0.42, smooth(0, 3.3, x)));
          o.b = 0.85; o.c = HUES[m.cl[i]]; o.h = 0.75; o.s = 1;
          return;
        }
        const crisp = writeCrisp(x);
        o.x = T.wx[i]; o.y = T.wy[i]; o.z = 0; o.f = 1;
        o.c = T.wi[i] ? ICE : HUES[m.cl[i]]; o.h = T.wi[i] ? 1 : 0.7 * (1 - smooth(3.4, 5, x));
        o.b = mix(1, 0.1, crisp); o.s = mix(0.95, 0.55, crisp);
      },
      overlay(x, A) {
        const L = texts.write;
        const a = writeCrisp(x);
        if (!L || !a) return;
        g.globalAlpha = A * a;
        drawText(g, L, rgba([242, 244, 247], 1), rgba(ICE, 1));
      },
    },
  };

  /* ---------- Rendering ---------- */
  function resize() {
    const r = root.getBoundingClientRect();
    dpr = Math.min(2, devicePixelRatio || 1);
    W = Math.max(1, Math.round(r.width)); H = Math.max(1, Math.round(r.height));
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    R = Math.min(W * 0.27, H * 0.25);
    cx = W / 2; cy = H * 0.42;
    const half = W / 2 / R;
    idx = W < 700
      ? { vx: 0, vy: 0.95, plate: 0.85, px0: -0.5, pgap: (half - 0.62) / 11, ry0: -0.3, rgap: 0.2 }
      : { vx: -1.0, vy: 0.02, plate: 1, px0: 0.75, pgap: Math.min(0.11, (half - 0.95) / 11), ry0: 0.55, rgap: 0.22 };
    if (texts.ask) prepareAsk();
    if (texts.write) prepareWrite();
  }

  function draw(dt) {
    const scene = S[SCENES[step]];
    tilt += ((scene.tilt ?? 0.3) - tilt) * (reduced ? 1 : 1 - Math.exp(-dt * 2));
    const yaw = clock * 0.14;
    yc = Math.cos(yaw); ys = Math.sin(yaw);
    const k = reduced ? 1 : 1 - Math.exp(-dt * (scene.rate ?? 3));
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, W, H);
    g.globalCompositeOperation = 'lighter';
    g.globalAlpha = 1;
    const base = Math.max(1.05, R / 170);
    for (let i = 0; i < N; i += 1) {
      o.b = 0.8; o.h = 0; o.s = 1; o.f = 0; o.c = ICE;
      scene.target(i, lt);
      P.cr[i] += (o.c[0] - P.cr[i]) * k; P.cg[i] += (o.c[1] - P.cg[i]) * k; P.cb[i] += (o.c[2] - P.cb[i]) * k;
      P.x[i] += (o.x - P.x[i]) * k; P.y[i] += (o.y - P.y[i]) * k; P.z[i] += (o.z - P.z[i]) * k;
      P.b[i] += (o.b - P.b[i]) * k; P.h[i] += (o.h - P.h[i]) * k; P.s[i] += (o.s - P.s[i]) * k; P.f[i] += (o.f - P.f[i]) * k;
      const f = P.f[i];
      const [X, Y, zz] = proj(P.x[i], P.y[i], P.z[i], f);
      SX[i] = X; SY[i] = Y;
      const depth = mix(clamp((zz + 1) / 2, 0, 1), 1, f);
      const alpha = clamp(P.b[i] * mix(0.32, 1, depth), 0, 1);
      if (alpha < 0.02) continue;
      const h = P.h[i];
      g.fillStyle = `rgba(${Math.round(mix(SILVER[0], P.cr[i], h))},${Math.round(mix(SILVER[1], P.cg[i], h))},${Math.round(mix(SILVER[2], P.cb[i], h))},${alpha})`;
      const size = base * P.s[i] * mix(0.6, 1.15, depth);
      g.beginPath(); g.arc(X, Y, size, 0, TAU); g.fill();
    }
    g.globalCompositeOperation = 'source-over';
    if (prevFade > 0 && prev >= 0) { S[SCENES[prev]].overlay?.(prevLt, prevFade); }
    g.globalAlpha = 1;
    scene.overlay?.(lt, reduced ? 1 : smooth(0, 0.35, lt));
    g.globalAlpha = 1;
  }

  function frame(now) {
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 0.016;
    last = now;
    clock += dt;
    if (playing) lt += dt;
    if (prevFade > 0) { prevFade = Math.max(0, prevFade - dt / 0.45); prevLt += dt; }
    if (playing && lt > DURATION[SCENES[step]]) { if (step < SCENES.length - 1) go(step + 1); else playing = false; }
    draw(dt);
    ui.sync();
    raf = requestAnimationFrame(frame);
  }

  function go(n, { instant = false } = {}) {
    if (n < 0 || n >= SCENES.length) return;
    if (!instant) { prev = step; prevLt = lt; prevFade = 1; }
    step = n;
    lt = reduced ? 30 : 0;
    S[SCENES[step]].enter?.();
    ui.label();
  }

  /* ---------- Interface: step name, ticks, close, pause, finale ---------- */
  const nameEl = root.querySelector('.more-name');
  const defEl = root.querySelector('.more-def');
  const numEl = root.querySelector('.more-num');
  const ticks = root.querySelector('.more-ticks');
  const end = root.querySelector('.more-end');
  const paused = root.querySelector('.more-paused');
  const ui = {
    label() {
      numEl.textContent = String(step + 1).padStart(2, '0');
      nameEl.textContent = t(`home.step.${SCENES[step]}`);
      defEl.textContent = t(`more.def.${SCENES[step]}`);
      defEl.animate?.([{ opacity: 0 }, { opacity: 0 }, { opacity: 1 }], { duration: 900, easing: 'ease' });
      nameEl.animate?.([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 520, easing: 'cubic-bezier(.2,.7,.2,1)' });
      [...ticks.children].forEach((li, k) => li.firstChild.setAttribute('aria-current', String(k === step)));
    },
    sync() {
      end.classList.toggle('show', step === SCENES.length - 1 && lt > 6.4);
      paused.hidden = playing || step === SCENES.length - 1;
    },
    build() {
      ticks.setAttribute('aria-label', t('more.ticks'));
      ticks.replaceChildren(...SCENES.map((key, k) => {
        const li = document.createElement('li');
        const b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', `${k + 1}. ${t(`home.step.${key}`)}`);
        b.addEventListener('click', event => { event.stopPropagation(); go(k); });
        li.append(b);
        return li;
      }));
    },
  };
  ui.build();

  // One step per wheel gesture, so trackpad momentum never skips a scene.
  let wheelSum = 0; let wheelUsed = false; let wheelIdle = 0;
  root.addEventListener('wheel', event => {
    event.preventDefault();
    clearTimeout(wheelIdle);
    wheelIdle = setTimeout(() => { wheelUsed = false; wheelSum = 0; }, 220);
    if (wheelUsed) return;
    wheelSum += event.deltaY;
    if (Math.abs(wheelSum) > 40) { wheelUsed = true; go(step + Math.sign(wheelSum)); }
  }, { passive: false });
  let touchY = null;
  root.addEventListener('touchstart', event => { touchY = event.touches[0].clientY; }, { passive: true });
  root.addEventListener('touchend', event => {
    if (touchY == null) return;
    const dy = touchY - event.changedTouches[0].clientY;
    if (Math.abs(dy) > 40) go(step + Math.sign(dy));
    touchY = null;
  });
  canvas.addEventListener('click', () => go(step + 1));
  root.querySelector('[data-more-replay]').addEventListener('click', () => { go(0); playing = !reduced; });
  root.addEventListener('keydown', event => {
    if (['ArrowRight', 'ArrowDown', 'PageDown'].includes(event.key)) { event.preventDefault(); go(step + 1); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(event.key)) { event.preventDefault(); go(step - 1); }
    else if (event.key === ' ') { event.preventDefault(); playing = !playing; }
    else if (event.key === 'Home') go(0);
  });
  document.addEventListener('langchange', () => {
    ui.build(); ui.label();
    if (texts.ask) prepareAsk();
    if (texts.write) prepareWrite();
  });
  new ResizeObserver(() => { if (!root.hidden) resize(); }).observe(root);
  document.addEventListener('visibilitychange', () => { if (document.hidden) cancelAnimationFrame(raf); else if (!root.hidden) { last = 0; raf = requestAnimationFrame(frame); } });

  return {
    /** from: a canvas whose orb the particles should start as (they then flow into the first scene). */
    start(from = null) {
      resize();
      prev = -1; prevFade = 0; clock = 0; playing = !reduced;
      go(0, { instant: true });
      for (let i = 0; i < N; i += 1) {
        o.b = 0.8; o.h = 0; o.s = 1; o.f = 0; o.c = ICE;
        S[SCENES[0]].target(i, reduced ? 30 : 0);
        P.x[i] = o.x; P.y[i] = o.y; P.z[i] = o.z; P.f[i] = o.f; P.h[i] = o.h; P.s[i] = o.s; P.b[i] = o.b;
        P.cr[i] = o.c[0]; P.cg[i] = o.c[1]; P.cb[i] = o.c[2];
      }
      const r = from?.getBoundingClientRect();
      if (r?.width && !reduced) { // place every particle on the landing orb, in this canvas's world units
        const box = root.getBoundingClientRect();
        const s = (Math.min(r.width, r.height) * 0.38) / R;
        const ox = (r.left + r.width / 2 - box.left - cx) / R; const oy = -(r.top + r.height / 2 - box.top - cy) / R / Math.cos(tilt);
        for (let i = 0; i < N; i += 1) {
          sphere(i, s);
          P.x[i] = o.x + ox; P.y[i] = o.y + oy; P.z[i] = o.z; P.f[i] = 0; P.h[i] = 0; P.s[i] = 1; P.b[i] = 0.8;
          P.cr[i] = ICE[0]; P.cg[i] = ICE[1]; P.cb[i] = ICE[2];
        }
        lt = 1.9; // the pages have landed, so the orb's dots flow straight into them instead of leaving the screen
      }
      draw(0.016);
      last = 0;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(frame);
    },
    stop() { cancelAnimationFrame(raf); raf = 0; },
    /** Holds scene n at time x (seconds): used to inspect a single moment. */
    seek(n, x) { go(n); lt = x; playing = false; },
    get step() { return step; },
  };
}

/** Wires the landing page's MORE links, the #more address, Esc and Close. */
export function initMore({ from = null } = {}) {
  const root = document.getElementById('more');
  if (!root) return;
  const engine = mountMore(root);
  root.engine = engine;
  let pushed = false;
  let first = true; // only the first opening grows out of the landing orb
  const show = (fromOrb = false) => {
    root.hidden = false;
    document.documentElement.classList.add('more-open');
    engine.start(fromOrb && first ? from : null);
    first = false;
    root.focus({ preventScroll: true });
  };
  const open = () => {
    if (!root.hidden) return;
    if (location.hash !== '#more') { history.pushState(null, '', '#more'); pushed = true; }
    show(true);
  };
  const close = (fromHistory = false) => {
    if (root.hidden) return;
    engine.stop();
    root.hidden = true;
    document.documentElement.classList.remove('more-open');
    if (fromHistory) return;
    // Opened from a link: step back; opened from a shared #more address: drop the hash without leaving.
    if (pushed) history.back(); else history.replaceState(null, '', location.pathname + location.search);
    pushed = false;
  };
  for (const link of document.querySelectorAll('[data-more]')) link.addEventListener('click', event => { event.preventDefault(); open(); });
  root.querySelector('.more-close').addEventListener('click', () => close());
  root.addEventListener('keydown', event => { if (event.key === 'Escape') close(); });
  addEventListener('popstate', () => { if (location.hash === '#more') open(); else close(true); });
  if (location.hash === '#more') show();
}
