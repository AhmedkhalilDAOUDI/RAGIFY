// Particle orbs: a sphere of dots whose motion shows which pipeline step is running.
// One requestAnimationFrame loop drives every orb on the page; orbs off screen or in a hidden tab do no work.

export const STATES = ['idle', 'brand', 'reading', 'splitting', 'embedding', 'indexing', 'linking', 'listening', 'searching',
  'ranking', 'composing', 'verifying', 'done', 'failed'];

// Dot colour per state (RGB). Colour is part of the meaning, so each step keeps its own.
// Silver palette: states read by motion; only answers (ice blue) and failures (soft red) carry colour.
export const TINT = {
  idle: [196, 202, 212], brand: [226, 230, 238], reading: [214, 218, 226], splitting: [218, 222, 230], embedding: [214, 218, 226], indexing: [220, 226, 234], linking: [222, 226, 234],
  listening: [236, 240, 246], searching: [226, 232, 240], ranking: [226, 230, 238], composing: [236, 240, 246],
  verifying: [200, 222, 236], done: [127, 214, 255], failed: [232, 150, 140],
};

const GOLDEN = Math.PI * (3 - Math.sqrt(5));

/** Evenly spread unit vectors (Fibonacci sphere) plus a stable per-dot random value. */
export function sphere(n) {
  const dots = [];
  for (let i = 0; i < n; i += 1) {
    const y = 1 - (2 * (i + 0.5)) / n;
    const r = Math.sqrt(1 - y * y);
    const a = i * GOLDEN;
    const seed = ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1;
    dots.push({ x: Math.cos(a) * r, y, z: Math.sin(a) * r, lon: a, seed });
  }
  return dots;
}

const wrap = v => ((((v + 1) % 2) + 2) % 2) - 1;

/**
 * Where dot `d` wants to be at time `t` (seconds) in `state`: [x, y, z, brightness], unit-sphere scale.
 * Pure, so it can be tested and reused for a still frame.
 */
