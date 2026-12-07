# Codex result: p14-codex-data-signal

## Codex final message
## Handoff: p14-codex-data-signal

Built the complete landing page in [codex-data-signal](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p14-codex-data-signal/RAG/CODE/frontend/variants/codex-data-signal/index.html). Its story uses twelve persistent passage tiles that move through the ten steps, ending with the cited answer and all three source passages. [NOTES.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p14-codex-data-signal/RAG/CODE/frontend/variants/codex-data-signal/NOTES.md) records the motion for each step.

**Files changed:** `index.html`, `style.css`, `variant.mjs`, `NOTES.md`, all inside the assigned folder. No commit was made.

**Checks:** `node --check` passed; `node --test RAG/CODE/frontend/tests/` passed all 13 tests. A static markup check confirmed captions 0–10 and that `.story`, `.hero-art`, and `.present-bar` sit inside `.hero-pin`.

**Open issue:** Browser rendering and touch behavior remain unverified in this sandbox; the reviewer should check mobile text fit and overlap in Present mode.

Codex session ID: 01a23a62-809a-7d93-a2d2-3efc862fe7af
Resume in Codex: codex resume 01a23a62-809a-7d93-a2d2-3efc862fe7af

## Diff vs main
```diff
 RAG/CODE/frontend/js/story.mjs                     |  26 +-
 RAG/CODE/frontend/tests/logic.test.mjs             |  11 +
 .../variants/claude-coastal-cards/NOTES.md         |  23 +
 .../variants/claude-coastal-cards/index.html       | 116 +++
 .../variants/claude-coastal-cards/style.css        | 917 ++++++++++++++++++++
 .../variants/claude-coastal-cards/variant.mjs      |  76 ++
 .../frontend/variants/claude-facet-glass/NOTES.md  |  34 +
 .../variants/claude-facet-glass/index.html         | 260 ++++++
 .../frontend/variants/claude-facet-glass/style.css | 943 +++++++++++++++++++++
 .../variants/claude-facet-glass/variant.mjs        |  68 ++
 .../frontend/variants/claude-sky-tear/NOTES.md     |  22 +
 .../frontend/variants/claude-sky-tear/index.html   | 237 ++++++
 .../frontend/variants/claude-sky-tear/style.css    | 681 +++++++++++++++
 .../frontend/variants/claude-sky-tear/variant.mjs  | 219 +++++
 .../frontend/variants/claude-vasari-shelf/NOTES.md |  23 +
 .../variants/claude-vasari-shelf/index.html        | 142 ++++
 .../variants/claude-vasari-shelf/style.css         | 840 ++++++++++++++++++
 .../variants/claude-vasari-shelf/variant.mjs       | 199 +++++
 .../frontend/variants/claude-vhs-archive/NOTES.md  |  19 +
 .../variants/claude-vhs-archive/index.html         | 145 ++++
 .../frontend/variants/claude-vhs-archive/style.css | 849 +++++++++++++++++++
 .../variants/claude-vhs-archive/variant.mjs        | 100 +++
 .../frontend/variants/codex-book-library/NOTES.md  |   7 +
 .../variants/codex-book-library/index.html         | 107 +++
 .../frontend/variants/codex-book-library/style.css |  12 +
 .../variants/codex-book-library/variant.mjs        |  58 ++
 .../frontend/variants/codex-coastal-cards/NOTES.md |  17 +
 .../variants/codex-coastal-cards/index.html        | 100 +++
 .../variants/codex-coastal-cards/style.css         |  83 ++
 .../variants/codex-coastal-cards/variant.mjs       | 128 +++
 .../frontend/variants/codex-data-signal/NOTES.md   |  17 +
 .../frontend/variants/codex-data-signal/index.html |  28 +
 .../frontend/variants/codex-data-signal/style.css  |  81 ++
 .../variants/codex-data-signal/variant.mjs         | 163 ++++
 .../frontend/variants/codex-facet-glass/NOTES.md   |  17 +
 .../frontend/variants/codex-facet-glass/index.html | 106 +++
 .../frontend/variants/codex-facet-glass/style.css  |  23 +
 .../variants/codex-facet-glass/variant.mjs         |  97 +++
 RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md |  17 +
 .../frontend/variants/codex-sky-tear/index.html    | 122 +++
 .../frontend/variants/codex-sky-tear/style.css     |  23 +
 .../frontend/variants/codex-sky-tear/variant.mjs   |  98 +++
 .../frontend/variants/codex-vasari-shelf/NOTES.md  |  21 +
 .../variants/codex-vasari-shelf/index.html         | 110 +++
 .../frontend/variants/codex-vasari-shelf/style.css |  22 +
 .../variants/codex-vasari-shelf/variant.mjs        | 174 ++++
 .../frontend/variants/codex-vhs-archive/NOTES.md   |  17 +
 .../frontend/variants/codex-vhs-archive/index.html |  89 ++
 .../frontend/variants/codex-vhs-archive/style.css  |  21 +
 .../variants/codex-vhs-archive/variant.mjs         | 187 ++++
 RAG/CODE/frontend/variants/index.html              |  47 +
 .../variants/shots/claude-book-library.jpg         | Bin 0 -> 112410 bytes
 .../variants/shots/claude-coastal-cards.jpg        | Bin 0 -> 76759 bytes
 .../frontend/variants/shots/claude-facet-glass.jpg | Bin 0 -> 108327 bytes
 .../frontend/variants/shots/claude-sky-tear.jpg    | Bin 0 -> 109300 bytes
 .../variants/shots/claude-vasari-shelf.jpg         | Bin 0 -> 110404 bytes
 .../frontend/variants/shots/claude-vhs-archive.jpg | Bin 0 -> 99269 bytes
 .../frontend/variants/shots/codex-book-library.jpg | Bin 0 -> 91171 bytes
 .../variants/shots/codex-coastal-cards.jpg         | Bin 0 -> 77075 bytes
 .../frontend/variants/shots/codex-facet-glass.jpg  | Bin 0 -> 75105 bytes
 .../frontend/variants/shots/codex-sky-tear.jpg     | Bin 0 -> 93815 bytes
 .../frontend/variants/shots/codex-vasari-shelf.jpg | Bin 0 -> 78123 bytes
 .../frontend/variants/shots/codex-vhs-archive.jpg  | Bin 0 -> 90146 bytes
 63 files changed, 7937 insertions(+), 5 deletions(-)
diff --git a/RAG/CODE/frontend/js/story.mjs b/RAG/CODE/frontend/js/story.mjs
index ee98e16..9f5408d 100644
--- a/RAG/CODE/frontend/js/story.mjs
+++ b/RAG/CODE/frontend/js/story.mjs
@@ -11,6 +11,8 @@ export const SPAN = .095;
 export const STAGE_COUNT = 10;
 export const stageAt = p => (p < INTRO ? 0 : Math.min(STAGE_COUNT, 1 + Math.floor((p - INTRO) / SPAN)));
 export const stageStart = stage => INTRO + (stage - 1) * SPAN;
+// How far the given stage has played at progress p, 0..1 (stage 0 is the intro).
+export const stageProgress = (p, stage) => (stage ? Math.max(0, Math.min(1, (p - stageStart(stage)) / SPAN)) : Math.max(0, Math.min(1, p / INTRO)));
 
 const clamp01 = x => Math.max(0, Math.min(1, x));
 const smooth = x => (x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2);
@@ -840,9 +842,13 @@ const PRESENT_MS = 2800;
 const NEXT_KEYS = new Set(['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter']);
 const PREV_KEYS = new Set(['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace']);
 
-export function initStory(canvas) {
+// `canvas` is the story's drawing element. With `options.render`, it can be any element: the
+// controller (scroll, Present, keys, steps, language, reduced motion) stays the same and calls
+// render(state) instead of drawing the default canvas scene.
+export function initStory(canvas, options = {}) {
   if (!canvas) return () => {};
-  const ctx = canvas.getContext('2d');
+  const custom = typeof options.render === 'function' ? options.render : null;
+  const ctx = custom ? null : canvas.getContext('2d');
   const track = canvas.closest('.hero');
   const pin = canvas.closest('.hero-pin');
   const art = canvas.closest('.hero-art');
@@ -850,7 +856,7 @@ export function initStory(canvas) {
   const tip = document.createElement('div');
   tip.className = 'story-tip';
   tip.hidden = true;
-  art?.append(tip);
+  if (!custom) art?.append(tip);
 
   const travel = () => (track ? track.offsetHeight - window.innerHeight : 0);
   const progress = () => {
@@ -893,12 +899,20 @@ export function initStory(canvas) {
   };
 
   const paint = (now = performance.now()) => {
+    if (custom) {
+      const stage = currentStage();
+      const lang = getLang();
+      custom({ p: shown, stage, local: stageProgress(shown, stage), now: reduced() ? 0 : now, lang,
+        data: example(lang), reduced: reduced(), presenting: Boolean(present), el: canvas });
+      return;
+    }
     ctx.setTransform(1, 0, 0, 1, 0, 0);
     ctx.clearRect(0, 0, canvas.width, canvas.height);
     hits = drawStory(ctx, view, shown, reduced() ? 0 : now, getLang());
   };
   const resize = () => {
     const bounds = canvas.getBoundingClientRect();
+    if (custom) { options.resize?.(bounds); paint(); return; }
     const dpr = Math.min(window.devicePixelRatio || 1, 2);
     canvas.width = Math.max(1, Math.round(bounds.width * dpr));
     canvas.height = Math.max(1, Math.round(bounds.height * dpr));
@@ -1019,8 +1033,10 @@ export function initStory(canvas) {
   else syncStage(stageAt(progress()));
   resizeObserver.observe(canvas);
   observer.observe(canvas);
-  canvas.addEventListener('pointermove', onPointer);
-  canvas.addEventListener('pointerleave', onLeave);
+  if (!custom) {
+    canvas.addEventListener('pointermove', onPointer);
+    canvas.addEventListener('pointerleave', onLeave);
+  }
   document.addEventListener('visibilitychange', onVisibility);
   document.addEventListener('fullscreenchange', onFullscreen);
   document.addEventListener('langchange', onLang);
diff --git a/RAG/CODE/frontend/tests/logic.test.mjs b/RAG/CODE/frontend/tests/logic.test.mjs
index 111eb5c..f055023 100644
--- a/RAG/CODE/frontend/tests/logic.test.mjs
+++ b/RAG/CODE/frontend/tests/logic.test.mjs
@@ -200,3 +200,14 @@ test('graph layout separates nodes, pulls linked nodes together and keeps pinned
   assert.equal(typeColor('person'), typeColor('PERSON'));
   assert.equal(typeColor(undefined), typeColor('unknown'));
 });
+
+test('stageProgress runs 0..1 inside each stage and stays clamped', async () => {
+  const { stageProgress, stageStart, SPAN, STAGE_COUNT } = await import('../js/story.mjs');
+  for (let stage = 1; stage <= STAGE_COUNT; stage++) {
+    assert.equal(stageProgress(stageStart(stage), stage), 0);
+    assert.ok(Math.abs(stageProgress(stageStart(stage) + SPAN / 2, stage) - .5) < 1e-9);
+    assert.equal(stageProgress(stageStart(stage) + SPAN * 2, stage), 1);
+  }
+  assert.equal(stageProgress(0, 0), 0);
+  assert.equal(stageProgress(1, 0), 1);
+});
diff --git a/RAG/CODE/frontend/variants/claude-coastal-cards/NOTES.md b/RAG/CODE/frontend/variants/claude-coastal-cards/NOTES.md
new file mode 100644
index 0000000..0b4f342
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-coastal-cards/NOTES.md
@@ -0,0 +1,23 @@
+# claude-coastal-cards
+
+## Taken from the template
+- Soft grey page (#eceef2), minimal top bar, small dark pill button on the right ("Open workspace", links to `/#workspace`).
+- One large centred headline with the lede and actions under it.
+- A hand of tall rounded pastel cards rising from the bottom edge on a wide arc, turning slowly.
+
+## Adapted for RAGIFY
+- Each card is a document from the current landing page (the ten `cover.N` titles, with PDF/DOCX/MD/TXT labels), drawn
+  with CSS gradients only: a soft pastel "image", the title and passage lines.
+- The card passing the top of the arc rises, shows a `[1]` citation chip and gets one line marked in highlighter
+  yellow, like the retrieved passage. 30 cards sit on one wheel (12° apart); `variant.mjs` only sets each card's
+  angle and lift (`--a`, `--lift`), and the CSS does the geometry.
+- The animation pauses off screen and in a hidden tab, and stays still under `prefers-reduced-motion: reduce`.
+- The scroll story (unchanged `js/story.mjs`) sits on a large white rounded panel so the canvas keeps a light surface.
+  Completed steps take the pastel of their phase (mint for indexing, lilac for answering).
+- Retrieval modes are six tinted cards with the meaning, keyword and graph signal dots; the closing call to action
+  has a small static fan of five cards.
+- One new string: `coast.skip` (skip link), registered in EN and FR.
+
+## Unfinished / known limits
+- Under 420 px the header shows only the logo mark, not the word RAGIFY, so the FR button label fits.
+- On phones the small fan in the closing section is clipped at the side edges.
diff --git a/RAG/CODE/frontend/variants/claude-coastal-cards/index.html b/RAG/CODE/frontend/variants/claude-coastal-cards/index.html
new file mode 100644
index 0000000..1949860
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-coastal-cards/index.html
@@ -0,0 +1,116 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#eceef2">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main">Skip to content</a>
+  <header class="site-header">
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home">
+        <svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>
+        <span>RAGIFY</span>
+      </a>
+      <nav aria-label="Main navigation" class="nav" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+      </nav>
+      <div class="bar-end">
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
+          <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
+        </div>
+        <a class="button button-dark button-small" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+    </div>
+  </header>
+
+  <main id="main">
+    <section class="coast" id="top" aria-labelledby="hero-title">
+      <div class="coast-copy">
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions">
+          <a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+          <a class="button button-quiet" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
+          <button class="button button-quiet" type="button" data-present data-i18n="hero.present">Present</button>
+        </div>
+      </div>
+      <!-- A hand of passage cards on a wheel below the fold line; variant.mjs fills and turns it. -->
+      <div class="fan" aria-hidden="true">
+        <div class="wheel" data-wheel></div>
+      </div>
+    </section>
+
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+        <div class="present-bar">
+          <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+          <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+          <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+          <span data-present-count></span>
+        </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section" aria-labelledby="modes-title">
+      <div class="container">
+        <div class="modes-intro">
+          <h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning" aria-hidden="true"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords" aria-hidden="true"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph" aria-hidden="true"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div class="mode t-mint"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span><span>GraphRAG</span></dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div class="mode t-lilac"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div class="mode t-sky"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div class="mode t-peach"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div class="mode t-butter"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question’s terms (BM25).</dd></div>
+          <div class="mode t-stone"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+    <section class="end-cta" aria-labelledby="cta-title">
+      <div class="mini-fan" aria-hidden="true" data-mini-fan></div>
+      <h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2>
+      <a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+    </section>
+  </main>
+
+  <footer class="site-footer">
+    <div class="bar">
+      <span>RAGIFY</span>
+      <span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span>
+    </div>
+  </footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/claude-coastal-cards/style.css b/RAG/CODE/frontend/variants/claude-coastal-cards/style.css
new file mode 100644
index 0000000..ca73cc4
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-coastal-cards/style.css
@@ -0,0 +1,917 @@
+/*
+  RAGIFY, coastal cards. A soft grey page, one centred headline, and a hand of tinted passage cards
+  turning on an arc from the bottom edge. The scroll story sits on a white panel so the canvas reads.
+*/
+:root {
+  --page-bg: #eceef2;
+  --paper: #f5f7fb;
+  --surface: #ffffff;
+  --ink: #111a36;
+  --slate: #4e5a72;
+  --faint: #6b7690;
+  --rule: #d9dee8;
+  --blue: #2f5bea;
+  --marker: #ffd84d;
+  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
+  --header: 64px;
+  /* Card wheel geometry (variant.mjs only sets each card's angle and lift). */
+  --R: 1150px;
+  --w: 216px;
+  --h: 360px;
+  --show: clamp(210px, 33vh, 320px);
+  --rise: 34px;
+  /* Pastel tints: card ground, image accent, image deep tone. */
+  --peach: #fde4d8; --peach-a: #f9b89d; --peach-b: #f0835f;
+  --lilac: #ebe5ff; --lilac-a: #c3b4ff; --lilac-b: #8f76f5;
+  --butter: #fff3c9; --butter-a: #ffe07a; --butter-b: #f2b733;
+  --sky: #e1e8ff; --sky-a: #a9bcff; --sky-b: #6584f0;
+  --mint: #d8f3ed; --mint-a: #95dccf; --mint-b: #2fb3a5;
+  --rose: #fce3ec; --rose-a: #f5b3c9; --rose-b: #e17598;
+  --stone: #e4e7ed; --stone-a: #c7ccd7; --stone-b: #8b93a6;
+}
+
+*, *::before, *::after { box-sizing: border-box; }
+
+html { scroll-behavior: smooth; }
+
+body {
+  margin: 0;
+  background: var(--page-bg);
+  color: var(--ink);
+  font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, Roboto, "Helvetica Neue", Arial, sans-serif;
+  -webkit-font-smoothing: antialiased;
+}
+
+h1, h2, p, dl, dd { margin: 0; }
+
+a { color: inherit; }
+
+button { font: inherit; cursor: pointer; }
+
+:focus-visible {
+  outline: 3px solid var(--blue);
+  outline-offset: 3px;
+  border-radius: 8px;
+}
+
+.skip {
+  position: absolute;
+  left: 16px;
+  top: -60px;
+  z-index: 100;
+  padding: 8px 14px;
+  border-radius: 999px;
+  background: var(--ink);
+  color: #fff;
+  text-decoration: none;
+}
+
+.skip:focus { top: 12px; }
+
+/* ---------- Header ---------- */
+.site-header {
+  position: sticky;
+  top: 0;
+  z-index: 40;
+  background: rgba(236, 238, 242, 0.82);
+  backdrop-filter: saturate(1.4) blur(14px);
+  -webkit-backdrop-filter: saturate(1.4) blur(14px);
+}
+
+.bar {
+  width: min(1240px, calc(100% - 40px));
+  margin: 0 auto;
+  display: flex;
+  align-items: center;
+  gap: 28px;
+}
+
+.site-header .bar { height: var(--header); }
+
+.brand {
+  display: inline-flex;
+  align-items: center;
+  gap: 9px;
+  font-weight: 700;
+  letter-spacing: 0.02em;
+  text-decoration: none;
+}
+
+.brand-mark {
+  width: 24px;
+  height: 24px;
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 1.4;
+  stroke-linecap: round;
+}
+
+.brand-mark circle { fill: currentColor; stroke: none; }
+
+.nav {
+  display: flex;
+  gap: 26px;
+  font-size: 14.5px;
+}
+
+.nav a {
+  color: var(--slate);
+  text-decoration: none;
+  transition: color 0.2s;
+}
+
+.nav a:hover { color: var(--ink); }
+
+.bar-end {
+  margin-left: auto;
+  display: flex;
+  align-items: center;
+  gap: 14px;
+}
+
+.lang-switch {
+  display: inline-flex;
+  padding: 3px;
+  border-radius: 999px;
+  background: rgba(255, 255, 255, 0.7);
+}
+
+.lang-switch button {
+  min-width: 34px;
+  padding: 3px 8px;
+  border: 0;
+  border-radius: 999px;
+  background: transparent;
+  color: var(--slate);
+  font-size: 12.5px;
+  font-weight: 650;
+}
+
+.lang-switch button[aria-pressed="true"] {
+  background: var(--ink);
+  color: #fff;
+}
+
+/* ---------- Buttons ---------- */
+.button {
+  display: inline-flex;
+  align-items: center;
+  justify-content: center;
+  min-height: 46px;
+  padding: 0 22px;
+  border: 0;
+  border-radius: 999px;
+  font-size: 15px;
+  font-weight: 600;
+  text-decoration: none;
+  white-space: nowrap;
+  transition: transform 0.2s var(--ease-out), background-color 0.2s, box-shadow 0.2s;
+}
+
+.button:active { transform: scale(0.97); }
+
+.button-dark {
+  background: var(--ink);
+  color: #fff;
+  box-shadow: 0 6px 18px rgba(17, 26, 54, 0.18);
+}
+
+.button-dark:hover { background: #24305a; }
+
+.button-quiet {
+  background: rgba(255, 255, 255, 0.75);
+  color: var(--ink);
+}
+
+.button-quiet:hover { background: #fff; }
+
+.button-small {
+  min-height: 36px;
+  padding: 0 16px;
+  font-size: 13.5px;
+}
+
+/* ---------- Hero: the headline and the hand of cards ---------- */
+.coast {
+  position: relative;
+  min-height: max(calc(100svh - var(--header)), 640px);
+  overflow: hidden;
+  padding: clamp(40px, 8vh, 96px) 20px 0;
+  text-align: center;
+}
+
+.coast-copy {
+  position: relative;
+  z-index: 2;
+  max-width: 980px;
+  margin: 0 auto;
+}
+
+.coast h1 {
+  max-width: 17ch;
+  margin: 0 auto;
+  font-size: clamp(38px, 5.2vw, 78px);
+  font-weight: 620;
+  line-height: 1.03;
+  letter-spacing: -0.038em;
+  text-wrap: balance;
+}
+
+.lede {
+  max-width: 50ch;
+  margin: 22px auto 0;
+  font-size: clamp(16px, 1.25vw, 18.5px);
+  line-height: 1.6;
+  color: var(--slate);
+  text-wrap: pretty;
+}
+
+.hero-actions {
+  margin-top: 30px;
+  display: flex;
+  flex-wrap: wrap;
+  justify-content: center;
+  gap: 10px;
+}
+
+.fan {
+  position: absolute;
+  inset: 0;
+  pointer-events: none;
+}
+
+/* A zero-size hub far below the section; cards hang from it at radius --R. */
+.wheel {
+  position: absolute;
+  left: 50%;
+  top: calc(100% + var(--R) - var(--show));
+  width: 0;
+  height: 0;
+}
+
+.card {
+  --a: 0;
+  --lift: 0;
+  position: absolute;
+  left: 50%;
+  top: var(--cy, 0px);
+  width: var(--w);
+  height: var(--h);
+  margin-left: calc(var(--w) / -2);
+  padding: calc(var(--w) * 0.05);
+  border-radius: calc(var(--w) * 0.11);
+  background: var(--tint);
+  font-size: calc(var(--w) / 15.5);
+  transform-origin: 50% 0;
+  transform: rotate(calc(var(--a) * 1deg)) translateY(calc(-1 * var(--R) - var(--lift) * var(--rise)));
+  box-shadow: 0 1px 0 rgba(255, 255, 255, 0.7) inset,
+    0 calc(10px + var(--lift) * 18px) calc(30px + var(--lift) * 26px) rgba(40, 52, 90, calc(0.1 + var(--lift) * 0.08));
+  will-change: transform;
+}
+
+.t-peach { --tint: var(--peach); --ta: var(--peach-a); --tb: var(--peach-b); }
+.t-lilac { --tint: var(--lilac); --ta: var(--lilac-a); --tb: var(--lilac-b); }
+.t-butter { --tint: var(--butter); --ta: var(--butter-a); --tb: var(--butter-b); }
+.t-sky { --tint: var(--sky); --ta: var(--sky-a); --tb: var(--sky-b); }
+.t-mint { --tint: var(--mint); --ta: var(--mint-a); --tb: var(--mint-b); }
+.t-rose { --tint: var(--rose); --ta: var(--rose-a); --tb: var(--rose-b); }
+.t-stone { --tint: var(--stone); --ta: var(--stone-a); --tb: var(--stone-b); }
+
+/* The card's soft "image": drawn with gradients only. */
+.card-art {
+  display: block;
+  height: 50%;
+  border-radius: calc(var(--w) * 0.075);
+  background-color: color-mix(in srgb, var(--ta) 45%, #fff);
+}
+
+.art-sun {
+  background-image:
+    radial-gradient(circle at 62% 46%, var(--tb) 0 17%, color-mix(in srgb, var(--tb) 30%, transparent) 18% 24%, transparent 25%),
+    linear-gradient(to bottom, transparent 64%, color-mix(in srgb, var(--ta) 80%, #fff) 64% 72%, var(--ta) 72%);
+}
+
+.art-ripple {
+  background-image:
+    repeating-radial-gradient(circle at 30% 110%, transparent 0 9%, color-mix(in srgb, var(--tb) 40%, transparent) 9% 11%),
+    radial-gradient(circle at 78% 26%, #fff 0 9%, transparent 10%);
+}
+
+.art-dune {
+  background-image:
+    radial-gradient(ellipse 90% 40% at 20% 100%, var(--tb) 0 60%, transparent 61%),
+    radial-gradient(ellipse 80% 45% at 85% 100%, var(--ta) 0 70%, transparent 71%),
+    radial-gradient(circle at 74% 30%, #fff 0 10%, transparent 11%);
+}
+
+.art-blob {
+  background-image:
+    radial-gradient(circle at 30% 38%, var(--tb) 0 22%, transparent 23%),
+    radial-gradient(circle at 64% 60%, var(--ta) 0 28%, transparent 29%),
+    radial-gradient(circle at 80% 22%, #fff 0 8%, transparent 9%);
+}
+
+.art-dots {
+  background-image:
+    radial-gradient(circle, color-mix(in srgb, var(--tb) 70%, transparent) 0 22%, transparent 24%),
+    linear-gradient(135deg, transparent 50%, color-mix(in srgb, var(--ta) 70%, transparent) 50%);
+  background-size: 14% 14%, 100% 100%;
+}
+
+.card-kind {
+  position: absolute;
+  top: calc(var(--w) * 0.09);
+  left: calc(var(--w) * 0.09);
+  padding: 0.15em 0.6em;
+  border-radius: 999px;
+  background: rgba(255, 255, 255, 0.85);
+  font-size: 0.72em;
+  font-weight: 700;
+  letter-spacing: 0.06em;
+  color: var(--ink);
+}
+
+.card-cite {
+  position: absolute;
+  top: calc(var(--w) * 0.09);
+  right: calc(var(--w) * 0.09);
+  padding: 0.1em 0.45em;
+  border-radius: 0.4em;
+  background: var(--marker);
+  font-size: 0.8em;
+  font-weight: 750;
+  color: var(--ink);
+  opacity: var(--lift);
+  transform: scale(calc(0.6 + var(--lift) * 0.4));
+}
+
+.card-title {
+  display: block;
+  margin: 0.75em 0.2em 0;
+  font-weight: 650;
+  line-height: 1.25;
+  letter-spacing: -0.01em;
+  color: var(--ink);
+  text-align: left;
+}
+
+/* Text lines of the passage; the second one is marked as evidence while the card is on top. */
+.card-lines {
+  position: relative;
+  display: block;
+  height: 5.2em;
+  margin: 0.8em 0.2em 0;
+  background: repeating-linear-gradient(to bottom, color-mix(in srgb, var(--tb) 26%, transparent) 0 0.42em, transparent 0.42em 1.05em);
+  -webkit-mask: linear-gradient(to right, #000 82%, transparent);
+  mask: linear-gradient(to right, #000 82%, transparent);
+}
+
+.card-lines::after {
+  content: "";
+  position: absolute;
+  left: 0;
+  top: 0.95em;
+  width: 74%;
+  height: 0.62em;
+  border-radius: 0.2em;
+  background: var(--marker);
+  opacity: calc(var(--lift) * 0.9);
+}
+
+/* ---------- Story: the canvas on a white panel ---------- */
+.hero {
+  height: 1000vh;
+  position: relative;
+}
+
+.hero-pin {
+  position: sticky;
+  top: calc(var(--header) + 8px);
+  height: calc(100vh - var(--header) - 24px);
+  width: min(1480px, calc(100% - 40px));
+  margin: 0 auto;
+  padding: 0 clamp(24px, 3vw, 48px);
+  display: grid;
+  grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+  gap: 40px;
+  align-items: center;
+  overflow: hidden;
+  border-radius: 32px;
+  background: var(--surface);
+  box-shadow: 0 20px 60px rgba(40, 52, 90, 0.08);
+}
+
+.hero-art {
+  position: relative;
+  height: min(860px, calc(100vh - 120px));
+  min-width: 0;
+}
+
+#hero-canvas {
+  display: block;
+  width: 100%;
+  height: 100%;
+}
+
+.story {
+  grid-area: 1 / 1;
+  display: flex;
+  flex-direction: column;
+  gap: 36px;
+  align-self: center;
+}
+
+.steps {
+  display: flex;
+  flex-wrap: wrap;
+  gap: 14px 22px;
+}
+
+.phase p {
+  margin-bottom: 8px;
+  font-size: 13px;
+  font-weight: 650;
+  color: var(--slate);
+}
+
+.phase > div {
+  display: flex;
+  gap: 6px;
+}
+
+.steps button {
+  width: 34px;
+  height: 34px;
+  padding: 0;
+  border: 0;
+  border-radius: 50%;
+  background: var(--page-bg);
+  color: var(--slate);
+  font-size: 13px;
+  font-weight: 700;
+  font-variant-numeric: tabular-nums;
+  transition: background-color 0.3s var(--ease-out), color 0.3s var(--ease-out), transform 0.3s var(--ease-out);
+}
+
+.steps button:hover { background: var(--sky); color: var(--ink); }
+
+/* Done steps take the pastel of their phase; the current one is ink. */
+.phase:first-child .steps button.done, .phase:first-child button.done { background: var(--mint-a); color: var(--ink); }
+.phase:last-child button.done { background: var(--lilac-a); color: var(--ink); }
+
+.steps button[aria-current="step"] {
+  background: var(--ink);
+  color: #fff;
+  transform: scale(1.14);
+}
+
+.captions { display: grid; }
+
+.captions article {
+  grid-area: 1 / 1;
+  opacity: 0;
+  transform: translateY(10px);
+  visibility: hidden;
+  transition: opacity 0.35s var(--ease-out), transform 0.45s var(--ease-out), visibility 0s linear 0.35s;
+}
+
+.captions article.active {
+  opacity: 1;
+  transform: none;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.08s, transform 0.55s var(--ease-out) 0.08s, visibility 0s;
+}
+
+.captions h2 {
+  display: flex;
+  align-items: baseline;
+  gap: 14px;
+  font-size: clamp(32px, 3.2vw, 48px);
+  font-weight: 620;
+  line-height: 1.1;
+  letter-spacing: -0.03em;
+}
+
+.caption-n {
+  display: inline-grid;
+  place-items: center;
+  min-width: 1.6em;
+  height: 1.6em;
+  padding: 0 0.3em;
+  border-radius: 999px;
+  background: var(--butter);
+  font-size: 0.42em;
+  font-weight: 700;
+  letter-spacing: 0;
+  font-variant-numeric: tabular-nums;
+  transform: translateY(-0.35em);
+}
+
+.captions p {
+  margin-top: 16px;
+  max-width: 34ch;
+  font-size: clamp(17px, 1.35vw, 21px);
+  line-height: 1.55;
+  color: var(--slate);
+}
+
+.story-tip {
+  position: absolute;
+  z-index: 2;
+  max-width: 300px;
+  padding: 9px 12px;
+  border-radius: 12px;
+  background: var(--surface);
+  box-shadow: 0 10px 30px rgba(17, 26, 54, 0.14);
+  font-size: 13.5px;
+  line-height: 1.45;
+  color: var(--ink);
+  pointer-events: none;
+}
+
+.scroll-hint {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 4px;
+  text-align: center;
+  font-size: 13px;
+  color: var(--faint);
+  transition: opacity 0.4s var(--ease-out);
+}
+
+.hero-pin:not([data-stage="0"]) .scroll-hint { opacity: 0; }
+
+/* Presentation: the story fills the screen and the keyboard drives it. */
+.present-bar { display: none; }
+
+body.presenting { overflow: hidden; }
+
+body.presenting .site-header, body.presenting .scroll-hint { display: none; }
+
+body.presenting .hero-pin {
+  position: fixed;
+  inset: 0;
+  z-index: 50;
+  width: 100vw;
+  height: 100vh;
+  padding: 4vh 3vw;
+  gap: 3vw;
+  grid-template-columns: minmax(340px, 26fr) 74fr;
+  border-radius: 0;
+  background: var(--surface);
+}
+
+body.presenting .hero-art { height: calc(100vh - 8vh); }
+
+body.presenting .captions h2 { font-size: clamp(36px, 3.6vw, 64px); }
+
+body.presenting .captions p {
+  font-size: clamp(20px, 1.7vw, 30px);
+  max-width: 30ch;
+}
+
+body.presenting .steps button {
+  width: 40px;
+  height: 40px;
+  font-size: 15px;
+}
+
+body.presenting .present-bar {
+  position: absolute;
+  left: 3vw;
+  bottom: 4vh;
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  color: var(--slate);
+  font-size: 14px;
+}
+
+.present-bar button {
+  display: grid;
+  place-items: center;
+  width: 38px;
+  height: 38px;
+  padding: 0;
+  border: 0;
+  border-radius: 50%;
+  background: var(--page-bg);
+  color: var(--ink);
+}
+
+.present-bar button:hover { background: var(--sky); }
+
+.present-bar svg {
+  width: 18px;
+  height: 18px;
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 2;
+  stroke-linecap: round;
+  stroke-linejoin: round;
+}
+
+.present-bar span {
+  margin-left: 8px;
+  font-variant-numeric: tabular-nums;
+}
+
+/* ---------- Retrieval modes: six tinted cards ---------- */
+.container {
+  width: min(1240px, calc(100% - 40px));
+  margin: 0 auto;
+}
+
+.modes-section { padding: clamp(80px, 12vw, 140px) 0 40px; }
+
+.modes-intro {
+  max-width: 720px;
+  margin: 0 auto 48px;
+  text-align: center;
+}
+
+.modes-intro h2 {
+  font-size: clamp(32px, 4vw, 54px);
+  font-weight: 620;
+  line-height: 1.08;
+  letter-spacing: -0.035em;
+}
+
+.modes-intro > p:not(.signal-key) {
+  margin-top: 18px;
+  font-size: 17px;
+  line-height: 1.6;
+  color: var(--slate);
+}
+
+.signal-key {
+  margin-top: 22px;
+  display: flex;
+  flex-wrap: wrap;
+  justify-content: center;
+  gap: 8px 20px;
+  font-size: 14px;
+  color: var(--slate);
+}
+
+.signal-key > span, .mode dt {
+  display: inline-flex;
+  align-items: center;
+  gap: 8px;
+}
+
+.sig {
+  width: 10px;
+  height: 10px;
+  border-radius: 50%;
+  flex: none;
+}
+
+.sig-meaning { background: #5677f2; }
+.sig-keywords { background: #e8a516; }
+.sig-graph { background: #23a865; }
+.sig-none { border: 1.5px solid #6c7694; }
+
+.modes {
+  display: grid;
+  grid-template-columns: repeat(3, minmax(0, 1fr));
+  gap: 16px;
+}
+
+.mode {
+  position: relative;
+  min-height: 210px;
+  padding: 26px 26px 28px;
+  border-radius: 26px;
+  background: var(--tint);
+  overflow: hidden;
+  transition: transform 0.4s var(--ease-out), box-shadow 0.4s var(--ease-out);
+}
+
+/* A soft sun in the corner echoes the card images of the hero. */
+.mode::after {
+  content: "";
+  position: absolute;
+  right: -40px;
+  bottom: -40px;
+  width: 140px;
+  height: 140px;
+  border-radius: 50%;
+  background: radial-gradient(circle, var(--ta) 0 45%, color-mix(in srgb, var(--ta) 40%, transparent) 46% 62%, transparent 63%);
+  opacity: 0.7;
+  pointer-events: none;
+}
+
+.mode:hover {
+  transform: translateY(-4px);
+  box-shadow: 0 18px 40px rgba(40, 52, 90, 0.1);
+}
+
+.mode dt {
+  font-size: 19px;
+  font-weight: 650;
+  letter-spacing: -0.01em;
+}
+
+.mode .sigs {
+  display: inline-flex;
+  gap: 4px;
+  padding: 6px 8px;
+  border-radius: 999px;
+  background: rgba(255, 255, 255, 0.75);
+}
+
+.mode dd {
+  position: relative;
+  z-index: 1;
+  margin-top: 14px;
+  max-width: 30ch;
+  font-size: 15.5px;
+  line-height: 1.55;
+  color: #3b4660;
+}
+
+/* ---------- Closing call to action ---------- */
+.end-cta {
+  padding: 40px 20px clamp(90px, 12vw, 150px);
+  text-align: center;
+}
+
+.mini-fan {
+  --R: 520px;
+  --w: 112px;
+  --h: 170px;
+  --rise: 16px;
+  --cy: calc(var(--R) + 34px);
+  position: relative;
+  height: 200px;
+  margin-bottom: 8px;
+  overflow: hidden;
+  -webkit-mask: linear-gradient(to bottom, #000 62%, transparent);
+  mask: linear-gradient(to bottom, #000 62%, transparent);
+}
+
+.mini-fan .card { will-change: auto; }
+
+.end-cta h2 {
+  margin: 0 auto 28px;
+  max-width: 16ch;
+  font-size: clamp(32px, 4vw, 54px);
+  font-weight: 620;
+  line-height: 1.08;
+  letter-spacing: -0.035em;
+}
+
+/* ---------- Footer ---------- */
+.site-footer {
+  border-top: 1px solid var(--rule);
+  color: var(--slate);
+  font-size: 13.5px;
+}
+
+.site-footer .bar {
+  justify-content: space-between;
+  min-height: 72px;
+  flex-wrap: wrap;
+  gap: 6px 24px;
+  padding: 16px 0;
+}
+
+.site-footer .bar span:first-child {
+  font-weight: 700;
+  color: var(--ink);
+}
+
+/* ---------- Responsive ---------- */
+@media (max-width: 1100px) {
+  .modes { grid-template-columns: repeat(2, minmax(0, 1fr)); }
+}
+
+@media (max-width: 900px) {
+  :root {
+    --R: 820px;
+    --w: 164px;
+    --h: 270px;
+    --show: clamp(170px, 27vh, 240px);
+    --rise: 24px;
+  }
+
+  .hero-pin {
+    width: calc(100% - 20px);
+    padding: 0 18px;
+    border-radius: 24px;
+    grid-template-columns: 1fr;
+    grid-template-rows: auto minmax(0, 1fr);
+    gap: 8px;
+    align-items: start;
+  }
+
+  .hero-art { height: 100%; }
+
+  .story {
+    gap: 14px;
+    padding-top: 18px;
+  }
+
+  .steps { gap: 8px 14px; }
+
+  .phase p {
+    margin-bottom: 4px;
+    font-size: 11.5px;
+  }
+
+  .phase > div { gap: 4px; }
+
+  .steps button {
+    width: 26px;
+    height: 26px;
+    font-size: 11px;
+  }
+
+  .captions h2 { font-size: 24px; }
+
+  .captions p {
+    margin-top: 6px;
+    max-width: none;
+    font-size: 15.5px;
+  }
+
+  .hero-actions [data-present] { display: none; }
+}
+
+@media (max-width: 640px) {
+  :root {
+    --R: 640px;
+    --w: 132px;
+    --h: 330px;
+    /* Tall phones: let the hand rise into the space left under the copy. */
+    --show: clamp(150px, calc(100svh - 540px), 320px);
+    --rise: 18px;
+  }
+
+  .bar { width: calc(100% - 32px); gap: 12px; }
+  .nav { display: none; }
+  .bar-end { gap: 8px; }
+  .coast { padding-top: 36px; padding-inline: 16px; }
+  .coast h1 { font-size: clamp(34px, 9.6vw, 44px); }
+  .lede { margin-top: 16px; }
+  .hero-actions { margin-top: 22px; }
+  .modes { grid-template-columns: 1fr; }
+  .mode { min-height: 0; }
+  .site-footer .bar { flex-direction: column; align-items: flex-start; justify-content: center; }
+}
+
+@media (max-width: 420px) {
+  .brand span { display: none; }
+}
+
+@media (prefers-reduced-motion: reduce) {
+  html { scroll-behavior: auto; }
+
+  *, *::before, *::after {
+    animation-duration: 0.01ms !important;
+    transition-duration: 0.01ms !important;
+  }
+
+  /* No animation, so no scroll track: the rail picks a stage and the canvas shows its final frame. */
+  .hero { height: auto; }
+
+  .hero-pin.reduced {
+    position: static;
+    height: auto;
+    min-height: 760px;
+    grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+    grid-template-rows: auto auto;
+    padding: 48px clamp(24px, 3vw, 48px);
+  }
+
+  .hero-pin.reduced .story {
+    grid-area: auto;
+    grid-column: 1;
+  }
+
+  .hero-pin.reduced .hero-art {
+    grid-column: 2;
+    grid-row: 1 / span 2;
+  }
+
+  .scroll-hint { display: none; }
+
+  .mode:hover { transform: none; }
+}
+
+@media (prefers-reduced-motion: reduce) and (max-width: 900px) {
+  .hero-pin.reduced {
+    grid-template-columns: 1fr;
+    grid-template-rows: auto auto 420px;
+    min-height: 0;
+    padding: 24px 18px;
+  }
+
+  .hero-pin.reduced .hero-art {
+    grid-column: 1;
+    grid-row: auto;
+    height: 420px;
+  }
+}
diff --git a/RAG/CODE/frontend/variants/claude-coastal-cards/variant.mjs b/RAG/CODE/frontend/variants/claude-coastal-cards/variant.mjs
new file mode 100644
index 0000000..9bb4ad9
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-coastal-cards/variant.mjs
@@ -0,0 +1,76 @@
+import { initStory } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: { 'coast.skip': 'Skip to content' },
+  fr: { 'coast.skip': 'Aller au contenu' },
+});
+document.querySelector('.skip')?.setAttribute('data-i18n', 'coast.skip');
+
+// The ten example documents of the current landing page, each with a pastel tint and a drawn "image".
+const DOCS = [
+  ['PDF', 1, 'peach', 'sun'], ['DOCX', 2, 'lilac', 'ripple'], ['MD', 3, 'butter', 'dune'],
+  ['PDF', 4, 'sky', 'blob'], ['TXT', 5, 'mint', 'dune'], ['PDF', 6, 'rose', 'dots'],
+  ['DOCX', 7, 'sky', 'sun'], ['MD', 8, 'mint', 'ripple'], ['PDF', 9, 'butter', 'blob'], ['TXT', 10, 'lilac', 'dots'],
+];
+
+function card([kind, n, tint, art]) {
+  const el = document.createElement('div');
+  el.className = `card t-${tint}`;
+  el.innerHTML = `<i class="card-art art-${art}"></i><span class="card-kind">${kind}</span>`
+    + `<span class="card-title" data-i18n="cover.${n}"></span><i class="card-lines"></i><span class="card-cite">[1]</span>`;
+  return el;
+}
+
+const STEP = 12; // degrees between cards: 30 cards close the circle, about seven are above the fold
+const wheel = document.querySelector('[data-wheel]');
+const cards = Array.from({ length: 360 / STEP }, (_, i) => wheel.appendChild(card(DOCS[i % DOCS.length])));
+
+const mini = document.querySelector('[data-mini-fan]');
+[2, 5, 0, 7, 3].forEach((d, i) => {
+  const el = mini.appendChild(card(DOCS[d]));
+  el.style.setProperty('--a', String((i - 2) * 11));
+  el.style.setProperty('--lift', i === 2 ? '1' : '0');
+  el.style.zIndex = String(5 - Math.abs(i - 2));
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+initStory(document.getElementById('hero-canvas'));
+
+// The hand turns slowly; the card passing the top rises like the retrieved candidate and shows its citation.
+const reduced = matchMedia('(prefers-reduced-motion: reduce)');
+const SPEED = 1.5; // degrees per second, so a new card reaches the top every eight seconds
+let angle = STEP / 2 - 2;
+let frame = 0;
+let last = 0;
+let visible = true;
+
+const place = () => {
+  cards.forEach((el, i) => {
+    const a = ((i * STEP + angle) % 360 + 540) % 360 - 180;
+    el.style.setProperty('--a', a.toFixed(2));
+    el.style.setProperty('--lift', Math.exp(-((a / 6.5) ** 2)).toFixed(3));
+    el.style.zIndex = String(200 - Math.round(Math.abs(a)));
+  });
+};
+const loop = time => {
+  frame = 0;
+  angle -= SPEED * Math.min((time - (last || time)) / 1000, 0.05);
+  last = time;
+  place();
+  start();
+};
+function start() {
+  if (!frame && visible && !document.hidden && !reduced.matches) frame = requestAnimationFrame(loop);
+}
+const stop = () => { cancelAnimationFrame(frame); frame = 0; last = 0; };
+
+place();
+start();
+new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; visible ? start() : stop(); }).observe(wheel.parentElement);
+document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
+reduced.addEventListener('change', () => { stop(); start(); });
diff --git a/RAG/CODE/frontend/variants/claude-facet-glass/NOTES.md b/RAG/CODE/frontend/variants/claude-facet-glass/NOTES.md
new file mode 100644
index 0000000..02670e9
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-facet-glass/NOTES.md
@@ -0,0 +1,34 @@
+# claude-facet-glass
+
+## Taken from the template
+- Near-black page, a backdrop of large angular glass facets with thin bright edges, soft tinted reflections
+  and one small light glint.
+- Large left-aligned white headline over the left half, one line of copy, two small buttons, a minimal
+  top navigation (brand, two links, EN/FR).
+- Calm motion: no autoplaying effects beyond the glint's slow twinkle.
+
+## Adapted for RAGIFY
+- The facets are a shattered document page: a tilted page with a heading and paragraph lines, broken into
+  pieces from one impact point. The text lines stay visible inside each facet and are offset where the
+  pieces moved apart.
+- One line on the page is marker yellow: the cited passage. The glint sits on it, and the headline ends
+  with a yellow `[1]` citation chip.
+- A thin constellation of nodes and links floats in front of the glass (the knowledge graph).
+- Shards lean with the mouse by depth, open slightly on arrival and spread apart as the hero scrolls away
+  (`variant.mjs`, CSS custom properties `--mx`, `--my`, `--spread`). Reduced motion turns all of it off.
+- The scroll story sits on a light glass pane (the canvas draws dark ink), with one cut corner lit violet.
+  Done steps are violet instead of blue to match the page.
+- Retrieval modes are six frosted facet cards, each with one cut, lit corner; GraphRAG is tinted violet.
+- The closing call to action repeats a small shard cluster with its own glint.
+- All facet geometry is static inline SVG, generated once by a deterministic script (not shipped) and
+  pasted into `index.html`. No images, fonts or requests from outside.
+- New string: `fg.skip` (skip link), registered in English and French.
+
+## Notes and limits
+- The glint is an HTML element positioned over the SVG with container-query units, not part of the SVG:
+  an endless animation inside the shard SVG makes the whole SVG repaint every frame.
+- Headless Chrome with software rendering at device pixel ratio 2 stalls on screenshots once the shard SVG
+  is resized (for example after switching to French, which makes the hero taller). A real Chrome window
+  at ratio 2 re-rendered the same sizes in about two frames. Screenshots were therefore taken at ratio 1.
+- The parallax repaints the shard SVG while the mouse moves; in headless software rendering this costs
+  about 25 ms per frame. GPU rendering should be faster, but it was not measured.
diff --git a/RAG/CODE/frontend/variants/claude-facet-glass/index.html b/RAG/CODE/frontend/variants/claude-facet-glass/index.html
new file mode 100644
index 0000000..c0b8f90
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-facet-glass/index.html
@@ -0,0 +1,260 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#06070b">
+  <meta name="color-scheme" content="dark">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main" data-i18n="fg.skip">Skip to content</a>
+
+  <header class="site-header" data-header>
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home">
+        <svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>
+        RAGIFY
+      </a>
+      <nav aria-label="Main navigation" class="nav" data-i18n-attr="aria-label:nav.main">
+        <a class="nav-link" href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a class="nav-link" href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
+          <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
+        </div>
+      </nav>
+    </div>
+  </header>
+
+  <main id="main">
+    <section class="facet-hero" id="top" aria-labelledby="hero-title">
+      <div class="facet-field hero-field" data-field>
+<svg class="fg-crystal" viewBox="0 0 1440 900" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false">
+<defs>
+<linearGradient id="fg-f0" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset=".55" stop-color="#fff" stop-opacity=".035"/><stop offset="1" stop-color="#fff" stop-opacity=".07"/></linearGradient>
+<linearGradient id="fg-f1" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9d8bff" stop-opacity=".2"/><stop offset=".6" stop-color="#7b5cff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient>
+<linearGradient id="fg-f2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2fd4c6" stop-opacity=".14"/><stop offset=".5" stop-color="#0f9f94" stop-opacity=".03"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient>
+<linearGradient id="fg-f3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".02"/><stop offset=".45" stop-color="#fff" stop-opacity=".16"/><stop offset=".5" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity=".02"/></linearGradient>
+<linearGradient id="fg-f4" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff8a66" stop-opacity=".13"/><stop offset=".6" stop-color="#f0643f" stop-opacity=".02"/><stop offset="1" stop-color="#fff" stop-opacity=".06"/></linearGradient>
+<linearGradient id="fg-e0" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient>
+<linearGradient id="fg-e1" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".6" stop-color="#e6e0ff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient>
+<linearGradient id="fg-e2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#d8fffb" stop-opacity=".8"/></linearGradient>
+<radialGradient id="fg-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7b5cff" stop-opacity=".32"/><stop offset=".55" stop-color="#2f5bea" stop-opacity=".08"/><stop offset="1" stop-color="#2f5bea" stop-opacity="0"/></radialGradient>
+<radialGradient id="fg-spark" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".18" stop-color="#fff6d6" stop-opacity=".75"/><stop offset="1" stop-color="#ffd84d" stop-opacity="0"/></radialGradient>
+<g id="fgh-text" transform="rotate(-9 1050 470)"><rect x="778" y="100" width="294.4" height="12" rx="3" class="fg-l fg-l-h"/><rect x="778" y="144" width="498.7" height="6" rx="3" class="fg-l"/><rect x="778" y="160.1" width="489.4" height="6" rx="3" class="fg-l"/><rect x="778" y="176.2" width="259.8" height="6" rx="3" class="fg-l"/><rect x="778" y="210.6" width="493.2" height="6" rx="3" class="fg-l"/><rect x="778" y="226.7" width="508.3" height="6" rx="3" class="fg-l"/><rect x="778" y="242.8" width="514.6" height="6" rx="3" class="fg-l"/><rect x="778" y="258.9" width="234.8" height="6" rx="3" class="fg-l"/><rect x="778" y="293.2" width="502.7" height="6" rx="3" class="fg-l"/><rect x="778" y="309.4" width="533.6" height="6" rx="3" class="fg-l"/><rect x="778" y="325.5" width="516.2" height="6" rx="3" class="fg-l"/><rect x="778" y="341.6" width="516.2" height="6" rx="3" class="fg-l"/><rect x="778" y="357.7" width="288.7" height="6" rx="3" class="fg-l"/><rect x="778" y="392" width="520.3" height="6" rx="3" class="fg-l"/><rect x="778" y="408.2" width="539.4" height="6" rx="3" class="fg-l fg-l-cite"/><rect x="778" y="424.3" width="498.1" height="6" rx="3" class="fg-l"/><rect x="778" y="440.4" width="325.2" height="6" rx="3" class="fg-l"/><rect x="778" y="474.7" width="512.5" height="6" rx="3" class="fg-l"/><rect x="778" y="490.8" width="494.5" height="6" rx="3" class="fg-l"/><rect x="778" y="507" width="253.3" height="6" rx="3" class="fg-l"/><rect x="778" y="541.3" width="528.4" height="6" rx="3" class="fg-l"/><rect x="778" y="557.4" width="534.7" height="6" rx="3" class="fg-l"/><rect x="778" y="573.5" width="476.3" height="6" rx="3" class="fg-l"/><rect x="778" y="589.6" width="346.4" height="6" rx="3" class="fg-l"/><rect x="778" y="624" width="498.8" height="6" rx="3" class="fg-l"/><rect x="778" y="640.1" width="479.5" height="6" rx="3" class="fg-l"/><rect x="778" y="656.2" width="205.2" height="6" rx="3" class="fg-l"/><rect x="778" y="690.5" width="484.6" height="6" rx="3" class="fg-l"/><rect x="778" y="706.6" width="516" height="6" rx="3" class="fg-l"/><rect x="778" y="722.8" width="478.8" height="6" rx="3" class="fg-l"/><rect x="778" y="738.9" width="502.7" height="6" rx="3" class="fg-l"/><rect x="778" y="755" width="303.3" height="6" rx="3" class="fg-l"/><rect x="778" y="789.3" width="538" height="6" rx="3" class="fg-l"/><rect x="778" y="805.4" width="535.2" height="6" rx="3" class="fg-l"/><rect x="778" y="821.6" width="360" height="6" rx="3" class="fg-l"/></g>
+<clipPath id="fgh-c0"><polygon points="1113.2,393 1094.9,479.4 1015,410"/></clipPath>
+<clipPath id="fgh-c1"><polygon points="1094.9,479.4 1056.4,485.6 1015,410"/></clipPath>
+<clipPath id="fgh-c2"><polygon points="1056.4,485.6 1011,500.6 1015,410"/></clipPath>
+<clipPath id="fgh-c3"><polygon points="1011,500.6 942.3,481.7 1015,410"/></clipPath>
+<clipPath id="fgh-c4"><polygon points="942.3,481.7 917,437.6 1015,410"/></clipPath>
+<clipPath id="fgh-c5"><polygon points="917,437.6 937.3,392 1015,410"/></clipPath>
+<clipPath id="fgh-c6"><polygon points="937.3,392 955.5,328 1015,410"/></clipPath>
+<clipPath id="fgh-c7"><polygon points="955.5,328 1009.8,316.2 1015,410"/></clipPath>
+<clipPath id="fgh-c8"><polygon points="1009.8,316.2 1061.9,311.1 1015,410"/></clipPath>
+<clipPath id="fgh-c9"><polygon points="1061.9,311.1 1107.2,358.7 1015,410"/></clipPath>
+<clipPath id="fgh-c10"><polygon points="1107.2,358.7 1113.2,393 1015,410"/></clipPath>
+<clipPath id="fgh-c11"><polygon points="1113.2,393 1227.9,373.2 1204.6,574.8 1094.9,479.4"/></clipPath>
+<clipPath id="fgh-c12"><polygon points="1094.9,479.4 1204.6,574.8 1153.3,662.7 1056.4,485.6"/></clipPath>
+<clipPath id="fgh-c13"><polygon points="1056.4,485.6 1153.3,662.7 1003.4,676.7 1011,500.6"/></clipPath>
+<clipPath id="fgh-c14"><polygon points="1011,500.6 1003.4,676.7 827.7,594.6 942.3,481.7"/></clipPath>
+<clipPath id="fgh-c15"><polygon points="942.3,481.7 827.7,594.6 767.6,479.6 917,437.6"/></clipPath>
+<clipPath id="fgh-c16"><polygon points="917,437.6 767.6,479.6 735.3,345.4 937.3,392"/></clipPath>
+<clipPath id="fgh-c17"><polygon points="937.3,392 735.3,345.4 846.6,177.9 955.5,328"/></clipPath>
+<clipPath id="fgh-c18"><polygon points="955.5,328 846.6,177.9 1001.8,171.9 1009.8,316.2"/></clipPath>
+<clipPath id="fgh-c19"><polygon points="1009.8,316.2 1001.8,171.9 1115.8,197.5 1061.9,311.1"/></clipPath>
+<clipPath id="fgh-c20"><polygon points="1061.9,311.1 1115.8,197.5 1259.9,273.6 1107.2,358.7"/></clipPath>
+<clipPath id="fgh-c21"><polygon points="1107.2,358.7 1259.9,273.6 1227.9,373.2 1113.2,393"/></clipPath>
+<clipPath id="fgh-c22"><polygon points="1204.6,574.8 1227.9,373.2 1355.2,351.1 1382.3,522.4 1325.4,679.7"/></clipPath>
+<clipPath id="fgh-c23"><polygon points="1204.6,574.8 1325.4,679.7 1224.2,792.3 1153.3,662.7"/></clipPath>
+<clipPath id="fgh-c24"><polygon points="1153.3,662.7 1224.2,792.3 995,867.5 1003.4,676.7"/></clipPath>
+<clipPath id="fgh-c25"><polygon points="1003.4,676.7 995,867.5 770.3,749.8 756.8,664.5 827.7,594.6"/></clipPath>
+<clipPath id="fgh-c26"><polygon points="827.7,594.6 756.8,664.5 729.2,490.4 767.6,479.6"/></clipPath>
+<clipPath id="fgh-c27"><polygon points="767.6,479.6 729.2,490.4 705.2,338.4 735.3,345.4"/></clipPath>
+<clipPath id="fgh-c28"><polygon points="846.6,177.9 735.3,345.4 705.2,338.4 666.7,95.4 774.4,78.3"/></clipPath>
+<clipPath id="fgh-c29"><polygon points="846.6,177.9 774.4,78.3 994.7,43.4 1001.8,171.9"/></clipPath>
+<clipPath id="fgh-c30"><polygon points="1115.8,197.5 1001.8,171.9 994.7,43.4 1146.6,19.3 1184.5,52.9"/></clipPath>
+<clipPath id="fgh-c31"><polygon points="1259.9,273.6 1115.8,197.5 1184.5,52.9 1323.5,151.4 1336.2,231.2"/></clipPath>
+<clipPath id="fgh-c32"><polygon points="1259.9,273.6 1336.2,231.2 1355.2,351.1 1227.9,373.2"/></clipPath>
+<clipPath id="fgh-c33"><polygon points="1382.3,522.4 1420.3,762.2 1325.4,679.7"/></clipPath>
+<clipPath id="fgh-c35"><polygon points="995,867.5 1224.2,792.3 1267.2,871 993,914.4"/></clipPath>
+<clipPath id="fgh-c36"><polygon points="770.3,749.8 995,867.5 993,914.4 801.2,944.8"/></clipPath>
+<clipPath id="fgh-c37"><polygon points="1204.8,10.1 1184.5,52.9 1146.6,19.3"/></clipPath></defs>
+<ellipse cx="1040" cy="440" rx="620" ry="520" fill="url(#fg-glow)"/>
+<g class="fg-shards">
+<g class="fg-float fg-shard" style="--d:0.58;--ox:7.7;--oy:2.3;--i:0"><g transform="translate(5.9 1.7) rotate(0.5 1074.4 427.5)"><polygon points="1113.2,393 1094.9,479.4 1015,410" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c0)"/><polygon points="1113.2,393 1094.9,479.4 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.35;--ox:5.1;--oy:6.1;--i:1"><g transform="translate(2.7 3.3) rotate(-0.5 1055.4 458.3)"><polygon points="1094.9,479.4 1056.4,485.6 1015,410" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c1)"/><polygon points="1094.9,479.4 1056.4,485.6 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.56;--ox:1.8;--oy:7.8;--i:2"><g transform="translate(1.3 5.6) rotate(0 1027.5 465.4)"><polygon points="1056.4,485.6 1011,500.6 1015,410" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c2)"/><polygon points="1056.4,485.6 1011,500.6 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.62;--ox:-3.4;--oy:7.2;--i:3"><g transform="translate(-1.8 3.8) rotate(-0.2 989.4 464.1)"><polygon points="1011,500.6 942.3,481.7 1015,410" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c3)"/><polygon points="1011,500.6 942.3,481.7 1015,410" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.54;--ox:-6.9;--oy:4;--i:4"><g transform="translate(-3 1.8) rotate(0.5 958.1 443.1)"><polygon points="942.3,481.7 917,437.6 1015,410" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c4)"/><polygon points="942.3,481.7 917,437.6 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.64;--ox:-8;--oy:0.4;--i:5"><g transform="translate(-6.2 0.3) rotate(-0.4 956.4 413.2)"><polygon points="917,437.6 937.3,392 1015,410" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c5)"/><polygon points="917,437.6 937.3,392 1015,410" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.41;--ox:-6.5;--oy:-4.7;--i:6"><g transform="translate(-3.5 -2.5) rotate(-0.4 969.3 376.7)"><polygon points="937.3,392 955.5,328 1015,410" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c6)"/><polygon points="937.3,392 955.5,328 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.56;--ox:-2.8;--oy:-7.5;--i:7"><g transform="translate(-2 -5.5) rotate(0.3 993.4 351.4)"><polygon points="955.5,328 1009.8,316.2 1015,410" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c7)"/><polygon points="955.5,328 1009.8,316.2 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.39;--ox:1.7;--oy:-7.8;--i:8"><g transform="translate(0.8 -3.7) rotate(0.5 1028.9 345.8)"><polygon points="1009.8,316.2 1061.9,311.1 1015,410" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c8)"/><polygon points="1009.8,316.2 1061.9,311.1 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.61;--ox:5.4;--oy:-5.9;--i:9"><g transform="translate(2.5 -2.6) rotate(0.5 1061.4 359.9)"><polygon points="1061.9,311.1 1107.2,358.7 1015,410" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c9)"/><polygon points="1061.9,311.1 1107.2,358.7 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.42;--ox:7.5;--oy:-2.7;--i:10"><g transform="translate(5.5 -2) rotate(-0.1 1078.5 387.2)"><polygon points="1107.2,358.7 1113.2,393 1015,410" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c10)"/><polygon points="1107.2,358.7 1113.2,393 1015,410" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.82;--ox:17.2;--oy:5.3;--i:11"><g transform="translate(12.6 3.9) rotate(-0.8 1160.1 455.1)"><polygon points="1113.2,393 1227.9,373.2 1204.6,574.8 1094.9,479.4" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c11)"/><polygon points="1113.2,393 1227.9,373.2 1204.6,574.8 1094.9,479.4" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.92;--ox:11.2;--oy:14.1;--i:12"><g transform="translate(8 10) rotate(0.4 1127.3 550.6)"><polygon points="1094.9,479.4 1204.6,574.8 1153.3,662.7 1056.4,485.6" fill="url(#fg-f1)"/><use href="#fgh-text" clip-path="url(#fgh-c12)"/><polygon points="1094.9,479.4 1204.6,574.8 1153.3,662.7 1056.4,485.6" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.79;--ox:4.2;--oy:17.5;--i:13"><g transform="translate(3.1 13) rotate(-1 1056 581.4)"><polygon points="1056.4,485.6 1153.3,662.7 1003.4,676.7 1011,500.6" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c13)"/><polygon points="1056.4,485.6 1153.3,662.7 1003.4,676.7 1011,500.6" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.98;--ox:-7.4;--oy:16.4;--i:14"><g transform="translate(-6.2 13.8) rotate(1.2 946.1 563.4)"><polygon points="1011,500.6 1003.4,676.7 827.7,594.6 942.3,481.7" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c14)"/><polygon points="1011,500.6 1003.4,676.7 827.7,594.6 942.3,481.7" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.87;--ox:-15.5;--oy:9.1;--i:15"><g transform="translate(-9.4 5.5) rotate(0 863.7 498.4)"><polygon points="942.3,481.7 827.7,594.6 767.6,479.6 917,437.6" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c15)"/><polygon points="942.3,481.7 827.7,594.6 767.6,479.6 917,437.6" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.83;--ox:-18;--oy:0.4;--i:16"><g transform="translate(-13.8 0.3) rotate(-1 839.3 413.7)"><polygon points="917,437.6 767.6,479.6 735.3,345.4 937.3,392" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c16)"/><polygon points="917,437.6 767.6,479.6 735.3,345.4 937.3,392" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.85;--ox:-14.9;--oy:-10.1;--i:17"><g transform="translate(-11.7 -8) rotate(0.2 868.7 310.8)"><polygon points="937.3,392 735.3,345.4 846.6,177.9 955.5,328" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c17)"/><polygon points="937.3,392 735.3,345.4 846.6,177.9 955.5,328" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.79;--ox:-6.4;--oy:-16.8;--i:18"><g transform="translate(-5.7 -15.1) rotate(-1.5 953.4 248.5)"><polygon points="955.5,328 846.6,177.9 1001.8,171.9 1009.8,316.2" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c18)"/><polygon points="955.5,328 846.6,177.9 1001.8,171.9 1009.8,316.2" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.77;--ox:3.5;--oy:-17.6;--i:19"><g transform="translate(3.1 -15.6) rotate(-0.7 1047.3 249.2)"><polygon points="1009.8,316.2 1001.8,171.9 1115.8,197.5 1061.9,311.1" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c19)"/><polygon points="1009.8,316.2 1001.8,171.9 1115.8,197.5 1061.9,311.1" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.95;--ox:12.5;--oy:-12.9;--i:20"><g transform="translate(7.3 -7.5) rotate(0.9 1136.2 285.2)"><polygon points="1061.9,311.1 1115.8,197.5 1259.9,273.6 1107.2,358.7" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c20)"/><polygon points="1061.9,311.1 1115.8,197.5 1259.9,273.6 1107.2,358.7" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.71;--ox:16.9;--oy:-6.3;--i:21"><g transform="translate(14.5 -5.4) rotate(1.5 1177.1 349.6)"><polygon points="1107.2,358.7 1259.9,273.6 1227.9,373.2 1113.2,393" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c21)"/><polygon points="1107.2,358.7 1259.9,273.6 1227.9,373.2 1113.2,393" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.06;--ox:26.7;--oy:8.5;--i:22"><g transform="translate(30.3 9.6) rotate(1.3 1299.1 500.2)"><polygon points="1204.6,574.8 1227.9,373.2 1355.2,351.1 1382.3,522.4 1325.4,679.7" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c22)"/><polygon points="1204.6,574.8 1227.9,373.2 1355.2,351.1 1382.3,522.4 1325.4,679.7" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.05;--ox:17.4;--oy:21.9;--i:23"><g transform="translate(13.3 16.8) rotate(-1.3 1226.9 677.4)"><polygon points="1204.6,574.8 1325.4,679.7 1224.2,792.3 1153.3,662.7" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c23)"/><polygon points="1204.6,574.8 1325.4,679.7 1224.2,792.3 1153.3,662.7" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.11;--ox:6.3;--oy:27.3;--i:24"><g transform="translate(5.2 22.2) rotate(-1.2 1094 749.8)"><polygon points="1153.3,662.7 1224.2,792.3 995,867.5 1003.4,676.7" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c24)"/><polygon points="1153.3,662.7 1224.2,792.3 995,867.5 1003.4,676.7" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.18;--ox:-12.1;--oy:25.2;--i:25"><g transform="translate(-11.8 24.6) rotate(1.6 870.7 710.6)"><polygon points="1003.4,676.7 995,867.5 770.3,749.8 756.8,664.5 827.7,594.6" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c25)"/><polygon points="1003.4,676.7 995,867.5 770.3,749.8 756.8,664.5 827.7,594.6" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.07;--ox:-24;--oy:14.4;--i:26"><g transform="translate(-22.5 13.5) rotate(-0.3 770.4 557.3)"><polygon points="827.7,594.6 756.8,664.5 729.2,490.4 767.6,479.6" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c26)"/><polygon points="827.7,594.6 756.8,664.5 729.2,490.4 767.6,479.6" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.33;--ox:-28;--oy:0.3;--i:27"><g transform="translate(-36 0.4) rotate(-1.1 734.3 413.5)"><polygon points="767.6,479.6 729.2,490.4 705.2,338.4 735.3,345.4" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c27)"/><polygon points="767.6,479.6 729.2,490.4 705.2,338.4 735.3,345.4" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.10;--ox:-22.4;--oy:-16.8;--i:28"><g transform="translate(-18.5 -13.9) rotate(0.3 745.6 207.1)"><polygon points="846.6,177.9 735.3,345.4 705.2,338.4 666.7,95.4 774.4,78.3" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c28)"/><polygon points="846.6,177.9 735.3,345.4 705.2,338.4 666.7,95.4 774.4,78.3" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.19;--ox:-9.9;--oy:-26.2;--i:29"><g transform="translate(-10.8 -28.5) rotate(0.2 904.4 117.9)"><polygon points="846.6,177.9 774.4,78.3 994.7,43.4 1001.8,171.9" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c29)"/><polygon points="846.6,177.9 774.4,78.3 994.7,43.4 1001.8,171.9" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.05;--ox:6.4;--oy:-27.3;--i:30"><g transform="translate(6.1 -25.8) rotate(-0.6 1088.7 97)"><polygon points="1115.8,197.5 1001.8,171.9 994.7,43.4 1146.6,19.3 1184.5,52.9" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c30)"/><polygon points="1115.8,197.5 1001.8,171.9 994.7,43.4 1146.6,19.3 1184.5,52.9" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.33;--ox:19.8;--oy:-19.8;--i:31"><g transform="translate(15 -14.9) rotate(-0.9 1244 181.3)"><polygon points="1259.9,273.6 1115.8,197.5 1184.5,52.9 1323.5,151.4 1336.2,231.2" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c31)"/><polygon points="1259.9,273.6 1115.8,197.5 1184.5,52.9 1323.5,151.4 1336.2,231.2" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.34;--ox:26.3;--oy:-9.6;--i:32"><g transform="translate(25.3 -9.3) rotate(1.1 1294.8 307.3)"><polygon points="1259.9,273.6 1336.2,231.2 1355.2,351.1 1227.9,373.2" fill="url(#fg-f4)"/><use href="#fgh-text" clip-path="url(#fgh-c32)"/><polygon points="1259.9,273.6 1336.2,231.2 1355.2,351.1 1227.9,373.2" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.52;--ox:31.5;--oy:21.3;--i:33"><g transform="translate(39.7 26.9) rotate(-0.5 1376 654.8)"><polygon points="1382.3,522.4 1420.3,762.2 1325.4,679.7" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c33)"/><polygon points="1382.3,522.4 1420.3,762.2 1325.4,679.7" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.60;--ox:8.6;--oy:37;--i:35"><g transform="translate(10.8 46.6) rotate(0.7 1119.8 861.3)"><polygon points="995,867.5 1224.2,792.3 1267.2,871 993,914.4" fill="url(#fg-f3)"/><use href="#fgh-text" clip-path="url(#fgh-c35)"/><polygon points="995,867.5 1224.2,792.3 1267.2,871 993,914.4" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.70;--ox:-10;--oy:36.7;--i:36"><g transform="translate(-14.9 54.6) rotate(1.1 889.9 869.1)"><polygon points="770.3,749.8 995,867.5 993,914.4 801.2,944.8" fill="url(#fg-f2)"/><use href="#fgh-text" clip-path="url(#fgh-c36)"/><polygon points="770.3,749.8 995,867.5 993,914.4 801.2,944.8" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:1.51;--ox:14.9;--oy:-34.9;--i:37"><g transform="translate(23.1 -53.9) rotate(1.5 1178.6 27.4)"><polygon points="1204.8,10.1 1184.5,52.9 1146.6,19.3" fill="url(#fg-f0)"/><use href="#fgh-text" clip-path="url(#fgh-c37)"/><polygon points="1204.8,10.1 1184.5,52.9 1146.6,19.3" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+</g>
+<g class="fg-float fg-net" style="--d:1.6;--ox:0;--oy:-6"><line x1="868" y1="250" x2="1010" y2="300"/><line x1="1010" y1="300" x2="1170" y2="236"/><line x1="1170" y1="236" x2="1255" y2="392"/><line x1="1010" y1="300" x2="1128" y2="520"/><line x1="1255" y1="392" x2="1128" y2="520"/><line x1="1128" y1="520" x2="930" y2="560"/><line x1="1128" y1="520" x2="1218" y2="640"/><line x1="1255" y1="392" x2="1218" y2="640"/><circle cx="868" cy="250" r="2.6"/><circle cx="1010" cy="300" r="4"/><circle cx="1170" cy="236" r="2.6"/><circle cx="1255" cy="392" r="2.6"/><circle cx="1128" cy="520" r="4"/><circle cx="930" cy="560" r="2.6"/><circle cx="1218" cy="640" r="2.6"/></g>
+</svg>
+<span class="glint" style="--d:.5" aria-hidden="true"></span>
+      </div>
+      <div class="facet-copy">
+        <h1 id="hero-title"><span data-i18n="hero.title">Ask your documents. Check every answer against its source.</span><span class="cite-chip" aria-hidden="true">[1]</span></h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions">
+          <a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+          <a class="button button-glass" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
+          <button class="button button-text" type="button" data-present><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10-6.5z"/></svg><span data-i18n="hero.present">Present</span></button>
+        </div>
+      </div>
+      <p class="hero-scroll" aria-hidden="true"><span data-i18n="hero.scroll">Scroll to see how an answer is built</span></p>
+    </section>
+
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+        <div class="present-bar">
+          <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+          <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+          <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+          <span data-present-count></span>
+        </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section" aria-labelledby="modes-title">
+      <div class="container split">
+        <div class="split-intro">
+          <h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div class="facet"><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+    <section class="end-cta" aria-labelledby="cta-title">
+      <div class="facet-field cta-field" data-field>
+<svg class="fg-cluster" viewBox="0 0 600 600" aria-hidden="true" focusable="false">
+<defs>
+<g id="fgc-text" transform="rotate(14 300 300)"><rect x="138" y="150" width="193.2" height="12" rx="3" class="fg-l fg-l-h"/><rect x="138" y="194" width="318.4" height="6" rx="3" class="fg-l"/><rect x="138" y="218.8" width="283.9" height="6" rx="3" class="fg-l"/><rect x="138" y="243.6" width="292.6" height="6" rx="3" class="fg-l"/><rect x="138" y="268.4" width="320.4" height="6" rx="3" class="fg-l"/><rect x="138" y="293.2" width="113.5" height="6" rx="3" class="fg-l"/><rect x="138" y="346" width="296.7" height="6" rx="3" class="fg-l"/><rect x="138" y="370.8" width="279.6" height="6" rx="3" class="fg-l"/><rect x="138" y="395.6" width="192" height="6" rx="3" class="fg-l"/><rect x="138" y="448.4" width="286.5" height="6" rx="3" class="fg-l"/></g>
+<clipPath id="fgc-c0"><polygon points="385.9,305.9 341.9,340.8 310,290"/></clipPath>
+<clipPath id="fgc-c1"><polygon points="341.9,340.8 282.2,365.5 310,290"/></clipPath>
+<clipPath id="fgc-c2"><polygon points="282.2,365.5 234,305.7 310,290"/></clipPath>
+<clipPath id="fgc-c3"><polygon points="234,305.7 249.6,248.3 310,290"/></clipPath>
+<clipPath id="fgc-c4"><polygon points="249.6,248.3 281.9,220.1 310,290"/></clipPath>
+<clipPath id="fgc-c5"><polygon points="281.9,220.1 346,228.9 310,290"/></clipPath>
+<clipPath id="fgc-c6"><polygon points="346,228.9 385.9,305.9 310,290"/></clipPath>
+<clipPath id="fgc-c7"><polygon points="385.9,305.9 473,324.1 412.6,453.2 341.9,340.8"/></clipPath>
+<clipPath id="fgc-c8"><polygon points="341.9,340.8 412.6,453.2 249.9,453.2 282.2,365.5"/></clipPath>
+<clipPath id="fgc-c9"><polygon points="282.2,365.5 249.9,453.2 121.1,329 234,305.7"/></clipPath>
+<clipPath id="fgc-c10"><polygon points="234,305.7 121.1,329 181.6,201.5 249.6,248.3"/></clipPath>
+<clipPath id="fgc-c11"><polygon points="249.6,248.3 181.6,201.5 242.3,121.7 281.9,220.1"/></clipPath>
+<clipPath id="fgc-c12"><polygon points="281.9,220.1 242.3,121.7 394.2,147 346,228.9"/></clipPath>
+<clipPath id="fgc-c13"><polygon points="346,228.9 394.2,147 473,324.1 385.9,305.9"/></clipPath>
+<clipPath id="fgc-c14"><polygon points="473,324.1 508.6,331.5 459.6,528.1 412.6,453.2"/></clipPath>
+<clipPath id="fgc-c15"><polygon points="249.9,453.2 412.6,453.2 459.6,528.1 453,554.6 232.8,499.7"/></clipPath>
+<clipPath id="fgc-c16"><polygon points="249.9,453.2 232.8,499.7 45.4,453 73.9,338.8 121.1,329"/></clipPath>
+<clipPath id="fgc-c17"><polygon points="121.1,329 73.9,338.8 118.9,158.3 181.6,201.5"/></clipPath>
+<clipPath id="fgc-c18"><polygon points="242.3,121.7 181.6,201.5 118.9,158.3 147,45.4 218.9,63.4"/></clipPath>
+<clipPath id="fgc-c19"><polygon points="242.3,121.7 218.9,63.4 414.7,112.2 394.2,147"/></clipPath>
+<clipPath id="fgc-c20"><polygon points="473,324.1 394.2,147 414.7,112.2 554.6,147 508.6,331.5"/></clipPath></defs>
+<ellipse cx="300" cy="300" rx="300" ry="280" fill="url(#fg-glow)"/>
+<g class="fg-shards">
+<g class="fg-float fg-shard" style="--d:0.34;--ox:6.8;--oy:4.2;--i:0"><g transform="translate(2.8 1.7) rotate(0.6 345.9 312.2)"><polygon points="385.9,305.9 341.9,340.8 310,290" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c0)"/><polygon points="385.9,305.9 341.9,340.8 310,290" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.36;--ox:0.3;--oy:8;--i:1"><g transform="translate(0.1 4.3) rotate(-0.6 311.4 332.1)"><polygon points="341.9,340.8 282.2,365.5 310,290" fill="url(#fg-f3)"/><use href="#fgc-text" clip-path="url(#fgc-c1)"/><polygon points="341.9,340.8 282.2,365.5 310,290" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.34;--ox:-6;--oy:5.3;--i:2"><g transform="translate(-2.3 2.1) rotate(-0.2 275.4 320.4)"><polygon points="282.2,365.5 234,305.7 310,290" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c2)"/><polygon points="282.2,365.5 234,305.7 310,290" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.34;--ox:-7.9;--oy:-1.5;--i:3"><g transform="translate(-4.1 -0.8) rotate(0.4 264.5 281.3)"><polygon points="234,305.7 249.6,248.3 310,290" fill="url(#fg-f4)"/><use href="#fgc-text" clip-path="url(#fgc-c3)"/><polygon points="234,305.7 249.6,248.3 310,290" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.32;--ox:-5;--oy:-6.3;--i:4"><g transform="translate(-1.9 -2.4) rotate(-0.6 280.5 252.8)"><polygon points="249.6,248.3 281.9,220.1 310,290" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c4)"/><polygon points="249.6,248.3 281.9,220.1 310,290" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.32;--ox:0.5;--oy:-8;--i:5"><g transform="translate(0.2 -3.4) rotate(-0.4 312.6 246.3)"><polygon points="281.9,220.1 346,228.9 310,290" fill="url(#fg-f3)"/><use href="#fgc-text" clip-path="url(#fgc-c5)"/><polygon points="281.9,220.1 346,228.9 310,290" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.22;--ox:7.4;--oy:-3;--i:6"><g transform="translate(3.1 -1.3) rotate(0.5 347.3 274.9)"><polygon points="346,228.9 385.9,305.9 310,290" fill="url(#fg-f3)"/><use href="#fgc-text" clip-path="url(#fgc-c6)"/><polygon points="346,228.9 385.9,305.9 310,290" class="fg-edge" stroke="url(#fg-e1)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.56;--ox:14.7;--oy:10.4;--i:7"><g transform="translate(13.4 9.5) rotate(0.5 403.3 356)"><polygon points="385.9,305.9 473,324.1 412.6,453.2 341.9,340.8" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c7)"/><polygon points="385.9,305.9 473,324.1 412.6,453.2 341.9,340.8" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.50;--ox:1.8;--oy:17.9;--i:8"><g transform="translate(1.4 13.9) rotate(1 321.7 403.2)"><polygon points="341.9,340.8 412.6,453.2 249.9,453.2 282.2,365.5" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c8)"/><polygon points="341.9,340.8 412.6,453.2 249.9,453.2 282.2,365.5" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.57;--ox:-13.8;--oy:11.5;--i:9"><g transform="translate(-12.2 10.2) rotate(1.3 221.8 363.3)"><polygon points="282.2,365.5 249.9,453.2 121.1,329 234,305.7" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c9)"/><polygon points="282.2,365.5 249.9,453.2 121.1,329 234,305.7" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.59;--ox:-17.8;--oy:-3;--i:10"><g transform="translate(-10.9 -1.8) rotate(-1.2 196.6 271.1)"><polygon points="234,305.7 121.1,329 181.6,201.5 249.6,248.3" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c10)"/><polygon points="234,305.7 121.1,329 181.6,201.5 249.6,248.3" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.59;--ox:-11;--oy:-14.2;--i:11"><g transform="translate(-6.4 -8.3) rotate(-0.8 238.8 197.9)"><polygon points="249.6,248.3 181.6,201.5 242.3,121.7 281.9,220.1" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c11)"/><polygon points="249.6,248.3 181.6,201.5 242.3,121.7 281.9,220.1" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.43;--ox:1;--oy:-18;--i:12"><g transform="translate(0.7 -12.1) rotate(-1 316.1 179.4)"><polygon points="281.9,220.1 242.3,121.7 394.2,147 346,228.9" fill="url(#fg-f2)"/><use href="#fgc-text" clip-path="url(#fgc-c12)"/><polygon points="281.9,220.1 242.3,121.7 394.2,147 346,228.9" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.51;--ox:16.5;--oy:-7.1;--i:13"><g transform="translate(10.1 -4.3) rotate(-0.6 399.8 251.5)"><polygon points="346,228.9 394.2,147 473,324.1 385.9,305.9" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c13)"/><polygon points="346,228.9 394.2,147 473,324.1 385.9,305.9" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.74;--ox:22.1;--oy:17.2;--i:14"><g transform="translate(17.2 13.4) rotate(-1.3 463.4 409.2)"><polygon points="473,324.1 508.6,331.5 459.6,528.1 412.6,453.2" fill="url(#fg-f2)"/><use href="#fgc-text" clip-path="url(#fgc-c14)"/><polygon points="473,324.1 508.6,331.5 459.6,528.1 412.6,453.2" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.76;--ox:6.7;--oy:27.2;--i:15"><g transform="translate(8.2 33.1) rotate(0 361.6 497.7)"><polygon points="249.9,453.2 412.6,453.2 459.6,528.1 453,554.6 232.8,499.7" fill="url(#fg-f1)"/><use href="#fgc-text" clip-path="url(#fgc-c15)"/><polygon points="249.9,453.2 412.6,453.2 459.6,528.1 453,554.6 232.8,499.7" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.80;--ox:-22.4;--oy:16.9;--i:16"><g transform="translate(-30.6 23.1) rotate(0.9 144.6 414.7)"><polygon points="249.9,453.2 232.8,499.7 45.4,453 73.9,338.8 121.1,329" fill="url(#fg-f3)"/><use href="#fgc-text" clip-path="url(#fgc-c16)"/><polygon points="249.9,453.2 232.8,499.7 45.4,453 73.9,338.8 121.1,329" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.64;--ox:-27.6;--oy:-4.9;--i:17"><g transform="translate(-34.9 -6.2) rotate(-1.1 123.9 256.9)"><polygon points="121.1,329 73.9,338.8 118.9,158.3 181.6,201.5" fill="url(#fg-f4)"/><use href="#fgc-text" clip-path="url(#fgc-c17)"/><polygon points="121.1,329 73.9,338.8 118.9,158.3 181.6,201.5" class="fg-edge" stroke="url(#fg-e2)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.70;--ox:-16.7;--oy:-22.4;--i:18"><g transform="translate(-17.2 -23.1) rotate(0.1 181.8 118.1)"><polygon points="242.3,121.7 181.6,201.5 118.9,158.3 147,45.4 218.9,63.4" fill="url(#fg-f2)"/><use href="#fgc-text" clip-path="url(#fgc-c18)"/><polygon points="242.3,121.7 181.6,201.5 118.9,158.3 147,45.4 218.9,63.4" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.69;--ox:1.2;--oy:-28;--i:19"><g transform="translate(0.9 -22.2) rotate(-1.3 317.5 111)"><polygon points="242.3,121.7 218.9,63.4 414.7,112.2 394.2,147" fill="url(#fg-f1)"/><use href="#fgc-text" clip-path="url(#fgc-c19)"/><polygon points="242.3,121.7 218.9,63.4 414.7,112.2 394.2,147" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+<g class="fg-float fg-shard" style="--d:0.64;--ox:25.2;--oy:-12.3;--i:20"><g transform="translate(29.2 -14.3) rotate(-1.2 469 212.4)"><polygon points="473,324.1 394.2,147 414.7,112.2 554.6,147 508.6,331.5" fill="url(#fg-f0)"/><use href="#fgc-text" clip-path="url(#fgc-c20)"/><polygon points="473,324.1 394.2,147 414.7,112.2 554.6,147 508.6,331.5" class="fg-edge" stroke="url(#fg-e0)"/></g></g>
+</g>
+</svg>
+<span class="glint glint-small" style="--d:.4" aria-hidden="true"></span>
+      </div>
+      <div class="container end-cta-inner">
+        <h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2>
+        <a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+    </section>
+  </main>
+
+  <footer class="site-footer">
+    <div class="bar">
+      <span class="brand-small">RAGIFY</span>
+      <span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span>
+    </div>
+  </footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/claude-facet-glass/style.css b/RAG/CODE/frontend/variants/claude-facet-glass/style.css
new file mode 100644
index 0000000..cf545e1
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-facet-glass/style.css
@@ -0,0 +1,943 @@
+/*
+  RAGIFY, facet-glass variant.
+  A near-black page; the backdrop is a document page shattered into glass facets, its text lines still
+  visible in each piece. The scroll story sits on a light pane, because the canvas draws dark ink.
+*/
+:root {
+  --night: #06070b;
+  --night-2: #0b0d14;
+  --glass: rgba(255, 255, 255, 0.045);
+  --glass-edge: rgba(255, 255, 255, 0.14);
+  --white: #f4f6fb;
+  --mist: #aab2c5;
+  --mist-2: #8a93a8;
+  --paper: #f5f7fb;
+  --surface: #ffffff;
+  --ink: #111a36;
+  --slate: #4e5a72;
+  --faint: #6b7590;
+  --rule: #dce2ec;
+  --blue: #2f5bea;
+  --violet: #7b5cff;
+  --teal: #0f9f94;
+  --marker: #ffd84d;
+
+  --sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
+  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
+  --page: min(1240px, calc(100% - 64px));
+  --header: 64px;
+
+  font-family: var(--sans);
+  font-size: 16px;
+  line-height: 1.55;
+  color: var(--white);
+  background: var(--night);
+  font-synthesis: none;
+  -webkit-font-smoothing: antialiased;
+}
+
+* { box-sizing: border-box; }
+
+html { scroll-behavior: smooth; }
+
+body {
+  margin: 0;
+  min-width: 320px;
+  background: var(--night);
+  overflow-x: hidden;
+}
+
+h1, h2, h3 { margin: 0; line-height: 1.1; font-weight: 650; letter-spacing: -0.02em; }
+p { margin: 0; }
+button { font: inherit; color: inherit; cursor: pointer; }
+a { color: inherit; text-decoration: none; }
+
+:focus-visible {
+  outline: 2px solid var(--marker);
+  outline-offset: 3px;
+  border-radius: 4px;
+}
+
+.skip {
+  position: absolute;
+  left: 16px;
+  top: -60px;
+  z-index: 100;
+  padding: 10px 16px;
+  border-radius: 8px;
+  background: var(--white);
+  color: var(--ink);
+  font-weight: 600;
+}
+
+.skip:focus { top: 12px; }
+
+.container { width: var(--page); margin: 0 auto; }
+
+/* ---------- Header: minimal, transparent over the hero, frosted once scrolled ---------- */
+.site-header {
+  position: fixed;
+  inset: 0 0 auto;
+  z-index: 40;
+  height: var(--header);
+  transition: background-color 0.4s var(--ease-out), border-color 0.4s var(--ease-out);
+  border-bottom: 1px solid transparent;
+}
+
+.site-header.scrolled {
+  background: rgba(6, 7, 11, 0.72);
+  border-bottom-color: rgba(255, 255, 255, 0.07);
+  -webkit-backdrop-filter: blur(14px) saturate(1.3);
+  backdrop-filter: blur(14px) saturate(1.3);
+}
+
+.bar {
+  width: var(--page);
+  height: 100%;
+  margin: 0 auto;
+  display: flex;
+  align-items: center;
+  justify-content: space-between;
+  gap: 16px;
+}
+
+.brand {
+  display: inline-flex;
+  align-items: center;
+  gap: 10px;
+  font-weight: 700;
+  font-size: 16px;
+  letter-spacing: 0.08em;
+}
+
+.brand-mark {
+  width: 24px;
+  height: 24px;
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 1.4;
+}
+
+.brand-mark circle { fill: currentColor; stroke: none; }
+
+.nav {
+  display: flex;
+  align-items: center;
+  gap: 28px;
+  font-size: 14px;
+}
+
+.nav-link {
+  color: var(--mist);
+  transition: color 0.2s;
+}
+
+.nav-link:hover { color: var(--white); }
+
+.lang-switch {
+  display: inline-flex;
+  padding: 3px;
+  border: 1px solid rgba(255, 255, 255, 0.14);
+  border-radius: 999px;
+  background: rgba(255, 255, 255, 0.04);
+}
+
+.lang-switch button {
+  min-width: 34px;
+  padding: 3px 9px;
+  border: 0;
+  border-radius: 999px;
+  background: transparent;
+  color: var(--mist);
+  font-size: 12px;
+  font-weight: 650;
+  letter-spacing: 0.06em;
+}
+
+.lang-switch button[aria-pressed="true"] {
+  background: var(--white);
+  color: var(--ink);
+}
+
+/* ---------- Buttons: small and quiet ---------- */
+.button {
+  display: inline-flex;
+  align-items: center;
+  justify-content: center;
+  gap: 8px;
+  min-height: 42px;
+  padding: 0 20px;
+  border: 1px solid transparent;
+  border-radius: 999px;
+  font-size: 14.5px;
+  font-weight: 600;
+  letter-spacing: 0.005em;
+  white-space: nowrap;
+  transition: background-color 0.25s var(--ease-out), border-color 0.25s var(--ease-out), color 0.25s, transform 0.2s var(--ease-out);
+}
+
+.button:active { transform: scale(0.97); }
+
+.button-primary {
+  background: var(--white);
+  color: var(--ink);
+  box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.4), 0 10px 30px -10px rgba(160, 150, 255, 0.55);
+}
+
+.button-primary:hover { background: #fff; }
+
+.button-glass {
+  border-color: rgba(255, 255, 255, 0.2);
+  background: rgba(255, 255, 255, 0.05);
+  color: var(--white);
+  -webkit-backdrop-filter: blur(8px);
+  backdrop-filter: blur(8px);
+}
+
+.button-glass:hover {
+  border-color: rgba(255, 255, 255, 0.45);
+  background: rgba(255, 255, 255, 0.09);
+}
+
+.button-text {
+  padding: 0 10px;
+  border: 0;
+  background: none;
+  color: var(--mist);
+}
+
+.button-text:hover { color: var(--white); }
+
+.button-text svg { width: 14px; height: 14px; fill: currentColor; }
+
+/* ---------- Hero: the shattered page ---------- */
+.facet-hero {
+  position: relative;
+  min-height: max(640px, 100vh);
+  min-height: max(640px, 100svh);
+  display: grid;
+  align-items: center;
+  overflow: hidden;
+  isolation: isolate;
+  background:
+    radial-gradient(ellipse 60% 70% at 75% 45%, rgba(47, 91, 234, 0.12), transparent 70%),
+    linear-gradient(180deg, #05060a 0%, var(--night) 60%, var(--night-2) 100%);
+}
+
+/* Fade the left side so the headline sits on dark, and the bottom into the next section. */
+.facet-hero::after {
+  content: "";
+  position: absolute;
+  inset: 0;
+  z-index: -1;
+  pointer-events: none;
+  background:
+    linear-gradient(90deg, rgba(6, 7, 11, 0.94) 0%, rgba(6, 7, 11, 0.72) 36%, rgba(6, 7, 11, 0.25) 56%, transparent 68%),
+    linear-gradient(0deg, var(--night-2) 0%, transparent 22%);
+}
+
+.facet-field {
+  position: absolute;
+  inset: 0;
+  z-index: -2;
+  pointer-events: none;
+}
+
+.fg-crystal, .fg-cluster {
+  display: block;
+  width: 100%;
+  height: 100%;
+}
+
+.fg-float {
+  transform: translate(calc((var(--ox) * var(--spread, 0) + var(--mx, 0) * var(--d)) * 1px),
+    calc((var(--oy) * var(--spread, 0) + var(--my, 0) * var(--d)) * 1px));
+}
+
+.fg-shard {
+  animation: shard-in 1.4s var(--ease-out) backwards;
+  animation-delay: calc(var(--i) * 22ms + 80ms);
+}
+
+@keyframes shard-in {
+  from { opacity: 0; }
+}
+
+.fg-edge {
+  fill: none;
+  stroke-width: 1;
+  stroke-linejoin: round;
+  vector-effect: non-scaling-stroke;
+}
+
+/* The page's text lines, seen through each facet. One line is the cited passage. */
+.fg-l { fill: rgba(255, 255, 255, 0.13); }
+.fg-l-h { fill: rgba(255, 255, 255, 0.24); }
+.fg-l-cite { fill: var(--marker); fill-opacity: 0.75; }
+
+.fg-net line {
+  stroke: rgba(214, 222, 255, 0.28);
+  stroke-width: 1;
+  vector-effect: non-scaling-stroke;
+}
+
+.fg-net circle { fill: rgba(236, 240, 255, 0.85); }
+
+/* The one glint sits on the impact point. It is HTML, not SVG: an endless animation inside the shard SVG
+   would repaint all of it every frame. --u is one viewBox unit under preserveAspectRatio="xMaxYMid slice". */
+.hero-field { container-type: size; }
+
+.glint {
+  --u: max(calc(100cqw / 1440), calc(100cqh / 900));
+  position: absolute;
+  left: calc(100% - 425 * var(--u));
+  top: calc(50% - 40 * var(--u));
+  width: calc(96 * var(--u));
+  aspect-ratio: 1;
+  margin: calc(-48 * var(--u)) 0 0 calc(-48 * var(--u));
+  transform: translate(calc(var(--mx, 0) * var(--d) * 1px), calc(var(--my, 0) * var(--d) * 1px));
+}
+
+.glint-small {
+  left: 51.67%;
+  top: 48.33%;
+  width: 14%;
+  margin: -7% 0 0 -7%;
+}
+
+.glint::before, .glint::after {
+  content: "";
+  position: absolute;
+  inset: 0;
+}
+
+.glint::before {
+  border-radius: 50%;
+  background: radial-gradient(circle, #fff 0, rgba(255, 246, 214, 0.75) 9%, rgba(255, 216, 77, 0.18) 38%, transparent 70%);
+  animation: glint-halo 7s ease-in-out infinite;
+}
+
+.glint::after {
+  inset: 22%;
+  background: #fff;
+  clip-path: polygon(50% 0, 54.5% 45.5%, 100% 50%, 54.5% 54.5%, 50% 100%, 45.5% 54.5%, 0 50%, 45.5% 45.5%);
+  animation: glint 7s ease-in-out infinite;
+}
+
+@keyframes glint {
+  0%, 70%, 100% { transform: scale(0.55) rotate(0deg); opacity: 0.75; }
+  80% { transform: scale(1.15) rotate(45deg); opacity: 1; }
+}
+
+@keyframes glint-halo {
+  0%, 70%, 100% { transform: scale(0.8); opacity: 0.55; }
+  80% { transform: scale(1.25); opacity: 1; }
+}
+
+.facet-copy {
+  width: var(--page);
+  margin: 0 auto;
+  padding: calc(var(--header) + 40px) 0 96px;
+}
+
+.facet-copy h1 {
+  max-width: 13.5ch;
+  font-size: clamp(42px, 6vw, 92px);
+  font-weight: 640;
+  line-height: 1.02;
+  letter-spacing: -0.035em;
+  text-wrap: balance;
+  color: #fff;
+}
+
+.cite-chip {
+  display: inline-block;
+  margin-left: 0.25em;
+  vertical-align: super;
+  font-size: 0.26em;
+  font-weight: 700;
+  letter-spacing: 0.02em;
+  color: var(--marker);
+  transform: translateY(-0.3em);
+}
+
+.lede {
+  margin-top: 28px;
+  max-width: 46ch;
+  font-size: clamp(16px, 1.25vw, 18.5px);
+  line-height: 1.6;
+  color: var(--mist);
+}
+
+.hero-actions {
+  margin-top: 36px;
+  display: flex;
+  flex-wrap: wrap;
+  align-items: center;
+  gap: 12px;
+}
+
+.hero-scroll {
+  position: absolute;
+  left: 50%;
+  bottom: 28px;
+  transform: translateX(-50%);
+  display: flex;
+  flex-direction: column;
+  align-items: center;
+  gap: 10px;
+  font-size: 12px;
+  letter-spacing: 0.08em;
+  text-transform: uppercase;
+  color: var(--mist-2);
+  white-space: nowrap;
+}
+
+.hero-scroll::after {
+  content: "";
+  width: 1px;
+  height: 34px;
+  background: linear-gradient(var(--mist), transparent);
+  animation: drip 2.4s var(--ease-out) infinite;
+  transform-origin: top;
+}
+
+@keyframes drip {
+  0% { transform: scaleY(0); opacity: 1; }
+  70% { transform: scaleY(1); opacity: 1; }
+  100% { transform: scaleY(1); opacity: 0; }
+}
+
+/* ---------- Story: a light glass pane over the dark page (the canvas draws dark ink) ---------- */
+.hero {
+  height: 1000vh;
+  position: relative;
+  background: var(--night-2);
+}
+
+.hero-pin {
+  position: sticky;
+  top: calc(var(--header) + 8px);
+  height: calc(100vh - var(--header) - 24px);
+  width: min(1480px, calc(100% - 32px));
+  margin: 0 auto;
+  padding: 0 clamp(20px, 3vw, 48px);
+  display: grid;
+  grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+  gap: 40px;
+  align-items: center;
+  overflow: hidden;
+  border-radius: 20px;
+  color: var(--ink);
+  background:
+    linear-gradient(115deg, rgba(255, 255, 255, 0.9) 0%, rgba(255, 255, 255, 0) 22%),
+    linear-gradient(160deg, #fbfcff 0%, var(--paper) 55%, #eef1f8 100%);
+  box-shadow:
+    inset 0 1px 0 #fff,
+    inset 0 0 0 1px rgba(255, 255, 255, 0.6),
+    0 0 0 1px rgba(255, 255, 255, 0.18),
+    0 40px 120px -30px rgba(123, 92, 255, 0.35),
+    0 24px 60px -20px rgba(0, 0, 0, 0.8);
+}
+
+/* A cut corner, where a facet edge catches the light. */
+.hero-pin::before {
+  content: "";
+  position: absolute;
+  top: 0;
+  right: 0;
+  width: 140px;
+  height: 140px;
+  pointer-events: none;
+  background: linear-gradient(225deg, var(--night-2) 0 48px, rgba(123, 92, 255, 0.55) 48px 49.5px, rgba(123, 92, 255, 0.08) 50px, transparent 90px);
+}
+
+.story {
+  grid-area: 1 / 1;
+  display: flex;
+  flex-direction: column;
+  gap: 36px;
+  align-self: center;
+}
+
+.steps {
+  display: flex;
+  flex-wrap: wrap;
+  gap: 14px 22px;
+}
+
+.phase p {
+  margin-bottom: 8px;
+  font-size: 12px;
+  font-weight: 650;
+  letter-spacing: 0.06em;
+  text-transform: uppercase;
+  color: var(--slate);
+}
+
+.phase > div { display: flex; gap: 6px; }
+
+.steps button {
+  width: 34px;
+  height: 34px;
+  padding: 0;
+  border: 1.5px solid var(--rule);
+  border-radius: 50%;
+  background: var(--surface);
+  color: var(--faint);
+  font-size: 13px;
+  font-weight: 700;
+  font-variant-numeric: tabular-nums;
+  transition: background-color 0.3s var(--ease-out), border-color 0.3s var(--ease-out), color 0.3s var(--ease-out), transform 0.3s var(--ease-out);
+}
+
+.steps button:hover { border-color: var(--violet); color: var(--violet); }
+
+.steps button.done {
+  border-color: var(--violet);
+  background: var(--violet);
+  color: #fff;
+}
+
+.steps button[aria-current="step"] {
+  border-color: var(--ink);
+  background: var(--ink);
+  color: #fff;
+  transform: scale(1.14);
+}
+
+.hero-pin :focus-visible, .present-bar :focus-visible { outline-color: var(--blue); }
+
+.captions { display: grid; }
+
+.captions article {
+  grid-area: 1 / 1;
+  opacity: 0;
+  transform: translateY(10px);
+  visibility: hidden;
+  transition: opacity 0.35s var(--ease-out), transform 0.45s var(--ease-out), visibility 0s linear 0.35s;
+}
+
+.captions article.active {
+  opacity: 1;
+  transform: none;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.08s, transform 0.55s var(--ease-out) 0.08s, visibility 0s;
+}
+
+.captions h2 {
+  display: flex;
+  align-items: baseline;
+  gap: 14px;
+  font-size: clamp(32px, 3.2vw, 48px);
+  font-weight: 700;
+  letter-spacing: -0.03em;
+}
+
+.caption-n {
+  font-size: 0.5em;
+  font-weight: 700;
+  letter-spacing: 0;
+  color: var(--violet);
+  font-variant-numeric: tabular-nums;
+}
+
+.captions p {
+  margin-top: 16px;
+  max-width: 34ch;
+  font-size: clamp(17px, 1.35vw, 21px);
+  line-height: 1.55;
+  color: var(--slate);
+}
+
+.hero-art {
+  position: relative;
+  height: min(860px, calc(100vh - 120px));
+  min-width: 0;
+}
+
+#hero-canvas {
+  display: block;
+  width: 100%;
+  height: 100%;
+}
+
+.story-tip {
+  position: absolute;
+  z-index: 2;
+  max-width: 300px;
+  padding: 9px 12px;
+  border: 1px solid var(--rule);
+  border-radius: 8px;
+  background: var(--surface);
+  box-shadow: 0 8px 24px rgba(17, 26, 54, 0.12);
+  font-size: 13.5px;
+  line-height: 1.45;
+  color: var(--ink);
+  pointer-events: none;
+}
+
+.scroll-hint {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 4px;
+  text-align: center;
+  font-size: 13px;
+  color: var(--faint);
+  transition: opacity 0.4s var(--ease-out);
+}
+
+.hero-pin:not([data-stage="0"]) .scroll-hint { opacity: 0; }
+
+/* Presentation: the story fills the screen and the keyboard drives it. */
+.present-bar { display: none; }
+
+body.presenting { overflow: hidden; }
+
+body.presenting .site-header, body.presenting .scroll-hint { display: none; }
+
+body.presenting .hero-pin {
+  position: fixed;
+  inset: 0;
+  z-index: 50;
+  width: 100vw;
+  height: 100vh;
+  padding: 4vh 3vw;
+  gap: 3vw;
+  grid-template-columns: minmax(340px, 26fr) 74fr;
+  border-radius: 0;
+  background: var(--paper);
+  box-shadow: none;
+}
+
+body.presenting .hero-pin::before { display: none; }
+
+body.presenting .hero-art { height: calc(100vh - 8vh); }
+
+body.presenting .captions h2 { font-size: clamp(36px, 3.6vw, 64px); }
+
+body.presenting .captions p { font-size: clamp(20px, 1.7vw, 30px); max-width: 30ch; }
+
+body.presenting .steps button { width: 40px; height: 40px; font-size: 15px; }
+
+body.presenting .present-bar {
+  position: absolute;
+  left: 3vw;
+  bottom: 4vh;
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  color: var(--slate);
+  font-size: 14px;
+}
+
+.present-bar button {
+  display: grid;
+  place-items: center;
+  width: 38px;
+  height: 38px;
+  padding: 0;
+  border: 1px solid var(--rule);
+  border-radius: 50%;
+  background: var(--surface);
+  color: var(--ink);
+}
+
+.present-bar button:hover { border-color: var(--ink); }
+
+.present-bar svg {
+  width: 18px;
+  height: 18px;
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 2;
+  stroke-linecap: round;
+  stroke-linejoin: round;
+}
+
+.present-bar span { margin-left: 8px; font-variant-numeric: tabular-nums; }
+
+/* ---------- Retrieval modes: six glass facets ---------- */
+.modes-section {
+  position: relative;
+  padding: 160px 0 140px;
+  background:
+    radial-gradient(ellipse 50% 60% at 10% 30%, rgba(123, 92, 255, 0.1), transparent 70%),
+    var(--night-2);
+}
+
+.split {
+  display: grid;
+  grid-template-columns: minmax(0, 4fr) minmax(0, 7fr);
+  gap: 72px;
+  align-items: start;
+}
+
+.split-intro { position: sticky; top: calc(var(--header) + 48px); }
+
+.split-intro h2 {
+  font-size: clamp(36px, 4vw, 60px);
+  letter-spacing: -0.035em;
+  color: #fff;
+}
+
+.split-intro > p:not(.signal-key) {
+  margin-top: 22px;
+  max-width: 42ch;
+  font-size: 17px;
+  color: var(--mist);
+}
+
+.signal-key {
+  margin-top: 28px;
+  display: flex;
+  flex-wrap: wrap;
+  gap: 8px 20px;
+  font-size: 14px;
+  color: #d5dbea;
+}
+
+.signal-key > span, .modes dt {
+  display: inline-flex;
+  align-items: center;
+  gap: 8px;
+}
+
+.sig { width: 10px; height: 10px; border-radius: 50%; flex: none; }
+.sig-meaning { background: #6f8dff; box-shadow: 0 0 10px rgba(111, 141, 255, 0.7); }
+.sig-keywords { background: #f5b52e; box-shadow: 0 0 10px rgba(245, 181, 46, 0.6); }
+.sig-graph { background: #3fc47a; box-shadow: 0 0 10px rgba(63, 196, 122, 0.6); }
+.sig-none { border: 1.5px solid #7d87a3; }
+.sigs { display: inline-flex; gap: 5px; margin-right: 6px; }
+
+.modes {
+  margin: 0;
+  display: grid;
+  grid-template-columns: repeat(2, minmax(0, 1fr));
+  gap: 16px;
+}
+
+/* Each card is a facet: frosted dark glass, one corner cut, the cut edge lit. */
+.facet {
+  --cut: 26px;
+  position: relative;
+  min-height: 190px;
+  padding: 28px 28px 30px;
+  border: 1px solid var(--glass-edge);
+  clip-path: polygon(0 0, calc(100% - var(--cut)) 0, 100% var(--cut), 100% 100%, 0 100%);
+  background:
+    linear-gradient(225deg, transparent 0 calc(var(--cut) * 0.707 - 0.6px), rgba(255, 255, 255, 0.55) calc(var(--cut) * 0.707 - 0.6px) calc(var(--cut) * 0.707 + 0.6px), transparent calc(var(--cut) * 0.707 + 0.6px)),
+    linear-gradient(155deg, rgba(255, 255, 255, 0.075) 0%, rgba(255, 255, 255, 0.015) 55%, rgba(255, 255, 255, 0.04) 100%);
+  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12);
+  transition: border-color 0.35s var(--ease-out), transform 0.35s var(--ease-out), background-color 0.35s;
+}
+
+.facet::after {
+  content: "";
+  position: absolute;
+  inset: 0;
+  pointer-events: none;
+  background: linear-gradient(115deg, transparent 30%, rgba(255, 255, 255, 0.07) 45%, transparent 60%);
+  opacity: 0;
+  transform: translateX(-30%);
+  transition: opacity 0.4s, transform 0.8s var(--ease-out);
+}
+
+.facet:hover {
+  border-color: rgba(255, 255, 255, 0.3);
+  transform: translateY(-3px);
+}
+
+.facet:hover::after { opacity: 1; transform: translateX(30%); }
+
+.modes dt {
+  font-size: 19px;
+  font-weight: 650;
+  letter-spacing: -0.01em;
+  color: #fff;
+}
+
+.modes dd {
+  margin: 14px 0 0;
+  font-size: 15.5px;
+  line-height: 1.55;
+  color: var(--mist);
+}
+
+.facet:first-child {
+  background:
+    linear-gradient(225deg, transparent 0 calc(var(--cut) * 0.707 - 0.6px), rgba(214, 205, 255, 0.8) calc(var(--cut) * 0.707 - 0.6px) calc(var(--cut) * 0.707 + 0.6px), transparent calc(var(--cut) * 0.707 + 0.6px)),
+    linear-gradient(155deg, rgba(123, 92, 255, 0.2) 0%, rgba(123, 92, 255, 0.03) 60%, rgba(255, 255, 255, 0.04) 100%);
+  border-color: rgba(170, 150, 255, 0.32);
+}
+
+/* ---------- Closing call to action ---------- */
+.end-cta {
+  position: relative;
+  padding: 160px 0;
+  overflow: hidden;
+  isolation: isolate;
+  background: var(--night-2);
+  border-top: 1px solid rgba(255, 255, 255, 0.06);
+}
+
+.cta-field {
+  left: auto;
+  right: max(-80px, calc(50% - 760px));
+  width: min(640px, 70vw);
+  top: 50%;
+  bottom: auto;
+  aspect-ratio: 1;
+  height: auto;
+  transform: translateY(-50%);
+}
+
+.end-cta-inner {
+  display: flex;
+  flex-direction: column;
+  align-items: flex-start;
+  gap: 32px;
+}
+
+.end-cta h2 {
+  max-width: 14ch;
+  font-size: clamp(36px, 5vw, 72px);
+  letter-spacing: -0.035em;
+  color: #fff;
+}
+
+/* ---------- Footer ---------- */
+.site-footer {
+  height: 88px;
+  border-top: 1px solid rgba(255, 255, 255, 0.07);
+  background: var(--night);
+  color: var(--mist-2);
+  font-size: 13px;
+}
+
+.brand-small { font-weight: 700; letter-spacing: 0.08em; color: var(--mist); }
+
+/* ---------- Narrow screens ---------- */
+@media (max-width: 900px) {
+  :root { --page: calc(100% - 40px); }
+
+  .facet-hero { align-items: end; }
+
+  .facet-hero::after {
+    background:
+      linear-gradient(0deg, var(--night) 0%, rgba(6, 7, 11, 0.9) 38%, rgba(6, 7, 11, 0.2) 66%, transparent 80%);
+  }
+
+  .facet-field { bottom: 30%; }
+
+  .facet-copy { padding: 40vh 0 88px; }
+
+  .hero-scroll { display: none; }
+
+  .hero-pin {
+    width: calc(100% - 16px);
+    padding: 0 16px;
+    grid-template-columns: 1fr;
+    grid-template-rows: auto minmax(0, 1fr);
+    gap: 8px;
+    align-items: start;
+    border-radius: 16px;
+  }
+
+  .hero-pin::before { width: 44px; height: 44px; background: linear-gradient(225deg, var(--night-2) 0 13px, rgba(123, 92, 255, 0.55) 13px 14.5px, transparent 30px); }
+
+  .hero-art { height: 100%; }
+
+  .story { gap: 14px; padding-top: 18px; }
+
+  .steps { gap: 8px 14px; }
+
+  .phase p { margin-bottom: 4px; font-size: 10.5px; }
+
+  .phase > div { gap: 4px; }
+
+  .steps button { width: 26px; height: 26px; font-size: 11px; }
+
+  .captions h2 { font-size: 24px; }
+
+  .captions p { margin-top: 6px; max-width: none; font-size: 15.5px; }
+
+  .hero-actions [data-present] { display: none; }
+
+  .split { grid-template-columns: 1fr; gap: 40px; }
+
+  .split-intro { position: static; }
+
+  .modes-section, .end-cta { padding: 96px 0; }
+
+  .cta-field { right: -30vw; width: 90vw; opacity: 0.55; }
+}
+
+@media (max-width: 600px) {
+  .nav { gap: 14px; }
+
+  .nav-link { display: none; }
+
+  .modes { grid-template-columns: 1fr; }
+
+  .facet { min-height: 0; }
+
+  .site-footer { height: auto; padding: 24px 0; }
+
+  .site-footer .bar { flex-direction: column; align-items: flex-start; gap: 6px; }
+}
+
+/* ---------- Reduced motion ---------- */
+@media (prefers-reduced-motion: reduce) {
+  html { scroll-behavior: auto; }
+
+  *, *::before, *::after {
+    animation-duration: 0.01ms !important;
+    animation-iteration-count: 1 !important;
+    transition-duration: 0.01ms !important;
+  }
+
+  .fg-float, .glint { transform: none; }
+
+  .hero-scroll::after { display: none; }
+
+  /* No animation, so no scroll track: the rail picks a stage and the canvas shows its final frame. */
+  .hero { height: auto; padding: 24px 0; }
+
+  .hero-pin.reduced {
+    position: static;
+    height: auto;
+    min-height: 760px;
+    grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+    grid-template-rows: auto auto;
+    padding: 48px clamp(20px, 3vw, 48px);
+  }
+
+  .hero-pin.reduced .story {
+    grid-area: auto;
+    grid-column: 1;
+  }
+
+  .hero-pin.reduced .hero-art {
+    grid-column: 2;
+    grid-row: 1 / span 2;
+  }
+
+  .scroll-hint { display: none; }
+}
+
+@media (prefers-reduced-motion: reduce) and (max-width: 900px) {
+  .hero-pin.reduced {
+    grid-template-columns: 1fr;
+    grid-template-rows: auto auto 420px;
+    min-height: 0;
+    padding: 24px 16px;
+  }
+
+  .hero-pin.reduced .hero-art {
+    grid-column: 1;
+    grid-row: auto;
+    height: 420px;
+  }
+}
diff --git a/RAG/CODE/frontend/variants/claude-facet-glass/variant.mjs b/RAG/CODE/frontend/variants/claude-facet-glass/variant.mjs
new file mode 100644
index 0000000..8574e77
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-facet-glass/variant.mjs
@@ -0,0 +1,68 @@
+// Facet-glass landing page: language, logo, the scroll story, and the shattered-page backdrop.
+import { initStory } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: { 'fg.skip': 'Skip to content' },
+  fr: { 'fg.skip': 'Aller au contenu' },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+initStory(document.getElementById('hero-canvas'));
+
+const header = document.querySelector('[data-header]');
+const onScrollHeader = () => header?.classList.toggle('scrolled', window.scrollY > 8);
+window.addEventListener('scroll', onScrollHeader, { passive: true });
+onScrollHeader();
+
+/* The glass: shards lean with the pointer (depth --d), open on arrival and spread as the hero scrolls away.
+   Values are written as CSS custom properties on each backdrop; style.css turns them into transforms. */
+const reduced = matchMedia('(prefers-reduced-motion: reduce)');
+const crystals = [...document.querySelectorAll('[data-field]')].map(el => ({ el, mx: 0, my: 0, spread: 0 }));
+const pointer = { x: 0, y: 0 };
+const ENTRANCE_MS = 1600;
+const born = performance.now();
+let frame = 0;
+
+const ease = x => 1 - (1 - x) ** 3;
+const tick = now => {
+  frame = 0;
+  if (reduced.matches) return;
+  const entrance = 1 - ease(Math.min(1, (now - born) / ENTRANCE_MS));
+  let moving = entrance > 0;
+  for (const c of crystals) {
+    const box = c.el.getBoundingClientRect();
+    if (box.bottom < -200 || box.top > window.innerHeight + 200) continue;
+    // 0 while the crystal is centred in view, growing as it leaves upward
+    const leave = Math.max(0, -box.top / Math.max(1, box.height));
+    const goal = { mx: pointer.x * 14, my: pointer.y * 10, spread: entrance * 1.6 + leave * 1.4 };
+    for (const key of ['mx', 'my', 'spread']) {
+      const delta = goal[key] - c[key];
+      c[key] += delta * .1;
+      if (Math.abs(delta) > .01) moving = true;
+    }
+    c.el.style.setProperty('--mx', c.mx.toFixed(2));
+    c.el.style.setProperty('--my', c.my.toFixed(2));
+    c.el.style.setProperty('--spread', c.spread.toFixed(3));
+  }
+  if (moving && !document.hidden) frame = requestAnimationFrame(tick);
+};
+const wake = () => { if (!frame && !reduced.matches) frame = requestAnimationFrame(tick); };
+
+window.addEventListener('pointermove', event => {
+  if (event.pointerType !== 'mouse') return;
+  pointer.x = event.clientX / window.innerWidth * 2 - 1;
+  pointer.y = event.clientY / window.innerHeight * 2 - 1;
+  wake();
+}, { passive: true });
+window.addEventListener('scroll', wake, { passive: true });
+document.addEventListener('visibilitychange', wake);
+reduced.addEventListener('change', () => {
+  if (!reduced.matches) { wake(); return; }
+  crystals.forEach(c => ['--mx', '--my', '--spread'].forEach(name => c.el.style.removeProperty(name)));
+});
+wake();
diff --git a/RAG/CODE/frontend/variants/claude-sky-tear/NOTES.md b/RAG/CODE/frontend/variants/claude-sky-tear/NOTES.md
new file mode 100644
index 0000000..242723d
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-sky-tear/NOTES.md
@@ -0,0 +1,22 @@
+# claude-sky-tear
+
+## Taken from the template
+- Top half is a bright blue sky with soft white clouds. The clouds are SVG puffs with a turbulence filter and drift slowly.
+- A torn hole in the sky, with ragged white paper edges, shows a different surface behind it.
+- Below, on pale paper, a centred editorial serif headline, then the product view (the story canvas).
+- Later sections pair an interface panel with classical collage imagery: a drawn marble bust in front of a torn patch of sky.
+- The closing call to action is a band of sky torn top and bottom.
+
+## Adapted for RAGIFY
+- The main tear shows the source behind an answer: the cited passage from the story's worked example (Supplier contract, Clause 7), highlighted. A taped answer strip on the sky carries the example answer with its citations, and a dashed thread runs from citation [3] to the passage it points to.
+- A second, smaller tear shows the knowledge graph around that passage (Porto warehouse, Nortrans, Lisbon, Clause 7).
+- All of the hero text comes from the story example in `js/story.mjs`. It is registered in EN and FR under `sky.*` keys.
+- Motion: on load the tear rips open over about 1.1 s and the marker sweeps across the cited passage. Scrolling widens the tear slightly. The clouds and the collage pieces move with the pointer at different depths. With reduced motion the tear is drawn fully open and nothing moves.
+- Tear outlines are generated in `variant.mjs` from seeded noise, so each tear keeps the same shape on every visit. Each hole is clipped through an `objectBoundingBox` clipPath, so it scales with the layout.
+- The story uses the unchanged `js/story.mjs` on a torn white sheet held with tape. On narrow screens the sheet and tape are hidden and the canvas sits directly on the pale paper.
+- There is no Sign in anywhere. "Open workspace" links to `/#workspace`.
+
+## Unfinished / known limits
+- The bust is a stylised vector drawing, not a sculpted rendering.
+- On screens 900 px wide and below, the Present button is hidden, as on the current site. The two hero tears become one, and the answer strip sits above it.
+- Reduced-motion layout uses the rules copied from the current site. It was not checked in a browser with reduced motion forced on.
diff --git a/RAG/CODE/frontend/variants/claude-sky-tear/index.html b/RAG/CODE/frontend/variants/claude-sky-tear/index.html
new file mode 100644
index 0000000..a6e7a86
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-sky-tear/index.html
@@ -0,0 +1,237 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#1656c8">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main" data-i18n="sky.skip">Skip to content</a>
+
+  <header class="site-header" data-header>
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home">
+        <svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>
+        RAGIFY
+      </a>
+      <nav aria-label="Main navigation" class="nav" data-i18n-attr="aria-label:nav.main">
+        <a class="nav-link" href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a class="nav-link" href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
+          <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
+        </div>
+        <a class="button button-header" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </nav>
+    </div>
+  </header>
+
+  <main id="main">
+    <!-- The sky: a torn hole shows the source passage behind an answer. -->
+    <section class="sky" id="top" aria-labelledby="hero-title" data-sky>
+      <div class="sky-clouds" aria-hidden="true">
+        <svg class="cloud" data-depth="0.35" style="--x:-4%;--y:14%;--w:34vw;--drift:46s" viewBox="0 0 400 140"><use href="#cloud-a"/></svg>
+        <svg class="cloud" data-depth="0.6" style="--x:62%;--y:4%;--w:30vw;--drift:58s" viewBox="0 0 400 140"><use href="#cloud-b"/></svg>
+        <svg class="cloud" data-depth="0.9" style="--x:74%;--y:58%;--w:38vw;--drift:40s" viewBox="0 0 400 140"><use href="#cloud-a"/></svg>
+        <svg class="cloud" data-depth="0.5" style="--x:-8%;--y:64%;--w:40vw;--drift:52s" viewBox="0 0 400 140"><use href="#cloud-b"/></svg>
+        <svg class="cloud cloud-far" data-depth="0.2" style="--x:30%;--y:-6%;--w:22vw;--drift:70s" viewBox="0 0 400 140"><use href="#cloud-b"/></svg>
+      </div>
+
+      <div class="collage" aria-hidden="true">
+        <!-- Main tear: the cited passage, behind the sky. -->
+        <div class="tear tear-main" data-tear data-seed="7" data-rx="0.41" data-ry="0.4">
+          <svg class="tear-rim" viewBox="0 0 1 1" preserveAspectRatio="none">
+            <path class="rim-paper" data-rim/>
+            <path class="rim-fibre" data-fibre/>
+          </svg>
+          <div class="tear-hole" data-hole>
+            <div class="source" data-parallax="10">
+              <p class="source-head"><span class="kind">DOCX</span><span data-i18n="sky.doc">Supplier contract.docx</span></p>
+              <p class="passage" data-i18n="sky.c4">Nortrans supplies pallets to the Porto warehouse every Monday morning.</p>
+              <p class="passage" data-i18n="sky.c5">In September, Nortrans missed two shipments because of a strike.</p>
+              <p class="passage passage-cited"><mark data-cited><span data-i18n="sky.c6">Clause 7: late shipments get a 5-day grace period before penalties apply.</span></mark> <span class="chip">3</span></p>
+            </div>
+            <svg class="hole-shade" viewBox="0 0 1 1" preserveAspectRatio="none"><path data-shade/></svg>
+          </div>
+        </div>
+
+        <!-- Small tear: the knowledge graph the passage belongs to. -->
+        <div class="tear tear-graph" data-tear data-seed="23" data-rx="0.4" data-ry="0.39">
+          <svg class="tear-rim" viewBox="0 0 1 1" preserveAspectRatio="none">
+            <path class="rim-paper" data-rim/>
+            <path class="rim-fibre" data-fibre/>
+          </svg>
+          <div class="tear-hole night" data-hole>
+            <svg class="mini-graph" viewBox="-30 -26 300 222" data-parallax="16">
+              <g class="edges">
+                <line x1="62" y1="62" x2="150" y2="48"/><line x1="62" y1="62" x2="120" y2="122"/><line x1="120" y1="122" x2="190" y2="108"/>
+              </g>
+              <text class="rel" x="104" y="44" text-anchor="middle" data-i18n="sky.rel1">supplies</text>
+              <text class="rel" x="152" y="132" data-i18n="sky.rel2">covers</text>
+              <circle class="n-org" cx="62" cy="62" r="9"/><circle class="n-org" cx="120" cy="122" r="11"/>
+              <circle class="n-place" cx="150" cy="48" r="7"/><circle class="n-concept" cx="190" cy="108" r="8"/>
+              <text x="40" y="86" data-i18n="sky.e1">Porto warehouse</text>
+              <text x="84" y="150" data-i18n="sky.e2">Nortrans</text>
+              <text x="152" y="70" text-anchor="middle" data-i18n="sky.e3">Lisbon</text>
+              <text x="176" y="94" data-i18n="sky.e4">Clause 7</text>
+            </svg>
+            <svg class="hole-shade" viewBox="0 0 1 1" preserveAspectRatio="none"><path data-shade/></svg>
+          </div>
+        </div>
+
+        <!-- The answer, pasted on the sky like a cut-out strip. -->
+        <figure class="answer-strip" data-parallax="-6">
+          <figcaption data-i18n="sky.q">Why were Lisbon deliveries delayed in September?</figcaption>
+          <p><span data-i18n="sky.a1">Lisbon deliveries slipped 9 days after the Porto warehouse switched to RouteOne</span><span class="chip">1</span><span data-i18n="sky.a2">, and Nortrans missed two shipments in September</span><span class="chip">2</span><span data-i18n="sky.a3">. Clause 7 gives Nortrans a 5-day grace period before penalties apply</span><span class="chip chip-live" data-cite>3</span>.</p>
+          <i class="tape tape-l"></i><i class="tape tape-r"></i>
+        </figure>
+
+        <svg class="thread" data-thread><path/><circle r="4"/></svg>
+      </div>
+
+      <svg class="torn-edge" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true" data-edge="bottom" data-seed="41"><path class="edge-rim"/><path class="edge-paper"/></svg>
+    </section>
+
+    <section class="intro" aria-labelledby="hero-title">
+      <div class="intro-inner">
+        <h1 id="hero-title"><span data-i18n="hero.title">Ask your documents. Check every answer against its source.</span> <span class="cite-chip" aria-hidden="true">[1]</span></h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions">
+          <a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+          <a class="button button-quiet" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
+          <button class="button button-quiet" type="button" data-present data-i18n="hero.present">Present</button>
+        </div>
+      </div>
+    </section>
+
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <svg class="sheet" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true" data-torn-rect data-seed="5" data-jag="0.006"><path/></svg>
+          <i class="tape tape-a" aria-hidden="true"></i><i class="tape tape-b" aria-hidden="true"></i>
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section" aria-labelledby="modes-title">
+      <div class="container modes-grid">
+        <figure class="statue" aria-hidden="true">
+          <svg class="statue-sky" viewBox="0 0 1 1" preserveAspectRatio="none" data-torn-rect data-seed="11" data-jag="0.012"><path/></svg>
+          <svg class="cloud statue-cloud" viewBox="0 0 400 140"><use href="#cloud-a"/></svg>
+          <svg class="bust" viewBox="0 0 300 420">
+            <defs>
+              <linearGradient id="marble" x1="0" y1="0" x2="1" y2="1">
+                <stop offset="0" stop-color="#fbf9f4"/><stop offset=".55" stop-color="#e6e1d6"/><stop offset="1" stop-color="#bdb6a8"/>
+              </linearGradient>
+              <linearGradient id="marble-dark" x1="0" y1="0" x2="1" y2="0">
+                <stop offset="0" stop-color="#d9d3c6"/><stop offset="1" stop-color="#b1aa9b"/>
+              </linearGradient>
+            </defs>
+            <rect class="plinth" x="70" y="380" width="180" height="40" rx="3"/>
+            <rect class="plinth-top" x="58" y="370" width="204" height="14" rx="2"/>
+            <path class="body" d="M126 300C124 284 118 270 108 258C88 238 78 212 80 182C82 124 120 86 170 88C212 90 236 118 238 152C239 164 238 172 242 180L253 202C256 208 256 212 250 214L245 222C247 228 247 232 243 236C245 240 244 244 240 248C237 254 236 258 238 264C240 273 233 281 221 283C210 285 202 289 199 300C197 314 199 326 204 334C244 344 272 352 284 372L36 372C50 350 92 336 126 326Z"/>
+            <g class="hair">
+              <circle cx="104" cy="150" r="22"/><circle cx="96" cy="190" r="20"/><circle cx="110" cy="228" r="18"/>
+              <circle cx="126" cy="116" r="22"/><circle cx="160" cy="100" r="22"/><circle cx="196" cy="104" r="20"/>
+              <circle cx="222" cy="126" r="16"/><circle cx="132" cy="160" r="16"/><circle cx="118" cy="196" r="15"/>
+            </g>
+            <path class="detail" d="M142 182c-8 2-12 10-10 18s10 12 16 8M214 168c6-3 14-3 20 1M216 182c5 2 10 2 14 0M228 236c-4 2-8 2-11 0"/>
+            <path class="vein" d="M96 360c40-14 70-6 110-22M150 300c10 20 30 30 52 34"/>
+          </svg>
+          <i class="tape tape-statue"></i>
+        </figure>
+
+        <div class="modes-copy">
+          <h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2>
+          <p class="modes-lede" data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <div class="panel">
+            <div class="panel-bar" aria-hidden="true"><i></i><i></i><i></i></div>
+            <dl class="modes">
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question’s terms (BM25).</dd></div>
+              <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+            </dl>
+            <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+          </div>
+        </div>
+      </div>
+    </section>
+
+    <section class="end-cta" aria-labelledby="cta-title">
+      <svg class="torn-edge torn-top" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true" data-edge="top" data-seed="77"><path class="edge-rim"/><path class="edge-paper"/></svg>
+      <div class="sky-clouds" aria-hidden="true">
+        <svg class="cloud" style="--x:-6%;--y:18%;--w:30vw;--drift:50s" viewBox="0 0 400 140"><use href="#cloud-b"/></svg>
+        <svg class="cloud" style="--x:70%;--y:40%;--w:34vw;--drift:44s" viewBox="0 0 400 140"><use href="#cloud-a"/></svg>
+      </div>
+      <div class="container cta-inner">
+        <h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2>
+        <a class="button button-sky" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+      <svg class="torn-edge" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true" data-edge="bottom" data-seed="91"><path class="edge-rim"/><path class="edge-paper"/></svg>
+    </section>
+  </main>
+
+  <footer class="site-footer">
+    <div class="bar">
+      <span class="foot-brand"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>RAGIFY</span>
+      <span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span>
+    </div>
+  </footer>
+
+  <!-- Shared cloud shapes: overlapping puffs with a shaded underside, fluffed by a turbulence filter. -->
+  <svg width="0" height="0" class="defs" aria-hidden="true" focusable="false">
+    <defs>
+      <linearGradient id="statue-sky-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1450c2"/><stop offset=".6" stop-color="#2f7fe6"/><stop offset="1" stop-color="#8ec5fb"/></linearGradient>
+      <radialGradient id="puff" cx=".45" cy=".35" r=".7">
+        <stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#f6f9ff"/><stop offset="1" stop-color="#d5e5fb"/>
+      </radialGradient>
+      <filter id="fluff" x="-10%" y="-20%" width="120%" height="140%">
+        <feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4" result="noise"/>
+        <feDisplacementMap in="SourceGraphic" in2="noise" scale="18" xChannelSelector="R" yChannelSelector="G" result="d"/>
+        <feGaussianBlur in="d" stdDeviation="1.6"/>
+      </filter>
+      <g id="cloud-a" filter="url(#fluff)" fill="url(#puff)">
+        <ellipse cx="200" cy="100" rx="170" ry="30"/><circle cx="120" cy="82" r="44"/><circle cx="185" cy="62" r="56"/>
+        <circle cx="255" cy="74" r="46"/><circle cx="310" cy="92" r="30"/><circle cx="78" cy="98" r="26"/>
+      </g>
+      <g id="cloud-b" filter="url(#fluff)" fill="url(#puff)">
+        <ellipse cx="200" cy="104" rx="150" ry="24"/><circle cx="140" cy="86" r="34"/><circle cx="200" cy="72" r="44"/>
+        <circle cx="262" cy="88" r="32"/>
+      </g>
+    </defs>
+  </svg>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/claude-sky-tear/style.css b/RAG/CODE/frontend/variants/claude-sky-tear/style.css
new file mode 100644
index 0000000..8b9116e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-sky-tear/style.css
@@ -0,0 +1,681 @@
+/*
+  RAGIFY, sky-tear variant.
+  A bright drawn sky, torn open to show the source behind an answer. Below it, pale paper: the
+  editorial headline, the story sheet, and interface panels collaged with marble.
+*/
+:root {
+  --paper: #f5f7fb;
+  --surface: #ffffff;
+  --ink: #111a36;
+  --slate: #4a5670;
+  --faint: #6e7890;
+  --rule: #dce2ec;
+  --blue: #2f5bea;
+  --marker: #ffd84d;
+  --sky-top: #1450c2;
+  --sky-mid: #2f7fe6;
+  --sky-low: #8ec5fb;
+  --night: #101833;
+  --sheet: #fbf8f1;
+
+  --sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
+  --serif: "Iowan Old Style", "Charter", "Palatino Linotype", Palatino, ui-serif, Georgia, serif;
+  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
+  --page: min(1180px, calc(100% - 48px));
+
+  font-family: var(--sans);
+  font-size: 16px;
+  line-height: 1.55;
+  color: var(--ink);
+  background: var(--paper);
+  font-synthesis: none;
+  -webkit-font-smoothing: antialiased;
+}
+
+* { box-sizing: border-box; }
+body { margin: 0; min-width: 320px; background: var(--paper); overflow-x: hidden; }
+h1, h2, h3 { margin: 0; line-height: 1.12; font-weight: 650; letter-spacing: -0.015em; }
+p { margin: 0; }
+a { color: inherit; }
+button { font: inherit; cursor: pointer; }
+.defs { position: absolute; }
+
+:focus-visible {
+  outline: 3px solid var(--marker);
+  outline-offset: 3px;
+  border-radius: 4px;
+  box-shadow: 0 0 0 6px var(--ink);
+}
+
+.skip {
+  position: absolute;
+  left: 12px;
+  top: -60px;
+  z-index: 100;
+  padding: 8px 14px;
+  border-radius: 6px;
+  background: var(--ink);
+  color: #fff;
+  text-decoration: none;
+}
+.skip:focus { top: 12px; }
+
+.container { width: var(--page); margin: 0 auto; }
+
+/* ---------- Buttons ---------- */
+
+.button {
+  display: inline-flex;
+  align-items: center;
+  justify-content: center;
+  min-height: 46px;
+  padding: 0 22px;
+  border: 1.5px solid transparent;
+  border-radius: 999px;
+  font-size: 15px;
+  font-weight: 650;
+  text-decoration: none;
+  white-space: nowrap;
+  transition: transform 0.2s var(--ease-out), background-color 0.2s, border-color 0.2s, color 0.2s;
+}
+.button:active { transform: scale(0.97); }
+.button-primary { background: var(--ink); color: #fff; }
+.button-primary:hover { background: #26325a; }
+.button-quiet { background: transparent; border-color: #c6cfdd; color: var(--ink); }
+.button-quiet:hover { border-color: var(--ink); }
+.button-sky { background: #fff; color: var(--ink); box-shadow: 0 10px 30px rgba(9, 35, 90, 0.25); }
+.button-sky:hover { background: var(--marker); }
+
+/* ---------- Header: white on the sky, ink once the sky has scrolled away ---------- */
+
+.site-header {
+  position: fixed;
+  inset: 0 0 auto;
+  z-index: 40;
+  height: 60px;
+  color: #fff;
+  transition: background-color 0.3s, color 0.3s, box-shadow 0.3s;
+}
+.site-header.solid {
+  background: rgba(245, 247, 251, 0.94);
+  color: var(--ink);
+  box-shadow: 0 1px 0 var(--rule);
+  backdrop-filter: blur(10px);
+}
+.bar {
+  width: min(1480px, calc(100% - 48px));
+  height: 100%;
+  margin: 0 auto;
+  display: flex;
+  align-items: center;
+  justify-content: space-between;
+  gap: 16px;
+}
+.brand {
+  display: inline-flex;
+  align-items: center;
+  gap: 9px;
+  font-weight: 800;
+  font-size: 17px;
+  letter-spacing: 0.04em;
+  text-decoration: none;
+}
+.brand-mark {
+  width: 24px;
+  height: 24px;
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 1.4;
+}
+.brand-mark circle { fill: currentColor; stroke: none; }
+.brand-mark path { stroke-dasharray: 1; }
+.nav { display: flex; align-items: center; gap: 22px; }
+.nav-link { font-size: 14.5px; font-weight: 600; text-decoration: none; }
+.nav-link:hover { text-decoration: underline; text-underline-offset: 4px; }
+.button-header { min-height: 38px; padding: 0 16px; font-size: 14px; background: #fff; color: var(--ink); }
+.site-header.solid .button-header { background: var(--ink); color: #fff; }
+
+.lang-switch {
+  display: inline-flex;
+  padding: 3px;
+  border: 1px solid rgba(255, 255, 255, 0.55);
+  border-radius: 999px;
+}
+.site-header.solid .lang-switch { border-color: var(--rule); background: #fff; }
+.lang-switch button {
+  min-width: 34px;
+  padding: 3px 8px;
+  border: 0;
+  border-radius: 999px;
+  background: none;
+  color: inherit;
+  font-size: 12.5px;
+  font-weight: 700;
+}
+.lang-switch button[aria-pressed="true"] { background: #fff; color: var(--sky-top); }
+.site-header.solid .lang-switch button[aria-pressed="true"] { background: var(--ink); color: #fff; }
+
+/* ---------- The sky ---------- */
+
+.sky {
+  position: relative;
+  height: clamp(480px, 62vh, 640px);
+  padding-top: 60px;
+  overflow: hidden;
+  background:
+    radial-gradient(ellipse 60% 50% at 70% 110%, rgba(255, 255, 255, 0.55), transparent 70%),
+    linear-gradient(180deg, var(--sky-top) 0%, var(--sky-mid) 48%, var(--sky-low) 100%);
+  isolation: isolate;
+}
+
+.sky-clouds { position: absolute; inset: 0; pointer-events: none; z-index: 0; }
+.cloud {
+  position: absolute;
+  left: var(--x);
+  top: var(--y);
+  width: var(--w);
+  height: auto;
+  overflow: visible;
+  translate: var(--px, 0) var(--py, 0);
+  animation: drift var(--drift, 50s) ease-in-out infinite alternate;
+  filter: drop-shadow(0 14px 18px rgba(17, 60, 140, 0.18));
+}
+.cloud-far { opacity: 0.7; }
+@keyframes drift { to { transform: translateX(6vw); } }
+
+.collage { position: absolute; inset: 60px 0 0; z-index: 1; }
+
+/* A tear: a paper rim over the sky, and a hole clipped to the same ragged outline. */
+.tear { position: absolute; }
+.tear-main {
+  left: 50%;
+  top: 48%;
+  width: min(820px, 66vw);
+  height: min(400px, 76%);
+  translate: -50% -50%;
+}
+.tear-graph {
+  left: calc(50% + min(330px, 27vw));
+  top: 2%;
+  width: 250px;
+  height: 180px;
+  rotate: 6deg;
+}
+.tear-rim, .tear-hole { position: absolute; inset: 0; width: 100%; height: 100%; }
+.tear-rim { overflow: visible; filter: drop-shadow(0 12px 16px rgba(10, 40, 100, 0.28)); }
+.rim-paper { fill: #fdfcf8; }
+.rim-fibre { fill: #e7e2d6; }
+.tear-hole {
+  clip-path: var(--hole);
+  background:
+    repeating-linear-gradient(180deg, transparent 0 31px, rgba(47, 91, 234, 0.07) 31px 32px),
+    var(--sheet);
+}
+.tear-hole.night { background: radial-gradient(circle at 40% 40%, #1d2a57, var(--night)); }
+.hole-shade {
+  position: absolute;
+  inset: 0;
+  width: 100%;
+  height: 100%;
+  filter: blur(7px);
+  pointer-events: none;
+}
+.hole-shade path { fill: none; stroke: rgba(30, 24, 10, 0.4); stroke-width: 22px; vector-effect: non-scaling-stroke; }
+.night .hole-shade path { stroke: rgba(0, 0, 0, 0.7); }
+
+.source {
+  position: absolute;
+  left: 50%;
+  top: 50%;
+  width: min(450px, 56%);
+  translate: calc(-50% + var(--px, 0px)) calc(-50% + var(--py, 0px));
+  font-family: var(--serif);
+  font-size: clamp(14px, 1.25vw, 18px);
+  line-height: 1.5;
+  color: #3b3f4c;
+}
+.source-head {
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  margin-bottom: 10px;
+  font-family: var(--sans);
+  font-size: 12.5px;
+  font-weight: 700;
+  color: var(--slate);
+}
+.kind { padding: 1px 6px; border-radius: 4px; background: var(--blue); color: #fff; font-size: 10.5px; letter-spacing: 0.06em; }
+.passage { margin-top: 6px; opacity: 0.62; }
+.passage-cited { opacity: 1; color: var(--ink); font-size: 1.1em; }
+mark {
+  background: linear-gradient(transparent 12%, var(--marker) 12% 88%, transparent 88%) no-repeat;
+  background-size: var(--ink-run, 100%) 100%;
+  color: inherit;
+  padding: 0 2px;
+  box-decoration-break: clone;
+  -webkit-box-decoration-break: clone;
+  transition: background-size 1.1s var(--ease-out) 0.6s;
+}
+
+.chip {
+  display: inline-block;
+  min-width: 1.5em;
+  margin-left: 3px;
+  padding: 0 4px;
+  border-radius: 4px;
+  background: var(--marker);
+  color: var(--ink);
+  font-family: var(--sans);
+  font-size: 0.72em;
+  font-weight: 800;
+  line-height: 1.5;
+  text-align: center;
+  vertical-align: 0.25em;
+}
+
+.mini-graph {
+  position: absolute;
+  inset: 0;
+  width: 100%;
+  height: 100%;
+  translate: var(--px, 0) var(--py, 0);
+  font-family: var(--sans);
+  font-size: 10.5px;
+  font-weight: 650;
+}
+.mini-graph text { fill: #e4e9f7; }
+.mini-graph .rel { fill: #8f9cc4; font-style: italic; font-weight: 500; font-size: 9.5px; }
+.mini-graph .edges line { stroke: #6f80b8; stroke-width: 1.4; }
+.n-org { fill: #7b5cff; }
+.n-place { fill: #0f9f94; }
+.n-concept { fill: var(--marker); }
+
+/* The answer strip, cut out and taped onto the sky. */
+.answer-strip {
+  position: absolute;
+  left: max(16px, calc(50% - min(610px, 46vw)));
+  top: 6%;
+  width: min(380px, 30vw);
+  margin: 0;
+  padding: 16px 20px 18px;
+  background: #fff;
+  color: var(--ink);
+  rotate: -3deg;
+  translate: var(--px, 0) var(--py, 0);
+  box-shadow: 0 18px 30px rgba(10, 40, 100, 0.28);
+  font-family: var(--serif);
+  font-size: 15.5px;
+  line-height: 1.5;
+}
+.answer-strip figcaption {
+  margin-bottom: 8px;
+  font-family: var(--sans);
+  font-size: 12.5px;
+  font-weight: 700;
+  color: var(--blue);
+}
+.chip-live { box-shadow: 0 0 0 0 rgba(255, 216, 77, 0.9); animation: ping 2.4s ease-out 1.6s infinite; }
+@keyframes ping { 70%, 100% { box-shadow: 0 0 0 9px rgba(255, 216, 77, 0); } }
+
+.tape {
+  position: absolute;
+  width: 74px;
+  height: 22px;
+  background: rgba(255, 236, 160, 0.78);
+  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.08);
+}
+.tape-l { left: -18px; top: -8px; rotate: -32deg; }
+.tape-r { right: -16px; bottom: -6px; rotate: -24deg; }
+
+.thread { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; z-index: 3; }
+.thread path {
+  fill: none;
+  stroke: var(--marker);
+  stroke-width: 2.5;
+  stroke-dasharray: 7 6;
+  stroke-linecap: round;
+  filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.35));
+  animation: march 1.2s linear infinite;
+}
+.thread circle { fill: var(--marker); stroke: var(--ink); stroke-width: 1.5; }
+@keyframes march { to { stroke-dashoffset: -13; } }
+
+/* Torn paper edges between sky and paper. */
+.torn-edge {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: -1px;
+  width: 100%;
+  height: 44px;
+  z-index: 4;
+  pointer-events: none;
+}
+.torn-top { top: -1px; bottom: auto; }
+.edge-rim { fill: #fdfcf8; }
+.edge-paper { fill: var(--paper); }
+
+/* ---------- Headline on pale paper ---------- */
+
+.intro { padding: 28px 24px 72px; text-align: center; }
+.intro-inner { max-width: 940px; margin: 0 auto; }
+.intro h1 {
+  font-family: var(--serif);
+  font-size: clamp(36px, 5vw, 70px);
+  font-weight: 600;
+  letter-spacing: -0.025em;
+  text-wrap: balance;
+}
+.cite-chip {
+  display: inline-block;
+  padding: 0.04em 0.16em 0.08em;
+  border-radius: 0.14em;
+  background: var(--marker);
+  font-family: var(--sans);
+  font-size: 0.5em;
+  font-weight: 800;
+  vertical-align: 0.5em;
+  transform: rotate(-4deg);
+}
+.lede {
+  max-width: 54ch;
+  margin: 22px auto 0;
+  font-size: clamp(16px, 1.3vw, 19px);
+  line-height: 1.6;
+  color: var(--slate);
+}
+.hero-actions { margin-top: 30px; display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; }
+
+/* ---------- Story: copied structure, on a torn white sheet ---------- */
+
+.hero { height: 1000vh; position: relative; }
+.hero-pin {
+  position: sticky;
+  top: 60px;
+  height: calc(100vh - 60px);
+  width: min(1480px, calc(100% - 48px));
+  margin: 0 auto;
+  display: grid;
+  grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+  gap: 40px;
+  align-items: center;
+  overflow: hidden;
+}
+.hero-art {
+  position: relative;
+  height: min(860px, calc(100vh - 100px));
+  min-width: 0;
+}
+.sheet {
+  position: absolute;
+  inset: 8px 0;
+  width: 100%;
+  height: calc(100% - 16px);
+  overflow: visible;
+  filter: drop-shadow(0 16px 28px rgba(17, 26, 54, 0.12));
+}
+.sheet path { fill: var(--surface); }
+.hero-art .tape { z-index: 1; }
+.hero-art .tape-a { left: 6%; top: -2px; rotate: -8deg; }
+.hero-art .tape-b { right: 7%; top: 0; rotate: 6deg; }
+#hero-canvas { position: relative; display: block; width: 100%; height: 100%; }
+
+.story { grid-area: 1 / 1; display: flex; flex-direction: column; gap: 36px; align-self: center; }
+.steps { display: flex; flex-wrap: wrap; gap: 14px 22px; }
+.phase p { margin-bottom: 8px; font-size: 13px; font-weight: 650; color: var(--slate); }
+.phase > div { display: flex; gap: 6px; }
+.steps button {
+  width: 34px;
+  height: 34px;
+  padding: 0;
+  border: 1.5px solid #c9d1df;
+  border-radius: 50%;
+  background: var(--surface);
+  color: var(--faint);
+  font-size: 13px;
+  font-weight: 700;
+  font-variant-numeric: tabular-nums;
+  transition: background-color 0.3s var(--ease-out), border-color 0.3s var(--ease-out), color 0.3s var(--ease-out), transform 0.3s var(--ease-out);
+}
+.steps button:hover { border-color: var(--sky-mid); color: var(--sky-top); }
+.steps button.done { border-color: var(--sky-mid); background: var(--sky-mid); color: #fff; }
+.steps button[aria-current="step"] { border-color: var(--ink); background: var(--ink); color: #fff; transform: scale(1.14); }
+
+.captions { display: grid; }
+.captions article {
+  grid-area: 1 / 1;
+  opacity: 0;
+  transform: translateY(10px);
+  visibility: hidden;
+  transition: opacity 0.35s var(--ease-out), transform 0.45s var(--ease-out), visibility 0s linear 0.35s;
+}
+.captions article.active {
+  opacity: 1;
+  transform: none;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.08s, transform 0.55s var(--ease-out) 0.08s, visibility 0s;
+}
+.captions h2 {
+  display: flex;
+  align-items: baseline;
+  gap: 14px;
+  font-family: var(--serif);
+  font-size: clamp(32px, 3.2vw, 48px);
+  font-weight: 600;
+  letter-spacing: -0.02em;
+}
+.caption-n { font-family: var(--sans); font-size: 0.5em; font-weight: 800; color: var(--sky-top); font-variant-numeric: tabular-nums; }
+.captions p { margin-top: 16px; max-width: 34ch; font-size: clamp(17px, 1.35vw, 21px); line-height: 1.55; color: var(--slate); }
+
+.story-tip {
+  position: absolute;
+  z-index: 2;
+  max-width: 300px;
+  padding: 9px 12px;
+  border: 1px solid var(--rule);
+  border-radius: 8px;
+  background: var(--surface);
+  box-shadow: 0 8px 24px rgba(17, 26, 54, 0.12);
+  font-size: 13.5px;
+  line-height: 1.45;
+  color: var(--ink);
+  pointer-events: none;
+}
+.scroll-hint {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 14px;
+  text-align: center;
+  font-size: 13px;
+  color: var(--faint);
+  transition: opacity 0.4s var(--ease-out);
+}
+.hero-pin:not([data-stage="0"]) .scroll-hint { opacity: 0; }
+
+/* Presentation: the story fills the screen and the keyboard drives it. */
+.present-bar { display: none; }
+body.presenting { overflow: hidden; }
+body.presenting .site-header, body.presenting .scroll-hint { display: none; }
+body.presenting .hero-pin {
+  position: fixed;
+  inset: 0;
+  z-index: 50;
+  width: 100vw;
+  height: 100vh;
+  padding: 4vh 3vw;
+  gap: 3vw;
+  grid-template-columns: minmax(340px, 26fr) 74fr;
+  background: var(--paper);
+}
+body.presenting .hero-art { height: calc(100vh - 8vh); }
+body.presenting .captions h2 { font-size: clamp(36px, 3.6vw, 64px); }
+body.presenting .captions p { font-size: clamp(20px, 1.7vw, 30px); max-width: 30ch; }
+body.presenting .steps button { width: 40px; height: 40px; font-size: 15px; }
+body.presenting .present-bar {
+  position: absolute;
+  left: 3vw;
+  bottom: 4vh;
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  color: var(--slate);
+  font-size: 14px;
+}
+.present-bar button {
+  display: grid;
+  place-items: center;
+  width: 38px;
+  height: 38px;
+  padding: 0;
+  border: 1px solid var(--rule);
+  border-radius: 50%;
+  background: var(--surface);
+  color: var(--ink);
+}
+.present-bar button:hover { border-color: var(--ink); }
+.present-bar svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
+.present-bar span { margin-left: 8px; font-variant-numeric: tabular-nums; }
+
+/* ---------- Modes: an interface panel beside a marble bust ---------- */
+
+.modes-section { padding: 120px 0 140px; }
+.modes-grid { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 64px; align-items: center; }
+.statue { position: relative; margin: 0; aspect-ratio: 4 / 5; }
+.statue-sky { position: absolute; inset: 6% 4% 10% 8%; width: 88%; height: 84%; overflow: visible; filter: drop-shadow(0 18px 26px rgba(17, 60, 140, 0.25)); }
+.statue-sky path { fill: url(#statue-sky-fill); }
+.statue-cloud { left: 12%; top: 18%; width: 62%; animation-duration: 30s; }
+.bust { position: absolute; left: 10%; bottom: 0; width: 82%; height: auto; filter: drop-shadow(-10px 18px 18px rgba(30, 28, 20, 0.28)); }
+.bust .body { fill: url(#marble); }
+.bust .hair circle { fill: url(#marble-dark); stroke: #a9a293; stroke-width: 1.2; }
+.bust .detail { fill: none; stroke: #9d968a; stroke-width: 2.4; stroke-linecap: round; }
+.bust .vein { fill: none; stroke: rgba(150, 140, 125, 0.45); stroke-width: 1.2; }
+.bust .plinth { fill: #2a3354; }
+.bust .plinth-top { fill: #3a4570; }
+.tape-statue { right: 6%; top: 3%; rotate: 28deg; }
+
+.modes-copy h2 { font-family: var(--serif); font-size: clamp(34px, 3.6vw, 52px); font-weight: 600; letter-spacing: -0.02em; }
+.modes-lede { margin-top: 16px; max-width: 56ch; font-size: 17px; color: var(--slate); }
+.panel {
+  margin-top: 32px;
+  border: 1px solid var(--rule);
+  border-radius: 14px;
+  background: var(--surface);
+  box-shadow: 0 24px 50px rgba(17, 26, 54, 0.1);
+  overflow: hidden;
+}
+.panel-bar { display: flex; gap: 6px; padding: 12px 16px; border-bottom: 1px solid var(--rule); background: #f9fafc; }
+.panel-bar i { width: 10px; height: 10px; border-radius: 50%; background: #d7dce6; }
+.modes { margin: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); }
+.modes > div { padding: 18px 22px; border-bottom: 1px solid #edf0f5; transition: background-color 0.2s; }
+.modes > div:nth-child(odd) { border-right: 1px solid #edf0f5; }
+.modes > div:hover { background: #fffbe8; }
+.modes dt { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 16px; }
+.modes dd { margin: 6px 0 0; font-size: 14.5px; line-height: 1.5; color: var(--slate); }
+.sigs { display: inline-flex; gap: 3px; }
+.sig { display: inline-block; width: 10px; height: 10px; border-radius: 50%; flex: none; }
+.sig-meaning { background: #4f73f5; }
+.sig-keywords { background: #e8a613; }
+.sig-graph { background: #23a865; }
+.sig-none { border: 1.5px solid #6c7694; }
+.signal-key { display: flex; flex-wrap: wrap; gap: 8px 20px; padding: 14px 22px; font-size: 13.5px; color: var(--slate); }
+.signal-key > span { display: inline-flex; align-items: center; gap: 8px; }
+
+/* ---------- Closing call: a torn band of sky ---------- */
+
+.end-cta {
+  position: relative;
+  padding: 150px 0;
+  overflow: hidden;
+  background: linear-gradient(180deg, var(--sky-low) 0%, var(--sky-mid) 50%, var(--sky-top) 100%);
+  text-align: center;
+  isolation: isolate;
+}
+.cta-inner { position: relative; z-index: 1; display: grid; justify-items: center; gap: 30px; }
+.end-cta h2 {
+  font-family: var(--serif);
+  font-size: clamp(34px, 5vw, 66px);
+  font-weight: 600;
+  letter-spacing: -0.025em;
+  color: #fff;
+  text-shadow: 0 2px 18px rgba(8, 40, 110, 0.55);
+}
+
+.site-footer { padding: 30px 0 40px; color: var(--slate); font-size: 14px; }
+.site-footer .bar { width: var(--page); flex-wrap: wrap; }
+.foot-brand { display: inline-flex; align-items: center; gap: 8px; font-weight: 800; color: var(--ink); letter-spacing: 0.04em; }
+
+/* ---------- Narrow screens ---------- */
+
+@media (max-width: 900px) {
+  .nav { gap: 12px; }
+  .nav-link { display: none; }
+  .sky { height: clamp(440px, 56vh, 520px); }
+  .tear-main { top: 58%; width: calc(100% - 24px); height: 62%; }
+  .tear-graph { display: none; }
+  .answer-strip { left: 16px; right: 16px; top: 2%; width: auto; font-size: 13.5px; padding: 10px 14px 12px; rotate: -1.5deg; }
+  .answer-strip figcaption { margin-bottom: 4px; font-size: 11.5px; }
+  .source { width: 70%; font-size: 13px; }
+  .source .passage:not(.passage-cited):nth-child(2) { display: none; }
+  .thread { display: none; }
+
+  .hero-pin { grid-template-columns: 1fr; grid-template-rows: auto minmax(0, 1fr); gap: 8px; align-items: start; }
+  .hero-art { height: 100%; }
+  .hero-art .sheet, .hero-art .tape { display: none; }
+  .story { gap: 14px; padding-top: 14px; }
+  .steps { gap: 8px 14px; }
+  .phase p { margin-bottom: 4px; font-size: 11.5px; }
+  .phase > div { gap: 4px; }
+  .steps button { width: 26px; height: 26px; font-size: 11px; }
+  .captions h2 { font-size: 24px; }
+  .captions p { margin-top: 6px; max-width: none; font-size: 15.5px; }
+  .hero-actions [data-present] { display: none; }
+
+  .modes-section { padding: 80px 0 100px; }
+  .modes-grid { grid-template-columns: 1fr; gap: 24px; }
+  .statue { width: min(320px, 80%); margin: 0 auto; }
+  .end-cta { padding: 110px 0; }
+}
+
+@media (max-width: 600px) {
+  .bar { width: calc(100% - 32px); }
+  .container, .site-footer .bar { width: calc(100% - 32px); }
+  .button-header { padding: 0 12px; font-size: 13px; }
+  .brand { font-size: 15px; }
+  .intro { padding: 20px 16px 56px; }
+  .hero-pin { width: calc(100% - 32px); }
+  .modes { grid-template-columns: 1fr; }
+  .modes > div:nth-child(odd) { border-right: 0; }
+  .hero-actions .button { flex: 1 1 auto; }
+}
+
+@media (max-width: 380px) {
+  .button-header { display: none; }
+}
+
+/* ---------- Reduced motion ---------- */
+
+@media (prefers-reduced-motion: reduce) {
+  html { scroll-behavior: auto; }
+  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; }
+  .cloud { animation: none; }
+
+  /* No animation, so no scroll track: the rail picks a stage and the canvas shows its final frame. */
+  .hero { height: auto; }
+  .hero-pin.reduced {
+    position: static;
+    height: auto;
+    min-height: 760px;
+    grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+    grid-template-rows: auto auto;
+    padding: 48px 0;
+  }
+  .hero-pin.reduced .story { grid-area: auto; grid-column: 1; opacity: 1; transform: none; pointer-events: auto; }
+  .hero-pin.reduced .hero-art { grid-column: 2; grid-row: 1 / span 2; }
+  .scroll-hint { display: none; }
+}
+
+@media (prefers-reduced-motion: reduce) and (max-width: 900px) {
+  .hero-pin.reduced { grid-template-columns: 1fr; grid-template-rows: auto auto 420px; min-height: 0; }
+  .hero-pin.reduced .hero-art { grid-column: 1; grid-row: auto; height: 420px; }
+}
diff --git a/RAG/CODE/frontend/variants/claude-sky-tear/variant.mjs b/RAG/CODE/frontend/variants/claude-sky-tear/variant.mjs
new file mode 100644
index 0000000..e1512ab
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-sky-tear/variant.mjs
@@ -0,0 +1,219 @@
+// Sky-tear landing page: shared story, i18n and logo modules, plus the torn-paper sky.
+import { initStory } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+// Hero strings: the worked example from the story (question, answer, the cited contract passages).
+addStrings({
+  en: {
+    'sky.skip': 'Skip to content',
+    'sky.q': 'Why were Lisbon deliveries delayed in September?',
+    'sky.a1': 'Lisbon deliveries slipped 9 days after the Porto warehouse switched to RouteOne',
+    'sky.a2': ', and Nortrans missed two shipments in September',
+    'sky.a3': '. Clause 7 gives Nortrans a 5-day grace period before penalties apply',
+    'sky.doc': 'Supplier contract.docx',
+    'sky.c4': 'Nortrans supplies pallets to the Porto warehouse every Monday morning.',
+    'sky.c5': 'In September, Nortrans missed two shipments because of a strike.',
+    'sky.c6': 'Clause 7: late shipments get a 5-day grace period before penalties apply.',
+    'sky.e1': 'Porto warehouse', 'sky.e2': 'Nortrans', 'sky.e3': 'Lisbon', 'sky.e4': 'Clause 7',
+    'sky.rel1': 'supplies', 'sky.rel2': 'covers',
+  },
+  fr: {
+    'sky.skip': 'Aller au contenu',
+    'sky.q': 'Pourquoi les livraisons à Lisbonne ont-elles été retardées en septembre ?',
+    'sky.a1': 'Les livraisons à Lisbonne ont pris 9 jours de retard après le passage de l’entrepôt de Porto à RouteOne',
+    'sky.a2': ', et Nortrans a manqué deux expéditions en septembre',
+    'sky.a3': '. La clause 7 accorde à Nortrans un délai de grâce de 5 jours avant pénalités',
+    'sky.doc': 'Contrat fournisseur.docx',
+    'sky.c4': 'Nortrans livre des palettes à l’entrepôt de Porto chaque lundi matin.',
+    'sky.c5': 'En septembre, Nortrans a manqué deux expéditions à cause d’une grève.',
+    'sky.c6': 'Clause 7 : les expéditions en retard bénéficient d’un délai de grâce de 5 jours avant pénalités.',
+    'sky.e1': 'Entrepôt de Porto', 'sky.e2': 'Nortrans', 'sky.e3': 'Lisbonne', 'sky.e4': 'Clause 7',
+    'sky.rel1': 'approvisionne', 'sky.rel2': 'couvre',
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(svg => mountLogo(svg));
+initStory(document.getElementById('hero-canvas'));
+
+const reduced = matchMedia('(prefers-reduced-motion: reduce)');
+const SVG = 'http://www.w3.org/2000/svg';
+const clamp01 = v => Math.min(1, Math.max(0, v));
+const f = n => n.toFixed(4);
+
+/** Seeded generator, so every tear keeps the same ragged outline between visits. */
+export function rng(seed) {
+  let a = seed >>> 0;
+  return () => {
+    a = (a + 0x6d2b79f5) >>> 0;
+    let x = Math.imul(a ^ (a >>> 15), 1 | a);
+    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
+    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
+  };
+}
+
+/* ---------- Tears in the sky ---------- */
+
+const N = 150;
+// One ragged ring per layer: a shared slow wobble (so rim and hole track), plus its own fine jag.
+function makeTear(el) {
+  const rand = rng(Number(el.dataset.seed));
+  const phase = [rand() * 6.3, rand() * 6.3, rand() * 6.3];
+  const wobble = Array.from({ length: N }, (_, i) => {
+    const a = (i / N) * Math.PI * 2;
+    return .06 * Math.sin(2 * a + phase[0]) + .04 * Math.sin(3 * a + phase[1]) + .025 * Math.sin(7 * a + phase[2]);
+  });
+  // Mostly small fibres, with the occasional deeper bite, so the edge reads as torn rather than cut.
+  const jag = amount => Array.from({ length: N }, () => (rand() - .3) * amount * (rand() < .12 ? 2.4 : 1));
+  const layers = { hole: jag(.03), fibre: jag(.04), rim: jag(.055) };
+  const grow = { hole: 1, fibre: 1.035, rim: 1.085 };
+  const rx = Number(el.dataset.rx), ry = Number(el.dataset.ry);
+
+  const ring = (name, s) => {
+    let d = '';
+    for (let i = 0; i < N; i++) {
+      const a = (i / N) * Math.PI * 2;
+      const r = s * (1 + wobble[i]) * (grow[name] + layers[name][i]);
+      d += `${i ? 'L' : 'M'}${f(clamp01(.5 + Math.cos(a) * rx * r))} ${f(clamp01(.5 + Math.sin(a) * ry * r))}`;
+    }
+    return `${d}Z`;
+  };
+
+  const id = `hole-${el.dataset.seed}`;
+  const clip = document.createElementNS(SVG, 'clipPath');
+  clip.id = id;
+  clip.setAttribute('clipPathUnits', 'objectBoundingBox');
+  const clipPath = document.createElementNS(SVG, 'path');
+  clip.append(clipPath);
+  document.querySelector('.defs defs').append(clip);
+  const hole = el.querySelector('[data-hole]');
+  hole.style.clipPath = `url(#${id})`;
+  const rim = el.querySelector('[data-rim]');
+  const fibre = el.querySelector('[data-fibre]');
+  const shade = el.querySelector('[data-shade]');
+
+  return s => {
+    const h = ring('hole', s);
+    clipPath.setAttribute('d', h);
+    shade.setAttribute('d', h);
+    fibre.setAttribute('d', ring('fibre', s));
+    rim.setAttribute('d', ring('rim', s));
+  };
+}
+
+/* ---------- Torn paper edges and sheets ---------- */
+
+function tornEdge(svg) {
+  const rand = rng(Number(svg.dataset.seed));
+  const top = svg.dataset.edge === 'top';
+  const pts = [];
+  for (let x = 0; x <= 1000; x += 8 + rand() * 14) pts.push([x, 22 + Math.sin(x / 90 + rand()) * 6 + (rand() - .5) * 12]);
+  pts.push([1000, 26]);
+  // The pale paper ends in the jagged line; a white rim of torn fibres shows just beyond it.
+  const line = (lift) => pts.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${(top ? 60 - y + lift : y - lift + (i % 2 ? rand() * 3 : 0)).toFixed(1)}`).join('');
+  const close = top ? 'L1000 0L0 0Z' : 'L1000 60L0 60Z';
+  svg.querySelector('.edge-rim').setAttribute('d', `${line(top ? -7 : 7)}${close}`);
+  svg.querySelector('.edge-paper').setAttribute('d', `${line(0)}${close}`);
+}
+
+function tornRect(svg) {
+  const rand = rng(Number(svg.dataset.seed));
+  const j = Number(svg.dataset.jag || .02);
+  const side = (from, to, steps) => Array.from({ length: steps }, (_, i) => {
+    const k = i / steps;
+    const x = from[0] + (to[0] - from[0]) * k, y = from[1] + (to[1] - from[1]) * k;
+    const n = (rand() - .5) * j * 2;
+    return from[0] === to[0] ? [x + n, y] : [x, y + n];
+  });
+  const m = j * 1.2;
+  const pts = [
+    ...side([m, m], [1 - m, m], 40), ...side([1 - m, m], [1 - m, 1 - m], 40),
+    ...side([1 - m, 1 - m], [m, 1 - m], 40), ...side([m, 1 - m], [m, m], 40),
+  ];
+  svg.querySelector('path').setAttribute('d', `${pts.map(([x, y], i) => `${i ? 'L' : 'M'}${f(x)} ${f(y)}`).join('')}Z`);
+}
+
+document.querySelectorAll('[data-edge]').forEach(tornEdge);
+document.querySelectorAll('[data-torn-rect]').forEach(tornRect);
+
+/* ---------- Hero: open the tear, widen it on scroll, parallax with the pointer ---------- */
+
+const sky = document.querySelector('[data-sky]');
+const collage = sky.querySelector('.collage');
+const tears = [...sky.querySelectorAll('[data-tear]')].map(makeTear);
+const movers = [...document.querySelectorAll('[data-parallax]')];
+const clouds = [...sky.querySelectorAll('.cloud[data-depth]')];
+const cite = sky.querySelector('[data-cite]');
+const cited = sky.querySelector('[data-cited]');
+const thread = sky.querySelector('[data-thread]');
+const threadPath = thread.querySelector('path');
+const threadDot = thread.querySelector('circle');
+
+const OPEN_MS = 1100;
+const easeOut = x => 1 - Math.pow(1 - x, 4);
+let openStart = 0;
+let pointer = { x: 0, y: 0 };
+let eased = { x: 0, y: 0 };
+let frame = 0;
+
+function drawThread() {
+  if (getComputedStyle(thread).display === 'none') return;
+  const base = collage.getBoundingClientRect();
+  const a = cite.getBoundingClientRect();
+  const b = cited.getBoundingClientRect();
+  const x1 = a.left + a.width / 2 - base.left, y1 = a.bottom - base.top + 2;
+  const x2 = b.left + Math.min(40, b.width / 3) - base.left, y2 = b.top - base.top + 4;
+  threadPath.setAttribute('d', `M${x1} ${y1}C${x1 + 10} ${y1 + 50},${x2 - 40} ${y2 - 60},${x2} ${y2}`);
+  threadDot.setAttribute('cx', x2);
+  threadDot.setAttribute('cy', y2);
+}
+
+function render(now) {
+  const open = reduced.matches ? 1 : easeOut(clamp01((now - openStart) / OPEN_MS));
+  const scrolled = reduced.matches ? 0 : clamp01(window.scrollY / sky.offsetHeight);
+  const s = (.06 + .94 * open) * (1 + .1 * scrolled);
+  tears.forEach(draw => draw(s));
+  if (!reduced.matches) {
+    eased.x += (pointer.x - eased.x) * .08;
+    eased.y += (pointer.y - eased.y) * .08;
+    movers.forEach(el => {
+      const k = Number(el.dataset.parallax);
+      el.style.setProperty('--px', `${(eased.x * k).toFixed(2)}px`);
+      el.style.setProperty('--py', `${(eased.y * k + scrolled * k * 3).toFixed(2)}px`);
+    });
+    clouds.forEach(el => {
+      const k = Number(el.dataset.depth) * 24;
+      el.style.setProperty('--px', `${(-eased.x * k).toFixed(2)}px`);
+      el.style.setProperty('--py', `${(-eased.y * k - scrolled * k * 4).toFixed(2)}px`);
+    });
+  }
+  drawThread();
+  const settling = open < 1 || Math.abs(pointer.x - eased.x) + Math.abs(pointer.y - eased.y) > .002;
+  frame = settling ? requestAnimationFrame(render) : 0;
+}
+const kick = () => { if (!frame) frame = requestAnimationFrame(render); };
+
+openStart = performance.now();
+cited.style.setProperty('--ink-run', reduced.matches ? '100%' : '0%');
+requestAnimationFrame(() => requestAnimationFrame(() => cited.style.setProperty('--ink-run', '100%')));
+kick();
+
+addEventListener('scroll', () => { if (window.scrollY < sky.offsetHeight * 1.2) kick(); }, { passive: true });
+addEventListener('resize', kick);
+document.addEventListener('langchange', () => requestAnimationFrame(kick));
+reduced.addEventListener('change', kick);
+sky.addEventListener('pointermove', event => {
+  if (reduced.matches || event.pointerType === 'touch') return;
+  const box = sky.getBoundingClientRect();
+  pointer = { x: (event.clientX - box.left) / box.width - .5, y: (event.clientY - box.top) / box.height - .5 };
+  kick();
+});
+sky.addEventListener('pointerleave', () => { pointer = { x: 0, y: 0 }; kick(); });
+
+/* ---------- Header turns to paper once the sky has scrolled past ---------- */
+
+const header = document.querySelector('[data-header]');
+new IntersectionObserver(([entry]) => header.classList.toggle('solid', !entry.isIntersecting), { rootMargin: '-60px 0px 0px 0px' }).observe(sky);
diff --git a/RAG/CODE/frontend/variants/claude-vasari-shelf/NOTES.md b/RAG/CODE/frontend/variants/claude-vasari-shelf/NOTES.md
new file mode 100644
index 0000000..4fe1665
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vasari-shelf/NOTES.md
@@ -0,0 +1,23 @@
+# Vasari shelf variant
+
+## Taken from the template
+- Warm paper background, centred brand mark at the top, catalogue mood.
+- A full-width row of tall narrow spines, each with a vertical title and a small emblem.
+- One item pulled out and shown face-on in the centre, larger, with its title and a one-line caption under the shelf.
+- Small left/right arrows and a row of small filter tabs above the shelf.
+
+## Adapted to RAGIFY
+- Spines are documents in the library (the ten document titles already in `i18n.mjs`, `cover.1`..`cover.10`).
+  Unnamed, faded spines at both ends fill the row.
+- The emblem shows the file type (PDF, DOCX, MD, TXT); the filter tabs are All, Cited and those four types.
+- The featured document is the one an answer cites. The question, the cited passages, their citation numbers and
+  pages come from the worked example in `js/story.mjs` (`example(lang)`), so the hero and the scroll story tell the
+  same example in both languages. Cited spines carry a highlighter tab; documents the example answer does not cite
+  say so in the caption.
+- Story step buttons are drawn as small spines; the current step stands taller in coral. The canvas sits on a white plate.
+- Retrieval modes are set as a numbered catalogue index; the closing call to action has a small shelf drawing.
+- Arrow keys move between documents when focus is on the shelf. Reduced motion: no rise-in, no slide, no hover lift.
+
+## Unfinished / limits
+- Presentation mode and the story were checked at 1440x900 and 390x844 only.
+- Spine titles are truncated with an ellipsis when a translated title is longer than the spine.
diff --git a/RAG/CODE/frontend/variants/claude-vasari-shelf/index.html b/RAG/CODE/frontend/variants/claude-vasari-shelf/index.html
new file mode 100644
index 0000000..1d28b8a
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vasari-shelf/index.html
@@ -0,0 +1,142 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#f2ece1">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main" data-i18n="vs.skip">Skip to content</a>
+
+  <header class="site-header">
+    <div class="bar">
+      <nav class="nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+      </nav>
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home">
+        <svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>
+        <span>RAGIFY</span>
+      </a>
+      <div class="tools">
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
+          <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
+        </div>
+        <a class="button button-ink header-open" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+    </div>
+  </header>
+
+  <main id="main">
+    <section class="intro" id="top" aria-labelledby="hero-title">
+      <div class="intro-copy">
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="actions">
+          <a class="button button-ink" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+          <a class="button button-line" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
+          <button class="button button-line present-button" type="button" data-present data-i18n="hero.present">Present</button>
+        </div>
+      </div>
+
+      <div class="catalogue" data-catalogue>
+        <div class="catalogue-head">
+          <p class="query"><span class="query-label" data-i18n="vs.question">Example question</span> <q data-query></q></p>
+          <div class="filters" role="group" aria-label="Filter documents" data-i18n-attr="aria-label:vs.filter" data-filters>
+            <button type="button" data-filter="all" aria-pressed="true" data-i18n="vs.all">All</button>
+            <button type="button" data-filter="cited" aria-pressed="false" data-i18n="vs.cited">Cited</button>
+            <button type="button" data-filter="PDF" aria-pressed="false">PDF</button>
+            <button type="button" data-filter="DOCX" aria-pressed="false">DOCX</button>
+            <button type="button" data-filter="MD" aria-pressed="false">MD</button>
+            <button type="button" data-filter="TXT" aria-pressed="false">TXT</button>
+          </div>
+        </div>
+
+        <div class="shelf" role="group" aria-label="Document library" data-i18n-attr="aria-label:vs.library">
+          <button class="shelf-arrow prev" type="button" data-shelf-prev aria-label="Previous document" data-i18n-attr="aria-label:vs.prev"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+          <div class="shelf-window">
+            <div class="shelf-track" data-track></div>
+          </div>
+          <button class="shelf-arrow next" type="button" data-shelf-next aria-label="Next document" data-i18n-attr="aria-label:vs.next"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+        </div>
+
+        <div class="plate" aria-live="polite" data-plate>
+          <p class="plate-title"><span data-plate-title></span> <span class="plate-kind" data-plate-kind></span></p>
+          <p class="plate-caption" data-plate-caption></p>
+        </div>
+      </div>
+    </section>
+
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+        <div class="present-bar">
+          <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+          <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+          <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+          <span data-present-count></span>
+        </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section" aria-labelledby="modes-title">
+      <div class="container">
+        <header class="modes-head">
+          <h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </header>
+        <dl class="modes">
+          <div><dt><span class="no" aria-hidden="true">01</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span><span>GraphRAG</span></dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="no" aria-hidden="true">02</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="no" aria-hidden="true">03</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="no" aria-hidden="true">04</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="no" aria-hidden="true">05</span><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question’s terms (BM25).</dd></div>
+          <div><dt><span class="no" aria-hidden="true">06</span><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+    <section class="end" aria-labelledby="cta-title">
+      <div class="container">
+        <div class="end-spines" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
+        <h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2>
+        <a class="button button-ink" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+    </section>
+  </main>
+
+  <footer class="site-footer">
+    <div class="bar">
+      <span class="foot-brand">RAGIFY</span>
+      <span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span>
+    </div>
+  </footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/claude-vasari-shelf/style.css b/RAG/CODE/frontend/variants/claude-vasari-shelf/style.css
new file mode 100644
index 0000000..bb8c359
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vasari-shelf/style.css
@@ -0,0 +1,840 @@
+/*
+  RAGIFY, Vasari shelf variant.
+  Warm catalogue paper, ink type, a serif for titles. The library is a row of spines;
+  the document an answer cites is pulled out and shown face-on. The scroll story sits on a white plate.
+*/
+:root {
+  --paper: #f2ece1;
+  --paper-deep: #e8dfcf;
+  --plate: #ffffff;
+  --ink: #1f1b16;
+  --slate: #554d42;
+  --muted: #6b6255;
+  --rule: #d8ccb8;
+  --rule-soft: #e6dccb;
+  --coral: #d9572f;
+  --marker: #ffd84d;
+  --marker-soft: #fff1b0;
+  --focus: #2f52c9;
+
+  --sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
+  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Charter, ui-serif, Georgia, serif;
+  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
+  --page: min(1200px, calc(100% - 48px));
+  --header: 64px;
+
+  font-family: var(--sans);
+  font-size: 16px;
+  line-height: 1.55;
+  color: var(--ink);
+  background: var(--paper);
+  font-synthesis: none;
+}
+
+* { box-sizing: border-box; }
+
+html { scroll-behavior: smooth; }
+
+body {
+  margin: 0;
+  min-width: 320px;
+  background: var(--paper);
+  /* Faint laid-paper lines. */
+  background-image: repeating-linear-gradient(0deg, rgba(120, 96, 60, 0.035) 0 1px, transparent 1px 4px);
+}
+
+h1, h2, h3 { margin: 0; line-height: 1.12; font-weight: 600; }
+p { margin: 0; }
+button { font: inherit; color: inherit; cursor: pointer; }
+a { color: inherit; }
+
+:focus-visible {
+  outline: 2px solid var(--focus);
+  outline-offset: 3px;
+}
+
+[hidden] { display: none !important; }
+
+svg {
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 1.8;
+  stroke-linecap: round;
+  stroke-linejoin: round;
+}
+
+.skip {
+  position: absolute;
+  left: 16px;
+  top: -60px;
+  z-index: 100;
+  padding: 8px 14px;
+  background: var(--ink);
+  color: var(--paper);
+  border-radius: 4px;
+  text-decoration: none;
+}
+.skip:focus { top: 12px; }
+
+.container { width: var(--page); margin: 0 auto; }
+
+/* ---------- Buttons ---------- */
+
+.button {
+  display: inline-flex;
+  align-items: center;
+  justify-content: center;
+  min-height: 44px;
+  padding: 0 20px;
+  border: 1px solid transparent;
+  border-radius: 2px;
+  font-size: 15px;
+  font-weight: 600;
+  letter-spacing: 0.01em;
+  text-decoration: none;
+  white-space: nowrap;
+  transition: background-color 0.2s var(--ease-out), color 0.2s var(--ease-out), border-color 0.2s var(--ease-out), transform 0.15s var(--ease-out);
+}
+.button:active { transform: translateY(1px); }
+
+.button-ink { background: var(--ink); color: var(--paper); }
+.button-ink:hover { background: #3a3329; }
+
+.button-line { background: transparent; border-color: var(--ink); color: var(--ink); }
+.button-line:hover { background: var(--ink); color: var(--paper); }
+
+/* ---------- Header: centred mark, nav left, tools right ---------- */
+
+.site-header {
+  position: sticky;
+  top: 0;
+  z-index: 20;
+  height: var(--header);
+  background: rgba(242, 236, 225, 0.92);
+  backdrop-filter: blur(8px);
+  border-bottom: 1px solid var(--rule);
+}
+
+.bar {
+  width: min(1440px, calc(100% - 48px));
+  height: 100%;
+  margin: 0 auto;
+  display: grid;
+  grid-template-columns: 1fr auto 1fr;
+  align-items: center;
+  gap: 16px;
+}
+
+.nav { display: flex; gap: 26px; font-size: 14px; }
+.nav a { text-decoration: none; color: var(--slate); }
+.nav a:hover { color: var(--ink); text-decoration: underline; text-underline-offset: 4px; }
+
+.brand {
+  display: inline-flex;
+  flex-direction: column;
+  align-items: center;
+  gap: 1px;
+  text-decoration: none;
+  font-size: 11px;
+  font-weight: 700;
+  letter-spacing: 0.32em;
+  padding-left: 0.32em;
+}
+
+.brand-mark { width: 22px; height: 22px; stroke-width: 1.4; color: var(--ink); }
+.brand-mark circle { fill: currentColor; stroke: none; }
+.brand-mark circle:nth-of-type(1) { fill: var(--coral); }
+
+.tools { display: flex; justify-content: flex-end; align-items: center; gap: 12px; }
+.header-open { min-height: 36px; padding: 0 14px; font-size: 13.5px; }
+
+.lang-switch {
+  display: inline-flex;
+  border: 1px solid var(--rule);
+  border-radius: 2px;
+}
+.lang-switch button {
+  min-width: 36px;
+  min-height: 32px;
+  padding: 0 8px;
+  border: 0;
+  background: transparent;
+  font-size: 12px;
+  font-weight: 700;
+  letter-spacing: 0.08em;
+  color: var(--muted);
+}
+.lang-switch button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }
+
+/* ---------- First screen: headline, then the catalogue shelf ---------- */
+
+.intro {
+  padding: clamp(24px, 4vh, 48px) 0 clamp(32px, 6vh, 64px);
+  overflow: hidden;
+}
+
+.intro-copy {
+  width: var(--page);
+  margin: 0 auto;
+  text-align: center;
+}
+
+.intro h1 {
+  max-width: 25ch;
+  margin: 0 auto;
+  font-family: var(--serif);
+  font-size: clamp(32px, 3.5vw, 52px);
+  font-weight: 500;
+  letter-spacing: -0.015em;
+  text-wrap: balance;
+}
+
+.lede {
+  max-width: 56ch;
+  margin: 16px auto 0;
+  font-size: clamp(16px, 1.2vw, 18px);
+  line-height: 1.6;
+  color: var(--slate);
+  text-wrap: pretty;
+}
+
+.actions {
+  margin-top: 22px;
+  display: flex;
+  flex-wrap: wrap;
+  justify-content: center;
+  gap: 10px;
+}
+
+.catalogue { margin-top: clamp(24px, 4vh, 44px); }
+
+.catalogue-head {
+  width: var(--page);
+  margin: 0 auto 18px;
+  display: flex;
+  flex-wrap: wrap;
+  align-items: center;
+  justify-content: space-between;
+  gap: 12px 24px;
+  padding-bottom: 12px;
+  border-bottom: 1px solid var(--rule);
+}
+
+.query { font-size: 14px; color: var(--slate); }
+.query-label {
+  margin-right: 6px;
+  font-size: 11px;
+  font-weight: 700;
+  letter-spacing: 0.16em;
+  text-transform: uppercase;
+  color: var(--muted);
+}
+.query q { font-family: var(--serif); font-style: italic; font-size: 16px; color: var(--ink); }
+
+.filters { display: flex; flex-wrap: wrap; gap: 4px; }
+.filters button {
+  min-height: 32px;
+  padding: 0 12px;
+  border: 1px solid transparent;
+  border-radius: 999px;
+  background: transparent;
+  font-size: 12px;
+  font-weight: 700;
+  letter-spacing: 0.08em;
+  text-transform: uppercase;
+  color: var(--muted);
+  transition: color 0.2s, border-color 0.2s, background-color 0.2s;
+}
+.filters button:hover { color: var(--ink); border-color: var(--rule); }
+.filters button[aria-pressed="true"] { color: var(--ink); border-color: var(--ink); }
+
+/* The shelf: a full-width window; the track slides so the open spine sits in the centre. */
+.shelf {
+  position: relative;
+  --shelf-h: clamp(240px, 34vh, 340px);
+}
+
+.shelf-window {
+  position: relative;
+  height: calc(var(--shelf-h) + 40px);
+  overflow: hidden;
+  -webkit-mask-image: linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent);
+  mask-image: linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent);
+}
+
+/* The plank the spines stand on. */
+.shelf-window::after {
+  content: "";
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 0;
+  height: 14px;
+  background: linear-gradient(#cdbd9f, #b8a684);
+  box-shadow: 0 6px 12px rgba(80, 60, 30, 0.12);
+}
+
+.shelf-track {
+  --open: 236px;
+  position: absolute;
+  left: 0;
+  bottom: 14px;
+  height: var(--shelf-h);
+  display: flex;
+  align-items: flex-end;
+  column-gap: 5px;
+  transform: translateX(var(--shift, 0));
+  transition: transform 0.7s var(--ease-out);
+}
+
+.spine {
+  --bg: #d9cbb0;
+  --fg: var(--ink);
+  position: relative;
+  flex: none;
+  width: var(--w);
+  height: var(--h);
+  padding: 12px 0 10px;
+  display: flex;
+  flex-direction: column;
+  align-items: center;
+  gap: 10px;
+  overflow: hidden;
+  border: 0;
+  border-radius: 2px 2px 0 0;
+  background: var(--bg);
+  color: var(--fg);
+  /* Bands near head and foot, and a rounded-spine shade. */
+  background-image:
+    linear-gradient(transparent 22px, rgba(0, 0, 0, 0.14) 22px 24px, transparent 24px calc(100% - 34px), rgba(0, 0, 0, 0.14) calc(100% - 34px) calc(100% - 32px), transparent 0),
+    linear-gradient(90deg, rgba(0, 0, 0, 0.12), rgba(255, 255, 255, 0.12) 30%, rgba(0, 0, 0, 0) 60%, rgba(0, 0, 0, 0.16));
+  transition: width 0.6s var(--ease-out), height 0.6s var(--ease-out), transform 0.35s var(--ease-out), opacity 0.35s var(--ease-out), box-shadow 0.35s var(--ease-out);
+}
+
+.spine-emblem { width: 14px; height: 14px; flex: none; stroke-width: 1.6; }
+
+.spine-title {
+  flex: 1;
+  min-height: 0;
+  writing-mode: vertical-rl;
+  transform: rotate(180deg);
+  overflow: hidden;
+  text-overflow: ellipsis;
+  white-space: nowrap;
+  font-family: var(--serif);
+  font-size: 15px;
+  letter-spacing: 0.02em;
+}
+
+.spine-rule { flex: 1; width: 1px; margin: 6px 0; background: currentColor; opacity: 0.25; }
+
+.spine-kind {
+  flex: none;
+  font-size: 9px;
+  font-weight: 800;
+  letter-spacing: 0.12em;
+  opacity: 0.8;
+}
+
+.spine.deco { opacity: 0.55; }
+.spine.real:hover:not(.open):not(:disabled) { transform: translateY(-10px); }
+.spine.real:disabled { cursor: default; opacity: 0.22; }
+
+/* Cited spines carry a highlighter tab at the head. */
+.spine.cited::before {
+  content: "";
+  position: absolute;
+  top: 0;
+  right: 6px;
+  width: 8px;
+  height: 18px;
+  background: var(--marker);
+  clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 75%, 0 100%);
+}
+
+/* The open spine: pulled out and turned face-on. */
+.spine .face {
+  position: absolute;
+  inset: 0;
+  padding: 18px 18px 16px;
+  display: flex;
+  flex-direction: column;
+  gap: 10px;
+  text-align: left;
+  opacity: 0;
+  visibility: hidden;
+  transition: opacity 0.3s var(--ease-out), visibility 0s linear 0.3s;
+}
+
+.spine.open {
+  width: var(--open);
+  height: calc(var(--shelf-h) + 6px);
+  box-shadow: 0 18px 40px rgba(60, 40, 15, 0.28), 0 2px 0 rgba(0, 0, 0, 0.1);
+  background-image: linear-gradient(90deg, rgba(0, 0, 0, 0.18) 0 6px, rgba(255, 255, 255, 0.08) 6px 9px, transparent 9px);
+  transform: translateY(-8px);
+}
+
+.spine.open > .spine-emblem, .spine.open > .spine-title, .spine.open > .spine-kind { opacity: 0; }
+.spine.open .face {
+  opacity: 1;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.25s, visibility 0s;
+}
+
+.face-top { display: flex; justify-content: space-between; align-items: center; }
+.face-kind { font-size: 10px; font-weight: 800; letter-spacing: 0.18em; }
+.face-emblem { width: 18px; height: 18px; }
+
+.face-title {
+  margin-top: 6px;
+  padding-bottom: 12px;
+  border-bottom: 1px solid currentColor;
+  font-family: var(--serif);
+  font-size: 23px;
+  line-height: 1.15;
+}
+
+/* Text block: the cited passage when there is one, ruled "text lines" when not. */
+.face-text {
+  flex: 1;
+  min-height: 0;
+  overflow: hidden;
+  font-family: var(--serif);
+  font-size: 13px;
+  line-height: 1.5;
+  opacity: 0.9;
+}
+.face-text:empty {
+  background: repeating-linear-gradient(transparent 0 9px, currentColor 9px 10px, transparent 10px 19px);
+  opacity: 0.18;
+  margin-right: 22%;
+}
+.spine.cited .face-text {
+  padding: 8px 10px;
+  background: var(--marker-soft);
+  color: var(--ink);
+  border-radius: 2px;
+  opacity: 1;
+}
+
+.face-mark { font-size: 12px; font-weight: 800; letter-spacing: 0.04em; }
+.face-mark:empty, .face-foot:empty { display: none; }
+.face-foot { font-size: 11px; opacity: 0.75; font-variant-numeric: tabular-nums; }
+
+.spine.t-coral  { --bg: #d9572f; --fg: #fff8f2; }
+.spine.t-night  { --bg: #1d2340; --fg: #f4ead6; }
+.spine.t-marker { --bg: #f2c94c; --fg: #1f1b16; }
+.spine.t-violet { --bg: #5b45c9; --fg: #f6f2ff; }
+.spine.t-teal   { --bg: #0c7a71; --fg: #f0fbf9; }
+.spine.t-blue   { --bg: #2d4fb8; --fg: #f3f6ff; }
+.spine.t-paper  { --bg: #fbf7ef; --fg: #1f1b16; }
+.spine.t-green  { --bg: #2b6e47; --fg: #f1f8f2; }
+.spine.t-amber  { --bg: #b97a0c; --fg: #fffaf0; }
+.spine.t-ink    { --bg: #1f1b16; --fg: #f2ece1; }
+.spine.t-sand   { --bg: #d9cbb0; }
+.spine.t-clay   { --bg: #b9876a; --fg: #2a1d14; }
+.spine.t-sage   { --bg: #a3b29a; }
+.spine.t-dusk   { --bg: #7d7a99; --fg: #f2f0f8; }
+.spine.t-rust   { --bg: #9c4f35; --fg: #f8ece4; }
+.spine.t-paper.open, .spine.t-paper { box-shadow: inset 0 0 0 1px var(--rule); }
+
+/* First paint: spines rise onto the shelf, one after another. */
+.catalogue:not(.ready):not(.still) .spine { transform: translateY(110%); }
+.catalogue.ready .spine {
+  animation: rise 0.9s var(--ease-out) backwards;
+  animation-delay: calc(var(--i) * 22ms);
+}
+@keyframes rise { from { transform: translateY(110%); } }
+
+.shelf-arrow {
+  position: absolute;
+  top: 50%;
+  z-index: 2;
+  width: 40px;
+  height: 40px;
+  display: grid;
+  place-items: center;
+  padding: 0;
+  border: 1px solid var(--ink);
+  border-radius: 50%;
+  background: var(--paper);
+  color: var(--ink);
+  transform: translateY(-50%);
+  transition: background-color 0.2s, color 0.2s;
+}
+.shelf-arrow:hover { background: var(--ink); color: var(--paper); }
+.shelf-arrow svg { width: 18px; height: 18px; }
+.shelf-arrow.prev { left: max(16px, calc(50% - 600px)); }
+.shelf-arrow.next { right: max(16px, calc(50% - 600px)); }
+
+/* The caption under the featured document. */
+.plate {
+  width: min(640px, calc(100% - 32px));
+  margin: 22px auto 0;
+  text-align: center;
+  min-height: 84px;
+}
+.plate-title { font-family: var(--serif); font-size: 22px; }
+.plate-kind {
+  margin-left: 6px;
+  font-family: var(--sans);
+  font-size: 10px;
+  font-weight: 800;
+  letter-spacing: 0.16em;
+  color: var(--muted);
+  vertical-align: middle;
+}
+.plate-caption { margin-top: 6px; font-size: 15px; line-height: 1.55; color: var(--slate); text-wrap: pretty; }
+.plate-caption mark { background: linear-gradient(transparent 12%, var(--marker) 12% 88%, transparent 88%); color: var(--ink); padding: 0 2px; }
+.plate-caption .chip {
+  display: inline-block;
+  padding: 0 6px;
+  border-radius: 3px;
+  background: var(--ink);
+  color: var(--marker);
+  font-size: 12px;
+  font-weight: 800;
+  vertical-align: 1px;
+}
+.plate-caption .page { font-size: 12.5px; color: var(--muted); white-space: nowrap; }
+
+/* ---------- Scroll story (canvas on a white plate) ---------- */
+
+.hero {
+  height: 1000vh;
+  position: relative;
+  border-top: 1px solid var(--rule);
+}
+
+.hero-pin {
+  position: sticky;
+  top: var(--header);
+  height: calc(100vh - var(--header));
+  width: min(1480px, calc(100% - 48px));
+  margin: 0 auto;
+  display: grid;
+  grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+  gap: 40px;
+  align-items: center;
+  overflow: hidden;
+}
+
+.hero-art {
+  position: relative;
+  height: min(820px, calc(100vh - var(--header) - 40px));
+  min-width: 0;
+  background: var(--plate);
+  border: 1px solid var(--rule);
+  box-shadow: 0 1px 0 var(--rule-soft), 0 20px 40px -24px rgba(60, 40, 15, 0.25);
+}
+
+#hero-canvas { display: block; width: 100%; height: 100%; }
+
+.story { display: flex; flex-direction: column; gap: 32px; align-self: center; }
+
+.steps { display: flex; flex-wrap: wrap; gap: 14px 22px; }
+
+.phase p {
+  margin-bottom: 8px;
+  font-size: 11px;
+  font-weight: 700;
+  letter-spacing: 0.14em;
+  text-transform: uppercase;
+  color: var(--muted);
+}
+
+.phase > div { display: flex; gap: 4px; align-items: flex-end; height: 52px; }
+
+/* Steps are small spines: done ones fill with ink, the current one stands taller in coral. */
+.steps button {
+  width: 30px;
+  height: 40px;
+  padding: 0 0 4px;
+  display: flex;
+  align-items: flex-end;
+  justify-content: center;
+  border: 1px solid var(--ink);
+  border-radius: 2px 2px 0 0;
+  background: var(--plate);
+  color: var(--ink);
+  font-size: 12px;
+  font-weight: 700;
+  font-variant-numeric: tabular-nums;
+  transition: background-color 0.3s var(--ease-out), color 0.3s var(--ease-out), height 0.3s var(--ease-out);
+}
+.steps button:hover { background: var(--paper-deep); }
+.steps button.done { background: var(--ink); color: var(--paper); }
+.steps button[aria-current="step"] { height: 52px; background: var(--coral); border-color: var(--coral); color: #fff; }
+
+.captions { display: grid; }
+
+.captions article {
+  grid-area: 1 / 1;
+  opacity: 0;
+  transform: translateY(10px);
+  visibility: hidden;
+  transition: opacity 0.35s var(--ease-out), transform 0.45s var(--ease-out), visibility 0s linear 0.35s;
+}
+
+.captions article.active {
+  opacity: 1;
+  transform: none;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.08s, transform 0.55s var(--ease-out) 0.08s, visibility 0s;
+}
+
+.captions h2 {
+  display: flex;
+  align-items: baseline;
+  gap: 14px;
+  font-family: var(--serif);
+  font-size: clamp(32px, 3.2vw, 48px);
+  font-weight: 500;
+  letter-spacing: -0.01em;
+}
+
+.caption-n {
+  font-family: var(--sans);
+  font-size: 0.42em;
+  font-weight: 800;
+  color: var(--coral);
+  font-variant-numeric: tabular-nums;
+}
+
+.captions p {
+  margin-top: 14px;
+  max-width: 34ch;
+  font-size: clamp(16px, 1.3vw, 20px);
+  line-height: 1.55;
+  color: var(--slate);
+}
+
+.story-tip {
+  position: absolute;
+  z-index: 2;
+  max-width: 300px;
+  padding: 9px 12px;
+  border: 1px solid var(--rule);
+  border-radius: 4px;
+  background: #fff;
+  box-shadow: 0 8px 24px rgba(40, 30, 15, 0.14);
+  font-size: 13.5px;
+  line-height: 1.45;
+  color: var(--ink);
+  pointer-events: none;
+}
+
+.scroll-hint {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 8px;
+  text-align: center;
+  font-size: 13px;
+  color: var(--muted);
+  transition: opacity 0.4s var(--ease-out);
+}
+.hero-pin:not([data-stage="0"]) .scroll-hint { opacity: 0; }
+
+/* Presentation: the story fills the screen and the keyboard drives it. */
+.present-bar { display: none; }
+
+body.presenting { overflow: hidden; }
+body.presenting .site-header, body.presenting .scroll-hint { display: none; }
+
+body.presenting .hero-pin {
+  position: fixed;
+  inset: 0;
+  z-index: 50;
+  width: 100vw;
+  height: 100vh;
+  padding: 4vh 3vw;
+  gap: 3vw;
+  grid-template-columns: minmax(340px, 26fr) 74fr;
+  background: var(--paper);
+}
+
+body.presenting .hero-art { height: calc(100vh - 8vh); }
+body.presenting .captions h2 { font-size: clamp(36px, 3.6vw, 64px); }
+body.presenting .captions p { font-size: clamp(20px, 1.7vw, 30px); max-width: 30ch; }
+body.presenting .steps button { width: 36px; height: 46px; font-size: 14px; }
+body.presenting .steps button[aria-current="step"] { height: 60px; }
+
+body.presenting .present-bar {
+  position: absolute;
+  left: 3vw;
+  bottom: 4vh;
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  color: var(--slate);
+  font-size: 14px;
+}
+
+.present-bar button {
+  display: grid;
+  place-items: center;
+  width: 38px;
+  height: 38px;
+  padding: 0;
+  border: 1px solid var(--ink);
+  border-radius: 50%;
+  background: var(--paper);
+  color: var(--ink);
+}
+.present-bar button:hover { background: var(--ink); color: var(--paper); }
+.present-bar svg { width: 18px; height: 18px; }
+.present-bar span { margin-left: 8px; font-variant-numeric: tabular-nums; }
+
+/* ---------- Retrieval modes: a catalogue index ---------- */
+
+.modes-section {
+  padding: clamp(72px, 10vw, 128px) 0;
+  background: var(--paper-deep);
+  border-top: 1px solid var(--rule);
+}
+
+.modes-head {
+  display: grid;
+  grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
+  gap: 12px 48px;
+  align-items: end;
+  padding-bottom: 28px;
+  border-bottom: 2px solid var(--ink);
+}
+.modes-head h2 { font-family: var(--serif); font-size: clamp(32px, 4vw, 52px); font-weight: 500; grid-row: span 2; }
+.modes-head > p:not(.signal-key) { font-size: 17px; color: var(--slate); max-width: 58ch; }
+
+.signal-key { display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 13.5px; color: var(--slate); }
+.signal-key > span, .modes dt { display: inline-flex; align-items: center; gap: 8px; }
+
+.sig { width: 10px; height: 10px; border-radius: 50%; flex: none; }
+.sig-meaning { background: #3d63d8; }
+.sig-keywords { background: #d99a12; }
+.sig-graph { background: #2b8c55; }
+.sig-none { border: 1.5px solid var(--muted); }
+.sigs { display: inline-flex; gap: 4px; min-width: 46px; }
+
+.modes { margin: 0; display: grid; grid-template-columns: 1fr 1fr; column-gap: 48px; }
+.modes > div {
+  display: grid;
+  grid-template-columns: minmax(0, 1fr);
+  gap: 6px;
+  padding: 24px 0;
+  border-bottom: 1px solid var(--rule);
+}
+.modes dt { font-family: var(--serif); font-size: 22px; gap: 14px; }
+.modes dd { margin: 0 0 0 52px; color: var(--slate); line-height: 1.55; }
+.no { font-family: var(--sans); font-size: 11px; font-weight: 800; letter-spacing: 0.1em; color: var(--coral); min-width: 38px; }
+
+/* ---------- Closing call to action ---------- */
+
+.end { padding: clamp(80px, 11vw, 140px) 0; text-align: center; }
+.end h2 { margin: 22px 0 28px; font-family: var(--serif); font-size: clamp(30px, 4vw, 52px); font-weight: 500; }
+
+.end-spines {
+  display: flex;
+  justify-content: center;
+  align-items: flex-end;
+  gap: 4px;
+  height: 72px;
+  padding-bottom: 6px;
+  border-bottom: 6px solid #c3b292;
+  width: max-content;
+  margin: 0 auto;
+  min-width: 180px;
+}
+.end-spines i { display: block; width: 16px; border-radius: 2px 2px 0 0; background: var(--c); height: var(--hh); }
+.end-spines i:nth-child(1) { --c: #2d4fb8; --hh: 52px; }
+.end-spines i:nth-child(2) { --c: #f2c94c; --hh: 60px; }
+.end-spines i:nth-child(3) { --c: #d9572f; --hh: 66px; width: 22px; }
+.end-spines i:nth-child(4) { --c: #1d2340; --hh: 58px; }
+.end-spines i:nth-child(5) { --c: #0c7a71; --hh: 48px; }
+.end-spines i:nth-child(6) { --c: #b9876a; --hh: 62px; transform: rotate(12deg); transform-origin: bottom left; margin-left: 6px; }
+.end-spines i:nth-child(7) { --c: #fbf7ef; --hh: 56px; box-shadow: inset 0 0 0 1px var(--rule); }
+
+/* ---------- Footer ---------- */
+
+.site-footer { border-top: 1px solid var(--rule); font-size: 13px; color: var(--muted); }
+.site-footer .bar { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 6px 24px; height: auto; padding: 22px 0; }
+.foot-brand { font-weight: 700; letter-spacing: 0.32em; color: var(--ink); font-size: 11px; }
+
+/* ---------- Narrow screens ---------- */
+
+@media (max-width: 900px) {
+  .hero-pin {
+    width: calc(100% - 32px);
+    grid-template-columns: 1fr;
+    grid-template-rows: auto minmax(0, 1fr);
+    gap: 8px;
+    align-items: start;
+  }
+  .hero-art { height: 100%; margin-bottom: 12px; }
+  .story { gap: 12px; padding-top: 14px; }
+  .steps { gap: 8px 14px; }
+  .phase p { margin-bottom: 4px; font-size: 10px; }
+  .phase > div { gap: 3px; height: 38px; }
+  .steps button { width: 24px; height: 30px; font-size: 10.5px; padding-bottom: 2px; }
+  .steps button[aria-current="step"] { height: 38px; }
+  .captions h2 { font-size: 24px; }
+  .captions p { margin-top: 6px; max-width: none; font-size: 15px; }
+  .present-button { display: none; }
+  .modes-head { grid-template-columns: 1fr; }
+  .modes-head h2 { grid-row: auto; }
+  .modes { grid-template-columns: 1fr; }
+}
+
+@media (max-width: 640px) {
+  :root { --page: calc(100% - 32px); --header: 56px; }
+  .bar { width: calc(100% - 32px); grid-template-columns: auto 1fr; }
+  .nav { display: none; }
+  .brand { flex-direction: row; gap: 8px; font-size: 12px; letter-spacing: 0.24em; padding-left: 0; }
+  .tools { gap: 8px; }
+  .header-open { display: none; }
+  .intro h1 { font-size: 32px; }
+  .catalogue-head { flex-direction: column; align-items: flex-start; }
+  .filters { gap: 2px; }
+  .filters button { padding: 0 9px; }
+  .shelf { --shelf-h: 280px; }
+  .shelf-track { --open: 196px; column-gap: 4px; }
+  .face-title { font-size: 20px; }
+  .shelf-arrow { width: 36px; height: 36px; top: auto; bottom: -58px; transform: none; }
+  .shelf-arrow.prev { left: 16px; }
+  .shelf-arrow.next { right: 16px; }
+  .plate { width: calc(100% - 120px); }
+  .plate-title { font-size: 19px; }
+  .modes dd { margin-left: 0; }
+  .site-footer .bar { flex-direction: column; }
+}
+
+/* ---------- Reduced motion ---------- */
+
+@media (prefers-reduced-motion: reduce) {
+  html { scroll-behavior: auto; }
+  *, *::before, *::after {
+    animation-duration: 0.01ms !important;
+    animation-delay: 0s !important;
+    transition-duration: 0.01ms !important;
+    transition-delay: 0s !important;
+  }
+
+  /* No animation, so no scroll track: the step rail picks a stage and the canvas shows its final frame. */
+  .hero { height: auto; }
+
+  .hero-pin.reduced {
+    position: static;
+    height: auto;
+    min-height: 760px;
+    grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+    grid-template-rows: auto auto;
+    padding: 48px 0;
+  }
+  .hero-pin.reduced .story { grid-column: 1; }
+  .hero-pin.reduced .hero-art { grid-column: 2; grid-row: 1 / span 2; }
+  .scroll-hint { display: none; }
+}
+
+@media (prefers-reduced-motion: reduce) and (max-width: 900px) {
+  .hero-pin.reduced { grid-template-columns: 1fr; grid-template-rows: auto auto 420px; min-height: 0; }
+  .hero-pin.reduced .hero-art { grid-column: 1; grid-row: auto; height: 420px; }
+}
diff --git a/RAG/CODE/frontend/variants/claude-vasari-shelf/variant.mjs b/RAG/CODE/frontend/variants/claude-vasari-shelf/variant.mjs
new file mode 100644
index 0000000..933f8e0
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vasari-shelf/variant.mjs
@@ -0,0 +1,199 @@
+// Vasari shelf: the library as a row of spines; the featured spine is pulled out face-on.
+// The cited passages come from the worked example the scroll story draws (js/story.mjs).
+import { initStory, example } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: {
+    'vs.skip': 'Skip to content',
+    'vs.question': 'Example question',
+    'vs.filter': 'Filter documents',
+    'vs.all': 'All',
+    'vs.cited': 'Cited',
+    'vs.library': 'Document library',
+    'vs.prev': 'Previous document',
+    'vs.next': 'Next document',
+    'vs.cites': 'Cited in the answer',
+    'vs.notCited': 'Not cited in the answer to this question.',
+  },
+  fr: {
+    'vs.skip': 'Aller au contenu',
+    'vs.question': 'Question d’exemple',
+    'vs.filter': 'Filtrer les documents',
+    'vs.all': 'Tous',
+    'vs.cited': 'Cités',
+    'vs.library': 'Bibliothèque de documents',
+    'vs.prev': 'Document précédent',
+    'vs.next': 'Document suivant',
+    'vs.cites': 'Cité dans la réponse',
+    'vs.notCited': 'Non cité dans la réponse à cette question.',
+  },
+});
+
+// `doc` links a spine to one of the three documents of the worked example.
+const DOCS = [
+  { key: 'cover.6', kind: 'PDF', tone: 'blue' },
+  { key: 'cover.4', kind: 'PDF', tone: 'violet' },
+  { key: 'cover.3', kind: 'MD', tone: 'marker', doc: 2 },
+  { key: 'cover.1', kind: 'PDF', tone: 'coral', doc: 0 },
+  { key: 'cover.2', kind: 'DOCX', tone: 'night', doc: 1 },
+  { key: 'cover.7', kind: 'DOCX', tone: 'paper' },
+  { key: 'cover.5', kind: 'TXT', tone: 'teal' },
+  { key: 'cover.8', kind: 'MD', tone: 'green' },
+  { key: 'cover.9', kind: 'PDF', tone: 'amber' },
+  { key: 'cover.10', kind: 'TXT', tone: 'ink' },
+];
+const START = 3; // Q3 operations report: source of citation [1]
+const EMBLEM = {
+  PDF: '<circle cx="8" cy="8" r="4.5"/>',
+  DOCX: '<path d="M8 2.5 13.5 8 8 13.5 2.5 8z"/>',
+  MD: '<path d="M3 12.5v-9l5 5 5-5v9"/>',
+  TXT: '<path d="M3 4h10M3 8h10M3 12h6"/>',
+};
+const DECO_TONES = ['sand', 'clay', 'sage', 'dusk', 'paper', 'rust', 'sand', 'ink', 'clay', 'sage', 'dusk', 'rust'];
+const DECO_KINDS = ['PDF', 'MD', 'DOCX', 'TXT'];
+const reduced = matchMedia('(prefers-reduced-motion: reduce)');
+
+// Citations [n] of the example answer that point into document `doc`, with their passages.
+export function citationsFor(ex, doc) {
+  return ex.kept.map((chunk, i) => ({ n: i + 1, chunk: ex.chunks[chunk] })).filter(c => c.chunk.doc === doc);
+}
+
+const svg = (kind, cls) => `<svg class="${cls}" viewBox="0 0 16 16" aria-hidden="true">${EMBLEM[kind]}</svg>`;
+
+function decoSpine(i) {
+  const el = document.createElement('span');
+  const kind = DECO_KINDS[i % 4];
+  el.className = `spine deco t-${DECO_TONES[i % DECO_TONES.length]}`;
+  el.setAttribute('aria-hidden', 'true');
+  el.style.setProperty('--w', `${30 + ((i * 7) % 4) * 6}px`);
+  el.style.setProperty('--h', `${78 + ((i * 5) % 5) * 4}%`);
+  el.style.setProperty('--i', String(i));
+  el.innerHTML = `${svg(kind, 'spine-emblem')}<span class="spine-rule"></span><span class="spine-kind">${kind}</span>`;
+  return el;
+}
+
+function realSpine(d, i) {
+  const el = document.createElement('button');
+  el.type = 'button';
+  el.className = `spine real t-${d.tone}`;
+  el.style.setProperty('--w', `${46 + ((i * 3) % 3) * 6}px`);
+  el.style.setProperty('--h', `${86 + ((i * 7) % 4) * 4}%`);
+  el.dataset.kind = d.kind;
+  el.innerHTML = `${svg(d.kind, 'spine-emblem')}<span class="spine-title"></span><span class="spine-kind">${d.kind}</span>`
+    + `<span class="face" aria-hidden="true"><span class="face-top"><span class="face-kind">${d.kind}</span>${svg(d.kind, 'face-emblem')}</span>`
+    + '<span class="face-title"></span><span class="face-text"></span><span class="face-mark"></span><span class="face-foot"></span></span>';
+  return el;
+}
+
+function initCatalogue(root) {
+  if (!root) return;
+  const track = root.querySelector('[data-track]');
+  const win = root.querySelector('.shelf-window');
+  const plate = { title: root.querySelector('[data-plate-title]'), kind: root.querySelector('[data-plate-kind]'), caption: root.querySelector('[data-plate-caption]') };
+  const query = root.querySelector('[data-query]');
+  const spines = DOCS.map(realSpine);
+  const left = Array.from({ length: 12 }, (_, i) => decoSpine(i));
+  const right = Array.from({ length: 12 }, (_, i) => decoSpine(i + 22));
+  track.append(...left, ...spines, ...right);
+  spines.forEach((el, i) => el.style.setProperty('--i', String(12 + i)));
+
+  let active = START;
+  let filter = 'all';
+  const ex = () => example(getLang());
+  const matches = i => {
+    const d = DOCS[i];
+    if (filter === 'all') return true;
+    if (filter === 'cited') return d.doc !== undefined && citationsFor(ex(), d.doc).length > 0;
+    return d.kind === filter;
+  };
+
+  // Centre the open spine: final widths are known from --w and --open, so no waiting on the width transition.
+  const centre = () => {
+    const style = getComputedStyle(track);
+    const gap = parseFloat(style.columnGap) || 0;
+    const open = parseFloat(style.getPropertyValue('--open')) || 220;
+    const items = [...track.children];
+    const target = spines[active];
+    let x = 0;
+    for (const el of items) {
+      if (el === target) break;
+      x += parseFloat(el.style.getPropertyValue('--w')) + gap;
+    }
+    track.style.setProperty('--shift', `${(win.clientWidth / 2 - x - open / 2).toFixed(1)}px`);
+  };
+
+  const render = () => {
+    const e = ex();
+    query.textContent = e.text.question;
+    spines.forEach((el, i) => {
+      const d = DOCS[i];
+      const title = t(d.key);
+      const cites = d.doc === undefined ? [] : citationsFor(e, d.doc);
+      const on = matches(i);
+      el.querySelector('.spine-title').textContent = title;
+      el.querySelector('.face-title').textContent = title;
+      el.querySelector('.face-text').textContent = cites[0] ? cites[0].chunk.text : '';
+      el.querySelector('.face-mark').textContent = cites.map(c => `[${c.n}]`).join(' ');
+      el.querySelector('.face-foot').textContent = cites[0] ? `${e.l.page} ${cites[0].chunk.page}` : '';
+      el.classList.toggle('cited', cites.length > 0);
+      el.classList.toggle('open', i === active);
+      el.classList.toggle('out', !on);
+      el.disabled = !on;
+      el.setAttribute('aria-pressed', String(i === active));
+      el.setAttribute('aria-label', `${title}, ${d.kind}${cites.length ? `, ${t('vs.cites')} ${cites.map(c => `[${c.n}]`).join(' ')}` : ''}`);
+    });
+    const d = DOCS[active];
+    const cites = d.doc === undefined ? [] : citationsFor(e, d.doc);
+    plate.title.textContent = t(d.key);
+    plate.kind.textContent = d.kind;
+    plate.caption.replaceChildren();
+    if (cites.length) {
+      const c = cites[0];
+      const chips = cites.map(x => `[${x.n}]`).join(' ');
+      const chip = Object.assign(document.createElement('span'), { className: 'chip', textContent: chips });
+      const text = Object.assign(document.createElement('mark'), { textContent: c.chunk.text });
+      const page = Object.assign(document.createElement('span'), { className: 'page', textContent: `${e.l.page} ${c.chunk.page}` });
+      plate.caption.append(chip, ' ', text, ' ', page);
+    } else {
+      plate.caption.textContent = t('vs.notCited');
+    }
+    root.querySelectorAll('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === filter)));
+    centre();
+  };
+
+  const select = i => { active = i; render(); };
+  const step = dir => {
+    for (let k = 1; k <= DOCS.length; k++) {
+      const i = (active + dir * k + DOCS.length * k) % DOCS.length;
+      if (matches(i)) { select(i); return; }
+    }
+  };
+  spines.forEach((el, i) => el.addEventListener('click', () => select(i)));
+  root.querySelector('[data-shelf-prev]').addEventListener('click', () => step(-1));
+  root.querySelector('[data-shelf-next]').addEventListener('click', () => step(1));
+  root.querySelector('.shelf').addEventListener('keydown', event => {
+    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
+    event.preventDefault();
+    step(event.key === 'ArrowLeft' ? -1 : 1);
+    spines[active].focus({ preventScroll: true });
+  });
+  root.querySelectorAll('[data-filter]').forEach(b => b.addEventListener('click', () => {
+    filter = b.dataset.filter;
+    if (!matches(active)) active = DOCS.findIndex((_, i) => matches(i));
+    render();
+  }));
+  document.addEventListener('langchange', render);
+  new ResizeObserver(centre).observe(win);
+  render();
+  // Spines rise onto the shelf once the first position is set.
+  requestAnimationFrame(() => root.classList.add(reduced.matches ? 'still' : 'ready'));
+}
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+initCatalogue(document.querySelector('[data-catalogue]'));
+initStory(document.getElementById('hero-canvas'));
diff --git a/RAG/CODE/frontend/variants/claude-vhs-archive/NOTES.md b/RAG/CODE/frontend/variants/claude-vhs-archive/NOTES.md
new file mode 100644
index 0000000..0055d21
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vhs-archive/NOTES.md
@@ -0,0 +1,19 @@
+# vhs-archive variant
+
+## Taken from the template
+- Pale grey page with a cover-flow arc: one sleeve face-on in the centre, the others turned into spines that recede in perspective on both sides, with a soft floor reflection.
+- The centred item's title set below the arc in a large coloured display style (condensed italic capitals with a slight colour split).
+- Very large faint characters at the far left and right as texture: a pilcrow and a section sign (passage and section marks), and citation brackets behind the closing call to action.
+- A thin timeline scrubber with major and minor ticks along the bottom of the hero.
+
+## Adapted for RAGIFY
+- The arc is the example document archive: the ten example documents of the current landing page (same titles and file types, translated through the existing `cover.*` keys), drawn with CSS gradients only.
+- Scrubbing moves through the documents. The scrubber is a native range input (keyboard and screen-reader accessible, `aria-valuetext` names the document); clicking a sleeve or dragging across the arc also scrubs.
+- The story section reuses `js/story.mjs` unchanged on a light #f5f7fb surface; step buttons and captions are restyled as tape-counter squares and condensed display headings.
+- Retrieval modes are a numbered catalogue of index cards; the six modes and descriptions are unchanged.
+- New strings (EN/FR): `vhs.skip`, `vhs.example`, `vhs.scrub`.
+
+## Unfinished or limited
+- The floor reflection uses `-webkit-box-reflect`, so Firefox shows no reflection.
+- The display face relies on system condensed fonts (Avenir Next Condensed on macOS); other systems fall back to Arial Narrow or the system sans.
+- The arc has no autoplay; it moves only when the visitor scrubs, clicks or drags.
diff --git a/RAG/CODE/frontend/variants/claude-vhs-archive/index.html b/RAG/CODE/frontend/variants/claude-vhs-archive/index.html
new file mode 100644
index 0000000..2095d78
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vhs-archive/index.html
@@ -0,0 +1,145 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#e4e5e8">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main" data-i18n="vhs.skip">Skip to content</a>
+  <header class="site-header">
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home">
+        <svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg>
+        RAGIFY
+      </a>
+      <nav aria-label="Main navigation" class="nav" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch>
+          <button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button>
+        </div>
+        <a class="button button-primary button-small" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </nav>
+    </div>
+  </header>
+
+  <main id="main">
+    <section class="archive" id="top" aria-labelledby="hero-title">
+      <div class="glyphs" aria-hidden="true"><span>¶</span><span>§</span></div>
+
+      <div class="archive-head">
+        <h1 id="hero-title"><span data-i18n="hero.title">Ask your documents. Check every answer against its source.</span> <span class="cite-chip" aria-hidden="true">[1]</span></h1>
+        <div class="archive-intro">
+          <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+          <div class="hero-actions">
+            <a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+            <a class="button button-quiet" href="#how" data-story-start data-i18n="hero.how">See how it works</a>
+            <button class="button button-quiet" type="button" data-present data-i18n="hero.present">Present</button>
+          </div>
+        </div>
+      </div>
+
+      <div class="flow" data-flow aria-hidden="true">
+        <div class="flow-stage">
+          <div class="tape c-coral art-bars" data-kind="PDF"><span class="tape-kind">PDF</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.1">Q3 operations report</span><span class="tape-no">01</span></div>
+          <div class="tape c-night art-lines" data-kind="DOCX"><span class="tape-kind">DOCX</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.2">Supplier contract</span><span class="tape-no">02</span></div>
+          <div class="tape c-marker art-dots" data-kind="MD"><span class="tape-kind">MD</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.3">Team handbook</span><span class="tape-no">03</span></div>
+          <div class="tape c-violet art-rings" data-kind="PDF"><span class="tape-kind">PDF</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.4">Board minutes, March</span><span class="tape-no">04</span></div>
+          <div class="tape c-teal art-wave" data-kind="TXT"><span class="tape-kind">TXT</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.5">Field notes</span><span class="tape-no">05</span></div>
+          <div class="tape c-blue art-grid" data-kind="PDF"><span class="tape-kind">PDF</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.6">Research paper</span><span class="tape-no">06</span></div>
+          <div class="tape c-paper art-quote" data-kind="DOCX"><span class="tape-kind">DOCX</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.7">Product spec v4</span><span class="tape-no">07</span></div>
+          <div class="tape c-green art-rings" data-kind="MD"><span class="tape-kind">MD</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.8">Safety briefing</span><span class="tape-no">08</span></div>
+          <div class="tape c-amber art-grid" data-kind="PDF"><span class="tape-kind">PDF</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.9">Invoice archive</span><span class="tape-no">09</span></div>
+          <div class="tape c-ink art-lines" data-kind="TXT"><span class="tape-kind">TXT</span><i class="tape-art"></i><span class="tape-label" data-i18n="cover.10">Meeting transcript</span><span class="tape-no">10</span></div>
+        </div>
+      </div>
+
+      <div class="now-playing" aria-hidden="true">
+        <p class="now-meta"><span data-now-kind>PDF</span><span data-now-no>01 / 10</span></p>
+        <p class="now-title" data-now-title>Q3 operations report</p>
+      </div>
+
+      <div class="scrubber">
+        <span class="scrub-end" aria-hidden="true" data-i18n="vhs.example">Example archive</span>
+        <div class="scrub-track">
+          <i class="scrub-ticks" aria-hidden="true"></i>
+          <input type="range" min="0" max="9" step="1" value="0" data-scrub aria-label="Browse the example documents" data-i18n-attr="aria-label:vhs.scrub">
+        </div>
+        <span class="scrub-end" aria-hidden="true" data-now-count>01 / 10</span>
+      </div>
+    </section>
+
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="section modes-section" aria-labelledby="modes-title">
+      <div class="container split">
+        <div class="split-intro">
+          <h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div><dt><span class="mode-no" aria-hidden="true">01</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="mode-no" aria-hidden="true">02</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="mode-no" aria-hidden="true">03</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="mode-no" aria-hidden="true">04</span><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="mode-no" aria-hidden="true">05</span><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div><dt><span class="mode-no" aria-hidden="true">06</span><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+    <section class="section end-cta" aria-labelledby="cta-title">
+      <div class="glyphs glyphs-small" aria-hidden="true"><span>[</span><span>]</span></div>
+      <div class="container">
+        <h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2>
+        <a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </div>
+    </section>
+  </main>
+
+  <footer class="site-footer">
+    <div class="bar">
+      <span>RAGIFY</span>
+      <span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span>
+    </div>
+  </footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/claude-vhs-archive/style.css b/RAG/CODE/frontend/variants/claude-vhs-archive/style.css
new file mode 100644
index 0000000..d64d114
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vhs-archive/style.css
@@ -0,0 +1,849 @@
+/*
+  RAGIFY, archive edition.
+  A pale grey stack room: example documents as sleeves on a cover-flow arc, a thin timeline scrubber,
+  oversized passage and section marks as texture. The story canvas sits on a light reading surface.
+*/
+:root {
+  --page-bg: #e4e5e8;
+  --page-bg-2: #dcdde1;
+  --surface: #f5f7fb;
+  --white: #ffffff;
+  --ink: #111a36;
+  --slate: #474f63;
+  --faint: #6b7286;
+  --rule: #c8cad1;
+  --rule-soft: #d6d8dd;
+  --coral: #f0643f;
+  --violet: #7b5cff;
+  --teal: #0f9f94;
+  --blue: #2f5bea;
+  --marker: #ffd84d;
+
+  --sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
+  --display: "Avenir Next Condensed", "Helvetica Neue Condensed", "Arial Narrow", "Roboto Condensed", system-ui, sans-serif;
+  --mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
+  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
+  --page: min(1240px, calc(100% - 48px));
+
+  font-family: var(--sans);
+  font-size: 16px;
+  line-height: 1.55;
+  color: var(--ink);
+  background: var(--page-bg);
+  font-synthesis: none;
+  -webkit-font-smoothing: antialiased;
+}
+
+* { box-sizing: border-box; }
+
+body {
+  margin: 0;
+  min-width: 320px;
+  background: var(--page-bg);
+  overflow-x: hidden;
+}
+
+h1, h2, h3 { margin: 0; line-height: 1.1; }
+p { margin: 0; }
+a { color: inherit; text-decoration: none; }
+button { font: inherit; cursor: pointer; }
+
+:focus-visible {
+  outline: 2px solid var(--blue);
+  outline-offset: 3px;
+}
+
+[hidden] { display: none !important; }
+
+.skip {
+  position: absolute;
+  left: 16px;
+  top: -60px;
+  z-index: 100;
+  padding: 8px 14px;
+  background: var(--ink);
+  color: #fff;
+  border-radius: 4px;
+}
+.skip:focus { top: 12px; }
+
+svg {
+  fill: none;
+  stroke: currentColor;
+  stroke-width: 1.8;
+  stroke-linecap: round;
+  stroke-linejoin: round;
+}
+
+/* ---------- Buttons ---------- */
+
+.button {
+  display: inline-flex;
+  align-items: center;
+  justify-content: center;
+  min-height: 44px;
+  padding: 0 20px;
+  border: 1px solid transparent;
+  border-radius: 3px;
+  font-size: 15px;
+  font-weight: 600;
+  white-space: nowrap;
+  transition: background-color 0.2s var(--ease-out), border-color 0.2s var(--ease-out), transform 0.15s var(--ease-out);
+}
+.button:active { transform: translateY(1px); }
+
+.button-primary { background: var(--ink); color: #fff; }
+.button-primary:hover { background: #26304f; }
+
+.button-quiet { background: transparent; border-color: #a9adb8; color: var(--ink); }
+.button-quiet:hover { background: rgba(255, 255, 255, 0.55); border-color: var(--ink); }
+
+.button-small { min-height: 34px; padding: 0 14px; font-size: 14px; }
+
+/* ---------- Header and footer ---------- */
+
+.bar {
+  width: var(--page);
+  margin: 0 auto;
+  display: flex;
+  align-items: center;
+  justify-content: space-between;
+  gap: 24px;
+}
+
+.site-header {
+  position: sticky;
+  top: 0;
+  z-index: 10;
+  height: 60px;
+  display: flex;
+  background: rgba(228, 229, 232, 0.9);
+  backdrop-filter: blur(8px);
+  border-bottom: 1px solid var(--rule);
+}
+
+.brand {
+  display: inline-flex;
+  align-items: center;
+  gap: 9px;
+  font-weight: 800;
+  font-size: 17px;
+  letter-spacing: 0.08em;
+}
+
+.brand-mark { width: 24px; height: 24px; stroke-width: 1.4; }
+.brand-mark circle { fill: currentColor; stroke: none; }
+
+.nav {
+  display: flex;
+  align-items: center;
+  gap: 24px;
+  font-size: 14.5px;
+}
+
+.nav > a:not(.button) { color: var(--slate); }
+.nav > a:not(.button):hover { color: var(--ink); }
+
+.lang-switch {
+  display: inline-flex;
+  padding: 2px;
+  border: 1px solid #a9adb8;
+  border-radius: 3px;
+}
+
+.lang-switch button {
+  min-width: 34px;
+  min-height: 28px;
+  padding: 2px 8px;
+  border: 0;
+  border-radius: 2px;
+  background: none;
+  font-family: var(--mono);
+  font-size: 12px;
+  font-weight: 700;
+  color: var(--slate);
+}
+
+.lang-switch button[aria-pressed="true"] { background: var(--ink); color: #fff; }
+
+.site-footer {
+  padding: 28px 0;
+  border-top: 1px solid var(--rule);
+  color: var(--slate);
+  font-family: var(--mono);
+  font-size: 12.5px;
+  letter-spacing: 0.02em;
+}
+
+/* ---------- Hero: the archive ---------- */
+
+.archive {
+  position: relative;
+  min-height: max(700px, calc(100svh - 60px));
+  display: grid;
+  grid-template-rows: auto minmax(300px, 1fr) auto auto;
+  padding: clamp(28px, 4vh, 48px) 0 28px;
+  overflow: hidden;
+  isolation: isolate;
+  background:
+    radial-gradient(ellipse 60% 45% at 50% 62%, rgba(255, 255, 255, 0.7), transparent 70%),
+    var(--page-bg);
+}
+
+/* Faint scan lines over the whole stack room. */
+.archive::after {
+  content: "";
+  position: absolute;
+  inset: 0;
+  z-index: -1;
+  background: repeating-linear-gradient(to bottom, rgba(17, 26, 54, 0.025) 0 1px, transparent 1px 4px);
+  pointer-events: none;
+}
+
+.glyphs {
+  position: absolute;
+  inset: 0;
+  z-index: -1;
+  display: flex;
+  justify-content: space-between;
+  align-items: center;
+  pointer-events: none;
+  font-family: var(--serif, Georgia, serif);
+  font-size: clamp(260px, 52vh, 620px);
+  line-height: 1;
+  color: rgba(17, 26, 54, 0.055);
+  user-select: none;
+}
+.glyphs span:first-child { transform: translateX(-18%); }
+.glyphs span:last-child { transform: translateX(14%); }
+
+.archive-head {
+  width: var(--page);
+  margin: 0 auto;
+  display: grid;
+  grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
+  gap: 48px;
+  align-items: end;
+}
+
+.archive h1 {
+  font-family: var(--display);
+  font-size: clamp(34px, 4.1vw, 62px);
+  font-weight: 800;
+  line-height: 1.02;
+  letter-spacing: -0.015em;
+  text-wrap: balance;
+}
+
+.cite-chip {
+  display: inline-block;
+  padding: 0 0.18em;
+  background: var(--marker);
+  font-family: var(--mono);
+  font-size: 0.42em;
+  font-weight: 700;
+  vertical-align: 0.9em;
+  letter-spacing: 0;
+}
+
+.lede {
+  max-width: 46ch;
+  font-size: 17px;
+  line-height: 1.6;
+  color: var(--slate);
+}
+
+.hero-actions {
+  margin-top: 22px;
+  display: flex;
+  flex-wrap: wrap;
+  gap: 10px;
+}
+
+/* Cover-flow. Tapes are placed by variant.mjs; without JS they sit stacked at the centre. */
+.flow {
+  position: relative;
+  perspective: 1300px;
+  perspective-origin: 50% 40%;
+  display: grid;
+  place-items: center;
+  min-height: 0;
+  touch-action: pan-y;
+  cursor: grab;
+  user-select: none;
+}
+.flow.dragging { cursor: grabbing; }
+
+.flow-stage {
+  --cw: clamp(150px, 15vw, 210px);
+  position: relative;
+  width: var(--cw);
+  height: calc(var(--cw) * 1.48);
+  transform-style: preserve-3d;
+}
+
+.tape {
+  --on: #fff;
+  position: absolute;
+  inset: 0;
+  display: grid;
+  grid-template-rows: auto 1fr auto;
+  padding: 10px;
+  border-radius: 3px;
+  background: var(--tone);
+  color: var(--on);
+  box-shadow: inset 0 0 0 1px rgba(0, 0, 0, 0.12), 0 18px 30px -12px rgba(17, 26, 54, 0.45);
+  transition: transform 0.75s var(--ease-out), filter 0.5s var(--ease-out), opacity 0.4s;
+  backface-visibility: hidden;
+  -webkit-box-reflect: below 6px linear-gradient(transparent 70%, rgba(255, 255, 255, 0.22));
+  cursor: pointer;
+}
+
+/* A spine strip on the leading edge, so tapes seen side-on read as shelved spines. */
+.tape::before {
+  content: "";
+  position: absolute;
+  inset: 0 auto 0 0;
+  width: 14px;
+  border-radius: 3px 0 0 3px;
+  background: linear-gradient(to right, rgba(0, 0, 0, 0.28), rgba(0, 0, 0, 0.06));
+}
+
+/* Gloss, darker on side tapes. */
+.tape::after {
+  content: "";
+  position: absolute;
+  inset: 0;
+  border-radius: 3px;
+  background: linear-gradient(115deg, rgba(255, 255, 255, 0.22), transparent 38%, rgba(0, 0, 0, 0.18));
+  pointer-events: none;
+}
+
+.tape:not(.is-active) { filter: brightness(0.86) saturate(0.85); }
+.tape.is-far { opacity: 0; pointer-events: none; }
+.flow:not(.ready) .tape:not(:first-child) { opacity: 0; }
+
+.tape-kind {
+  justify-self: end;
+  padding: 2px 6px;
+  border: 1px solid currentColor;
+  font-family: var(--mono);
+  font-size: 10.5px;
+  font-weight: 700;
+  letter-spacing: 0.08em;
+}
+
+.tape-art {
+  margin: 10px 2px 10px 12px;
+  border-radius: 2px;
+  opacity: 0.9;
+}
+
+.tape-label {
+  position: relative;
+  margin-left: 8px;
+  padding: 8px 9px 22px;
+  background: #fbfaf6;
+  color: var(--ink);
+  font-family: var(--display);
+  font-size: calc(var(--cw) * 0.085);
+  font-weight: 700;
+  line-height: 1.12;
+  box-shadow: 0 1px 0 rgba(0, 0, 0, 0.12);
+}
+
+.tape-no {
+  position: absolute;
+  right: 18px;
+  bottom: 14px;
+  font-family: var(--mono);
+  font-size: 10px;
+  color: var(--faint);
+}
+
+/* Sleeve colours: --tone fills the sleeve; --deep is the readable text tone on grey. */
+.c-coral { --tone: #f0643f; --deep: #b8401d; }
+.c-night { --tone: #101833; --deep: #101833; }
+.c-marker { --tone: #ffd84d; --deep: #7d5f00; --on: #111a36; }
+.c-violet { --tone: #7b5cff; --deep: #5537d6; }
+.c-teal { --tone: #0f9f94; --deep: #08756d; }
+.c-blue { --tone: #2f5bea; --deep: #2347c4; }
+.c-paper { --tone: #efe9db; --deep: #5f5338; --on: #111a36; }
+.c-green { --tone: #1f9e57; --deep: #146f3c; }
+.c-amber { --tone: #e29a00; --deep: #8e5f00; --on: #111a36; }
+.c-ink { --tone: #2a3352; --deep: #111a36; }
+
+/* Sleeve artwork, drawn with gradients only. */
+.art-bars .tape-art { background: linear-gradient(to top, currentColor 0 100%) 10% 100% / 14% 40% no-repeat, linear-gradient(currentColor 0 0) 34% 100% / 14% 75% no-repeat, linear-gradient(currentColor 0 0) 58% 100% / 14% 55% no-repeat, linear-gradient(currentColor 0 0) 82% 100% / 14% 30% no-repeat; opacity: 0.55; }
+.art-lines .tape-art { background: repeating-linear-gradient(to bottom, currentColor 0 2px, transparent 2px 11px); opacity: 0.35; }
+.art-dots .tape-art { background: radial-gradient(circle, currentColor 2.2px, transparent 2.6px) 0 0 / 14px 14px; opacity: 0.4; }
+.art-rings .tape-art { background: repeating-radial-gradient(circle at 30% 60%, currentColor 0 2px, transparent 2px 12px); opacity: 0.35; }
+.art-wave .tape-art { background: radial-gradient(circle at 50% 0, transparent 9px, currentColor 9.5px 11px, transparent 11.5px) 0 0 / 26px 18px; opacity: 0.45; }
+.art-grid .tape-art { background: linear-gradient(currentColor 1px, transparent 1px) 0 0 / 16px 16px, linear-gradient(90deg, currentColor 1px, transparent 1px) 0 0 / 16px 16px; opacity: 0.3; }
+.art-quote .tape-art { background: radial-gradient(circle at 28% 40%, currentColor 0 14%, transparent 15%), radial-gradient(circle at 62% 40%, currentColor 0 14%, transparent 15%); opacity: 0.25; }
+
+/* Title of the centred document, set below the arc. */
+.now-playing {
+  margin-top: 26px;
+  text-align: center;
+  padding: 0 16px;
+}
+
+.now-meta {
+  display: flex;
+  justify-content: center;
+  gap: 18px;
+  font-family: var(--mono);
+  font-size: 12px;
+  letter-spacing: 0.12em;
+  color: var(--slate);
+}
+
+.now-title {
+  --tone: #b8401d;
+  margin-top: 6px;
+  font-family: var(--display);
+  font-size: clamp(30px, 4.4vw, 64px);
+  font-weight: 800;
+  font-style: italic;
+  line-height: 1;
+  letter-spacing: -0.01em;
+  text-transform: uppercase;
+  color: var(--tone);
+  /* A slight colour split, like a worn tape. */
+  text-shadow: -2px 0 rgba(240, 100, 63, 0.28), 2px 0 rgba(47, 91, 234, 0.28);
+  transition: color 0.4s var(--ease-out);
+}
+
+/* Timeline scrubber: minor and major ticks, a fill up to the playhead. */
+.scrubber {
+  width: min(880px, calc(100% - 48px));
+  margin: 26px auto 0;
+  display: grid;
+  grid-template-columns: auto minmax(0, 1fr) auto;
+  align-items: center;
+  gap: 18px;
+  font-family: var(--mono);
+  font-size: 11.5px;
+  letter-spacing: 0.08em;
+  color: var(--slate);
+  text-transform: uppercase;
+}
+
+.scrub-track {
+  position: relative;
+  height: 36px;
+}
+
+.scrub-ticks {
+  position: absolute;
+  left: 7px;
+  right: 7px;
+  top: 8px;
+  height: 20px;
+  border-right: 1px solid var(--ink);
+  background:
+    repeating-linear-gradient(to right, var(--ink) 0 1px, transparent 1px calc(100% / 9)) 0 0 / 100% 100% no-repeat,
+    repeating-linear-gradient(to right, #8c909c 0 1px, transparent 1px calc(100% / 45)) 0 6px / 100% 8px no-repeat,
+    linear-gradient(var(--rule), var(--rule)) 0 50% / 100% 1px no-repeat;
+}
+
+.scrub-track input {
+  position: absolute;
+  inset: 0;
+  width: 100%;
+  height: 100%;
+  margin: 0;
+  background: transparent;
+  -webkit-appearance: none;
+  appearance: none;
+  cursor: pointer;
+}
+
+.scrub-track input::-webkit-slider-runnable-track {
+  height: 36px;
+  background: linear-gradient(var(--coral), var(--coral)) 7px 50% / calc((100% - 14px) * var(--fill, 0%) / 100%) 2px no-repeat;
+}
+
+.scrub-track input::-moz-range-track { height: 36px; background: transparent; }
+.scrub-track input::-moz-range-progress { height: 2px; background: var(--coral); }
+
+.scrub-track input::-webkit-slider-thumb {
+  -webkit-appearance: none;
+  width: 14px;
+  height: 36px;
+  border: 0;
+  background: linear-gradient(var(--coral), var(--coral)) 50% 0 / 2px 100% no-repeat, linear-gradient(var(--coral), var(--coral)) 50% 0 / 14px 8px no-repeat;
+}
+
+.scrub-track input::-moz-range-thumb {
+  width: 14px;
+  height: 36px;
+  border: 0;
+  border-radius: 0;
+  background: linear-gradient(var(--coral), var(--coral)) 50% 0 / 2px 100% no-repeat, linear-gradient(var(--coral), var(--coral)) 50% 0 / 14px 8px no-repeat;
+}
+
+.scrub-track input:focus-visible { outline-offset: 2px; }
+
+/* ---------- Story (shared canvas module) ---------- */
+
+.hero {
+  height: 1000vh;
+  position: relative;
+  background: var(--surface);
+  border-top: 1px solid var(--rule);
+}
+
+.hero-pin {
+  position: sticky;
+  top: 60px;
+  height: calc(100vh - 60px);
+  width: min(1480px, calc(100% - 48px));
+  margin: 0 auto;
+  display: grid;
+  grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+  gap: 40px;
+  align-items: center;
+  overflow: hidden;
+}
+
+.hero-art {
+  position: relative;
+  height: min(860px, calc(100vh - 100px));
+  min-width: 0;
+  background: var(--surface);
+}
+
+#hero-canvas { display: block; width: 100%; height: 100%; }
+
+.story {
+  grid-area: 1 / 1;
+  display: flex;
+  flex-direction: column;
+  gap: 34px;
+  align-self: center;
+}
+
+.steps {
+  display: flex;
+  flex-wrap: wrap;
+  gap: 14px 22px;
+}
+
+.phase p {
+  margin-bottom: 8px;
+  font-family: var(--mono);
+  font-size: 11.5px;
+  font-weight: 600;
+  letter-spacing: 0.08em;
+  text-transform: uppercase;
+  color: var(--slate);
+}
+
+.phase > div { display: flex; gap: 4px; }
+
+.steps button {
+  width: 34px;
+  height: 34px;
+  padding: 0;
+  border: 1px solid var(--rule);
+  border-radius: 2px;
+  background: var(--white);
+  color: var(--faint);
+  font-family: var(--mono);
+  font-size: 12.5px;
+  font-weight: 700;
+  font-variant-numeric: tabular-nums;
+  transition: background-color 0.3s var(--ease-out), border-color 0.3s var(--ease-out), color 0.3s var(--ease-out), transform 0.3s var(--ease-out);
+}
+
+.steps button:hover { border-color: var(--ink); color: var(--ink); }
+.steps button.done { border-color: var(--ink); background: #cfd2d9; color: var(--ink); }
+.steps button[aria-current="step"] { border-color: var(--coral); background: var(--coral); color: #fff; transform: translateY(-3px); }
+
+.captions { display: grid; }
+
+.captions article {
+  grid-area: 1 / 1;
+  opacity: 0;
+  transform: translateY(10px);
+  visibility: hidden;
+  transition: opacity 0.35s var(--ease-out), transform 0.45s var(--ease-out), visibility 0s linear 0.35s;
+}
+
+.captions article.active {
+  opacity: 1;
+  transform: none;
+  visibility: visible;
+  transition: opacity 0.45s var(--ease-out) 0.08s, transform 0.55s var(--ease-out) 0.08s, visibility 0s;
+}
+
+.captions h2 {
+  display: flex;
+  align-items: baseline;
+  gap: 14px;
+  font-family: var(--display);
+  font-size: clamp(34px, 3.4vw, 52px);
+  font-weight: 800;
+  letter-spacing: -0.01em;
+  text-transform: uppercase;
+}
+
+.caption-n {
+  font-family: var(--mono);
+  font-size: 0.42em;
+  font-weight: 700;
+  color: #b8401d;
+  font-variant-numeric: tabular-nums;
+}
+
+.captions p {
+  margin-top: 16px;
+  max-width: 34ch;
+  font-size: clamp(17px, 1.3vw, 20px);
+  line-height: 1.55;
+  color: var(--slate);
+}
+
+.story-tip {
+  position: absolute;
+  z-index: 2;
+  max-width: 300px;
+  padding: 9px 12px;
+  border: 1px solid var(--rule);
+  border-radius: 3px;
+  background: var(--white);
+  box-shadow: 0 8px 24px rgba(17, 26, 54, 0.12);
+  font-size: 13.5px;
+  line-height: 1.45;
+  pointer-events: none;
+}
+
+.scroll-hint {
+  position: absolute;
+  left: 0;
+  right: 0;
+  bottom: 4px;
+  text-align: center;
+  font-family: var(--mono);
+  font-size: 12px;
+  color: var(--faint);
+  transition: opacity 0.4s var(--ease-out);
+}
+
+.hero-pin:not([data-stage="0"]) .scroll-hint { opacity: 0; }
+
+/* Presentation: the story fills the screen and the keyboard drives it. */
+.present-bar { display: none; }
+
+body.presenting { overflow: hidden; }
+body.presenting .site-header, body.presenting .scroll-hint { display: none; }
+
+body.presenting .hero-pin {
+  position: fixed;
+  inset: 0;
+  z-index: 50;
+  width: 100vw;
+  height: 100vh;
+  padding: 4vh 3vw;
+  gap: 3vw;
+  grid-template-columns: minmax(340px, 26fr) 74fr;
+  background: var(--surface);
+}
+
+body.presenting .hero-art { height: calc(100vh - 8vh); }
+body.presenting .captions h2 { font-size: clamp(38px, 3.8vw, 68px); }
+body.presenting .captions p { font-size: clamp(20px, 1.7vw, 30px); max-width: 30ch; }
+body.presenting .steps button { width: 40px; height: 40px; font-size: 14px; }
+
+body.presenting .present-bar {
+  position: absolute;
+  left: 3vw;
+  bottom: 4vh;
+  display: flex;
+  align-items: center;
+  gap: 8px;
+  color: var(--slate);
+  font-family: var(--mono);
+  font-size: 13px;
+}
+
+.present-bar button {
+  display: grid;
+  place-items: center;
+  width: 40px;
+  height: 40px;
+  padding: 0;
+  border: 1px solid var(--rule);
+  border-radius: 2px;
+  background: var(--white);
+  color: var(--ink);
+}
+
+.present-bar button:hover { border-color: var(--ink); }
+.present-bar svg { width: 18px; height: 18px; stroke-width: 2; }
+.present-bar span { margin-left: 8px; font-variant-numeric: tabular-nums; }
+
+/* ---------- Sections ---------- */
+
+.container { width: var(--page); margin: 0 auto; }
+
+.section {
+  position: relative;
+  padding: 104px 0;
+  border-top: 1px solid var(--rule);
+}
+
+.section h2 {
+  font-family: var(--display);
+  font-size: clamp(34px, 3.6vw, 52px);
+  font-weight: 800;
+  letter-spacing: -0.01em;
+  text-transform: uppercase;
+}
+
+.split {
+  display: grid;
+  grid-template-columns: minmax(0, 4fr) minmax(0, 7fr);
+  gap: 64px;
+  align-items: start;
+}
+
+.split-intro p { margin-top: 18px; color: var(--slate); max-width: 40ch; }
+
+.signal-key {
+  margin-top: 28px;
+  display: flex;
+  flex-wrap: wrap;
+  gap: 8px 20px;
+  font-size: 14px;
+}
+
+.signal-key span, .modes dt { display: inline-flex; align-items: center; gap: 8px; }
+
+.sig { width: 10px; height: 10px; border-radius: 50%; flex: none; }
+.sig-meaning { background: var(--blue); }
+.sig-keywords { background: #e29a00; }
+.sig-graph { background: #1f9e57; }
+.sig-none { border: 1.5px solid #6b7286; }
+
+/* Modes as a catalogue: numbered index cards on the grey shelf. */
+.modes {
+  margin: 0;
+  display: grid;
+  grid-template-columns: repeat(2, minmax(0, 1fr));
+  gap: 14px;
+}
+
+.modes > div {
+  position: relative;
+  padding: 18px 20px 20px;
+  background: rgba(255, 255, 255, 0.6);
+  border: 1px solid var(--rule-soft);
+  border-top: 3px solid var(--ink);
+  border-radius: 2px;
+  transition: transform 0.25s var(--ease-out), box-shadow 0.25s var(--ease-out);
+}
+
+.modes > div:hover { transform: translateY(-2px); box-shadow: 0 12px 24px -16px rgba(17, 26, 54, 0.5); }
+
+.modes dt { font-weight: 700; font-size: 17px; }
+.mode-no { font-family: var(--mono); font-size: 12px; color: var(--faint); margin-right: 4px; }
+.modes .sigs { display: inline-flex; gap: 4px; }
+.modes dd { margin: 8px 0 0; color: var(--slate); font-size: 15px; }
+
+.end-cta {
+  overflow: hidden;
+  text-align: center;
+  padding: 140px 0;
+  isolation: isolate;
+}
+
+.glyphs-small { font-family: var(--mono); font-size: clamp(200px, 30vw, 420px); }
+
+.end-cta .button { margin-top: 30px; min-height: 48px; padding: 0 26px; }
+
+/* ---------- Narrow screens ---------- */
+
+@media (max-width: 900px) {
+  .archive-head { grid-template-columns: 1fr; gap: 18px; }
+
+  .hero-pin {
+    grid-template-columns: 1fr;
+    grid-template-rows: auto minmax(0, 1fr);
+    gap: 8px;
+    align-items: start;
+  }
+
+  .hero-art { height: 100%; }
+  .story { gap: 14px; padding-top: 14px; }
+  .steps { gap: 8px 14px; }
+  .phase p { margin-bottom: 4px; font-size: 10.5px; }
+  .phase > div { gap: 3px; }
+  .steps button { width: 26px; height: 26px; font-size: 11px; }
+  .captions h2 { font-size: 26px; }
+  .captions p { margin-top: 6px; max-width: none; font-size: 15.5px; }
+  .hero-actions [data-present] { display: none; }
+
+  .split { grid-template-columns: 1fr; gap: 32px; }
+}
+
+@media (max-width: 600px) {
+  :root { --page: calc(100% - 32px); }
+
+  .nav { gap: 10px; }
+  .nav > a:not(.button) { display: none; }
+
+  .archive { min-height: 0; grid-template-rows: auto 290px auto auto; padding-top: 24px; }
+  .archive h1 { font-size: 32px; }
+  .lede { font-size: 15.5px; }
+  .hero-actions { margin-top: 16px; }
+  .hero-actions .button { min-height: 42px; padding: 0 16px; }
+  .flow-stage { --cw: 132px; }
+  .now-playing { margin-top: 12px; }
+  .now-title { font-size: 30px; }
+  .scrubber { width: calc(100% - 32px); gap: 10px; margin-top: 16px; }
+  .scrubber { grid-template-columns: minmax(0, 1fr) auto; }
+  .scrubber .scrub-end:first-child { display: none; }
+
+  .section { padding: 72px 0; }
+  .modes { grid-template-columns: 1fr; }
+  .site-footer .bar { flex-direction: column; align-items: flex-start; gap: 4px; }
+}
+
+@media (max-width: 380px) {
+  .button-small { padding: 0 10px; font-size: 13px; }
+}
+
+/* ---------- Reduced motion ---------- */
+
+@media (prefers-reduced-motion: reduce) {
+  html { scroll-behavior: auto; }
+
+  *, *::before, *::after {
+    animation-duration: 0.01ms !important;
+    transition-duration: 0.01ms !important;
+  }
+
+  /* No animation, so no scroll track: the rail picks a stage and the canvas shows its final frame. */
+  .hero { height: auto; }
+
+  .hero-pin.reduced {
+    position: static;
+    height: auto;
+    min-height: 760px;
+    grid-template-columns: minmax(300px, 3fr) minmax(0, 7fr);
+    grid-template-rows: auto auto;
+    padding: 48px 0;
+  }
+
+  .hero-pin.reduced .story { grid-area: auto; grid-column: 1; }
+  .hero-pin.reduced .hero-art { grid-column: 2; grid-row: 1 / span 2; }
+  .scroll-hint { display: none; }
+}
+
+@media (prefers-reduced-motion: reduce) and (max-width: 900px) {
+  .hero-pin.reduced { grid-template-columns: 1fr; grid-template-rows: auto auto 420px; min-height: 0; }
+  .hero-pin.reduced .hero-art { grid-column: 1; grid-row: auto; height: 420px; }
+}
diff --git a/RAG/CODE/frontend/variants/claude-vhs-archive/variant.mjs b/RAG/CODE/frontend/variants/claude-vhs-archive/variant.mjs
new file mode 100644
index 0000000..32b8790
--- /dev/null
+++ b/RAG/CODE/frontend/variants/claude-vhs-archive/variant.mjs
@@ -0,0 +1,100 @@
+// VHS archive landing: a cover-flow of example documents driven by a timeline scrubber, then the scroll story.
+import { initStory } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: {
+    'vhs.skip': 'Skip to content',
+    'vhs.example': 'Example archive',
+    'vhs.scrub': 'Browse the example documents',
+  },
+  fr: {
+    'vhs.skip': 'Aller au contenu',
+    'vhs.example': 'Archive d’exemple',
+    'vhs.scrub': 'Parcourir les documents d’exemple',
+  },
+});
+
+const pad = n => String(n).padStart(2, '0');
+
+/** Position of a tape `offset` places from the centre: [x px, z px, rotateY deg]. */
+function placement(offset, width) {
+  if (offset === 0) return [0, 80, 0];
+  const side = Math.sign(offset);
+  const steps = Math.abs(offset);
+  // First neighbour clears the centre cover; the rest stack as spines that recede along an arc.
+  const x = side * (width * 0.78 + (steps - 1) * width * 0.34);
+  const z = -60 - steps * steps * 14;
+  return [x, z, -side * 62];
+}
+
+function initFlow(root, scrub) {
+  if (!root || !scrub) return;
+  const tapes = [...root.querySelectorAll('.tape')];
+  const kind = document.querySelector('[data-now-kind]');
+  const no = document.querySelector('[data-now-no]');
+  const count = document.querySelector('[data-now-count]');
+  const title = document.querySelector('[data-now-title]');
+  const total = tapes.length;
+  let active = Number(scrub.value) || 0;
+
+  const render = () => {
+    const width = tapes[0].offsetWidth || 180;
+    tapes.forEach((tape, i) => {
+      const offset = i - active;
+      const [x, z, r] = placement(offset, width);
+      tape.style.transform = `translate3d(${x.toFixed(1)}px, 0, ${z}px) rotateY(${r}deg)`;
+      tape.style.zIndex = String(total - Math.abs(offset));
+      tape.classList.toggle('is-active', offset === 0);
+      tape.classList.toggle('is-far', Math.abs(offset) > 5);
+    });
+    const tape = tapes[active];
+    const label = tape.querySelector('.tape-label').textContent;
+    kind.textContent = tape.dataset.kind;
+    no.textContent = count.textContent = `${pad(active + 1)} / ${pad(total)}`;
+    title.textContent = label;
+    title.style.setProperty('--tone', getComputedStyle(tape).getPropertyValue('--deep'));
+    scrub.setAttribute('aria-valuetext', `${label} (${tape.dataset.kind}), ${active + 1} / ${total}`);
+    scrub.style.setProperty('--fill', `${(active / (total - 1)) * 100}%`);
+  };
+  const go = index => {
+    active = Math.max(0, Math.min(total - 1, index));
+    scrub.value = String(active);
+    render();
+  };
+
+  scrub.addEventListener('input', () => go(Number(scrub.value)));
+  tapes.forEach((tape, i) => tape.addEventListener('click', () => go(i)));
+
+  // Drag across the arc to scrub, one tape per ~70 px.
+  let dragX = null;
+  let dragFrom = 0;
+  root.addEventListener('pointerdown', event => { dragX = event.clientX; dragFrom = active; });
+  window.addEventListener('pointermove', event => {
+    if (dragX === null) return;
+    const moved = Math.round((dragX - event.clientX) / 70);
+    if (moved) { root.classList.add('dragging'); go(dragFrom + moved); }
+  });
+  window.addEventListener('pointerup', () => {
+    dragX = null;
+    // Let the click that ends a drag be ignored, then accept clicks again.
+    setTimeout(() => root.classList.remove('dragging'), 0);
+  });
+  root.addEventListener('click', event => { if (root.classList.contains('dragging')) event.stopPropagation(); }, true);
+
+  new ResizeObserver(render).observe(root);
+  document.addEventListener('langchange', render);
+  render();
+  root.classList.add('ready');
+}
+
+if (globalThis.document) {
+  document.documentElement.lang = getLang();
+  applyI18n();
+  document.title = 'RAGIFY';
+  mountLangSwitch(document.querySelector('[data-lang-switch]'));
+  document.querySelectorAll('[data-logo]').forEach(mountLogo);
+  initFlow(document.querySelector('[data-flow]'), document.querySelector('[data-scrub]'));
+  initStory(document.getElementById('hero-canvas'));
+}
diff --git a/RAG/CODE/frontend/variants/codex-book-library/NOTES.md b/RAG/CODE/frontend/variants/codex-book-library/NOTES.md
new file mode 100644
index 0000000..583f1ec
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-book-library/NOTES.md
@@ -0,0 +1,7 @@
+# Book library variant
+
+The reference's centered editorial headline, search field, format row, and angled colorful covers became a sample shelf of PDF, DOCX, MD, and TXT documents. Graphic patterns are CSS only. The small book mark sits in the headline; the citation stamp in the closing section ties the library style to source checking.
+
+The search and format chips filter the sample covers shown on this page. Questions and real document search happen in the linked workspace. The ten-step canvas story, bilingual text, and presentation mode use the existing shared modules.
+
+Unfinished: none known.
diff --git a/RAG/CODE/frontend/variants/codex-book-library/index.html b/RAG/CODE/frontend/variants/codex-book-library/index.html
new file mode 100644
index 0000000..a66e8b2
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-book-library/index.html
@@ -0,0 +1,107 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#fffdf7">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY — Your documents, in conversation</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span><span class="brand-period">.</span></a>
+    <nav aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+      <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+      <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+      <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div>
+      <a class="nav-cta" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+    </nav>
+  </header>
+  <main>
+    <section class="shelf" id="top" aria-labelledby="hero-title">
+      <div class="shelf-grain" aria-hidden="true"></div>
+      <div class="books" aria-hidden="true">
+        <div class="book book-1 coral" data-format="pdf" aria-hidden="true"><span class="book-top"><b>PDF</b><small>01</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.1">Q3 operations report</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-2 blue" data-format="docx" aria-hidden="true"><span class="book-top"><b>DOCX</b><small>02</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.2">Supplier contract</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-3 yellow" data-format="md" aria-hidden="true"><span class="book-top"><b>MD</b><small>03</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.3">Team handbook</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-4 violet" data-format="pdf" aria-hidden="true"><span class="book-top"><b>PDF</b><small>04</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.4">Board minutes, March</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-5 teal" data-format="txt" aria-hidden="true"><span class="book-top"><b>TXT</b><small>05</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.5">Field notes</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-6 orange" data-format="pdf" aria-hidden="true"><span class="book-top"><b>PDF</b><small>06</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.6">Research paper</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-7 pink" data-format="docx" aria-hidden="true"><span class="book-top"><b>DOCX</b><small>07</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.7">Product spec v4</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+        <div class="book book-8 green" data-format="md" aria-hidden="true"><span class="book-top"><b>MD</b><small>08</small></span><span class="book-pattern"></span><span class="book-title" data-i18n="cover.8">Safety briefing</span><span class="book-foot">RAGIFY / DOCUMENTS</span></div>
+      </div>
+      <div class="shelf-copy">
+        <div class="edition"><span class="edition-line"></span><span data-i18n="library.edition">A different way to read your library</span><span class="edition-line"></span></div>
+        <h1 id="hero-title"><span data-i18n="hero.title">Ask your documents. Check every answer against its source.</span><span class="heading-book" aria-hidden="true"><i></i><i></i><i></i></span></h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="search-block">
+          <label for="library-search" data-i18n="library.searchLabel">Find a document in this sample shelf</label>
+          <div class="search-field"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.8" cy="10.8" r="6.4"/><path d="m15.6 15.6 5 5"/></svg><input id="library-search" type="search" autocomplete="off" placeholder="Search the sample covers" data-i18n-attr="placeholder:library.searchPlaceholder"><a href="/#workspace" data-i18n="hero.open">Open workspace</a></div>
+          <div class="category-row" role="group" aria-label="Filter sample covers by format" data-i18n-attr="aria-label:library.categoryLabel"><button type="button" data-filter="all" aria-pressed="true" data-i18n="library.all">All</button><button type="button" data-filter="pdf">PDF</button><button type="button" data-filter="docx">DOCX</button><button type="button" data-filter="md">MD</button><button type="button" data-filter="txt">TXT</button></div>
+          <p class="filter-status" aria-live="polite" data-filter-status></p>
+        </div>
+        <div class="hero-links"><a href="#how" data-story-start data-i18n="hero.how">See how it works</a><span aria-hidden="true">/</span><button type="button" data-present data-i18n="hero.present">Present</button></div>
+      </div>
+      <div class="shelf-index" aria-hidden="true">RAGIFY — VOL. 01 / DOCUMENT INTELLIGENCE</div>
+    </section>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+
+    <section id="modes" class="section section-tinted">
+      <div class="container split">
+        <div class="split-intro">
+          <h2 data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+
+    <section class="end-cta" aria-labelledby="cta-title"><div class="cta-stamp" aria-hidden="true">[1]</div><p data-i18n="library.closingEyebrow">The next chapter starts here</p><h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2><a href="/#workspace" data-i18n="hero.open">Open workspace</a></section>
+  </main>
+  <footer class="site-footer"><span class="footer-brand">RAGIFY<span>.</span></span><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span><a href="#top" data-i18n="library.top">Back to top ↑</a></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-book-library/style.css b/RAG/CODE/frontend/variants/codex-book-library/style.css
new file mode 100644
index 0000000..c2c007e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-book-library/style.css
@@ -0,0 +1,12 @@
+:root{--ink:#152040;--muted:#526077;--paper:#fffdf7;--story:#f5f7fb;--rule:#dce2ec;--blue:#2f5bea;--marker:#ffd84d;--surface:#fff;--ease-out:cubic-bezier(.16,1,.3,1);font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--ink);background:var(--paper);font-synthesis:none;-webkit-font-smoothing:antialiased;scroll-behavior:smooth}
+*{box-sizing:border-box}body{margin:0;min-width:320px}button,input{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}h1,h2,p{margin:0}button,a,input{ -webkit-tap-highlight-color:transparent} :focus-visible{outline:3px solid #2f5bea;outline-offset:4px}svg{display:block}
+.site-header{height:76px;padding:0 clamp(20px,4vw,72px);display:flex;align-items:center;justify-content:space-between;background:var(--paper);border-bottom:1px solid #e9e4dc;position:relative;z-index:5}.brand{display:inline-flex;align-items:center;gap:8px;font-weight:900;font-size:19px;letter-spacing:-.065em}.brand-mark{width:27px;height:27px;overflow:visible}.brand-mark path{fill:none;stroke:var(--ink);stroke-width:1.5}.brand-mark circle{fill:#f0643f}.brand-period,.footer-brand span{color:#f0643f;margin-left:-8px}.site-header nav{display:flex;align-items:center;gap:clamp(13px,2.4vw,38px);font-size:13px;font-weight:700}.site-header nav>a:not(.nav-cta):hover,.hero-links a:hover,.hero-links button:hover{color:var(--blue)}.nav-cta{padding:10px 18px;background:var(--ink);color:#fff;border-radius:2px}.nav-cta:hover{background:var(--blue)}.lang-switch{display:flex;border:1px solid #bec4d0;padding:2px;border-radius:3px}.lang-switch button{border:0;background:transparent;padding:4px 7px;font-size:11px;font-weight:800;color:#485671}.lang-switch button[aria-pressed=true]{background:var(--ink);color:#fff}
+.shelf{position:relative;min-height:clamp(690px,calc(100svh - 76px),900px);display:grid;place-items:center;overflow:hidden;isolation:isolate;background:#fffdf7}.shelf-grain{position:absolute;inset:0;pointer-events:none;opacity:.4;background-image:radial-gradient(#c9c2b3 0.55px,transparent .55px);background-size:7px 7px;mask-image:linear-gradient(90deg,#000,transparent 30%,transparent 70%,#000)}.shelf:before,.shelf:after{content:"";position:absolute;top:28px;bottom:28px;border-left:1px solid #e5dfd3;z-index:-1}.shelf:before{left:3.5%}.shelf:after{right:3.5%}.shelf-copy{position:relative;z-index:2;text-align:center;width:min(970px,calc(100% - 36px));padding:60px 30px 92px;border-radius:50%;background:radial-gradient(ellipse at center,#fffdf7 58%,#fffdf7e6 75%,transparent 100%)}.edition{display:flex;align-items:center;justify-content:center;gap:14px;font-size:11px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:#a7432d}.edition-line{display:block;width:20px;border-top:1px solid currentColor}.shelf h1{max-width:950px;margin:22px auto 0;font-family:Georgia,"Iowan Old Style",serif;font-weight:700;font-size:clamp(42px,4.2vw,64px);line-height:1.05;letter-spacing:-.065em;text-wrap:balance}.heading-book{display:inline-flex;vertical-align:baseline;margin-left:.15em;transform:rotate(-9deg) translateY(.08em);width:.8em;height:.6em;border:2px solid var(--ink);border-radius:2px;background:#ffd84d;box-shadow:5px 5px 0 #f0643f}.heading-book i{display:block;width:3px;height:100%;border-right:1px solid var(--ink)}.heading-book i:first-child{width:20%;border-right:2px solid var(--ink)}.lede{max-width:590px;margin:26px auto 0;font-size:clamp(16px,1.3vw,18px);line-height:1.65;color:#394861}.search-block{width:min(560px,100%);margin:34px auto 0;text-align:left}.search-block label{font-size:11px;font-weight:850;text-transform:uppercase;letter-spacing:.13em;color:#35425b}.search-field{display:flex;align-items:center;height:58px;margin-top:10px;padding:6px 6px 6px 16px;border:1.5px solid var(--ink);background:#fff;box-shadow:5px 5px 0 #111a36}.search-field svg{width:21px;height:21px;fill:none;stroke:var(--ink);stroke-width:1.8;flex:none}.search-field input{min-width:0;flex:1;border:0;outline:0;padding:0 12px;font-size:15px}.search-field:focus-within{outline:3px solid var(--blue);outline-offset:2px}.search-field a{padding:11px 14px;white-space:nowrap;background:#ffd84d;font-size:12px;font-weight:850;text-align:center}.search-field a:hover{background:#f5cb27}.category-row{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:7px;margin-top:20px}.category-row button{border:1px solid #c4c1b7;background:#fffdf7;padding:5px 12px;border-radius:100px;font-size:11px;font-weight:800;letter-spacing:.08em}.category-row button[aria-pressed=true]{border-color:var(--ink);background:var(--ink);color:#fff}.category-row button:hover{border-color:var(--blue)}.filter-status{height:18px;margin-top:7px;text-align:center;font-size:11px;color:var(--muted)}.hero-links{display:flex;justify-content:center;align-items:center;gap:20px;margin-top:12px;font-size:13px;font-weight:800}.hero-links button{border:0;background:none;padding:4px}.hero-links span{color:#8c92a0}.shelf-index{position:absolute;bottom:25px;font-size:10px;letter-spacing:.16em;font-weight:800;color:#576075}
+.books{position:absolute;inset:0;z-index:1;pointer-events:none}.book{position:absolute;width:clamp(120px,12vw,185px);aspect-ratio:.73;padding:13px 13px 12px;display:flex;flex-direction:column;overflow:hidden;color:#14203b;box-shadow:7px 9px 0 #111a3622,13px 16px 22px #111a361c;transform:rotate(var(--rotate));transition:opacity .25s,transform .25s}.book:before{content:"";position:absolute;left:5px;top:0;bottom:0;width:2px;background:#111a3640}.book-top{display:flex;justify-content:space-between;font-size:11px;letter-spacing:.13em;z-index:1}.book-top small{font-size:10px}.book-pattern{position:absolute;inset:22% -14% 28%;opacity:.9}.book-title{position:relative;z-index:1;margin-top:auto;font-family:Georgia,serif;font-size:clamp(16px,1.5vw,23px);font-weight:800;line-height:1.03;letter-spacing:-.045em;max-width:9ch}.book-foot{position:relative;z-index:1;margin-top:10px;font-size:6px;font-weight:900;letter-spacing:.13em}.book[hidden]{display:none}.book-1{left:-3%;top:7%;--rotate:-12deg}.book-2{left:13%;top:-17%;--rotate:7deg}.book-3{left:-5%;top:47%;--rotate:9deg}.book-4{left:13%;bottom:-20%;--rotate:-8deg}.book-5{right:10%;top:-17%;--rotate:-8deg}.book-6{right:-3%;top:13%;--rotate:13deg}.book-7{right:-6%;top:53%;--rotate:-11deg}.book-8{right:12%;bottom:-22%;--rotate:6deg}.coral{background:#fb7555}.coral .book-pattern{background:repeating-linear-gradient(28deg,transparent 0 15px,#e53e3c 15px 26px)}.blue{background:#365edf;color:#fff}.blue .book-pattern{background:radial-gradient(circle,#a9c0ff 18%,transparent 19%) 0 0/37px 37px}.yellow{background:#ffd84d}.yellow .book-pattern{border:19px solid #ee9338;border-radius:50%;transform:scale(1.3)}.violet{background:#9865db;color:#fff}.violet .book-pattern{background:repeating-radial-gradient(circle at 50% 50%,transparent 0 16px,#f4c1e3 17px 23px)}.teal{background:#3bbdb1}.teal .book-pattern{background:repeating-linear-gradient(-36deg,transparent 0 15px,#0b827d 16px 23px)}.orange{background:#ffac50}.orange .book-pattern{background:linear-gradient(45deg,transparent 45%,#ed663d 45% 55%,transparent 55%),linear-gradient(-45deg,transparent 45%,#ed663d 45% 55%,transparent 55%);background-size:55px 55px}.pink{background:#ffc6ca}.pink .book-pattern{background:repeating-linear-gradient(90deg,transparent 0 13px,#f57b97 13px 24px)}.green{background:#60bf76}.green .book-pattern{background:radial-gradient(ellipse at 40% 50%,transparent 28%,#197f5d 29% 37%,transparent 38%),radial-gradient(ellipse at 80% 70%,transparent 28%,#197f5d 29% 37%,transparent 38%)}
+/* The existing story module owns scrolling, stage changes and presentation controls. */
+.hero{height:1000vh;position:relative;background:var(--story)}.hero-pin{position:sticky;top:0;height:100vh;width:min(1500px,calc(100% - 64px));margin:0 auto;display:grid;grid-template-columns:minmax(280px,32%) minmax(0,1fr);gap:4vw;align-items:center;overflow:hidden}.story{grid-column:1;grid-row:1;display:flex;flex-direction:column;gap:34px;z-index:1}.steps{display:flex;flex-wrap:wrap;gap:20px}.phase p{font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:850;color:var(--muted);margin:0 0 10px}.phase>div{display:flex;gap:5px}.steps button{width:35px;height:35px;border:1px solid #9eacc0;border-radius:50%;background:#fff;color:#465475;font-size:12px;font-weight:800;transition:background-color .25s,color .25s,transform .25s}.steps button.done{background:#2f5bea;border-color:#2f5bea;color:#fff}.steps button[aria-current=step]{background:var(--ink);border-color:var(--ink);color:#fff;transform:scale(1.14)}.steps button:hover{border-color:var(--ink)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity .3s,transform .3s,visibility 0s .3s}.captions article.active{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}.captions h2{display:flex;align-items:baseline;gap:14px;font-family:Georgia,serif;font-size:clamp(36px,3vw,56px);letter-spacing:-.055em;line-height:1.04}.caption-n{font:800 .48em ui-sans-serif,system-ui;color:#2f5bea}.captions p{max-width:36ch;margin-top:20px;font-size:clamp(16px,1.35vw,20px);line-height:1.55;color:#394861}.hero-art{grid-column:2;grid-row:1;position:relative;height:min(800px,94vh);min-width:0;background:var(--story)}#hero-canvas{width:100%;height:100%;display:block}.scroll-hint{position:absolute;bottom:2%;left:0;right:0;text-align:center;font-size:12px;color:#526077;letter-spacing:.08em}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid var(--rule);background:#fff;box-shadow:0 8px 24px #111a3620;font-size:13px;line-height:1.45;color:var(--ink);pointer-events:none}.story-tip[hidden]{display:none}.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:var(--story)}body.presenting .hero-art{height:92vh}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:var(--muted);font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid var(--rule);border-radius:50%;background:#fff;color:var(--ink)}.present-bar button:hover{border-color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.section-tinted{padding:clamp(80px,10vw,150px) clamp(20px,5vw,80px);background:#fffdf7}.container{max-width:1260px;margin:auto}.split{display:grid;grid-template-columns:minmax(260px,.85fr) minmax(0,1.35fr);gap:clamp(48px,8vw,130px)}.split-intro{position:sticky;top:40px;align-self:start}.split-intro:before{content:"INDEX / 02";display:block;margin-bottom:26px;color:#a7432d;font-size:11px;font-weight:900;letter-spacing:.18em}.split-intro h2{max-width:9ch;font-family:Georgia,serif;font-size:clamp(52px,5vw,82px);line-height:.98;letter-spacing:-.06em}.split-intro>p{margin-top:24px;max-width:44ch;font-size:17px;line-height:1.65;color:#42516b}.signal-key{display:flex;flex-wrap:wrap;gap:8px!important;margin-top:32px!important}.signal-key>span{display:inline-flex;gap:6px;align-items:center;padding:6px 9px;border:1px solid #d6d2c9;border-radius:3px;font-size:11px;font-weight:700;color:var(--ink)}.sig{display:inline-block;width:8px;height:8px;border-radius:50%;background:#7b5cff}.sig-keywords{background:#f0643f}.sig-graph{background:#0f9f94}.sig-none{background:#9da5b5}.modes{margin:0;border-top:2px solid var(--ink)}.modes>div{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:27px 0;border-bottom:1px solid #d8d5cc}.modes dt{font-family:Georgia,serif;font-size:clamp(22px,2vw,30px);font-weight:800;letter-spacing:-.04em;line-height:1.1}.sigs{display:flex;gap:3px;margin-bottom:8px}.modes dd{margin:0;color:#42516b;font-size:14px;line-height:1.6}.end-cta{position:relative;overflow:hidden;text-align:center;padding:115px 20px;background:#ffd84d}.end-cta:before,.end-cta:after{content:"";position:absolute;width:300px;height:300px;border:35px solid #f0643f;border-radius:50%;opacity:.65}.end-cta:before{left:-170px;top:-190px}.end-cta:after{right:-150px;bottom:-190px}.cta-stamp{width:46px;height:46px;margin:0 auto 24px;border:2px solid var(--ink);display:grid;place-items:center;transform:rotate(-10deg);font-weight:900}.end-cta>p{font-size:11px;font-weight:900;letter-spacing:.17em;text-transform:uppercase}.end-cta h2{max-width:750px;margin:15px auto 32px;font-family:Georgia,serif;font-size:clamp(48px,5vw,78px);line-height:1.02;letter-spacing:-.06em}.end-cta>a{display:inline-block;padding:16px 25px;background:var(--ink);color:#fff;font-weight:800}.end-cta>a:hover{background:var(--blue)}.site-footer{display:flex;align-items:center;justify-content:space-between;gap:18px;min-height:110px;padding:25px clamp(20px,4vw,72px);background:var(--ink);color:#fff;font-size:12px}.footer-brand{font-size:19px;font-weight:900;letter-spacing:-.07em}.site-footer>a{text-decoration:underline;text-underline-offset:4px}
+@media(max-width:1050px){.book-2,.book-4,.book-5,.book-8{display:none}.book-1{left:-7%;top:5%}.book-3{left:-9%;top:58%}.book-6{right:-8%;top:7%}.book-7{right:-9%;top:60%}.shelf-copy{width:min(700px,calc(100% - 20px))}.hero-pin{gap:18px;width:calc(100% - 32px)}.steps{gap:12px}.phase>div{gap:3px}.steps button{width:31px;height:31px}}
+@media(max-width:700px){.site-header{height:65px;padding:0 16px}.site-header nav{gap:12px}.site-header nav>a:not(.nav-cta){display:none}.nav-cta{padding:8px 9px;font-size:11px}.brand{font-size:17px}.shelf{min-height:760px;align-items:center}.shelf-copy{padding:85px 6px 60px;background:radial-gradient(ellipse,#fffdf7 55%,#fffdf7ef 78%,transparent 100%)}.edition{font-size:9px;letter-spacing:.1em}.shelf h1{font-size:clamp(39px,10vw,58px);max-width:560px}.lede{font-size:15px;max-width:37ch}.search-block{margin-top:25px}.search-field{height:54px}.search-field input{font-size:13px}.search-field a{font-size:10px;padding:10px 8px}.book{width:120px}.book-1{left:-45px;top:-50px}.book-3{left:-67px;top:445px}.book-6{right:-44px;top:-50px}.book-7{right:-68px;top:445px}.shelf-index{font-size:8px;bottom:15px}.hero-pin{display:flex;flex-direction:column;justify-content:flex-start;gap:5px;overflow:hidden;padding-top:25px}.story{width:100%;gap:10px;flex:none}.steps{justify-content:space-between;gap:7px}.phase p{font-size:9px;margin-bottom:4px}.phase>div{gap:2px}.steps button{width:29px;height:29px}.captions h2{font-size:30px}.captions p{font-size:14px;line-height:1.4;margin-top:6px;max-width:100%}.hero-art{width:100%;height:min(52vh,390px);flex:1;min-height:280px}.scroll-hint{bottom:0;font-size:10px}.split{display:block}.split-intro{position:static}.split-intro h2{max-width:100%}.modes{margin-top:48px}.modes>div{grid-template-columns:1fr;gap:6px;padding:20px 0}.site-footer{flex-wrap:wrap;justify-content:center;text-align:center}.site-footer>span:nth-child(2){width:100%}body.presenting .hero-pin{display:flex;flex-direction:column;gap:10px;padding:18px 16px}body.presenting .story{gap:10px}body.presenting .captions h2{font-size:34px}body.presenting .captions p{font-size:16px;line-height:1.35}body.presenting .hero-art{height:auto;min-height:280px;flex:1}body.presenting .present-bar{left:16px;bottom:12px}}
+@media(max-width:390px){.shelf{min-height:790px}.shelf h1{font-size:38px}.book-3,.book-7{opacity:.65}.search-field a{max-width:92px;white-space:normal;line-height:1.1}.phase>div{gap:1px}.steps button{width:27px;height:27px}.hero-art{min-height:250px}.shelf-index{display:none}}
+@media(prefers-reduced-motion:reduce){:root{scroll-behavior:auto}*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:700px;padding-top:50px;padding-bottom:50px}.hero-pin.reduced .story{opacity:1;pointer-events:auto}.hero-pin.reduced .hero-art{min-height:400px}.scroll-hint{display:none}}
diff --git a/RAG/CODE/frontend/variants/codex-book-library/variant.mjs b/RAG/CODE/frontend/variants/codex-book-library/variant.mjs
new file mode 100644
index 0000000..38cceb0
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-book-library/variant.mjs
@@ -0,0 +1,58 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory } from '../../js/story.mjs';
+
+addStrings({
+  en: {
+    'library.edition': 'A different way to read your library',
+    'library.searchLabel': 'Find a document in this sample shelf',
+    'library.searchPlaceholder': 'Search the sample covers',
+    'library.categoryLabel': 'Filter sample covers by format',
+    'library.all': 'All',
+    'library.results': '{count} sample covers shown',
+    'library.closingEyebrow': 'The next chapter starts here',
+    'library.top': 'Back to top ↑',
+  },
+  fr: {
+    'library.edition': 'Une autre façon de lire votre bibliothèque',
+    'library.searchLabel': 'Trouver un document dans cet exemple',
+    'library.searchPlaceholder': 'Rechercher dans les couvertures',
+    'library.categoryLabel': 'Filtrer les exemples par format',
+    'library.all': 'Tous',
+    'library.results': '{count} couvertures affichées',
+    'library.closingEyebrow': 'Le prochain chapitre commence ici',
+    'library.top': 'Retour en haut ↑',
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+initStory(document.getElementById('hero-canvas'));
+
+const search = document.getElementById('library-search');
+const filters = [...document.querySelectorAll('[data-filter]')];
+const covers = [...document.querySelectorAll('.book')];
+const status = document.querySelector('[data-filter-status]');
+let format = 'all';
+
+function updateShelf() {
+  const query = search.value.trim().toLocaleLowerCase(getLang());
+  let shown = 0;
+  for (const cover of covers) {
+    const title = cover.querySelector('.book-title').textContent.toLocaleLowerCase(getLang());
+    cover.hidden = (format !== 'all' && cover.dataset.format !== format) || !title.includes(query);
+    if (!cover.hidden) shown++;
+  }
+  status.textContent = t('library.results', { count: shown });
+}
+
+search.addEventListener('input', updateShelf);
+filters.forEach(button => button.addEventListener('click', () => {
+  format = button.dataset.filter;
+  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
+  updateShelf();
+}));
+document.addEventListener('langchange', updateShelf);
+updateShelf();
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md b/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md
new file mode 100644
index 0000000..701fa1d
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md
@@ -0,0 +1,17 @@
+# Coastal cards variant
+
+The original centered hero and pastel card fan remain. The process now uses a flat evidence table: cards are dealt into document piles, sorted into topic piles, gathered into candidate stacks, and squared into a ranked hand. The same table fills Present mode; the shared controller owns scrolling, keys, timing and language changes.
+
+- 0 — Three document cards rest flat on the table.
+- 1 — The three source cards are dealt in; the scanned page has an OCR note.
+- 2 — Twelve passage cards are dealt into rows, each carrying document and page.
+- 3 — The passage cards are sorted into three topic piles with vector context.
+- 4 — Passage cards enter the vector index pile; indexed terms enter the BM25 pile.
+- 5 — A flat trail links passage 2 through named entities to the contract clause.
+- 6 — The question card is dealt beside the topic piles in the same vector space.
+- 7 — Meaning and keyword stacks show their ranked hits and merged candidate order.
+- 8 — A graph-only clause card joins the candidate stack through the named entity trail.
+- 9 — Six example scores square the cards into ranked order; three stay in the hand.
+- 10 — The answer card shows citations [1]–[3] beside their exact source passage cards.
+
+Reduced motion shows each complete state without dealing movement. Mobile uses compact flat cards and scrollable inner piles where needed. Browser rendering, touch interaction, and exact 390 × 844 visual fit remain for reviewer verification; this sandbox cannot run a browser or bind a port.
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/index.html b/RAG/CODE/frontend/variants/codex-coastal-cards/index.html
new file mode 100644
index 0000000..2de5a40
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/index.html
@@ -0,0 +1,100 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#edf0ee">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on.">
+  <title>RAGIFY — every answer has a source</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a>
+      <nav class="nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+        <a class="nav-link" href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a class="nav-link" href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div>
+        <a class="button button-dark nav-workspace" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </nav>
+    </div>
+  </header>
+  <main>
+    <section class="landing" id="top" aria-labelledby="hero-title">
+      <div class="landing-copy">
+        <p class="eyebrow"><span class="eyebrow-line"></span><span data-i18n="coastal.eyebrow">A clearer view of what your documents know</span></p>
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions"><a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="text-link" href="#how" data-story-start data-i18n="hero.how">See how it works</a><button class="text-link" type="button" data-present data-i18n="hero.present">Present</button></div>
+      </div>
+      <div class="fan" aria-hidden="true">
+        <div class="fan-card card-1"><div class="card-top"><span>01 / PDF</span><span class="card-dot"></span></div><div class="card-visual visual-orbit"><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card1">Operations report</span><b>¶ 04</b></div></div>
+        <div class="fan-card card-2"><div class="card-top"><span>02 / DOCX</span><span class="card-dot"></span></div><div class="card-visual visual-arch"><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card2">Supplier contract</span><b>¶ 17</b></div></div>
+        <div class="fan-card card-3"><div class="card-top"><span>03 / MD</span><span class="card-dot"></span></div><div class="card-visual visual-lines"><i></i><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card3">Team handbook</span><b>¶ 08</b></div></div>
+        <div class="fan-card card-4"><div class="card-top"><span>04 / SOURCE</span><span class="card-dot"></span></div><div class="card-visual visual-highlight"><span>“</span><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card4">Source passage</span><b>[1]</b></div></div>
+        <div class="fan-card card-5"><div class="card-top"><span>05 / LINK</span><span class="card-dot"></span></div><div class="card-visual visual-node"><i></i><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card5">Linked evidence</span><b>[2]</b></div></div>
+        <div class="fan-card card-6"><div class="card-top"><span>06 / RESULT</span><span class="card-dot"></span></div><div class="card-visual visual-sheet"><i></i><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card6">Cited answer</span><b>[3]</b></div></div>
+        <div class="fan-card card-7"><div class="card-top"><span>07 / TRACE</span><span class="card-dot"></span></div><div class="card-visual visual-ripple"><i></i><i></i><i></i></div><div class="card-bottom"><span data-i18n="coastal.card7">Research trace</span><b>↗</b></div></div>
+      </div>
+      <div class="landing-bottom" aria-hidden="true"><span>RAGIFY / 2025—2026</span><span>↓</span><span data-i18n="coastal.bottom">From question to evidence</span></div>
+    </section>
+    <section class="interlude" aria-labelledby="interlude-title"><div class="container interlude-inner"><p class="section-index">01 / <span data-i18n="coastal.process">THE PROCESS</span></p><h2 id="interlude-title" data-i18n="coastal.interlude">Every answer begins as a trail of evidence.</h2><p data-i18n="coastal.interludeBody">Follow a question through the documents, from the first passage to the final citation.</p></div></section>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents become passages, topic piles, candidate stacks and a cited answer">
+          <div id="story-stage" class="card-table" aria-hidden="true"></div>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="section section-tinted">
+      <div class="container split">
+        <div class="split-intro">
+          <h2 data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+    <section class="closing" aria-labelledby="closing-title"><div class="container closing-inner"><p class="section-index">03 / <span data-i18n="coastal.next">YOUR TURN</span></p><h2 id="closing-title" data-i18n="cta.title">Start with your own documents.</h2><p data-i18n="coastal.closing">Bring a question. Leave with the passage behind the answer.</p><a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a></div></section>
+  </main>
+  <footer class="site-footer"><div class="container footer-inner"><a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span><a href="#top" data-i18n="coastal.back">Back to top ↑</a></div></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/style.css b/RAG/CODE/frontend/variants/codex-coastal-cards/style.css
new file mode 100644
index 0000000..37bf020
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/style.css
@@ -0,0 +1,83 @@
+:root{--paper:#edf0ee;--white:#f9faf8;--ink:#1c302e;--slate:#4c6561;--rule:#cbd5d1;--blue:#335e80;--ease-out:cubic-bezier(.16,1,.3,1);font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--ink);background:var(--paper);font-synthesis:none;-webkit-font-smoothing:antialiased}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-width:320px}a{color:inherit;text-decoration:none}button{font:inherit;cursor:pointer}button:focus-visible,a:focus-visible{outline:3px solid #215f8d;outline-offset:4px}h1,h2,p{margin:0}.container,.bar{width:min(1240px,calc(100% - 64px));margin-inline:auto}.site-header{height:76px;position:relative;z-index:10;border-bottom:1px solid rgba(47,72,66,.12)}.bar{height:100%;display:flex;align-items:center;justify-content:space-between;gap:20px}.brand{display:inline-flex;align-items:center;gap:10px;font-size:15px;font-weight:800;letter-spacing:.16em}.brand-mark{width:27px;height:27px;overflow:visible}.brand-mark path{fill:none;stroke:#315e59;stroke-width:1.2}.brand-mark circle{fill:#315e59}.nav{display:flex;align-items:center;gap:clamp(16px,2.2vw,36px);font-size:13px;font-weight:600}.nav-link,.text-link{transition:color .2s}.nav-link:hover,.text-link:hover{color:#286d65}.button{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 22px;border-radius:8px;border:0;font-weight:700;font-size:13px}.button-dark{background:#1c302e;color:#fff;box-shadow:0 7px 16px rgba(23,46,40,.12)}.button-dark:hover{background:#294d47}.nav-workspace{min-height:38px;padding-inline:17px}.lang-switch{display:inline-flex;gap:2px;padding:3px;border:1px solid var(--rule);border-radius:100px}.lang-switch button{border:0;border-radius:50px;background:none;color:#46615b;padding:4px 8px;font-size:11px;font-weight:750}.lang-switch button[aria-pressed=true]{background:var(--ink);color:white}
+.landing{height:calc(100svh - 76px);min-height:700px;position:relative;overflow:hidden;background:radial-gradient(ellipse 75% 48% at 50% 89%,#dae5e0 0%,transparent 75%),var(--paper);border-bottom:1px solid #bfcac4}.landing-copy{position:relative;z-index:3;text-align:center;width:min(860px,calc(100% - 40px));margin:0 auto;padding-top:clamp(52px,7vh,90px)}.eyebrow{display:flex;align-items:center;justify-content:center;gap:10px;color:#3e6d66;text-transform:uppercase;letter-spacing:.2em;font-size:10px;font-weight:800}.eyebrow-line{width:24px;height:1px;background:#608d81}.landing h1{max-width:900px;margin:20px auto 0;font-size:clamp(43px,5.4vw,76px);line-height:1.08;letter-spacing:-.055em;font-weight:650;text-wrap:balance}.lede{max-width:58ch;margin:22px auto 0;color:#4d6661;font-size:clamp(15px,1.3vw,18px);line-height:1.6;text-wrap:pretty}.hero-actions{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:13px 24px;margin-top:26px}.text-link{border:0;background:none;padding:8px 2px;color:#34564f;font-size:13px;font-weight:700;text-decoration:underline;text-decoration-color:#a5beb5;text-underline-offset:5px}.fan{position:absolute;left:50%;bottom:-40px;width:min(1200px,100%);height:380px;transform:translateX(-50%);pointer-events:none}.fan-card{--w:210px;position:absolute;left:50%;bottom:0;width:var(--w);height:310px;border-radius:19px;padding:13px;background:var(--card);box-shadow:0 20px 50px rgba(54,76,70,.18),0 1px 0 #fff9 inset;border:1px solid rgba(39,67,61,.13);transform-origin:50% 125%;transform:translateX(calc(-50% + var(--dx))) translateY(var(--dy)) rotate(var(--angle));animation:card-breathe 8s ease-in-out infinite alternate;animation-delay:var(--delay);overflow:hidden}.card-1{--dx:-456px;--dy:76px;--angle:-25deg;--card:#d8e6da;--delay:-2s;z-index:1}.card-2{--dx:-319px;--dy:25px;--angle:-17deg;--card:#e3d9d0;--delay:-5s;z-index:2}.card-3{--dx:-175px;--dy:-5px;--angle:-9deg;--card:#d9e1ed;--delay:-1s;z-index:3}.card-4{--dx:0px;--dy:-14px;--angle:0deg;--card:#f5ead6;--delay:-4s;z-index:7}.card-5{--dx:175px;--dy:-5px;--angle:9deg;--card:#deddee;--delay:-6s;z-index:5}.card-6{--dx:319px;--dy:25px;--angle:17deg;--card:#dce8e5;--delay:-3s;z-index:4}.card-7{--dx:456px;--dy:76px;--angle:25deg;--card:#e8dfdb;--delay:0s;z-index:3}@keyframes card-breathe{from{transform:translateX(calc(-50% + var(--dx))) translateY(calc(var(--dy) + 5px)) rotate(calc(var(--angle) - .7deg))}to{transform:translateX(calc(-50% + var(--dx))) translateY(calc(var(--dy) - 6px)) rotate(calc(var(--angle) + .7deg))}}.card-top,.card-bottom{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:10px;font-weight:750;letter-spacing:.09em;color:#38534d}.card-dot{width:7px;height:7px;border-radius:50%;background:#658f84}.card-visual{height:212px;margin:12px 0 10px;border-radius:10px;position:relative;overflow:hidden;background:rgba(255,255,255,.42)}.card-bottom{letter-spacing:0;font-size:12px}.card-bottom b{font-size:10px;border:1px solid #9fb4a8;padding:3px 5px;border-radius:4px}.visual-orbit{background:#b9d6c9}.visual-orbit i{position:absolute;width:180px;height:180px;border:1px solid #f1f6e9;border-radius:50%;left:12px;top:19px}.visual-orbit i:nth-child(2){width:100px;height:100px;left:54px;top:59px;border-width:20px;border-color:#e8f0d9}.visual-orbit i:nth-child(3){width:23px;height:23px;left:146px;top:36px;background:#658f84;border:0}.visual-arch{background:#d7bdb0}.visual-arch i{position:absolute;width:120px;height:190px;border-radius:80px 80px 0 0;left:33px;bottom:-58px;background:#f3e3d3}.visual-arch i:nth-child(2){width:75px;height:140px;left:56px;background:#ad8274}.visual-arch i:nth-child(3){width:32px;height:95px;left:77px;background:#e2c1ad}.visual-lines{background:#bacbdd;padding:30px 19px}.visual-lines i{display:block;height:14px;margin:18px 0;background:#e7f0ec;border-radius:20px;transform:skewY(-9deg)}.visual-lines i:nth-child(2){width:76%;background:#7999af}.visual-lines i:nth-child(3){width:91%}.visual-lines i:nth-child(4){width:56%;background:#91adbc}.visual-highlight{background:#ebd8ad}.visual-highlight span{position:absolute;top:-37px;left:12px;font-family:Georgia,serif;font-size:170px;color:#fffbeb}.visual-highlight i{position:absolute;left:24px;top:120px;width:140px;height:8px;border-radius:6px;background:#fff8e5}.visual-highlight i:nth-of-type(2){top:141px;width:110px}.visual-highlight i:nth-of-type(3){top:164px;width:130px;background:#78988b}.visual-node{background:#c9c7e1}.visual-node:before,.visual-node:after{content:"";position:absolute;width:180px;border-top:1px solid #f6f3ff;top:96px;left:5px;transform:rotate(31deg)}.visual-node:after{transform:rotate(-40deg);top:112px}.visual-node i{position:absolute;width:30px;height:30px;background:#f1eeff;border:6px solid #8984af;border-radius:50%;top:26px;left:28px}.visual-node i:nth-child(2){left:138px;top:78px}.visual-node i:nth-child(3){left:49px;top:150px}.visual-node i:nth-child(4){left:99px;top:113px;background:#6b6693}.visual-sheet{background:#c0d9d3;padding:28px 20px}.visual-sheet i{display:block;height:7px;border-radius:5px;background:#f5fbf7;margin:17px 0}.visual-sheet i:nth-child(1){width:60%;height:32px;background:#8baea3}.visual-sheet i:nth-child(3){width:80%;background:#f2e4bb}.visual-sheet i:nth-child(4){width:68%}.visual-ripple{background:#d9c5be}.visual-ripple i{position:absolute;width:180px;height:180px;border:2px solid #fff4ed;border-radius:50%;left:4px;top:16px}.visual-ripple i:nth-child(2){width:120px;height:120px;left:34px;top:46px}.visual-ripple i:nth-child(3){width:50px;height:50px;left:69px;top:81px;background:#a57e76}.landing-bottom{position:absolute;bottom:18px;left:32px;right:32px;z-index:8;display:flex;justify-content:space-between;color:#54736b;font-size:10px;letter-spacing:.13em;font-weight:750;text-transform:uppercase}.landing-bottom span:nth-child(2){font-size:19px;line-height:10px}
+.interlude{padding:100px 0 82px;background:#f8f9f6}.interlude-inner{display:grid;grid-template-columns:1fr 2.1fr 1fr;gap:40px;align-items:start}.section-index{color:#617d75;font-size:11px;font-weight:800;letter-spacing:.16em}.interlude h2{font-size:clamp(34px,4vw,58px);font-weight:600;letter-spacing:-.05em;line-height:1.12;text-wrap:balance}.interlude-inner>p:last-child{font-size:15px;line-height:1.65;color:#60736f;max-width:25ch}
+.hero{height:1000vh;position:relative;background:#f5f7fb}.hero-pin{position:sticky;top:0;height:100vh;width:min(1440px,calc(100% - 64px));margin:auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:35px;align-items:center;overflow:hidden}.hero-art{position:relative;height:min(860px,calc(100vh - 70px));min-width:0}#hero-canvas{display:block;width:100%;height:100%}.story{display:flex;flex-direction:column;gap:34px;align-self:center}.steps{display:flex;flex-wrap:wrap;gap:12px 20px}.phase p{margin:0 0 8px;font-size:12px;font-weight:700;color:#637873}.phase>div{display:flex;gap:6px}.steps button{width:34px;height:34px;padding:0;border:1.5px solid #d6e0db;border-radius:50%;background:white;color:#60746e;font-size:12px;font-weight:800;transition:background .3s,color .3s,transform .3s}.steps button:hover{border-color:#315e59;color:#315e59}.steps button.done{background:#577f75;color:#fff;border-color:#577f75}.steps button[aria-current=step]{background:var(--ink);color:#fff;border-color:var(--ink);transform:scale(1.12)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity .35s,transform .35s,visibility 0s linear .35s}.captions article.active{opacity:1;visibility:visible;transform:none;transition:opacity .35s,transform .35s,visibility 0s}.captions h2{display:flex;align-items:baseline;gap:12px;font-size:clamp(30px,3.1vw,46px);font-weight:650;letter-spacing:-.045em;line-height:1.1}.caption-n{font-size:.5em;color:#386f83;font-weight:800;letter-spacing:0}.captions p{max-width:34ch;margin-top:16px;font-size:clamp(16px,1.35vw,20px);line-height:1.55;color:#506760}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid #d5dedb;border-radius:8px;background:white;box-shadow:0 8px 24px #1c302e22;font-size:13px;line-height:1.45;color:var(--ink);pointer-events:none}.story-tip[hidden]{display:none}.scroll-hint{position:absolute;bottom:6px;left:0;right:0;text-align:center;font-size:12px;color:#657d78}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:#f5f7fb}body.presenting .hero-art{height:92vh}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:#506760;font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid #d6e0db;border-radius:50%;background:white;color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.section{padding:105px 0;background:#e7eee9}.split{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:80px}.split-intro{position:sticky;top:40px}.section h2{font-size:clamp(40px,4.6vw,64px);line-height:1.08;font-weight:600;letter-spacing:-.05em}.split-intro>p:not(.signal-key){margin-top:25px;max-width:40ch;color:#526c64;font-size:16px;line-height:1.7}.signal-key{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:30px;font-size:12px;font-weight:650;color:#45645d}.signal-key span,.modes dt{display:inline-flex;align-items:center;gap:8px}.sig{width:9px;height:9px;flex:none;border-radius:50%}.sig-meaning{background:#6888ad}.sig-keywords{background:#dba764}.sig-graph{background:#6b9a80}.sig-none{border:1.5px solid #6d827d}.modes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px;margin:0}.modes>div{padding:28px 0 33px;border-top:1px solid #b9cfc3}.modes dt{font-size:18px;font-weight:750}.modes .sigs{display:inline-flex;gap:4px}.modes dd{margin:8px 0 0;padding-left:29px;color:#536e65;font-size:14px;line-height:1.6}
+.closing{padding:130px 0;background:#d4e1d8;position:relative;overflow:hidden}.closing:before{content:"";position:absolute;right:-100px;bottom:-280px;width:570px;height:570px;border:1px solid #a7c0b2;border-radius:50%;box-shadow:0 0 0 70px #dce8df,0 0 0 71px #a7c0b2,0 0 0 145px #dce8df,0 0 0 146px #a7c0b2;opacity:.5}.closing-inner{position:relative}.closing h2{max-width:800px;margin:22px 0;font-size:clamp(54px,8vw,108px);line-height:1.02;letter-spacing:-.06em;font-weight:600;text-wrap:balance}.closing-inner>p:nth-of-type(2){max-width:36ch;color:#496a5e;line-height:1.6;margin-bottom:30px}.site-footer{background:#1c302e;color:#e6f0e9}.footer-inner{min-height:118px;display:flex;align-items:center;justify-content:space-between;gap:24px;font-size:12px;color:#d3e3d9}.site-footer .brand-mark path{stroke:#c4e2d1}.site-footer .brand-mark circle{fill:#c4e2d1}.site-footer a:last-child{text-decoration:underline;text-underline-offset:4px}
+@media(max-width:900px){.nav-link{display:none}.landing{min-height:680px}.landing-copy{padding-top:75px}.landing h1{font-size:clamp(42px,6vw,62px)}.fan{transform:translateX(-50%) scale(.75);transform-origin:50% 100%;bottom:-35px;width:1200px}.interlude-inner{grid-template-columns:1fr 2fr}.interlude-inner>p:last-child{grid-column:2}.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:6px;align-items:start}.hero-art{height:100%}.story{gap:12px;padding-top:15px}.steps{gap:6px 14px}.phase p{margin-bottom:4px;font-size:11px}.phase>div{gap:4px}.steps button{width:27px;height:27px;font-size:11px}.captions h2{font-size:25px}.captions p{margin-top:6px;max-width:none;font-size:15px}.split{grid-template-columns:1fr;gap:45px}.split-intro{position:static}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:4px;padding:12px 20px 65px}body.presenting .hero-art{height:100%}body.presenting .steps button{width:27px;height:27px;font-size:11px}body.presenting .captions h2{font-size:26px}body.presenting .captions p{font-size:16px}body.presenting .present-bar{left:20px;bottom:14px}}
+@media(max-width:600px){.container,.bar{width:calc(100% - 36px)}.site-header{height:64px}.brand{font-size:13px}.brand-mark{width:23px;height:23px}.nav{gap:10px}.nav-workspace{font-size:11px;min-height:34px;padding:0 10px}.lang-switch button{font-size:10px;padding:4px 6px}.landing{height:calc(100svh - 64px);min-height:670px}.landing-copy{padding-top:52px}.eyebrow{font-size:9px;letter-spacing:.11em}.landing h1{font-size:clamp(38px,10vw,52px);margin-top:16px}.lede{font-size:14px;line-height:1.5;margin-top:16px}.hero-actions{gap:4px 17px;margin-top:18px}.hero-actions .button{min-height:40px}.fan{bottom:-20px;transform:translateX(-50%) scale(.58)}.landing-bottom{left:18px;right:18px;bottom:14px;font-size:8px}.interlude{padding:70px 0}.interlude-inner{grid-template-columns:1fr;gap:20px}.interlude-inner>p:last-child{grid-column:auto}.hero-pin{width:calc(100% - 28px)}.hero-art{min-height:300px}.steps{flex-wrap:nowrap;gap:8px}.phase{min-width:0}.phase p{font-size:10px}.phase>div{gap:2px}.steps button{width:25px;height:25px}.captions h2{font-size:22px}.captions p{font-size:14px;line-height:1.42}.section{padding:75px 0}.modes{grid-template-columns:1fr}.modes>div{padding:18px 0}.closing{padding:100px 0}.closing h2{font-size:clamp(50px,12vw,72px)}.footer-inner{align-items:flex-start;flex-direction:column;justify-content:center;padding:28px 0;gap:10px}body.presenting .hero-pin{width:100vw}body.presenting .steps button{width:25px;height:25px}body.presenting .captions p{font-size:14px}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:760px;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);grid-template-rows:auto auto;padding:48px 0}.hero-pin.reduced .story{grid-area:auto;grid-column:1;opacity:1;transform:none;pointer-events:auto}.hero-pin.reduced .hero-art{grid-column:2;grid-row:1/span 2}.scroll-hint{display:none}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 420px;min-height:0}.hero-pin.reduced .hero-art{grid-column:1;grid-row:auto;height:420px}}
+
+/* Coastal story: flat dealt cards, piles, and a squared evidence hand. */
+.hero{background:#e4ebe7}
+.hero-pin{width:min(1460px,calc(100% - 64px));grid-template-columns:minmax(270px,29fr) minmax(0,71fr);gap:28px}
+.hero-art{height:min(790px,calc(100vh - 48px));min-height:0}
+.card-table{height:100%;padding:clamp(14px,2vw,28px);border:1px solid #b5c8bf;border-radius:26px;background:repeating-linear-gradient(90deg,#e9f0eb,#e9f0eb 80px,#e6eee8 81px);box-shadow:inset 0 1px #fff,0 22px 50px #23473a1b;display:flex;flex-direction:column;overflow:hidden}
+.table-head{display:flex;justify-content:space-between;gap:10px;padding-bottom:12px;border-bottom:1px solid #aec5b8;color:#426a5c;font-size:10px;font-weight:800;letter-spacing:.18em}
+.table-title{font-size:clamp(21px,2.2vw,31px);font-weight:700;letter-spacing:-.04em;padding:12px 0 8px}
+.table-content{min-height:0;flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px;overflow:hidden}
+.table-kicker{color:#456d60;font-size:11px;font-weight:800;letter-spacing:.13em;text-transform:uppercase}
+.table-note{color:#426358;font-size:12px;font-weight:650;line-height:1.3}
+.deal-card{min-width:0;min-height:0;display:flex;flex-direction:column;gap:7px;padding:14px;border:1px solid #b7cbc2;border-radius:13px;background:#fbfcf8;box-shadow:0 7px 0 #c7d9ce,0 13px 22px #24443816;overflow:hidden;will-change:transform,opacity}
+.deal-card-top{color:#43685e;font-size:10px;font-weight:800;letter-spacing:.11em;text-transform:uppercase}
+.deal-card-body{color:#203e36;font-size:clamp(12px,1vw,15px);font-weight:600;line-height:1.35;overflow:hidden;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4}
+.deal-card-foot{margin-top:auto;color:#5a766c;font-size:10px;font-weight:650}
+.doc-0{background:#e3f0e7}.doc-1{background:#f3e7dd}.doc-2{background:#e7ecf5}.entity-card{background:#e5e4f2}.question-card{background:#f8efd4}.answer-card{background:#f8efd4}
+.document-deal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-items:stretch}
+.document-deal .deal-card{height:clamp(200px,27vh,300px);justify-content:space-between;padding:22px}
+.document-deal .deal-card-body{font-size:clamp(17px,1.7vw,25px);letter-spacing:-.035em}
+.passage-deal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
+.passage-deal .deal-card{height:clamp(72px,10vh,100px);padding:9px 11px}
+.passage-deal .deal-card-body{font-size:11px}
+.topic-deal,.index-deal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;min-height:0}
+.table-pile{min-width:0;min-height:0;padding:12px;border:1px dashed #9ab8aa;border-radius:16px;background:#f8fbf76e;display:flex;flex-direction:column;gap:12px}
+.table-pile h3{font-size:12px;color:#31584d;font-weight:800;margin:0;line-height:1.25}
+.pile-cards{display:grid;gap:9px;min-height:0;overflow:auto;padding:0 5px 8px 0}
+.topic-deal .deal-card,.index-deal .deal-card{height:clamp(67px,8vh,90px);padding:9px 10px;gap:4px}
+.topic-deal .deal-card-body,.index-deal .deal-card-body{font-size:11px}
+.index-deal{grid-template-columns:repeat(2,minmax(0,1fr));max-height:85%}
+.index-deal .pile-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
+.trail-deal{display:flex;align-items:stretch;gap:6px;min-height:0}
+.trail-deal .deal-card{flex:1;padding:11px;min-height:190px}
+.trail-deal .deal-card-body{-webkit-line-clamp:7;font-size:12px}
+.trail-link{align-self:center;color:#537f70;font-size:22px}
+.question-deal{display:grid;grid-template-columns:1fr 1.35fr;gap:18px;min-height:0;max-height:83%}
+.question-deal>.deal-card{padding:22px;justify-content:space-between}
+.question-deal>.deal-card .deal-card-body{font-size:clamp(18px,2vw,26px);-webkit-line-clamp:7}
+.question-deal .pile-cards{grid-template-columns:repeat(3,minmax(0,1fr))}
+.question-deal .pile-cards .deal-card{min-height:180px;padding:10px}
+.search-deal,.expand-deal,.answer-deal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;min-height:0;max-height:86%}
+.search-pile .pile-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
+.search-pile .deal-card{min-height:100px;padding:9px}
+.search-pile .deal-card-body{font-size:11px;-webkit-line-clamp:2}
+.fusion-strip{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px;border-radius:9px;background:#d0e3d8;color:#244c3d;font-size:11px;line-height:1.3}
+.fusion-strip span{text-align:right}
+.expand-deal{grid-template-columns:1.45fr auto 1fr;align-items:center}
+.candidate-pile .pile-cards{grid-template-columns:repeat(3,minmax(0,1fr))}
+.candidate-pile .deal-card{height:75px;padding:8px;gap:3px}
+.candidate-pile .deal-card-body{font-size:10px}
+.graph-pile .deal-card{min-height:210px;background:#f5e9cf;border-color:#b9954f}
+.graph-pile .deal-card-body{-webkit-line-clamp:8}
+.deal-arrow{font-size:28px;color:#507a68}
+.rank-deal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;min-height:0}
+.rank-deal .deal-card{height:clamp(145px,22vh,190px)}
+.rank-deal .deal-card-body{-webkit-line-clamp:5;font-size:12px}
+.kept-card{background:#e1efe3;border-color:#6a9b7d}.dropped-card{background:#e9ece8;color:#6a746f;box-shadow:0 5px 0 #cdd4ce;opacity:.75}
+.answer-deal{grid-template-columns:1.1fr 1fr}
+.answer-deal .table-pile{overflow:hidden}
+.answer-deal .answer-card{height:100%;min-height:270px;justify-content:center;padding:23px}
+.answer-deal .answer-card .deal-card-body{font-size:clamp(17px,1.6vw,23px);-webkit-line-clamp:12}
+.answer-deal .source-card{min-height:110px;padding:10px}
+.answer-deal .source-card .deal-card-body{font-size:12px;-webkit-line-clamp:3}
+.citation{color:#245f87;margin-left:3px}
+.scroll-hint{bottom:11px;color:#43695d}
+body.presenting .hero-pin{width:100vw;grid-template-columns:minmax(260px,27fr) minmax(0,73fr);gap:3vw;background:#e4ebe7}
+body.presenting .hero-art{height:92vh}
+body.presenting .present-bar{bottom:3vh}
+body.presenting .card-table{background-color:#e9f0eb}
+@media(max-width:900px){.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px}.hero-art{height:100%;min-height:0}.story{gap:9px}.captions p{max-width:80ch}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:6px}body.presenting .hero-art{height:100%;min-height:0}}
+@media(max-width:600px){.hero-pin{width:calc(100% - 20px)}.story{padding-top:9px}.hero-art{min-height:0}.card-table{padding:11px;border-radius:15px}.table-head{padding-bottom:6px;font-size:8px}.table-title{font-size:20px;padding:7px 0 5px}.table-content{gap:7px}.table-kicker,.table-note{font-size:10px}.deal-card{padding:8px;gap:3px;border-radius:8px;box-shadow:0 4px 0 #c7d9ce}.deal-card-top,.deal-card-foot{font-size:8px}.deal-card-body{font-size:10px}.document-deal{gap:7px}.document-deal .deal-card{height:clamp(160px,28vh,240px);padding:9px}.document-deal .deal-card-body{font-size:13px}.passage-deal{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.passage-deal .deal-card{height:58px;padding:5px}.passage-deal .deal-card-body{font-size:9px}.topic-deal,.index-deal{gap:5px}.table-pile{padding:6px;gap:5px;border-radius:9px}.table-pile h3{font-size:9px}.pile-cards{gap:5px;padding-bottom:5px}.topic-deal .deal-card,.index-deal .deal-card{height:51px;padding:4px}.topic-deal .deal-card-body,.index-deal .deal-card-body{font-size:8px}.index-deal .pile-cards{grid-template-columns:1fr}.trail-deal{gap:2px;flex-wrap:wrap}.trail-deal .deal-card{flex:1 1 26%;min-height:90px;padding:5px}.trail-deal .deal-card-body{font-size:9px;-webkit-line-clamp:4}.trail-link{font-size:12px}.question-deal{grid-template-columns:1fr;max-height:none}.question-deal>.deal-card{padding:10px;min-height:115px}.question-deal>.deal-card .deal-card-body{font-size:15px}.question-deal .pile-cards .deal-card{min-height:70px;padding:5px}.search-deal,.expand-deal,.answer-deal{gap:6px;max-height:88%}.search-pile .pile-cards{grid-template-columns:1fr}.search-pile .deal-card{min-height:48px;padding:5px}.search-pile .deal-card-body{font-size:9px;-webkit-line-clamp:1}.fusion-strip{padding:6px;font-size:9px}.expand-deal{grid-template-columns:1.2fr auto 1fr}.candidate-pile .pile-cards{grid-template-columns:repeat(2,minmax(0,1fr))}.candidate-pile .deal-card{height:47px;padding:4px}.candidate-pile .deal-card-body{font-size:8px}.graph-pile .deal-card{min-height:135px}.graph-pile .deal-card-body{font-size:10px}.deal-arrow{font-size:15px}.rank-deal{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.rank-deal .deal-card{height:clamp(76px,13vh,105px);padding:6px}.rank-deal .deal-card-body{font-size:9px;-webkit-line-clamp:2}.answer-deal{grid-template-columns:1fr;max-height:90%}.answer-deal .answer-card{min-height:130px;padding:8px}.answer-deal .answer-card .deal-card-body{font-size:13px}.answer-deal .source-card{min-height:56px;padding:5px}.answer-deal .source-card .deal-card-body{font-size:9px;-webkit-line-clamp:1}body.presenting .hero-pin{padding:9px 10px 58px}body.presenting .hero-art{height:100%}body.presenting .captions h2{font-size:22px}body.presenting .captions p{font-size:13px;line-height:1.34}body.presenting .present-bar{left:10px;bottom:9px}}
+@media(prefers-reduced-motion:reduce){.hero-pin.reduced{background:#e4ebe7}.hero-pin.reduced .hero-art{min-height:640px}.deal-card{will-change:auto}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-rows:auto 520px}.hero-pin.reduced .hero-art{height:520px;min-height:0}}
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs b/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs
new file mode 100644
index 0000000..a41c890
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs
@@ -0,0 +1,128 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory, GRAPH, PATH, RERANK, STAGE_COUNT } from '../../js/story.mjs';
+
+addStrings({
+  en: {
+    'coastal.eyebrow': 'A clearer view of what your documents know',
+    'coastal.card1': 'Operations report', 'coastal.card2': 'Supplier contract',
+    'coastal.card3': 'Team handbook', 'coastal.card4': 'Source passage',
+    'coastal.card5': 'Linked evidence', 'coastal.card6': 'Cited answer',
+    'coastal.card7': 'Research trace', 'coastal.bottom': 'From question to evidence',
+    'coastal.process': 'THE PROCESS', 'coastal.interlude': 'Every answer begins as a trail of evidence.',
+    'coastal.interludeBody': 'Follow a question through the documents, from the first passage to the final citation.',
+    'coastal.next': 'YOUR TURN', 'coastal.closing': 'Bring a question. Leave with the passage behind the answer.',
+    'coastal.back': 'Back to top ↑',
+    'coastal.table': 'THE EVIDENCE TABLE', 'coastal.deck': 'Three documents on the table',
+    'coastal.passage': 'Passage', 'coastal.topic': 'Topic piles', 'coastal.vector': 'Vector',
+    'coastal.semantic': 'Vector index · meaning', 'coastal.lexical': 'BM25 index · keywords',
+    'coastal.trail': 'Linked passage trail', 'coastal.query': 'Question card · same vector space',
+    'coastal.dense': 'Nearest by meaning', 'coastal.sparse': 'Keyword matches',
+    'coastal.merged': 'Merged by rank fusion', 'coastal.graph': 'Graph-only card',
+    'coastal.candidates': 'Candidate stack', 'coastal.scores': 'Example reranker scores',
+    'coastal.hand': 'Ranked hand · three kept', 'coastal.sources': 'Source cards',
+    'coastal.answer': 'Answer card', 'coastal.scan': 'Scanned page → OCR',
+    'coastal.rejected': 'Set aside', 'coastal.page': 'page'
+  },
+  fr: {
+    'coastal.eyebrow': 'Une vue plus claire de vos documents',
+    'coastal.card1': 'Rapport d’opérations', 'coastal.card2': 'Contrat fournisseur',
+    'coastal.card3': 'Manuel d’équipe', 'coastal.card4': 'Passage source',
+    'coastal.card5': 'Preuve liée', 'coastal.card6': 'Réponse citée',
+    'coastal.card7': 'Trace de recherche', 'coastal.bottom': 'De la question à la preuve',
+    'coastal.process': 'LE PARCOURS', 'coastal.interlude': 'Chaque réponse commence par une piste de preuves.',
+    'coastal.interludeBody': 'Suivez une question à travers les documents, du premier passage à la citation finale.',
+    'coastal.next': 'À VOUS', 'coastal.closing': 'Posez une question. Retrouvez le passage qui fonde la réponse.',
+    'coastal.back': 'Retour en haut ↑',
+    'coastal.table': 'LA TABLE DES PREUVES', 'coastal.deck': 'Trois documents sur la table',
+    'coastal.passage': 'Passage', 'coastal.topic': 'Piles par sujet', 'coastal.vector': 'Vecteur',
+    'coastal.semantic': 'Index vectoriel · sens', 'coastal.lexical': 'Index BM25 · mots-clés',
+    'coastal.trail': 'Chaîne de passages liés', 'coastal.query': 'Carte question · même espace vectoriel',
+    'coastal.dense': 'Les plus proches par le sens', 'coastal.sparse': 'Correspondances lexicales',
+    'coastal.merged': 'Fusion des rangs', 'coastal.graph': 'Carte trouvée par le graphe',
+    'coastal.candidates': 'Pile des candidats', 'coastal.scores': 'Scores du reclasseur dans cet exemple',
+    'coastal.hand': 'Main classée · trois gardées', 'coastal.sources': 'Cartes sources',
+    'coastal.answer': 'Carte réponse', 'coastal.scan': 'Page scannée → OCR',
+    'coastal.rejected': 'Écartés', 'coastal.page': 'page'
+  }
+});
+
+const esc = value => String(value).replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
+const label = (key) => esc(t(`coastal.${key}`));
+const tag = (data, i) => `${esc(data.text.kinds[data.chunks[i].doc])} · ${label('page')} ${data.chunks[i].page}`;
+const card = (title, body = '', foot = '', extra = '') => `<div class="deal-card ${extra}"><span class="deal-card-top">${title}</span><span class="deal-card-body">${body}</span><span class="deal-card-foot">${foot}</span></div>`;
+const passage = (data, i, compact = false) => card(`${label('passage')} ${i + 1}`, compact ? tag(data, i) : esc(data.chunks[i].text), compact ? '' : tag(data, i), `passage-card doc-${data.chunks[i].doc}`);
+const pile = (heading, contents, extra = '') => `<section class="table-pile ${extra}"><h3>${heading}</h3><div class="pile-cards">${contents}</div></section>`;
+const stageTitle = stage => stage ? esc(t(`story.s${stage}.title`)) : esc(t('story.label'));
+
+function scene(stage, data) {
+  const docs = data.text.docs.map((name, i) => card(esc(data.text.kinds[i]), esc(name), i === 0 ? label('scan') : '', `doc-${i}`)).join('');
+  const all = data.chunks.map(chunk => passage(data, chunk.i, true));
+  const ranked = ids => ids.map((i, n) => card(`#${n + 1} · ${label('passage')} ${i + 1}`, esc(data.chunks[i].text), tag(data, i), `doc-${data.chunks[i].doc}`)).join('');
+  let body;
+  switch (stage) {
+    case 0:
+    case 1:
+      body = `<div class="table-kicker">${label('deck')}</div><div class="document-deal">${docs}</div>${stage === 1 ? `<p class="table-note">${esc(data.text.notes[1])}</p>` : ''}`;
+      break;
+    case 2:
+      body = `<div class="table-kicker">${label('passage')} · ${data.chunks.length}</div><div class="passage-deal">${all.join('')}</div><p class="table-note">${esc(data.text.notes[2])}</p>`;
+      break;
+    case 3:
+      body = `<div class="table-kicker">${label('topic')} · ${esc(data.l.numbers)}</div><div class="topic-deal">${data.clusters.map((cluster, n) => pile(esc(cluster.name), cluster.members.map(i => passage(data, i, true)).join(''), `doc-${n}`)).join('')}</div><p class="table-note">${esc(data.text.notes[3])}</p>`;
+      break;
+    case 4:
+      body = `<div class="index-deal">${pile(label('semantic'), all.join(''))}${pile(label('lexical'), data.keywords.map(([term, ids]) => card(esc(term), ids.map(i => `#${i + 1}`).join(' · '), '', 'keyword-card')).join(''))}</div><p class="table-note">${esc(data.text.notes[4])}</p>`;
+      break;
+    case 5:
+      body = `<div class="table-kicker">${label('trail')}</div><div class="trail-deal">${PATH.map((point, n) => {
+        if ('chunk' in point) return passage(data, point.chunk, false);
+        const entity = data.entities[point.entity];
+        return card(esc(data.text.types[entity.type]), esc(entity.name), n === 2 ? esc(data.relations[2][2]) : n === 3 ? esc(data.relations[3][2]) : '', 'entity-card');
+      }).join('<span class="trail-link" aria-hidden="true">→</span>')}</div><p class="table-note">${esc(data.text.notes[5])}</p>`;
+      break;
+    case 6:
+      body = `<div class="question-deal">${card(label('query'), esc(data.text.question), esc(data.l.vector), 'question-card')}${pile(label('topic'), data.clusters.map((cluster, n) => card(esc(cluster.name), esc(data.chunks[cluster.members[0]].text), '', `doc-${n}`)).join(''))}</div><p class="table-note">${esc(data.text.notes[6])}</p>`;
+      break;
+    case 7:
+      body = `<div class="search-deal">${pile(label('dense'), ranked(data.dense), 'search-pile')}${pile(label('sparse'), ranked(data.sparseRank), 'search-pile')}</div><div class="fusion-strip"><b>${label('merged')}</b><span>${data.hybrid.map(i => `#${i + 1}`).join(' · ')}</span></div>`;
+      break;
+    case 8:
+      body = `<div class="expand-deal">${pile(`${label('merged')} · ${data.hybrid.length}`, data.hybrid.map(i => passage(data, i, true)).join(''), 'candidate-pile')}<span class="deal-arrow" aria-hidden="true">→</span>${pile(label('graph'), GRAPH.map(i => passage(data, i)).join(''), 'graph-pile')}</div><div class="fusion-strip"><b>${label('candidates')} · ${data.fusion.length}</b><span>${esc(data.entities[PATH[1].entity].name)} → ${esc(data.entities[PATH[2].entity].name)} → ${esc(data.entities[PATH[3].entity].name)}</span></div>`;
+      break;
+    case 9:
+      body = `<div class="table-kicker">${label('scores')}</div><div class="rank-deal">${RERANK.map(([i, score], n) => card(`#${n + 1} · ${label('passage')} ${i + 1}`, esc(data.chunks[i].text), `${score.toFixed(2)} · ${n < data.kept.length ? esc(data.l.kept) : label('rejected')}`, `rank-card ${n < data.kept.length ? 'kept-card' : 'dropped-card'}`)).join('')}</div><p class="table-note">${label('hand')} · ${esc(data.text.notes[9])}</p>`;
+      break;
+    case 10:
+      body = `<div class="answer-deal">${pile(label('answer'), card(label('answer'), data.text.answer.map(([text, citation]) => `${esc(text)}${citation ? `<b class="citation">[${citation}]</b>` : ''}`).join(''), '', 'answer-card'))}${pile(label('sources'), data.kept.map((i, n) => card(`[${n + 1}] · ${label('passage')} ${i + 1}`, esc(data.chunks[i].text), tag(data, i), `source-card doc-${data.chunks[i].doc}`)).join(''))}</div><p class="table-note">${esc(data.text.notes[10])}</p>`;
+      break;
+    default:
+      body = '';
+  }
+  return `<div class="table-head"><span>${label('table')}</span><span>${String(stage).padStart(2, '0')} / ${STAGE_COUNT}</span></div><div class="table-title">${stageTitle(stage)}</div><div class="table-content scene-${stage}">${body}</div>`;
+}
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+const stageElement = document.querySelector('#story-stage');
+let drawnStage = -1;
+let drawnLang = '';
+initStory(stageElement, {
+  render: ({ stage, local, lang, data, reduced }) => {
+    if (stage !== drawnStage || lang !== drawnLang) {
+      stageElement.innerHTML = scene(stage, data);
+      drawnStage = stage;
+      drawnLang = lang;
+    }
+    const cards = stageElement.querySelectorAll('.deal-card');
+    cards.forEach((element, i) => {
+      const step = reduced || stage === 0 ? 1 : Math.max(0, Math.min(1, local * (cards.length + 2) - i * .7));
+      element.style.opacity = String(step);
+      element.style.transform = `translate(${((i % 3) - 1) * 18 * (1 - step)}px, ${28 * (1 - step)}px)`;
+    });
+  }
+});
+document.title = `RAGIFY — ${t('hero.title')}`;
+document.addEventListener('langchange', () => { document.title = `RAGIFY — ${t('hero.title')}`; });
diff --git a/RAG/CODE/frontend/variants/codex-data-signal/NOTES.md b/RAG/CODE/frontend/variants/codex-data-signal/NOTES.md
new file mode 100644
index 0000000..401476c
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-data-signal/NOTES.md
@@ -0,0 +1,17 @@
+# Data Signal
+
+The hero and story use the same dark analytical board, teal semantic signal, amber keyword signal, violet fusion, and highlighted cited evidence. The twelve passage tiles are created once and move to controller-driven positions; scroll and Present use the same progress.
+
+0. Three source documents lead toward a cited answer.
+1. Documents arrive; the scanned report shows an OCR marker.
+2. Twelve persistent passage tiles split from their three documents; one source sentence is enlarged.
+3. The same tiles regroup by topic in the meaning space.
+4. Searchable tiles line up under semantic and BM25 index panels.
+5. The evidence route links passage 2 through named entities toward the contract clause.
+6. The question appears in that space and lights the nearby passage tiles.
+7. Separate semantic and keyword rank signals feed one fused passage order.
+8. The graph route brings in passage 7, with its clause shown in full.
+9. Fusion order changes to reranker order; rejected tiles recede and the three kept scores remain labelled as illustrative.
+10. Kept tiles attach to citations; all three exact source passages and pages appear beneath the answer.
+
+Static checks only: this sandbox cannot bind a port or run a browser. Desktop and mobile rendering, touch interaction, and visual overlap need the reviewer's browser pass.
diff --git a/RAG/CODE/frontend/variants/codex-data-signal/index.html b/RAG/CODE/frontend/variants/codex-data-signal/index.html
new file mode 100644
index 0000000..55f5653
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-data-signal/index.html
@@ -0,0 +1,28 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#101a2a">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY — Data Signal</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <a class="skip" href="#main" data-i18n="signal.skip">Skip to content</a>
+  <header class="site-header">
+    <a class="brand" href="#top" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span><small> / DATA SIGNAL</small></a>
+    <nav data-i18n-attr="aria-label:nav.main" aria-label="Main navigation"><a href="#how" data-story-start data-i18n="nav.how">How it works</a><a href="#modes" data-i18n="nav.modes">Retrieval modes</a></nav>
+    <div class="header-end"><div class="lang-switch" role="group" data-lang-switch data-i18n-attr="aria-label:nav.lang"><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div><a class="small-cta" href="/#workspace" data-i18n="hero.open">Open workspace</a></div>
+  </header>
+  <main id="main">
+    <section class="lead" id="top" aria-labelledby="hero-title">
+      <div class="lead-copy"><p class="eyebrow" data-i18n="signal.eyebrow">DOCUMENT INTELLIGENCE / WORKED EXAMPLE</p><h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1><p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p><div class="actions"><a class="button primary" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="button outline" href="#how" data-story-start data-i18n="hero.how">See how it works</a><button class="button plain" type="button" data-present data-i18n="hero.present">Present</button></div></div>
+      <div class="hero-preview" aria-hidden="true" data-preview></div>
+    </section>
+    <section class="hero" id="how" data-i18n-attr="aria-label:story.label" aria-label="How an answer is built"><div class="hero-pin"><div class="story" data-story><div class="story-top"><span data-i18n="signal.worked">WORKED EXAMPLE</span><span data-i18n="signal.unscored">Illustrative ranks and reranker scores; not calibrated confidence.</span></div><div class="steps" role="group" data-i18n-attr="aria-label:story.label"><div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div class="step-row"><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title">01</button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title">02</button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title">03</button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title">04</button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title">05</button></div></div><div class="phase"><p data-i18n="story.phase2">Answering a question</p><div class="step-row"><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title">06</button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title">07</button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title">08</button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title">09</button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title">10</button></div></div></div><div class="captions" aria-live="polite"><article data-step="0"><h2 data-i18n="story.label">How an answer is built</h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article><article data-step="1"><h2 data-i18n="story.s1.title">Upload</h2><p data-i18n="story.s1.text"></p></article><article data-step="2"><h2 data-i18n="story.s2.title">Split</h2><p data-i18n="story.s2.text"></p></article><article data-step="3"><h2 data-i18n="story.s3.title">Embed</h2><p data-i18n="story.s3.text"></p></article><article data-step="4"><h2 data-i18n="story.s4.title">Index</h2><p data-i18n="story.s4.text"></p></article><article data-step="5"><h2 data-i18n="story.s5.title">Link</h2><p data-i18n="story.s5.text"></p></article><article data-step="6"><h2 data-i18n="story.s6.title">Ask</h2><p data-i18n="story.s6.text"></p></article><article data-step="7"><h2 data-i18n="story.s7.title">Search</h2><p data-i18n="story.s7.text"></p></article><article data-step="8"><h2 data-i18n="story.s8.title">Expand</h2><p data-i18n="story.s8.text"></p></article><article data-step="9"><h2 data-i18n="story.s9.title">Rerank</h2><p data-i18n="story.s9.text"></p></article><article data-step="10"><h2 data-i18n="story.s10.title">Answer</h2><p data-i18n="story.s10.text"></p></article></div></div><div class="hero-art" role="img" data-i18n-attr="aria-label:story.art"><div id="story-stage" class="signal-stage" aria-hidden="true"></div></div><div class="present-bar"><span class="present-label" data-i18n="signal.present">SIGNAL WALKTHROUGH</span><span data-present-count></span><button type="button" data-present-prev data-i18n-attr="aria-label:present.prev">←</button><button type="button" data-present-next data-i18n-attr="aria-label:present.next">→</button><button type="button" data-present-exit data-i18n-attr="aria-label:present.exit">×</button></div></div></section>
+    <section class="modes-section" id="modes" aria-labelledby="modes-title"><div class="section-head"><p class="eyebrow" data-i18n="signal.modes-kicker">CHOOSE A RETRIEVAL PATH</p><h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2><p data-i18n="modes.lede"></p></div><div class="mode-grid"><article><span>01 / SEMANTIC + KEYWORD + GRAPH</span><h3>GraphRAG</h3><p data-i18n="modes.graphrag"></p></article><article><span>02 / SEMANTIC + KEYWORD + RERANK</span><h3 data-i18n="modes.hybrid_rerank.name"></h3><p data-i18n="modes.hybrid_rerank"></p></article><article><span>03 / SEMANTIC + KEYWORD</span><h3 data-i18n="modes.hybrid.name"></h3><p data-i18n="modes.hybrid"></p></article><article><span>04 / SEMANTIC</span><h3 data-i18n="modes.dense.name"></h3><p data-i18n="modes.dense"></p></article><article><span>05 / KEYWORD</span><h3 data-i18n="modes.sparse.name"></h3><p data-i18n="modes.sparse"></p></article><article><span>06 / BASELINE</span><h3 data-i18n="modes.llm.name"></h3><p data-i18n="modes.llm"></p></article></div></section>
+    <section class="closing" aria-labelledby="cta-title"><p class="eyebrow" data-i18n="signal.close-kicker">TRACE THE ANSWER BACK</p><h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2><a class="button primary" href="/#workspace" data-i18n="hero.open">Open workspace</a></section>
+  </main><footer><span>RAGIFY / DATA SIGNAL</span><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span></footer>
+</body></html>
diff --git a/RAG/CODE/frontend/variants/codex-data-signal/style.css b/RAG/CODE/frontend/variants/codex-data-signal/style.css
new file mode 100644
index 0000000..3924daf
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-data-signal/style.css
@@ -0,0 +1,81 @@
+:root{font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#eaf2fc;background:#0c1422;--ink:#0d1c30;--muted:#a7b8ca;--line:#314358;--cyan:#6ce7df;--amber:#ffd17c;--violet:#b9a2ff}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-width:320px}button,a{font:inherit}a{color:inherit;text-decoration:none}button{cursor:pointer}a:focus-visible,button:focus-visible{outline:3px solid #ffd17c;outline-offset:4px}.skip{position:absolute;top:-100px;left:12px;z-index:100;background:#fff;color:#111;padding:10px}.skip:focus{top:10px}.site-header{height:76px;display:flex;align-items:center;justify-content:space-between;gap:22px;padding:0 clamp(20px,4vw,72px);border-bottom:1px solid var(--line);position:relative;z-index:2;background:#0d1726}.brand{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:850;letter-spacing:.035em;white-space:nowrap}.brand-mark{width:30px;height:30px;color:var(--cyan)}.brand small{font-size:10px;color:var(--muted);font-weight:650;letter-spacing:.13em}.site-header nav{display:flex;gap:28px;color:#cfdeee;font-size:13px}.site-header nav a:hover{color:var(--cyan)}.header-end,.lang-switch{display:flex;align-items:center;gap:10px}.lang-switch{border:1px solid var(--line);padding:3px}.lang-switch button{border:0;background:transparent;color:#c1cedc;font-size:11px;font-weight:800;padding:6px 8px}.lang-switch button[aria-pressed=true]{color:#081723;background:var(--cyan)}.small-cta,.button{font-weight:800;letter-spacing:.01em}.small-cta{font-size:12px;padding:11px 15px;background:#e8f9fc;color:var(--ink)}.lead{min-height:calc(100svh - 76px);display:grid;grid-template-columns:minmax(0,1fr) minmax(360px,.9fr);gap:clamp(30px,5vw,90px);align-items:center;max-width:1540px;margin:auto;padding:70px clamp(22px,5vw,80px) 80px}.eyebrow{font:800 11px ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.16em;color:var(--cyan)}h1,h2,h3,p{margin-top:0}h1{font-size:clamp(48px,5.5vw,92px);line-height:1.02;letter-spacing:-.07em;max-width:850px;margin:24px 0 28px}h1::first-line{color:#fff}.lede{font-size:clamp(17px,1.35vw,22px);line-height:1.55;color:#bdcedf;max-width:650px}.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:35px}.button{display:inline-flex;align-items:center;justify-content:center;min-height:49px;padding:12px 18px;border:1px solid transparent;font-size:13px}.primary{background:var(--cyan);color:#08212a}.outline{border-color:#667e96;color:#ecf5fd;background:transparent}.plain{border-color:transparent;background:transparent;color:#c8d9eb}.button:hover,.small-cta:hover{filter:brightness(1.13)}.hero-preview{border:1px solid #4b6279;box-shadow:22px 26px 0 #101f31,0 28px 80px #020914aa;background:#16273a;min-height:460px;padding:20px;transform:rotate(1.5deg);overflow:hidden}.preview-top{display:flex;justify-content:space-between;border-bottom:1px solid #435970;padding-bottom:14px;font:700 11px ui-monospace,monospace;letter-spacing:.1em}.live-dot{color:var(--cyan)}.preview-query{font-size:clamp(20px,2vw,31px);font-weight:700;line-height:1.2;margin:30px 0;min-height:75px}.preview-cols{display:grid;grid-template-columns:1fr 1fr;gap:12px}.preview-cols>div{border:1px solid #3e526b;padding:14px;min-width:0}.preview-cols b,.preview-out span{display:block;font:700 10px ui-monospace,monospace;color:#b9c9da;letter-spacing:.08em;margin-bottom:19px}.preview-cols span{display:flex;align-items:center;gap:10px;font:700 12px ui-monospace,monospace;margin:13px 0}.preview-cols i{display:block;height:6px;background:var(--cyan);max-width:calc(100% - 35px)}.preview-cols>div:nth-child(2) i{background:var(--amber)}.preview-out{margin-top:16px;border-top:1px solid #4d657a;padding-top:20px}.preview-out strong{font:800 24px ui-monospace,monospace;color:#fff}.preview-out em{display:block;margin-top:10px;font:700 12px ui-monospace,monospace;color:var(--cyan);font-style:normal}
+.hero{height:1000vh;position:relative;background:#edf3f7;color:var(--ink)}.hero-pin{position:sticky;top:0;height:100svh;min-height:600px;display:grid;grid-template-columns:minmax(340px,36%) minmax(0,1fr);grid-template-rows:1fr;gap:0;overflow:hidden}.story{display:flex;flex-direction:column;padding:clamp(22px,3vw,45px);background:#dce8ef;border-right:1px solid #a8bbc9;min-height:0}.story-top{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;font:800 10px ui-monospace,monospace;letter-spacing:.08em;color:#365065;padding-bottom:16px;border-bottom:1px solid #9eb3c0}.story-top span:last-child{font-weight:600;letter-spacing:0;text-transform:none;max-width:290px}.steps{margin-top:clamp(20px,3vh,40px);display:grid;gap:14px}.phase p{font:800 11px ui-monospace,monospace;letter-spacing:.06em;color:#43586c;margin-bottom:8px}.step-row{display:flex;gap:6px}.steps button{border:1px solid #a9bcc8;background:#f2f6f8;color:#294159;font:800 11px ui-monospace,monospace;min-width:38px;height:35px}.steps button.done{background:#b7d9d8}.steps button[aria-current=step]{background:#102238;color:white;border-color:#102238}.captions{margin:auto 0;display:grid;align-items:center;min-height:210px}.captions article{display:none;grid-area:1/1}.captions article.active{display:block}.captions h2{font-size:clamp(34px,3.4vw,64px);letter-spacing:-.055em;margin-bottom:18px;line-height:1}.captions p{font-size:clamp(14px,1.18vw,19px);line-height:1.5;color:#3c5266;max-width:540px}.hero-art{padding:clamp(18px,3vw,44px);min-height:0;display:flex;align-items:stretch}.signal-stage{--play:1;width:100%;min-width:0;display:flex;flex-direction:column;gap:16px;background:#fff;border:1px solid #bbccd7;box-shadow:0 14px 32px #29425c19;padding:clamp(14px,2vw,30px);overflow:hidden}.scene-heading{display:flex;justify-content:space-between;gap:12px;align-items:center;padding-bottom:13px;border-bottom:1px solid #cad7df;font:800 12px ui-monospace,monospace;letter-spacing:.08em;color:#19344c}.scene-heading small{font:600 11px ui-monospace,monospace;letter-spacing:0;color:#526c80;text-align:right;max-width:50%}.doc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;flex:1;align-items:stretch;min-height:0}.doc-card{display:flex;flex-direction:column;justify-content:space-between;gap:12px;border:1px solid #afc3cf;border-top:5px solid #3ebdb7;background:#f7fbfc;padding:22px;min-width:0;opacity:clamp(0,calc((var(--play) - var(--delay,0))*3),1);transform:translateY(calc((1 - var(--play))*20px))}.doc-card:nth-child(2){border-top-color:#a48ae8}.doc-card:nth-child(3){border-top-color:#e7ad4d}.doc-card span,.doc-card small{font:800 11px ui-monospace,monospace;color:#426073}.doc-card strong{font-size:clamp(16px,2vw,27px);line-height:1.15;overflow-wrap:anywhere}.signal-flow{display:flex;align-items:center;justify-content:space-between;gap:7px;border-top:1px solid #cbd8df;padding-top:16px;font:700 11px ui-monospace,monospace;color:#3b5d6f}.signal-flow b{color:#078f89}.ocr-strip,.index-note,.confidence{background:#e8f7f5;border-left:4px solid #1faaa4;padding:14px 17px;color:#25465b;font-size:13px}.ocr-strip{display:flex;gap:15px}.ocr-strip b{font:800 12px ui-monospace,monospace}.passage-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));gap:8px;flex:1;min-height:0}.mini-passage{display:flex;flex-direction:column;gap:4px;border:1px solid #c8d6df;background:#f9fbfc;padding:9px;min-width:0;overflow:hidden;opacity:clamp(0,calc((var(--play) - var(--delay))*6),1)}.mini-passage b,.passage-tag{font:900 12px ui-monospace,monospace;color:#006f75}.mini-passage span{font-size:11px;line-height:1.3;overflow:hidden}.mini-passage small{font:600 9px ui-monospace,monospace;color:#587083;margin-top:auto;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.plot{position:relative;flex:1;min-height:0;border:1px solid #bccdd8;background:linear-gradient(90deg,transparent 49.8%,#dbe6ed 50%,transparent 50.2%),linear-gradient(transparent 49.8%,#dbe6ed 50%,transparent 50.2%),#f8fbfd}.plot-label{position:absolute;top:16px;left:18px;font:800 11px ui-monospace,monospace;color:#506a7c}.point{position:absolute;border:1px solid #147e81;border-radius:100%;width:34px;height:34px;display:grid;place-items:center;background:#d2f5f0;color:#005e67;font:800 10px ui-monospace,monospace;opacity:clamp(0,calc((var(--play) - var(--delay))*6),1);transform:scale(clamp(.5,var(--play),1))}.point:nth-of-type(3n){background:#eee5ff;border-color:#8063bd;color:#513c86}.point:nth-of-type(3n + 1){background:#fff1d5;border-color:#c38a31;color:#765017}.plot-key{position:absolute;bottom:12px;left:14px;right:14px;display:flex;flex-wrap:wrap;gap:14px;font:700 10px ui-monospace,monospace;color:#4c6476}.plot-key span{display:flex;gap:5px;align-items:center}.topic{width:9px;height:9px;border-radius:50%;background:#38beb5}.topic.t1{background:#9c82da}.topic.t2{background:#e4aa48}.dual-index,.tri-rank{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px;flex:1;min-height:0}.tri-rank{grid-template-columns:repeat(3,minmax(0,1fr))}.rail{min-width:0;border:1px solid #c5d4dd;background:#f8fafb;padding:14px;overflow:hidden}.rail h3{font:800 11px ui-monospace,monospace;letter-spacing:.045em;margin-bottom:14px;color:#315569}.rail.semantic{border-top:4px solid #20b7ae}.rail.keyword{border-top:4px solid #dc9e35}.rail.fused,.rail.reranked{border-top:4px solid #8069cf}.rank-row{display:grid;grid-template-columns:24px 32px 1fr;gap:7px;align-items:center;padding:8px 0;border-top:1px solid #d5e0e7;min-width:0;opacity:clamp(0,calc((var(--play) - var(--delay))*5),1);transform:translateX(calc((1 - var(--play))*14px))}.rank-row b{font:800 10px ui-monospace,monospace;color:#668092}.rank-row span{font:800 12px ui-monospace,monospace;color:#183751}.rank-row i{height:5px;background:#3bbeb6;width:calc(80% - var(--row)*11%)}.keyword .rank-row i{background:#dba24d}.fused .rank-row i,.reranked .rank-row i{background:#9680dc}.rank-row small{grid-column:2/4;color:#547084;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:10px}.index-note{font:700 12px ui-monospace,monospace}.graph-path{display:flex;align-items:center;justify-content:center;gap:8px;flex:1;min-height:0}.graph-node{position:relative;border:1px solid #89b6b5;background:#e3f7f4;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:12px;min-width:0;flex:1;min-height:100px;opacity:clamp(0,calc((var(--play) - var(--delay))*5),1)}.graph-node:last-child{border-color:#bc8a4a;background:#fff0d2}.graph-node small{font:800 10px ui-monospace,monospace;color:#476b70;margin-bottom:9px}.graph-node strong{font-size:clamp(12px,1.3vw,19px);overflow-wrap:anywhere}.connector{position:absolute;left:100%;top:42%;width:15px;font-size:22px;color:#1e7483;z-index:1}.graph-fact{max-width:580px;align-self:center}.evidence-card{border:1px solid #bbcad5;background:#f8fbfc;padding:15px;display:flex;flex-direction:column;gap:8px;color:#21384d}.evidence-card small{font:650 10px ui-monospace,monospace;color:#536b7d}.passage-copy{font-size:14px;line-height:1.4}.query-card{display:flex;flex-direction:column;gap:16px;border:1px solid #78bcb9;background:#e9f8f7;padding:24px;min-height:170px}.query-card span,.query-card small{font:800 11px ui-monospace,monospace;color:#365e68}.query-card strong{font-size:clamp(18px,2.4vw,33px);line-height:1.2}.query-card small{font-weight:600}.plot.compact{min-height:140px;display:flex;align-items:center;justify-content:center;gap:28px}.query-point,.query-node{display:grid;place-items:center;width:55px;height:55px;border-radius:50%;background:#d1f0ed;border:1px solid #49aaa8;font:800 12px ui-monospace,monospace;opacity:clamp(0,calc((var(--play) - var(--delay))*5),1)}.query-node{background:#162f45;border-color:#162f45;color:white}.graph-path.small{flex:0 0 auto;min-height:105px}.graph-path.small .graph-node{min-height:85px}.expand-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex:1;min-height:0}.new-evidence{border:1px solid #d5b36c;background:#fff8e9;padding:17px;display:flex;flex-direction:column;gap:13px;opacity:clamp(0,calc((var(--play) - .45)*3),1)}.new-evidence>span{font:800 11px ui-monospace,monospace;color:#76531d}.rerank-compare{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex:1;min-height:0}.rerank-compare>div{min-height:0;display:flex}.rerank-compare .rail{width:100%}.before-rank{opacity:clamp(.3,calc(1 - (var(--play) - .48)*1.5),1)}.after-rank{opacity:clamp(0,calc((var(--play) - .2)*2.5),1)}.score-line{display:flex;flex-wrap:wrap;gap:6px}.score{font:700 10px ui-monospace,monospace;padding:5px 8px;background:#e1f5f0;color:#075f5d}.score.drop{background:#e9edf0;color:#536778}.confidence{font:650 11px ui-monospace,monospace;padding:8px 12px;margin:0}.answer-layout{display:grid;grid-template-columns:1.2fr 1fr;gap:15px;flex:1;min-height:0}.answer-card{border:1px solid #b9cad5;padding:20px;background:#f7fafc;opacity:clamp(0,calc(var(--play)*2),1)}.answer-card small,.source-card>span{font:800 11px ui-monospace,monospace;color:#4b697b}.answer-card p{font-size:clamp(16px,1.5vw,24px);line-height:1.5;margin:18px 0}.citation{background:#fff0b6;color:#573900;font:800 .7em ui-monospace,monospace;padding:2px 4px;margin-left:3px}.source-card{border:2px solid #d5a545;background:#fff9e9;padding:20px;display:flex;flex-direction:column;gap:18px;opacity:clamp(0,calc((var(--play) - .45)*3),1)}.source-card .evidence-card{flex:1;background:#fff}.source-footer{display:flex;flex-wrap:wrap;gap:8px;font:700 10px ui-monospace,monospace;color:#355364}.source-footer span{border:1px solid #c9d6de;padding:6px}.present-bar{display:none}
+.modes-section{max-width:1540px;margin:auto;padding:110px clamp(22px,5vw,80px)}.section-head{max-width:760px}.section-head h2,.closing h2{font-size:clamp(44px,5vw,76px);letter-spacing:-.06em;line-height:1.03;margin:20px 0}.section-head>p:last-child{color:#b6cadc;font-size:17px;line-height:1.6}.mode-grid{margin-top:50px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:#34475b;border:1px solid #34475b}.mode-grid article{padding:30px;min-height:210px;background:#142338}.mode-grid article:hover{background:#1b3048}.mode-grid span{font:800 10px ui-monospace,monospace;letter-spacing:.08em;color:var(--cyan)}.mode-grid h3{font-size:24px;margin:31px 0 12px}.mode-grid p{font-size:14px;line-height:1.5;color:#b5cadd}.closing{text-align:center;background:#192b3e;padding:95px 24px 105px}.closing h2{max-width:850px;margin:20px auto 30px}footer{display:flex;justify-content:space-between;gap:15px;padding:30px clamp(20px,5vw,80px);color:#9eb5c6;font-size:12px}
+body.presenting{overflow:hidden}body.presenting .site-header{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100%;height:100dvh;min-height:0;background:#e7eef3;grid-template-columns:minmax(290px,30%) minmax(0,1fr);padding-bottom:60px}body.presenting .story{padding:clamp(16px,2.5vw,38px)}body.presenting .captions h2{font-size:clamp(36px,3.4vw,62px)}body.presenting .present-bar{position:absolute;bottom:0;left:0;right:0;height:60px;display:flex;align-items:center;justify-content:flex-end;gap:8px;background:#102238;color:white;padding:8px 22px}body.presenting .present-label{margin-right:auto;font:800 11px ui-monospace,monospace;letter-spacing:.1em;color:#a9c4d4}body.presenting [data-present-count]{font:800 12px ui-monospace,monospace;margin-right:12px;min-width:55px}body.presenting .present-bar button{background:#274159;border:1px solid #56758a;color:white;width:42px;height:40px;font-size:22px}
+@media(max-width:850px){.site-header nav{display:none}.lead{grid-template-columns:1fr;padding-top:65px}.hero-preview{max-width:650px;width:100%;min-height:340px}.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);min-height:0}.story{padding:15px 20px 8px}.story-top{padding-bottom:8px}.steps{margin-top:10px;grid-template-columns:1fr 1fr;gap:12px}.captions{min-height:0;margin:12px 0}.captions h2{font-size:28px;margin:0 0 5px}.captions p{font-size:13px;line-height:1.32;margin:0}.hero-art{padding:8px 16px 18px;min-height:0}.signal-stage{gap:7px;padding:12px}.scene-heading{padding-bottom:7px}.mode-grid{grid-template-columns:repeat(2,1fr)}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding-bottom:54px}body.presenting .story{padding:10px 18px}body.presenting .captions h2{font-size:27px}body.presenting .present-bar{height:54px}}
+@media(max-width:520px){.site-header{height:62px;padding:0 16px}.brand{font-size:16px}.brand small{display:none}.header-end{gap:5px}.small-cta{font-size:10px;padding:9px}.lead{padding:55px 20px 70px;gap:55px}.lead h1{font-size:clamp(43px,12vw,62px)}.hero-preview{padding:14px;transform:none;min-height:340px;box-shadow:10px 12px 0 #101f31}.preview-query{font-size:20px;margin:18px 0}.preview-cols>div{padding:10px}.hero-pin{height:100dvh;min-height:0}.story{padding:9px 13px 4px}.story-top{font-size:8px}.story-top span:last-child{max-width:180px}.steps{gap:5px;margin-top:6px}.phase p{font-size:8px;margin-bottom:4px}.step-row{gap:3px}.steps button{min-width:0;width:30px;height:29px;font-size:9px}.captions{margin:8px 0}.captions h2{font-size:24px}.captions p{font-size:11.5px;line-height:1.25}.hero-art{padding:5px 9px 9px}.signal-stage{padding:8px;gap:5px}.scene-heading{font-size:9px}.scene-heading small{font-size:9px}.doc-grid{gap:5px}.doc-card{padding:8px;gap:3px}.doc-card strong{font-size:12px}.doc-card small,.doc-card span{font-size:8px}.signal-flow{font-size:8px;gap:2px;padding-top:6px}.passage-grid{gap:3px}.mini-passage{padding:3px;gap:1px}.mini-passage b{font-size:9px}.mini-passage span{font-size:8px;line-height:1.14}.mini-passage small{font-size:7px}.rail{padding:6px}.rail h3{font-size:8px;margin-bottom:4px}.rank-row{grid-template-columns:15px 25px 1fr;gap:2px;padding:4px 0}.rank-row b,.rank-row span,.rank-row small{font-size:8px}.tri-rank{gap:4px}.rank-row small{display:none}.plot-key{font-size:8px;gap:4px}.point{width:25px;height:25px;font-size:8px}.graph-path{gap:3px}.graph-node{padding:3px;min-height:65px}.graph-node small{font-size:7px;margin-bottom:4px}.graph-node strong{font-size:9px}.connector{font-size:12px;width:8px}.graph-path.small .graph-node{min-height:55px}.evidence-card{padding:7px;gap:4px}.evidence-card small{font-size:8px}.passage-copy{font-size:10px;line-height:1.25}.query-card{min-height:100px;padding:10px;gap:8px}.query-card strong{font-size:16px}.query-card small{font-size:8px}.plot.compact{min-height:80px}.query-point,.query-node{width:34px;height:34px;font-size:9px}.index-note,.ocr-strip{padding:6px;font-size:9px}.expand-grid{gap:5px}.new-evidence{padding:6px;gap:5px}.new-evidence>span{font-size:8px}.rerank-compare{gap:5px}.score-line{gap:2px}.score{font-size:8px;padding:2px 4px}.confidence{font-size:8px;padding:4px}.answer-layout{gap:5px}.answer-card,.source-card{padding:8px}.answer-card small,.source-card>span{font-size:8px}.answer-card p{font-size:11px;line-height:1.32;margin:9px 0}.source-footer{gap:2px}.source-footer span{font-size:7px;padding:3px}.mode-grid{grid-template-columns:1fr}.modes-section{padding:75px 20px}.mode-grid article{min-height:0}.closing{padding:70px 20px}footer{flex-direction:column}body.presenting .story{padding:8px 12px}body.presenting .captions h2{font-size:23px}body.presenting .present-label{font-size:8px}body.presenting .present-bar{padding:6px 9px;gap:5px}body.presenting .present-bar button{width:35px;height:35px}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}.hero-pin.reduced{position:sticky}}
+
+/* The signal board keeps one physical tile per passage across all ten stages. */
+.signal-stage{position:relative;display:block;background:#102339;border-color:#34556a;color:#f5fbff;isolation:isolate}
+.board-grid{position:absolute;inset:0;background:linear-gradient(#29445c55 1px,transparent 1px),linear-gradient(90deg,#29445c55 1px,transparent 1px);background-size:10% 10%;opacity:.48}
+.board-title{position:absolute;z-index:4;top:24px;left:24px;right:24px;padding:0 0 15px;border-bottom:1px solid #537087;font:800 16px ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.12em;color:#b9f2ed}
+.board-overlay,.passage-field{position:absolute;inset:70px 22px 18px}
+.board-overlay{z-index:1;pointer-events:none}
+.passage-field{z-index:3;pointer-events:none}
+.passage-object{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:center;width:64px;height:58px;border:2px solid #4bb5b0;background:#d5f7f2;color:#073f4b;box-shadow:6px 7px 0 #061827;will-change:left,top,opacity,transform}
+.passage-object[data-doc="1"]{border-color:#a78de6;background:#f0e9ff;color:#483379}
+.passage-object[data-doc="2"]{border-color:#e3af61;background:#fff0d5;color:#6c4b17}
+.passage-object.winner{border-color:#f2cb72;background:#fff0bd;color:#4c3508;box-shadow:0 0 0 4px #f4ca7244,6px 7px 0 #061827}
+.passage-object b{font:900 17px ui-monospace,SFMono-Regular,Consolas,monospace}
+.passage-object small{font:700 12px ui-monospace,SFMono-Regular,Consolas,monospace}
+.document-shapes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4%;height:75%;padding-top:6%;align-items:stretch}
+.document-shape{position:relative;display:flex;flex-direction:column;justify-content:space-between;min-width:0;padding:20px;background:#e7f5f6;border:2px solid #5bb9b5;color:#143a4c;box-shadow:10px 10px 0 #061827;transform:translateY(calc((1 - var(--play))*35px));opacity:clamp(0,calc(var(--play)*3),1)}
+.document-shape:nth-child(2){background:#f0eaff;border-color:#a995e1}.document-shape:nth-child(3){background:#fff0d9;border-color:#d9ab63}
+.document-shape i{height:29%;background:repeating-linear-gradient(0deg,#89adb8 0 2px,transparent 2px 13px);opacity:.5}
+.document-shape span{font:800 12px ui-monospace,monospace}
+.document-shape b{font-size:clamp(15px,1.5vw,23px);line-height:1.16;overflow-wrap:anywhere}
+.document-shape em{font:800 12px ui-monospace,monospace;font-style:normal;color:#075d68}
+.document-bands{display:grid;grid-template-columns:repeat(3,1fr);gap:3%;height:70%;padding-top:8%;opacity:.4}
+.document-bands span{border:2px dashed #84a6b9;background:#26465d}
+.document-bands span:nth-child(2){border-color:#a58fe0}.document-bands span:nth-child(3){border-color:#daa961}
+.source-sheet{background:#f9f4e7;color:#1b3445;border-left:6px solid #e9bc61;padding:15px 20px;box-shadow:8px 8px 0 #061827}
+.source-sheet b{display:block;font:800 12px ui-monospace,monospace;color:#614b26;overflow-wrap:anywhere}
+.source-sheet p{font-size:15px;line-height:1.36;margin:8px 0 0}
+.signal-stage[data-step="2"] .source-sheet{position:absolute;bottom:0;left:8%;width:84%;max-height:24%;overflow:hidden;opacity:clamp(0,calc((var(--play) - .45)*3),1)}
+.cluster-fields{display:grid;grid-template-columns:repeat(3,1fr);gap:3%;height:80%;padding:6% 1%}
+.cluster-field{border:2px dashed #4cafb1;background:#1c4e5b66;border-radius:45%;text-align:center;padding:18px 5px}
+.cluster-field.c1{border-color:#a58ad8;background:#62488744}.cluster-field.c2{border-color:#e0ad5e;background:#77522e44}
+.cluster-field span{font:800 12px ui-monospace,monospace;color:#fff}
+.vector-note{position:absolute;bottom:2%;right:3%;font:700 12px ui-monospace,monospace;color:#9ddbd8}
+.index-panels{display:grid;grid-template-columns:1fr 1fr;gap:8%;height:85%;padding-top:9%}
+.index-panels>div{border:2px solid #48bdb6;background:#1c566155;padding:20px;position:relative}
+.index-panels>div:nth-child(2){border-color:#e3b163;background:#674c2a55}
+.index-panels b{font:800 15px ui-monospace,monospace;color:#fff}
+.index-panels i{position:absolute;left:24px;right:24px;top:28%;bottom:15%;background:repeating-linear-gradient(0deg,transparent 0 16%,#7cc8c355 16% 17%)}
+.path-line{display:flex;align-items:center;justify-content:space-around;gap:2%;height:45%;border-bottom:3px solid #77d4cc}
+.path-line span{font:800 13px ui-monospace,monospace;background:#d7f5f1;color:#124a54;padding:9px;text-align:center}
+.question-shape{position:absolute;left:9%;top:10%;right:9%;padding:20px;background:#e4f7f3;border:2px solid #71cfc6;color:#123b4a;box-shadow:9px 9px 0 #071a2d;transform:translateY(calc((1 - var(--play))*30px))}
+.question-shape small{display:block;font:800 12px ui-monospace,monospace;color:#28616c;margin-bottom:10px}
+.question-shape strong{font-size:clamp(18px,1.9vw,29px);line-height:1.2}
+.query-beam{position:absolute;top:54%;left:18%;right:18%;height:3px;background:#a5f1df;box-shadow:0 0 22px 8px #68ead07a;transform:scaleX(var(--play));transform-origin:left}
+.signal-lanes{position:absolute;top:7%;left:3%;right:3%;display:flex;flex-direction:column;gap:8px}
+.signal-lane{display:flex;align-items:center;gap:14px;min-height:47px;border:1px solid #4b7086;background:#183a50;padding:8px 14px;font:700 13px ui-monospace,monospace;color:#d7eef1}
+.signal-lane:nth-child(1){border-left:5px solid #56d2c5}.signal-lane:nth-child(2){border-left:5px solid #e3b163}.signal-lane:nth-child(3){border-left:5px solid #b29bed}
+.signal-lane strong{min-width:140px;color:#fff;font-size:12px}
+.signal-lane span{white-space:normal;line-height:1.4}
+.signal-stage[data-step="7"] .signal-lanes{transform:translateY(calc((1 - var(--play))*-25px));opacity:clamp(0,calc(var(--play)*3),1)}
+.graph-add{position:absolute;top:31%;left:11%;right:11%;opacity:clamp(0,calc((var(--play) - .35)*3),1)}
+.graph-add>b{display:block;color:#ffe1a1;font:800 13px ui-monospace,monospace;margin-bottom:12px}
+.graph-add .source-sheet{padding:12px 16px}
+.score-tags{position:absolute;top:32%;left:4%;right:4%;display:flex;justify-content:space-around;gap:6px}
+.score-tags span{background:#fff0c4;color:#523c13;padding:8px;font:800 12px ui-monospace,monospace;text-align:center;opacity:clamp(0,calc((var(--play) - .3)*3),1)}
+.score-note{position:absolute;bottom:1%;left:4%;right:4%;font:700 12px ui-monospace,monospace;color:#bdd4de}
+.answer-sheet{position:absolute;top:3%;left:2%;right:2%;padding:14px 20px;background:#f5fafb;color:#142d3f;border:2px solid #6fbfbb;opacity:clamp(0,calc(var(--play)*3),1)}
+.answer-sheet small{font:800 12px ui-monospace,monospace;color:#476477}
+.answer-sheet p{font-size:clamp(15px,1.3vw,21px);line-height:1.35;margin:12px 0 0}
+.answer-sheet b{font:800 .8em ui-monospace,monospace;background:#ffe49a;color:#513912;margin-left:4px}
+.source-reveal{position:absolute;top:40%;left:4%;right:4%;opacity:clamp(0,calc((var(--play) - .35)*3),1)}
+.source-reveal>span{display:block;color:#ffdc8d;font:800 12px ui-monospace,monospace;margin-bottom:8px}
+.source-reveal .source-sheet{padding:9px 14px}
+.source-reveal .source-sheet p{font-size:15px;margin-top:4px}
+.source-reveal{top:44%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
+.source-reveal>div{min-width:0}
+.source-reveal>div>span{display:block;color:#ffdc8d;font:800 12px ui-monospace,monospace;margin-bottom:8px}
+.source-reveal .source-sheet{height:100%;min-width:0}
+.source-reveal{pointer-events:auto}
+body.presenting .signal-stage{background:#102339;box-shadow:none}
+@media(max-width:850px){.board-title{top:10px;left:12px;right:12px;font-size:12px;padding-bottom:7px}.board-overlay,.passage-field{inset:36px 8px 8px}.passage-object{width:46px;height:38px;box-shadow:3px 4px 0 #061827}.passage-object b{font-size:13px}.passage-object small{font-size:11px}.document-shape{padding:10px}.document-shape b{font-size:12px}.document-shape span,.document-shape em{font-size:11px}.source-sheet{padding:7px 10px}.source-sheet b{font-size:11px}.source-sheet p{font-size:15px}.cluster-field span,.index-panels b{font-size:11px}.signal-lane{min-height:36px;padding:4px 6px;gap:5px;font-size:11px}.signal-lane strong{min-width:88px;font-size:11px}.score-tags span,.score-note{font-size:11px}.answer-sheet{padding:7px 10px}.answer-sheet small{font-size:11px}.answer-sheet p{font-size:15px;margin-top:5px}.source-reveal .source-sheet p{font-size:15px}.question-shape{padding:10px}.question-shape small{font-size:11px}.question-shape strong{font-size:16px}.path-line span{font-size:11px;padding:4px}}
+@media(max-width:520px){.document-shapes{gap:2%;padding-top:4%;height:72%}.document-shape b{font-size:11px}.document-shape i{height:20%}.signal-stage[data-step="2"] .source-sheet{left:2%;width:96%;max-height:28%}.source-sheet b{font-size:11px}.source-sheet p{font-size:15px;line-height:1.2}.cluster-field{padding:7px 3px}.cluster-field span{font-size:11px}.index-panels{gap:3%;padding-top:7%}.index-panels>div{padding:8px}.path-line span{font-size:11px;max-width:31%;overflow-wrap:anywhere}.signal-lane strong{min-width:68px}.signal-lane{font-size:11px}.signal-stage[data-step="8"] .signal-lanes{top:1%}.graph-add{top:23%;left:2%;right:2%}.graph-add>b{font-size:11px;margin-bottom:5px}.graph-add .source-sheet{padding:6px 8px}.graph-add .source-sheet p{font-size:15px}.score-tags{top:29%;gap:2px}.score-tags span{font-size:11px;padding:3px}.answer-sheet{top:0}.answer-sheet p{font-size:15px;line-height:1.18}.source-reveal{top:50%;left:1%;right:1%}.source-reveal .source-sheet p{font-size:15px}.source-reveal .source-sheet{padding:5px 7px}.passage-object{width:34px;height:32px}.passage-object b{font-size:11px}.passage-object small{font-size:11px}}
+@media(max-width:520px){.source-reveal{top:35%;bottom:12%;display:flex;flex-direction:column;gap:3px;overflow:auto}.source-reveal>div{flex:1;min-height:0;display:grid;grid-template-columns:34px 1fr;gap:4px}.source-reveal>div>span{font-size:11px;overflow-wrap:anywhere}.source-reveal>div>span small{display:none}.source-reveal .source-sheet{padding:3px 5px;overflow:auto}.source-reveal .source-sheet b{font-size:11px}.source-reveal .source-sheet p{font-size:15px;line-height:1.12;margin:2px 0}.answer-sheet p{font-size:15px;line-height:1.13}}
+@media(prefers-reduced-motion:reduce){.passage-object,.document-shape,.question-shape,.query-beam,.signal-lanes{transition:none!important}}
diff --git a/RAG/CODE/frontend/variants/codex-data-signal/variant.mjs b/RAG/CODE/frontend/variants/codex-data-signal/variant.mjs
new file mode 100644
index 0000000..ad30d36
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-data-signal/variant.mjs
@@ -0,0 +1,163 @@
+import { initStory, example, PATH, RERANK } from '../../js/story.mjs';
+import { addStrings, applyI18n, getLang, mountLangSwitch } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: {
+    'signal.skip': 'Skip to content', 'signal.eyebrow': 'DOCUMENT INTELLIGENCE / WORKED EXAMPLE',
+    'signal.worked': 'WORKED EXAMPLE', 'signal.unscored': 'Illustrative ranks and reranker scores; not calibrated confidence.',
+    'signal.present': 'SIGNAL WALKTHROUGH', 'signal.modes-kicker': 'CHOOSE A RETRIEVAL PATH',
+    'signal.close-kicker': 'TRACE THE ANSWER BACK',
+  },
+  fr: {
+    'signal.skip': 'Aller au contenu', 'signal.eyebrow': 'INTELLIGENCE DOCUMENTAIRE / EXEMPLE COMMENTÉ',
+    'signal.worked': 'EXEMPLE COMMENTÉ', 'signal.unscored': 'Rangs et scores de reclassement illustratifs ; ce ne sont pas des degrés de confiance calibrés.',
+    'signal.present': 'PARCOURS DES SIGNAUX', 'signal.modes-kicker': 'CHOISISSEZ UN PARCOURS DE RECHERCHE',
+    'signal.close-kicker': 'REMONTREZ DE LA RÉPONSE À LA SOURCE',
+  },
+});
+
+const LABEL = {
+  en: {
+    docs: 'SOURCE DOCUMENTS', split: 'PASSAGES + SOURCE PAGE', vector: 'MEANING SPACE',
+    indexes: 'TWO INDEXES', link: 'PASSAGE → ENTITIES → CLAUSE', ask: 'QUESTION IN THE SAME SPACE',
+    search: 'TWO SIGNALS → FUSION', expand: 'GRAPH ADDS THE MISSED CLAUSE',
+    rerank: 'CANDIDATES → NEW ORDER', answer: 'CITED ANSWER', semantic: 'SEMANTIC',
+    keyword: 'KEYWORD / BM25', fusion: 'FUSED', score: 'EXAMPLE RERANKER SCORES',
+    source: 'SOURCE PASSAGE', note: 'Scores are not calibrated confidence.', scan: 'SCAN → OCR',
+    page: 'p.', kept: 'KEPT', dropped: 'DROPPED', question: 'QUESTION',
+  },
+  fr: {
+    docs: 'DOCUMENTS SOURCES', split: 'PASSAGES + PAGE SOURCE', vector: 'ESPACE DU SENS',
+    indexes: 'DEUX INDEX', link: 'PASSAGE → ENTITÉS → CLAUSE', ask: 'QUESTION DANS LE MÊME ESPACE',
+    search: 'DEUX SIGNAUX → FUSION', expand: 'LE GRAPHE AJOUTE LA CLAUSE MANQUANTE',
+    rerank: 'CANDIDATS → NOUVEL ORDRE', answer: 'RÉPONSE CITÉE', semantic: 'SÉMANTIQUE',
+    keyword: 'LEXICAL / BM25', fusion: 'FUSIONNÉ', score: 'SCORES DU RECLASSEUR DANS CET EXEMPLE',
+    source: 'PASSAGE SOURCE', note: 'Ces scores ne sont pas une confiance calibrée.', scan: 'SCAN → OCR',
+    page: 'p.', kept: 'GARDÉS', dropped: 'ÉCARTÉS', question: 'QUESTION',
+  },
+};
+const esc = value => String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
+const id = i => `P${i + 1}`;
+const position = (x, y, visible = true) => ({ x, y, visible });
+const grid = (i, cols, x, y, dx, dy) => position(x + i % cols * dx, y + Math.floor(i / cols) * dy);
+
+// One position per passage at every step. The same twelve DOM nodes interpolate
+// between these coordinates; the story controller owns both scroll and Present time.
+function layout(stage, data) {
+  const items = Array.from({ length: 12 }, () => position(50, 50, false));
+  if (stage <= 1) return data.chunks.map(c => position(17 + c.doc * 33, 50, false));
+  if (stage === 2) return items.map((_, i) => position(17 + Math.floor(i / 4) * 33, 24 + i % 4 * 15));
+  if (stage === 3) return items.map((_, i) => grid(i % 4, 2, 11 + Math.floor(i / 4) * 33, 35, 12, 17));
+  if (stage === 4) return items.map((_, i) => {
+    const dense = data.dense.indexOf(i), sparse = data.sparseRank.indexOf(i);
+    if (dense >= 0) return position(24, 34 + dense * 17);
+    if (sparse >= 0) return position(75, 32 + sparse * 14);
+    return position(50, 80, false);
+  });
+  if (stage === 5) return items.map((_, i) => {
+    if (i === 1) return position(12, 58);
+    if (i === 6) return position(88, 58);
+    return position(50, 80, false);
+  });
+  if (stage === 6) return items.map((_, i) => {
+    const rank = data.dense.indexOf(i);
+    return rank < 0 ? position(50, 80, false) : position(32 + rank * 20, 62);
+  });
+  if (stage === 7) return items.map((_, i) => {
+    const rank = data.hybrid.indexOf(i);
+    return rank < 0 ? position(50, 80, false) : position(13 + rank * 18.5, 65);
+  });
+  if (stage === 8) return items.map((_, i) => {
+    const rank = data.fusion.indexOf(i);
+    return rank < 0 ? position(50, 80, false) : position(12 + rank * 15.2, 68);
+  });
+  if (stage === 9) return items.map((_, i) => {
+    const rank = RERANK.findIndex(([n]) => n === i);
+    return rank < 0 ? position(50, 80, false) : position(20 + rank * 30, 58, rank < 3);
+  });
+  return items.map((_, i) => {
+    const rank = data.kept.indexOf(i);
+    return rank < 0 ? position(50, 80, false) : position(19 + rank * 31, 94);
+  });
+}
+
+for (let stage = 0; stage <= 10; stage++) {
+  const positions = layout(stage, example('en'));
+  if (positions.length !== 12 || positions.some(({ x, y }) => !Number.isFinite(x) || !Number.isFinite(y))) {
+    throw new Error(`Invalid passage layout at step ${stage}`);
+  }
+}
+
+const board = document.querySelector('#story-stage');
+board.innerHTML = '<div class="board-grid" aria-hidden="true"></div><div class="board-title"></div><div class="board-overlay"></div><div class="passage-field"></div>';
+const title = board.querySelector('.board-title');
+const overlay = board.querySelector('.board-overlay');
+const field = board.querySelector('.passage-field');
+const passages = Array.from({ length: 12 }, (_, i) => {
+  const el = document.createElement('div');
+  el.className = 'passage-object';
+  el.innerHTML = `<b>${id(i)}</b><small></small>`;
+  field.append(el);
+  return el;
+});
+
+const source = (data, i, L) => `<div class="source-sheet"><b>${id(i)} · ${esc(data.text.docs[data.chunks[i].doc])} · ${L.page} ${data.chunks[i].page}</b><p>${esc(data.chunks[i].text)}</p></div>`;
+const line = (name, ranks) => `<div class="signal-lane"><strong>${name}</strong><span>${ranks.map(id).join(' &nbsp;→&nbsp; ')}</span></div>`;
+function backdrop(stage, data, L) {
+  switch (stage) {
+    case 0: case 1:
+      return `<div class="document-shapes">${data.text.docs.map((doc, n) => `<div class="document-shape"><i></i><span>${esc(data.text.kinds[n])}</span><b>${esc(doc)}</b>${n === 0 && stage === 1 ? `<em>${L.scan}</em>` : ''}</div>`).join('')}</div>`;
+    case 2: return `<div class="document-bands"><span></span><span></span><span></span></div>${source(data, 1, L)}`;
+    case 3: return `<div class="cluster-fields">${data.text.clusters.map((name, i) => `<div class="cluster-field c${i}"><span>${esc(name)}</span></div>`).join('')}</div><div class="vector-note">${esc(data.l.vector)}</div>`;
+    case 4: return `<div class="index-panels"><div><b>${L.semantic}</b><i></i></div><div><b>${L.keyword}</b><i></i></div></div>`;
+    case 5: return `<div class="path-line"><span>${esc(data.entities[1].name)}</span><span>${esc(data.entities[3].name)}</span><span>${esc(data.entities[4].name)}</span></div>`;
+    case 6: return `<div class="question-shape"><small>${L.question} / ${esc(data.l.vector)}</small><strong>${esc(data.text.question)}</strong></div><div class="query-beam"></div>`;
+    case 7: return `<div class="signal-lanes">${line(L.semantic, data.dense)}${line(L.keyword, data.sparseRank)}<div class="signal-lane"><strong>${L.fusion} ↓</strong></div></div>`;
+    case 8: return `<div class="signal-lanes">${line(L.fusion, data.hybrid)}</div><div class="graph-add"><b>+ ${id(6)} / ${L.expand}</b>${source(data, 6, L)}</div>`;
+    case 9: return `<div class="signal-lanes">${line(L.fusion, data.fusion)}<div class="signal-lane"><strong>${L.score} ↓</strong></div></div><div class="score-tags">${RERANK.slice(0, 3).map(([i, score]) => `<span class="keep">${id(i)} · ${score.toFixed(2)} · ${L.kept}</span>`).join('')}</div><p class="score-note">${L.note}</p>`;
+    case 10: return `<div class="answer-sheet"><small>${L.question} / ${esc(data.text.question)}</small><p>${data.text.answer.map(([part, citation]) => esc(part) + (citation ? `<b>[${citation}]</b>` : '')).join('')}</p></div><div class="source-reveal">${data.kept.map((i, n) => `<div><span><b>[${n + 1}]</b><small> ↓ ${L.source}</small></span>${source(data, i, L)}</div>`).join('')}</div>`;
+    default: return '';
+  }
+}
+
+let last = '';
+initStory(board, {
+  render: ({ stage, local, lang, data, reduced }) => {
+    const L = LABEL[lang] || LABEL.en;
+    const key = `${stage}:${lang}`;
+    if (last !== key) {
+      title.textContent = [L.docs, L.docs, L.split, L.vector, L.indexes, L.link, L.ask, L.search, L.expand, L.rerank, L.answer][stage];
+      overlay.innerHTML = backdrop(stage, data, L);
+      passages.forEach((el, i) => {
+        el.querySelector('small').textContent = `${L.page} ${data.chunks[i].page}`;
+        el.dataset.doc = String(data.chunks[i].doc);
+        el.classList.toggle('winner', stage >= 9 && data.kept.includes(i));
+      });
+      last = key;
+    }
+    const progress = reduced ? 1 : local;
+    const before = layout(Math.max(0, stage - 1), data);
+    const after = layout(stage, data);
+    passages.forEach((el, i) => {
+      const a = before[i], b = after[i];
+      el.style.left = `${a.x + (b.x - a.x) * progress}%`;
+      el.style.top = `${a.y + (b.y - a.y) * progress}%`;
+      el.style.opacity = String(b.visible ? progress : a.visible ? 1 - progress : 0);
+      el.style.transform = `translate(-50%, -50%) scale(${.72 + .28 * progress})`;
+    });
+    board.style.setProperty('--play', String(progress));
+    board.dataset.step = String(stage);
+  },
+});
+
+function preview() {
+  const data = example(getLang()), L = LABEL[getLang()];
+  document.querySelector('[data-preview]').innerHTML = `<div class="preview-top"><span>RAGIFY / ${L.search}</span><span class="live-dot">● ${L.docs}</span></div><div class="preview-query">${esc(data.text.question)}</div><div class="preview-cols"><div><b>01 / ${L.semantic}</b>${data.dense.map((i, n) => `<span>${n + 1} &nbsp; ${id(i)}</span>`).join('')}</div><div><b>02 / ${L.keyword}</b>${data.sparseRank.map((i, n) => `<span>${n + 1} &nbsp; ${id(i)}</span>`).join('')}</div></div><div class="preview-out"><span>${L.fusion} → ${L.rerank}</span><strong>${data.kept.map(id).join(' → ')}</strong><em>[1] → ${L.source}</em></div>`;
+}
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+preview();
+document.addEventListener('langchange', preview);
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md b/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md
new file mode 100644
index 0000000..62b0d9a
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md
@@ -0,0 +1,17 @@
+# Facet glass
+
+The original dark faceted hero stays. The story becomes a lens bench: three translucent planes slide sideways into a bright evidence path. Present uses the same glass panes in a full-screen layout with its own dark controls.
+
+0. Three document, question and answer panes preview the route.
+1. Source panes slide into alignment; the scanned document reveals its OCR passage.
+2. Document panes give way to passage panes carrying document and page tags.
+3. Passage panes align with meaning clusters and a vector readout.
+4. The vector index and BM25 keyword index occupy separate glass planes.
+5. Passage, entity and relation planes stack into the knowledge graph.
+6. The question plane moves into the same meaning space as the passages.
+7. Vector and keyword planes align with the fused candidate plane and light path.
+8. The graph path reaches passage #7, absent from the hybrid results.
+9. Rejected score rows fog while the three kept passages stay clear; these are illustrative reranker scores.
+10. A cited answer sits beside the exact three source passages, with matching citation numbers.
+
+Not verified: browser rendering, touch interaction, full-screen behaviour and exact 390 px fit; this sandbox cannot run a browser or bind a port.
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/index.html b/RAG/CODE/frontend/variants/codex-facet-glass/index.html
new file mode 100644
index 0000000..2d92b9d
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/index.html
@@ -0,0 +1,106 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#080b12">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on.">
+  <title>RAGIFY — Every answer has a source</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a>
+      <nav class="nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div>
+      </nav>
+      <a class="nav-workspace" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+    </div>
+  </header>
+  <main>
+    <section class="opening" id="top" aria-labelledby="hero-title">
+      <div class="facets" aria-hidden="true">
+        <svg viewBox="0 0 1500 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
+          <defs>
+            <linearGradient id="shard-a" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#a4bad1" stop-opacity=".28"/><stop offset=".42" stop-color="#1b2a3d" stop-opacity=".06"/><stop offset="1" stop-color="#647c9b" stop-opacity=".22"/></linearGradient>
+            <linearGradient id="shard-b" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#152c46" stop-opacity=".04"/><stop offset=".55" stop-color="#9bc5e3" stop-opacity=".23"/><stop offset="1" stop-color="#131b2a" stop-opacity=".12"/></linearGradient>
+            <radialGradient id="glow"><stop stop-color="#e9faff" stop-opacity=".9"/><stop offset=".15" stop-color="#a6e4ff" stop-opacity=".36"/><stop offset="1" stop-color="#9dcbea" stop-opacity="0"/></radialGradient>
+          </defs>
+          <g class="shard-lines" stroke-linejoin="round">
+            <path d="M535 0 838 0 715 283 521 476 310 210Z" fill="url(#shard-a)"/>
+            <path d="M838 0 1235 0 1052 228 715 283Z" fill="url(#shard-b)"/>
+            <path d="M1235 0 1500 0 1500 295 1052 228Z" fill="url(#shard-a)"/>
+            <path d="M310 210 521 476 246 681 0 527 0 271Z" fill="url(#shard-b)"/>
+            <path d="M715 283 1052 228 940 520 521 476Z" fill="url(#shard-a)"/>
+            <path d="M1052 228 1500 295 1500 601 1220 690 940 520Z" fill="url(#shard-b)"/>
+            <path d="M521 476 940 520 733 900 338 900 246 681Z" fill="url(#shard-b)"/>
+            <path d="M940 520 1220 690 1100 900 733 900Z" fill="url(#shard-a)"/>
+            <path d="M1220 690 1500 601 1500 900 1100 900Z" fill="url(#shard-b)"/>
+          </g>
+          <path class="hairline" d="M838 0 715 283 940 520 733 900M310 210 521 476 246 681M1052 228 940 520 1220 690" fill="none"/>
+          <circle cx="1052" cy="228" r="98" fill="url(#glow)"/><path d="M1052 211v34m-17-17h34" stroke="#f3fdff" stroke-width="1.5" opacity=".9"/>
+        </svg>
+      </div>
+      <div class="opening-copy">
+        <p class="eyebrow" data-i18n="facet.eyebrow">DOCUMENT INTELLIGENCE / WITH PROVENANCE</p>
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions"><a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="button button-outline" href="#how" data-story-start data-i18n="hero.how">See how it works</a><button class="present-link" type="button" data-present data-i18n="hero.present">Present</button></div>
+      </div>
+      <div class="opening-bottom"><span class="fine-rule"></span><span data-i18n="facet.scroll">SCROLL TO EXPLORE</span><span>01 / 03</span></div>
+    </section>
+    <section class="story-intro" aria-labelledby="story-intro-title"><div class="section-inner"><p class="eyebrow" data-i18n="story.label">How an answer is built</p><h2 id="story-intro-title" data-i18n="facet.story">From page to passage to proof</h2><p data-i18n="facet.storyIntro">A question passes through extraction, search and evidence before it becomes an answer.</p></div></section>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <div id="story-stage" class="glass-stage" aria-hidden="true"></div>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section" aria-labelledby="modes-title">
+      <div class="section-inner modes-layout"><div class="modes-heading"><p class="eyebrow" data-i18n="facet.modesEyebrow">CHOOSE YOUR LENS</p><h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2><p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p></div>
+      <dl class="mode-list">
+        <div><dt><span class="mode-number">01</span><span>GraphRAG</span></dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+        <div><dt><span class="mode-number">02</span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+        <div><dt><span class="mode-number">03</span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+        <div><dt><span class="mode-number">04</span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+        <div><dt><span class="mode-number">05</span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question’s terms (BM25).</dd></div>
+        <div><dt><span class="mode-number">06</span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+      </dl></div>
+    </section>
+    <section class="closing" aria-labelledby="cta-title"><div class="section-inner"><p class="eyebrow" data-i18n="facet.ctaEyebrow">THE SOURCE IS THE POINT</p><h2 id="cta-title" data-i18n="cta.title">Start with your own documents.</h2><p data-i18n="facet.ctaText">Bring your documents. Trace the answer back to the passage.</p><a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a></div><div class="closing-crystal" aria-hidden="true"></div></section>
+  </main>
+  <footer class="site-footer"><div class="section-inner"><div><a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a><p data-i18n="facet.footer">Answers worth checking.</p></div><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span></div></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/style.css b/RAG/CODE/frontend/variants/codex-facet-glass/style.css
new file mode 100644
index 0000000..547a21e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/style.css
@@ -0,0 +1,23 @@
+:root{--night:#080b12;--night-2:#0d1420;--line:#354456;--mist:#aebbc9;--white:#f7f9fb;--paper:#f5f7fb;--ink:#111a36;--slate:#4b5870;--rule:#d8dfea;--surface:#fff;--blue:#2f5bea;--faint:#71809a;--ease-out:cubic-bezier(.2,.8,.2,1)}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--night);color:var(--white);font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,a{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #9ddcff;outline-offset:4px}svg{display:block}h1,h2,p{margin-top:0}.section-inner{width:min(1360px,calc(100% - 96px));margin-inline:auto}.eyebrow{font-size:11px;line-height:1.5;font-weight:700;letter-spacing:.22em;color:#a8cce1;text-transform:uppercase}
+.site-header{position:absolute;z-index:10;top:0;left:0;right:0;border-bottom:1px solid rgba(215,235,255,.14)}.site-header .bar{width:min(1500px,calc(100% - 96px));height:84px;margin:auto;display:flex;align-items:center;gap:50px}.brand{display:inline-flex;align-items:center;gap:10px;font-size:17px;letter-spacing:.17em;font-weight:750;white-space:nowrap}.brand-mark{width:29px;height:29px;overflow:visible}.brand-mark path{fill:none;stroke:#c8e5f5;stroke-width:1.2}.brand-mark circle{fill:#d8eff9}.nav{display:flex;align-items:center;gap:36px;margin-left:auto}.nav>a,.nav-workspace{font-size:13px;font-weight:600;color:#d7e0e9;white-space:nowrap}.nav a:hover,.nav-workspace:hover{color:#fff}.nav-workspace{border:1px solid rgba(216,238,255,.5);padding:11px 16px}.lang-switch{display:inline-flex;border:1px solid rgba(216,238,255,.24);padding:3px;gap:2px}.lang-switch button{background:transparent;color:#b3c3d0;border:0;padding:4px 7px;font-size:11px;font-weight:700}.lang-switch button[aria-pressed=true]{background:#daeaf2;color:#0b1420}
+.opening{position:relative;min-height:760px;height:100svh;max-height:1180px;display:flex;align-items:center;isolation:isolate;overflow:hidden;background:radial-gradient(circle at 71% 43%,#172639 0,#0c111d 38%,#080b12 73%)}.facets{position:absolute;inset:0;z-index:-1;opacity:.88;overflow:hidden;mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.12) 30%,#000 54%)}.facets svg{width:100%;height:100%;min-width:850px}.shard-lines path{stroke:#7d9cba;stroke-opacity:.42;stroke-width:1.3}.hairline{stroke:#c4eaff;stroke-opacity:.4;stroke-width:1.5}.opening:after{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(90deg,#080b12 0%,rgba(8,11,18,.92) 28%,transparent 75%);pointer-events:none}.opening-copy{width:min(1500px,calc(100% - 96px));margin:80px auto 0}.opening-copy>.eyebrow{margin-bottom:36px}.opening h1{max-width:790px;font-size:clamp(54px,6.1vw,104px);line-height:1.02;letter-spacing:-.065em;font-weight:650;text-wrap:balance;margin-bottom:30px}.lede{max-width:510px;font-size:clamp(16px,1.3vw,19px);line-height:1.65;color:#bfccd8}.hero-actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:36px}.button{min-height:47px;padding:13px 22px;display:inline-flex;align-items:center;justify-content:center;text-align:center;font-size:13px;font-weight:700;letter-spacing:.01em;transition:background .25s,color .25s,border-color .25s}.button-primary{background:#f4f8fa;color:#0a111a;border:1px solid #f4f8fa}.button-primary:hover{background:#bfe9f5;border-color:#bfe9f5}.button-outline{border:1px solid rgba(220,238,248,.65);color:#f5f8fb;background:rgba(10,20,32,.24)}.button-outline:hover{background:rgba(220,238,248,.14)}.present-link{padding:12px;color:#c4d5e1;background:none;border:0;font-size:13px;font-weight:650}.present-link:hover{text-decoration:underline;color:#fff}.opening-bottom{position:absolute;left:48px;right:48px;bottom:35px;display:flex;align-items:center;gap:16px;color:#9eb2c3;font-size:10px;letter-spacing:.2em;font-weight:700}.opening-bottom .fine-rule{width:40px;height:1px;background:#8ba9bc}.opening-bottom span:last-child{margin-left:auto}
+.story-intro{background:var(--paper);color:var(--ink);padding:110px 0 38px}.story-intro .section-inner{max-width:1360px}.story-intro .eyebrow{color:#34567b}.story-intro h2{font-size:clamp(38px,4vw,66px);line-height:1.08;letter-spacing:-.055em;max-width:750px;margin:16px 0}.story-intro p:last-child{color:var(--slate);font-size:18px;line-height:1.5;max-width:600px}
+/* A lens bench: the evidence path opens when the parallel panes line up. */
+.hero{height:1000vh;position:relative;background:var(--paper);color:var(--ink)}.hero-pin{position:sticky;top:0;height:100vh;width:min(1480px,calc(100% - 80px));margin:0 auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:36px;align-items:center;overflow:hidden}.story{grid-area:1/1;display:flex;flex-direction:column;gap:36px;align-self:center}.steps{display:flex;flex-wrap:wrap;gap:14px 22px}.phase p{margin-bottom:8px;font-size:13px;font-weight:650;color:var(--slate)}.phase>div{display:flex;gap:6px}.steps button{width:34px;height:34px;padding:0;border:1.5px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--faint);font-size:13px;font-weight:700;font-variant-numeric:tabular-nums;transition:background-color .3s,border-color .3s,color .3s,transform .3s}.steps button:hover{border-color:var(--blue);color:var(--blue)}.steps button.done{border-color:var(--blue);background:var(--blue);color:#fff}.steps button[aria-current=step]{border-color:var(--ink);background:var(--ink);color:#fff;transform:scale(1.14)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;transform:translateY(10px);visibility:hidden;transition:opacity .35s,transform .45s,visibility 0s linear .35s}.captions article.active{opacity:1;transform:none;visibility:visible;transition:opacity .45s .08s,transform .55s .08s,visibility 0s}.captions h2{display:flex;align-items:baseline;gap:14px;font-size:clamp(32px,3.2vw,48px);font-weight:750;letter-spacing:-.03em}.caption-n{font-size:.5em;font-weight:700;letter-spacing:0;color:var(--blue);font-variant-numeric:tabular-nums}.captions p{margin-top:16px;max-width:34ch;font-size:clamp(17px,1.35vw,21px);line-height:1.55;color:var(--slate)}.hero-art{position:relative;height:min(860px,calc(100vh - 80px));min-width:0;background:#f5f7fb;border:1px solid #e1e7f0;box-shadow:0 25px 80px rgba(17,26,54,.09)}#hero-canvas{display:block;width:100%;height:100%}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--surface);box-shadow:0 8px 24px rgba(17,26,54,.12);font-size:13.5px;line-height:1.45;color:var(--ink);pointer-events:none}.scroll-hint{position:absolute;left:0;right:0;bottom:4px;text-align:center;font-size:13px;color:var(--faint);transition:opacity .4s}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}
+.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:var(--paper)}body.presenting .hero-art{height:calc(100vh - 8vh)}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:var(--slate);font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--ink)}.present-bar button:hover{border-color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.modes-section{background:#0b111b;padding:130px 0 150px;border-top:1px solid #182434}.modes-layout{display:grid;grid-template-columns:minmax(260px,1fr) minmax(0,1.35fr);gap:clamp(60px,9vw,160px)}.modes-heading{position:sticky;top:60px;align-self:start}.modes-heading h2{font-size:clamp(45px,4.7vw,78px);line-height:1.05;letter-spacing:-.06em;margin:20px 0 24px}.modes-heading>p:last-child{max-width:490px;color:#b7c7d4;font-size:17px;line-height:1.65}.mode-list{margin:0;border-top:1px solid #405366}.mode-list>div{padding:28px 0 30px;border-bottom:1px solid #354456}.mode-list dt{display:flex;align-items:baseline;gap:28px;font-size:clamp(22px,2.1vw,32px);font-weight:580;letter-spacing:-.025em}.mode-number{font-size:11px;letter-spacing:.1em;color:#9bbdd1;font-weight:700}.mode-list dd{margin:10px 0 0 53px;color:#b5c5d3;font-size:15px;line-height:1.55;max-width:48ch}
+.closing{position:relative;overflow:hidden;background:linear-gradient(130deg,#142333,#0b111b 68%);padding:145px 0 160px;border-top:1px solid #354456}.closing .section-inner{position:relative;z-index:1}.closing h2{font-size:clamp(50px,6vw,92px);letter-spacing:-.06em;line-height:1.05;max-width:850px;margin:18px 0}.closing p:not(.eyebrow){font-size:18px;color:#b8cbd8;line-height:1.5;margin-bottom:34px}.closing-crystal{position:absolute;right:-10%;top:-45%;width:65%;aspect-ratio:1;transform:rotate(21deg);border:1px solid #8fb3c566;background:linear-gradient(120deg,transparent 22%,#99bdd211 50%,transparent 80%);clip-path:polygon(10% 0,80% 8%,100% 70%,38% 100%,0 55%);box-shadow:inset 80px 30px 100px #a9d8e615}.site-footer{background:#080b12;border-top:1px solid #2a3949;padding:45px 0 55px}.site-footer .section-inner{display:flex;justify-content:space-between;align-items:end;gap:24px}.site-footer p,.site-footer .section-inner>span{font-size:12px;line-height:1.5;color:#9baebd}.site-footer p{margin:18px 0 0}
+@media(max-width:900px){.site-header .bar{width:calc(100% - 48px);gap:20px}.nav{gap:16px}.nav-workspace{display:none}.opening-copy{width:calc(100% - 48px)}.opening-bottom{left:24px;right:24px}.section-inner{width:calc(100% - 48px)}.opening h1{max-width:700px}.hero-pin{width:calc(100% - 36px);grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px;align-items:start}.hero-art{height:100%}.story{gap:14px;padding-top:14px}.steps{gap:8px 14px}.phase p{margin-bottom:4px;font-size:11.5px}.phase>div{gap:4px}.steps button{width:26px;height:26px;font-size:11px}.captions h2{font-size:24px}.captions p{margin-top:6px;max-width:none;font-size:15.5px}.modes-layout{grid-template-columns:1fr;gap:44px}.modes-heading{position:static}}
+@media(max-width:600px){.site-header .bar{height:68px}.brand{font-size:14px}.brand-mark{width:24px;height:24px}.nav>a{display:none}.nav{margin-left:auto}.opening{min-height:710px;max-height:none}.opening-copy{margin-top:75px}.opening-copy>.eyebrow{font-size:9px;letter-spacing:.16em;margin-bottom:26px}.opening h1{font-size:clamp(46px,12vw,65px);line-height:1.02;max-width:560px}.lede{font-size:15px;line-height:1.6;max-width:38ch}.hero-actions{gap:8px}.button{padding:11px 14px;font-size:12px}.present-link{padding-left:4px}.facets{opacity:.55;mask-image:linear-gradient(90deg,transparent,#000 60%)}.story-intro{padding:75px 0 25px}.story-intro h2{font-size:40px}.hero-pin{grid-template-rows:auto minmax(0,1fr)}.steps{display:grid;gap:5px}.phase p{font-size:10px}.phase>div{gap:4px}.steps button{width:25px;height:25px}.captions p{font-size:14px;line-height:1.4}.hero-art{min-height:0}.modes-section{padding:85px 0 100px}.modes-heading h2{font-size:47px}.mode-list dt{gap:16px;font-size:23px}.mode-list dd{margin-left:35px;font-size:14px}.closing{padding:100px 0 110px}.closing h2{font-size:55px}.site-footer .section-inner{display:block}.site-footer .section-inner>span{display:block;margin-top:35px}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:2vh 4vw;gap:5px}body.presenting .story{padding-top:0}body.presenting .hero-art{height:100%;min-height:0}body.presenting .captions h2{font-size:24px}body.presenting .captions p{font-size:14px}body.presenting .steps button{width:27px;height:27px;font-size:11px}body.presenting .present-bar{left:auto;right:4vw;bottom:1vh;z-index:2}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:760px;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);grid-template-rows:auto auto;padding:48px 0}.hero-pin.reduced .story{grid-area:auto;grid-column:1;opacity:1;transform:none;pointer-events:auto}.hero-pin.reduced .hero-art{grid-column:2;grid-row:1/span 2}.scroll-hint{display:none}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 420px;min-height:0}.hero-pin.reduced .hero-art{grid-column:1;grid-row:auto;height:420px}}
+
+.hero{background:#eaf0f5}.story-intro{background:#eaf0f5}.hero-pin{grid-template-columns:minmax(280px,28fr) minmax(0,72fr);gap:24px}.story{gap:28px}.hero-art{background:radial-gradient(circle at 50% 44%,#dceefa,#c8d9e7 50%,#aebfce);border:1px solid #839bae;box-shadow:inset 0 0 80px #fff9,0 30px 70px #09152530;overflow:hidden}.glass-stage{height:100%;padding:24px;display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:14px;position:relative;isolation:isolate;color:#12283b}.glass-stage:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 12%,#fff3 12.1% 12.2%,transparent 12.3% 25%);pointer-events:none;z-index:-1}.scene-head,.scene-foot{font-size:11px;font-weight:800;letter-spacing:.15em;text-transform:uppercase;color:#294660}.scene-head{display:flex;justify-content:space-between;gap:12px}.scene-foot{letter-spacing:.03em;text-transform:none;font-size:12px}.pane-stack{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));align-items:stretch;min-height:0;gap:12px;position:relative}.light-path{position:absolute;z-index:1;pointer-events:none;top:47%;left:0;width:100%;height:8px;transform:scaleX(var(--beam,0));transform-origin:left;background:linear-gradient(90deg,transparent,#f6fdff 16%,#fff 50%,#bdf4ff 85%,transparent);box-shadow:0 0 20px 5px #e0faff,0 0 45px 12px #8eddf799}.glass-pane{position:relative;z-index:2;min-width:0;min-height:0;padding:18px 14px;background:linear-gradient(130deg,#ffffffd9,#e2f1fac7 47%,#d1e3f0a8);border:1px solid #effaff;box-shadow:inset 1px 1px #fff,8px 9px 0 #7897ae46,11px 15px 22px #18334728;backdrop-filter:blur(5px);transform:translateX(calc(var(--slide,1) * 34px));display:flex;flex-direction:column}.glass-pane:nth-child(2){transform:translateX(calc(var(--slide,1) * -42px));background:linear-gradient(130deg,#f8fbffde,#e9e4f8c5 55%,#d5e4f0a8)}.glass-pane:nth-child(3){transform:translateX(calc(var(--slide,1) * 48px));background:linear-gradient(130deg,#f5fffcde,#d8f1ecca 55%,#c8dfe5ae)}.glass-pane h3{margin:0 0 12px;padding-bottom:11px;border-bottom:1px solid #60809966;font-size:11px;line-height:1.3;letter-spacing:.14em;text-transform:uppercase;color:#173a56}.pane-body{min-height:0;overflow:auto;overscroll-behavior:contain;font-size:clamp(12px,.9vw,15px);line-height:1.4;scrollbar-width:thin}.pane-body blockquote{margin:0;font-size:clamp(17px,1.5vw,24px);font-weight:650;line-height:1.3}.document,.passage,.cluster,.index-row,.relation,.score{padding:9px 0;border-bottom:1px solid #799bb34d;overflow-wrap:anywhere}.document strong{display:inline-block;margin-right:8px;font-size:10px;letter-spacing:.08em;color:#1c6082}.document em{display:block;margin-top:5px;color:#155f6c;font-style:normal;font-weight:700}.passage{display:grid;gap:4px}.tag{display:block;color:#235570;font-size:10px;font-weight:750;line-height:1.35}.cluster strong,.index-row strong{display:block}.cluster span,.index-row span{color:#405e76}.vector{padding:14px 0;font-family:ui-monospace,SFMono-Regular,monospace;font-size:14px;font-weight:700;color:#235d7a}.relation b{color:#245c79}.path{font-weight:750;font-size:17px;line-height:1.9}.path b{color:#147d8a}.score{display:flex;gap:8px;align-items:baseline}.score strong{margin-left:auto;font-variant-numeric:tabular-nums}.score small{width:58px;text-align:right}.score.fog{opacity:.48;filter:blur(.5px)}.score.clear{color:#075e61;background:#e5f9f5}.answer{font-size:clamp(18px,1.65vw,26px);line-height:1.45;font-weight:600}.answer sup{color:#087a82;font-weight:800;white-space:nowrap}.scroll-hint{z-index:4;background:#eaf0f5d9;bottom:0;margin:0;padding:5px}
+body.presenting .hero-pin{grid-template-columns:minmax(300px,28fr) minmax(0,72fr);background:#eaf0f5;padding:3vh 2.5vw;gap:2vw}body.presenting .hero-art{height:94vh}body.presenting .story{align-self:start;padding-top:5vh}body.presenting .captions p{max-width:31ch}body.presenting .present-bar{left:2.5vw;bottom:3vh;z-index:5}body.presenting .present-bar button{border-radius:4px;background:#10263a;color:#fff;border-color:#10263a}body.presenting .present-bar span{color:#163650;font-weight:800}
+@media(max-width:900px){.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px}.story{gap:12px}.glass-stage{padding:13px}.glass-pane{padding:10px}.glass-pane h3{font-size:10px}.pane-body{font-size:12px}}
+@media(max-width:600px){.hero-pin{width:calc(100% - 20px)}.story{padding-top:9px}.steps{display:flex;gap:5px}.phase{min-width:0}.phase>div{gap:3px}.steps button{width:25px;height:25px}.captions h2{font-size:22px;margin:0}.captions p{font-size:13px;line-height:1.35;margin:4px 0 0}.glass-stage{padding:10px;gap:6px}.scene-head{font-size:9px}.scene-foot{font-size:10px}.pane-stack{grid-template-columns:1fr;grid-template-rows:repeat(3,minmax(0,1fr));gap:5px}.glass-pane,.glass-pane:nth-child(2),.glass-pane:nth-child(3){transform:translateX(calc(var(--slide,1) * 20px));box-shadow:inset 1px 1px #fff,4px 4px 0 #7897ae46;padding:5px 9px}.glass-pane:nth-child(2){transform:translateX(calc(var(--slide,1) * -20px))}.glass-pane h3{margin:0 0 3px;padding-bottom:3px;font-size:9px}.pane-body{font-size:11px;line-height:1.25}.document,.passage,.cluster,.index-row,.relation,.score{padding:3px 0}.tag{font-size:9px}.pane-body blockquote{font-size:15px}.path{font-size:13px;line-height:1.4}.vector{padding:4px 0;font-size:11px}.answer{font-size:15px}.light-path{top:50%;transform:scaleY(var(--beam,0));transform-origin:top;left:48%;width:6px;height:100%;background:linear-gradient(transparent,#fff,#a4f5ff,transparent)}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:1vh 3vw;gap:4px}body.presenting .story{padding-top:0;gap:5px}body.presenting .hero-art{height:100%;min-height:0;margin-bottom:46px}body.presenting .captions p{font-size:12px;line-height:1.3}body.presenting .captions h2{font-size:21px}body.presenting .present-bar{left:3vw;right:auto;bottom:1vh}}
+@media(prefers-reduced-motion:reduce){.glass-pane,.glass-pane:nth-child(2),.glass-pane:nth-child(3){transform:none!important}.light-path{transform:none!important}.hero-pin.reduced{grid-template-columns:minmax(280px,28fr) minmax(0,72fr);grid-template-rows:auto}.hero-pin.reduced .story{grid-column:1}.hero-pin.reduced .hero-art{grid-column:2;grid-row:1}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 520px}.hero-pin.reduced .hero-art{grid-column:1;grid-row:2;height:520px}}
+.score.fog{opacity:.75}
+@media(max-width:600px){body.presenting .hero-art{height:calc(100% - 46px)}}
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs b/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs
new file mode 100644
index 0000000..d993f0b
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs
@@ -0,0 +1,97 @@
+import { initStory, GRAPH, PATH, RERANK } from '../../js/story.mjs';
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+
+addStrings({
+  en: {
+    'facet.eyebrow': 'DOCUMENT INTELLIGENCE / WITH PROVENANCE',
+    'facet.story': 'From page to passage to proof',
+    'facet.storyIntro': 'A question passes through extraction, search and evidence before it becomes an answer.',
+    'facet.modesEyebrow': 'CHOOSE YOUR LENS',
+    'facet.ctaEyebrow': 'THE SOURCE IS THE POINT',
+    'facet.ctaText': 'Bring your documents. Trace the answer back to the passage.',
+    'facet.footer': 'Answers worth checking.',
+    'facet.scroll': 'SCROLL TO EXPLORE',
+    'facet.scene': 'WORKED EXAMPLE / GLASS INDEX', 'facet.docs': 'Document panes', 'facet.passages': 'Passage panes',
+    'facet.space': 'Meaning space', 'facet.graph': 'Knowledge graph', 'facet.query': 'Question pane',
+    'facet.hybrid': 'Rank fusion', 'facet.path': 'Graph path', 'facet.scores': 'Example reranker scores',
+    'facet.answer': 'Cited answer', 'facet.source': 'Source passage', 'facet.kept': 'Kept', 'facet.dropped': 'Dropped',
+  },
+  fr: {
+    'facet.eyebrow': 'INTELLIGENCE DOCUMENTAIRE / AVEC PROVENANCE',
+    'facet.story': 'De la page au passage, puis à la preuve',
+    'facet.storyIntro': 'Une question passe par l’extraction, la recherche et les preuves avant de devenir une réponse.',
+    'facet.modesEyebrow': 'CHOISISSEZ VOTRE ANGLE',
+    'facet.ctaEyebrow': 'LA SOURCE EST ESSENTIELLE',
+    'facet.ctaText': 'Apportez vos documents. Remontez de la réponse jusqu’au passage.',
+    'facet.footer': 'Des réponses à vérifier.',
+    'facet.scroll': 'DÉFILER POUR EXPLORER',
+    'facet.scene': 'EXEMPLE / INDEX DE VERRE', 'facet.docs': 'Plans documentaires', 'facet.passages': 'Plans des passages',
+    'facet.space': 'Espace sémantique', 'facet.graph': 'Graphe de connaissances', 'facet.query': 'Plan de la question',
+    'facet.hybrid': 'Fusion des rangs', 'facet.path': 'Chemin dans le graphe', 'facet.scores': 'Scores du reclasseur dans cet exemple',
+    'facet.answer': 'Réponse avec citations', 'facet.source': 'Passage source', 'facet.kept': 'Gardé', 'facet.dropped': 'Écarté',
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+const E = value => String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
+const pane = (label, content, kind = '') => `<section class="glass-pane ${kind}" data-pane><h3>${E(label)}</h3><div class="pane-body">${content}</div></section>`;
+const passage = (data, id) => {
+  const c = data.chunks[id];
+  return `<div class="passage"><span class="tag">#${id + 1} · ${E(data.text.docs[c.doc])} · ${E(data.l.page)} ${c.page}</span><span>${E(c.text)}</span></div>`;
+};
+const passages = (data, ids, n = ids.length) => ids.slice(0, n).map(id => passage(data, id)).join('');
+
+function scene(stage, data) {
+  if (stage < 0 || stage > 10 || data.kept.some((id, i) => RERANK[i][0] !== id) || GRAPH.some(id => data.hybrid.includes(id))) {
+    throw new Error('The glass story no longer matches its worked example');
+  }
+  const s = key => t(`facet.${key}`);
+  const docs = data.text.docs.map((doc, i) => `<div class="document"><strong>${E(data.text.kinds[i])}</strong>${E(doc)}${stage === 1 && i === 0 ? `<em>${E(data.text.notes[1])}</em>` : ''}</div>`).join('');
+  const question = `<blockquote>${E(data.text.question)}</blockquote>`;
+  const path = PATH.map(node => node.chunk == null ? E(data.entities[node.entity].name) : `#${node.chunk + 1}`).join(' <b>→</b> ');
+  const answer = data.text.answer.map(([part, ref]) => `${E(part)}${ref ? `<sup>[${ref}]</sup>` : ''}`).join('');
+  const scores = RERANK.map(([id, score]) => `<div class="score ${data.kept.includes(id) ? 'clear' : 'fog'}"><span>#${id + 1}</span><strong>${score.toFixed(2)}</strong><small>${E(s(data.kept.includes(id) ? 'kept' : 'dropped'))}</small></div>`).join('');
+  let panes;
+  switch (stage) {
+    case 0: panes = [pane(s('docs'), docs), pane(s('query'), question), pane(s('answer'), E(data.text.notes[10]))]; break;
+    case 1: panes = [pane(s('docs'), docs), pane(data.l.ocr, passage(data, 0)), pane(s('passages'), E(data.text.notes[1]))]; break;
+    case 2: panes = [pane(s('docs'), docs), pane(s('passages'), passages(data, [0, 1, 4, 6, 8])), pane(s('source'), passage(data, 1))]; break;
+    case 3: panes = [pane(s('passages'), passages(data, [1, 5, 6])), pane(s('space'), data.clusters.map(c => `<div class="cluster"><strong>${E(c.name)}</strong><span>${c.members.map(i => `#${i + 1}`).join(' · ')}</span></div>`).join('')), pane(data.l.numbers, `<div class="vector">${E(data.l.vector)}</div>${E(data.text.notes[3])}`)]; break;
+    case 4: panes = [pane(data.l.vectorIndex, `<div class="cluster">${E(data.text.clusters[0])}<span>${data.clusters[0].members.map(i => `#${i + 1}`).join(' · ')}</span></div>${E(data.text.notes[4])}`), pane(data.l.keywordIndex, data.keywords.slice(0, 5).map(([term, ids]) => `<div class="index-row"><strong>${E(term)}</strong><span>${ids.map(i => `#${i + 1}`).join(' · ')}</span></div>`).join('')), pane(s('passages'), passage(data, 1))]; break;
+    case 5: panes = [pane(s('passages'), passages(data, [1, 4, 5, 6])), pane(s('graph'), data.entities.map(entity => `<div class="index-row"><strong>${E(entity.name)}</strong><span>${entity.from.map(id => `#${id + 1}`).join(' · ')}</span></div>`).join('')), pane(s('path'), data.relations.map(([a, b, relation]) => `<div class="relation">${E(data.entities[a].name)} <b>${E(relation)}</b> ${E(data.entities[b].name)}</div>`).join(''))]; break;
+    case 6: panes = [pane(s('query'), `${question}<div class="vector">${E(data.l.vector)}</div>`), pane(s('space'), `${E(data.text.notes[6])}<div class="cluster">${E(data.text.clusters[0])}<span>${data.clusters[0].members.map(i => `#${i + 1}`).join(' · ')}</span></div>`), pane(s('passages'), passages(data, data.dense, 3))]; break;
+    case 7: panes = [pane(data.l.vectorIndex, `${E(data.l.nearest)}${passages(data, data.dense, 4)}`), pane(data.l.keywordIndex, `${E(data.text.terms.join(' · '))}${passages(data, data.sparseRank, 4)}`), pane(s('hybrid'), `${E(data.l.fused.replace('{n}', data.hybrid.length))}${passages(data, data.hybrid, 4)}`)]; break;
+    case 8: panes = [pane(s('hybrid'), passages(data, data.hybrid, 4)), pane(s('path'), `<div class="path">${path}</div>${E(data.text.notes[8])}`), pane(s('graph'), `${E(data.l.graphAdds.replace('{g}', GRAPH.length).replace('{n}', data.fusion.length))}${passage(data, GRAPH[0])}`)]; break;
+    case 9: panes = [pane(s('query'), question), pane(s('scores'), `${E(data.text.notes[9])}${scores}`), pane(s('kept'), passages(data, data.kept))]; break;
+    default: panes = [pane(s('answer'), `<div class="answer">${answer}</div>`), pane(s('source'), `<strong>[1]</strong>${passage(data, data.kept[0])}<strong>[2]</strong>${passage(data, data.kept[1])}`), pane(s('source'), `<strong>[3]</strong>${passage(data, data.kept[2])}`)];
+  }
+  return `<div class="scene-head"><span>${E(s('scene'))}</span><span>${stage} / 10</span></div><div class="light-path"></div><div class="pane-stack">${panes.join('')}</div><div class="scene-foot">${E(data.text.notes[stage || 10])}</div>`;
+}
+
+let displayed = '';
+initStory(document.querySelector('#story-stage'), {
+  render: ({ stage, local, lang, data, reduced, el }) => {
+    const key = `${stage}:${lang}`;
+    if (key !== displayed) { el.innerHTML = scene(stage, data); displayed = key; }
+    const played = reduced ? 1 : local;
+    el.style.setProperty('--beam', stage >= 7 ? Math.max(0, (played - .2) / .8).toFixed(3) : '0');
+    el.querySelectorAll('[data-pane]').forEach((node, i) => {
+      const amount = Math.max(0, Math.min(1, (played - i * .13) / .58));
+      node.style.setProperty('--slide', (1 - amount).toFixed(3));
+      node.style.opacity = String(Math.max(.4, amount));
+    });
+    if (stage === 9) el.querySelectorAll('.score').forEach(node => {
+      const sorted = Math.max(0, Math.min(1, (played - .45) / .4));
+      node.style.opacity = String(node.classList.contains('fog') ? 1 - sorted * .25 : 1);
+      node.style.filter = node.classList.contains('fog') ? `blur(${sorted * .7}px)` : '';
+    });
+  },
+});
+
+const meta = document.querySelector('meta[name="description"]');
+if (meta) meta.content = t('meta.description');
+document.addEventListener('langchange', () => { if (meta) meta.content = t('meta.description'); });
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md b/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md
new file mode 100644
index 0000000..c37862a
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md
@@ -0,0 +1,17 @@
+## Sky collage direction
+
+The existing sky hero stays. The story uses flat paper cut-outs, visible pins, and two cloud curtains that part horizontally as each step plays. The shared controller drives both scroll and Present; reduced motion shows each finished arrangement.
+
+- 0: Three document cut-outs sit under the worked question.
+- 1: Three source documents slide into a row; the scanned PDF gains an OCR note.
+- 2: Twelve passage cut-outs show document and page labels.
+- 3: Passage points gather into the example's three topic strata beside the vector notation.
+- 4: Vector and BM25 index sheets receive their example passage IDs.
+- 5: Entity cut-outs sit between source passages, with relation and source labels.
+- 6: The question slip enters the same point space as the passages.
+- 7: Meaning and keyword sheets merge into the rank-fused candidate sheet.
+- 8: The graph walk from passage 2 reaches the contract clause, passage 7.
+- 9: Six candidate slips show the illustrative reranker order and scores; three stay.
+- 10: The answer slip has citations [1]–[3], with the exact three source passage slips below it.
+
+The story uses the controller's worked example in EN and FR. No external assets or requests were added. Browser layout, interactions, and visual timing still need reviewer verification because this sandbox cannot run a browser or bind a port.
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/index.html b/RAG/CODE/frontend/variants/codex-sky-tear/index.html
new file mode 100644
index 0000000..a88ad34
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/index.html
@@ -0,0 +1,122 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#69baf0">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY — The answer is only the beginning.</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <div class="nav-wrap">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a>
+      <nav aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div>
+        <a class="nav-cta" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </nav>
+    </div>
+  </header>
+  <main>
+    <section class="sky" id="top" aria-labelledby="hero-title">
+      <div class="cloud cloud-one" aria-hidden="true"></div><div class="cloud cloud-two" aria-hidden="true"></div><div class="cloud cloud-three" aria-hidden="true"></div>
+      <div class="sky-grid">
+        <div class="sky-copy">
+          <p class="eyebrow" data-i18n="sky.eyebrow">THE EVIDENCE IS THE POINT</p>
+          <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+          <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+          <div class="hero-actions"><a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="text-link" href="#how" data-story-start data-i18n="hero.how">See how it works</a><button class="text-link present-link" type="button" data-present data-i18n="hero.present">Present</button></div>
+        </div>
+        <div class="tear-scene" aria-label="A torn sky reveals a cited source passage" data-i18n-attr="aria-label:sky.tearLabel">
+          <div class="tear-edge" aria-hidden="true"></div><div class="tear-hole"><div class="source-sheet">
+            <div class="sheet-top"><span data-i18n="sky.source">SOURCE / PASSAGE 02</span><span>↗ 02</span></div>
+            <div class="sheet-lines" aria-hidden="true"><i></i><i></i><i></i></div>
+            <p data-i18n="sky.passage">In September, Nortrans missed two shipments because of a strike.</p>
+            <div class="sheet-lines lower" aria-hidden="true"><i></i><i></i></div>
+            <span class="sheet-foot">[2] · PDF</span>
+          </div>
+          </div>
+          <span class="floating-citation" aria-hidden="true">[2]</span>
+        </div>
+      </div>
+      <div class="sky-bottom" aria-hidden="true"><span>01 / 03</span><span>↓</span><span>RAGIFY / EVIDENCE</span></div>
+    </section>
+
+    <section class="reveal-section" aria-labelledby="reveal-title">
+      <div class="section-label" data-i18n="sky.document">A QUESTION, WITH ITS RECEIPTS</div>
+      <h2 id="reveal-title" data-i18n="sky.answer">The answer is only the beginning.</h2>
+      <p class="reveal-intro" data-i18n="sky.intro">Lift the surface. Follow a citation. Find the passage that supports the sentence.</p>
+      <div class="collage-layout">
+        <div class="statue" aria-hidden="true"><svg viewBox="0 0 320 480" xmlns="http://www.w3.org/2000/svg"><path fill="#c8d4d5" d="M63 461c-7-44 18-83 54-98l20-44-23-29c-13-17-13-42-3-64l-10-59c-3-52 25-105 77-118 53-13 109 17 117 68 5 32-7 55-17 69l-7 67c-5 31-30 59-57 68l8 35c49 13 79 51 85 105z"/><path fill="#f1f1e8" d="M129 165c-8-44 9-95 47-112 49-23 106 13 108 68l-17 29-8 55-20 38-32 26-40-15-29-39z"/><path fill="#e2e4dc" d="M128 164c21-1 34-8 47-21 16 15 35 22 62 15l27 1-6 43-18 43-33 24-40-15-29-39z"/><path fill="none" stroke="#a6b8ba" stroke-width="4" d="M155 194c11 7 23 7 34 1m39-5c12 6 23 4 31-2m-45 13-4 25 12 6m-42 11c18 7 32 6 49-2M140 326c22 19 47 25 72 23m-74-131c-14-14-29-13-32 7m44-71c29-36 58-48 93-46"/><path fill="#8ea3a6" d="M98 144c3-59 39-107 94-112 60-5 97 45 100 99-23-27-48-36-78-35-37 1-57 19-72 48z"/><path fill="#dde3df" d="M117 367c26 11 55 19 92 10l12-27 15 13c32 5 57 36 69 98H62c3-42 24-79 55-94z"/><path fill="none" stroke="#b2c1c0" stroke-width="5" d="M73 435c43 7 77-3 115-28m-72 30c42 16 88 17 138-1"/></svg><span class="statue-circle"></span><span class="statue-tag">FIG. 01 / SOURCE</span></div>
+        <div class="interface-card">
+          <div class="interface-top"><span>RAGIFY / ASK</span><span class="interface-dots" aria-hidden="true">● ● ●</span></div>
+          <div class="interface-question"><span>Q</span><p data-i18n="sky.question">Why were Lisbon deliveries delayed in September?</p></div>
+          <div class="interface-answer"><span class="answer-label">A /</span><p data-i18n="sky.response">Lisbon deliveries slipped 9 days after the Porto warehouse switched to RouteOne, and Nortrans missed two shipments in September.</p><span class="citation">[1] [2]</span></div>
+          <div class="source-card"><div class="source-card-head"><span class="source-dot"></span><span data-i18n="sky.panelSource">Supplier contract · p. 2</span><span>[2]</span></div><p data-i18n="sky.panelPassage">In September, Nortrans missed two shipments because of a strike.</p></div>
+        </div>
+      </div>
+      <a class="story-link" href="#how" data-story-start><span data-i18n="sky.toStory">Explore the ten steps</span><span aria-hidden="true">↘</span></a>
+    </section>
+    <div class="story-intro"><span class="section-label" data-i18n="sky.storyKicker">THE STORY UNDER THE SURFACE</span><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></div>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <div id="story-stage" aria-hidden="true"></div>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+    <section id="modes" class="modes-section"><div class="section-label" data-i18n="sky.modeKicker">SIX WAYS THROUGH THE ARCHIVE</div>
+      <div class="container split">
+        <div class="split-intro">
+          <h2 data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+          <p class="signal-key"><span><i class="sig sig-meaning"></i><span data-i18n="signal.meaning">Search by meaning</span></span><span><i class="sig sig-keywords"></i><span data-i18n="signal.keywords">Keyword search</span></span><span><i class="sig sig-graph"></i><span data-i18n="signal.graph">Knowledge graph</span></span></p>
+        </div>
+        <dl class="modes">
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+
+    <section class="closing" aria-labelledby="closing-title"><div class="closing-inner"><span class="section-label" data-i18n="sky.eyebrow">THE EVIDENCE IS THE POINT</span><h2 id="closing-title" data-i18n="sky.closing">Bring your own documents. Keep the trail.</h2><p data-i18n="cta.title">Start with your own documents.</p><a class="button button-dark" href="/#workspace" data-i18n="hero.open">Open workspace</a></div><div class="closing-cloud" aria-hidden="true"></div></section>
+  </main>
+  <footer class="site-footer"><span>RAGIFY</span><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span><a href="#top" aria-label="Back to top" data-i18n-attr="aria-label:sky.top">↑</a></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/style.css b/RAG/CODE/frontend/variants/codex-sky-tear/style.css
new file mode 100644
index 0000000..eb738bb
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/style.css
@@ -0,0 +1,23 @@
+:root{--paper:#f5f7fb;--surface:#fff;--ink:#112337;--slate:#4c6271;--faint:#617989;--rule:#d7e0e6;--blue:#1764aa;--marker:#ffe17a;--ease-out:cubic-bezier(.16,1,.3,1);font:16px/1.55 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--ink);background:var(--paper);font-synthesis:none;-webkit-font-smoothing:antialiased}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-width:320px}button{font:inherit;cursor:pointer}a{color:inherit;text-decoration:none}a:hover{text-decoration:none}p,h1,h2{margin:0}h1,h2{letter-spacing:-.055em;line-height:1.04}svg{display:block}:focus-visible{outline:3px solid #0c4285;outline-offset:4px}button:focus-visible{outline-offset:3px}
+.site-header{position:absolute;inset:0 0 auto;z-index:20;color:#102d4c}.nav-wrap{width:min(1510px,calc(100% - 76px));height:86px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:24px;border-bottom:1px solid rgba(10,57,102,.25)}.brand{display:inline-flex;align-items:center;gap:10px;font-weight:850;letter-spacing:-.045em;font-size:22px}.brand-mark{width:31px;height:31px;fill:#12345d;stroke:#12345d;stroke-width:1.5}.site-header nav{display:flex;align-items:center;gap:clamp(16px,2vw,34px);font-size:14px;font-weight:700}.site-header nav>a:not(.nav-cta):hover,.text-link:hover,.story-link:hover{text-decoration:underline;text-underline-offset:5px}.lang-switch{display:flex;align-items:center;padding:3px;border:1px solid rgba(17,49,77,.35);border-radius:99px}.lang-switch button{border:0;background:transparent;padding:5px 8px;color:#2e5775;font-size:11px;font-weight:800;border-radius:99px}.lang-switch button[aria-pressed=true]{background:#12375c;color:#fff}.nav-cta{padding:10px 17px;border-radius:99px;background:#153b5d;color:#fff;white-space:nowrap}.nav-cta:hover,.button-dark:hover{background:#25567c}
+.sky{position:relative;isolation:isolate;min-height:780px;min-height:100svh;overflow:hidden;background:linear-gradient(180deg,#82c5f4 0%,#76c3f5 48%,#bce2f7 100%)}.sky:before{content:"";position:absolute;inset:0;z-index:-2;background:radial-gradient(ellipse 37% 23% at 73% 16%,rgba(255,255,255,.25),transparent 70%),radial-gradient(ellipse 30% 16% at 20% 73%,rgba(255,255,255,.3),transparent 75%)}.cloud{position:absolute;z-index:-1;height:120px;width:380px;filter:blur(4px);opacity:.65;background:radial-gradient(ellipse 25% 48% at 17% 65%,#fff 98%,transparent 100%),radial-gradient(ellipse 29% 62% at 42% 45%,#fff 98%,transparent 100%),radial-gradient(ellipse 33% 52% at 69% 64%,#fff 98%,transparent 100%)}.cloud-one{top:18%;left:-85px;transform:scale(.8)}.cloud-two{top:10%;right:-90px;transform:scale(1.15)}.cloud-three{bottom:12%;right:19%;transform:scale(.55);opacity:.35}.sky-grid{width:min(1510px,calc(100% - 76px));min-height:780px;min-height:100svh;margin:auto;padding:145px 0 75px;display:grid;grid-template-columns:minmax(0,1fr) minmax(380px,1fr);align-items:center;gap:2vw}.sky-copy{position:relative;z-index:4;max-width:710px}.eyebrow,.section-label{display:block;font-size:12px;font-weight:850;letter-spacing:.24em}.eyebrow{margin-bottom:25px;color:#174a72}.sky h1{font-family:Georgia,"Iowan Old Style",serif;font-weight:500;font-size:clamp(58px,5.8vw,106px);letter-spacing:-.075em;line-height:.99;color:#092e4e;text-wrap:balance}.lede{max-width:53ch;margin-top:30px;font-size:clamp(17px,1.45vw,21px);line-height:1.55;color:#214a67}.hero-actions{display:flex;align-items:center;flex-wrap:wrap;gap:20px;margin-top:34px}.button{display:inline-flex;align-items:center;justify-content:center;min-height:51px;padding:12px 23px;border-radius:3px;font-size:14px;font-weight:800}.button-dark{background:#12375c;color:#fff;box-shadow:5px 6px 0 rgba(12,57,94,.18)}.text-link{border:0;padding:10px 0;background:none;color:#123b5b;font-size:14px;font-weight:800}.present-link{border-left:1px solid rgba(20,58,89,.3);padding-left:20px}.sky-bottom{position:absolute;bottom:22px;left:38px;right:38px;display:flex;justify-content:space-between;align-items:center;font-size:11px;font-weight:800;letter-spacing:.22em;color:#24577a}.sky-bottom span:nth-child(2){font-size:24px;font-weight:300}
+.tear-scene{position:relative;min-height:640px;filter:drop-shadow(0 30px 34px rgba(18,66,102,.14))}.source-sheet{position:absolute;inset:9% 6% 5% 7%;padding:11% 10%;background:#183145;color:#f3eee2;transform:rotate(3deg);box-shadow:14px 18px 0 rgba(12,52,80,.16)}.source-sheet:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent,transparent 28px,rgba(255,255,255,.035) 29px,transparent 30px);pointer-events:none}.sheet-top,.sheet-foot{display:flex;justify-content:space-between;font-size:11px;font-weight:700;letter-spacing:.16em;color:#b9d1dc}.sheet-lines{display:grid;gap:10px;margin-top:57px}.sheet-lines i{display:block;width:88%;height:8px;background:#6f8993;opacity:.3}.sheet-lines i:nth-child(2){width:69%}.sheet-lines i:nth-child(3){width:80%}.sheet-lines.lower{margin-top:35px}.source-sheet p{position:relative;max-width:16ch;margin:30px 0 0;font-family:Georgia,serif;font-size:clamp(31px,3.2vw,55px);line-height:1.16;letter-spacing:-.035em}.source-sheet p:after{content:"";position:absolute;left:-2%;right:2%;bottom:-8px;height:14px;background:#f9d984;opacity:.8;z-index:-1;transform:rotate(-2deg)}.sheet-foot{position:absolute;bottom:10%;right:11%}.tear-edge,.tear-hole{position:absolute;inset:0;clip-path:polygon(28% 7%,39% 10%,47% 5%,55% 10%,67% 6%,75% 15%,87% 17%,82% 29%,92% 40%,86% 50%,93% 63%,84% 72%,82% 85%,70% 82%,60% 91%,49% 86%,40% 93%,31% 84%,20% 80%,23% 67%,13% 59%,20% 48%,12% 37%,22% 29%,19% 17%)}.tear-edge{background:#fffdf5;transform:scale(1.05) rotate(-1deg)}.tear-hole{background:#183145}.tear-hole .source-sheet{inset:4% 4% 4% 10%;padding:12% 12% 12% 17%;box-shadow:none}.floating-citation{z-index:2}
+.floating-citation{position:absolute;right:0;bottom:16%;padding:10px 17px;background:#ffe17a;color:#122e44;font:800 23px/1 Georgia,serif;transform:rotate(8deg);box-shadow:6px 8px 0 #2f7099}
+.reveal-section{position:relative;padding:115px max(38px,calc((100vw - 1320px)/2)) 130px;background:#f5f4ed;text-align:center;overflow:hidden}.reveal-section:before{content:"";position:absolute;top:0;left:0;right:0;height:25px;background:linear-gradient(176deg,#bce3f8 45%,transparent 46%)}.reveal-section .section-label{color:#3d6c76}.reveal-section h2{max-width:950px;margin:25px auto 18px;font:500 clamp(46px,5vw,86px)/1.02 Georgia,serif;color:#183347;text-wrap:balance}.reveal-intro{max-width:580px;margin:auto;color:#516878;font-size:19px;line-height:1.6}.collage-layout{position:relative;max-width:1130px;min-height:650px;margin:75px auto 0;display:flex;align-items:center;justify-content:flex-end}.statue{position:absolute;left:0;bottom:-15px;width:43%;height:590px;z-index:1;filter:drop-shadow(14px 12px 0 #d9e5e2)}.statue svg{position:relative;z-index:2;width:100%;height:100%;filter:grayscale(.2)}.statue-circle{position:absolute;width:110%;aspect-ratio:1;left:-20%;top:2%;border-radius:50%;background:#d9e5e2}.statue-tag{position:absolute;z-index:3;left:-3%;bottom:5%;padding:8px 12px;background:#203d4b;color:#fff;font-size:10px;font-weight:800;letter-spacing:.18em;transform:rotate(-6deg)}.interface-card{position:relative;z-index:3;width:69%;padding:24px 28px 28px;text-align:left;background:#fff;box-shadow:0 22px 55px rgba(28,62,75,.14);border:1px solid #dbe3e0;transform:rotate(1deg)}.interface-top{display:flex;justify-content:space-between;padding-bottom:22px;border-bottom:1px solid #dce5e8;color:#4e7180;font-size:11px;font-weight:850;letter-spacing:.15em}.interface-dots{color:#7baec4;letter-spacing:.4em}.interface-question{display:flex;gap:20px;padding:28px 0;border-bottom:1px solid #e0e8e8}.interface-question>span,.answer-label{font-family:Georgia,serif;font-size:30px;color:#2e7f91}.interface-question p{font:500 clamp(19px,2vw,28px)/1.25 Georgia,serif}.interface-answer{position:relative;display:flex;gap:20px;padding:34px 10px 85px 0}.interface-answer p{font:500 clamp(22px,2.6vw,38px)/1.25 Georgia,serif;letter-spacing:-.035em}.citation{position:absolute;right:0;bottom:40px;padding:5px 9px;background:#ffe17a;color:#233a44;font-size:14px;font-weight:800}.source-card{position:relative;width:88%;margin:0 0 -95px auto;padding:20px 24px;background:#183b46;color:#f8f9f5;box-shadow:12px 14px 0 #bfd4d1;transform:rotate(-3deg)}.source-card-head{display:flex;align-items:center;gap:9px;color:#b8d2d8;font-size:12px;font-weight:700}.source-card-head span:last-child{margin-left:auto;color:#ffe17a}.source-dot{width:7px;height:7px;border-radius:50%;background:#ffe17a}.source-card p{margin-top:17px;font:500 clamp(17px,1.6vw,23px)/1.38 Georgia,serif}.story-link{display:inline-flex;align-items:center;gap:36px;margin-top:42px;padding-bottom:8px;border-bottom:2px solid #1a5268;color:#1a5268;font-weight:750}.story-link span:last-child{font-size:24px}
+.story-intro{padding:72px 24px 28px;background:var(--paper);text-align:center}.story-intro .section-label{color:#467688}.story-intro p{max-width:560px;margin:15px auto 0;color:var(--slate);font-size:18px}
+.hero{height:1000vh;position:relative;background:var(--paper)}.hero-pin{position:sticky;top:0;height:100vh;width:min(1480px,calc(100% - 48px));margin:0 auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:40px;align-items:center;overflow:hidden}.story{display:flex;flex-direction:column;gap:36px;align-self:center}.steps{display:flex;flex-wrap:wrap;gap:14px 22px}.phase p{margin-bottom:8px;font-size:13px;font-weight:700;color:var(--slate)}.phase>div{display:flex;gap:6px}.steps button{width:34px;height:34px;padding:0;border:1.5px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--faint);font-size:13px;font-weight:700;font-variant-numeric:tabular-nums;transition:background-color .3s,color .3s,transform .3s}.steps button:hover{border-color:var(--blue);color:var(--blue)}.steps button.done{border-color:var(--blue);background:var(--blue);color:#fff}.steps button[aria-current=step]{border-color:var(--ink);background:var(--ink);color:#fff;transform:scale(1.14)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;transform:translateY(10px);visibility:hidden;transition:opacity .35s,transform .45s,visibility 0s linear .35s}.captions article.active{opacity:1;transform:none;visibility:visible;transition:opacity .45s .08s,transform .55s .08s,visibility 0s}.captions h2{display:flex;align-items:baseline;gap:14px;font-size:clamp(32px,3.2vw,48px);font-family:Georgia,serif;font-weight:500;letter-spacing:-.04em}.caption-n{font:700 .5em system-ui,sans-serif;letter-spacing:0;color:var(--blue)}.captions p{margin-top:16px;max-width:34ch;font-size:clamp(17px,1.35vw,21px);line-height:1.55;color:var(--slate)}.hero-art{position:relative;height:min(860px,calc(100vh - 100px));min-width:0;background:#f5f7fb;border:1px solid #dce5e9;box-shadow:15px 15px 0 #dce9ed}.hero-art:before{content:"RAGIFY / THE WORKED EXAMPLE";position:absolute;z-index:1;top:14px;left:20px;color:#597487;font-size:10px;font-weight:800;letter-spacing:.18em;pointer-events:none}#hero-canvas{display:block;width:100%;height:100%}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid var(--rule);border-radius:8px;background:#fff;box-shadow:0 8px 24px rgba(17,26,54,.12);font-size:13.5px;line-height:1.45;color:var(--ink);pointer-events:none}.story-tip[hidden]{display:none}.scroll-hint{position:absolute;left:0;right:0;bottom:5px;text-align:center;font-size:12px;color:var(--faint);transition:opacity .4s}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}
+.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:var(--paper)}body.presenting .hero-art{height:calc(100vh - 8vh)}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:var(--slate);font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--ink)}.present-bar button:hover{border-color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.modes-section{padding:115px max(38px,calc((100vw - 1300px)/2)) 130px;background:#e9f1f2}.modes-section>.section-label{margin-bottom:55px;color:#48717b}.container.split{display:grid;grid-template-columns:38% 1fr;gap:8%;align-items:start}.split-intro{position:sticky;top:30px}.split-intro h2{font:500 clamp(52px,4.5vw,78px)/1 Georgia,serif;color:#193b49}.split-intro>p:not(.signal-key){margin-top:25px;max-width:42ch;color:#4c6872;font-size:18px;line-height:1.6}.signal-key{display:flex;flex-wrap:wrap;gap:12px 18px;margin-top:35px;color:#476872;font-size:12px;font-weight:700}.signal-key>span{display:inline-flex;align-items:center;gap:6px}.sig{display:inline-block;width:9px;height:9px;border-radius:50%;background:#dd7759}.sig-keywords{background:#8667c8}.sig-graph{background:#128c82}.sig-none{background:#677985}.modes{display:grid;gap:0;margin:0}.modes>div{padding:23px 0;border-top:1px solid #b8cdd0}.modes>div:last-child{border-bottom:1px solid #b8cdd0}.modes dt{display:flex;align-items:center;gap:15px;font:500 clamp(23px,2.2vw,34px)/1.2 Georgia,serif}.sigs{display:inline-flex;gap:3px;min-width:33px}.modes dd{margin:8px 0 0 48px;color:#4d6871;font-size:15px;line-height:1.5}
+.closing{position:relative;min-height:520px;display:grid;place-items:center;overflow:hidden;background:#86c9f2;text-align:center}.closing-inner{position:relative;z-index:2;padding:90px 20px}.closing h2{max-width:810px;margin:20px auto;font:500 clamp(52px,5.4vw,88px)/1 Georgia,serif;color:#123552}.closing p{margin-bottom:28px;color:#234e6c;font-size:18px}.closing-cloud{position:absolute;bottom:-110px;left:-6%;width:112%;height:250px;border-radius:50%;background:#f5f4ed;filter:blur(18px);opacity:.6}.site-footer{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:33px max(38px,calc((100vw - 1320px)/2));background:#183b4d;color:#ecf3f1;font-size:13px}.site-footer span:first-child{font-size:19px;font-weight:850;letter-spacing:-.04em}.site-footer a{font-size:25px}
+@media(max-width:1050px){.sky-grid{grid-template-columns:1fr 45%;gap:0}.sky h1{font-size:clamp(56px,6.4vw,78px)}.tear-scene{min-height:570px}.source-sheet p{font-size:34px}.site-header nav{gap:16px}.collage-layout{min-height:600px}.interface-card{width:72%}}
+@media(max-width:760px){.nav-wrap{width:calc(100% - 32px);height:70px}.site-header nav>a:not(.nav-cta){display:none}.site-header nav{gap:10px}.nav-cta{padding:8px 11px;font-size:11px}.brand{font-size:19px}.brand-mark{width:25px;height:25px}.sky-grid{width:calc(100% - 38px);padding:110px 0 50px;grid-template-columns:1fr;min-height:0}.sky-copy{max-width:680px}.sky h1{font-size:clamp(48px,11vw,72px)}.lede{margin-top:20px;font-size:16px}.hero-actions{margin-top:25px;gap:14px}.button{min-height:46px}.tear-scene{width:min(480px,100%);min-height:440px;margin:25px auto 0}.source-sheet{inset:4% 5% 3% 7%;padding:9%}.source-sheet p{font-size:clamp(27px,7vw,38px)}.sheet-lines{margin-top:32px}.sky-bottom{display:none}.reveal-section{padding:95px 20px 85px}.reveal-section h2{font-size:clamp(44px,9vw,62px)}.reveal-intro{font-size:16px}.collage-layout{display:block;min-height:0;margin-top:45px}.statue{position:relative;width:min(330px,85%);height:290px;margin:0 auto -55px;left:auto;bottom:auto}.statue svg{height:100%}.statue-circle{width:90%;left:5%;top:0}.statue-tag{bottom:22%}.interface-card{width:100%;padding:17px 18px 24px;transform:rotate(0)}.interface-answer{padding-bottom:67px}.interface-answer p{font-size:24px}.source-card{width:96%;margin-bottom:-60px;padding:16px}.story-link{margin-top:100px}.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px;align-items:start}.story{gap:12px;padding-top:20px}.steps{gap:7px 12px}.phase p{margin-bottom:4px;font-size:11px}.phase>div{gap:4px}.steps button{width:27px;height:27px;font-size:11px}.captions h2{font-size:25px}.captions p{margin-top:6px;max-width:none;font-size:15px}.hero-art{height:100%;box-shadow:6px 6px 0 #dce9ed}.hero-art:before{font-size:8px}.modes-section{padding:82px 24px 95px}.container.split{grid-template-columns:1fr;gap:35px}.split-intro{position:static}.split-intro h2{font-size:54px}.signal-key{margin-top:22px}.closing{min-height:450px}.closing h2{font-size:clamp(48px,9vw,68px)}.site-footer{padding:25px 20px;flex-wrap:wrap}.site-footer span:nth-child(2){order:3;flex-basis:100%;font-size:11px}body.presenting .hero-pin{display:flex;flex-direction:column;gap:8px;padding:10px 18px 75px}body.presenting .story{width:100%;padding:0}body.presenting .captions h2{font-size:27px}body.presenting .captions p{font-size:15px}body.presenting .steps button{width:27px;height:27px;font-size:11px}body.presenting .hero-art{width:100%;height:auto;flex:1;min-height:0}body.presenting .present-bar{left:18px;bottom:16px}}
+@media(max-width:420px){.nav-wrap{width:calc(100% - 24px)}.brand{font-size:17px}.site-header nav{gap:6px}.lang-switch button{padding:4px 5px}.nav-cta{font-size:10px}.sky-grid{width:calc(100% - 32px)}.sky h1{font-size:46px}.tear-scene{min-height:390px}.source-sheet p{font-size:26px}.hero-pin{width:calc(100% - 22px)}.story{padding-top:12px}.steps{gap:5px 8px}.phase p{font-size:10px}.phase>div{gap:3px}.steps button{width:25px;height:25px}.captions h2{font-size:22px}.captions p{font-size:13.5px}.hero-art:before{display:none}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:760px;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);padding:48px 0}.hero-pin.reduced .hero-art{height:650px}.scroll-hint{display:none}}
+@media(prefers-reduced-motion:reduce) and (max-width:760px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 420px;min-height:0;padding:30px 0}.hero-pin.reduced .hero-art{height:420px}}
+/* The story is assembled from pinned paper layers; the sky parts as each step plays. */
+.hero{background:#d7e9ef}.hero-pin{grid-template-columns:minmax(290px,32%) minmax(0,1fr);gap:clamp(20px,3vw,48px)}.story{position:relative;z-index:2;padding:28px 22px;background:#f7f5ed;border:1px solid #b7cdd3;box-shadow:8px 9px 0 #a8cbd4}.phase p{font-size:11px;letter-spacing:.08em;text-transform:uppercase}.steps button{border-radius:2px;box-shadow:2px 2px 0 #b9cbd1}.steps button[aria-current=step]{transform:translateY(-3px) rotate(-3deg);background:#153b5d}.captions h2{font-family:Georgia,serif}.hero-art{isolation:isolate;height:min(760px,calc(100vh - 90px));border:7px solid #eff6f4;background:#8dcaf0;box-shadow:12px 14px 0 #9ebdc7}.hero-art:before{z-index:5;top:12px;left:14px;padding:5px 8px;background:#f6f2df;color:#284d60;content:"RAGIFY / 01—10"}.hero-art:after{content:"";position:absolute;z-index:0;inset:0;background:radial-gradient(ellipse 50% 28% at 56% 16%,#d8eef6,transparent 80%),linear-gradient(180deg,#8ecbf2,#c9e4ed)}#story-stage{--reveal:1;position:relative;z-index:1;width:100%;height:100%;overflow:hidden;padding:42px clamp(14px,3vw,35px) 28px}.scene{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;gap:clamp(8px,1.3vh,16px);overflow:hidden}.scene-heading{display:flex;justify-content:space-between;gap:10px;align-items:center;min-height:32px;font-size:12px;font-weight:800;color:#17384b}.scene-heading>span:last-child{max-width:74%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-align:right}.paper{position:relative;min-width:0;padding:13px 15px;background:#fffdf4;border:1px solid #9bb5bf;box-shadow:4px 5px 0 #6ea6bb;color:#173747;transform:translateX(calc((1 - var(--reveal)) * (38px + var(--order) * 5px)));opacity:calc(.12 + .88 * var(--reveal));overflow:hidden}.paper:nth-child(2n){background:#f4f6ec;box-shadow:4px 5px 0 #a3bdbe}.paper:nth-child(3n){background:#eaf1ed}.pin{position:absolute;top:8px;right:10px;width:9px;height:9px;background:#dd7855;border:2px solid #f6c7a5;border-radius:50%;box-shadow:1px 2px 1px #697f87}.paper-label{display:block;max-width:calc(100% - 13px);color:#476578;font-size:10px;font-weight:850;line-height:1.25;letter-spacing:.08em;text-transform:uppercase;overflow-wrap:anywhere}.paper strong{display:block;margin-top:7px;font:600 clamp(13px,1.25vw,19px)/1.25 Georgia,serif;overflow-wrap:anywhere}.paper p{margin-top:7px;font-size:clamp(12px,1vw,15px);line-height:1.38;overflow-wrap:anywhere}.paper small{display:block;margin-top:8px;color:#365669;font-size:11px;line-height:1.28;overflow-wrap:anywhere}.paper em{display:inline-block;margin-top:9px;padding:3px 6px;background:#ffe17a;color:#3b3c37;font-size:10px;font-style:normal;font-weight:800}.cloud-curtain{position:absolute;z-index:4;top:0;bottom:0;width:52%;pointer-events:none;background:radial-gradient(ellipse 32% 23% at 32% 11%,#f3fbfc 98%,transparent 100%),radial-gradient(ellipse 40% 27% at 72% 33%,#f3fbfc 98%,transparent 100%),radial-gradient(ellipse 45% 27% at 38% 61%,#f3fbfc 98%,transparent 100%),linear-gradient(#f3fbfc,#d9edf5);opacity:.95}.cloud-curtain.left{left:0;transform:translateX(calc(-104% * var(--reveal)))}.cloud-curtain.right{right:0;transform:translateX(calc(104% * var(--reveal)))}.scene-center{flex:1;display:flex;align-items:center;justify-content:center;gap:14px}.document-row .document,.intro-docs .document{flex:1;max-width:230px;min-height:210px}.document-row .document:nth-child(2),.intro-docs .document:nth-child(2){transform:translateY(calc((1 - var(--reveal)) * 24px)) rotate(2deg)}.document-row .document:nth-child(3),.intro-docs .document:nth-child(3){transform:translateY(calc((1 - var(--reveal)) * -24px)) rotate(-3deg)}.document small{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}.question-slip,.ocr-slip{align-self:center;width:min(84%,600px);text-align:center}.question-mark{font:700 42px Georgia,serif}.passage-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));gap:9px;flex:1;min-height:0}.passage-grid .passage{padding:8px 9px}.passage-grid .passage strong{margin-top:3px;font-size:11px}.passage-grid .passage p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:3px;font-size:11px}.passage-grid .paper-label{font-size:8px}.cluster-board{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:15px;align-items:stretch}.cluster{display:flex;flex-direction:column;justify-content:space-between}.cluster.topic-0{background:#fff2e8}.cluster.topic-1{background:#f0ebfa}.cluster.topic-2{background:#e2f3ee}.point-row{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.point{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#1764aa;color:#fff;font-size:12px;font-weight:800;box-shadow:3px 3px 0 #9cc5d1}.topic-1 .point{background:#7656a4}.topic-2 .point{background:#178576}.vector-slip{align-self:center;width:min(75%,550px)}.index-board,.search-board{display:flex;flex:1;flex-direction:column;justify-content:center;gap:18px}.index-layer,.search-layer{min-height:130px}.chip-flow{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.id-chip{display:inline-block;padding:4px 7px;background:#e1edf3;border:1px solid #adc4cd;color:#284357;font-size:11px;font-weight:700;overflow-wrap:anywhere}.merged{background:#fff0c8}.graph-board{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(3,minmax(0,1fr));gap:10px}.graph-start{grid-column:1;grid-row:1/3}.graph-end{grid-column:3;grid-row:2/4;background:#fff1bf}.entity{display:flex;flex-direction:column;justify-content:center}.entity-0{grid-column:2;grid-row:1}.entity-1{grid-column:2;grid-row:2}.entity-2{grid-column:3;grid-row:1}.entity-3{grid-column:2;grid-row:3}.entity-4{grid-column:1;grid-row:3}.ask-board,.expand-board{flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px}.ask-slip,.ask-vector{width:min(80%,650px);align-self:center}.ask-slip p{font:500 clamp(21px,2.4vw,34px)/1.2 Georgia,serif}.expand-board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));align-items:center}.route-slip{background:#e7f2ec}.found-slip{background:#fff0bf}.rank-board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:12px;flex:1}.rank-slip{display:flex;flex-direction:column}.rank-slip b{font:700 24px Georgia,serif;color:#174f70}.rank-slip small{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.rank-slip em{margin-top:auto;width:max-content}.rank-slip.dropped{opacity:calc(.5 + .5 * var(--reveal));filter:grayscale(.7)}.rank-slip.dropped em{background:#d9dedc}.answer-paper{padding:20px 24px;background:#fff8e7}.answer-text{font:500 clamp(18px,2vw,29px)/1.28 Georgia,serif!important}.answer-text sup{margin-left:2px;padding:1px 3px;background:#ffe17a;font:800 12px system-ui,sans-serif}.source-board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;flex:1;min-height:0}.source-slip{display:flex;flex-direction:column;justify-content:center}.source-slip small{font-size:clamp(11px,1vw,14px)}.scroll-hint{z-index:6;bottom:0;padding:5px;background:#fffdf4;color:#30556b}.present-bar button{border-radius:2px;box-shadow:2px 3px 0 #a5c3cb}body.presenting .hero-pin{background:#d7e9ef;grid-template-columns:minmax(290px,31%) minmax(0,1fr)}body.presenting .story{align-self:center;padding:25px}body.presenting .present-bar{z-index:7;left:4vw;bottom:5vh;padding:8px;background:#f7f5ed;box-shadow:5px 5px 0 #a8cbd4}body.presenting .hero-art{height:90vh}body.presenting .captions p{font-size:clamp(18px,1.55vw,24px)}
+@media(max-width:760px){.hero-pin{width:calc(100% - 18px);grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:5px}.story{width:100%;gap:6px;padding:8px 10px;box-shadow:3px 3px 0 #a8cbd4}.phase p{font-size:9px}.steps{gap:5px}.steps button{width:25px;height:25px;font-size:10px}.captions h2{font-size:22px}.captions p{font-size:12px;line-height:1.25;margin-top:4px}.hero-art{height:100%;box-shadow:3px 3px 0 #9ebdc7;border-width:4px}#story-stage{padding:9px 9px 16px}.scene{gap:5px}.scene-heading{min-height:20px;font-size:9px}.paper{padding:7px 8px;box-shadow:2px 2px 0 #6ea6bb}.pin{top:4px;right:4px;width:7px;height:7px}.paper-label{font-size:8px}.paper strong{font-size:11px;margin-top:4px}.paper p{font-size:10px;margin-top:4px}.paper small{font-size:9px;margin-top:4px}.paper em{font-size:8px;margin-top:5px}.document-row .document,.intro-docs .document{min-height:150px}.passage-grid{gap:4px}.passage-grid .passage{padding:4px}.passage-grid .passage p{font-size:8px}.passage-grid .passage strong{font-size:9px}.passage-grid .paper-label{font-size:7px}.cluster-board{gap:5px}.point-row{gap:4px;margin:8px 0}.point{width:23px;height:23px;font-size:9px}.index-board,.search-board{gap:7px}.index-layer,.search-layer{min-height:0}.id-chip{font-size:9px;padding:2px 3px}.chip-flow{gap:3px;margin-top:6px}.graph-board{gap:4px}.ask-board,.expand-board{gap:8px}.ask-slip,.ask-vector{width:96%}.ask-slip p{font-size:18px}.expand-board{grid-template-columns:1fr;grid-template-rows:auto auto auto;align-content:center}.rank-board{gap:4px}.rank-slip b{font-size:17px}.rank-slip small{font-size:8px}.answer-paper{padding:9px}.answer-text{font-size:17px!important}.source-board{gap:4px}.source-slip small{font-size:9px}.scroll-hint{font-size:9px}body.presenting .hero-pin{padding:7px 8px 60px;gap:5px}body.presenting .story{padding:5px 8px}body.presenting .steps button{width:24px;height:24px;font-size:9px}body.presenting .captions h2{font-size:21px}body.presenting .captions p{font-size:11px;line-height:1.25}body.presenting .hero-art{height:auto;flex:1;min-height:0}body.presenting .present-bar{left:10px;bottom:10px;padding:4px}.present-bar button{min-width:36px;min-height:36px}}
+@media(max-width:420px){.hero-pin{width:calc(100% - 12px)}.phase>div{gap:2px}.steps button{width:23px;height:23px}.scene-heading>span:last-child{max-width:66%}.document-row .document,.intro-docs .document{min-height:120px}.source-board{grid-template-columns:1fr;gap:4px}.source-slip{padding:5px 7px}.source-slip small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.answer-paper{flex:0 0 auto}}
+@media(prefers-reduced-motion:reduce){#story-stage{--reveal:1!important}.paper,.cloud-curtain{transform:none!important;opacity:1!important}.cloud-curtain{display:none}.hero-pin.reduced{background:#d7e9ef}.hero-pin.reduced .hero-art{height:650px}body.presenting .hero-pin{height:100vh}body.presenting .hero-art{height:auto}}
+@media(prefers-reduced-motion:reduce) and (max-width:760px){.hero-pin.reduced{display:flex;flex-direction:column;height:auto;min-height:720px;padding:12px 0}.hero-pin.reduced .hero-art{width:100%;height:510px;flex:none}}
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs b/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs
new file mode 100644
index 0000000..174a90e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs
@@ -0,0 +1,98 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory, example, GRAPH, PATH, RERANK, STAGE_COUNT } from '../../js/story.mjs';
+
+addStrings({
+  en: {
+    'sky.eyebrow': 'THE EVIDENCE IS THE POINT',
+    'sky.tearLabel': 'A torn sky reveals a cited source passage',
+    'sky.top': 'Back to top',
+    'sky.source': 'SOURCE / PASSAGE 02',
+    'sky.passage': 'In September, Nortrans missed two shipments because of a strike.',
+    'sky.answer': 'The answer is only the beginning.',
+    'sky.intro': 'Lift the surface. Follow a citation. Find the passage that supports the sentence.',
+    'sky.document': 'A QUESTION, WITH ITS RECEIPTS',
+    'sky.question': 'Why were Lisbon deliveries delayed in September?',
+    'sky.response': 'Lisbon deliveries slipped 9 days after the Porto warehouse switched to RouteOne, and Nortrans missed two shipments in September.',
+    'sky.panelSource': 'Supplier contract · p. 2',
+    'sky.panelPassage': 'In September, Nortrans missed two shipments because of a strike.',
+    'sky.storyKicker': 'THE STORY UNDER THE SURFACE',
+    'sky.modeKicker': 'SIX WAYS THROUGH THE ARCHIVE',
+    'sky.closing': 'Bring your own documents. Keep the trail.',
+    'sky.toStory': 'Explore the ten steps',
+    'collage.example': 'WORKED EXAMPLE', 'collage.passage': 'PASSAGE', 'collage.page': 'PAGE',
+    'collage.semantic': 'NEO4J / VECTOR', 'collage.lexical': 'BM25 / KEYWORD',
+    'collage.fusion': 'MERGED BY RANK FUSION', 'collage.route': 'GRAPH WALK',
+    'collage.scores': 'EXAMPLE RERANKER SCORES', 'collage.source': 'SOURCE',
+    'collage.candidates': 'CANDIDATES', 'collage.answer': 'CITED ANSWER',
+  },
+  fr: {
+    'sky.eyebrow': 'LA PREUVE FAIT LA DIFFÉRENCE',
+    'sky.tearLabel': 'Une déchirure dans le ciel révèle un passage source cité',
+    'sky.top': 'Retour en haut',
+    'sky.source': 'SOURCE / PASSAGE 02',
+    'sky.passage': 'En septembre, Nortrans a manqué deux livraisons en raison d’une grève.',
+    'sky.answer': 'La réponse n’est que le début.',
+    'sky.intro': 'Soulevez la surface. Suivez une citation. Retrouvez le passage qui étaye la phrase.',
+    'sky.document': 'UNE QUESTION, AVEC SES PREUVES',
+    'sky.question': 'Pourquoi les livraisons à Lisbonne ont-elles été retardées en septembre ?',
+    'sky.response': 'Les livraisons à Lisbonne ont eu 9 jours de retard après le passage de l’entrepôt de Porto à RouteOne, et Nortrans a manqué deux livraisons en septembre.',
+    'sky.panelSource': 'Contrat fournisseur · p. 2',
+    'sky.panelPassage': 'En septembre, Nortrans a manqué deux livraisons en raison d’une grève.',
+    'sky.storyKicker': 'L’HISTOIRE SOUS LA SURFACE',
+    'sky.modeKicker': 'SIX CHEMINS DANS LES ARCHIVES',
+    'sky.closing': 'Apportez vos documents. Gardez la trace.',
+    'sky.toStory': 'Explorer les dix étapes',
+    'collage.example': 'EXEMPLE ILLUSTRÉ', 'collage.passage': 'PASSAGE', 'collage.page': 'PAGE',
+    'collage.semantic': 'NEO4J / VECTEURS', 'collage.lexical': 'BM25 / MOTS-CLÉS',
+    'collage.fusion': 'FUSION DES RANGS', 'collage.route': 'PARCOURS DU GRAPHE',
+    'collage.scores': 'SCORES DU RECLASSEUR DANS CET EXEMPLE', 'collage.source': 'SOURCE',
+    'collage.candidates': 'CANDIDATS', 'collage.answer': 'RÉPONSE CITÉE',
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+document.title = `RAGIFY — ${t('sky.answer')}`;
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+const stageEl = document.getElementById('story-stage');
+const escapeHtml = value => String(value).replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[ch]);
+const pin = (content, className = '', index = 0) => `<div class="paper ${className}" style="--order:${index}"><span class="pin" aria-hidden="true"></span>${content}</div>`;
+const label = (text, className = '') => `<span class="paper-label ${className}">${escapeHtml(text)}</span>`;
+const passage = (data, id, compact = false) => {
+  const c = data.chunks[id];
+  return pin(`${label(`${data.text.docs[c.doc]} · ${data.l.page} ${c.page}`)}<strong>${escapeHtml(data.l.yourDocs)} / ${id + 1}</strong><p>${escapeHtml(c.text)}</p>`, `passage ${compact ? 'compact' : ''}`, id);
+};
+const ids = (data, values) => values.map(id => `<span class="id-chip">${escapeHtml(data.text.docs[data.chunks[id].doc])} · ${id + 1}</span>`).join('');
+const scene = (stage, data) => {
+  const L = key => t(`collage.${key}`);
+  const heading = (k, detail = '') => `<div class="scene-heading">${label(L('example'))}<span>${escapeHtml(detail || L(k))}</span></div>`;
+  const docs = data.text.docs.map((doc, i) => pin(`${label(data.text.kinds[i])}<strong>${escapeHtml(doc)}</strong><small>${escapeHtml(data.chunks[i * 4].text)}</small>${i === 0 ? `<em>${escapeHtml(data.l.ocr)} · ${escapeHtml(data.text.notes[1])}</em>` : ''}`, 'document', i)).join('');
+  if (stage === 0) return `${heading('example', data.text.question)}<div class="scene-center intro-docs">${docs}</div>${pin(`<span class="question-mark">?</span><p>${escapeHtml(data.text.question)}</p>`, 'question-slip', 3)}`;
+  if (stage === 1) return `${heading('example', data.l.yourDocs)}<div class="scene-center document-row">${docs}</div>${pin(`${label(data.text.docs[0])}<p>${escapeHtml(data.text.notes[1])}</p>`, 'ocr-slip', 3)}`;
+  if (stage === 2) return `${heading('passage', data.text.docs[0])}<div class="passage-grid">${data.chunks.map(c => passage(data, c.i, true)).join('')}</div>`;
+  if (stage === 3) return `${heading('semantic', data.l.numbers)}<div class="cluster-board">${data.clusters.map((cluster, i) => pin(`${label(cluster.name)}<div class="point-row">${cluster.members.map(id => `<span class="point">${id + 1}</span>`).join('')}</div><small>${escapeHtml(data.chunks[cluster.members[0]].text)}</small>`, `cluster topic-${i}`, i)).join('')}</div>${pin(`${label(data.l.vector)}<p>${escapeHtml(data.text.notes[3])}</p>`, 'vector-slip', 4)}`;
+  if (stage === 4) return `${heading('semantic', data.text.notes[4])}<div class="index-board">${pin(`${label(L('semantic'))}<div class="chip-flow">${ids(data, data.dense)}</div>`, 'index-layer', 0)}${pin(`${label(L('lexical'))}<div class="chip-flow">${ids(data, data.sparseRank)}</div>`, 'index-layer', 1)}</div>`;
+  if (stage === 5) return `${heading('route', data.text.notes[5])}<div class="graph-board">${pin(`${label(L('passage'))}<p>${escapeHtml(data.chunks[1].text)}</p>`, 'graph-start', 0)}${data.entities.map((entity, i) => pin(`${label(entity.name)}<small>${escapeHtml(data.text.types[entity.type])} · ${escapeHtml(entity.from.map(id => String(id + 1)).join(', '))}</small>`, `entity entity-${i}`, i + 1)).join('')}${pin(`${label(data.text.relations[3])}<p>${escapeHtml(data.chunks[6].text)}</p>`, 'graph-end', 7)}</div>`;
+  if (stage === 6) return `${heading('semantic', data.l.question)}<div class="ask-board">${pin(`${label(data.l.question)}<p>${escapeHtml(data.text.question)}</p>`, 'ask-slip', 0)}${pin(`${label(data.l.vector)}<div class="point-row">${data.dense.map(id => `<span class="point">${id + 1}</span>`).join('')}</div><small>${escapeHtml(data.text.notes[6])}</small>`, 'ask-vector', 1)}</div>`;
+  if (stage === 7) return `${heading('fusion', data.text.question)}<div class="search-board">${pin(`${label(data.l.meaning)}<div class="chip-flow">${ids(data, data.dense)}</div>`, 'search-layer', 0)}${pin(`${label(data.l.keywords)}<div class="chip-flow">${ids(data, data.sparseRank)}</div>`, 'search-layer', 1)}${pin(`${label(L('fusion'))}<div class="chip-flow">${ids(data, data.hybrid)}</div>`, 'search-layer merged', 2)}</div>`;
+  if (stage === 8) {
+    const route = PATH.map(item => item.chunk !== undefined ? `${L('passage')} ${item.chunk + 1}` : data.entities[item.entity].name).join(' → ');
+    return `${heading('route', route)}<div class="expand-board">${passage(data, 1, true)}${pin(`${label(L('route'))}<p>${escapeHtml(route)}</p><small>${escapeHtml(data.text.relations[1])} · ${escapeHtml(data.text.relations[2])} · ${escapeHtml(data.text.relations[3])}</small>`, 'route-slip', 1)}${pin(`${label(data.l.graphAdds.replace('{g}', String(GRAPH.length)).replace('{n}', String(data.fusion.length)))}<p>${escapeHtml(data.chunks[GRAPH[0]].text)}</p><small>${escapeHtml(data.text.docs[data.chunks[GRAPH[0]].doc])} · ${escapeHtml(data.l.page)} ${data.chunks[GRAPH[0]].page}</small>`, 'found-slip', 2)}</div>`;
+  }
+  if (stage === 9) return `${heading('scores', data.text.question)}<div class="rank-board">${RERANK.map(([id, score], i) => pin(`${label(`${i + 1} · ${L('passage')} ${id + 1}`)}<b>${String(score).replace('.', data.lang === 'fr' ? ',' : '.')}</b><small>${escapeHtml(data.chunks[id].text)}</small><em>${escapeHtml(i < data.kept.length ? data.l.kept : data.l.dropped)}</em>`, `rank-slip ${i < data.kept.length ? 'kept' : 'dropped'}`, i)).join('')}</div>`;
+  const answer = data.text.answer.map(([part, cite]) => `${escapeHtml(part)}${cite ? `<sup>[${cite}]</sup>` : ''}`).join('');
+  return `${heading('answer', data.text.question)}${pin(`${label(L('answer'))}<p class="answer-text">${answer}</p>`, 'answer-paper', 0)}<div class="source-board">${data.kept.map((id, i) => pin(`${label(`[${i + 1}] · ${L('source')} · ${data.text.docs[data.chunks[id].doc]} · ${data.l.page} ${data.chunks[id].page}`)}<small>${escapeHtml(data.chunks[id].text)}</small>`, 'source-slip', i + 1)).join('')}</div>`;
+};
+let rendered = '';
+for (const language of ['en', 'fr']) for (let step = 0; step <= STAGE_COUNT; step++) {
+  if (!scene(step, example(language)).includes('class="paper ')) throw new Error(`Missing collage scene ${language}/${step}`);
+}
+initStory(stageEl, { render: ({ stage, local, lang, data, reduced, el }) => {
+  const key = `${stage}:${lang}`;
+  if (key !== rendered) { el.innerHTML = `<div class="cloud-curtain left" aria-hidden="true"></div><div class="cloud-curtain right" aria-hidden="true"></div><div class="scene scene-${stage}">${scene(stage, data)}</div>`; rendered = key; }
+  el.style.setProperty('--reveal', reduced || stage === 0 ? 1 : local);
+  el.dataset.stage = String(stage);
+}});
+document.addEventListener('langchange', () => { document.title = `RAGIFY — ${t('sky.answer')}`; });
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md b/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md
new file mode 100644
index 0000000..d27a942
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md
@@ -0,0 +1,21 @@
+# Vasari shelf variant
+
+A warm paper catalogue, narrow document spines, filter tabs, small navigation arrows and a pulled-out source cover retain the hero's collector structure. The source names are the current RAGIFY example documents; the shelf is illustrative, not a live collection.
+
+## Filing-room motion
+
+The controller's stage and local progress drive a rolling library ladder, 90-degree spine turns and a stamped evidence ledger. The numbered slots and higher shelf are specific to this variant.
+
+- 0: Three source spines occupy numbered intake slots; the ladder waits at the first bay.
+- 1: The ladder travels to the documents; the ledger records extraction and the scanned-page OCR step.
+- 2: A report spine turns into four passage slips, each labelled with source and page.
+- 3: Twelve passage spines file by the example's three topics; the ledger records the vector representation.
+- 4: Two bays file passage spines by vector meaning and BM25 words.
+- 5: The ladder follows the example's passage-to-entity-to-passage route, with source slips at each end.
+- 6: The question files beside its vector and a matching source passage.
+- 7: Meaning and keyword bays feed the merged candidate bay; the ledger stamps the found evidence.
+- 8: The ladder reaches the higher shelf to retrieve passage P07, the graph-only contract clause.
+- 9: Six candidate spines turn in reranker-score order; three stay filed and three recede.
+- 10: The answer note carries [1][2][3]; three numbered slots show their exact source passages.
+
+Reduced motion keeps each finished filing state still. The shared controller supplies scroll, Present navigation, keyboard controls and language updates. Browser rendering was not available in this sandbox; visual layout at the target viewports awaits reviewer inspection.
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html b/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html
new file mode 100644
index 0000000..659da9c
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html
@@ -0,0 +1,110 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#f3efe5">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY — The document shelf</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header" id="top">
+    <nav class="top-nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+      <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a>
+      <div class="nav-right"><a href="#modes" data-i18n="nav.modes">Retrieval modes</a><div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div></div>
+    </nav>
+  </header>
+  <main>
+    <section class="catalogue" aria-labelledby="hero-title">
+      <div class="hero-intro">
+        <p class="eyebrow" data-i18n="shelf.edition">THE DOCUMENT COLLECTION · 01</p>
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+      </div>
+      <div class="catalogue-controls">
+        <div class="filters" role="group" aria-label="Filter documents" data-i18n-attr="aria-label:shelf.filterLabel"><button type="button" data-filter="all" data-i18n="shelf.all">All documents</button><button type="button" data-filter="PDF">PDF</button><button type="button" data-filter="DOCX">DOCX</button><button type="button" data-filter="MD">MD</button><button type="button" data-filter="TXT">TXT</button></div>
+        <p class="collection-count" data-i18n="shelf.collection">A library of sources, one passage at a time.</p>
+      </div>
+      <div class="shelf-stage">
+        <div class="spine-row" role="group" aria-label="Document shelf" data-i18n-attr="aria-label:shelf.shelfLabel">
+            <button class="spine terracotta" type="button" data-document="0" aria-label="Q3 operations report"><span class="spine-type">PDF</span><span class="spine-title" data-i18n="cover.1">Q3 operations report</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine umber" type="button" data-document="1" aria-label="Supplier contract"><span class="spine-type">DOCX</span><span class="spine-title" data-i18n="cover.2">Supplier contract</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine sage" type="button" data-document="2" aria-label="Team handbook"><span class="spine-type">MD</span><span class="spine-title" data-i18n="cover.3">Team handbook</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine blue" type="button" data-document="3" aria-label="Board minutes, March"><span class="spine-type">PDF</span><span class="spine-title" data-i18n="cover.4">Board minutes, March</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine sand" type="button" data-document="4" aria-label="Field notes"><span class="spine-type">TXT</span><span class="spine-title" data-i18n="cover.5">Field notes</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine deep" type="button" data-document="5" aria-label="Research paper"><span class="spine-type">PDF</span><span class="spine-title" data-i18n="cover.6">Research paper</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine pale" type="button" data-document="6" aria-label="Product spec v4"><span class="spine-type">DOCX</span><span class="spine-title" data-i18n="cover.7">Product spec v4</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine olive" type="button" data-document="7" aria-label="Safety briefing"><span class="spine-type">MD</span><span class="spine-title" data-i18n="cover.8">Safety briefing</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine gold" type="button" data-document="8" aria-label="Invoice archive"><span class="spine-type">PDF</span><span class="spine-title" data-i18n="cover.9">Invoice archive</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+            <button class="spine ink" type="button" data-document="9" aria-label="Meeting transcript"><span class="spine-type">TXT</span><span class="spine-title" data-i18n="cover.10">Meeting transcript</span><span class="spine-emblem" aria-hidden="true">✦</span></button>
+        </div>
+        <div class="shelf-line" aria-hidden="true"></div>
+        <div class="featured" aria-live="polite">
+          <div class="featured-card"><span class="featured-top"><span data-featured-kind>PDF</span><span data-featured-index>01 / 10</span></span><span class="featured-emblem" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="45"/><path d="M60 15v90M15 60h90M28 28l64 64M92 28 28 92"/><circle cx="60" cy="60" r="10"/></svg></span><span class="featured-title" data-featured-title>Q3 operations report</span><span class="featured-bottom">RAGIFY · SOURCE</span></div>
+        </div>
+      </div>
+      <div class="feature-caption"><button class="arrow" type="button" data-prev aria-label="Previous document" data-i18n-attr="aria-label:shelf.prev">←</button><div><p class="eyebrow" data-i18n="shelf.featured">FEATURED SOURCE</p><h2 data-caption-title>Q3 operations report</h2><p data-i18n="shelf.caption">The source behind a cited answer.</p></div><button class="arrow" type="button" data-next aria-label="Next document" data-i18n-attr="aria-label:shelf.next">→</button></div>
+      <div class="hero-actions"><a class="button primary" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="button text" href="#how" data-story-start data-i18n="hero.how">See how it works <span aria-hidden="true">↓</span></a><button class="button text" type="button" data-present data-i18n="hero.present">Present</button></div>
+    </section>
+    <section class="editorial" aria-labelledby="editorial-title"><div class="editorial-number" aria-hidden="true">[ 01 — 02 ]</div><div><p class="eyebrow" data-i18n="shelf.fromShelf">FROM SHELF TO SENTENCE</p><h2 id="editorial-title" data-i18n="shelf.storyTitle">The answer is only as useful as the passage behind it.</h2></div><p data-i18n="shelf.storyText">Follow a question through indexing, search and the cited answer. Each step keeps the source in view.</p></section>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <div id="story-stage" aria-hidden="true"></div>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+
+    <section id="modes" class="section modes-section">
+      <div class="modes-layout">
+        <div class="split-intro">
+          <h2 data-i18n="modes.title">Six retrieval modes</h2>
+          <p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p>
+        </div>
+        <dl class="modes">
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i><i class="sig sig-graph"></i></span>GraphRAG</dt><dd data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</span></dt><dd data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i><i class="sig sig-keywords"></i></span><span data-i18n="modes.hybrid.name">Hybrid</span></dt><dd data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-meaning"></i></span><span data-i18n="modes.dense.name">Dense</span></dt><dd data-i18n="modes.dense">Passages closest in meaning to the question.</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-keywords"></i></span><span data-i18n="modes.sparse.name">Sparse</span></dt><dd data-i18n="modes.sparse">Passages that share the question's terms (BM25).</dd></div>
+          <div><dt><span class="sigs" aria-hidden="true"><i class="sig sig-none"></i></span><span data-i18n="modes.llm.name">LLM only</span></dt><dd data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</dd></div>
+        </dl>
+      </div>
+    </section>
+
+
+    <section class="closing" aria-labelledby="closing-title"><p class="eyebrow" data-i18n="shelf.yourCollection">YOUR COLLECTION AWAITS</p><h2 id="closing-title" data-i18n="cta.title">Start with your own documents.</h2><a class="button primary" href="/#workspace" data-i18n="hero.open">Open workspace</a></section>
+  </main>
+  <footer class="site-footer"><span>RAGIFY</span><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span><a href="#top" data-i18n="shelf.backTop">Back to top ↑</a></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/style.css b/RAG/CODE/frontend/variants/codex-vasari-shelf/style.css
new file mode 100644
index 0000000..f6162ae
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/style.css
@@ -0,0 +1,22 @@
+:root{--paper:#f3efe5;--ink:#28271f;--muted:#645f52;--rule:#c8c0af;--surface:#fffdf7;--accent:#a94831;--blue:#315c77;--ease-out:cubic-bezier(.2,.8,.2,1)}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:Arial,Helvetica,sans-serif}button,a{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}a:hover{text-decoration:underline}:focus-visible{outline:3px solid #a94831;outline-offset:4px}svg{display:block}.eyebrow{margin:0;font-size:11px;letter-spacing:.19em;font-weight:700}.site-header{border-bottom:1px solid var(--rule);background:var(--paper)}.top-nav{max-width:1600px;margin:auto;min-height:78px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:0 4vw;gap:20px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}.brand{display:flex;align-items:center;gap:9px;font-size:19px;letter-spacing:.2em}.brand-mark{width:26px;height:26px;overflow:visible}.brand-mark path{stroke:var(--accent);stroke-width:1.3;fill:none}.brand-mark circle{fill:var(--accent)}.nav-right{display:flex;align-items:center;justify-content:flex-end;gap:28px}.lang-switch{display:flex;border:1px solid var(--rule);padding:2px}.lang-switch button{border:0;background:none;padding:6px 8px;font-size:11px;color:var(--muted)}.lang-switch button[aria-pressed=true]{background:var(--ink);color:#fff}
+.catalogue{padding:68px 0 74px;overflow:hidden}.hero-intro{text-align:center;padding:0 24px}.hero-intro .eyebrow{color:var(--accent)}h1,h2,p{overflow-wrap:break-word}h1,h2{font-family:Georgia,'Times New Roman',serif;font-weight:400}h1{font-size:clamp(38px,5.4vw,84px);line-height:1.02;letter-spacing:-.045em;max-width:1040px;margin:22px auto 18px}.lede{font-size:clamp(15px,1.3vw,19px);line-height:1.55;max-width:710px;margin:0 auto;color:var(--muted)}.catalogue-controls{display:flex;justify-content:space-between;align-items:center;gap:20px;max-width:1500px;margin:62px auto 13px;padding:0 4vw}.filters{display:flex;flex-wrap:wrap;gap:5px}.filters button{border:1px solid transparent;background:none;padding:8px 13px;color:var(--muted);font-size:11px;font-weight:700;letter-spacing:.09em;text-transform:uppercase}.filters button[aria-pressed=true]{border-color:var(--ink);color:var(--ink)}.filters button:hover{color:var(--accent)}.collection-count{font-family:Georgia,serif;font-style:italic;font-size:13px;color:var(--muted)}.shelf-stage{position:relative;height:clamp(330px,37vw,540px);border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);background:linear-gradient(90deg,rgba(255,255,255,.17),transparent 22%,rgba(100,70,40,.04) 73%,transparent)}.spine-row{position:absolute;inset:24px 0 37px;display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:2px;padding:0 1.4vw;overflow:hidden}.spine{display:flex;flex-direction:column;align-items:center;justify-content:space-between;min-width:0;border:0;border-left:3px solid rgba(255,255,255,.45);padding:16px 4px 12px;box-shadow:inset -8px 0 12px rgba(0,0,0,.1),inset 2px 0 2px rgba(255,255,255,.2);transition:transform .35s var(--ease-out),filter .3s}.spine:hover,.spine:focus-visible{transform:translateY(-12px)}.spine[aria-current=true]{filter:brightness(.73)}.spine-type,.spine-emblem{font-family:Georgia,serif;font-size:10px;letter-spacing:.16em}.spine-title{writing-mode:vertical-rl;transform:rotate(180deg);font-family:Georgia,serif;font-size:clamp(12px,1.35vw,19px);line-height:1.1;max-height:70%;overflow:hidden;text-overflow:ellipsis}.spine-emblem{font-size:20px}.terracotta{background:#af5b45;color:#fff7ed}.umber{background:#5b483d;color:#f7eddb}.sage{background:#718477;color:#fff9e9}.blue{background:#536f7f;color:#f8f4e8}.sand{background:#c5a178;color:#322b23}.deep{background:#303d50;color:#f7eee0}.pale{background:#c5b6a4;color:#312a26}.olive{background:#6d7054;color:#fff8e8}.gold{background:#bd944e;color:#352b20}.ink{background:#2f3333;color:#f2e9d9}.shelf-line{position:absolute;bottom:0;width:100%;height:38px;background:linear-gradient(#bdab92,#e0d3bf 13%,#c1af95 90%,#9b8b74);box-shadow:0 -3px 12px #62574133}.featured{position:absolute;left:50%;top:43%;transform:translate(-50%,-50%);width:clamp(200px,20vw,300px);height:clamp(270px,31vw,430px);padding:9px;background:#e8dfcf;box-shadow:0 16px 35px #392e2547,0 1px 1px #392e2533;pointer-events:none}.featured-card{height:100%;border:1px solid #b76a4b;background:#f8f1e3;display:flex;flex-direction:column;align-items:center;padding:18px;color:#653b2d;text-align:center;box-shadow:inset 0 0 0 8px #f8f1e3,inset 0 0 0 9px #c9977d}.featured-top{display:flex;width:100%;justify-content:space-between;font-size:10px;letter-spacing:.14em}.featured-emblem{width:min(44%,130px);margin:auto}.featured-emblem svg{width:100%;fill:none;stroke:#b76a4b;stroke-width:1.2}.featured-title{font-family:Georgia,serif;font-size:clamp(23px,2.5vw,37px);line-height:1.04;margin:0 auto auto;max-width:9ch}.featured-bottom{font-size:9px;letter-spacing:.22em}.feature-caption{display:flex;justify-content:center;align-items:center;gap:32px;text-align:center;margin:31px auto 0;padding:0 20px}.feature-caption>div{width:300px}.feature-caption .eyebrow{color:var(--accent)}.feature-caption h2{font-size:clamp(20px,2.2vw,31px);margin:7px 0}.feature-caption p:last-child{font-family:Georgia,serif;font-style:italic;font-size:14px;color:var(--muted);margin:0}.arrow{border:1px solid var(--rule);border-radius:50%;width:38px;height:38px;background:transparent;font-size:20px}.arrow:hover{background:var(--ink);color:white}.hero-actions{display:flex;justify-content:center;align-items:center;gap:24px;margin:36px 20px 0;flex-wrap:wrap}.button{display:inline-flex;align-items:center;justify-content:center;border:0;padding:13px 20px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}.button.primary{background:var(--ink);color:#fff}.button.primary:hover{background:var(--accent);text-decoration:none}.button.text{background:none;color:var(--ink)}.button.text:hover{color:var(--accent)}
+.editorial{padding:90px max(5vw,24px);border-top:1px solid var(--rule);display:grid;grid-template-columns:1fr 2.3fr 1.2fr;gap:4vw;align-items:end}.editorial-number{font-size:12px;letter-spacing:.14em}.editorial .eyebrow{color:var(--accent)}.editorial h2{font-size:clamp(32px,4.1vw,66px);line-height:1.08;letter-spacing:-.035em;margin:16px 0 0}.editorial>p{color:var(--muted);font-size:17px;line-height:1.6;max-width:26ch;margin:0}
+.hero{height:1000vh;position:relative;background:#f5f7fb}.hero-pin{position:sticky;top:0;height:100vh;width:min(1480px,calc(100% - 48px));margin:auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:36px;align-items:center;overflow:hidden}.story{display:flex;flex-direction:column;gap:30px}.steps{display:flex;flex-wrap:wrap;gap:12px 16px}.phase p{margin:0 0 9px;font-size:12px;font-weight:700;letter-spacing:.04em;color:#596278}.phase>div{display:flex;gap:5px}.steps button{width:34px;height:34px;padding:0;border:1px solid #bec9d5;border-radius:50%;background:white;color:#48566d;font-size:12px;font-weight:700;transition:background .2s,color .2s,transform .2s}.steps button:hover{border-color:#315c77}.steps button.done{background:#315c77;border-color:#315c77;color:#fff}.steps button[aria-current=step]{background:#28271f;border-color:#28271f;color:#fff;transform:scale(1.12)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity .3s,transform .3s,visibility 0s .3s}.captions article.active{opacity:1;visibility:visible;transform:none;transition:opacity .3s,transform .3s}.captions h2{display:flex;gap:12px;align-items:baseline;font-size:clamp(30px,3.4vw,51px);line-height:1.1;margin:0}.caption-n{font-family:Arial,sans-serif;font-size:.45em;color:#315c77}.captions p{max-width:36ch;font-size:clamp(16px,1.45vw,21px);line-height:1.55;color:#4d5868}.hero-art{position:relative;height:min(860px,calc(100vh - 70px));min-width:0;background:#f5f7fb}#hero-canvas{display:block;width:100%;height:100%}.scroll-hint{position:absolute;bottom:4px;left:0;right:0;text-align:center;font-size:12px;color:#596278}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid #c4cbd4;border-radius:6px;background:#fff;box-shadow:0 8px 24px #111a3622;font-size:13px;line-height:1.45;color:#28271f;pointer-events:none}.present-bar{display:none}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid #bec9d5;border-radius:50%;background:#fff;color:#28271f}.present-bar button:hover{border-color:#28271f}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:#f5f7fb}body.presenting .hero-art{height:92vh}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:#596278;font-size:14px}
+.modes-section{padding:105px max(5vw,24px);background:#e9e4d8;border-top:1px solid var(--rule)}.modes-layout{max-width:1500px;margin:auto;display:grid;grid-template-columns:1fr 2fr;gap:7vw}.split-intro h2{font-size:clamp(42px,5vw,76px);line-height:1.03;letter-spacing:-.04em;margin:0 0 24px}.split-intro p{font-size:17px;line-height:1.6;color:var(--muted);max-width:33ch}.modes{margin:0;border-top:1px solid var(--ink)}.modes>div{display:grid;grid-template-columns:1fr 1.25fr;gap:24px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule)}.modes dt{font-family:Georgia,serif;font-size:clamp(21px,2vw,29px)}.modes dd{margin:0;color:var(--muted);line-height:1.5;font-size:14px}.sigs{display:inline-flex;vertical-align:middle;gap:2px;margin-right:11px}.sig{width:7px;height:7px;border-radius:50%;background:#a6a39a}.sig-meaning{background:#536f7f}.sig-keywords{background:#af5b45}.sig-graph{background:#718477}.sig-none{background:#a6a39a}.closing{text-align:center;padding:100px 24px 115px}.closing .eyebrow{color:var(--accent)}.closing h2{font-size:clamp(42px,5vw,75px);margin:20px auto 30px;letter-spacing:-.04em}.site-footer{display:flex;justify-content:space-between;gap:20px;align-items:center;border-top:1px solid var(--rule);padding:28px 5vw;font-size:11px;letter-spacing:.05em;color:var(--muted)}.site-footer span:first-child{font-weight:800;letter-spacing:.17em;color:var(--ink)}
+@media(max-width:900px){.top-nav{min-height:66px;padding:0 20px}.nav-right{gap:10px}.top-nav>a:first-child,.nav-right>a{display:none}.catalogue{padding-top:48px}.catalogue-controls{margin-top:38px;padding:0 20px}.collection-count{display:none}.shelf-stage{height:380px}.spine-row{width:900px;left:50%;transform:translateX(-50%)}.featured{width:215px;height:308px}.featured-title{font-size:27px}.editorial{grid-template-columns:1fr 2fr;gap:24px}.editorial>p{grid-column:2}.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:5px;align-items:start}.story{gap:10px;padding-top:20px}.steps{gap:7px 12px}.phase p{font-size:11px;margin-bottom:4px}.steps button{width:29px;height:29px}.captions h2{font-size:30px}.captions p{font-size:15px;margin:8px 0}.hero-art{height:100%}.modes-layout{grid-template-columns:1fr;gap:35px}}
+@media(max-width:560px){.top-nav{grid-template-columns:1fr auto}.brand{grid-column:1;grid-row:1;font-size:16px}.nav-right{grid-column:2}.hero-intro h1{font-size:clamp(37px,10vw,52px)}.lede{font-size:15px}.filters{gap:1px}.filters button{padding:7px 8px;font-size:10px}.shelf-stage{height:345px}.spine-row{width:760px}.featured{width:194px;height:280px;top:44%}.featured-card{padding:16px}.featured-title{font-size:24px}.feature-caption{gap:15px}.feature-caption>div{width:220px}.hero-actions{gap:8px}.editorial{display:block;padding:70px 24px}.editorial-number{margin-bottom:35px}.editorial h2{font-size:40px}.editorial>p{margin-top:25px}.hero-pin{width:calc(100% - 24px)}.story{padding-top:12px}.phase>div{gap:2px}.steps{gap:5px 8px}.steps button{width:26px;height:26px;font-size:10px}.captions h2{font-size:27px}.captions p{font-size:14px;line-height:1.35}.hero-art{min-height:0}.modes-section{padding:70px 24px}.modes>div{grid-template-columns:1fr;gap:7px}.site-footer{flex-wrap:wrap}.site-footer span:nth-child(2){order:3;width:100%}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:12px;gap:0}body.presenting .story{padding-top:0}body.presenting .hero-art{height:100%;min-height:0}body.presenting .captions h2{font-size:30px}body.presenting .captions p{font-size:17px}body.presenting .steps button{width:28px;height:28px;font-size:11px}body.presenting .present-bar{left:12px;bottom:10px;z-index:2}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:760px;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);grid-template-rows:auto auto;padding:48px 0}.hero-pin.reduced .story{grid-column:1;opacity:1;transform:none;pointer-events:auto}.hero-pin.reduced .hero-art{grid-column:2;grid-row:1/span 2}.scroll-hint{display:none}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 420px;min-height:0}.hero-pin.reduced .hero-art{grid-column:1;grid-row:2;height:420px}}
+
+.spine[hidden]{display:none!important}
+.featured-emblem svg{stroke:currentColor}
+
+/* Filing room: the controller sets --play, so the ladder and slips scrub in either direction. */
+.hero{background:#e7dfd0}.hero-pin{grid-template-columns:minmax(280px,31%) minmax(0,1fr);gap:2.5vw}.hero-art{height:min(790px,calc(100vh - 42px));background:#e7dfd0;border:1px solid #ad9d87;box-shadow:0 12px 35px #463a2924}.story{padding:24px;background:#f3efe5;border:1px solid #c8c0af}.phase p{color:#645f52;text-transform:uppercase;letter-spacing:.12em}.steps button{border-radius:2px;border-color:#a89b87;background:#fffdf7;color:#28271f}.steps button.done{background:#6d7054;border-color:#6d7054}.steps button[aria-current=step]{background:#a94831;border-color:#a94831;transform:none}.captions h2{font-family:Georgia,serif}.caption-n{color:#a94831}.captions p{color:#4e493f}.scroll-hint{z-index:2;bottom:6px;color:#4e493f;background:#f3efe5dd;padding:5px}.present-bar button{border-radius:2px;border-color:#a89b87;background:#fffdf7;min-width:42px;min-height:42px}.present-bar button:hover{background:#28271f;color:#fff}.present-bar span{font-weight:700;color:#28271f}
+#story-stage{width:100%;height:100%;--play:1;min-width:0;overflow:hidden}.archive-board{height:100%;display:grid;grid-template-rows:auto minmax(0,1fr) auto;padding:16px;background:repeating-linear-gradient(90deg,#eee6d9 0,#eee6d9 25px,#eae1d3 26px);color:#28271f}.archive-top{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:2px solid #756652;padding:0 3px 12px;font-size:10px;font-weight:700;letter-spacing:.13em;text-transform:uppercase}.archive-top strong{font-family:Georgia,serif;font-size:clamp(17px,1.8vw,28px);font-weight:400;letter-spacing:0;text-transform:none;text-align:center}.archive-top span{white-space:nowrap}.archive-scene{position:relative;min-height:0;padding:28px 12px 38px;display:flex;flex-direction:column;justify-content:flex-end}.slot-row{display:flex;gap:8px;align-items:stretch;justify-content:center;height:57%;min-height:0;z-index:1}.filing-slot{position:relative;flex:1;min-width:0;max-width:260px;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:24px 8px 8px;border:2px solid #8a7965;border-bottom:0;background:#f8f2e7;box-shadow:inset 0 0 0 5px #d7cab8,inset 0 0 0 6px #a9957c}.slot-number{position:absolute;top:6px;left:9px;font-size:9px;font-weight:700;letter-spacing:.12em;color:#554b3f}.file-spine{display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;min-width:25px;max-width:100%;height:min(75%,180px);padding:9px 5px;color:#fffdf7;background:#af5b45;font-family:Georgia,serif;font-size:clamp(10px,1vw,15px);line-height:1.1;text-align:center;box-shadow:inset -4px 0 #0002,4px 5px 7px #30271733;overflow:hidden;text-overflow:ellipsis}.tone-1{background:#6d7054}.tone-2{background:#315c77}.file-spine.turning{transform:perspective(400px) rotateY(calc((1 - var(--play)) * -90deg));transform-origin:left center}.file-slip{width:100%;max-height:100%;overflow:hidden;display:flex;flex-direction:column;gap:7px;padding:10px;background:#fffdf7;border:1px solid #b4a48e;box-shadow:3px 5px 8px #30271720;font-family:Georgia,serif;font-size:clamp(10px,1.04vw,15px);line-height:1.25}.file-slip.turning{transform:perspective(400px) rotateY(calc((1 - var(--play)) * -90deg));transform-origin:left center}.slip-id{font-family:Arial,sans-serif;font-size:9px;font-weight:700;line-height:1.2;color:#725a43}.slip-text{overflow:hidden;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:5}.topic-title{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:#544637;text-align:center}.mini-spines{display:flex;align-items:flex-end;justify-content:center;gap:3px;width:100%;height:70%;overflow:hidden}.mini-spines .file-spine{height:100%;max-width:23%;min-width:18px;font-size:11px}.entity-chain{display:flex;flex-wrap:wrap;gap:3px;justify-content:center;align-items:center;height:100%;overflow:hidden}.entity-spine{height:auto;max-height:95px;min-width:26px;font-size:10px;background:#6d7054}.chain-link{font-size:13px;color:#a94831}.question-card{padding:12px;border:2px solid #a94831;background:white;font-family:Georgia,serif;font-size:clamp(11px,1.2vw,17px);line-height:1.3}.score{font-family:Georgia,serif;font-size:clamp(17px,2vw,26px);color:#a94831}.rank-state{font-size:9px;font-weight:700;text-transform:uppercase}.drop-slot{opacity:.48}.drop-slot .file-spine{height:50%}.keep-slot{border-color:#a94831}.upper-shelf{position:absolute;top:12px;right:2%;width:38%;height:29%;z-index:2;display:flex;flex-direction:column;gap:5px;padding:7px;background:#d9c8ac;border:2px solid #8a7965;box-shadow:0 5px 0 #8a7965;transform:translateY(calc((1 - var(--play)) * -28px));opacity:calc(.35 + var(--play) * .65)}.upper-shelf>span{font-size:9px;letter-spacing:.1em;font-weight:700}.upper-shelf .file-slip{font-size:11px}.stage-8 .slot-row{height:48%}.shelf-plinth{height:23px;background:linear-gradient(#a9957c,#725b45);border-bottom:5px solid #4f3d30;box-shadow:0 8px 12px #30271733;z-index:2}.rolling-ladder{position:absolute;left:calc(5% + var(--play) * 24%);bottom:35px;width:19%;height:78%;z-index:3;pointer-events:none;transform:skewX(-12deg);opacity:.88}.stage-8 .rolling-ladder{height:91%;left:calc(18% + var(--play) * 37%)}.stage-9 .rolling-ladder,.stage-10 .rolling-ladder{left:calc(37% + var(--play) * 24%)}.ladder-rails{height:100%;border-left:7px solid #926b49;border-right:7px solid #926b49;background:repeating-linear-gradient(to bottom,transparent 0,transparent 15%,#926b49 15%,#926b49 17%)}.ladder-wheel{position:absolute;bottom:-9px;width:16px;height:16px;border:4px solid #4f3d30;border-radius:50%;background:#c9ab85}.ladder-wheel.left{left:-7px}.ladder-wheel.right{right:-7px}.archive-bottom{display:flex;gap:12px;min-height:105px;max-height:30%;padding-top:12px;border-top:1px solid #9c8d78}.ledger{flex:1;min-width:0;display:flex;flex-wrap:wrap;align-content:start;gap:5px 10px;position:relative;padding:8px 75px 8px 10px;background:#fffdf7;border:1px solid #b4a48e;overflow:hidden}.ledger-label{width:100%;font-size:9px;font-weight:800;letter-spacing:.16em;color:#645340}.ledger-line{font-family:Georgia,serif;font-size:clamp(10px,.9vw,13px);line-height:1.2;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.ledger-line::before{content:'✓ ';color:#a94831;font-weight:700}.ledger-stamp{position:absolute;right:8px;top:50%;transform:translateY(-50%) rotate(-12deg) scale(calc(.7 + var(--play) * .3));border:2px solid #a94831;color:#a94831;padding:5px;font-size:9px;font-weight:800;letter-spacing:.06em;text-align:center;max-width:70px;opacity:calc(.25 + var(--play) * .75)}.answer-note{flex:1;min-width:0;padding:10px;background:#fffdf7;border:1px solid #b4a48e;font-family:Georgia,serif;font-size:clamp(11px,1.05vw,16px);line-height:1.35;overflow:auto}.answer-note b{color:#a94831;white-space:nowrap}
+body.presenting .hero-pin{background:#e7dfd0;grid-template-columns:minmax(280px,28%) minmax(0,1fr);padding:2vh 2vw;gap:2vw}body.presenting .hero-art{height:96vh}body.presenting .story{align-self:center}body.presenting .present-bar{left:2vw;bottom:2vh;z-index:5;background:#f3efe5;border:1px solid #ad9d87;padding:7px}body.presenting .captions h2{font-size:clamp(30px,3vw,50px)}body.presenting .captions p{font-size:clamp(17px,1.5vw,23px)}
+@media(max-width:900px){.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px}.story{padding:10px;gap:6px}.hero-art{height:100%;min-height:0}.archive-board{padding:10px}.archive-scene{padding:12px 4px 28px}.archive-bottom{min-height:88px}.rolling-ladder{width:17%}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:5px;padding:10px}body.presenting .story{align-self:start}body.presenting .hero-art{height:100%;min-height:0}body.presenting .present-bar{left:10px;bottom:10px}}
+@media(max-width:560px){.hero-pin{width:calc(100% - 16px)}.story{padding:8px}.steps{gap:3px 6px}.phase p{font-size:9px}.steps button{width:26px;height:26px}.captions h2{font-size:24px}.captions p{font-size:12px;line-height:1.25;margin:4px 0}.archive-top{font-size:8px;padding-bottom:6px}.archive-top strong{font-size:15px}.archive-top span:first-child{display:none}.archive-scene{padding:7px 2px 23px}.slot-row{gap:3px;height:57%}.filing-slot{padding:18px 3px 3px;gap:3px}.slot-number{font-size:7px;left:4px;top:4px}.file-spine{font-size:9px;min-width:17px;padding:4px 2px}.file-slip{padding:4px;gap:2px;font-size:9px}.slip-id{font-size:7px}.slip-text{-webkit-line-clamp:4}.topic-title{font-size:8px}.mini-spines .file-spine{min-width:11px;font-size:8px}.entity-spine{font-size:8px}.question-card{font-size:9px;padding:4px}.score{font-size:13px}.rank-state{font-size:7px}.shelf-plinth{height:14px}.rolling-ladder{bottom:27px;width:16%;height:70%}.ladder-rails{border-left-width:4px;border-right-width:4px}.upper-shelf{height:32%;width:50%}.upper-shelf .file-slip{font-size:8px}.archive-bottom{padding-top:5px;min-height:69px;max-height:34%}.ledger{padding:4px 49px 4px 5px;gap:2px 4px}.ledger-label{font-size:7px}.ledger-line{font-size:8px}.ledger-stamp{font-size:7px;right:3px;max-width:45px;padding:2px}.answer-note{font-size:9px;padding:5px}body.presenting .captions h2{font-size:23px}body.presenting .captions p{font-size:12px}body.presenting .steps button{width:26px;height:26px;font-size:10px}body.presenting .present-bar{padding:3px;gap:4px}body.presenting .present-bar button{width:40px;height:40px}body.presenting .present-bar span{font-size:12px}}
+@media(prefers-reduced-motion:reduce){.hero-pin.reduced{background:#e7dfd0}.hero-pin.reduced .hero-art{height:calc(100vh - 100px)}.file-spine.turning,.file-slip.turning,.upper-shelf,.rolling-ladder,.ledger-stamp{transition:none!important}body.presenting .hero-pin.reduced .hero-art{height:100%}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced .hero-art{height:420px}}
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs b/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs
new file mode 100644
index 0000000..cbf6a6e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs
@@ -0,0 +1,174 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory, GRAPH, PATH, RERANK } from '../../js/story.mjs';
+
+addStrings({
+  en: {
+    'shelf.edition': 'THE DOCUMENT COLLECTION · 01',
+    'shelf.filterLabel': 'Filter documents',
+    'shelf.all': 'All documents',
+    'shelf.collection': 'A library of sources, one passage at a time.',
+    'shelf.shelfLabel': 'Document shelf',
+    'shelf.featured': 'FEATURED SOURCE',
+    'shelf.caption': 'The source behind a cited answer.',
+    'shelf.prev': 'Previous document',
+    'shelf.next': 'Next document',
+    'shelf.fromShelf': 'FROM SHELF TO SENTENCE',
+    'shelf.storyTitle': 'The answer is only as useful as the passage behind it.',
+    'shelf.storyText': 'Follow a question through indexing, search and the cited answer. Each step keeps the source in view.',
+    'shelf.yourCollection': 'YOUR COLLECTION AWAITS',
+    'shelf.backTop': 'Back to top ↑',
+    'shelf.ledger': 'EVIDENCE LEDGER',
+    'shelf.slot': 'SLOT',
+    'shelf.page': 'PAGE',
+    'shelf.file': 'FILED',
+    'shelf.upper': 'UPPER SHELF · GRAPH ONLY',
+    'shelf.source': 'SOURCE PASSAGE',
+    'shelf.vector': 'MEANING · VECTOR',
+    'shelf.keyword': 'WORDS · BM25',
+    'shelf.candidates': 'MERGED CANDIDATES',
+    'shelf.stamp': 'EVIDENCE FOUND',
+    'shelf.scores': 'EXAMPLE RERANKER SCORES',
+  },
+  fr: {
+    'shelf.edition': 'LA COLLECTION DE DOCUMENTS · 01',
+    'shelf.filterLabel': 'Filtrer les documents',
+    'shelf.all': 'Tous les documents',
+    'shelf.collection': 'Une bibliothèque de sources, un passage à la fois.',
+    'shelf.shelfLabel': 'Étagère de documents',
+    'shelf.featured': 'SOURCE À LA UNE',
+    'shelf.caption': 'La source derrière une réponse citée.',
+    'shelf.prev': 'Document précédent',
+    'shelf.next': 'Document suivant',
+    'shelf.fromShelf': 'DE L’ÉTAGÈRE À LA PHRASE',
+    'shelf.storyTitle': 'Une réponse vaut le passage qui la soutient.',
+    'shelf.storyText': 'Suivez une question pendant l’indexation, la recherche et la réponse citée. Chaque étape garde la source en vue.',
+    'shelf.yourCollection': 'VOTRE COLLECTION VOUS ATTEND',
+    'shelf.backTop': 'Retour en haut ↑',
+    'shelf.ledger': 'REGISTRE DES PREUVES',
+    'shelf.slot': 'CASE',
+    'shelf.page': 'PAGE',
+    'shelf.file': 'CLASSÉ',
+    'shelf.upper': 'ÉTAGÈRE HAUTE · GRAPHE SEUL',
+    'shelf.source': 'PASSAGE SOURCE',
+    'shelf.vector': 'SENS · VECTEUR',
+    'shelf.keyword': 'MOTS · BM25',
+    'shelf.candidates': 'CANDIDATS FUSIONNÉS',
+    'shelf.stamp': 'PREUVE TROUVÉE',
+    'shelf.scores': 'SCORES DU RECLASSEUR · EXEMPLE',
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+
+const escapeHtml = value => String(value).replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
+const tag = i => `P${String(i + 1).padStart(2, '0')}`;
+const slip = (data, i, extra = '') => {
+  const chunk = data.chunks[i];
+  return `<div class="file-slip ${extra}"><span class="slip-id">${tag(i)} · ${escapeHtml(data.text.docs[chunk.doc])} · ${escapeHtml(data.l.page)} ${chunk.page}</span><span class="slip-text">${escapeHtml(chunk.text)}</span></div>`;
+};
+const slot = (number, content, extra = '') => `<div class="filing-slot ${extra}"><span class="slot-number">${t('shelf.slot')} ${String(number).padStart(2, '0')}</span>${content}</div>`;
+const spine = (label, extra = '') => `<div class="file-spine ${extra}">${escapeHtml(label)}</div>`;
+const ledger = (lines, stamped = false) => `<aside class="ledger"><span class="ledger-label">${t('shelf.ledger')}</span>${lines.map(line => `<div class="ledger-line">${line}</div>`).join('')}<span class="ledger-stamp ${stamped ? 'is-stamped' : ''}">${t(stamped ? 'shelf.stamp' : 'shelf.file')}</span></aside>`;
+
+function scene(stage, data) {
+  const d = data.text;
+  const heading = stage ? t(`story.s${stage}.title`) : t('story.label');
+  const docs = d.docs.map((name, i) => slot(i + 1, spine(name, `tone-${i}`))).join('');
+  let upper = '';
+  let files = '';
+  let record = [];
+  if (stage === 0) {
+    files = docs;
+    record = d.docs.map((name, i) => `${String(i + 1).padStart(2, '0')} / ${escapeHtml(name)}`);
+  } else if (stage === 1) {
+    files = docs;
+    record = [escapeHtml(d.docs[0]), `${escapeHtml(data.l.scan)} → ${escapeHtml(data.l.ocr)}`, escapeHtml(d.docs[1]), escapeHtml(d.docs[2])];
+  } else if (stage === 2) {
+    files = [0, 1, 2, 3].map(i => slot(i + 1, slip(data, i, 'turning'))).join('');
+    record = [escapeHtml(d.docs[0]), ...[0, 1, 2, 3].map(i => `${tag(i)} · ${escapeHtml(data.l.page)} ${data.chunks[i].page}`)];
+  } else if (stage === 3) {
+    files = data.clusters.map((cluster, i) => slot(i + 1, `<span class="topic-title">${escapeHtml(cluster.name)}</span><div class="mini-spines">${cluster.members.map(n => spine(tag(n), `tone-${i} turning`)).join('')}</div>`)).join('');
+    record = [escapeHtml(data.l.vector), escapeHtml(data.l.numbers), escapeHtml(data.text.notes[3])];
+  } else if (stage === 4) {
+    files = slot(1, `<span class="topic-title">${t('shelf.vector')}</span>${spine(tag(1), 'tone-0 turning')}${spine(tag(5), 'tone-1 turning')}`) + slot(2, `<span class="topic-title">${t('shelf.keyword')}</span>${spine(escapeHtml(d.terms.join(' · ')), 'tone-2 turning')}`);
+    record = [escapeHtml(data.l.vectorIndex), escapeHtml(data.l.keywordIndex), `${tag(1)} · ${escapeHtml(data.text.docs[0])}`];
+  } else if (stage === 5) {
+    files = slot(1, slip(data, PATH[0].chunk)) + slot(2, `<div class="entity-chain">${PATH.filter(item => 'entity' in item).map(item => spine(data.entities[item.entity].name, 'entity-spine turning')).join('<span class="chain-link">→</span>')}</div>`) + slot(3, slip(data, PATH.at(-1).chunk));
+    record = [escapeHtml(data.entities[1].name), escapeHtml(data.entities[3].name), escapeHtml(data.entities[4].name), `${tag(6)} · ${escapeHtml(d.docs[1])}`];
+  } else if (stage === 6) {
+    files = slot(1, `<div class="question-card">${escapeHtml(d.question)}</div>`) + slot(2, `<span class="topic-title">${t('shelf.vector')}</span>${spine(data.l.vector, 'tone-0 turning')}`) + slot(3, slip(data, 1));
+    record = [escapeHtml(d.question), escapeHtml(data.l.vector), escapeHtml(data.text.notes[6])];
+  } else if (stage === 7) {
+    files = slot(1, `<span class="topic-title">${t('shelf.vector')}</span><div class="mini-spines">${data.dense.slice(0, 4).map(i => spine(tag(i), 'tone-0 turning')).join('')}</div>`) + slot(2, `<span class="topic-title">${t('shelf.keyword')}</span><div class="mini-spines">${data.sparseRank.slice(0, 4).map(i => spine(tag(i), 'tone-1 turning')).join('')}</div>`) + slot(3, `<span class="topic-title">${t('shelf.candidates')}</span><div class="mini-spines">${data.hybrid.map(i => spine(tag(i), 'tone-2 turning')).join('')}</div>`);
+    record = [escapeHtml(data.l.nearest), escapeHtml(d.terms.join(' · ')), escapeHtml(data.l.fused.replace('{n}', data.hybrid.length))];
+  } else if (stage === 8) {
+    upper = `<div class="upper-shelf"><span>${t('shelf.upper')}</span>${slip(data, GRAPH[0], 'high-clause')}</div>`;
+    files = slot(1, slip(data, PATH[0].chunk)) + slot(2, `<div class="entity-chain">${PATH.filter(item => 'entity' in item).map(item => spine(data.entities[item.entity].name, 'entity-spine turning')).join('<span class="chain-link">→</span>')}</div>`) + slot(3, `<span class="topic-title">${escapeHtml(data.text.notes[8])}</span>${spine(tag(GRAPH[0]), 'tone-1 turning')}`);
+    record = [PATH.map(item => 'chunk' in item ? tag(item.chunk) : escapeHtml(data.entities[item.entity].name)).join(' → '), escapeHtml(data.l.graphAdds.replace('{g}', tag(GRAPH[0])).replace('{n}', data.fusion.length))];
+  } else if (stage === 9) {
+    files = RERANK.map(([i, score], rank) => slot(rank + 1, `<span class="score">${score.toFixed(2)}</span>${spine(tag(i), `tone-${data.chunks[i].doc} turning ${rank < 3 ? 'kept' : 'dropped'}`)}<span class="rank-state">${escapeHtml(rank < 3 ? data.l.kept : data.l.dropped)}</span>`, rank < 3 ? 'keep-slot' : 'drop-slot')).join('');
+    record = [t('shelf.scores'), ...RERANK.slice(0, 3).map(([i, score]) => `${tag(i)} · ${score.toFixed(2)}`)];
+  } else {
+    files = data.kept.map((i, n) => slot(n + 1, slip(data, i, 'cited-slip'))).join('');
+    record = [t('shelf.source'), ...data.kept.map((i, n) => `[${n + 1}] → ${tag(i)} · ${escapeHtml(d.docs[data.chunks[i].doc])}`)];
+  }
+  const answer = stage === 10 ? `<div class="answer-note">${d.answer.map(([part, citation]) => `${escapeHtml(part)}${citation ? `<b>[${citation}]</b>` : ''}`).join('')}</div>` : '';
+  return `<div class="archive-board stage-${stage}"><div class="archive-top"><span>RAGIFY / ${t('shelf.ledger')}</span><strong>${escapeHtml(heading)}</strong><span>${String(stage).padStart(2, '0')} / 10</span></div><div class="archive-scene">${upper}<div class="slot-row">${files}</div><div class="shelf-plinth"></div><div class="rolling-ladder"><div class="ladder-rails"></div><div class="ladder-wheel left"></div><div class="ladder-wheel right"></div></div></div><div class="archive-bottom">${ledger(record, stage >= 7)}${answer}</div></div>`;
+}
+
+let lastScene = '';
+initStory(document.querySelector('#story-stage'), {
+  render: ({ stage, local, lang, data, reduced, el }) => {
+    const key = `${stage}:${lang}`;
+    if (key !== lastScene) { el.innerHTML = scene(stage, data); lastScene = key; }
+    el.style.setProperty('--play', reduced ? 1 : local);
+  },
+});
+
+const spines = [...document.querySelectorAll('.spine')];
+const filters = [...document.querySelectorAll('[data-filter]')];
+let filter = 'all';
+let selected = 0;
+
+function visibleSpines() {
+  return spines.filter(spine => filter === 'all' || spine.querySelector('.spine-type').textContent === filter);
+}
+
+function show(index) {
+  selected = index;
+  const spine = spines[selected];
+  spines.forEach((item, i) => item.setAttribute('aria-current', String(i === selected)));
+  document.querySelector('[data-featured-kind]').textContent = spine.querySelector('.spine-type').textContent;
+  document.querySelector('[data-featured-index]').textContent = `${String(selected + 1).padStart(2, '0')} / ${spines.length}`;
+  document.querySelector('[data-featured-title]').textContent = t(spine.querySelector('.spine-title').dataset.i18n);
+  document.querySelector('[data-caption-title]').textContent = t(spine.querySelector('.spine-title').dataset.i18n);
+  document.querySelector('.featured-card').style.background = getComputedStyle(spine).backgroundColor;
+  document.querySelector('.featured-card').style.color = getComputedStyle(spine).color;
+}
+
+function setFilter(next) {
+  filter = next;
+  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === filter)));
+  spines.forEach(spine => { spine.hidden = filter !== 'all' && spine.querySelector('.spine-type').textContent !== filter; });
+  if (!visibleSpines().includes(spines[selected])) show(spines.indexOf(visibleSpines()[0]));
+}
+
+spines.forEach((spine, i) => spine.addEventListener('click', () => show(i)));
+filters.forEach(button => button.addEventListener('click', () => setFilter(button.dataset.filter)));
+for (const [selector, direction] of [['[data-prev]', -1], ['[data-next]', 1]]) {
+  document.querySelector(selector).addEventListener('click', () => {
+    const visible = visibleSpines();
+    show(spines.indexOf(visible[(visible.indexOf(spines[selected]) + direction + visible.length) % visible.length]));
+  });
+}
+function syncLanguage() {
+  spines.forEach(spine => { spine.setAttribute('aria-label', t(spine.querySelector('.spine-title').dataset.i18n)); });
+  show(selected);
+}
+document.addEventListener('langchange', syncLanguage);
+setFilter('all');
+syncLanguage();
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md b/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md
new file mode 100644
index 0000000..b7c422b
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md
@@ -0,0 +1,17 @@
+# Archive variant — filmstrip story
+
+The cover-flow hero stays. How it works uses a flat horizontal filmstrip: neighboring chapter frames, sprocket holes, a moving playhead, storyboard timecode, and evidence captions exposed within the selected frame. The timecode is a chapter clock, not a measured runtime. Present uses the same strip and archive controls at full screen. The shared story controller still owns scrolling, keyboard navigation, language changes, and reduced motion.
+
+- 0: Three source documents appear as archive frames.
+- 1: Upload shows each file type, OCR, and extracted text.
+- 2: A document separates into four numbered, page-tagged passages.
+- 3: The vector is burned onto a frame; numbered passages group by topic.
+- 4: Vector and BM25 tracks record the passages and question terms.
+- 5: Linked source passages surround the exact entity route to Clause 7.
+- 6: The question and its vector share a frame with a passage in the same space.
+- 7: Meaning and BM25 ranking strips feed a rank-fused candidate strip.
+- 8: The graph route reveals passage 7, which search missed.
+- 9: Illustrative reranker scores order six candidates; three are kept.
+- 10: Citation numbers in the answer lead to the three exact source passages.
+
+Validation: static syntax and frontend tests only. Browser layout and interactions remain for the reviewer to render at desktop and mobile sizes.
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/index.html b/RAG/CODE/frontend/variants/codex-vhs-archive/index.html
new file mode 100644
index 0000000..5ce9556
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/index.html
@@ -0,0 +1,89 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#e9ebec">
+  <meta name="description" content="RAGIFY answers questions about your documents and shows the passages each answer is based on." data-i18n-attr="content:meta.description">
+  <title>RAGIFY — Document archive</title>
+  <link rel="stylesheet" href="./style.css">
+  <script type="module" src="./variant.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <div class="bar">
+      <a class="brand" href="#top" aria-label="RAGIFY home" data-i18n-attr="aria-label:nav.home"><svg class="brand-mark" data-logo viewBox="0 0 24 24" aria-hidden="true"></svg><span>RAGIFY</span></a>
+      <nav class="nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.main">
+        <a href="#how" data-story-start data-i18n="nav.how">How it works</a>
+        <a href="#modes" data-i18n="nav.modes">Retrieval modes</a>
+        <div class="lang-switch" role="group" aria-label="Language" data-i18n-attr="aria-label:nav.lang" data-lang-switch><button type="button" data-lang="en" lang="en">EN</button><button type="button" data-lang="fr" lang="fr">FR</button></div>
+        <a class="nav-open" href="/#workspace" data-i18n="hero.open">Open workspace</a>
+      </nav>
+    </div>
+  </header>
+  <main>
+    <section class="archive-hero" id="top" aria-labelledby="hero-title">
+      <span class="edge-glyph edge-left" aria-hidden="true">R</span><span class="edge-glyph edge-right" aria-hidden="true">A</span>
+      <div class="hero-heading">
+        <p class="eyebrow"><span class="tiny-square" aria-hidden="true"></span><span data-i18n="archive.eyebrow">The document archive</span><span class="eyebrow-line" aria-hidden="true"></span><span>01 / 10</span></p>
+        <h1 id="hero-title" data-i18n="hero.title">Ask your documents. Check every answer against its source.</h1>
+      </div>
+      <div class="archive-stage" aria-label="Document archive" data-i18n-attr="aria-label:archive.label">
+        <div class="archive-horizon" aria-hidden="true"></div>
+        <div class="archive-deck" data-archive-deck></div>
+      </div>
+      <div class="selected-document" aria-live="polite"><p class="selection-meta"><span data-i18n="archive.selected">Selected document</span><span class="selection-rule" aria-hidden="true"></span><span data-archive-count>01 / 10</span></p><h2 data-archive-title>Q3 operations report</h2></div>
+      <div class="hero-bottom">
+        <p class="lede" data-i18n="hero.lede">RAGIFY indexes your PDFs, Word files and notes, answers questions about them, and links each sentence of the answer to the passage it came from.</p>
+        <div class="hero-actions"><a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a><a class="button button-outline" href="#how" data-story-start data-i18n="hero.how">See how it works</a><button class="button button-text" type="button" data-present data-i18n="hero.present">Present</button></div>
+      </div>
+      <div class="archive-timeline"><span class="timeline-end">01</span><label class="timeline-control"><span class="visually-hidden" data-i18n="archive.scrub">Browse documents</span><input type="range" min="1" max="10" value="1" data-archive-range aria-label="Browse documents" data-i18n-attr="aria-label:archive.scrub"><span class="timeline-ticks" aria-hidden="true"></span></label><span class="timeline-end">10</span></div>
+    </section>
+    <section class="hero" id="how" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+      <div class="hero-pin">
+        <div class="story" data-story>
+          <div class="steps" role="group" aria-label="How an answer is built" data-i18n-attr="aria-label:story.label">
+            <div class="phase"><p data-i18n="story.phase1">Indexing your documents</p><div><button type="button" data-step="1" data-i18n-attr="aria-label:story.s1.title" aria-label="Upload"><span>1</span></button><button type="button" data-step="2" data-i18n-attr="aria-label:story.s2.title" aria-label="Split"><span>2</span></button><button type="button" data-step="3" data-i18n-attr="aria-label:story.s3.title" aria-label="Embed"><span>3</span></button><button type="button" data-step="4" data-i18n-attr="aria-label:story.s4.title" aria-label="Index"><span>4</span></button><button type="button" data-step="5" data-i18n-attr="aria-label:story.s5.title" aria-label="Link"><span>5</span></button></div></div>
+            <div class="phase"><p data-i18n="story.phase2">Answering a question</p><div><button type="button" data-step="6" data-i18n-attr="aria-label:story.s6.title" aria-label="Ask"><span>6</span></button><button type="button" data-step="7" data-i18n-attr="aria-label:story.s7.title" aria-label="Search"><span>7</span></button><button type="button" data-step="8" data-i18n-attr="aria-label:story.s8.title" aria-label="Expand"><span>8</span></button><button type="button" data-step="9" data-i18n-attr="aria-label:story.s9.title" aria-label="Rerank"><span>9</span></button><button type="button" data-step="10" data-i18n-attr="aria-label:story.s10.title" aria-label="Answer"><span>10</span></button></div></div>
+          </div>
+          <div class="captions" aria-live="polite">
+            <article data-step="0"><h2><span data-i18n="story.label">How an answer is built</span></h2><p data-i18n="story.s0.text">Follow one question from three documents to a cited answer. Scroll, or pick a step.</p></article>
+            <article data-step="1"><h2><span class="caption-n">1</span><span data-i18n="story.s1.title">Upload</span></h2><p data-i18n="story.s1.text">Add PDFs, Word files and notes. RAGIFY extracts their text; scanned pages are read with OCR.</p></article>
+            <article data-step="2"><h2><span class="caption-n">2</span><span data-i18n="story.s2.title">Split</span></h2><p data-i18n="story.s2.text">Each document is cut into passages. Every passage remembers its document, heading and page, so an answer can point back to the exact place.</p></article>
+            <article data-step="3"><h2><span class="caption-n">3</span><span data-i18n="story.s3.title">Embed</span></h2><p data-i18n="story.s3.text">An embedding model turns each passage into a vector, a list of 2,048 numbers that encodes its meaning. Passages about the same thing land close together.</p></article>
+            <article data-step="4"><h2><span class="caption-n">4</span><span data-i18n="story.s4.title">Index</span></h2><p data-i18n="story.s4.text">Vectors go into a Neo4j vector index for search by meaning. Words go into a keyword index (BM25) for exact terms.</p></article>
+            <article data-step="5"><h2><span class="caption-n">5</span><span data-i18n="story.s5.title">Link</span></h2><p data-i18n="story.s5.text">A language model reads every passage, names its entities and the relations between them, and links each fact to the passage it came from. Together they form a knowledge graph.</p></article>
+            <article data-step="6"><h2><span class="caption-n">6</span><span data-i18n="story.s6.title">Ask</span></h2><p data-i18n="story.s6.text">Your question is embedded with the same model, so it lands in the same space as the passages.</p></article>
+            <article data-step="7"><h2><span class="caption-n">7</span><span data-i18n="story.s7.title">Search</span></h2><p data-i18n="story.s7.text">Hybrid search takes the passages nearest in meaning and the passages that share the question’s keywords, then merges both rankings.</p></article>
+            <article data-step="8"><h2><span class="caption-n">8</span><span data-i18n="story.s8.title">Expand</span></h2><p data-i18n="story.s8.text">GraphRAG follows entities in the results through the graph to passages a search would miss: here, the contract clause about late shipments.</p></article>
+            <article data-step="9"><h2><span class="caption-n">9</span><span data-i18n="story.s9.title">Rerank</span></h2><p data-i18n="story.s9.text">A reranking model scores every candidate against the question. Only the best are kept: three here, eight by default.</p></article>
+            <article data-step="10"><h2><span class="caption-n">10</span><span data-i18n="story.s10.title">Answer</span></h2><p data-i18n="story.s10.text">The model writes the answer from the kept passages only and cites each one. In the workspace, every citation opens its source.</p></article>
+          </div>
+        </div>
+          <div class="present-bar">
+            <button type="button" data-present-prev data-i18n-attr="aria-label:present.prev" aria-label="Previous step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
+            <button type="button" data-present-next data-i18n-attr="aria-label:present.next" aria-label="Next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
+            <button type="button" data-present-exit data-i18n-attr="aria-label:present.exit" aria-label="Exit presentation"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
+            <span data-present-count></span>
+          </div>
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <div id="story-stage" class="film-stage" aria-hidden="true"></div>
+          <p class="scroll-hint" aria-hidden="true" data-i18n="hero.scroll">Scroll to see how an answer is built</p>
+        </div>
+      </div>
+    </section>
+
+
+    <section class="modes-section" id="modes" aria-labelledby="modes-title"><div class="section-inner"><div class="section-heading"><p class="eyebrow"><span class="tiny-square" aria-hidden="true"></span><span data-i18n="archive.methods">RETRIEVAL / METHODS</span></p><h2 id="modes-title" data-i18n="modes.title">Six retrieval modes</h2><p data-i18n="modes.lede">Switch mode per question to see how the retrieval strategy changes the passages found and the answer written. Research mode shows every ranking, score and timing behind the answer.</p></div><div class="mode-list">
+      <article class="mode-row"><span class="mode-index">01</span><div><h3>GraphRAG</h3><p data-i18n="modes.graphrag">Hybrid search, then expansion through linked entities, then reranking.</p></div><span class="mode-symbol" aria-hidden="true">◇</span></article>
+      <article class="mode-row"><span class="mode-index">02</span><div><h3 data-i18n="modes.hybrid_rerank.name">Hybrid with reranking</h3><p data-i18n="modes.hybrid_rerank">Meaning and keyword results combined, then reordered by a reranking model.</p></div><span class="mode-symbol" aria-hidden="true">✳</span></article>
+      <article class="mode-row"><span class="mode-index">03</span><div><h3 data-i18n="modes.hybrid.name">Hybrid</h3><p data-i18n="modes.hybrid">Meaning and keyword rankings merged with reciprocal rank fusion.</p></div><span class="mode-symbol" aria-hidden="true">✕</span></article>
+      <article class="mode-row"><span class="mode-index">04</span><div><h3 data-i18n="modes.dense.name">Dense</h3><p data-i18n="modes.dense">Passages closest in meaning to the question.</p></div><span class="mode-symbol" aria-hidden="true">◉</span></article>
+      <article class="mode-row"><span class="mode-index">05</span><div><h3 data-i18n="modes.sparse.name">Sparse</h3><p data-i18n="modes.sparse">Passages that share the question's terms (BM25).</p></div><span class="mode-symbol" aria-hidden="true">#</span></article>
+      <article class="mode-row"><span class="mode-index">06</span><div><h3 data-i18n="modes.llm.name">LLM only</h3><p data-i18n="modes.llm">The model answers without your documents. A baseline for comparison.</p></div><span class="mode-symbol" aria-hidden="true">—</span></article>
+    </div></div></section>
+    <section class="closing" aria-labelledby="closing-title"><div class="closing-inner"><p class="eyebrow"><span class="tiny-square" aria-hidden="true"></span><span data-i18n="archive.next">YOUR ARCHIVE, NEXT</span></p><h2 id="closing-title" data-i18n="cta.title">Start with your own documents.</h2><a class="button button-primary" href="/#workspace" data-i18n="hero.open">Open workspace</a></div></section>
+  </main>
+  <footer class="site-footer"><div class="bar"><span>RAGIFY</span><span data-i18n="footer.program">Executive Master in Data Engineering, EHTP, 2025–2026</span></div></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/style.css b/RAG/CODE/frontend/variants/codex-vhs-archive/style.css
new file mode 100644
index 0000000..c0b959d
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/style.css
@@ -0,0 +1,21 @@
+:root{--paper:#e9ebec;--white:#f9f9f7;--ink:#20252c;--muted:#59616b;--rule:#b8bec1;--accent:#bf4f3c;--blue:#2f5bea;--surface:#fff;--slate:#485263;--faint:#65707d;--ease-out:cubic-bezier(.2,.8,.2,1)}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:Arial,Helvetica,sans-serif}button,input{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #2459a9;outline-offset:4px}.visually-hidden{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
+.site-header{height:68px;border-bottom:1px solid var(--rule);background:rgba(233,235,236,.96);position:relative;z-index:40}.bar{width:min(1580px,calc(100% - 72px));height:100%;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:24px}.brand{display:inline-flex;align-items:center;gap:10px;font-size:17px;font-weight:900;letter-spacing:.055em}.brand-mark{width:28px;height:28px;fill:var(--accent);stroke:var(--ink);stroke-width:1.25}.nav{display:flex;align-items:center;gap:clamp(18px,2.6vw,46px);font-size:12px;text-transform:uppercase;letter-spacing:.12em;font-weight:700}.nav>a:not(.nav-open):hover{text-decoration:underline;text-underline-offset:5px}.nav-open{border:1px solid var(--ink);padding:12px 15px}.nav-open:hover,.button-primary:hover{background:#3a424d;color:#fff}.lang-switch{display:flex;border:1px solid var(--rule);padding:2px;gap:2px}.lang-switch button{border:0;padding:6px 7px;background:transparent;color:var(--muted);font-size:11px;font-weight:800}.lang-switch button[aria-pressed=true]{background:var(--ink);color:#fff}
+.archive-hero{position:relative;overflow:hidden;min-height:calc(100svh - 68px);padding:49px 24px 20px;display:flex;flex-direction:column;align-items:center;background:radial-gradient(ellipse 48% 27% at 50% 44%,#fff 0%,#f1f2f1 53%,transparent 100%),var(--paper)}.archive-hero:before{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,transparent 0 3px,rgba(52,59,66,.016) 3px 4px)}.edge-glyph{position:absolute;top:28%;font-family:Georgia,serif;font-weight:700;font-size:clamp(270px,38vw,700px);line-height:1;color:rgba(52,65,70,.055);pointer-events:none}.edge-left{left:-.19em}.edge-right{right:-.15em}.hero-heading{position:relative;z-index:2;text-align:center;width:min(920px,100%)}.eyebrow{display:flex;align-items:center;gap:11px;margin:0;font-size:10px;letter-spacing:.21em;font-weight:800;text-transform:uppercase;color:#5e6266}.hero-heading .eyebrow{justify-content:center}.tiny-square{width:7px;height:7px;display:inline-block;background:var(--accent);flex:none}.eyebrow-line{width:48px;height:1px;background:var(--rule)}h1,h2,h3,p{margin-top:0}.hero-heading h1{font-family:Georgia,'Times New Roman',serif;font-size:clamp(36px,4.1vw,66px);line-height:1.02;font-weight:500;letter-spacing:-.055em;max-width:830px;margin:18px auto 0;text-wrap:balance}
+.archive-stage{position:relative;width:min(1440px,100%);height:clamp(310px,38vh,470px);margin:18px auto 0;perspective:1300px;isolation:isolate}.archive-horizon{position:absolute;left:8%;right:8%;bottom:7%;height:1px;background:linear-gradient(90deg,transparent,var(--rule),transparent)}.archive-horizon:after{content:"";position:absolute;left:28%;right:28%;top:0;height:26px;background:radial-gradient(ellipse at top,rgba(54,63,68,.18),transparent 70%);filter:blur(10px)}.archive-deck{position:absolute;inset:0;transform-style:preserve-3d}.archive-cover{--w:clamp(160px,19vw,255px);position:absolute;left:50%;top:49%;width:var(--w);height:calc(var(--w)*1.35);padding:0;border:0;background:none;transform-style:preserve-3d;transform:translate(-50%,-50%) translate3d(calc(var(--offset)* clamp(71px,12vw,170px)),calc(var(--distance)* 10px),calc(var(--distance)* -110px)) rotateY(var(--angle));transition:transform .7s var(--ease-out),filter .7s var(--ease-out);filter:saturate(calc(1 - var(--distance)* .1));text-align:left}.archive-cover:focus-visible{outline:3px solid #2459a9;outline-offset:4px}.archive-cover:hover:not(.is-selected){transform:translate(-50%,-53%) translate3d(calc(var(--offset)* clamp(71px,12vw,170px)),calc(var(--distance)* 10px),calc(var(--distance)* -110px)) rotateY(var(--angle))}.cover-face{position:absolute;inset:0;display:flex;flex-direction:column;padding:7% 9%;overflow:hidden;background:var(--cover);color:var(--cover-ink,#fff);border-radius:3px 10px 10px 3px;box-shadow:inset 7px 0 rgba(0,0,0,.2),inset 0 0 0 1px rgba(0,0,0,.12),0 22px 28px -14px rgba(25,35,41,.4);backface-visibility:hidden}.cover-spine{position:absolute;left:-20px;top:2%;bottom:2%;width:22px;display:flex;align-items:center;justify-content:space-between;padding:12px 2px;writing-mode:vertical-rl;transform:rotateY(-70deg);transform-origin:right;background:color-mix(in srgb,var(--cover) 78%,#000);color:var(--cover-ink,#fff);font-size:10px;letter-spacing:.15em;box-shadow:inset 2px 0 rgba(0,0,0,.22)}.cover-top{display:flex;justify-content:space-between;gap:10px;font-size:clamp(7px,.6vw,9px);font-weight:800;letter-spacing:.1em;white-space:nowrap}.cover-art{display:block;flex:1;margin:13% 0 8%;opacity:.65}.cover-kind{font-size:clamp(8px,.7vw,11px);font-weight:800;letter-spacing:.15em}.cover-title{font-family:Georgia,serif;font-size:clamp(18px,1.65vw,26px);line-height:1.1;letter-spacing:-.03em;min-height:2.2em}.cover-rule{display:block;width:100%;height:1px;margin-top:10%;background:currentColor;opacity:.6}.art-bars .cover-art{background:linear-gradient(currentColor,currentColor) 8% 100%/12% 35% no-repeat,linear-gradient(currentColor,currentColor) 28% 100%/12% 65% no-repeat,linear-gradient(currentColor,currentColor) 48% 100%/12% 47% no-repeat,linear-gradient(currentColor,currentColor) 68% 100%/12% 85% no-repeat,linear-gradient(currentColor,currentColor) 88% 100%/12% 56% no-repeat}.art-lines .cover-art{background:repeating-linear-gradient(0deg,currentColor 0 2px,transparent 2px 15px);mask:linear-gradient(90deg,#000 60%,transparent)}.art-dots .cover-art{background:radial-gradient(circle,currentColor 2px,transparent 3px) 0 0/17px 17px}.art-rings .cover-art{background:repeating-radial-gradient(circle at 50% 50%,currentColor 0 2px,transparent 3px 18px)}.art-grid .cover-art{background:linear-gradient(currentColor 1px,transparent 1px) 0 0/100% 20%,linear-gradient(90deg,currentColor 1px,transparent 1px) 0 0/20% 100%}.art-quote .cover-art{background:radial-gradient(circle at 30% 35%,currentColor 0 21%,transparent 22%),linear-gradient(currentColor,currentColor) 0 85%/85% 2px no-repeat,linear-gradient(currentColor,currentColor) 0 96%/65% 2px no-repeat}.color-coral{--cover:#a94335}.color-ink{--cover:#25343d}.color-ochre{--cover:#eac56e;--cover-ink:#283036}.color-violet{--cover:#695777}.color-teal{--cover:#397a79}.color-blue{--cover:#446989}.color-paper{--cover:#e7e1d5;--cover-ink:#283036}.color-green{--cover:#5d7964}.color-amber{--cover:#b47844}.color-slate{--cover:#57616a}
+.selected-document{position:relative;z-index:3;text-align:center;min-height:75px}.selection-meta{display:flex;align-items:center;justify-content:center;gap:12px;margin:0;color:#5d6268;font-size:10px;font-weight:800;letter-spacing:.18em}.selection-rule{width:26px;height:1px;background:var(--rule)}.selected-document h2{margin:7px 0 0;color:#a94335;font-family:Georgia,serif;font-weight:500;font-style:italic;font-size:clamp(24px,2.5vw,38px);letter-spacing:-.035em}.hero-bottom{position:relative;z-index:2;text-align:center;width:min(760px,100%);margin:6px auto 0}.lede{font-size:clamp(14px,1.16vw,17px);line-height:1.55;color:#454e57;max-width:68ch;margin:0 auto}.hero-actions{display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:10px;margin-top:18px}.button{display:inline-flex;justify-content:center;align-items:center;min-height:43px;padding:11px 18px;border:1px solid var(--ink);font-size:11px;letter-spacing:.09em;font-weight:800;text-transform:uppercase;transition:background .2s,color .2s}.button-primary{background:var(--ink);color:#fff}.button-outline{background:transparent;color:var(--ink)}.button-outline:hover{background:#fff}.button-text{background:transparent;border-color:transparent;color:var(--ink);text-decoration:underline;text-underline-offset:4px}.archive-timeline{position:relative;z-index:2;width:min(1000px,100%);display:flex;align-items:center;gap:16px;margin:auto auto 0;padding-top:24px;color:#5a6168}.timeline-end{font-size:10px;font-weight:800;letter-spacing:.1em}.timeline-control{position:relative;flex:1;height:32px;display:flex;align-items:center}.timeline-control input{position:relative;z-index:2;width:100%;appearance:none;background:transparent;cursor:pointer}.timeline-control input::-webkit-slider-runnable-track{height:2px;background:linear-gradient(90deg,var(--accent) var(--progress),#a8b0b4 var(--progress))}.timeline-control input::-moz-range-track{height:2px;background:#a8b0b4}.timeline-control input::-moz-range-progress{height:2px;background:var(--accent)}.timeline-control input::-webkit-slider-thumb{appearance:none;width:11px;height:11px;margin-top:-4.5px;border:2px solid var(--accent);border-radius:50%;background:var(--white);box-shadow:0 0 0 4px var(--paper)}.timeline-control input::-moz-range-thumb{width:9px;height:9px;border:2px solid var(--accent);border-radius:50%;background:var(--white)}.timeline-ticks{position:absolute;left:5px;right:5px;top:17px;height:9px;background:repeating-linear-gradient(90deg,#959da2 0 1px,transparent 1px calc(100% / 9));opacity:.8;pointer-events:none}
+/* Existing canvas story: preserve track and fixed presentation geometry on a light surface. */
+.hero{height:1000vh;position:relative;background:#f5f7fb}.hero-pin{position:sticky;top:0;height:100vh;width:min(1480px,calc(100% - 48px));margin:0 auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:40px;align-items:center;overflow:hidden}.hero-art{position:relative;height:min(860px,calc(100vh - 80px));min-width:0;background:#f5f7fb}#hero-canvas{display:block;width:100%;height:100%}.story{grid-area:1/1;display:flex;flex-direction:column;gap:36px;align-self:center}.steps{display:flex;flex-wrap:wrap;gap:14px 22px}.phase p{margin:0 0 8px;font-size:13px;font-weight:700;color:var(--slate)}.phase>div{display:flex;gap:6px}.steps button{width:34px;height:34px;padding:0;border:1.5px solid #b8c0ca;border-radius:50%;background:#fff;color:#4e5866;font-size:13px;font-weight:700;font-variant-numeric:tabular-nums;transition:background .3s,border-color .3s,color .3s,transform .3s}.steps button:hover{border-color:var(--blue);color:var(--blue)}.steps button.done{border-color:var(--blue);background:var(--blue);color:#fff}.steps button[aria-current=step]{border-color:var(--ink);background:var(--ink);color:#fff;transform:scale(1.14)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;transform:translateY(10px);visibility:hidden;transition:opacity .35s,transform .45s,visibility 0s linear .35s}.captions article.active{opacity:1;transform:none;visibility:visible;transition:opacity .45s .08s,transform .55s .08s,visibility 0s}.captions h2{display:flex;align-items:baseline;gap:14px;margin:0;font-size:clamp(32px,3.2vw,48px);font-weight:700;letter-spacing:-.03em}.caption-n{font-size:.5em;font-weight:700;color:var(--blue);font-variant-numeric:tabular-nums}.captions p{margin:16px 0 0;max-width:34ch;font-size:clamp(17px,1.35vw,21px);line-height:1.55;color:var(--slate)}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid #b8c0ca;border-radius:8px;background:#fff;box-shadow:0 8px 24px #111a361f;font-size:13.5px;line-height:1.45;color:var(--ink);pointer-events:none}.scroll-hint{position:absolute;left:0;right:0;bottom:4px;text-align:center;font-size:13px;color:var(--faint);transition:opacity .4s}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:#f5f7fb}body.presenting .hero-art{height:calc(100vh - 8vh)}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:var(--slate);font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid #b8c0ca;border-radius:50%;background:#fff;color:var(--ink)}.present-bar button:hover{border-color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.modes-section{padding:clamp(70px,9vw,140px) 24px;background:#262d33;color:#f5f4ef}.section-inner{width:min(1260px,100%);margin:auto;display:grid;grid-template-columns:1fr 1.45fr;gap:clamp(48px,8vw,150px)}.section-heading{align-self:start;position:sticky;top:45px}.section-heading .eyebrow{color:#d0d4d2}.section-heading h2,.closing h2{font-family:Georgia,serif;font-weight:500;letter-spacing:-.055em;line-height:1.02;text-wrap:balance}.section-heading h2{font-size:clamp(48px,5vw,82px);margin:22px 0}.section-heading>p:last-child{max-width:39ch;font-size:16px;line-height:1.65;color:#c0c9ca}.mode-row{display:grid;grid-template-columns:40px 1fr 44px;gap:20px;align-items:start;padding:28px 0 31px;border-top:1px solid #6e7679}.mode-row:last-child{border-bottom:1px solid #6e7679}.mode-index{font-size:11px;color:#e9a692;letter-spacing:.16em}.mode-row h3{margin:0 0 9px;font-family:Georgia,serif;font-size:clamp(25px,2.2vw,34px);font-weight:500;letter-spacing:-.035em}.mode-row p{max-width:48ch;margin:0;color:#c0c9ca;line-height:1.5;font-size:14px}.mode-symbol{justify-self:end;font-size:32px;line-height:1;color:#daab92}.closing{padding:clamp(85px,12vw,180px) 24px;background:#e6e5e0}.closing-inner{width:min(1260px,100%);margin:auto}.closing h2{max-width:850px;font-size:clamp(58px,8vw,125px);margin:22px 0 38px}.site-footer{border-top:1px solid var(--rule);height:75px;background:#e6e5e0}.site-footer .bar{font-size:11px;color:#505b61;letter-spacing:.06em}.site-footer .bar span:first-child{font-weight:900;letter-spacing:.15em}
+@media(max-width:950px){.section-inner{grid-template-columns:1fr;gap:40px}.section-heading{position:static}.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:0;padding:15px 0}.story{grid-area:1/1;gap:14px}.hero-art{grid-area:2/1;height:100%;min-height:0}.steps{gap:7px 14px}.phase p{font-size:11px;margin-bottom:4px}.phase>div{gap:4px}.steps button{width:28px;height:28px;font-size:11px}.captions h2{font-size:25px}.captions p{margin-top:6px;max-width:none;font-size:15px}body.presenting .hero-pin{display:grid;grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:18px 18px 75px;gap:0}body.presenting .hero-art{height:100%;min-height:0}body.presenting .story{align-self:start}body.presenting .captions h2{font-size:29px}body.presenting .captions p{font-size:17px;max-width:60ch}body.presenting .present-bar{left:18px;bottom:18px}}
+@media(max-width:600px){.site-header{height:62px}.bar{width:calc(100% - 30px)}.nav{gap:8px}.nav>a:not(.nav-open){display:none}.nav-open{padding:9px;font-size:10px}.brand{font-size:14px}.brand-mark{width:23px;height:23px}.archive-hero{min-height:calc(100svh - 62px);padding:34px 16px 14px}.hero-heading h1{font-size:clamp(33px,10vw,50px);margin-top:14px}.eyebrow{font-size:9px;letter-spacing:.13em}.archive-stage{height:clamp(255px,35vh,390px);margin-top:10px}.archive-cover{--w:clamp(155px,43vw,220px);transform:translate(-50%,-50%) translate3d(calc(var(--offset)* 67px),calc(var(--distance)* 7px),calc(var(--distance)* -110px)) rotateY(var(--angle))}.archive-cover:hover:not(.is-selected){transform:translate(-50%,-53%) translate3d(calc(var(--offset)* 67px),calc(var(--distance)* 7px),calc(var(--distance)* -110px)) rotateY(var(--angle))}.cover-title{font-size:19px}.cover-top{font-size:7px}.selected-document{min-height:65px}.hero-actions{gap:6px;margin-top:13px}.button{font-size:10px;padding:9px 11px;min-height:39px}.archive-timeline{padding-top:13px}.hero-pin{width:calc(100% - 24px)}.phase>div{gap:2px}.steps button{width:25px;height:25px;font-size:10px}.captions h2{font-size:22px}.captions p{font-size:14px;line-height:1.4}.mode-row{grid-template-columns:25px 1fr 28px;gap:10px}.mode-symbol{font-size:24px}.site-footer{height:auto;padding:20px 0}.site-footer .bar{align-items:flex-start;flex-direction:column;gap:8px;line-height:1.4}.edge-glyph{font-size:290px;top:32%}}
+@media(max-width:390px){.archive-hero{padding-top:24px}.hero-heading h1{font-size:33px}.archive-stage{height:245px}.archive-cover{--w:150px}.lede{font-size:13px}.hero-actions{margin-top:9px}.selected-document h2{font-size:23px}.phase p{font-size:10px}.steps{gap:5px}.captions p{font-size:13px}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
+
+/* The story is a flat contact strip: one exposed frame, adjacent chapters, and a moving playhead. */
+.hero{background:#d9dcdd}.hero-pin{width:min(1600px,calc(100% - 56px));grid-template-columns:minmax(290px,29%) minmax(0,1fr);gap:24px}.hero-art{background:#d9dcdd;height:min(800px,calc(100vh - 66px));display:flex;align-items:center;min-width:0}.story{gap:28px;z-index:2}.steps{gap:10px 16px}.phase p{text-transform:uppercase;letter-spacing:.12em;font-size:10px;color:#565e63}.phase>div{gap:3px}.steps button{border-radius:2px;width:30px;height:30px;background:#edf0ef;border-color:#9ea8aa;color:#283138}.steps button.done{background:#46545b;border-color:#46545b}.steps button[aria-current=step]{transform:none;background:#a94335;border-color:#a94335;color:#fff}.captions h2{font-family:Georgia,serif;font-weight:500;letter-spacing:-.045em}.caption-n{font-family:Arial,sans-serif;color:#a94335}.captions p{color:#3d474e;max-width:32ch}.scroll-hint{bottom:4px;color:#48545a;text-transform:uppercase;font-size:10px;font-weight:700;letter-spacing:.12em}.film-stage{--play:1;--position:0%;width:100%;height:min(760px,100%);min-width:0;display:flex;flex-direction:column;justify-content:center;color:#f4f0e8;font-family:Arial,Helvetica,sans-serif;overflow:hidden}.film-meta{height:37px;display:flex;align-items:center;gap:10px;padding:0 15px;background:#252d32;font-size:10px;font-weight:800;letter-spacing:.15em}.film-time{margin-left:auto;font-variant-numeric:tabular-nums;color:#f1d3aa}.record-light{width:8px;height:8px;flex:none;border-radius:50%;background:#c9543d;box-shadow:0 0 0 3px #c9543d33}.film-window{background:#1f282d;border:1px solid #1f282d;box-shadow:0 18px 32px #20262b33;min-height:0;display:flex;flex-direction:column}.film-sprockets{height:24px;flex:none;background:repeating-linear-gradient(90deg,transparent 0 12px,#d9dcdd 12px 27px,transparent 27px 39px) 0 50%/100% 10px no-repeat,#20292e}.film-frames{height:clamp(390px,54vh,535px);min-height:0;display:grid;grid-template-columns:minmax(75px,13%) minmax(0,1fr) minmax(75px,13%);gap:5px;padding:0 5px}.side-frame,.main-frame{min-width:0;overflow:hidden;background:#e9e9e3;color:#202a2e}.side-frame{position:relative;padding:17px 9px;display:flex;flex-direction:column;gap:8px;opacity:.62;background:#afb5b4;border:2px solid #e9e9e3}.side-frame small{font-size:9px;font-weight:800;letter-spacing:.13em}.side-frame strong{font-family:Georgia,serif;font-size:clamp(40px,5vw,72px);font-weight:400;line-height:1}.side-frame span{font-family:Georgia,serif;font-size:clamp(13px,1.3vw,20px);line-height:1.15}.main-frame{display:grid;grid-template-rows:auto minmax(0,1fr) auto;border:3px solid #fff}.frame-head{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:13px 17px;border-bottom:1px solid #b8c1be}.frame-head span,.frame-foot,.strip-heading,.frame-card small{font-size:10px;line-height:1.3;font-weight:800;letter-spacing:.1em;text-transform:uppercase}.frame-head span{white-space:nowrap;color:#a94335}.frame-head strong{font-family:Georgia,serif;font-size:clamp(22px,2.2vw,35px);font-weight:500;line-height:1}.frame-body{min-height:0;overflow:auto;overscroll-behavior:contain;padding:16px;scrollbar-color:#9ca7a7 transparent}.frame-foot{padding:8px 17px;border-top:1px solid #b8c1be;color:#536066;font-size:9px}.evidence-strip{margin-bottom:13px}.strip-heading{margin-bottom:7px;color:#a94335}.frame-card{padding:10px 12px;margin:0 0 6px;background:#fff;border-left:3px solid #566b72;box-shadow:0 1px 3px #28343a1c;font-size:clamp(12px,1.02vw,15px);line-height:1.35;overflow-wrap:anywhere}.frame-card small{display:block;margin-bottom:4px;color:#586267;font-size:9px}.frame-card strong{font-family:Georgia,serif;font-size:clamp(17px,1.45vw,23px);line-height:1.3;font-weight:500}.frame-card sup{color:#a94335;font-family:Arial,sans-serif;font-size:.67em;font-weight:800}.film-chip{display:inline-block;padding:3px 6px;margin:2px 3px 2px 0;border:1px solid #b6bebe;color:#2e3e46;font-size:11px;font-weight:700;line-height:1.2;vertical-align:middle}.film-chip.accent,.is-kept{border-color:#a94335;background:#f8e8e1;color:#712c25}.is-dropped{opacity:.55!important;text-decoration:line-through}.path-arrow{display:inline-block;margin:0 5px;color:#a94335;font-size:16px;font-weight:800}.frame-note{margin:10px 0 0;padding:8px 10px;border-top:1px solid #aeb9b9;color:#4b575d;font-family:Georgia,serif;font-size:15px;font-style:italic}.topic-tracks,.index-tracks,.ranking-tracks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.topic-tracks .frame-card:last-child{grid-column:span 2}.point-row{display:flex;flex-wrap:wrap;gap:5px}.point{width:30px;height:30px;display:grid;place-items:center;border:1px solid #829398;border-radius:50%;font-size:9px;font-weight:800}.point-hot{background:#a94335;color:#fff;border-color:#a94335}.film-transport{height:48px;position:relative;background:#252d32;padding:0 18px;display:flex;align-items:center}.chapter-line{width:100%;display:flex;justify-content:space-between;position:relative;z-index:1}.chapter-line:before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:#89949a;z-index:-1}.chapter-mark{display:grid;place-items:center;width:23px;height:23px;border:1px solid #87939a;background:#252d32;color:#e9e9e3;font-size:9px;font-weight:800;font-variant-numeric:tabular-nums}.chapter-mark.current{background:#a94335;border-color:#a94335}.playhead{position:absolute;left:var(--position);top:0;bottom:0;width:2px;background:#e7b767;box-shadow:0 0 0 2px #e7b76733;transform:translateX(-50%);pointer-events:none}.playhead:before{content:"";position:absolute;left:-4px;top:0;border-left:5px solid transparent;border-right:5px solid transparent;border-top:7px solid #e7b767}
+body.presenting .hero-pin{background:#d9dcdd;grid-template-columns:minmax(280px,26%) minmax(0,1fr);padding:22px 24px 75px;gap:26px}body.presenting .hero-art{height:calc(100vh - 105px)}body.presenting .film-stage{height:100%}body.presenting .film-frames{height:min(66vh,650px)}body.presenting .present-bar{left:24px;bottom:20px;color:#253138}body.presenting .present-bar button{border-radius:2px;background:#f5f3ef;border-color:#56646a}body.presenting .captions h2{font-family:Georgia,serif;font-weight:500;font-size:clamp(38px,3.2vw,56px)}body.presenting .captions p{font-size:clamp(17px,1.5vw,23px)}
+@media(max-width:950px){.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px;padding:12px 0}.story{gap:10px}.hero-art{height:100%}.film-stage{height:100%}.film-frames{height:clamp(310px,48vh,440px)}.captions p{max-width:70ch}.topic-tracks,.index-tracks,.ranking-tracks{grid-template-columns:repeat(2,minmax(0,1fr))}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:12px 16px 66px;gap:8px}body.presenting .hero-art{height:100%}body.presenting .film-frames{height:clamp(300px,49vh,490px)}body.presenting .present-bar{left:16px;bottom:12px}}
+@media(max-width:600px){.hero-pin{width:calc(100% - 18px);padding:8px 0}.story{gap:7px}.phase p{font-size:9px}.steps{gap:5px 7px}.phase>div{gap:2px}.steps button{width:24px;height:24px;font-size:10px}.captions h2{font-size:25px}.captions p{font-size:13px;line-height:1.32;margin-top:4px}.hero-art{align-items:stretch}.film-meta{height:29px;padding:0 8px;font-size:8px}.film-sprockets{height:15px;background-size:100% 7px}.film-frames{grid-template-columns:29px minmax(0,1fr) 29px;gap:2px;padding:0 2px;height:clamp(315px,49vh,430px)}.side-frame{padding:8px 2px;align-items:center}.side-frame small,.side-frame span{display:none}.side-frame strong{font-size:18px;writing-mode:vertical-rl}.main-frame{border-width:2px}.frame-head{padding:8px;gap:5px}.frame-head span{font-size:8px}.frame-head strong{font-size:20px}.frame-body{padding:8px}.frame-card{padding:7px 8px;font-size:12px;margin-bottom:4px}.frame-card small,.strip-heading{font-size:8px}.frame-card strong{font-size:16px}.film-chip{font-size:9px}.point{width:24px;height:24px;font-size:8px}.film-transport{height:34px;padding:0 9px}.chapter-mark{width:17px;height:18px;font-size:7px}.frame-foot{font-size:7px;padding:5px 8px}.topic-tracks,.index-tracks,.ranking-tracks{grid-template-columns:1fr}.topic-tracks .frame-card:last-child{grid-column:auto}.frame-note{font-size:12px}body.presenting .hero-pin{padding:8px 9px 58px}body.presenting .story{gap:6px}body.presenting .steps button{width:25px;height:25px;font-size:10px}body.presenting .captions h2{font-size:25px}body.presenting .captions p{font-size:13px;line-height:1.3}body.presenting .film-frames{height:clamp(280px,47vh,410px)}body.presenting .present-bar{left:9px;bottom:8px}body.presenting .present-bar button{width:34px;height:34px}}
+@media(max-width:390px){.film-frames{height:clamp(295px,46vh,390px)}.captions p{font-size:12px}body.presenting .film-frames{height:clamp(270px,42vh,370px)}}
+.film-frames{transform:translateX(calc((1 - var(--play))* 18px))}.is-dropped{opacity:1!important;color:#596366;text-decoration:line-through}
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs b/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs
new file mode 100644
index 0000000..436b6a4
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs
@@ -0,0 +1,187 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory } from '../../js/story.mjs';
+
+addStrings({
+  en: {
+    'archive.eyebrow': 'THE DOCUMENT ARCHIVE',
+    'archive.label': 'Document archive',
+    'archive.selected': 'SELECTED DOCUMENT',
+    'archive.cover': 'RAGIFY / ARCHIVE',
+    'archive.scrub': 'Browse documents',
+    'archive.methods': 'RETRIEVAL / METHODS',
+    'archive.next': 'YOUR ARCHIVE, NEXT',
+  },
+  fr: {
+    'archive.eyebrow': 'LES ARCHIVES DOCUMENTAIRES',
+    'archive.label': 'Archives documentaires',
+    'archive.selected': 'DOCUMENT SÉLECTIONNÉ',
+    'archive.cover': 'RAGIFY / ARCHIVES',
+    'archive.scrub': 'Parcourir les documents',
+    'archive.methods': 'RECHERCHE / MÉTHODES',
+    'archive.next': 'À VOUS DE CRÉER VOS ARCHIVES',
+  },
+});
+
+const documents = [
+  ['PDF', 'coral', 'bars'], ['DOCX', 'ink', 'lines'], ['MD', 'ochre', 'dots'],
+  ['PDF', 'violet', 'rings'], ['TXT', 'teal', 'lines'], ['PDF', 'blue', 'grid'],
+  ['DOCX', 'paper', 'quote'], ['MD', 'green', 'rings'], ['PDF', 'amber', 'grid'],
+  ['TXT', 'slate', 'bars'],
+];
+const deck = document.querySelector('[data-archive-deck]');
+const range = document.querySelector('[data-archive-range]');
+const title = document.querySelector('[data-archive-title]');
+const count = document.querySelector('[data-archive-count]');
+const headingCount = document.querySelector('.eyebrow > span:last-child');
+let selected = 0;
+if (documents.length !== Number(range.max)) throw new Error('Archive count must match the timeline');
+
+for (const [index, [kind, color, art]] of documents.entries()) {
+  const button = document.createElement('button');
+  button.type = 'button';
+  button.className = `archive-cover color-${color} art-${art}`;
+  button.dataset.index = String(index);
+  button.innerHTML = `<span class="cover-spine" aria-hidden="true"><span>${kind}</span><span>${String(index + 1).padStart(2, '0')}</span></span><span class="cover-face" aria-hidden="true"><span class="cover-top"><span data-i18n="archive.cover"></span><span>${String(index + 1).padStart(2, '0')}</span></span><span class="cover-art"></span><span class="cover-kind">${kind}</span><span class="cover-title"></span><span class="cover-rule"></span></span>`;
+  button.addEventListener('click', () => select(index));
+  deck.append(button);
+}
+const covers = [...deck.children];
+
+function select(index) {
+  selected = Math.max(0, Math.min(documents.length - 1, index));
+  const label = t(`cover.${selected + 1}`);
+  const fraction = `${String(selected + 1).padStart(2, '0')} / 10`;
+  title.textContent = label;
+  count.textContent = fraction;
+  headingCount.textContent = fraction;
+  range.value = String(selected + 1);
+  range.setAttribute('aria-valuetext', label);
+  range.style.setProperty('--progress', `${selected / 9 * 100}%`);
+  covers.forEach((cover, i) => {
+    const offset = i - selected;
+    const distance = Math.abs(offset);
+    cover.style.setProperty('--offset', String(offset));
+    cover.style.setProperty('--distance', String(distance));
+    cover.style.setProperty('--angle', `${offset === 0 ? 0 : -Math.sign(offset) * Math.min(73, 43 + distance * 7)}deg`);
+    cover.style.zIndex = String(20 - distance);
+    cover.classList.toggle('is-selected', i === selected);
+    cover.tabIndex = i === selected ? 0 : -1;
+    cover.setAttribute('aria-label', `${t(`cover.${i + 1}`)}, ${documents[i][0]}`);
+    cover.setAttribute('aria-pressed', String(i === selected));
+    cover.querySelector('.cover-title').textContent = t(`cover.${i + 1}`);
+  });
+}
+
+range.addEventListener('input', () => select(Number(range.value) - 1));
+document.addEventListener('langchange', () => select(selected));
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+for (const logo of document.querySelectorAll('[data-logo]')) mountLogo(logo);
+select(0);
+
+// Filmstrip frames are rebuilt only when the chapter or language changes; the controller owns the clock.
+const film = document.getElementById('story-stage');
+const filmWords = {
+  en: { reel:'WORKED EXAMPLE / STORYBOARD', frame:'FRAME', before:'PREVIOUS', after:'NEXT', end:'END OF REEL',
+    source:'SOURCE', pages:'PAGE', passages:'PASSAGES', extract:'EXTRACTED TEXT', scan:'SCANNED PAGE → OCR',
+    vector:'VECTOR', keyword:'KEYWORD', linked:'LINKED FACT', query:'QUESTION', same:'SAME VECTOR SPACE',
+    semantic:'MEANING', lexical:'BM25', merged:'RANK FUSION', path:'GRAPH PATH', graph:'GRAPH ONLY',
+    score:'EXAMPLE RERANKER SCORE', kept:'KEPT', dropped:'DROPPED', answer:'CITED ANSWER',
+    intro:'Three documents. One question. Follow each frame to its source.',
+    index:'Two searchable tracks are recorded for the same passages.',
+    cluster:'Passages on the same topic land close together.',
+    cite:'Each citation opens the exact passage.',
+  },
+  fr: { reel:'EXEMPLE / STORYBOARD', frame:'IMAGE', before:'PRÉCÉDENTE', after:'SUIVANTE', end:'FIN DE LA BANDE',
+    source:'SOURCE', pages:'PAGE', passages:'PASSAGES', extract:'TEXTE EXTRAIT', scan:'PAGE SCANNÉE → OCR',
+    vector:'VECTEUR', keyword:'MOT-CLÉ', linked:'FAIT RELIÉ', query:'QUESTION', same:'MÊME ESPACE VECTORIEL',
+    semantic:'SENS', lexical:'BM25', merged:'FUSION DES RANGS', path:'CHEMIN DU GRAPHE', graph:'GRAPHE SEUL',
+    score:'SCORE DU MODÈLE DE RECLASSEMENT (EXEMPLE)', kept:'GARDÉ', dropped:'ÉCARTÉ', answer:'RÉPONSE CITÉE',
+    intro:'Trois documents. Une question. Remontez de chaque image à sa source.',
+    index:'Deux pistes de recherche enregistrent les mêmes passages.',
+    cluster:'Les passages du même sujet se retrouvent proches.',
+    cite:'Chaque citation ouvre le passage exact.',
+  },
+};
+const esc = value => String(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
+const number = n => String(n).padStart(2, '0');
+const stamped = (label, body, extra = '') => `<div class="frame-card exposure ${extra}"><small>${esc(label)}</small><div>${body}</div></div>`;
+const passage = (data, i, label = '') => {
+  const c = data.chunks[i];
+  return stamped(label || `#${number(i + 1)} · ${esc(data.text.docs[c.doc])} · ${esc(data.l.page)} ${c.page}`, esc(c.text));
+};
+const strip = (heading, items, className = '') => `<div class="evidence-strip ${className}"><div class="strip-heading">${esc(heading)}</div>${items.join('')}</div>`;
+const chip = (text, className = '') => `<span class="film-chip ${className}">${esc(text)}</span>`;
+
+function filmContent(stage, data, w) {
+  const c = data.chunks;
+  const doc = i => `${data.text.docs[i]} · ${data.text.kinds[i]}`;
+  const path = PATH.map(node => node.chunk !== undefined
+    ? `#${number(node.chunk + 1)}` : data.entities[node.entity].name);
+  switch (stage) {
+    case 0:
+      return strip(w.source, data.text.docs.map((_, i) => stamped(doc(i), chip(data.text.kinds[i], 'accent') + ` ${esc(data.text.docs[i])}`)))
+        + `<p class="frame-note exposure">${esc(w.intro)}</p>`;
+    case 1:
+      return strip(w.source, data.text.docs.map((_, i) => stamped(doc(i), chip(data.text.kinds[i]) + ` ${esc(data.text.docs[i])}`)))
+        + strip(w.extract, [stamped(w.scan, chip(data.l.ocr, 'accent')), stamped(`${doc(0)} · ${data.l.page} ${c[0].page}`, esc(c[0].text))]);
+    case 2:
+      return strip(`${w.passages} · ${doc(0)}`, c.slice(0, 4).map(item => passage(data, item.i)));
+    case 3:
+      return strip(w.vector, [stamped(data.l.numbers, chip(data.l.vector, 'accent'))])
+        + `<div class="topic-tracks">${data.clusters.map((cluster, i) => stamped(cluster.name,
+          `<span class="point-row">${cluster.members.map(id => `<span class="point ${id === 1 || id === 5 || id === 6 ? 'point-hot' : ''}" title="#${number(id + 1)}">${number(id + 1)}</span>`).join('')}</span>`, `topic-${i}`)).join('')}</div>`
+        + `<p class="frame-note exposure">${esc(w.cluster)}</p>`;
+    case 4:
+      return `<div class="index-tracks">${strip(data.l.vectorIndex, [stamped(w.semantic, chip(data.l.vector) + ` ${chip('#02')} ${chip('#03')} ${chip('#06')}`)])}
+        ${strip(`${data.l.keywordIndex} / BM25`, [stamped(w.keyword, data.text.keywords.map(term => chip(term, 'accent')).join(' '))])}</div>
+        <p class="frame-note exposure">${esc(w.index)}</p>`;
+    case 5:
+      return strip(w.linked, [passage(data, 1), stamped(w.path, path.map((part, i) => chip(part, i === 0 || i === path.length - 1 ? 'accent' : '')).join('<span class="path-arrow">→</span>')), passage(data, 6)]);
+    case 6:
+      return strip(w.query, [stamped(w.query, `<strong>${esc(data.text.question)}</strong>`), stamped(w.same, chip(data.l.vector, 'accent') + ` ${chip(data.l.numbers)}`), passage(data, 1)]);
+    case 7:
+      return `<div class="ranking-tracks">${strip(w.semantic, data.dense.slice(0, 4).map((id, rank) => stamped(`${number(rank + 1)} / #${number(id + 1)}`, esc(c[id].text))))}
+        ${strip(w.lexical, data.sparseRank.slice(0, 4).map((id, rank) => stamped(`${number(rank + 1)} / #${number(id + 1)}`, esc(c[id].text))))}</div>
+        ${strip(w.merged, [stamped(w.merged, data.hybrid.map(id => chip(`#${number(id + 1)}`, 'accent')).join(' '))])}`;
+    case 8:
+      return strip(w.path, [stamped(w.path, path.map((part, i) => chip(part, i === path.length - 1 ? 'accent' : '')).join('<span class="path-arrow">→</span>')),
+        passage(data, GRAPH[0], w.graph + ` · #${number(GRAPH[0] + 1)} · ${data.text.docs[c[GRAPH[0]].doc]} · ${data.l.page} ${c[GRAPH[0]].page}`)]);
+    case 9:
+      return strip(w.score, RERANK.map(([id, score], rank) => stamped(`${number(rank + 1)} / #${number(id + 1)} · ${score.toFixed(2)} · ${rank < 3 ? w.kept : w.dropped}`,
+        esc(c[id].text), rank < 3 ? 'is-kept' : 'is-dropped')));
+    case 10:
+      return strip(w.answer, [stamped(w.answer, `<strong>${data.text.answer.map(([part, citation]) => `${esc(part)}${citation ? `<sup>[${citation}]</sup>` : ''}`).join('')}</strong>`),
+        ...data.kept.map((id, index) => passage(data, id, `[${index + 1}] · ${w.source} · ${data.text.docs[c[id].doc]} · ${data.l.page} ${c[id].page}`))])
+        + `<p class="frame-note exposure">${esc(w.cite)}</p>`;
+    default: return '';
+  }
+}
+
+let lastFrame = '';
+initStory(film, { render: ({ stage, local, lang, data }) => {
+  const key = `${stage}:${lang}`;
+  const w = filmWords[lang] || filmWords.en;
+  if (key !== lastFrame) {
+    const title = n => n === 0 ? t('story.label') : t(`story.s${n}.title`);
+    film.innerHTML = `<div class="film-meta"><span class="record-light" aria-hidden="true"></span><span>${esc(w.reel)}</span><span class="film-time" data-timecode></span></div>
+      <div class="film-window"><div class="film-sprockets" aria-hidden="true"></div><div class="film-frames">
+      <div class="side-frame prev-frame" aria-hidden="true"><small>${esc(w.before)}</small><strong>${stage ? number(stage - 1) : '—'}</strong><span>${stage ? esc(title(stage - 1)) : ''}</span></div>
+      <div class="main-frame"><div class="frame-head"><span>${esc(w.frame)} ${number(stage)} / ${number(STAGE_COUNT)}</span><strong>${esc(title(stage))}</strong></div><div class="frame-body">${filmContent(stage, data, w)}</div><div class="frame-foot">RAGIFY · ${esc(w.reel)}</div></div>
+      <div class="side-frame next-frame" aria-hidden="true"><small>${stage < STAGE_COUNT ? esc(w.after) : esc(w.end)}</small><strong>${stage < STAGE_COUNT ? number(stage + 1) : '—'}</strong><span>${stage < STAGE_COUNT ? esc(title(stage + 1)) : ''}</span></div>
+      </div><div class="film-sprockets" aria-hidden="true"></div></div>
+      <div class="film-transport"><div class="chapter-line">${Array.from({length: STAGE_COUNT + 1}, (_, i) => `<span class="chapter-mark ${i === stage ? 'current' : ''}" title="${esc(title(i))}">${number(i)}</span>`).join('')}</div><span class="playhead" aria-hidden="true"></span></div>`;
+    lastFrame = key;
+  }
+  const play = stage === 0 ? 1 : Math.max(0, Math.min(1, local));
+  film.style.setProperty('--play', play.toFixed(3));
+  film.style.setProperty('--position', `${((stage + play) / (STAGE_COUNT + 1) * 100).toFixed(2)}%`);
+  film.querySelector('[data-timecode]').textContent = `TC 00:00:${number(stage)}:${number(Math.floor(play * 24))}`;
+  film.querySelectorAll('.exposure').forEach((item, i, all) => {
+    const amount = Math.max(0, Math.min(1, (play * (all.length + 1) - i) * 2));
+    item.style.opacity = amount.toFixed(3);
+    item.style.transform = `translateY(${((1 - amount) * 14).toFixed(1)}px)`;
+  });
+}});
diff --git a/RAG/CODE/frontend/variants/index.html b/RAG/CODE/frontend/variants/index.html
new file mode 100644
index 0000000..23320ed
--- /dev/null
+++ b/RAG/CODE/frontend/variants/index.html
@@ -0,0 +1,47 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <title>RAGIFY landing variants</title>
+  <style>
+    :root { --ink: #111a36; --slate: #4e5a72; --rule: #dce2ec; --paper: #f5f7fb; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: var(--ink); background: var(--paper); }
+    body { margin: 0; padding: 48px clamp(16px, 4vw, 56px) 80px; }
+    h1 { font-size: clamp(30px, 4vw, 48px); letter-spacing: -0.03em; margin: 0 0 8px; }
+    p.lede { color: var(--slate); margin: 0 0 40px; max-width: 70ch; line-height: 1.55; }
+    h2 { font-size: 22px; margin: 48px 0 16px; letter-spacing: -0.01em; }
+    .row { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px; }
+    a.card { display: block; text-decoration: none; color: inherit; background: #fff; border: 1px solid var(--rule); border-radius: 14px; overflow: hidden; transition: transform .25s cubic-bezier(.16,1,.3,1), box-shadow .25s; }
+    a.card:hover, a.card:focus-visible { transform: translateY(-3px); box-shadow: 0 18px 40px -20px rgba(17,26,54,.4); }
+    a.card:focus-visible { outline: 3px solid #2f5bea; outline-offset: 3px; }
+    .frame { position: relative; aspect-ratio: 16 / 10; overflow: hidden; background: var(--paper); }
+    .frame img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: top; }
+    .meta { display: flex; justify-content: space-between; align-items: center; padding: 14px 16px; font-weight: 650; }
+    .meta span { color: var(--slate); font-weight: 500; font-size: 14px; }
+    .missing { padding: 40px 16px; color: var(--slate); }
+  </style>
+</head>
+<body>
+  <h1>Landing page variants</h1>
+  <p class="lede">Each reference template built twice, once per agent. Each card shows the first screen; click it to open the full page. The current site is the Claude version of Book Library.</p>
+  <main id="gallery"></main>
+  <script type="module">
+    const templates = [
+      ['book-library', 'Book Library'], ['facet-glass', 'Facet Glass'], ['vasari-shelf', 'Vasari Shelf'],
+      ['sky-tear', 'Sky Tear'], ['vhs-archive', 'VHS Archive'], ['coastal-cards', 'Coastal Cards'],
+    ];
+    const gallery = document.getElementById('gallery');
+    for (const [slug, name] of templates) {
+      const h2 = Object.assign(document.createElement('h2'), { textContent: name });
+      const row = Object.assign(document.createElement('div'), { className: 'row' });
+      for (const agent of ['claude', 'codex']) {
+        const url = agent === 'claude' && slug === 'book-library' ? '/' : `./${agent}-${slug}/`;
+        const card = Object.assign(document.createElement('a'), { className: 'card', href: url });
+        card.innerHTML = `<div class="frame"><img loading="lazy" alt="" src="./shots/${agent}-${slug}.jpg"></div><div class="meta">${name}<span>${agent === 'claude' ? 'Claude' : 'Codex'}</span></div>`;
+        row.append(card);
+      }
+      gallery.append(h2, row);
+    }
+  </script>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/variants/shots/claude-book-library.jpg b/RAG/CODE/frontend/variants/shots/claude-book-library.jpg
new file mode 100644
index 0000000..b8b056c
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-book-library.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/claude-coastal-cards.jpg b/RAG/CODE/frontend/variants/shots/claude-coastal-cards.jpg
new file mode 100644
index 0000000..f78517a
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-coastal-cards.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/claude-facet-glass.jpg b/RAG/CODE/frontend/variants/shots/claude-facet-glass.jpg
new file mode 100644
index 0000000..b9769c5
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-facet-glass.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/claude-sky-tear.jpg b/RAG/CODE/frontend/variants/shots/claude-sky-tear.jpg
new file mode 100644
index 0000000..c2d7770
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-sky-tear.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/claude-vasari-shelf.jpg b/RAG/CODE/frontend/variants/shots/claude-vasari-shelf.jpg
new file mode 100644
index 0000000..2fa8b9c
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-vasari-shelf.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/claude-vhs-archive.jpg b/RAG/CODE/frontend/variants/shots/claude-vhs-archive.jpg
new file mode 100644
index 0000000..e82bc6d
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/claude-vhs-archive.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-book-library.jpg b/RAG/CODE/frontend/variants/shots/codex-book-library.jpg
new file mode 100644
index 0000000..b4b9a25
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-book-library.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-coastal-cards.jpg b/RAG/CODE/frontend/variants/shots/codex-coastal-cards.jpg
new file mode 100644
index 0000000..fae3bfe
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-coastal-cards.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-facet-glass.jpg b/RAG/CODE/frontend/variants/shots/codex-facet-glass.jpg
new file mode 100644
index 0000000..d8e0b37
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-facet-glass.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-sky-tear.jpg b/RAG/CODE/frontend/variants/shots/codex-sky-tear.jpg
new file mode 100644
index 0000000..c5eb6bb
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-sky-tear.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-vasari-shelf.jpg b/RAG/CODE/frontend/variants/shots/codex-vasari-shelf.jpg
new file mode 100644
index 0000000..871db19
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-vasari-shelf.jpg differ
diff --git a/RAG/CODE/frontend/variants/shots/codex-vhs-archive.jpg b/RAG/CODE/frontend/variants/shots/codex-vhs-archive.jpg
new file mode 100644
index 0000000..f81d288
Binary files /dev/null and b/RAG/CODE/frontend/variants/shots/codex-vhs-archive.jpg differ
```
