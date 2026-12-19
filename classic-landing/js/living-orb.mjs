/* The landing orb, treated as a small living thing: a body of dots on a sphere that breathes, with slow ripples
   over its skin. A slow cursor parts the dots gently, like a hand through water. A fast stroke across it is a
   slash: the dots along the stroke are cut apart and the wound stays open, glowing, while the orb flinches,
   breathes faster, and then slowly knits itself back together. The real cursor is never hidden or redrawn. */

const TAU = Math.PI * 2;
const SPRING = 24; // how firmly a dot is held to its place
const DAMP = 8.5; // close to critical: dots ease back without bouncing around
const SLASH_SPEED = 650; // px/s: a stroke faster than this across the orb cuts it
const HEAL_SECONDS = 7; // how long a cut takes to close

/** Distance from point (px, py) to segment (ax, ay)-(bx, by), and which side of it the point lies on. */
export function segmentDistance(px, py, ax, ay, bx, by) {
  const dx = bx - ax; const dy = by - ay; const len2 = dx * dx + dy * dy || 1;
  const u = Math.max(0, Math.min(1, ((px - ax) * dx + (py - ay) * dy) / len2));
  const cx = ax + u * dx; const cy = ay + u * dy;
  return { d: Math.hypot(px - cx, py - cy), side: Math.sign(dx * (py - ay) - dy * (px - ax)) || 1, u };
}

/* The aura: small pieces of what RAGIFY works with (indexes, matrices, vectors, documents, numbers, embeddings,
   graphs, queries, words and scores) appear all round the orb, drift in on a slow spiral and are swallowed. */
const WORDS = ['clause', 'supplier', 'audit', 'policy', 'record', 'invoice', 'review', 'process', 'risk', 'scope',
  'owner', 'report', 'contract', 'deadline', 'evidence', 'source', 'passage', 'answer'];
const QUERIES = ['late delivery?', 'who approves?', 'what changed?', 'when is it due?', 'q: refund terms', 'q: owner of step 4'];
export const AURA_KINDS = ['index', 'vector', 'number', 'embedding', 'query', 'word', 'score'];
const pick = list => list[Math.floor(Math.random() * list.length)];
const num = () => `${Math.random() < 0.3 ? '−' : ''}0.${String(Math.floor(Math.random() * 100)).padStart(2, '0')}`;
/** The text an aura piece shows. */
export function auraText(kind) {
  switch (kind) {
    case 'index': return Math.random() < 0.5 ? `idx ${String(Math.floor(Math.random() * 9999)).padStart(4, '0')}` : `#${Math.floor(Math.random() * 900 + 100)}`;
    case 'vector': return `[${num()}, ${num()}, ${num()}]`;
    case 'number': return Math.random() < 0.7 ? (Math.random() * 10).toFixed(3) : `${(Math.random() * 9 + 1).toFixed(1)}e−${Math.ceil(Math.random() * 4)}`;
    case 'embedding': return Math.random() < 0.5 ? `emb⟨${pick([384, 768, 1024])}⟩` : `⟨${num()} ${num()} …⟩`;
    case 'query': return pick(QUERIES);
    case 'word': return pick(WORDS);
    case 'score': return `score ${(0.5 + Math.random() * 0.49).toFixed(2)}`;
    default: return null;
  }
}


const VIOLET = [150, 112, 255]; const ICE = [90, 200, 255]; const MINT = [64, 224, 160]; // as in more.mjs

