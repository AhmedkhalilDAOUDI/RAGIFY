# p13 variant: claude-vasari-shelf

Build the landing-page variant `RAG/CODE/frontend/variants/claude-vasari-shelf/` in the style of the reference
template `vasari-shelf` described below. Follow the shared specification exactly. Make it excellent: a distinctive,
finished page a jury would remember, not a reskin. Check your page renders (headless Chrome if available,
otherwise reason carefully) and that `node --test RAG/CODE/frontend/tests/` still passes.

## The reference template
Light, warm paper background. A full-width row of tall narrow spines (books or cassette spines) standing side
by side across the screen, each with a vertical title and a small emblem. One item is pulled out and shown
face-on in the centre, larger, with its title and a one-line caption underneath. Small left/right arrows and
a row of small filter tabs above. Centred small brand mark at the top. Collector, catalogue feel.
For RAGIFY: spines are documents in the library; the featured one is the document an answer cites.

# p13 landing-page variants: shared specification

The owner wants to compare the RAGIFY landing page redesigned in the style of six reference templates, each
built independently by two agents, and then pick one. Each variant is a self-contained static page.

## Where a variant lives
`RAG/CODE/frontend/variants/<agent>-<template>/` with exactly:
- `index.html`: the full landing page (header, hero, story section, retrieval modes, closing call to action,
  footer). No workspace markup.
- `style.css`: all styles for this page. Do not link or edit `../../css/style.css`; copy what you need.
- `variant.mjs` (module): page behaviour.
`<agent>` is `codex` or `claude`. `<template>` is one of: `book-library`, `facet-glass`, `vasari-shelf`,
`sky-tear`, `vhs-archive`, `coastal-cards`. Write nothing outside your own variant folder.

## What every variant must keep
- Content and facts from the current site (`RAG/CODE/frontend/index.html`, `js/i18n.mjs`): headline
  "Ask your documents. Check every answer against its source.", the lede, the six retrieval modes with their
  descriptions, the programme line in the footer. Do not invent features, numbers, customers or claims.
- The scroll story: reuse the existing canvas module unchanged. Markup it needs (copy from the current
  index.html): the `.hero` track > `.hero-pin` > `.story` (steps buttons `data-step` 1..10, captions
  `article[data-step]` 0..10), `.present-bar`, `.hero-art` > `canvas#hero-canvas`. Import with
  `import { initStory } from '../../js/story.mjs'` and call `initStory(document.getElementById('hero-canvas'))`.
  The canvas draws dark text and coloured shapes on a transparent background, so it must sit on a light
  surface (#f5f7fb or white), even in a dark variant. The `.hero` track needs `height: 1000vh` and the
  `.hero-pin` must be `position: sticky` (copy those rules and the presentation-mode rules under
  `body.presenting` from `css/style.css`). A "Present" button with `data-present` starts presentation mode.
- English/French: `import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs'`.
  Use `data-i18n` keys that already exist; register any new strings for both languages with `addStrings`.
  Include the EN/FR switch (`[data-lang-switch]` with `button[data-lang]`). Call
  `document.documentElement.lang = getLang(); applyI18n(); mountLangSwitch(...)`.
- Logo: `<svg class="brand-mark" data-logo viewBox="0 0 24 24">` and `import { mountLogo } from '../../js/logo.mjs'`.
- "Open workspace" is a link to `/#workspace` (the app opens the workspace directly; there is no sign-in).
  There is no Sign in button anywhere.
- Accessibility: semantic landmarks, visible keyboard focus, sufficient contrast, decorative elements
  `aria-hidden`, `prefers-reduced-motion: reduce` removes non-essential motion (the story module already
  handles itself). Works from 360 px to 1920 px wide.
- No external requests: no CDN, no web fonts, no remote images, no libraries. System font stacks only.
  Imagery must be drawn with CSS, SVG or canvas. No copyrighted art, logos or text from the templates.
- No build step. Plain ES modules. No console errors.

## What changes
The hero and the overall look (palette, type scale, surfaces, motion) follow the assigned template, adapted
to RAGIFY's subject: documents, passages, citations, a knowledge graph. Take the template's structure and
mood, not its content. The current site's colours (coral #f0643f, violet #7b5cff, teal #0f9f94,
marker #ffd84d, blue #2f5bea, ink #111a36) may be reused or replaced to fit the template.

## Done means
- The page loads at `http://127.0.0.1:8767/variants/<agent>-<template>/` with no console errors.
- Hero, story (scroll through all ten steps), modes, footer, EN/FR switch and Present all work.
- A short `NOTES.md` in the folder: what you took from the template, what you adapted, anything unfinished.
