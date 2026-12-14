// Soft interface tones made with Web Audio, on by default, muted from the header.
// Browsers keep audio silent until a user gesture, so the context is created on the first one.
const STORE = 'ragify-sound';
let ctx = null;
let on = (() => { try { return localStorage.getItem(STORE) !== 'off'; } catch { return true; } })();

function unlock() {
  if (!ctx) {
    const Ctx = globalThis.AudioContext || globalThis.webkitAudioContext;
    if (!Ctx) return;
    ctx = new Ctx();
  }
  if (ctx.state === 'suspended') ctx.resume();
}
for (const type of ['pointerdown', 'keydown', 'drop']) addEventListener(type, unlock, { capture: true, passive: true });

// Each tone: [frequency Hz, start s, length s].
const TONES = {
  absorb: [[520, 0, 0.12], [780, 0.06, 0.16]],
  ready: [[660, 0, 0.22], [990, 0.11, 0.32]],
  failed: [[330, 0, 0.26], [262, 0.12, 0.34]],
};

export function play(name) {
  if (!on || !ctx || ctx.state !== 'running' || !TONES[name]) return;
  const now = ctx.currentTime;
  for (const [freq, start, length] of TONES[name]) {
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = 'sine';
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0, now + start);
    gain.gain.linearRampToValueAtTime(0.06, now + start + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + start + length);
    osc.connect(gain).connect(ctx.destination);
    osc.start(now + start);
    osc.stop(now + start + length + 0.02);
  }
}

export const soundOn = () => on;
export function setSound(next) {
  on = next;
  try { localStorage.setItem(STORE, on ? 'on' : 'off'); } catch { /* storage unavailable */ }
}
