// Visi, the workspace guide: one shared face, drawn on any number of canvases.
// The vendored core (js/vendor/visi, MIT, visi-react 0.2.0) is plain JavaScript; this replaces its React wrapper.
import { createVisi } from './vendor/visi/state.js';
import { mount } from './vendor/visi/render.js';
import { createOrb } from './orb.mjs';

const REDUCED = matchMedia('(prefers-reduced-motion: reduce)');

// Warm slate and dusty blue, with different warmth for Hassan's expressions.
const GRAPHITE = '#273446';
const FEELINGS = {
  calm: ['#dde8f1', '#94a6bb', GRAPHITE],
  warm: ['#e1edf7', '#7ca6cd', GRAPHITE],
  curious: ['#e4edf5', '#7997b5', GRAPHITE],
  delighted: ['#e6f3ff', '#83b0da', GRAPHITE],
  unsure: ['#d5e1ec', '#889db4', GRAPHITE],
  startled: ['#eff7ff', '#9bbfe0', GRAPHITE],
  angry: ['#eacbd4', '#a85c76', GRAPHITE],
  deflated: ['#c5cfda', '#75849a', GRAPHITE],
  docile: ['#dce8f2', '#829cb6', GRAPHITE],
  disdainful: ['#cbd7e4', '#7a8da4', GRAPHITE],
  neutral: ['#dce6ef', '#95a8bd', GRAPHITE],
};
export const visi = createVisi({ figure: 'visitor', restingMood: 'warm', ballWhileWorking: false, colours: { tint: '#aa6b82', feelings: FEELINGS } });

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
