// Visi, the workspace guide: one shared face, drawn on any number of canvases.
// The vendored core (js/vendor/visi, MIT, visi-react 0.2.0) is plain JavaScript; this replaces its React wrapper.
import { createVisi } from './vendor/visi/state.js';
import { mount } from './vendor/visi/render.js';
import { createOrb } from './orb.mjs';

const REDUCED = matchMedia('(prefers-reduced-motion: reduce)');

// Tinted towards the orb palette's blue. No ball while working: Visi keeps a face so it can look at the status bubble.
// Each feeling runs from a light head to the interface's own navy, so Visi's body fades into the page.
// The hues are the workspace's step colours (css/orbs.css): blue, violet, teal, green, amber, coral.
const NAVY = '#16203a';
const FEELINGS = {
  calm: ['#dbe5ff', '#8eb0ff', NAVY],
  warm: ['#e4ddff', '#aa96ff', NAVY],
  curious: ['#d4f5ee', '#68dcc8', NAVY],
  delighted: ['#ddf6e4', '#86e2a0', NAVY],
  unsure: ['#fbecc8', '#f6c468', NAVY],
  startled: ['#f4f7ff', '#8eb0ff', NAVY],
  angry: ['#ffd8d1', '#ff8a7a', NAVY],
  deflated: ['#c3cbe0', '#6b7a99', NAVY],
  docile: ['#dbe5ff', '#aa96ff', NAVY],
  disdainful: ['#d0d6e6', '#8a96b4', NAVY],
  neutral: ['#dfe5f2', '#9fb0d0', NAVY],
};
export const visi = createVisi({ figure: 'visitor', restingMood: 'warm', ballWhileWorking: false, colours: { tint: '#8eb0ff', feelings: FEELINGS } });

const faces = new Set();

/** Draws Visi on `canvas`. Returns { look(element|null), destroy() }. Without WebGL the canvas shows a particle orb instead. */
export function mountVisi(canvas) {
  let target;
  const options = () => ({ target: target ? { current: target } : undefined, still: REDUCED.matches });
  let drawn;
  try {
    drawn = mount(canvas, visi, options());
  } catch (error) {
    console.error(error);
    const orb = createOrb(canvas, { state: 'brand', dots: 90 });
    return { look() {}, destroy() { orb.destroy?.(); } };
  }
  const face = {
    look(element) { target = element || undefined; drawn.update(options()); },
    destroy() { drawn.destroy(); faces.delete(face); },
    sync() { drawn.update(options()); },
  };
  faces.add(face);
  return face;
}

/** Points every face at `element` (null looks back at the viewer). */
export const lookAt = element => faces.forEach(face => face.look(element));
REDUCED.addEventListener('change', () => faces.forEach(face => face.sync()));
