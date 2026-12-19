// Visi as the workspace guide: a gooey menu, a speech bubble above its head for greetings, the tour and upload status.
import { t } from './i18n.mjs';
import { visi, mountVisi, lookAt } from './visi.mjs';

const SVG = 'http://www.w3.org/2000/svg';
const ICONS = {
  docs: '<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12.5h6M9 16h6"/>',
  lang: '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.5 5.4 3.5 8.5s-1.1 5.9-3.5 8.5c-2.4-2.6-3.5-5.4-3.5-8.5s1.1-5.9 3.5-8.5z"/>',
  upload: '<path d="M12 15V4M7.5 8.5 12 4l4.5 4.5M4 14v4.5A1.5 1.5 0 0 0 5.5 20h13a1.5 1.5 0 0 0 1.5-1.5V14"/>',
  ask: '<path d="M4.5 5h15v10.5H9.5L4.5 19.5z"/>',
  graph: '<circle cx="6" cy="7" r="2.4"/><circle cx="18" cy="6" r="2.4"/><circle cx="12" cy="18" r="2.4"/><path d="M8.4 6.8l7.2-.6M7.3 9.1l3.5 6.8M16.9 8.1l-3.8 7.8"/>',
  research: '<path d="M5 20v-8M10 20V5M15 20v-6M20 20V9"/>',
  chat: '<path d="M3.5 5.5h11v7.5h-6l-5 3.5zM17.5 9.5h3v8l-3-2h-5v-1.5"/>',
  tour: '<circle cx="12" cy="12" r="8.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/>',
};
const ITEMS = ['docs', 'upload', 'ask', 'graph', 'research', 'lang', 'chat', 'tour'];
// Set only by "Don't show again": until then Visi pops in and greets on every visit.
const HIDE = 'ragify-guide-hidden';
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const el = (tag, className, text) => {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = text;
  return node;
};

/**
 * root: the .guide element. actions: { library(open?, focus) -> changed, upload(), view(name), focusQuestion(), research() -> boolean, lang(), chat(), closeChat() }.
 * Returns { greet(), tour(), status(id, info), refresh() }.
 */
