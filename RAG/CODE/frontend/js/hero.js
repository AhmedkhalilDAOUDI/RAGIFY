const COUNT = 144;
const TAU = Math.PI * 2;
const clamp = (value, min, max) => Math.max(min, Math.min(max, value));
const ease = (x) => 1 - (1 - clamp(x, 0, 1)) ** 3;
const ramp = (scroll, from, span) => ease((scroll - from) / span);
// Shrinks the scene on narrow (portrait) canvases so the widest layout (|x| ≈ .82) stays inside the frame.
const fitScale = (aspect) => Math.min(1, aspect / .9);
const graphPoint = (index) => {
  const column = index % 12;
  const row = Math.floor(index / 12);
  return {
    x: (column - 5.5) * .115 + Math.sin(row * 2.1) * .035,
    y: (5.5 - row) * .105 + Math.cos(column * 1.8) * .026,
  };
};
const LINK = .018;
const linked = (a, b) => (a.x - b.x) ** 2 + (a.y - b.y) ** 2 < LINK;

// Story stages, as fractions of the scroll track. Stage 0 is the intro (hero copy).
export const STAGES = [0, .08, .26, .44, .62, .80];
export const stageAt = (scroll) => STAGES.reduce((found, start, index) => (scroll >= start ? index : found), 0);

// The passages a sample question retrieves: its nearest nodes, then graph neighbours of those.
const QUERY = { x: .12, y: .04 };
const byDistance = [...Array(COUNT).keys()].sort((a, b) =>
  ((graphPoint(a).x - QUERY.x) ** 2 + (graphPoint(a).y - QUERY.y) ** 2)
  - ((graphPoint(b).x - QUERY.x) ** 2 + (graphPoint(b).y - QUERY.y) ** 2));
export const DIRECT = byDistance.slice(0, 5);
export const EXPANDED = byDistance.slice(5)
  .filter((i) => DIRECT.some((d) => linked(graphPoint(i), graphPoint(d)))).slice(0, 3);
const CONTEXT = [...DIRECT, ...EXPANDED];
const COLUMN_X = .66;
const columnY = (rank) => .42 - rank * .12;
const QUERY_HOME = { x: .12, y: .86 };
const QUERY_TOP = { x: COLUMN_X, y: .62 };

function compile(gl, type, source) {
  const shader = gl.createShader(type);
  gl.shaderSource(shader, source);
  gl.compileShader(shader);
  if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) {
    const reason = gl.getShaderInfoLog(shader);
    gl.deleteShader(shader);
    throw new Error(reason);
  }
  return shader;
}

function program(gl, vertex, fragment) {
  const result = gl.createProgram();
  const shaders = [
    compile(gl, gl.VERTEX_SHADER, vertex),
    compile(gl, gl.FRAGMENT_SHADER, fragment),
  ];
  shaders.forEach((shader) => gl.attachShader(result, shader));
  gl.linkProgram(result);
  shaders.forEach((shader) => gl.deleteShader(shader));
  if (!gl.getProgramParameter(result, gl.LINK_STATUS)) {
    throw new Error(gl.getProgramInfoLog(result));
  }
  return result;
}

function sphereMesh() {
  const points = [];
  const rings = 16;
  const sides = 24;
  const vertex = (ring, side) => {
    const latitude = Math.PI * ring / rings;
    const longitude = TAU * side / sides;
    return [
      Math.sin(latitude) * Math.cos(longitude),
      Math.cos(latitude),
      Math.sin(latitude) * Math.sin(longitude),
    ];
  };
  for (let ring = 0; ring < rings; ring++) {
    for (let side = 0; side < sides; side++) {
      const a = vertex(ring, side);
      const b = vertex(ring + 1, side);
      const c = vertex(ring, side + 1);
      const d = vertex(ring + 1, side + 1);
      points.push(...a, ...b, ...c, ...c, ...b, ...d);
    }
  }
  return new Float32Array(points);
}

