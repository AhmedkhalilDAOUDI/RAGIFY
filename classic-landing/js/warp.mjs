/* Fly-through between the landing page and the workspace: the view dives into an orb and travels through its particles. */
const KEY = 'ragify-warp';
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const smooth = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };

function field(cx, cy) {
  const canvas = document.createElement('canvas');
  canvas.className = 'warp';
  canvas.setAttribute('aria-hidden', 'true');
  document.body.append(canvas);
  const g = canvas.getContext('2d');
  const dpr = Math.min(2, devicePixelRatio || 1);
  const W = innerWidth; const H = innerHeight;
  canvas.width = W * dpr; canvas.height = H * dpr;
  const F = Math.max(W, H) * 0.32;
  const stars = Array.from({ length: W < 700 ? 500 : 900 }, () => ({ x: (Math.random() - 0.5) * 3, y: (Math.random() - 0.5) * 3, z: Math.random() * 0.98 + 0.02, hue: Math.random() }));
  return {
    canvas,
    // speed: depth units per second; bg: how opaque the ground is; a: how bright the particles are.
    draw(speed, bg, a, dt) {
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.clearRect(0, 0, W, H);
      g.fillStyle = `rgba(10,11,14,${bg})`;
      g.fillRect(0, 0, W, H);
      g.lineCap = 'round';
      for (const s of stars) {
        const z0 = s.z;
        s.z -= speed * dt;
        if (s.z <= 0.02) { s.z += 0.98; s.x = (Math.random() - 0.5) * 3; s.y = (Math.random() - 0.5) * 3; continue; }
        const x1 = cx + (s.x / s.z) * F; const y1 = cy + (s.y / s.z) * F;
        const x0 = cx + (s.x / z0) * F; const y0 = cy + (s.y / z0) * F;
        const near = 1 - s.z;
        const c = s.hue < 0.75 ? '127,214,255' : s.hue < 0.9 ? '218,224,234' : '150,112,255';
        g.strokeStyle = `rgba(${c},${a * near})`;
        g.lineWidth = 0.6 + near * 2.2;
        g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1 + 0.01, y1); g.stroke();
      }
    },
  };
}

function run(ms, step, done) {
  const t0 = performance.now(); let last = t0;
  const tick = now => {
    const p = Math.min(1, (now - t0) / ms);
    step(p, Math.min(0.05, (now - last) / 1000)); last = now;
    if (p < 1) requestAnimationFrame(tick); else done?.();
  };
  requestAnimationFrame(tick);
}

const centerOf = el => {
  const r = el?.getBoundingClientRect();
  return r && r.width && r.bottom > 0 && r.top < innerHeight ? [r.left + r.width / 2, r.top + r.height / 2] : [innerWidth / 2, innerHeight / 2];
};

/** Dive into `orb` (a canvas, or null for the screen centre), then open `href`. */
export function warpOut(orb, href) {
  if (reduced()) { location.href = href; return; }
  const [cx, cy] = centerOf(orb);
  sessionStorage.setItem(KEY, '1');
  orb?.animate([{ transform: 'scale(1)', opacity: 1 }, { transform: 'scale(9)', opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.55,0,.35,1)', fill: 'forwards' });
  const f = field(cx, cy);
  // Start loading the next page halfway through, and keep flying (at full speed) until it replaces this one,
  // so the wait for the network happens inside the animation instead of as a frozen frame after it.
  setTimeout(() => { location.href = href; }, 520);
  run(60000, (p, dt) => { const q = Math.min(1, p * 63); f.draw(0.15 + 3.2 * q * q, smooth(0.1, 0.6, q), smooth(0, 0.35, q), dt); });
}

/** Warm the browser cache with the other page's files once this page is idle, so the fly-through lands quickly. */
export function prefetch(urls) {
  const go = () => {
    for (const href of urls) {
      const link = document.createElement('link');
      link.rel = 'prefetch'; link.href = href;
      if (href.endsWith('.mjs')) link.crossOrigin = 'anonymous'; // module scripts are fetched in CORS mode
      document.head.append(link);
    }
  };
  if (globalThis.requestIdleCallback) requestIdleCallback(go, { timeout: 3000 }); else setTimeout(go, 1500);
}

/** On arrival after warpOut: keep travelling, slow down, and come out at `orb` (or the screen centre). */
export function warpIn(orb) {
  if (!sessionStorage.getItem(KEY)) return;
  sessionStorage.removeItem(KEY);
  if (reduced()) { globalThis.__warpBoot?.(); document.documentElement.classList.remove('warp-in'); return; }
  const [cx, cy] = centerOf(orb);
  const f = field(cx, cy);
  f.draw(3.3, 1, 1, 0);
  globalThis.__warpBoot?.(); // the page's inline animation has bridged the load; this one takes over
  document.documentElement.classList.remove('warp-in');
  orb?.animate([{ transform: 'scale(9)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 1100, easing: 'cubic-bezier(.2,.7,.25,1)' });
  run(1100, (p, dt) => f.draw(0.12 + 3.2 * (1 - p) ** 2, 1 - smooth(0.2, 0.85, p), 1 - smooth(0.5, 1, p), dt), () => f.canvas.remove());
}

// Coming back with the browser's Back button restores a page mid-dive: clear it.
if (globalThis.document) addEventListener('pageshow', event => {
  if (!event.persisted) return;
  document.querySelectorAll('canvas.warp').forEach(c => c.remove());
  document.querySelectorAll('canvas').forEach(c => c.getAnimations().forEach(a => a.cancel()));
});