export function target(state, d, i, t) {
  const spin = t * 0.35;
  switch (state) {
    case 'reading': { // dots stream down through the sphere: text flowing in
      const y = wrap(d.y - t * 0.45);
      const r = Math.sqrt(Math.max(0, 1 - y * y));
      const a = d.lon + spin;
      return [Math.cos(a) * r, y, Math.sin(a) * r, 0.55 + 0.45 * (1 - Math.abs(y))];
    }
    case 'embedding': { // the sphere loosens into a cloud: passages placed in a space by meaning
      const k = 0.75 + d.seed * 0.7 + 0.08 * Math.sin(t * 1.3 + d.seed * 9);
      const a = d.lon + spin * 0.6;
      const r = Math.sqrt(1 - d.y * d.y);
      return [Math.cos(a) * r * k, d.y * k, Math.sin(a) * r * k, 0.45 + 0.55 * d.seed];
    }
    case 'linking': { // dots gather into a few clusters joined by lines: entities and their relations
      const c = i % 10;
      const cy = 1 - (2 * (c + 0.5)) / 10;
      const cr = Math.sqrt(1 - cy * cy);
      const ca = c * 2.4 + spin * 0.5;
      const spread = 0.36 + 0.06 * Math.sin(t * 1.4 + c);
      const x = Math.cos(ca) * cr + d.x * spread;
      const y = cy + d.y * spread;
      const z = Math.sin(ca) * cr + d.z * spread;
      const k = 0.92 / Math.max(0.6, Math.hypot(x, y, z));
      return [x * k, y * k, z * k, 0.6 + 0.4 * d.seed];
    }
    case 'splitting': { // the sphere separates into slices that drift apart: a file cut into passages
      const slice = Math.min(4, Math.floor((d.y + 1) * 2.5)); // 0..4
      const gap = 0.2 + 0.07 * Math.sin(t * 1.5);
      const y = d.y * 0.62 + (slice - 2) * gap;
      const r = Math.sqrt(Math.max(0, 1 - d.y * d.y)) * 0.92;
      const a = d.lon + t * (slice % 2 ? 0.5 : -0.5);
      return [Math.cos(a) * r, y, Math.sin(a) * r, 0.55 + 0.45 * (1 - Math.abs(d.y))];
    }
    case 'indexing': { // dots snap onto a tidy latitude/longitude grid: everything filed in its place
      const lat = Math.round(d.y * 4) / 4;
      const lon = Math.round(d.lon / (Math.PI / 6)) * (Math.PI / 6) + spin * 0.35;
      const y = Math.max(-0.95, Math.min(0.95, lat));
      const r = Math.sqrt(1 - y * y);
      const blink = 0.5 + 0.5 * Math.max(0, Math.sin(t * 3 - i * 0.37));
      return [Math.cos(lon) * r, y, Math.sin(lon) * r, 0.4 + 0.6 * blink];
    }
    case 'listening': { // a ripple runs round the equator, as if waiting for words
      const a = d.lon + spin * 0.4;
      const wave = Math.exp(-(d.y * d.y) * 6) * 0.26 * Math.sin(a * 3 - t * 4);
      const r = Math.sqrt(1 - d.y * d.y) * (1 + wave);
      return [Math.cos(a) * r, d.y * 0.72 * (1 + wave * 0.4), Math.sin(a) * r, Math.min(1, 0.6 + Math.abs(wave) * 2.8)];
    }
    case 'searching': { // a bright band sweeps the sphere; dots in it lift outwards
      const a = d.lon + t * 1.1;
      const band = Math.sin(t * 1.6);
      const hit = Math.exp(-((d.y - band) ** 2) * 18);
      const r = Math.sqrt(1 - d.y * d.y) * (1 + hit * 0.16);
      return [Math.cos(a) * r, d.y * (1 + hit * 0.05), Math.sin(a) * r, 0.35 + hit * 0.65];
    }
    case 'ranking': { // dots settle into a few rings that turn against each other: candidates put in order
      const ring = Math.round((d.y + 1) * 2) / 2 - 1; // -1, -0.5, 0, 0.5, 1
      const y = Math.max(-0.92, Math.min(0.92, ring));
      const r = Math.sqrt(1 - y * y);
      const dir = Math.round((ring + 1) * 2) % 2 ? 1 : -1;
      const a = d.lon + t * 0.8 * dir;
      return [Math.cos(a) * r, y, Math.sin(a) * r, 0.5 + 0.5 * (1 - Math.abs(ring))];
    }
    case 'composing': { // tilted orbits, like lines being written
      const tilt = (i % 3 - 1) * 0.6;
      const a = d.lon + t * (0.9 + (i % 3) * 0.25);
      const r = Math.sqrt(1 - d.y * d.y);
      const x = Math.cos(a) * r;
      const z = Math.sin(a) * r;
      const y = d.y * Math.cos(tilt) - z * Math.sin(tilt);
      const pulse = 1 + 0.05 * Math.sin(t * 3 + d.y * 4);
      return [x * pulse, y * pulse, (d.y * Math.sin(tilt) + z * Math.cos(tilt)) * pulse, 0.55 + 0.45 * ((Math.sin(a - t * 2) + 1) / 2)];
    }
    case 'verifying': { // a bright meridian sweeps round the still sphere: each sentence checked against a source
      const r = Math.sqrt(1 - d.y * d.y);
      const off = Math.atan2(Math.sin(d.lon - t * 1.6), Math.cos(d.lon - t * 1.6));
      const hit = Math.exp(-off * off * 14);
      const k = 1 + hit * 0.08;
      return [Math.cos(d.lon) * r * k, d.y * k, Math.sin(d.lon) * r * k, 0.25 + hit * 0.75];
    }
    case 'done': { // still and bright, breathing slowly
      const a = d.lon + spin * 0.25;
      const k = 1 + 0.02 * Math.sin(t * 1.2);
      const r = Math.sqrt(1 - d.y * d.y);
      return [Math.cos(a) * r * k, d.y * k, Math.sin(a) * r * k, 0.85];
    }
    case 'failed': { // dots sag and dim
      const a = d.lon + spin * 0.1;
      const r = Math.sqrt(1 - d.y * d.y);
      const sag = 0.18 * (1 - d.y) * 0.5;
      return [Math.cos(a) * r * 0.96, d.y * 0.9 - sag, Math.sin(a) * r * 0.96, 0.35 + 0.2 * d.seed];
    }
    case 'brand': { // the logo: a quick turn with a light band rolling over it
      const a = d.lon + t * 1.3;
      const r = Math.sqrt(1 - d.y * d.y);
      const band = Math.exp(-((d.y - Math.sin(t * 1.1)) ** 2) * 6);
      const k = 1 + 0.06 * band;
      return [Math.cos(a) * r * k, d.y * k, Math.sin(a) * r * k, 0.45 + 0.55 * band];
    }
    default: { // idle
      const a = d.lon + spin * 0.45;
      const k = 1 + 0.03 * Math.sin(t * 0.9);
      const r = Math.sqrt(1 - d.y * d.y);
      const twinkle = 0.5 + 0.5 * Math.sin(t * (0.6 + d.seed) + d.seed * 20);
      return [Math.cos(a) * r * k, d.y * k, Math.sin(a) * r * k, 0.4 + 0.35 * twinkle];
    }
  }
}