// Reduced motion or no WebGL: draw the retrieval frame once (graph with the retrieved passages in blue).
function staticFallback(canvas, nodes) {
  const context = canvas.getContext('2d');
  if (!context) return;
  const width = canvas.width;
  const height = canvas.height;
  const scale = height / 2 * fitScale(width / height);
  const toScreen = (point) => [width / 2 + point.x * scale, height / 2 - point.y * scale];
  const points = nodes.map((_, index) => toScreen(graphPoint(index)));
  context.clearRect(0, 0, width, height);
  context.strokeStyle = 'rgba(120, 122, 117, .32)';
  context.lineWidth = Math.max(1, scale / 400);
  context.beginPath();
  nodes.forEach((_, i) => {
    for (let j = i + 1; j < nodes.length; j++) {
      if (linked(graphPoint(i), graphPoint(j))) {
        context.moveTo(...points[i]);
        context.lineTo(...points[j]);
      }
    }
  });
  context.stroke();
  const retrieved = new Set(CONTEXT);
  nodes.forEach((node, index) => {
    const [x, y] = points[index];
    const radius = node.r * scale;
    const gradient = context.createRadialGradient(x - radius * .35, y - radius * .4, radius * .05, x, y, radius);
    gradient.addColorStop(0, '#ffffff');
    if (retrieved.has(index)) {
      gradient.addColorStop(.35, '#5b7fd6');
      gradient.addColorStop(1, '#1d3f91');
    } else {
      gradient.addColorStop(.35, node.accent ? '#6d716b' : '#d9d9d5');
      gradient.addColorStop(1, node.accent ? '#2b2e2a' : '#8d8f8a');
    }
    context.fillStyle = gradient;
    context.beginPath();
    context.arc(x, y, radius, 0, TAU);
    context.fill();
  });
}

