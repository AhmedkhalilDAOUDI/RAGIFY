// Canvas and SVG effects: liquid view switch, assistant bot avatar, wave page transition, pixel loader.
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- Goo: the selected tab's pill is liquid ---------- */
function gooFilter() {
  if (document.getElementById('fx-goo')) return;
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('aria-hidden', 'true');
  svg.style.cssText = 'position:absolute;width:0;height:0';
  svg.innerHTML = '<filter id="fx-goo"><feGaussianBlur in="SourceGraphic" stdDeviation="4" result="b"/>'
    + '<feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -10"/></filter>';
  document.body.append(svg);
}

export function mountGoo(group) {
  if (!group) return;
  gooFilter();
  group.classList.add('goo');
  const layer = document.createElement('span');
  layer.className = 'goo-layer';
  const blob = document.createElement('span');
  blob.className = 'goo-blob';
  const trail = document.createElement('span');
  trail.className = 'goo-blob trail';
  layer.append(trail, blob);
  group.prepend(layer);
  const buttons = [...group.querySelectorAll('[role="tab"]')];
  const place = () => {
    const on = buttons.find(b => b.getAttribute('aria-selected') === 'true') || buttons[0];
    if (!on || !on.offsetWidth) return;
    for (const el of [blob, trail]) { el.style.left = `${on.offsetLeft}px`; el.style.width = `${on.offsetWidth}px`; }
  };
  new MutationObserver(place).observe(group, { attributes: true, subtree: true, attributeFilter: ['aria-selected'] });
  new ResizeObserver(place).observe(group);
  place();
}

