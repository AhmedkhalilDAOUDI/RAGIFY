# p14 review, round 1 (reviewer rendered your page in Chrome at 1440x900 and 390x844)

## What every Codex build got wrong (fix this first)
The controller wiring, steps, Present, FR and reduced motion work. But most scenes render as tables of text:
columns of small passage boxes with full sentences, at 9-11 px. They read like a dashboard, not like the hero's
world, and the motion is barely visible because only box contents change. The owner asked for complete design
directions whose movement explains the pipeline. Rework the scene so that:

1. Each step is a picture first. Draw objects in the hero's material (paper cut-outs, glass shards, spines,
   cassettes, cards) as shapes with short labels: document name, `#n p.x`, entity names, scores. Show full
   passage sentences only where the sentence is the point (step 2 for one passage zoomed, step 8 the clause,
   step 10 the three cited passages), and then at >= 15 px.
2. Keep at most ~12 small labels plus one emphasised object per step. Everything else is shape, colour, position.
3. Motion carries the change between steps: objects that persist across steps keep their identity and move
   (transform/opacity transitions keyed on `stage`, eased by `local`), rather than the scene being replaced.
   Use one persistent set of 12 passage objects for steps 2-10 and move them: split out of their document,
   group by topic, line up in an index, light up on search, the clause arrives on the graph path, rerank
   reorders and drops, the three kept ones attach to the answer's citations.
4. Use the hero's palette and type. Present mode should look like the hero, full-bleed, with the caption large.
5. Text >= 12 px everywhere in the scene on desktop, >= 11 px on mobile; no text under or behind other objects.

## Per build
- codex-sky-tear: the scenes are lists of cards on blue; the collage strata and the parting cloud curtains are
  not visible. Make the cut-outs large, layered, overlapping like a collage, pinned; the clouds should visibly
  part between steps.
- codex-facet-glass: it lost the hero's dark faceted look: three pale columns of text. Use the dark field with
  lit glass panes; panes slide sideways and stack like lens elements; the question is a light path that passes
  through aligned panes; rerank fogs/clears panes. Keep text on light chips for contrast.
- codex-vasari-shelf: good direction (ladder, slots, ledger). The ladder covers passage text in steps 5, 6, 8,
  10 - move the ladder beside the active slot, never over text. Spines filing into slots should be visibly animated.
- codex-vhs-archive: broken. `ReferenceError: STAGE_COUNT is not defined` at variant.mjs:172 during initStory,
  so the story never renders (blank grey) and steps never sync. Import it, then build the filmstrip scene.
- codex-coastal-cards: clean, but it is a grid of text cards. Make it a table where cards are visibly dealt
  into piles (documents, then topic piles), shuffled into candidate stacks, squared into a ranked hand. Also:
  the hero's `card-breathe` animation keeps running under prefers-reduced-motion (infinite); stop it.

## New variants (all: apply the common section above; your heroes are good, the steps are tables of text)
- codex-book-library: step scenes are lists of passage rows on a white sheet. Make it a card catalogue: cards that
  flip (rotateX) to show the passage back, drawers, rows re-sorting with FLIP transitions. One tab stop has no
  visible focus outline (11/12): give every focusable element a :focus-visible outline.
- codex-paper-cupboard: broken visually. The cabinet doors stay closed in every step (two green panels fill the
  scene), so nothing inside is visible. Doors open at step 1 and stay open; folders lift out, narrow to chunks.
- codex-transform-data: legible but a table. Show the lab as a before/after transformation: raw text block on the
  left, normalised passages emerging, metadata chips attaching, a ranking column reordering; keep it technical.
- codex-sun-timeline: the timeline is good structure but each step is a list. Draw milestones on the timeline with
  the artefact each one produces (passage, vector, index entry, entity, candidate, citation) as objects; the sun
  marker travels along. Also: after End then 5 x ArrowLeft, the count read 7/10 instead of 5/10 on desktop
  (prev pressed during a step's animation should still go back one step; check you do not intercept keys).
- codex-paper-craft: show the sheet unfolding along passage boundaries (fold lines, panels hinging open), then
  slips folding into an ordered stack; now it is rows of text.
- codex-box-set: open the case visibly (lid hinge), volumes slide out, inserts slide out numbered; now it is a grid.
- codex-infinity-zoom: the zoom is not visible: each step is a small card on white. Use real scale transforms
  between levels (corpus -> document -> paragraph -> sentence -> back out), full-bleed, the dark hero palette.
- codex-forge-gate: gates are thin strips beside a list. Make the gate the main object: it opens when the
  stage's artefact is produced, revealing that artefact large.
- codex-ai-workflow: broken. An extra `</div>` closes `.hero-pin` before `.present-bar`, so `.hero-art` and
  `#story-stage` sit outside `.hero-pin`: the controller cannot sync steps (stage never set, Present count empty,
  reduced-motion step clicks do nothing). Fix the nesting so `.story`, `.present-bar` and `.hero-art` are all inside
  `.hero-pin`. Then draw the swimlanes as lanes with a token travelling through stages, not lists.
- codex-halftone-faq: the printed FAQ feel is there in the hero; the steps lost it. Keep halftone dots resolving into
  text, the source flap opening, and the expand/collapse interaction usable by keyboard and touch.