export function createLivingOrb(canvas, { dots = 900, state: first = 'idle', aura = null, palette = 'ice' } = {}) {
  const ctx = canvas.getContext('2d');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const n = dots;
  const hx = new Float32Array(n); const hy = new Float32Array(n); const hz = new Float32Array(n); const seed = new Float32Array(n);
  for (let i = 0; i < n; i += 1) { // even spread over the sphere (golden-angle spiral)
    const y = 1 - ((i + 0.5) / n) * 2; const r = Math.sqrt(1 - y * y); const a = i * 2.399963;
    hx[i] = Math.cos(a) * r; hy[i] = y; hz[i] = Math.sin(a) * r; seed[i] = Math.random();
  }
  const ox = new Float32Array(n); const oy = new Float32Array(n); const vx = new Float32Array(n); const vy = new Float32Array(n);
  const sx = new Float32Array(n); const sy = new Float32Array(n);
  const cut = new Float32Array(n); // 1 just cut, falls to 0 as the dot heals
  const flash = new Float32Array(n); // 1 when an aura dot has just landed on it
  // With an aura, the orb starts empty: each dot exists only once a piece's dot has landed on it, and the orb grows
  // from small to full size as it fills in.
  const made = new Uint8Array(n).fill(aura && !reduced ? 0 : 1);
  const claimed = new Uint8Array(n);
  let madeCount = aura && !reduced ? 0 : n; let grow = madeCount / n;
  const unmadeList = [];
  let buildBudget = 0; const BUILD_SECONDS = 12; // the whole orb is made in about 12 s
  const woundList = []; // this frame's cut dots
  const P = { x: -1e4, y: -1e4, in: false, vx: 0, vy: 0, at: 0, heat: 0, gx: 0, gy: 0 };
  let W = 1; let H = 1; let dpr = 1; let t = 0; let yaw = 0; let last = 0; let raf = 0; let visible = true;
  let R = 1; let cx = 0; let cy = 0;
  let stress = 0; // rises when hurt, eases off over a few seconds: faster breathing, a flinch, a redder glow
  let phase = 0; // breathing phase, advanced at a rate that depends on stress
  let glow = 0;
  // How hurt it is (0..1), and how hard it pulls the aura in because of it: a little hurt pulls a little faster,
  // badly hurt faster still, very badly hurt fastest. Every dot it takes in lands on one of its own dots and
  // mends it, cut dots first, so the pieces visibly rebuild the orb.
  let hurt = 0; let pull = 1;
  const pullFor = h => (h < 0.05 ? 0.5 : h < 0.3 ? 2.2 : h < 0.65 ? 4 : 7); // whole and unhurt: only a slow, occasional pull
  // What the app is doing, for the workspace: busy steps make it turn and ripple faster, listening draws it in.
  let busy = 0; let busyGoal = 0; let listen = 0; let listenGoal = 0;

  const actx = aura?.getContext('2d');
  const sampler = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const items = [];
  let AW = 1; let AH = 1;

  // A piece is drawn once, large, on a hidden canvas and read back as dot positions, like the hero words.
  // Loose dots in the orb's own colour, in the headline's serif.
  const shapes = new Map();
  const SAMPLE = 4; // sampled at four times its drawn size
  const STEP = 5; // one dot every 1.25 px of the drawn piece
  const DOT = 1.1;
  const INK = 'rgb(196,222,246)'; // the orb's dots at rest
  function shape(text) {
    let pts = shapes.get(text);
    if (pts) return pts;
    if (shapes.size > 300) shapes.clear();
    const font = `500 ${13 * SAMPLE}px "Iowan Old Style", Charter, "Bitstream Charter", Georgia, serif`;
    sampler.font = font;
    const w = Math.ceil(sampler.measureText(text).width + 12); const h = 22 * SAMPLE;
    sampler.canvas.width = w; sampler.canvas.height = h;
    sampler.fillStyle = '#fff'; sampler.font = font; sampler.textAlign = 'center'; sampler.textBaseline = 'middle';
    sampler.fillText(text, w / 2, h / 2);
    const data = sampler.getImageData(0, 0, w, h).data;
    pts = [];
    for (let y = 0; y < h; y += STEP) for (let x = 0; x < w; x += STEP) if (data[(y * w + x) * 4 + 3] > 100) pts.push([(x - w / 2) / SAMPLE, (y - h / 2) / SAMPLE]);
    shapes.set(text, pts);
    return pts;
  }

  // Pieces appear anywhere on screen, now and then right beside the logo or the language switch, and travel in.
  function spawnPoint(oX, oY, r, keep) {
    for (let tries = 0; tries < 20; tries += 1) {
      let x; let y;
      const roll = Math.random();
      const near = roll < 0.12 ? document.querySelector('.brand') : roll < 0.24 ? document.querySelector('.lang') : null;
      if (near) { const b = near.getBoundingClientRect(); x = b.left + Math.random() * b.width + (Math.random() - 0.5) * 120; y = b.bottom + 6 + Math.random() * 40; }
      else { x = 30 + Math.random() * (AW - 60); y = 14 + Math.random() * (AH - 28); }
      x = Math.min(AW - 30, Math.max(30, x)); y = Math.min(AH - 12, Math.max(12, y));
      if (Math.hypot(x - oX, y - oY) < r * 1.75) continue;
      if (keep && x > keep.left && x < keep.right && y > keep.top && y < keep.bottom) continue;
      return [x, y];
    }
    return [oX + r * 2.2, oY];
  }

  function spawn(oX, oY, r, keep, fresh) {
    const [x, y] = spawnPoint(oX, oY, r, keep);
    const pts = shape(auraText(pick(AURA_KINDS)));
    items.push({ pts, x, y, d: Math.hypot(x - oX, y - oY) / r, age: fresh ? 3 : 0,
      turn: (Math.random() < 0.5 ? -1 : 1) * (0.04 + Math.random() * 0.07), rel: null,
      // each dot: when it lets go, how long its fall takes, where in the orb it lands, how its path bends
      // each dot: when it lets go, how long its fall takes, where in the orb it lands, how its path bends, whether it
      // has landed, its shimmer phase, and where it starts when the piece gathers in
      fall: pts.map(() => { const a = Math.random() * TAU; const g = 14 + Math.random() * 36;
        return [Math.random() * 1.1, 0.9 + Math.random() * 0.8, Math.random() * TAU, Math.sqrt(Math.random()) * 0.8, (Math.random() - 0.5) * 0.9, 0, Math.random() * TAU, Math.cos(a) * g, Math.sin(a) * g]; }) });
  }

  function drawAura(dt) {
    const o = canvas.getBoundingClientRect(); // the aura covers the viewport, so page and aura coordinates agree
    const k = o.width / W || 1; // the orb may be scaled (the fly-through)
    const oX = o.left + cx * k; const oY = o.top + cy * k; const r = R * k;
    const hr = document.querySelector('.hero h1')?.getBoundingClientRect();
    const keep = hr && { left: hr.left - 20, right: hr.right + 20, top: hr.top - 14, bottom: hr.bottom + 14 };
    const want = Math.round(Math.min(40, Math.max(20, (AW * AH) / 24000)));
    if (!items.length) for (let i = 0; i < want; i += 1) spawn(oX, oY, r, keep, true);
    else if (items.length < want && Math.random() < dt * 10 * pull) spawn(oX, oY, r, keep, false);
    pull += (Math.max(pullFor(hurt), madeCount < n ? 1.5 : 0.5) - pull) * (1 - Math.exp(-dt * 3)); // pulls hard until it is whole
    actx.setTransform(dpr, 0, 0, dpr, 0, 0);
    actx.clearRect(0, 0, AW, AH);
    for (let i = items.length - 1; i >= 0; i -= 1) {
      const it = items[i];
      it.age += dt;
      if (it.rel === null) { // travelling in on its own, in screen space: only the orb's pull steers it, so it never sways with the orb
        const dx = oX - it.x; const dy = oY - it.y; const dist = Math.hypot(dx, dy) || 1;
        it.d = dist / r;
        const v = (0.045 * it.d + 0.12) * r * pull; // faster from far away, so a piece from a corner still arrives
        const sw = it.turn * r * 0.9; // a slow spiral
        it.x += ((dx / dist) * v - (dy / dist) * sw) * dt; it.y += ((dy / dist) * v + (dx / dist) * sw) * dt;
        if (it.d < 1.5 + 0.25 * (pull - 1) / 6) it.rel = 0; // close enough (sooner when hurt): the orb starts pulling it apart
      } else it.rel += dt * Math.sqrt(pull);
      const px = it.x; const py = it.y; // once the orb starts pulling it apart, the piece stays where it was caught
      // it appears by gathering: its dots fly in from around and assemble
      const born = Math.min(1, it.age / 1.4);
      const gather = 1 - (1 - born) ** 3;
      let base = born * (0.4 + 0.25 * Math.min(1, (it.d - 1.5) / 1.5));
      if (keep && px > keep.left && px < keep.right && py > keep.top && py < keep.bottom) base *= 0.15; // stays out of the headline's way
      const wob = 0.6; // while it travels its dots shimmer gently in place
      const T = it.age;
      const { pts } = it;
      let left = 0;
      for (let j = 0; j < pts.length; j += 1) {
        const f = it.fall[j]; const [delay, dur, , , bend] = f;
        const lx = pts[j][0] + Math.cos(T * 1.3 + f[6]) * wob + f[7] * (1 - gather);
        const ly = pts[j][1] + Math.sin(T * 1.1 + f[6] * 1.7) * wob + f[8] * (1 - gather);
        let x = px + lx; let y = py + ly; let alpha = base; let cool = 0;
        if (it.rel !== null && it.rel > delay) { // this dot has let go: it is sucked in along a curve
          const u = Math.min(1, (it.rel - delay) / dur);
          if (u >= 1) {
            if (!f[5]) { // landed: it becomes part of the orb, making a missing dot or mending a cut one
              f[5] = 1; const q = f[9];
              if (q >= 0) {
                if (!made[q]) { made[q] = 1; madeCount += 1; }
                cut[q] = Math.max(0, cut[q] - 0.05); flash[q] = 1; stress = Math.max(0, stress - 0.0003);
              }
            }
            continue;
          }
          const e = u * u * (3 - 2 * u) * 0.35 + u * u * 0.65; // slow to leave, fast at the end
          const fx = px + lx; const fy = py + ly; // where the dot let go, on screen
          // where it lands: one of the orb's own dots, a cut one if there is any, followed as the orb turns
          if (f[9] === undefined) {
            // only what is missing or broken gets rebuilt; any other dot just sinks into the orb (-1)
            let q = -1;
            for (let tries = 0; tries < 6 && unmadeList.length && buildBudget >= 1 && q < 0; tries += 1) { // a missing dot nobody is heading for yet
              const cand = unmadeList[Math.floor(Math.random() * unmadeList.length)];
              if (!claimed[cand]) { q = cand; claimed[cand] = 1; buildBudget -= 1; }
            }
            if (q < 0 && woundList.length) q = woundList[Math.floor(Math.random() * woundList.length)];
            f[9] = q;
          }
          const qx = f[9] >= 0 ? o.left + sx[f[9]] * k : oX + Math.cos(f[2]) * f[3] * r;
          const qy = f[9] >= 0 ? o.top + sy[f[9]] * k : oY + Math.sin(f[2]) * f[3] * r;
          const nx = -(qy - fy); const ny = qx - fx; const arc = Math.sin(u * Math.PI) * bend;
          x = fx + (qx - fx) * e + nx * arc * 0.35; y = fy + (qy - fy) * e + ny * arc * 0.35;
          alpha = Math.max(base, 0.55) * (f[9] >= 0 ? 1 : Math.min(1, Math.max(0, (Math.hypot(x - oX, y - oY) / r - 0.5) / 0.4))); // sinking dots fade inside
          cool = Math.min(1, u * 1.4);
        }
        left += 1;
        if (alpha < 0.01) continue;
        actx.globalAlpha = Math.min(1, alpha);
        actx.fillStyle = cool ? `rgb(${(196 - 46 * cool) | 0},${(222 - 110 * cool) | 0},${(246 + 9 * cool) | 0})` : INK;
        actx.fillRect(x - DOT / 2, y - DOT / 2, DOT, DOT);
      }
      if (!left) { items.splice(i, 1); glow = Math.min(0.35, glow + 0.02); } // swallowed whole
    }
    actx.globalAlpha = 1;
  }

  function resize() {
    dpr = Math.min(2, devicePixelRatio || 1);
    W = Math.max(1, canvas.clientWidth); H = Math.max(1, canvas.clientHeight); // layout size: transforms must not resize it
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    if (aura) { AW = Math.max(1, aura.clientWidth); AH = Math.max(1, aura.clientHeight); aura.width = Math.round(AW * dpr); aura.height = Math.round(AH * dpr); items.length = 0; shapes.clear(); }
    if (reduced) draw(0);
  }

  function slash(ax, ay, bx, by) {
    const width = Math.max(7, R * 0.07);
    let hits = 0;
    const len = Math.hypot(bx - ax, by - ay) || 1;
    const nx = -(by - ay) / len; const ny = (bx - ax) / len; // normal to the stroke
    for (let i = 0; i < n; i += 1) {
      const { d, side, u } = segmentDistance(sx[i], sy[i], ax, ay, bx, by);
      if (d > width * 2.2 || u <= 0 || u >= 1) continue;
      const depth = 1 - d / (width * 2.2);
      cut[i] = Math.max(cut[i], 0.35 + 0.65 * depth);
      // the edges part: dots move out to either side of the cut, a little along the stroke too
      const open = R * (0.9 + 0.9 * depth) * (0.8 + seed[i] * 0.4);
      vx[i] += nx * side * open + (bx - ax) / len * open * 0.15;
      vy[i] += ny * side * open + (by - ay) / len * open * 0.15;
      hits += 1;
    }
    if (hits) { stress = Math.min(1, stress + 0.25 + hits / n); glow = 1; }
  }

  function move(event) {
    const r = canvas.getBoundingClientRect();
    const x = event.clientX - r.left; const y = event.clientY - r.top;
    const dt = Math.max(0.008, (event.timeStamp - P.at) / 1000);
    if (P.in && dt < 0.2) {
      const speed = Math.hypot(x - P.x, y - P.y) / dt;
      if (speed > SLASH_SPEED && !reduced) slash(P.x, P.y, x, y);
      // remembered velocity, capped so a flick never throws dots across the page
      const cap = (v) => Math.max(-900, Math.min(900, v));
      P.vx += (cap((x - P.x) / dt) - P.vx) * 0.35; P.vy += (cap((y - P.y) / dt) - P.vy) * 0.35;
    }
    P.x = x; P.y = y; P.at = event.timeStamp; P.in = true;
  }
  // A tap is a small prod: nearby dots shy away and the orb flinches a little.
  function prod(event) {
    move(event);
    for (let i = 0; i < n; i += 1) {
      const dx = sx[i] - P.x; const dy = sy[i] - P.y; const d = Math.hypot(dx, dy) || 1;
      const k = Math.exp(-((d / (R * 0.35)) ** 2)) * R * 1.1;
      vx[i] += (dx / d) * k; vy[i] += (dy / d) * k;
    }
    stress = Math.min(1, stress + 0.2); glow = Math.max(glow, 0.5);
  }

  function draw(dt) {
    t += dt;
    stress *= Math.exp(-dt / 3.5);
    glow *= Math.exp(-dt * 1.6);
    busy += (busyGoal - busy) * (1 - Math.exp(-dt * 2)); listen += (listenGoal - listen) * (1 - Math.exp(-dt * 3));
    phase += dt * TAU * (0.2 + stress * 0.35); // calm: a breath every 5 s; hurt: nearly three times faster
    const breath = Math.sin(phase);
    // it flinches (shrinks a little) when hurt, and swells gently with each breath
    grow += (madeCount / n - grow) * (1 - Math.exp(-dt * 2));
    R = Math.min(W, H) * 0.36 * (0.3 + 0.7 * grow) * (1 + (0.045 + stress * 0.02) * breath - stress * 0.05 + listen * 0.04);
    const near = P.in && Math.hypot(P.x - W / 2, P.y - H / 2) < R * 1.3;
    P.heat += ((near ? 1 : 0) - P.heat) * (1 - Math.exp(-dt * (near ? 5 : 2)));
    P.vx *= Math.exp(-dt * 5); P.vy *= Math.exp(-dt * 5);
    // It watches the pointer: turns slowly toward it and leans a little its way (and away, when hurt).
    const k = 1 - Math.exp(-dt * 1.6);
    const lean = P.in ? 1 - stress * 1.8 : 0;
    P.gx += ((P.in ? Math.max(-1, Math.min(1, (P.x - W / 2) / (W * 1.2))) * lean : 0) - P.gx) * k;
    P.gy += ((P.in ? Math.max(-1, Math.min(1, (P.y - H / 2) / (H * 1.2))) * lean : 0) - P.gy) * k;
    cx = W / 2 + P.gx * R * 0.1; cy = H / 2 + P.gy * R * 0.1;
    yaw += dt * (0.12 + P.heat * 0.08 + busy * 0.12) * (1 - stress * 0.7); // it holds still while it heals
    const ya = yaw + P.gx * 0.6; const pa = 0.32 + P.gy * 0.45;
    const cya = Math.cos(ya); const sya = Math.sin(ya); const cpa = Math.cos(pa); const spa = Math.sin(pa);
    const heat = P.heat; const reach = Math.max(10, R * 0.22); // small orbs (the logo) still get a touchable reach
    const heal = dt / (HEAL_SECONDS * (aura ? 2 : 1)); // with an aura, most of the mending comes from what it takes in
    let wounded = 0;
    woundList.length = 0; unmadeList.length = 0;
    if (madeCount < n) buildBudget = Math.min(40, buildBudget + (dt * n) / BUILD_SECONDS);

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    // a soft light inside that swells with each breath and warms while it is hurt
    const inner = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.15);
    const a0 = (0.06 + 0.035 * breath + glow * 0.08) * grow;
    const lr = 120 + 110 * stress; const lg = 170 - 80 * stress; const lb = 255 - 90 * stress;
    inner.addColorStop(0, `rgba(${lr | 0},${lg | 0},${lb | 0},${a0})`); inner.addColorStop(0.6, `rgba(110,120,255,${a0 * 0.3})`); inner.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = inner; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'lighter';
    const base = Math.max(0.9, R / 105);
    // a slow heartbeat of light that runs over the surface; quicker when hurt
    const beat = (Math.sin(t * (1.6 + stress * 3)) + 1) / 2;
    for (let i = 0; i < n; i += 1) {
      const wave = 0.03 * Math.sin(3.1 * hx[i] + 2.3 * hy[i] + t * 1.2) + 0.02 * Math.sin(4.2 * hz[i] - t * 0.9 + seed[i] * 6);
      const s = 1 + wave + 0.015 * breath * seed[i];
      const x1 = hx[i] * cya + hz[i] * sya; const z1 = -hx[i] * sya + hz[i] * cya;
      const y2 = hy[i] * cpa - z1 * spa; const z2 = hy[i] * spa + z1 * cpa;
      const persp = 3.2 / (3.2 - z2);
      const rx = cx + x1 * R * s * persp; const ry = cy - y2 * R * s * persp;
      // A cut dot is barely held at first, so the wound stays open; the hold comes back as it heals.
      const c = cut[i];
      const hold = SPRING * (1 - c) ** 3 + 0.4;
      let ax = -hold * ox[i] - DAMP * vx[i]; let ay = -hold * oy[i] - DAMP * vy[i];
      let touch = 0;
      if (heat > 0.002) { // a slow cursor parts the dots softly and carries them a little with it
        const px = rx + ox[i]; const py = ry + oy[i];
        const dx = px - P.x; const dy = py - P.y; const d = Math.hypot(dx, dy) || 1;
        touch = Math.exp(-((d / reach) ** 2)) * heat;
        if (touch > 0.003) {
          ax += (dx / d) * touch * R * 3.2 + P.vx * touch * 1.2;
          ay += (dy / d) * touch * R * 3.2 + P.vy * touch * 1.2;
        }
      }
      vx[i] += ax * dt; vy[i] += ay * dt; ox[i] += vx[i] * dt; oy[i] += vy[i] * dt;
      if (c > 0) { cut[i] = Math.max(0, c - heal * (0.6 + seed[i] * 0.8)); wounded += cut[i]; } // each dot heals at its own pace
      const X = rx + ox[i]; const Y = ry + oy[i];
      sx[i] = X; sy[i] = Y;
      const depth = (z2 + 1) / 2; // 0 back .. 1 front
      if (!made[i]) { unmadeList.push(i); continue; } // not built yet
      if (cut[i] > 0.08) woundList.push(i);
      const lit = flash[i]; if (lit > 0) flash[i] = Math.max(0, lit - dt * 2);
      // colour: pale ice at rest, a little violet under the cursor, rose along a wound fading back as it heals
      const cool = Math.min(1, touch * 0.6 + heat * 0.15 + busy * 0.35 + listen * 0.2);
      let r = 196; let g = 222; let b = 246;
      if (palette === 'aurora') { // the MORE film's read colours: violet below, ice through the middle, mint on top
        const v = Math.max(0, Math.min(1, (y2 + 0.18 * Math.sin(t * 0.7 + seed[i] * 3) + 1) / 2));
        const [A, B, w] = v < 0.5 ? [VIOLET, ICE, v * 2] : [ICE, MINT, (v - 0.5) * 2];
        r = A[0] + (B[0] - A[0]) * w; g = A[1] + (B[1] - A[1]) * w; b = A[2] + (B[2] - A[2]) * w;
      }
      r += (150 - r) * cool; g += (112 - g) * cool; b += (255 - b) * cool;
      // while the app works, a slow band of light sweeps round the orb instead of the surface shaking
      const off = ((Math.atan2(hz[i], hx[i]) - t * 0.9) % TAU + TAU) % TAU - Math.PI; // -π..π from the band's centre
      const sweep = busy > 0.01 ? busy * Math.exp(-(off * off) / 0.25) : 0;
      r += (238 - r) * sweep; g += (240 - g) * sweep; b += (255 - b) * sweep;
      const wound = Math.min(1, c * 1.3);
      r += (255 - r) * wound; g += (92 - g) * wound; b += (128 - b) * wound;
      const alpha = Math.min(1, (0.16 + 0.84 * depth) * (0.8 + 0.12 * breath + 0.08 * beat) * (1 - c * 0.35) + wound * 0.25 + sweep * 0.35 + lit * 0.7);
      ctx.fillStyle = `rgba(${r | 0},${g | 0},${b | 0},${alpha})`;
      const size = base * (0.55 + 0.85 * depth) * (1 + wound * 0.35 + sweep * 0.3 + lit * 1.2);
      ctx.beginPath(); ctx.arc(X, Y, size, 0, TAU); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
    hurt = Math.max(stress, Math.min(1, (wounded / n) * 5)); // how much is cut open, or how shaken it is
    if (aura) drawAura(dt);
  }

  function loop(now) {
    raf = 0;
    if (!canvas.isConnected) { api.destroy(); return; } // its answer or panel was removed from the page
    const dt = last ? Math.min(0.033, (now - last) / 1000) : 0.016;
    last = now;
    draw(dt);
    if (visible && !document.hidden) raf = requestAnimationFrame(loop);
  }
  const wake = () => { if (!raf && visible && !document.hidden && !reduced) { last = 0; raf = requestAnimationFrame(loop); } };

  const leave = () => { P.in = false; };
  const sized = new ResizeObserver(resize);
  const seen = new IntersectionObserver(([e]) => { visible = e.isIntersecting; wake(); });
  resize();
  sized.observe(canvas);
  if (aura) sized.observe(aura);
  if (!reduced) {
    addEventListener('pointermove', move, { passive: true });
    document.addEventListener('pointerleave', leave);
    canvas.addEventListener('pointerdown', prod);
    seen.observe(canvas);
    document.addEventListener('visibilitychange', wake);
    wake();
  }
  let state = 'idle';
  const api = {
    get state() { return state; },
    /** App steps change its mood: busy steps quicken it, listening draws it in, done glows, failed hurts. */
    setState(next) {
      if (next === state) return;
      state = next;
      busyGoal = ['idle', 'brand', 'listening', 'done', 'failed'].includes(next) ? 0 : 1;
      listenGoal = next === 'listening' ? 1 : 0;
      if (next === 'done') glow = Math.max(glow, 0.6);
      if (next === 'failed') { stress = Math.min(1, stress + 0.6); glow = 1; }
      if (reduced) draw(0);
    },
    destroy() {
      cancelAnimationFrame(raf); raf = 0; visible = false;
      removeEventListener('pointermove', move);
      document.removeEventListener('pointerleave', leave);
      canvas.removeEventListener('pointerdown', prod);
      document.removeEventListener('visibilitychange', wake);
      sized.disconnect(); seen.disconnect();
    },
  };
  api.setState(first);
  return api;
}