/** Start the landing story. Returns a cleanup function. */
export function initHero(canvas) {
  if (!canvas) return () => {};
  const nodes = Array.from({ length: COUNT }, (_, index) => {
    const angle = index * 2.399963229728653;
    const radial = Math.sqrt((index + .5) / COUNT);
    return {
      x: Math.cos(angle) * radial * .8,
      y: Math.sin(angle) * radial * .6 + .8,
      z: Math.sin(index * 1.7) * .15,
      vx: 0, vy: 0,
      r: .018 + (index % 7) * .0024,
      accent: index % 19 === 0,
      cluster: index % 4,
      seed: angle,
      h: 0,
      dim: 0,
    };
  });
  const query = { x: QUERY_HOME.x - .9, y: QUERY_HOME.y, z: 0, r: 0 };
  const rank = new Map(CONTEXT.map((index, position) => [index, position]));
  const media = window.matchMedia('(prefers-reduced-motion: reduce)');
  let gl = null;
  try { if (!media.matches) gl = canvas.getContext('webgl2', { alpha: true, antialias: true }); } catch { /* fallback */ }
  let sphereProgram;
  let lineProgram;
  let sphereVao;
  let lineVao;
  let instanceBuffer;
  let lineBuffer;
  let vertexCount = 0;
  const STRIDE = 7;
  if (gl) {
    try {
      sphereProgram = program(gl, `#version 300 es
        layout(location=0) in vec3 position;
        layout(location=1) in vec4 instance;
        layout(location=2) in vec3 look;
        uniform float aspect;
        uniform float fit;
        out vec3 normal;
        out vec3 tone;
        void main() {
          normal = position;
          tone = look;
          vec3 world = position * instance.w + instance.xyz;
          gl_Position = vec4(world.x * fit / aspect, world.y * fit, -world.z * .15, 1.0);
        }`, `#version 300 es
        precision highp float;
        in vec3 normal;
        in vec3 tone;
        out vec4 color;
        void main() {
          vec3 n = normalize(normal);
          vec3 view = vec3(0.0, 0.0, 1.0);
          vec3 light = normalize(vec3(-.55, .8, 1.0));
          vec3 halfway = normalize(light + view);
          float diffuse = max(dot(n, light), 0.0);
          float gloss = pow(max(dot(n, halfway), 0.0), 90.0);
          float sheen = pow(max(dot(n, halfway), 0.0), 12.0) * .18;
          float rim = pow(1.0 - max(dot(n, view), 0.0), 3.0);
          vec3 base = mix(vec3(.80, .80, .78), vec3(.20, .21, .20), tone.x);
          base = mix(base, vec3(.17, .35, .76), tone.y);
          vec3 lit = base * (.42 + .58 * diffuse) + vec3(gloss * .9 + sheen) + vec3(.96, .96, .94) * rim * .22;
          color = vec4(mix(lit, vec3(.97, .973, .98), tone.z), 1.0);
        }`);
      lineProgram = program(gl, `#version 300 es
        layout(location=0) in vec3 position;
        uniform float aspect;
        uniform float fit;
        void main() { gl_Position = vec4(position.x * fit / aspect, position.y * fit, -position.z * .15, 1.0); }`, `#version 300 es
        precision highp float;
        uniform vec4 tone;
        out vec4 color;
        void main() { color = tone; }`);
      const mesh = sphereMesh();
      vertexCount = mesh.length / 3;
      sphereVao = gl.createVertexArray();
      gl.bindVertexArray(sphereVao);
      const meshBuffer = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, meshBuffer);
      gl.bufferData(gl.ARRAY_BUFFER, mesh, gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0);
      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
      instanceBuffer = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, instanceBuffer);
      gl.bufferData(gl.ARRAY_BUFFER, (COUNT + 1) * STRIDE * 4, gl.DYNAMIC_DRAW);
      gl.enableVertexAttribArray(1);
      gl.vertexAttribPointer(1, 4, gl.FLOAT, false, STRIDE * 4, 0);
      gl.vertexAttribDivisor(1, 1);
      gl.enableVertexAttribArray(2);
      gl.vertexAttribPointer(2, 3, gl.FLOAT, false, STRIDE * 4, 16);
      gl.vertexAttribDivisor(2, 1);
      lineVao = gl.createVertexArray();
      gl.bindVertexArray(lineVao);
      lineBuffer = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, lineBuffer);
      gl.enableVertexAttribArray(0);
      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
      gl.bindVertexArray(null);
      gl.enable(gl.DEPTH_TEST);
      gl.enable(gl.BLEND);
      gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    } catch {
      gl = null;
    }
  }

  // 0 at the top of the hero track, 1 when the pinned frame is about to scroll away.
  const track = canvas.closest('.hero');
  const pin = canvas.closest('.hero-pin');
  const travel = () => (track ? track.offsetHeight - window.innerHeight : 0);
  const progress = () => {
    const distance = travel();
    return distance > 0 ? clamp(-track.getBoundingClientRect().top / distance, 0, 1) : 1;
  };

  // Stage rail and citation labels live in the DOM; the canvas only draws.
  let shownStage = -1;
  const syncStage = (scroll) => {
    if (!pin) return;
    pin.style.setProperty('--story', scroll.toFixed(3));
    const stage = media.matches ? 'all' : stageAt(scroll);
    if (stage === shownStage) return;
    shownStage = stage;
    pin.dataset.stage = String(stage);
    pin.querySelectorAll('.story li').forEach((item, index) => {
      const active = stage === 'all' || index + 1 === stage;
      item.classList.toggle('active', active);
      item.querySelector('button')?.setAttribute('aria-current', active && stage !== 'all' ? 'step' : 'false');
    });
  };
  const jumpTo = (stage) => {
    if (!track) return;
    const start = STAGES[stage];
    const end = STAGES[stage + 1] ?? 1;
    const top = track.getBoundingClientRect().top + window.scrollY + travel() * (start + (end - start) * .62);
    window.scrollTo({ top, behavior: media.matches ? 'instant' : 'smooth' });
  };
  pin?.querySelectorAll('.story button').forEach((button, index) => button.addEventListener('click', () => jumpTo(index + 1)));
  document.querySelectorAll('[data-story-start]').forEach((link) => link.addEventListener('click', (event) => {
    event.preventDefault();
    jumpTo(1);
  }));

  const labels = pin?.querySelector('.story-labels');
  const placeLabels = () => {
    if (!labels) return;
    const bounds = canvas.getBoundingClientRect();
    const aspect = bounds.width / Math.max(bounds.height, 1);
    const fit = fitScale(aspect);
    const toCss = (x, y) => [`${(1 + x * fit / aspect) * 50}%`, `${(1 - y * fit) * 50}%`];
    labels.querySelectorAll('[data-rank]').forEach((label) => {
      const [left, top] = toCss(COLUMN_X + .07, columnY(Number(label.dataset.rank)));
      label.style.left = left;
      label.style.top = top;
    });
    const question = labels.querySelector('.story-question');
    if (question) {
      const [left, top] = toCss(QUERY_TOP.x - .05, QUERY_TOP.y + .02);
      question.style.right = `calc(100% - ${left})`;
      question.style.top = top;
    }
  };

  let visible = true;
  let frame = 0;
  let last = 0;
  const cursor = { x: 0, y: 0, active: false };
  const resize = () => {
    const bounds = canvas.getBoundingClientRect();
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.round(bounds.width * ratio));
    canvas.height = Math.max(1, Math.round(bounds.height * ratio));
    placeLabels();
    if (gl) gl.viewport(0, 0, canvas.width, canvas.height);
    else staticFallback(canvas, nodes);
  };
  const onScroll = () => { if (!gl) syncStage(progress()); };
  const onPointer = (event) => {
    const bounds = canvas.getBoundingClientRect();
    const aspect = bounds.width / Math.max(bounds.height, 1);
    const fit = fitScale(aspect);
    cursor.x = ((event.clientX - bounds.left) / bounds.width * 2 - 1) * aspect / fit;
    cursor.y = (1 - (event.clientY - bounds.top) / bounds.height * 2) / fit;
    cursor.active = true;
  };
  const onLeave = () => { cursor.active = false; };
  const onVisibility = () => { if (!document.hidden && visible && gl && !frame) frame = requestAnimationFrame(render); };
  const observer = new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
    if (visible && gl && !document.hidden && !frame) frame = requestAnimationFrame(render);
  });

  const lineBatch = (vertices, tone) => {
    if (!vertices.length) return;
    gl.uniform4f(gl.getUniformLocation(lineProgram, 'tone'), ...tone);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(vertices), gl.DYNAMIC_DRAW);
    gl.drawArrays(gl.LINES, 0, vertices.length / 3);
  };

  function render(time) {
    frame = 0;
    if (!gl || document.hidden || !visible) return;
    const dt = Math.min((time - (last || time)) / 16.67, 2);
    last = time;
    const scroll = progress();
    syncStage(scroll);
    const clusterPhase = ramp(scroll, .27, .13);
    const graphPhase = ramp(scroll, .45, .13);
    const retrievePhase = ramp(scroll, .63, .08);
    const expandPhase = ramp(scroll, .70, .07);
    const answerPhase = ramp(scroll, .81, .12);
    pin?.style.setProperty('--answer', answerPhase.toFixed(3));
    const aspect = canvas.width / canvas.height;
    // In the answer stage the graph steps back to make room for the context column.
    const shrink = 1 - .32 * answerPhase;
    const shift = -.26 * answerPhase;
    for (let i = 0; i < COUNT; i++) {
      const node = nodes[i];
      const angle = node.seed;
      const ring = Math.floor(i / 4) / (COUNT / 4);
      const centers = [[-.54, .32], [.54, .32], [-.54, -.34], [.54, -.34]];
      const center = centers[node.cluster];
      const clusterX = center[0] + Math.cos(angle) * Math.sqrt(ring) * .26;
      const clusterY = center[1] + Math.sin(angle) * Math.sqrt(ring) * .22;
      const graph = graphPoint(i);
      const looseX = Math.cos(angle) * Math.sqrt((i + .5) / COUNT) * .78;
      const looseY = Math.sin(angle) * Math.sqrt((i + .5) / COUNT) * .65;
      let targetX = looseX * (1 - clusterPhase) + clusterX * clusterPhase * (1 - graphPhase) + graph.x * graphPhase;
      let targetY = looseY * (1 - clusterPhase) + clusterY * clusterPhase * (1 - graphPhase) + graph.y * graphPhase;
      const position = rank.get(i);
      if (position != null) {
        targetX += (COLUMN_X - targetX) * answerPhase;
        targetY += (columnY(position) - targetY) * answerPhase;
        node.h = position < DIRECT.length ? retrievePhase : expandPhase * .62 + answerPhase * .38;
        node.dim = 0;
      } else {
        targetX = targetX * (1 - answerPhase) + (targetX * shrink + shift) * answerPhase;
        targetY = targetY * (1 - answerPhase) + targetY * shrink * answerPhase;
        node.h = 0;
        node.dim = (retrievePhase * .25 + answerPhase * .55);
      }
      node.vx += (targetX - node.x) * (.009 + answerPhase * .01) * dt;
      node.vy += ((targetY - node.y) * (.012 + clusterPhase * .013) - (1 - clusterPhase) * .0015) * dt;
      if (cursor.active) {
        const dx = node.x - cursor.x;
        const dy = node.y - cursor.y;
        const distance = dx * dx + dy * dy + .003;
        if (distance < .14) {
          const force = (node.accent ? -.0005 : .0016) / distance * dt;
          node.vx += dx * force;
          node.vy += dy * force;
        }
      }
      node.vx *= .94;
      node.vy *= .94;
      node.x += node.vx * dt;
      node.y += node.vy * dt;
    }
    for (let i = 0; i < COUNT; i++) {
      for (let j = i + 1; j < COUNT; j++) {
        const a = nodes[i];
        const b = nodes[j];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const minimum = (a.r + b.r) * .72;
        const distance2 = dx * dx + dy * dy;
        if (distance2 > .000001 && distance2 < minimum * minimum) {
          const separation = (minimum - Math.sqrt(distance2)) / Math.sqrt(distance2) * .15;
          a.x -= dx * separation;
          a.y -= dy * separation;
          b.x += dx * separation;
          b.y += dy * separation;
        }
      }
    }
    // The question arrives from the left, then rises to head the context column.
    const home = { x: QUERY_HOME.x - .9 * (1 - retrievePhase), y: QUERY_HOME.y };
    query.x += (home.x + (QUERY_TOP.x - home.x) * answerPhase - query.x) * .18 * dt;
    query.y += (home.y + (QUERY_TOP.y - home.y) * answerPhase - query.y) * .18 * dt;
    query.r = .038 * retrievePhase;

    const instances = new Float32Array((COUNT + 1) * STRIDE);
    nodes.forEach((node, index) => instances.set([node.x, node.y, node.z, node.r, Number(node.accent), node.h, node.dim], index * STRIDE));
    instances.set([query.x, query.y, .3, query.r, 0, 1, 0], COUNT * STRIDE);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.useProgram(lineProgram);
    gl.uniform1f(gl.getUniformLocation(lineProgram, 'aspect'), aspect);
    gl.uniform1f(gl.getUniformLocation(lineProgram, 'fit'), fitScale(aspect));
    gl.bindVertexArray(lineVao);
    gl.bindBuffer(gl.ARRAY_BUFFER, lineBuffer);
    gl.disable(gl.DEPTH_TEST);
    if (graphPhase > .05) {
      const lines = [];
      for (let i = 0; i < COUNT; i++) {
        const a = nodes[i];
        for (let j = i + 1; j < COUNT; j++) {
          const b = nodes[j];
          if (linked(a, b) && !(rank.has(i) && rank.has(j) && answerPhase > .5) && lines.length < 2700) lines.push(a.x, a.y, a.z, b.x, b.y, b.z);
        }
      }
      lineBatch(lines, [.42, .43, .41, .55 * graphPhase * (1 - .65 * answerPhase)]);
    }
    if (retrievePhase > .02) {
      const toQuery = DIRECT.flatMap((i) => [query.x, query.y, .3, nodes[i].x, nodes[i].y, nodes[i].z]);
      lineBatch(toQuery, [.17, .35, .76, .75 * retrievePhase * (1 - answerPhase)]);
    }
    if (expandPhase > .02) {
      const hops = EXPANDED.flatMap((i) => {
        const from = DIRECT.find((d) => linked(graphPoint(i), graphPoint(d)));
        return [nodes[from].x, nodes[from].y, nodes[from].z, nodes[i].x, nodes[i].y, nodes[i].z];
      });
      lineBatch(hops, [.17, .35, .76, .55 * expandPhase * (1 - answerPhase)]);
    }
    if (answerPhase > .02) {
      const column = CONTEXT.slice(1).flatMap((index, k) => {
        const a = nodes[CONTEXT[k]];
        const b = nodes[index];
        return [a.x, a.y, a.z, b.x, b.y, b.z];
      });
      lineBatch(column, [.17, .35, .76, .35 * answerPhase]);
    }
    gl.enable(gl.DEPTH_TEST);
    gl.useProgram(sphereProgram);
    gl.uniform1f(gl.getUniformLocation(sphereProgram, 'aspect'), aspect);
    gl.uniform1f(gl.getUniformLocation(sphereProgram, 'fit'), fitScale(aspect));
    gl.bindVertexArray(sphereVao);
    gl.bindBuffer(gl.ARRAY_BUFFER, instanceBuffer);
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, instances);
    gl.drawArraysInstanced(gl.TRIANGLES, 0, vertexCount, COUNT + 1);
    frame = requestAnimationFrame(render);
  }

  resize();
  syncStage(progress());
  const resizeObserver = new ResizeObserver(resize);
  resizeObserver.observe(canvas);
  canvas.addEventListener('pointermove', onPointer);
  canvas.addEventListener('pointerleave', onLeave);
  window.addEventListener('scroll', onScroll, { passive: true });
  document.addEventListener('visibilitychange', onVisibility);
  observer.observe(canvas);
  if (gl && !media.matches) frame = requestAnimationFrame(render);
  return () => {
    cancelAnimationFrame(frame);
    observer.disconnect();
    resizeObserver.disconnect();
    canvas.removeEventListener('pointermove', onPointer);
    canvas.removeEventListener('pointerleave', onLeave);
    window.removeEventListener('scroll', onScroll);
    document.removeEventListener('visibilitychange', onVisibility);
  };
}
