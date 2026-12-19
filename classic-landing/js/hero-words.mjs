/* Hero words drawn in particles: dots leave the orb, gather into each [data-particle-word], then keep breathing. */
const ICE = [127, 214, 255];
const ease = u => (u < 0.5 ? 4 * u * u * u : 1 - (-2 * u + 2) ** 3 / 2);

export function mountHeroWords(hero, orb) {
  const words = [...hero.querySelectorAll('[data-particle-word]')];
  const canvas = document.createElement('canvas');
  canvas.className = 'hero-words';
  canvas.setAttribute('aria-hidden', 'true');
  hero.append(canvas);
  const ctx = canvas.getContext('2d');
  const off = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  let dots = [];
  let W = 0; let H = 0; let dpr = 1; let start = 0; let visible = true;
  // Hovering or focusing a word's link brightens and stirs that word's dots.
  let hover = -1; const hot = words.map(() => 0);
  words.forEach((el, w) => {
    const link = el.closest('a') ?? el;
    for (const on of ['pointerenter', 'focus']) link.addEventListener(on, () => { hover = w; });
    for (const off of ['pointerleave', 'blur']) link.addEventListener(off, () => { if (hover === w) hover = -1; });
  });

  function targets() {
    const box = hero.getBoundingClientRect();
    dpr = Math.min(2, devicePixelRatio || 1);
    W = box.width; H = box.height;
    canvas.width = W * dpr; canvas.height = H * dpr;
    off.canvas.width = W; off.canvas.height = H;
    off.clearRect(0, 0, W, H);
    let step = 3;
    words.forEach((el, w) => {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      off.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
      off.textBaseline = 'alphabetic';
      const m = off.measureText(el.textContent);
      off.fillStyle = `rgb(${w + 1},0,0)`;
      off.fillText(el.textContent, r.left - box.left, r.top - box.top + m.fontBoundingBoxAscent);
      step = Math.max(2, Math.round(parseFloat(cs.fontSize) / 24));
    });
    const data = off.getImageData(0, 0, W, H).data;
    const pts = [];
    for (let y = 0; y < H; y += step) for (let x = 0; x < W; x += step) { const k = (y * W + x) * 4; if (data[k + 3] > 140) pts.push([x, y, Math.max(0, data[k] - 1)]); }
    return pts;
  }

  function build() {
    const pts = targets();
    const o = orb.getBoundingClientRect(); const box = hero.getBoundingClientRect();
    const ox = o.left - box.left + o.width / 2; const oy = o.top - box.top + o.height / 2; const or = o.width * 0.36;
    const minX = Math.min(...pts.map(p => p[0])); const span = Math.max(1, Math.max(...pts.map(p => p[0])) - minX);
    dots = pts.map(([tx, ty, w], i) => {
      const old = dots[i];
      const a = Math.random() * Math.PI * 2; const d = Math.sqrt(Math.random()) * or;
      return {
        sx: old ? old.x : ox + Math.cos(a) * d, sy: old ? old.y : oy + Math.sin(a) * d * 0.9,
        tx, ty, w, x: 0, y: 0, phase: Math.random() * Math.PI * 2,
        delay: ((tx - minX) / span) * 0.9 + Math.random() * 0.35, arc: (Math.random() - 0.5) * 120,
      };
    });
    start = performance.now();
  }

  function frame(now) {
    requestAnimationFrame(frame);
    if (!visible || !dots.length) return;
    const t = (now - start) / 1000;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    // Every 9 s the letters loosen and re-form, so the words keep moving after they first appear.
    const cycle = Math.max(0, t - 3.2) % 9;
    const loosen = cycle > 6.5 ? Math.sin(((cycle - 6.5) / 2.5) * Math.PI) : 0;
    for (let w = 0; w < hot.length; w += 1) hot[w] += ((hover === w ? 1 : 0) - hot[w]) * 0.12;
    for (const p of dots) {
      const lift = hot[p.w] ?? 0;
      const u = ease(Math.min(1, Math.max(0, (t - p.delay) / 1.5)));
      const bend = Math.sin(u * Math.PI) * p.arc;
      const wave = Math.sin(p.tx * 0.045 - t * 2.2);
      const drift = 0.7 + loosen * 9 + lift * 2.2;
      p.x = p.sx + (p.tx - p.sx) * u + bend * 0.35 + Math.cos(t * 1.3 + p.phase) * drift * u;
      p.y = p.sy + (p.ty - p.sy) * u - bend * 0.2 + Math.sin(t * 1.1 + p.phase) * drift * u + wave * 1.6 * u;
      const glow = Math.min(1, 0.55 + 0.45 * (0.5 + 0.5 * wave) + lift * 0.5);
      ctx.fillStyle = `rgba(${ICE[0]},${ICE[1]},${ICE[2]},${(0.35 + 0.65 * u) * glow})`;
      ctx.fillRect(p.x - 0.9, p.y - 0.9, 1.8 + u * 0.4, 1.8 + u * 0.4);
    }
  }

  const rebuild = () => { for (const d of dots) { d.sx = d.x; d.sy = d.y; } build(); };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);
  addEventListener('resize', () => { clearTimeout(rebuild.t); rebuild.t = setTimeout(rebuild, 150); });
  document.addEventListener('langchange', () => requestAnimationFrame(rebuild));
  document.fonts.ready.then(() => { hero.classList.add('words-live'); build(); requestAnimationFrame(frame); });
}