/* ---------- Bot avatar: a plush blob with eyes. States: default, working, sleeping ---------- */
export function createBot(canvas, { state = 'default', hue = 228 } = {}) {
  const ctx = canvas.getContext('2d');
  let current = state;
  let look = [0, 0];
  let lookGoal = [0, 0];
  let nextLook = 0;
  let jumpAt = 3;
  let blink = 0;
  let frame = 0;
  const fur = Array.from({ length: 150 }, (_, i) => ({ a: (i / 150) * Math.PI * 2 + Math.random() * 0.05, l: 0.06 + Math.random() * 0.08, w: Math.random() * 6.28 }));
  const size = () => {
    const r = canvas.getBoundingClientRect();
    const s = Math.min(2, devicePixelRatio || 1);
    canvas.width = Math.max(1, Math.round(r.width * s));
    canvas.height = Math.max(1, Math.round(r.height * s));
    return s;
  };
  let scale = size();
  new ResizeObserver(() => { scale = size(); if (reduced()) draw(0); }).observe(canvas);

  function draw(t) {
    const w = canvas.width / scale;
    const h = canvas.height / scale;
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.clearRect(0, 0, w, h);
    const R = Math.min(w, h) * 0.36;
    let y = h * 0.54;
    let spin = 0;
    let squash = 1;
    if (current === 'working') { // hop and spin
      const p = (t * 1.6) % 1;
      y -= Math.sin(p * Math.PI) * R * 0.45;
      spin = p * Math.PI * 2;
      squash = 1 - 0.08 * Math.cos(p * Math.PI * 2);
    } else if (current === 'sleeping') {
      squash = 1 + 0.035 * Math.sin(t * 1.4);
    } else { // default: look around, jump now and then
      if (t > nextLook) { lookGoal = [Math.random() * 2 - 1, Math.random() * 1.2 - 0.6]; nextLook = t + 1.4 + Math.random() * 2; }
      if (t > jumpAt) { const p = t - jumpAt; if (p < 0.5) y -= Math.sin((p / 0.5) * Math.PI) * R * 0.3; else jumpAt = t + 4 + Math.random() * 4; }
      squash = 1 + 0.02 * Math.sin(t * 2.2);
    }
    look = look.map((v, i) => v + (lookGoal[i] - v) * 0.08);
    // shadow
    ctx.fillStyle = 'rgba(0,0,0,0.35)';
    ctx.beginPath(); ctx.ellipse(w / 2, h * 0.54 + R * 1.05, R * 0.8 * (1 - (h * 0.54 - y) / (R * 2)), R * 0.14, 0, 0, Math.PI * 2); ctx.fill();
    ctx.save();
    ctx.translate(w / 2, y);
    ctx.scale(1 / squash, squash);
    // fur fringe
    ctx.lineCap = 'round';
    for (const f of fur) {
      const wob = 1 + 0.03 * Math.sin(t * 3 + f.w);
      const x0 = Math.cos(f.a) * R * 0.92;
      const y0 = Math.sin(f.a) * R * 0.92;
      const x1 = Math.cos(f.a + 0.06 * Math.sin(t + f.w)) * R * (1 + f.l) * wob;
      const y1 = Math.sin(f.a + 0.06 * Math.sin(t + f.w)) * R * (1 + f.l) * wob;
      ctx.strokeStyle = `hsla(${hue}, 70%, ${56 + 14 * -Math.sin(f.a)}%, 0.8)`;
      ctx.lineWidth = R * 0.07;
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    }
    // body
    const g = ctx.createRadialGradient(-R * 0.35, -R * 0.45, R * 0.1, 0, 0, R * 1.05);
    g.addColorStop(0, `hsl(${hue}, 90%, 82%)`);
    g.addColorStop(0.55, `hsl(${hue}, 70%, 60%)`);
    g.addColorStop(1, `hsl(${hue}, 55%, 34%)`);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.fill();
    // face turns with the spin
    const turn = Math.sin(spin);
    const facing = Math.cos(spin);
    if (facing > -0.2) {
      const ex = R * 0.32;
      const ey = -R * 0.08;
      const lx = turn * R * 0.5 + look[0] * R * 0.08;
      blink = current !== 'sleeping' && Math.sin(t * 0.9) > 0.985 ? 1 : 0;
      for (const side of [-1, 1]) {
        const cx = side * ex * Math.max(0.2, facing) + lx;
        if (current === 'sleeping' || blink) {
          ctx.strokeStyle = '#121626'; ctx.lineWidth = R * 0.06;
          ctx.beginPath(); ctx.arc(cx, ey, R * 0.12, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
        } else {
          ctx.fillStyle = '#fbfcff';
          ctx.beginPath(); ctx.ellipse(cx, ey, R * 0.15 * Math.max(0.3, facing), R * 0.19, 0, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#121626';
          ctx.beginPath(); ctx.arc(cx + look[0] * R * 0.06, ey + look[1] * R * 0.07, R * 0.085, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#fff';
          ctx.beginPath(); ctx.arc(cx + look[0] * R * 0.06 - R * 0.03, ey + look[1] * R * 0.07 - R * 0.04, R * 0.028, 0, Math.PI * 2); ctx.fill();
        }
      }
      if (current === 'sleeping') { // drifting z
        ctx.fillStyle = 'rgba(214,220,232,0.7)';
        ctx.font = `600 ${R * 0.32}px system-ui`;
        ctx.fillText('z', R * 0.8, -R * 0.9 - ((t * 0.4) % 1) * R * 0.4);
      }
    }
    ctx.restore();
  }
  let start = 0;
  const loop = now => {
    if (!start) start = now;
    if (!document.hidden && canvas.isConnected) draw((now - start) / 1000);
    frame = requestAnimationFrame(loop);
  };
  if (reduced()) draw(0); else frame = requestAnimationFrame(loop);
  return {
    setState(next) { current = next; canvas.dataset.state = next; if (reduced()) draw(0); },
    destroy() { cancelAnimationFrame(frame); },
  };
}

/* ---------- Waves: a colour wave carries the page into the next one ---------- */
const WAVE_COLORS = ['#68dcc8', '#8eb0ff', '#aa96ff', '#f6c468'];
function waveCanvas() {
  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;z-index:1000;pointer-events:none';
  document.body.append(canvas);
  const s = Math.min(2, devicePixelRatio || 1);
  canvas.width = innerWidth * s;
  canvas.height = innerHeight * s;
  const ctx = canvas.getContext('2d');
  ctx.scale(s, s);
  return { canvas, ctx, w: innerWidth, h: innerHeight };
}
// p 0..1: the wave front rises from the bottom to beyond the top; `fill` is the colour left behind it.
function paintWave({ ctx, w, h }, p, t, fill) {
  ctx.clearRect(0, 0, w, h);
  const front = h * (1.15 - p * 1.45);
  const grad = ctx.createLinearGradient(0, 0, w, 0);
  WAVE_COLORS.forEach((c, i) => grad.addColorStop(i / (WAVE_COLORS.length - 1), c));
  const band = h * 0.22;
  ctx.beginPath();
  ctx.moveTo(0, h);
  for (let x = 0; x <= w; x += 12) ctx.lineTo(x, front + Math.sin(x / 140 + t * 6) * 26 + Math.sin(x / 57 - t * 4) * 10);
  ctx.lineTo(w, h);
  ctx.closePath();
  ctx.save(); ctx.clip();
  ctx.fillStyle = fill; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = grad; ctx.globalAlpha = 0.95; ctx.fillRect(0, front - 30, w, band + 30);
  ctx.globalAlpha = 1;
  ctx.restore();
}
function animate(ms, step) {
  return new Promise(done => {
    const t0 = performance.now();
    const tick = now => { const p = Math.min(1, (now - t0) / ms); step(p, (now - t0) / 1000); if (p < 1) requestAnimationFrame(tick); else done(); };
    requestAnimationFrame(tick);
  });
}
const ease = p => 1 - (1 - p) ** 3;

/** Links marked [data-wave] leave through a rising colour wave; the next page finishes it with revealWave(). */
export function mountWaveLinks(root = document) {
  root.querySelectorAll('a[data-wave]').forEach(link => link.addEventListener('click', async event => {
    if (reduced() || event.metaKey || event.ctrlKey || event.shiftKey || event.button) return;
    event.preventDefault();
    const surface = waveCanvas();
    const main = document.querySelector('main');
    if (main) { // the page leans toward the link that started it
      const r = link.getBoundingClientRect();
      main.style.transformOrigin = `${r.left + r.width / 2}px ${r.top + scrollY}px`;
      main.style.transition = 'transform 0.45s cubic-bezier(0.5,0,0.2,1)';
      main.style.transform = 'scale(0.97)';
    }
    await animate(820, (p, t) => paintWave(surface, ease(p), t, '#05070d'));
    try { sessionStorage.setItem('ragify-wave', '1'); } catch { /* storage unavailable */ }
    location.href = link.href;
  }));
}
export async function revealWave() {
  let pending = false;
  try { pending = sessionStorage.getItem('ragify-wave') === '1'; sessionStorage.removeItem('ragify-wave'); } catch { /* storage unavailable */ }
  if (!pending || reduced()) return;
  const surface = waveCanvas();
  // Start fully covered, then let the cover drain upward and leave colour on the edges.
  await animate(700, (p, t) => {
    const { ctx, w, h } = surface;
    ctx.clearRect(0, 0, w, h);
    const top = h * ease(p) * 1.1;
    ctx.fillStyle = '#05070d';
    ctx.fillRect(0, 0, w, h - top);
    const grad = ctx.createLinearGradient(0, 0, w, 0);
    WAVE_COLORS.forEach((c, i) => grad.addColorStop(i / (WAVE_COLORS.length - 1), c));
    ctx.fillStyle = grad;
    ctx.globalAlpha = 1 - p;
    for (let x = 0; x <= w; x += 6) ctx.fillRect(x, h - top + Math.sin(x / 90 + t * 8) * 14, 6, 40);
    ctx.globalAlpha = 1;
  });
  surface.canvas.remove();
}

/* ---------- Pixel mosaic: churning cells while something loads, then they clear ---------- */
export function mountMosaic(stage, watched) {
  if (!stage || !watched) return;
  let canvas = null;
  let frame = 0;
  let clearing = 0;
  const start = () => {
    if (canvas) { clearing = 0; return; }
    canvas = document.createElement('canvas');
    canvas.className = 'fx-mosaic';
    canvas.setAttribute('aria-hidden', 'true');
    canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1';
    stage.append(canvas);
    const s = Math.min(2, devicePixelRatio || 1);
    const r = stage.getBoundingClientRect();
    canvas.width = r.width * s; canvas.height = r.height * s;
    const ctx = canvas.getContext('2d');
    ctx.scale(s, s);
    const cell = 14;
    const cols = Math.ceil(r.width / cell);
    const rows = Math.ceil(r.height / cell);
    const order = Float32Array.from({ length: cols * rows }, () => Math.random());
    const t0 = performance.now();
    const tick = now => {
      const t = (now - t0) / 1000;
      ctx.clearRect(0, 0, r.width, r.height);
      const gone = clearing ? Math.min(1, (now - clearing) / 700) : 0;
      for (let y = 0; y < rows; y++) for (let x = 0; x < cols; x++) {
        const i = y * cols + x;
        if (order[i] < gone) continue;
        const n = Math.sin(x * 0.35 + t * 2.1) + Math.sin(y * 0.4 - t * 1.7) + Math.sin((x + y) * 0.21 + t * 1.3 + order[i] * 3);
        const v = (n + 3) / 6;
        ctx.fillStyle = `rgba(${Math.round(104 + v * 66)}, ${Math.round(220 - v * 70)}, ${Math.round(200 + v * 55)}, ${0.05 + v * v * 0.5})`;
        ctx.fillRect(x * cell + 1, y * cell + 1, cell - 2, cell - 2);
      }
      if (gone >= 1) { canvas.remove(); canvas = null; clearing = 0; return; }
      frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
  };
  const update = () => {
    if (watched.dataset.loading === 'true') start();
    else if (canvas && !clearing) clearing = performance.now();
  };
  if (reduced()) return; // the status line already says it is loading
  new MutationObserver(update).observe(watched, { attributes: true, attributeFilter: ['data-loading'] });
  update();
  return () => cancelAnimationFrame(frame);
}
