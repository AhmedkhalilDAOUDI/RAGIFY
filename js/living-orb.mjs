/* The landing orb: a soft body of dots on a breathing sphere. Each dot is tied to its place by a spring, so the
   cursor can pull, stir and drag the surface, and it settles back with a wobble. Over the orb the mouse pointer is
   redrawn in dots that come out of the sphere. */
import { arrowPoints } from './orb.mjs';

const TAU = Math.PI * 2;
const SPRING = 52; // how hard a dot is pulled back to its place
const DAMP = 6.5; // low enough that the surface wobbles before it settles
const POINTER_SCALE = 2.2; // the dotted pointer, relative to a normal arrow cursor

export function createLivingOrb(canvas, { dots = 900 } = {}) {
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
  const ARROW = arrowPoints(46).map(([x, y]) => [x * POINTER_SCALE, y * POINTER_SCALE]);
  const arrow = ARROW.map(() => ({ x: 0, y: 0, vx: 0, vy: 0, from: 0 }));
  const P = { x: -1e4, y: -1e4, in: false, mouse: true, vx: 0, vy: 0, at: 0, heat: 0, gx: 0, gy: 0 };
  let W = 1; let H = 1; let dpr = 1; let t = 0; let yaw = 0; let last = 0; let raf = 0; let visible = true; let glow = 0;
  let R = 1; let cx = 0; let cy = 0;

  function resize() {
    dpr = Math.min(2, devicePixelRatio || 1);
    W = Math.max(1, canvas.clientWidth); H = Math.max(1, canvas.clientHeight); // layout size: transforms must not resize it
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    if (reduced) draw(0);
  }

  function move(event) {
    const r = canvas.getBoundingClientRect();
    const x = event.clientX - r.left; const y = event.clientY - r.top;
    const dt = Math.max(0.008, (event.timeStamp - P.at) / 1000);
    if (P.in && dt < 0.2) { P.vx += ((x - P.x) / dt - P.vx) * 0.5; P.vy += ((y - P.y) / dt - P.vy) * 0.5; }
    P.x = x; P.y = y; P.at = event.timeStamp; P.in = true; P.mouse = event.pointerType === 'mouse';
  }
  // A click or tap knocks the dots away from that spot; the springs make the whole orb ring like jelly.
  function knock(event) {
    move(event);
    glow = 1;
    for (let i = 0; i < n; i += 1) {
      const dx = sx[i] - P.x; const dy = sy[i] - P.y; const d = Math.hypot(dx, dy) || 1;
      const k = Math.exp(-((d / (R * 0.7)) ** 2)) * R * 3;
      vx[i] += (dx / d) * k; vy[i] += (dy / d) * k;
    }
  }

  function draw(dt) {
    t += dt;
    const breath = Math.sin((t * TAU) / 5); // one breath every five seconds
    R = Math.min(W, H) * 0.36 * (1 + 0.05 * breath);
    const near = P.in && Math.hypot(P.x - W / 2, P.y - H / 2) < R * 1.35;
    P.heat += ((near ? 1 : 0) - P.heat) * (1 - Math.exp(-dt * (near ? 10 : 2.5)));
    P.vx *= Math.exp(-dt * 6); P.vy *= Math.exp(-dt * 6);
    // The orb turns to look at the pointer and drifts a little toward it.
    const k = 1 - Math.exp(-dt * 3);
    P.gx += ((P.in ? Math.max(-1, Math.min(1, (P.x - W / 2) / (W * 1.2))) : 0) - P.gx) * k;
    P.gy += ((P.in ? Math.max(-1, Math.min(1, (P.y - H / 2) / (H * 1.2))) : 0) - P.gy) * k;
    cx = W / 2 + P.gx * R * 0.12; cy = H / 2 + P.gy * R * 0.12;
    yaw += dt * (0.16 + P.heat * 0.45);
    const ya = yaw + P.gx * 0.8; const pa = 0.32 + P.gy * 0.6;
    const cya = Math.cos(ya); const sya = Math.sin(ya); const cpa = Math.cos(pa); const spa = Math.sin(pa);
    const heat = P.heat; const well = R * 0.2;
    glow *= Math.exp(-dt * 2.5);

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    // a soft light inside the orb that swells with each breath
    const inner = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.15);
    const a0 = 0.07 + 0.04 * breath + heat * 0.05 + glow * 0.12;
    inner.addColorStop(0, `rgba(120,170,255,${a0})`); inner.addColorStop(0.55, `rgba(110,120,255,${a0 * 0.35})`); inner.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = inner; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'lighter';
    const base = Math.max(0.9, R / 105);
    for (let i = 0; i < n; i += 1) {
      // slow waves travel over the surface, so it never sits perfectly still
      const wave = 0.035 * Math.sin(3.1 * hx[i] + 2.3 * hy[i] + t * 1.6) + 0.025 * Math.sin(4.2 * hz[i] - t * 1.25 + seed[i] * 6);
      const s = 1 + wave + 0.015 * breath * seed[i];
      const x1 = hx[i] * cya + hz[i] * sya; const z1 = -hx[i] * sya + hz[i] * cya;
      const y2 = hy[i] * cpa - z1 * spa; const z2 = hy[i] * spa + z1 * cpa;
      const persp = 3.2 / (3.2 - z2);
      const rx = cx + x1 * R * s * persp; const ry = cy - y2 * R * s * persp;
      let ax = -SPRING * ox[i] - DAMP * vx[i]; let ay = -SPRING * oy[i] - DAMP * vy[i];
      let pull = 0;
      if (heat > 0.002) { // gravity: a small well under the pointer pulls dots in, whirls them, and drags them along
        const px = rx + ox[i]; const py = ry + oy[i];
        const dx = P.x - px; const dy = P.y - py; const d = Math.hypot(dx, dy) || 1;
        pull = Math.exp(-((d / well) ** 2)) * heat;
        if (pull > 0.002) {
          const g = pull * R * 40 * Math.min(1, d / 10);
          ax += (dx / d) * g - (dy / d) * pull * R * 14; ay += (dy / d) * g + (dx / d) * pull * R * 14;
          ax += P.vx * pull * 7; ay += P.vy * pull * 7;
        }
      }
      vx[i] += ax * dt; vy[i] += ay * dt; ox[i] += vx[i] * dt; oy[i] += vy[i] * dt;
      const X = rx + ox[i]; const Y = ry + oy[i];
      sx[i] = X; sy[i] = Y;
      const depth = (z2 + 1) / 2; // 0 back .. 1 front
      const energy = Math.min(1, Math.hypot(vx[i], vy[i]) / (R * 2.2));
      const warm = Math.max(energy, pull);
      const cool = heat * 0.4;
      let r = 196 + (150 - 196) * cool; let g = 222 + (112 - 222) * cool; let b = 246 + (255 - 246) * cool;
      r += (255 - r) * warm; g += (96 - g) * warm; b += (140 - b) * warm;
      const alpha = Math.min(1, (0.16 + 0.84 * depth) * (0.82 + 0.18 * breath) + warm * 0.3);
      ctx.fillStyle = `rgba(${r | 0},${g | 0},${b | 0},${alpha})`;
      const size = base * (0.55 + 0.85 * depth) * (1 + warm * 0.7);
      ctx.beginPath(); ctx.arc(X, Y, size, 0, TAU); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
    drawPointer(dt, near);
  }

  // The dotted pointer: its dots spring out of the sphere to the arrow's outline, trailing the mouse slightly.
  function drawPointer(dt, near) {
    const on = P.mouse ? P.heat : 0;
    canvas.style.cursor = near && P.mouse ? 'none' : '';
    if (on < 0.01) { for (const a of arrow) a.from = 0; return; }
    const base = Math.max(1.1, R / 110);
    arrow.forEach((a, j) => {
      if (!a.from) { const i = (j * 37) % n; a.x = sx[i]; a.y = sy[i]; a.vx = 0; a.vy = 0; a.from = 1; }
      const tx = P.x + ARROW[j][0]; const ty = P.y + ARROW[j][1];
      const stiff = 380 + j * 4; // the tip leads, the tail lags a touch
      a.vx += ((tx - a.x) * stiff - a.vx * 30) * dt; a.vy += ((ty - a.y) * stiff - a.vy * 30) * dt;
      a.x += a.vx * dt; a.y += a.vy * dt;
      ctx.fillStyle = `rgba(242,246,250,${0.3 + 0.7 * on})`;
      ctx.beginPath(); ctx.arc(a.x, a.y, base, 0, TAU); ctx.fill();
    });
  }

  function loop(now) {
    raf = 0;
    const dt = last ? Math.min(0.033, (now - last) / 1000) : 0.016;
    last = now;
    draw(dt);
    if (visible && !document.hidden) raf = requestAnimationFrame(loop);
  }
  const wake = () => { if (!raf && visible && !document.hidden && !reduced) { last = 0; raf = requestAnimationFrame(loop); } };

  resize();
  new ResizeObserver(resize).observe(canvas);
  if (!reduced) {
    addEventListener('pointermove', move, { passive: true });
    document.addEventListener('pointerleave', () => { P.in = false; });
    canvas.addEventListener('pointerdown', knock);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; wake(); }).observe(canvas);
    document.addEventListener('visibilitychange', wake);
    wake();
  }
  return {
    /** The landing page names each answering step; the orb answers the last one with a soft pulse of light. */
    setState(state) { if (state === 'done') glow = 1; },
    destroy() { cancelAnimationFrame(raf); visible = false; },
  };
}
