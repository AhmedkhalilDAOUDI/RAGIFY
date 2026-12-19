// Canvas and SVG effects: liquid view switch, wave page transition, pixel loader.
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
