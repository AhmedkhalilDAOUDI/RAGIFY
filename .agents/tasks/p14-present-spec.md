# p14: complete design directions (How it works + Present), shared specification

The owner compared the p13 landing variants and found they stop at the first screen: every variant reuses the
same canvas story. p14 makes each variant a complete direction. The "How it works" section and full-screen
Present mode must carry the hero's own visual language (layout, typography, materials) and have their own
step-by-step animation that explains the pipeline. A palette swap of the shared canvas, or the same shared
animation in other colours, does not count.

Read first: `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p13-variants-spec.md` (still applies, except where this file changes it),
your variant's current folder, and `RAG/CODE/frontend/js/story.mjs` (data + controller).

## What stays exactly the same
- The ten steps, in this order, with the same technical meaning and the existing captions
  (`story.s1.title` .. `story.s10.text`, `story.s0.text`, `story.label`, `story.phase1`, `story.phase2`):
  1 Upload (text extracted; scanned page read with OCR) · 2 Split (passages keep document, heading, page)
  · 3 Embed (each passage becomes a vector; same topic lands close) · 4 Index (vector index + BM25 keyword index)
  · 5 Link (entities and relations, each fact linked to its passage: knowledge graph) · 6 Ask (question embedded
  into the same space) · 7 Search (nearest in meaning + keyword matches, merged by rank fusion) · 8 Expand
  (graph walk reaches the contract clause no search found) · 9 Rerank (reranker scores candidates, keeps the best:
  three here, eight by default) · 10 Answer (written only from kept passages, each sentence cited; a citation
  leads back to its passage).
- The worked example and every value in it come from `example(lang)` in `js/story.mjs`: `data.text.docs`,
  `data.chunks` (12 passages with `doc`, `page`, `text`), `data.text.question`, `data.text.terms`,
  `data.dense`, `data.sparseRank`, `data.hybrid`, `data.fusion` (hybrid + graph), `GRAPH` (the graph-only
  passage, index 6), `PATH` (passage 1 -> entities -> passage 6), `data.entities`, `data.relations`,
  `RERANK` (illustrative scores; label them as the example's reranker scores, never as accuracy or confidence),
  `data.kept`, `data.text.answer` (sentences with citation numbers 1..3), `data.text.l` and `data.text.notes`
  (short labels, EN and FR). Do not invent numbers, passages, features, benchmark results or timings.
- Navigation: keep the controller in `story.mjs`. Keep the markup it needs (`.hero` track 1000vh >
  `.hero-pin` sticky > `.story` with step buttons `data-step` 1..10, captions `article[data-step]` 0..10,
  `.present-bar` with `[data-present-prev]`, `[data-present-next]`, `[data-present-exit]`,
  `[data-present-count]`), the `[data-present]` button, `[data-story-start]`, keyboard (arrows, space, Enter,
  Home, End, Escape), and `body.presenting` full-screen rules. You may restyle and re-lay-out all of it.
- English/French via `js/i18n.mjs` (new strings for both languages with `addStrings`), logo, Open workspace
  = link to `/#workspace`, no sign-in anywhere, no external requests, no web fonts, no libraries, no build step.
- The hero you already have stays as it is (small fixes allowed). Write only inside your variant folder.

## What you build
Your own renderer for the story, driven by the shared controller:

```js
import { initStory, example, GRAPH, PATH, RERANK, STAGE_COUNT } from '../../js/story.mjs';
initStory(document.querySelector('#story-stage'), {
  render: ({ p, stage, local, now, lang, data, reduced, presenting, el }) => { /* draw */ },
  resize: bounds => { /* optional: re-measure */ },
});
```
- `stage` is 0..10 (0 = intro); `local` is 0..1, how far that stage has played (scroll position, or the
  step's own clock in Present). `p` is overall progress 0..1. `now` is a timestamp (0 under reduced motion).
  `data` is `example(lang)`; re-render text when `lang` changes. `presenting` is true in Present mode.
- `el` can be any element (DOM, inline SVG or a canvas you own). Prefer DOM/SVG with CSS transforms driven by
  `stage`/`local` (set CSS custom properties or classes; keep it cheap: transform/opacity, no layout thrash).
- Drive the animation from `stage` and `local` so scrolling scrubs it forwards and backwards, and Present plays
  each step on its clock. Do not run separate timers that ignore the controller.
- Each step must visibly show what happens in that step with the example's real data: a document becomes
  passages, passages become vectors/points, search surfaces evidence, the graph reaches the extra passage,
  reranking reorders and drops, and the citation leads back to the exact passage. A reader who never saw the
  original canvas must understand the pipeline from your scene plus the caption.
- Present mode: a full-screen layout in your variant's language (not the generic layout), with the caption,
  step count, prev/next/exit visible and usable by mouse, touch and keyboard.
- Reduced motion (`prefers-reduced-motion: reduce`): no movement at all; each step shows its finished state
  (`local` arrives as ~1). Every step must still make sense as a still picture.
- Mobile 360-430 px: the scene and captions fit without horizontal scroll; Present works.
- Accessibility: the scene has a text alternative (`role="img"` + `aria-label` from `story.art`, or real text
  nodes); visible focus; contrast; decorative layers `aria-hidden`.

## Done means (the reviewer will check all of these in a real browser)
- Desktop 1440x900 and mobile 390x844: hero, every step 0..10 by scroll, no console errors, no horizontal scroll.
- Present: enter, next/back by buttons and keys, Home/End, Escape exits, count updates, FR switch while
  presenting works.
- Reduced motion: every step's still state is complete and readable.
- `node --test RAG/CODE/frontend/tests/` passes. Nothing outside your folder changed.
- `NOTES.md` updated: the motion language you chose, step by step (one line per step), and what you did not verify.
