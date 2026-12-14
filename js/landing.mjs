// Home page: a hero orb that runs through the answer pipeline, one orb per step, one per retrieval mode.
import './story.mjs'; // registers the step titles and texts (story.s1.title ...)
import { addStrings, applyI18n, mountLangSwitch, t } from './i18n.mjs';
import { createOrb, mountOrbs } from './orb.mjs';
import { mountWaveLinks } from './fx.mjs';

addStrings({
  en: {
    'orbs.howLede': 'Each orb below is one step of the pipeline, moving the way the workspace orb moves while that step runs.',
    'orbs.pause': 'Pause the animation',
  },
  fr: {
    'orbs.howLede': 'Chaque orbe ci-dessous est une étape du pipeline et bouge comme l’orbe de l’espace de travail pendant cette étape.',
    'orbs.pause': 'Mettre l’animation en pause',
  },
});

// Pipeline step -> orb state. Steps 1–5 index documents, 6–10 answer a question.
export const STEP_STATES = ['reading', 'reading', 'embedding', 'embedding', 'linking',
  'listening', 'searching', 'linking', 'ranking', 'composing'];
const HERO_STEPS = [6, 7, 8, 9, 10];

function renderSteps() {
  for (const list of document.querySelectorAll('[data-steps]')) {
    const [from, to] = list.dataset.steps.split('-').map(Number);
    list.replaceChildren(...Array.from({ length: to - from + 1 }, (_, i) => {
      const n = from + i;
      const item = document.createElement('li');
      const canvas = document.createElement('canvas');
      canvas.dataset.orb = STEP_STATES[n - 1];
      canvas.dataset.dots = '120';
      canvas.setAttribute('aria-hidden', 'true');
      const title = document.createElement('h4');
      title.dataset.i18n = `story.s${n}.title`;
      const text = document.createElement('p');
      text.dataset.i18n = `story.s${n}.text`;
      item.append(canvas, title, text);
      return item;
    }));
  }
}

function heroLoop() {
  const canvas = document.querySelector('[data-hero-orb]');
  const orb = createOrb(canvas, { state: 'listening', dots: 380 });
  const name = document.querySelector('[data-hero-step]');
  const text = document.querySelector('[data-hero-text]');
  const pause = document.querySelector('[data-hero-pause]');
  let index = 0;
  let timer = 0;
  const show = () => {
    const n = HERO_STEPS[index];
    orb.setState(STEP_STATES[n - 1]);
    name.textContent = `${n}. ${t(`story.s${n}.title`)}`;
    text.textContent = t(`story.s${n}.text`);
  };
  const tick = () => { index = (index + 1) % HERO_STEPS.length; show(); };
  const play = () => { clearInterval(timer); timer = setInterval(tick, 4200); pause.setAttribute('aria-pressed', 'false'); };
  const stop = () => { clearInterval(timer); timer = 0; pause.setAttribute('aria-pressed', 'true'); };
  pause.addEventListener('click', () => (timer ? stop() : play()));
  document.addEventListener('langchange', show);
  show();
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) play(); else stop();
}

renderSteps();
applyI18n();
mountLangSwitch(document.querySelector('[data-lang-switch]'));
mountOrbs(document);
heroLoop();
mountWaveLinks();
const brand = document.querySelector('.brand');
brand.addEventListener('pointerenter', () => brand.querySelector('canvas').orb?.setState('searching'));
brand.addEventListener('pointerleave', () => brand.querySelector('canvas').orb?.setState('brand'));
