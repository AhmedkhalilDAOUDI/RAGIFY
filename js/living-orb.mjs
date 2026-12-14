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

export function createLivingOrb(canvas, { dots = 900, state: first = 'idle' } = {}) {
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
  const P = { x: -1e4, y: -1e4, in: false, vx: 0, vy: 0, at: 0, heat: 0, gx: 0, gy: 0 };
  let W = 1; let H = 1; let dpr = 1; let t = 0; let yaw = 0; let last = 0; let raf = 0; let visible = true;
  let R = 1; let cx = 0; let cy = 0;
  let stress = 0; // rises when hurt, eases off over a few seconds: faster breathing, a flinch, a redder glow
  let phase = 0; // breathing phase, advanced at a rate that depends on stress
  let glow = 0;
  // What the app is doing, for the workspace: busy steps make it turn and ripple faster, listening draws it in.
  let busy = 0; let busyGoal = 0; let listen = 0; let listenGoal = 0;

  function resize() {
    dpr = Math.min(2, devicePixelRatio || 1);
    W = Math.max(1, canvas.clientWidth); H = Math.max(1, canvas.clientHeight); // layout size: transforms must not resize it
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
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
    R = Math.min(W, H) * 0.36 * (1 + (0.045 + stress * 0.02) * breath - stress * 0.05 + listen * 0.04);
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
    const heal = dt / HEAL_SECONDS;

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    // a soft light inside that swells with each breath and warms while it is hurt
    const inner = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.15);
    const a0 = 0.06 + 0.035 * breath + glow * 0.08;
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
      if (c > 0) cut[i] = Math.max(0, c - heal * (0.6 + seed[i] * 0.8)); // each dot heals at its own pace
      const X = rx + ox[i]; const Y = ry + oy[i];
      sx[i] = X; sy[i] = Y;
      const depth = (z2 + 1) / 2; // 0 back .. 1 front
      // colour: pale ice at rest, a little violet under the cursor, rose along a wound fading back as it heals
      const cool = Math.min(1, touch * 0.6 + heat * 0.15 + busy * 0.35 + listen * 0.2);
      let r = 196 + (150 - 196) * cool; let g = 222 + (112 - 222) * cool; let b = 246 + (255 - 246) * cool;
      // while the app works, a slow band of light sweeps round the orb instead of the surface shaking
      const off = ((Math.atan2(hz[i], hx[i]) - t * 0.9) % TAU + TAU) % TAU - Math.PI; // -π..π from the band's centre
      const sweep = busy > 0.01 ? busy * Math.exp(-(off * off) / 0.25) : 0;
      r += (238 - r) * sweep; g += (240 - g) * sweep; b += (255 - b) * sweep;
      const wound = Math.min(1, c * 1.3);
      r += (255 - r) * wound; g += (92 - g) * wound; b += (128 - b) * wound;
      const alpha = Math.min(1, (0.16 + 0.84 * depth) * (0.8 + 0.12 * breath + 0.08 * beat) * (1 - c * 0.35) + wound * 0.25 + sweep * 0.35);
      ctx.fillStyle = `rgba(${r | 0},${g | 0},${b | 0},${alpha})`;
      const size = base * (0.55 + 0.85 * depth) * (1 + wound * 0.35 + sweep * 0.3);
      ctx.beginPath(); ctx.arc(X, Y, size, 0, TAU); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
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
