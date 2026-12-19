// The workspace backdrop: an embedding space. Each point is a passage; passages of one document sit together
// in a cloud of its own colour, and the whole space turns slowly. Now and then a query lands: lines reach out to
// its nearest passages and they light up, the way retrieval finds them. ask() fires one for every question.

const COLOURS = ['#8eb0ff', '#aa96ff', '#68dcc8', '#f6c468', '#86e2a0'];
const PER_CLOUD = 64;
const HITS = 6;
const QUERY_LIFE = 4800;

function rgb(hex) {
  const n = parseInt(hex.slice(1), 16);
  return [n >> 16, (n >> 8) & 255, n & 255];
}

// A small seeded random, so the space has the same shape on every visit.
function seeded(seed) {
  return () => {
    seed = (seed * 16807) % 2147483647;
    return (seed - 1) / 2147483646;
  };
}

/** shown(): whether the page the backdrop belongs to is on screen; it does no work otherwise. */
export function mountBackdrop(canvas, shown = () => true) {
  const ctx = canvas.getContext('2d');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const random = seeded(11);
  const gauss = () => (random() + random() + random() - 1.5) * 0.55;

  const clouds = COLOURS.map((hex, index) => {
    const turn = (index / COLOURS.length) * Math.PI * 2;
    return { colour: rgb(hex), x: Math.cos(turn) * 0.78, y: (random() - 0.5) * 0.8, z: Math.sin(turn) * 0.78 };
  });
  const points = [];
  clouds.forEach((cloud, c) => {
    for (let i = 0; i < PER_CLOUD; i++) {
      points.push({ c, x: cloud.x + gauss() * 0.5, y: cloud.y + gauss() * 0.4, z: cloud.z + gauss() * 0.5, sx: 0, sy: 0, s: 0 });
    }
  });
  // Each passage links to its two nearest neighbours in the same document.
  const links = [];
  points.forEach((p, i) => {
    points
      .map((q, j) => ({ j, d: q.c === p.c && j !== i ? (p.x - q.x) ** 2 + (p.y - q.y) ** 2 + (p.z - q.z) ** 2 : Infinity }))
      .sort((a, b) => a.d - b.d)
      .slice(0, 2)
      .forEach(({ j }) => { if (j > i) links.push([i, j]); });
  });

  let width = 0;
  let height = 0;
  let angle = 0.6;
  let last = 0;
  let queries = [];
  let nextQuery = 1200;

  function resize() {
    const ratio = Math.min(devicePixelRatio || 1, 1.5);
    width = innerWidth;
    height = innerHeight;
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  }

  // Turn round the vertical axis, tilt a little towards the viewer, then project with perspective.
  function project(p, out) {
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const x = p.x * cos - p.z * sin;
    const z = p.x * sin + p.z * cos;
    const y = p.y * 0.94 - z * 0.34;
    const depth = 2.2 / (2.2 + z * 1.1 + 0.3);
    out.sx = width / 2 + x * width * 0.48 * depth;
    out.sy = height * 0.44 + y * height * 0.56 * depth;
    out.s = depth;
    return out;
  }

  function addQuery() {
    const query = { x: gauss() * 0.9, y: gauss() * 0.6, z: gauss() * 0.9, sx: 0, sy: 0, s: 0, born: performance.now() };
    query.hits = points
      .map((p, i) => ({ i, d: (p.x - query.x) ** 2 + (p.y - query.y) ** 2 + (p.z - query.z) ** 2 }))
      .sort((a, b) => a.d - b.d)
      .slice(0, HITS)
      .map(hit => hit.i);
    queries.push(query);
  }

  function draw(now) {
    ctx.clearRect(0, 0, width, height);
    ctx.globalCompositeOperation = 'lighter';
    for (const p of points) project(p, p);

    // A soft glow under each document's cloud: colour for the glass to pick up.
    for (const cloud of clouds) {
      const centre = project(cloud, {});
      const radius = Math.max(width, height) * 0.3 * centre.s;
      const glow = ctx.createRadialGradient(centre.sx, centre.sy, 0, centre.sx, centre.sy, radius);
      const [r, g, b] = cloud.colour;
      const near = Math.min(1.4, centre.s);
      glow.addColorStop(0, `rgba(${r},${g},${b},${0.2 * near})`);
      glow.addColorStop(0.45, `rgba(${r},${g},${b},${0.07 * near})`);
      glow.addColorStop(1, `rgba(${r},${g},${b},0)`);
      ctx.fillStyle = glow;
      ctx.fillRect(centre.sx - radius, centre.sy - radius, radius * 2, radius * 2);
    }

    ctx.lineWidth = 0.8;
    for (const [i, j] of links) {
      const a = points[i];
      const b = points[j];
      const [r, g, bl] = clouds[a.c].colour;
      ctx.strokeStyle = `rgba(${r},${g},${bl},${0.05 + 0.09 * Math.min(1.5, a.s)})`;
      ctx.beginPath();
      ctx.moveTo(a.sx, a.sy);
      ctx.lineTo(b.sx, b.sy);
      ctx.stroke();
    }

    // Lit passages: how strongly each is retrieved by a live query right now.
    const lit = new Map();
    queries = queries.filter(query => now - query.born < QUERY_LIFE);
    for (const query of queries) {
      const age = (now - query.born) / QUERY_LIFE;
      const reach = Math.min(1, age / 0.25);
      const fade = age < 0.7 ? 1 : 1 - (age - 0.7) / 0.3;
      project(query, query);
      query.hits.forEach((index, rank) => {
        const p = points[index];
        const strength = fade * Math.max(0, Math.min(1, reach * HITS - rank));
        if (!strength) return;
        lit.set(index, Math.max(lit.get(index) || 0, strength));
        ctx.strokeStyle = `rgba(235,240,255,${0.6 * strength})`;
        ctx.lineWidth = 1.1;
        ctx.beginPath();
        ctx.moveTo(query.sx, query.sy);
        ctx.lineTo(query.sx + (p.sx - query.sx) * Math.min(1, reach * 1.4), query.sy + (p.sy - query.sy) * Math.min(1, reach * 1.4));
        ctx.stroke();
      });
      // The query lands with a ripple, then holds as a bright point while its passages answer.
      const ripple = Math.min(1, age / 0.4);
      ctx.strokeStyle = `rgba(235,240,255,${0.5 * (1 - ripple)})`;
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.arc(query.sx, query.sy, (4 + 56 * ripple) * query.s, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = `rgba(255,255,255,${0.95 * fade})`;
      ctx.beginPath();
      ctx.arc(query.sx, query.sy, 3.2 * query.s, 0, Math.PI * 2);
      ctx.fill();
    }

    for (const [index, p] of points.entries()) {
      const [r, g, b] = clouds[p.c].colour;
      const glow = lit.get(index) || 0;
      // Near passages are larger and brighter, far ones recede: the depth reads without any axes.
      const near = Math.min(1.5, p.s);
      if (glow || near > 1.1) {
        ctx.fillStyle = `rgba(${r},${g},${b},${0.06 * near + 0.25 * glow})`;
        ctx.beginPath();
        ctx.arc(p.sx, p.sy, (3.5 + 8 * glow) * near, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.fillStyle = `rgba(${r},${g},${b},${Math.min(1, 0.3 + 0.36 * near + 0.45 * glow)})`;
      ctx.beginPath();
      ctx.arc(p.sx, p.sy, (0.9 + 0.8 * near) * near + 2.4 * glow, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
  }

  function frame(now) {
    const step = Math.min(64, now - (last || now));
    last = now;
    if (document.visibilityState === 'visible' && shown()) {
      angle += step * 0.000045;
      nextQuery -= step;
      if (nextQuery <= 0) { addQuery(); nextQuery = 4000 + Math.random() * 3500; }
      draw(now);
    }
    requestAnimationFrame(frame);
  }

  resize();
  addEventListener('resize', () => { resize(); if (still) draw(performance.now()); });
  if (still) draw(performance.now());
  else requestAnimationFrame(frame);

  return {
    /** A question was asked: a query lands in the space and finds its passages. */
    pulse() { if (!still) addQuery(); },
  };
}