export function mountGuide(root, actions) {
  const button = root.querySelector('.guide-face');
  const menu = root.querySelector('.guide-menu');
  const goo = root.querySelector('.guide-goo');
  const bubble = root.querySelector('.guide-bubble');
  const text = bubble.querySelector('.guide-text');
  const extra = bubble.querySelector('.guide-extra');
  mountVisi(button.querySelector('canvas'));
  // A softer goo than the tabs' filter: 46px blobs need a wider blur to bridge.
  if (!document.getElementById('guide-goo')) {
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('aria-hidden', 'true');
    svg.style.cssText = 'position:absolute;width:0;height:0';
    svg.innerHTML = '<filter id="guide-goo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceGraphic" stdDeviation="7" result="b"/>'
      + '<feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9"/></filter>';
    document.body.append(svg);
  }

  // Menu: each item and its blob leave Visi together; the blobs sit under an SVG goo filter, the buttons stay crisp on top.
  const items = ITEMS.map((name, index) => {
    const item = el('button', 'guide-item');
    item.type = 'button';
    item.dataset.guide = name;
    item.style.setProperty('--k', index + 1);
    const icon = document.createElementNS(SVG, 'svg');
    icon.setAttribute('viewBox', '0 0 24 24');
    icon.setAttribute('aria-hidden', 'true');
    icon.innerHTML = ICONS[name];
    item.append(icon, el('span', 'guide-label'));
    item.addEventListener('click', () => { closeMenu(false); run(name); });
    item.addEventListener('focus', () => lookAt(item));
    item.addEventListener('blur', () => lookAt(null));
    const blob = el('span', 'guide-blob');
    blob.style.setProperty('--k', index + 1);
    goo.append(blob);
    menu.append(item);
    return item;
  });

  let open = false;
  function openMenu() {
    if (open) return;
    endTour(false);
    actions.closeChat?.();
    open = true;
    root.classList.add('menu-open');
    button.setAttribute('aria-expanded', 'true');
    menu.hidden = false;
    requestAnimationFrame(() => requestAnimationFrame(() => { if (open) root.classList.add('menu-shown'); }));
    visi.feel('curious', { hold: 2 });
    visi.accent('up-nod');
    items[0].focus({ preventScroll: true });
  }
  function closeMenu(focus = true) {
    if (!open) return;
    open = false;
    root.classList.remove('menu-shown');
    button.setAttribute('aria-expanded', 'false');
    const finish = () => { if (!open) { menu.hidden = true; root.classList.remove('menu-open'); render(); } };
    if (reduced()) finish(); else setTimeout(finish, 420);
    lookAt(null);
    if (focus) button.focus({ preventScroll: true });
  }
  // Travel: Visi moves from its resting place to wherever it is needed. `at` is the guide's current offset.
  const REST = 'ragify-visi-rest';
  const EDGE = 10;
  let at = { x: 0, y: 0 };
  // A place the user dragged Visi to wins; otherwise Visi sits on top of the chat bar, at its right end.
  let saved = (() => { try { return JSON.parse(localStorage.getItem(REST)); } catch (_) { return null; } })();
  function restAt() {
    if (saved) return saved;
    const bar = document.getElementById('query-form');
    const shown = bar && bar.offsetParent;
    const box = shown && bar.getBoundingClientRect();
    const b = base();
    // Wide screens: at the right edge, feet level with the chat bar. Narrow ones: on the chat bar's right end.
    if (innerWidth > 900) return { x: innerWidth - EDGE - b.s - b.x, y: (shown ? box.bottom : innerHeight - 20) - b.s - b.y };
    if (!shown) return { x: 0, y: 0 };
    return { x: box.right - b.s - 16 - b.x, y: box.top - b.s + 26 - b.y };
  }
  let resting = true;
  let where = () => place(restAt());
  // The guide's untransformed corner: its fixed container plus its offset inside it.
  function base() {
    const box = root.offsetParent.getBoundingClientRect();
    return { x: box.left + root.offsetLeft, y: box.top + root.offsetTop, s: root.offsetWidth };
  }
  function place(next) {
    const b = base();
    at = {
      x: Math.min(Math.max(next.x, EDGE - b.x), innerWidth - EDGE - b.s - b.x),
      y: Math.min(Math.max(next.y, EDGE - b.y), innerHeight - EDGE - b.s - b.y),
    };
    root.style.transform = `translate(${at.x}px, ${at.y}px)`;
    const x = b.x + at.x;
    const y = b.y + at.y;
    // Near the right edge, the bubble anchors right and the menu's labels (and a side menu) go left. Scales with Visi's size.
    root.classList.toggle('end', x + b.s * 0.78 + 230 > innerWidth);
    root.classList.toggle('bubble-below', y < (bubble.offsetHeight || 110) + 20);
    // The menu opens above Visi's head, else below its feet; a tall Visi on a short screen has room for neither, so it opens beside it.
    const need = 8 + 46 + (ITEMS.length - 1) * 56 + EDGE;
    const up = y >= need;
    const down = innerHeight - (y + b.s) >= need;
    root.classList.toggle('menu-down', !up && down);
    root.classList.toggle('menu-side', !up && !down);
  }
  /** Moves Visi next to `target`, on the first side with room, and has it look there. */
  // shift: how far the target still has to slide (the documents drawer), so Visi heads for where it will be.
  function goTo(target, shift = 0) {
    const r = target.getBoundingClientRect();
    const box = { left: r.left + shift, right: r.right + shift, top: r.top, bottom: r.bottom, width: r.width, height: r.height };
    const b = base();
    const s = b.s;
    const gap = 12;
    const midY = box.top + box.height / 2 - s / 2;
    const midX = box.left + box.width / 2 - s / 2;
    const sides = [
      { x: box.right + gap, y: midY }, { x: box.left - s - gap, y: midY },
      { x: midX, y: box.bottom + gap }, { x: midX, y: box.top - s - gap },
    ];
    const fits = o => o.x >= EDGE && o.y >= EDGE && o.x + s <= innerWidth - EDGE && o.y + s <= innerHeight - EDGE;
    const spotAt = sides.find(fits) || sides[0];
    where = () => goTo(target);
    resting = false;
    place({ x: spotAt.x - b.x, y: spotAt.y - b.y });
    lookAt(target);
  }
  function goHome() { where = () => place(restAt()); resting = true; place(restAt()); }
  addEventListener('resize', () => where());
  // The chat bar moves when the view switches or the document list loads; follow it while resting there.
  const follow = () => { if (resting && !drag) where(); };
  new ResizeObserver(follow).observe(document.body);
  const askView = document.getElementById('ask-view');
  if (askView) new MutationObserver(follow).observe(askView, { attributes: true, attributeFilter: ['hidden'] });
  root.classList.add('dragging');
  place(restAt());
  requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove('dragging')));

  // Drag Visi anywhere; where it is dropped becomes its resting place.
  let drag = null;
  let dragged = false;
  button.addEventListener('pointerdown', event => {
    if (event.button !== 0) return;
    drag = { x: event.clientX, y: event.clientY, from: { ...at } };
    dragged = false;
    try { button.setPointerCapture(event.pointerId); } catch (_) { /* Capture is a nicety; dragging works without it. */ }
  });
  button.addEventListener('pointermove', event => {
    if (!drag) return;
    const dx = event.clientX - drag.x;
    const dy = event.clientY - drag.y;
    if (!dragged && Math.hypot(dx, dy) < 6) return;
    if (!dragged) { dragged = true; closeMenu(false); root.classList.add('dragging'); visi.feel('startled', { hold: 0.8 }); }
    place({ x: drag.from.x + dx, y: drag.from.y + dy });
  });
  const drop = () => {
    if (!drag) return;
    drag = null;
    root.classList.remove('dragging');
    if (!dragged) return;
    saved = { ...at };
    localStorage.setItem(REST, JSON.stringify(saved));
    resting = true;
    where = () => place(restAt());
    visi.accent('soft-nod');
  };
  button.addEventListener('pointerup', drop);
  button.addEventListener('pointercancel', drop);
  button.addEventListener('click', () => {
    if (dragged) { dragged = false; return; }
    open ? closeMenu() : openMenu();
  });
  document.addEventListener('pointerdown', event => { if (open && !root.contains(event.target)) closeMenu(false); });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (open) closeMenu();
    else if (talk && (spot || root.contains(document.activeElement))) { endTour(); button.focus({ preventScroll: true }); }
  });
  menu.addEventListener('keydown', event => {
    const step = { ArrowUp: 1, ArrowDown: -1 }[event.key];
    if (!step) return;
    event.preventDefault();
    const index = items.indexOf(document.activeElement);
    items[(index + step + items.length) % items.length].focus();
  });

  function run(name) {
    if (name === 'docs') actions.library(undefined, true);
    if (name === 'upload') actions.upload();
    if (name === 'lang') actions.lang();
    if (name === 'ask') { actions.library(false); actions.view('ask'); actions.focusQuestion(); }
    if (name === 'graph') actions.view('graph');
    if (name === 'chat') actions.chat();
    if (name === 'tour') startTour();
    if (name === 'research') {
      const on = actions.research();
      flash(on ? 'guide.research.on' : 'guide.research.off');
      visi.accent(on ? 'soft-nod' : 'tilt');
    }
  }

  // The bubble: a conversation (greeting, tour step, short note) wins over upload status while it lasts.
  let talk = null;
  const uploads = new Map();
  let hideTimer = 0;
  function say(next) { talk = next; render(); }
  function flash(key) {
    say({ key });
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => { if (talk?.key === key && !talk.buttons) say(null); }, 3500);
  }
  function render() {
    const busy = [...uploads.values()].some(item => item.state === 'busy');
    bubble.dataset.beam = busy && !talk ? 'on' : 'off';
    // Rebuilding the buttons must not drop keyboard focus out of the bubble.
    const focused = [...extra.children].indexOf(document.activeElement);
    extra.replaceChildren();
    let shown = !open;
    if (talk) {
      text.textContent = t(talk.key, talk.vars);
      if (talk.count) extra.append(el('span', 'guide-count', t('guide.stepCount', talk.count)));
      for (const [key, handler, primary] of talk.buttons || []) {
        const action = el('button', primary ? 'guide-button primary' : 'guide-button', t(key));
        action.type = 'button';
        action.addEventListener('click', handler);
        extra.append(action);
      }
    } else if (uploads.size) {
      const latest = [...uploads.values()].sort((a, b) => b.at - a.at)[0];
      const active = [...uploads.values()].filter(item => item.state === 'busy').length;
      text.textContent = `${latest.name}: ${latest.message ?? t(latest.key, latest.vars)}`;
      if (active > 1) extra.append(el('span', 'guide-count', t('guide.uploads', { count: active })));
      if (latest.state === 'busy' && latest.progress != null && latest.progress < 100) {
        const bar = el('span', 'guide-progress');
        bar.style.setProperty('--p', `${latest.progress}%`);
        extra.append(bar);
      }
      bubble.dataset.state = latest.state;
    } else shown = false;
    if (!talk) delete bubble.dataset.talk; else bubble.dataset.talk = 'true';
    bubble.hidden = !shown;
    if (focused >= 0) extra.children[focused]?.focus({ preventScroll: true });
    for (const item of items) item.querySelector('.guide-label').textContent = t(`guide.${item.dataset.guide}`);
    button.setAttribute('aria-label', t('guide.open'));
    menu.setAttribute('aria-label', t('guide.menu'));
  }

  /** info: { name, state: 'busy'|'done'|'failed', key, vars, message, progress } — the upload card's own wording. */
  function status(id, info) {
    const before = uploads.get(id)?.state;
    uploads.set(id, { ...info, at: Date.now() });
    const busy = [...uploads.values()].some(item => item.state === 'busy');
    if (!talk && !open) {
      // Visi goes to the upload card while files are in progress and comes back when they are done.
      const card = document.querySelector('#upload-list .upload-card');
      // Only beside a card that is on screen: the documents drawer may be closed.
      if (busy && card && getComputedStyle(card).visibility === 'visible') goTo(card);
      lookAt(bubble);
    }
    // Visi is shared with the answer flow: only take over the activity when it is free, and only give back what uploads set.
    if (busy && visi.state.activity === 'idle') visi.work();
    if (!busy && visi.state.activity === 'working') visi.idle();
    if (info.state !== before && info.state === 'done') { visi.feel('delighted', { hold: 2 }); visi.accent('soft-nod'); }
    if (info.state !== before && info.state === 'failed') { visi.feel('unsure', { hold: 3 }); visi.accent('shake'); }
    if (info.state !== 'busy') {
      setTimeout(() => {
        if (uploads.get(id)?.state !== info.state) return;
        uploads.delete(id);
        if (![...uploads.values()].length) { lookAt(null); if (!talk) goHome(); }
        render();
      }, 6000);
    }
    render();
  }

  // Tour: Visi walks to each part of the workspace in turn and explains it; the documents drawer opens for the first two stops.
  const STEPS = [
    ['#dropzone', 'guide.step.upload', null, true],
    ['#document-list', 'guide.step.library', element => (element.children.length ? element : document.getElementById('library-status')), true],
    ['#question-field', 'guide.step.question'],
    ['label[for="mode"]', 'guide.step.mode'],
    ['.guide-face', 'guide.step.me'],
  ];

  let spot = null;
  function light(element) {
    spot?.classList.remove('guide-spot');
    spot = element;
    if (!element) return;
    element.classList.add('guide-spot');
    element.scrollIntoView({ block: 'nearest', behavior: 'instant' });
  }
  function showStep(index) {
    const [selector, key, pick, drawer = false] = STEPS[index];
    actions.view('ask');
    actions.library(drawer, false);
    const found = document.querySelector(selector);
    const target = pick ? pick(found) : found;
    light(target === button ? null : target);
    // The open drawer rests 12px from the left edge; measure against that, not its position mid-slide.
    const drawerBox = target.closest('.library')?.getBoundingClientRect();
    if (target === button) { goHome(); lookAt(null); } else goTo(target, drawerBox ? 12 - drawerBox.left : 0);
    const last = index === STEPS.length - 1;
    say({
      key,
      count: { n: index + 1, total: STEPS.length },
      buttons: [
        [last ? 'guide.done' : 'guide.next', () => (last ? endTour() : showStep(index + 1)), true],
        ...(last ? [] : [['guide.skip', () => endTour()]]),
      ],
    });
    visi.accent(index % 2 ? 'tilt' : 'soft-nod');
    bubble.querySelector('.guide-button.primary')?.focus({ preventScroll: true });
  }
  function startTour() { root.classList.remove('pop'); visi.feel('delighted', { hold: 1.5 }); showStep(0); }
  function endTour(focus = true) {
    if (!talk) return;
    if (talk.count) actions.library(false);
    light(null);
    lookAt(null);
    say(null);
    goHome();
    root.classList.remove('pop');
    if (focus) button.focus({ preventScroll: true });
  }
  function greet() {
    if (localStorage.getItem(HIDE)) return;
    // Visi springs up from the floor, then the greeting appears above its head (timings in guide.css).
    root.classList.add('pop');
    setTimeout(() => {
      visi.feel('delighted', { hold: 2.5 });
      visi.accent('body-lift');
      setTimeout(() => visi.accent('up-nod'), 600);
    }, reduced() ? 0 : 700);
    say({
      key: 'guide.hello',
      buttons: [
        ['guide.start', startTour, true],
        ['guide.later', () => endTour()],
        ['guide.never', () => { localStorage.setItem(HIDE, '1'); endTour(); }],
      ],
    });
  }

  // Alive: while nothing else is going on, Visi glances around, shows a passing mood, or strolls a few steps and back.
  const IDLE_ACCENTS = ['glance', 'tilt', 'small-beat', 'look-away', 'soft-nod', 'eye-lead', 'body-lift'];
  const IDLE_MOODS = ['curious', 'warm', 'calm', 'delighted'];
  const pick = list => list[Math.floor(Math.random() * list.length)];
  let strolled = false;
  function live() {
    const free = !open && !talk && !drag && !uploads.size && visi.state.activity === 'idle' && document.visibilityState === 'visible';
    if (free && !reduced()) {
      const roll = Math.random();
      if (strolled && resting) { place(restAt()); strolled = false; visi.accent('soft-nod'); }
      else if (roll < 0.45) visi.accent(pick(IDLE_ACCENTS));
      else if (roll < 0.75) visi.feel(pick(IDLE_MOODS), { hold: 1.5 + Math.random() * 2 });
      else if (resting) {
        const home = restAt();
        place({ x: home.x - 20 - Math.random() * 60, y: home.y });
        strolled = true;
        visi.accent('lean-in');
      }
    }
    setTimeout(live, 3000 + Math.random() * 4500);
  }
  setTimeout(live, 2500);

  render();
  return { greet, tour: startTour, status, refresh: render };
}