const reduced = () => typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
const live = new Set();
let frame = 0;
let started = 0;

function loop(now) {
  frame = 0;
  const t = (now - started) / 1000;
  for (const orb of live) if (orb.visible) orb.draw(t);
  if (live.size && !document.hidden) frame = requestAnimationFrame(loop);
}
function wake() {
  if (!frame && live.size && !document.hidden && !reduced()) {
    if (!started) started = performance.now();
    frame = requestAnimationFrame(loop);
  }
}
if (typeof document !== 'undefined') document.addEventListener('visibilitychange', wake);

/**
 * Turn a <canvas> into an orb. Size follows the canvas's CSS box.
 * options: { state, dots, dotSize, links } ; returns { setState, state, destroy }.
 */
/** Points along the outline of an arrow pointer, tip at (0, 0), in CSS pixels. */
export function arrowPoints(n) {
  const poly = [[0, 0], [0, 17], [4.2, 13.2], [7, 19.5], [9.8, 18.3], [7.1, 12.1], [12.4, 12.1]];
  const edges = poly.map((a, k) => [a, poly[(k + 1) % poly.length]]);
  const total = edges.reduce((sum, [a, b]) => sum + Math.hypot(b[0] - a[0], b[1] - a[1]), 0);
  const out = [];
  for (let j = 0; j < n; j += 1) {
    let at = (j / n) * total;
    for (const [a, b] of edges) {
      const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
      if (at <= len) { out.push([a[0] + ((b[0] - a[0]) * at) / len, a[1] + ((b[1] - a[1]) * at) / len]); break; }
      at -= len;
    }
  }
  return out;
}

