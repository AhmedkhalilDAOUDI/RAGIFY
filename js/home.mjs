// Landing page: a hero orb, the MORE film of the ten steps, and links that carry the orb into the workspace.
import { addStrings, applyI18n, getLang, mountLangSwitch, t } from './i18n.mjs';
import './i18n-workspace.mjs';
import './i18n-app.mjs';
import { mountOrbs } from './orb.mjs';
import { initMore } from './more.mjs';
import { mountHeroWords } from './hero-words.mjs';
import { createLivingOrb } from './living-orb.mjs';
import { prefetch, warpIn, warpOut } from './warp.mjs';

// Pipeline step -> orb state. Steps 1–5 index a document once, 6–10 run for every question.
export const STEPS = [
  ['read', 'reading'], ['split', 'splitting'], ['embed', 'embedding'], ['index', 'indexing'], ['link', 'linking'],
  ['ask', 'listening'], ['search', 'searching'], ['expand', 'linking'], ['rerank', 'ranking'], ['write', 'composing'],
];


export const homeStrings = {
  en: {
    'home.meta': 'RAGIFY answers questions about your documents and cites the exact passages it used.',
    'home.sections': 'Sections',
    'home.start': 'Start asking',
    'home.title.ask': 'Ask', 'home.title.mid': ' once, see ', 'home.title.more': 'more', 'home.title.end': '.',
    'home.step.read': 'Read', 'home.step.read.text': 'Opens PDF, Word, Markdown and text files and extracts their text.',
    'home.step.split': 'Split', 'home.step.split.text': 'Cuts each file into passages that keep their document, section and page.',
    'home.step.embed': 'Embed', 'home.step.embed.text': 'Turns every passage into a vector, so passages about the same thing sit close together.',
    'home.step.index': 'Index', 'home.step.index.text': 'Stores the vectors for search by meaning and the words for search by keyword.',
    'home.step.link': 'Link', 'home.step.link.text': 'Names the entities in each passage and the relations between them, building a knowledge graph.',
    'home.step.ask': 'Ask', 'home.step.ask.text': 'You type a question in plain language.',
    'home.step.search': 'Search', 'home.step.search.text': 'Finds the passages closest in meaning and those sharing your words, then merges both lists.',
    'home.step.expand': 'Expand', 'home.step.expand.text': 'Follows the knowledge graph to related passages a search alone would miss.',
    'home.step.rerank': 'Rerank', 'home.step.rerank.text': 'Scores every candidate against your question and keeps the best eight.',
    'home.step.write': 'Write', 'home.step.write.text': 'Writes the answer from those passages only, with a numbered citation for each.',
    
    
    
  },
  fr: {
    'home.meta': 'RAGIFY répond aux questions sur vos documents et cite les passages exacts qu’il a utilisés.',
    'home.sections': 'Sections',
    'home.start': 'Poser une question',
    'home.title.ask': 'Demandez', 'home.title.mid': ' une fois, voyez ', 'home.title.more': 'plus', 'home.title.end': '.',
    'home.step.read': 'Lire', 'home.step.read.text': 'Ouvre les fichiers PDF, Word, Markdown et texte et en extrait le texte.',
    'home.step.split': 'Découper', 'home.step.split.text': 'Découpe chaque fichier en passages qui gardent leur document, leur section et leur page.',
    'home.step.embed': 'Vectoriser', 'home.step.embed.text': 'Transforme chaque passage en vecteur : les passages qui parlent de la même chose se retrouvent proches.',
    'home.step.index': 'Indexer', 'home.step.index.text': 'Stocke les vecteurs pour chercher par le sens et les mots pour chercher par mot-clé.',
    'home.step.link': 'Relier', 'home.step.link.text': 'Nomme les entités de chaque passage et leurs relations, pour construire un graphe de connaissances.',
    'home.step.ask': 'Demander', 'home.step.ask.text': 'Vous tapez une question en langage courant.',
    'home.step.search': 'Rechercher', 'home.step.search.text': 'Trouve les passages les plus proches par le sens et ceux qui partagent vos mots, puis fusionne les deux listes.',
    'home.step.expand': 'Étendre', 'home.step.expand.text': 'Suit le graphe de connaissances vers des passages liés qu’une recherche seule manquerait.',
    'home.step.rerank': 'Reclasser', 'home.step.rerank.text': 'Note chaque candidat par rapport à la question et garde les huit meilleurs.',
    'home.step.write': 'Rédiger', 'home.step.write.text': 'Rédige la réponse à partir de ces seuls passages, avec une citation numérotée pour chacun.',
    
    
    
  },
};
addStrings(homeStrings);

if (globalThis.document) {
  document.documentElement.lang = getLang();
  applyI18n();
  mountLangSwitch(document.querySelector('.lang'));
  mountOrbs(document);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Hero: the orb runs through the answering steps.
  const heroCanvas = document.querySelector('.hero-orb');
  const hero = createLivingOrb(heroCanvas, { dots: Math.min(innerWidth, innerHeight) < 700 ? 600 : 900 });
  const heroLine = document.querySelector('.hero-step');
  // Every step in the order MORE plays them, from upload to the written answer.
  const heroSteps = [['upload', 'listening'], ...STEPS, ['done', 'done']];
  let h = 0;
  const showHero = () => {
    const [key, state] = heroSteps[h];
    hero.setState(state);
    heroLine.textContent = key === 'done' ? t('app.done') : t(`home.step.${key}`);
  };
  showHero();
  if (!reduced) setInterval(() => { h = (h + 1) % heroSteps.length; showHero(); }, 2600);

  if (!reduced) mountHeroWords(document.querySelector('.hero'), heroCanvas);
  initMore({ from: heroCanvas });
  document.addEventListener('langchange', showHero);

  // Ask: dive into the orb and travel through its particles to the workspace (js/warp.mjs).
  for (const link of document.querySelectorAll('[data-start]')) {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.button) return;
      event.preventDefault();
      warpOut(link.closest('.more') ? null : heroCanvas, link.href);
    });
  }
  warpIn(heroCanvas);
  const ws = document.querySelector('[data-start]')?.href;
  if (ws && new URL(ws).origin === location.origin) {
    prefetch([ws, ...['css/demo-banner.css', 'js/workspace.mjs', 'js/api.mjs', 'js/sse.mjs', 'js/citations.mjs', 'js/research.mjs',
      'js/sound.mjs', 'js/workspace-logic.mjs', 'js/graph-orbs.mjs'].map(f => new URL(`/${f}`, location.origin).href)]);
  }
}