export function createOrb(canvas, options = {}) {
  const ctx = canvas.getContext('2d');
  let state = STATES.includes(options.state) ? options.state : 'idle';
  const box = canvas.getBoundingClientRect();
  const count = options.dots ?? (box.width ? Math.round(Math.min(420, Math.max(60, box.width * 1.1))) : 240);
  const dots = sphere(count);
  const shown = dots.map(d => [d.x, d.y, d.z, 0.6]);
  let tint = [...TINT[state]];
  let width = 0;
  let height = 0;
  let scale = 1;
  let ripple = -1;
  let lastT = 0;
  /* options.interactive: the orb breathes, turns to look at the pointer anywhere on the page and leans toward it,
     gets agitated by fast movements, dents and swirls in a small spot under the pointer, and sends out a
     shock ring when clicked or tapped. */
  const touch = { x: 0, y: 0, in: false, mouse: true, heat: 0, spin: 0, gx: 0, gy: 0, energy: 0, pulse: -9 };
  // Over the orb a mouse pointer is redrawn in dots taken from the sphere (the real cursor is hidden there).
  const SPRITE = arrowPoints(30);
  if (options.interactive) {
    const at = event => {
      const r = canvas.getBoundingClientRect();
      const x = event.clientX - r.left; const y = event.clientY - r.top;
      if (touch.in) touch.energy = Math.min(1.5, touch.energy + Math.hypot(x - touch.x, y - touch.y) / 260);
      touch.x = x; touch.y = y; touch.in = true; touch.mouse = event.pointerType === 'mouse';
    };
    addEventListener('pointermove', at, { passive: true });
    document.addEventListener('pointerleave', () => { touch.in = false; });
    canvas.addEventListener('pointerdown', event => { at(event); touch.pulse = lastT; touch.energy = 1.5; });
  }

  function resize() {
    // Layout size, not getBoundingClientRect: a transform (the fly-through zoom) must not resize the drawing.
    scale = Math.min(2, window.devicePixelRatio || 1);
    width = Math.max(1, canvas.clientWidth);
    height = Math.max(1, canvas.clientHeight);
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    if (reduced()) orb.draw(lastT, true);
  }

  const orb = {
    visible: true,
    draw(t, still = false) {
      const dt = Math.min(0.05, Math.max(0, t - lastT));
      lastT = t;
      const ease = still ? 1 : 0.085;
      ctx.setTransform(scale, 0, 0, scale, 0, 0);
      ctx.clearRect(0, 0, width, height);
      const live = options.interactive && !still;
      // gaze: where the pointer is, relative to the orb, eased; the orb turns and drifts toward it
      const aim = (v, span) => Math.max(-1, Math.min(1, v / span));
      const k = 1 - Math.exp(-dt * 3);
      touch.gx += ((touch.in && live ? aim(touch.x - width / 2, width * 1.4) : 0) - touch.gx) * k;
      touch.gy += ((touch.in && live ? aim(touch.y - height / 2, height * 1.4) : 0) - touch.gy) * k;
      touch.energy *= Math.exp(-dt * 1.8);
      const radius = Math.min(width, height) * 0.38 * (live ? 1 + 0.025 * Math.sin(t * 1.3) + touch.energy * 0.03 : 1);
      const cx = width / 2 + touch.gx * radius * 0.1;
      const cy = height / 2 + touch.gy * radius * 0.1;
      const yaw = touch.gx * 0.7; const pitch = touch.gy * 0.5;
      const cyaw = Math.cos(yaw); const syaw = Math.sin(yaw); const cpit = Math.cos(pitch); const spit = Math.sin(pitch);
      const base = options.dotSize ?? Math.min(1.9, Math.max(0.8, radius / 52));
      const tiltX = 0.35;
      const cos = Math.cos(tiltX);
      const sin = Math.sin(tiltX);
      const projected = [];
      // small orbs (the logo) get a reach of at least 24px, so they are easy to touch
      const near = live && touch.in && Math.hypot(touch.x - cx, touch.y - cy) < Math.max(radius * 1.15, 24);
      const shape = near && STATES.includes(options.hoverState) ? options.hoverState : state;
      const goal = TINT[shape];
      for (let c = 0; c < 3; c += 1) tint[c] += (goal[c] - tint[c]) * (still ? 1 : 0.06);
      touch.heat += ((near ? 1 : 0) - touch.heat) * (still ? 1 : 1 - Math.exp(-dt * (near ? 9 : 2.5)));
      touch.spin += dt * (touch.heat * 1.6 + touch.energy * 2.2);
      const heat = options.interactive ? touch.heat : 0;
      const age = t - touch.pulse; const ring = age < 1.3 ? age * radius * 1.5 : -1;
      const sprite = touch.mouse && radius >= 40 ? heat : 0; // too small an orb has no room to draw a pointer
      if (options.interactive) canvas.style.cursor = near && touch.mouse ? 'none' : '';
      for (let i = 0; i < dots.length; i += 1) {
        const [x, y, z, b] = target(shape, dots[i], i, t + touch.spin);
        const p = shown[i];
        p[0] += (x - p[0]) * ease; p[1] += (y - p[1]) * ease; p[2] += (z - p[2]) * ease; p[3] += (b - p[3]) * ease;
        let qx = p[0]; let qy = p[1]; let qz = p[2];
        if (yaw || pitch) { // turn toward the pointer
          const x1 = qx * cyaw + qz * syaw; const z1 = -qx * syaw + qz * cyaw;
          const y1 = qy * cpit - z1 * spit; qz = qy * spit + z1 * cpit; qx = x1; qy = y1;
        }
        const yy = qy * cos - qz * sin;
        const zz = qy * sin + qz * cos;
        const depth = (zz + 1.4) / 2.4; // 0 back .. 1 front
        let px = cx + qx * radius; let py = cy + yy * radius; let warm = 0;
        if (live) {
          const jit = touch.energy * 2.4; // fast pointer movements shake every dot
          px += Math.sin(t * 19 + i) * jit; py += Math.cos(t * 23 + i * 1.3) * jit;
        }
        if (heat > 0.002) { // gravity: a small well under the pointer pulls nearby dots in and whirls them
          const dx = px - touch.x; const dy = py - touch.y; const d = Math.hypot(dx, dy) || 1;
          const fall = Math.exp(-((d / (radius * 0.16)) ** 2));
          const pull = heat * fall * d * 0.55; const swirl = heat * fall * radius * 0.05;
          px += -(dx / d) * pull - (dy / d) * swirl;
          py += -(dy / d) * pull + (dx / d) * swirl;
          warm = Math.min(1, fall * 1.4) * heat;
        }
        if (sprite > 0.002 && i < SPRITE.length) { // this dot leaves the sphere to draw the pointer
          px += (touch.x + SPRITE[i][0] - px) * sprite; py += (touch.y + SPRITE[i][1] - py) * sprite;
          projected.push([px, py, 1 + sprite, 1, 0, sprite]);
          continue;
        }
        if (ring >= 0) { // the shock ring after a click
          const dx = px - cx; const dy = py - cy; const d = Math.hypot(dx, dy) || 1;
          const bump = Math.exp(-(((d - ring) / (radius * 0.14)) ** 2)) * (1 - age / 1.3);
          px += (dx / d) * bump * radius * 0.16; py += (dy / d) * bump * radius * 0.16;
          warm = Math.max(warm, bump);
        }
        projected.push([px, py, depth, p[3], warm]);
      }
      const [r, g, bl] = tint.map(Math.round);
      if (shape === 'linking' || options.links) {
        ctx.lineWidth = 0.6;
        for (let i = 0; i < projected.length; i += 3) {
          const a = projected[i];
          if (a[2] < 0.55) continue;
          for (let j = i + 1; j < Math.min(projected.length, i + 40); j += 1) {
            const b = projected[j];
            const dist = Math.hypot(a[0] - b[0], a[1] - b[1]);
            if (dist < radius * 0.22 && b[2] > 0.55) {
              ctx.strokeStyle = `rgba(${r},${g},${bl},${0.22 * (1 - dist / (radius * 0.22))})`;
              ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
            }
          }
        }
      }
      projected.sort((a, b) => a[2] - b[2]);
      // Under the pointer the colour drifts to violet, and to rose where the dots are pushed hardest.
      const cool = heat * 0.35;
      for (const [x, y, depth0, bright, warm = 0, cursor = 0] of projected) {
        const depth = Math.min(1, depth0);
        if (cursor) { // the pointer's dots: small and near white
          ctx.fillStyle = `rgba(242,244,247,${0.35 + 0.65 * cursor})`;
          ctx.beginPath(); ctx.arc(x, y, base * 0.85, 0, Math.PI * 2); ctx.fill();
          continue;
        }
        const alpha = Math.min(1, (0.12 + depth * 0.88) * bright + warm * 0.4);
        if (heat > 0.002 || warm > 0.002) {
          const c0 = r + (150 - r) * cool; const c1 = g + (112 - g) * cool; const c2 = bl + (255 - bl) * cool;
          ctx.fillStyle = `rgba(${Math.round(c0 + (255 - c0) * warm)},${Math.round(c1 + (96 - c1) * warm)},${Math.round(c2 + (140 - c2) * warm)},${alpha})`;
        } else ctx.fillStyle = `rgba(${r},${g},${bl},${alpha})`;
        const s = base * (0.55 + depth * 0.9) * (1 + warm * 0.9);
        ctx.beginPath(); ctx.arc(x, y, s, 0, Math.PI * 2); ctx.fill();
      }
      if (ripple >= 0) { // one expanding shell when a step finishes
        const age = t - ripple;
        if (age > 1.2 || still) ripple = -1;
        else {
          ctx.strokeStyle = `rgba(${r},${g},${bl},${0.35 * (1 - age / 1.2)})`;
          ctx.lineWidth = 1;
          ctx.beginPath(); ctx.arc(cx, cy, radius * (1 + age * 0.5), 0, Math.PI * 2); ctx.stroke();
        }
      }
    },
    setState(next) {
      if (!STATES.includes(next) || next === state) return;
      state = next;
      canvas.dataset.state = next;
      if (next === 'done') ripple = lastT;
      if (reduced()) orb.draw(lastT, true);
    },
    get state() { return state; },
    destroy() { live.delete(orb); observer?.disconnect(); sizer?.disconnect(); },
  };

  canvas.dataset.state = state;
  const sizer = typeof ResizeObserver === 'function' ? new ResizeObserver(resize) : null;
  sizer?.observe(canvas);
  const observer = typeof IntersectionObserver === 'function'
    ? new IntersectionObserver(entries => { orb.visible = entries.some(e => e.isIntersecting); if (orb.visible) wake(); })
    : null;
  observer?.observe(canvas);
  resize();
  orb.draw(0, true);
  live.add(orb);
  wake();
  return orb;
}

/** Mount an orb on every <canvas data-orb="state"> inside root; returns the created orbs. */
export function mountOrbs(root = document) {
  return [...root.querySelectorAll('canvas[data-orb]')].map(canvas => {
    canvas.orb ??= createOrb(canvas, { state: canvas.dataset.orb, dots: Number(canvas.dataset.dots) || undefined,
      interactive: 'interactive' in canvas.dataset, hoverState: canvas.dataset.hoverState });
    return canvas.orb;
  });
}
