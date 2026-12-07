# Codex result: p13-codex-sky-tear

## Codex final message
Built the sky tear landing page with a CSS sky and torn source passage, an original SVG collage, the existing ten step story, six retrieval modes, EN/FR switching, and presentation controls.

**Handoff:** Changed [index.html](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-sky-tear/RAG/CODE/frontend/variants/codex-sky-tear/index.html), [style.css](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-sky-tear/RAG/CODE/frontend/variants/codex-sky-tear/style.css), [variant.mjs](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-sky-tear/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs), and [NOTES.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-sky-tear/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md). `node --check`, static checks, and all 12 frontend tests passed.

Skipped browser visual and console verification: this sandbox denied local server binding, and headless Chrome exited before capture. Rendering and interaction in a browser remain the open check.

Codex session ID: 01a238be-046e-79c3-a445-cbbc0461f6c1
Resume in Codex: codex resume 01a238be-046e-79c3-a445-cbbc0461f6c1

## Diff vs main
```diff
 RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md |   5 +
 .../frontend/variants/codex-sky-tear/index.html    | 122 +++++++++++++++++++++
 .../frontend/variants/codex-sky-tear/style.css     |  17 +++
 .../frontend/variants/codex-sky-tear/variant.mjs   |  50 +++++++++
 4 files changed, 194 insertions(+)
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md b/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md
new file mode 100644
index 0000000..bc7eda8
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/NOTES.md
@@ -0,0 +1,5 @@
+## Sky tear variant
+
+- Took the bright sky, soft cloud forms, torn collage opening, pale editorial section, and layered interface composition from the reference description.
+- The opening reveals a source passage behind the sky. A drawn document interface and an original SVG bust turn the citation trail into a visual collage. The existing ten-step canvas story remains the interactive explanation.
+- All imagery is local CSS or SVG. No external assets or requests. A browser render could not be inspected here because this sandbox denied local server binding and headless Chrome exited before capture; static checks and frontend tests passed.
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/index.html b/RAG/CODE/frontend/variants/codex-sky-tear/index.html
new file mode 100644
index 0000000..02b6706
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
+          <div class="source-sheet">
+            <div class="sheet-top"><span data-i18n="sky.source">SOURCE / PASSAGE 02</span><span>↗ 02</span></div>
+            <div class="sheet-lines" aria-hidden="true"><i></i><i></i><i></i></div>
+            <p data-i18n="sky.passage">In September, Nortrans missed two shipments because of a strike.</p>
+            <div class="sheet-lines lower" aria-hidden="true"><i></i><i></i></div>
+            <span class="sheet-foot">[2] · PDF</span>
+          </div>
+          <div class="tear-edge" aria-hidden="true"></div><div class="tear-cut" aria-hidden="true"></div>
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
+          <canvas id="hero-canvas"></canvas>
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
index 0000000..3407788
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/style.css
@@ -0,0 +1,17 @@
+:root{--paper:#f5f7fb;--surface:#fff;--ink:#112337;--slate:#4c6271;--faint:#617989;--rule:#d7e0e6;--blue:#1764aa;--marker:#ffe17a;--ease-out:cubic-bezier(.16,1,.3,1);font:16px/1.55 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--ink);background:var(--paper);font-synthesis:none;-webkit-font-smoothing:antialiased}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-width:320px}button{font:inherit;cursor:pointer}a{color:inherit;text-decoration:none}a:hover{text-decoration:none}p,h1,h2{margin:0}h1,h2{letter-spacing:-.055em;line-height:1.04}svg{display:block}:focus-visible{outline:3px solid #0c4285;outline-offset:4px}button:focus-visible{outline-offset:3px}
+.site-header{position:absolute;inset:0 0 auto;z-index:20;color:#102d4c}.nav-wrap{width:min(1510px,calc(100% - 76px));height:86px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:24px;border-bottom:1px solid rgba(10,57,102,.25)}.brand{display:inline-flex;align-items:center;gap:10px;font-weight:850;letter-spacing:-.045em;font-size:22px}.brand-mark{width:31px;height:31px;fill:#12345d;stroke:#12345d;stroke-width:1.5}.site-header nav{display:flex;align-items:center;gap:clamp(16px,2vw,34px);font-size:14px;font-weight:700}.site-header nav>a:not(.nav-cta):hover,.text-link:hover,.story-link:hover{text-decoration:underline;text-underline-offset:5px}.lang-switch{display:flex;align-items:center;padding:3px;border:1px solid rgba(17,49,77,.35);border-radius:99px}.lang-switch button{border:0;background:transparent;padding:5px 8px;color:#2e5775;font-size:11px;font-weight:800;border-radius:99px}.lang-switch button[aria-pressed=true]{background:#12375c;color:#fff}.nav-cta{padding:10px 17px;border-radius:99px;background:#153b5d;color:#fff;white-space:nowrap}.nav-cta:hover,.button-dark:hover{background:#25567c}
+.sky{position:relative;isolation:isolate;min-height:780px;min-height:100svh;overflow:hidden;background:linear-gradient(180deg,#82c5f4 0%,#76c3f5 48%,#bce2f7 100%)}.sky:before{content:"";position:absolute;inset:0;z-index:-2;background:radial-gradient(ellipse 37% 23% at 73% 16%,rgba(255,255,255,.25),transparent 70%),radial-gradient(ellipse 30% 16% at 20% 73%,rgba(255,255,255,.3),transparent 75%)}.cloud{position:absolute;z-index:-1;height:120px;width:380px;filter:blur(4px);opacity:.65;background:radial-gradient(ellipse 25% 48% at 17% 65%,#fff 98%,transparent 100%),radial-gradient(ellipse 29% 62% at 42% 45%,#fff 98%,transparent 100%),radial-gradient(ellipse 33% 52% at 69% 64%,#fff 98%,transparent 100%)}.cloud-one{top:18%;left:-85px;transform:scale(.8)}.cloud-two{top:10%;right:-90px;transform:scale(1.15)}.cloud-three{bottom:12%;right:19%;transform:scale(.55);opacity:.35}.sky-grid{width:min(1510px,calc(100% - 76px));min-height:780px;min-height:100svh;margin:auto;padding:145px 0 75px;display:grid;grid-template-columns:minmax(0,1fr) minmax(380px,1fr);align-items:center;gap:2vw}.sky-copy{position:relative;z-index:4;max-width:710px}.eyebrow,.section-label{display:block;font-size:12px;font-weight:850;letter-spacing:.24em}.eyebrow{margin-bottom:25px;color:#174a72}.sky h1{font-family:Georgia,"Iowan Old Style",serif;font-weight:500;font-size:clamp(58px,5.8vw,106px);letter-spacing:-.075em;line-height:.99;color:#092e4e;text-wrap:balance}.lede{max-width:53ch;margin-top:30px;font-size:clamp(17px,1.45vw,21px);line-height:1.55;color:#214a67}.hero-actions{display:flex;align-items:center;flex-wrap:wrap;gap:20px;margin-top:34px}.button{display:inline-flex;align-items:center;justify-content:center;min-height:51px;padding:12px 23px;border-radius:3px;font-size:14px;font-weight:800}.button-dark{background:#12375c;color:#fff;box-shadow:5px 6px 0 rgba(12,57,94,.18)}.text-link{border:0;padding:10px 0;background:none;color:#123b5b;font-size:14px;font-weight:800}.present-link{border-left:1px solid rgba(20,58,89,.3);padding-left:20px}.sky-bottom{position:absolute;bottom:22px;left:38px;right:38px;display:flex;justify-content:space-between;align-items:center;font-size:11px;font-weight:800;letter-spacing:.22em;color:#24577a}.sky-bottom span:nth-child(2){font-size:24px;font-weight:300}
+.tear-scene{position:relative;min-height:640px;filter:drop-shadow(0 30px 34px rgba(18,66,102,.14))}.source-sheet{position:absolute;inset:9% 6% 5% 7%;padding:11% 10%;background:#183145;color:#f3eee2;transform:rotate(3deg);box-shadow:14px 18px 0 rgba(12,52,80,.16)}.source-sheet:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent,transparent 28px,rgba(255,255,255,.035) 29px,transparent 30px);pointer-events:none}.sheet-top,.sheet-foot{display:flex;justify-content:space-between;font-size:11px;font-weight:700;letter-spacing:.16em;color:#b9d1dc}.sheet-lines{display:grid;gap:10px;margin-top:57px}.sheet-lines i{display:block;width:88%;height:8px;background:#6f8993;opacity:.3}.sheet-lines i:nth-child(2){width:69%}.sheet-lines i:nth-child(3){width:80%}.sheet-lines.lower{margin-top:35px}.source-sheet p{position:relative;max-width:16ch;margin:30px 0 0;font-family:Georgia,serif;font-size:clamp(31px,3.2vw,55px);line-height:1.16;letter-spacing:-.035em}.source-sheet p:after{content:"";position:absolute;left:-2%;right:2%;bottom:-8px;height:14px;background:#f9d984;opacity:.8;z-index:-1;transform:rotate(-2deg)}.sheet-foot{position:absolute;bottom:10%;right:11%}.tear-edge,.tear-cut{position:absolute;inset:0;pointer-events:none}.tear-edge{background:#fffdf5;clip-path:polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,30% 12%,40% 14%,48% 9%,56% 15%,66% 11%,72% 20%,81% 21%,77% 32%,86% 42%,80% 51%,86% 61%,78% 69%,76% 79%,68% 77%,59% 84%,49% 80%,40% 85%,32% 77%,26% 74%,29% 63%,20% 57%,26% 48%,19% 39%,27% 32%,25% 22%);clip-path:polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,28% 7%,39% 10%,47% 5%,55% 10%,67% 6%,75% 15%,87% 17%,82% 29%,92% 40%,86% 50%,93% 63%,84% 72%,82% 85%,70% 82%,60% 91%,49% 86%,40% 93%,31% 84%,20% 80%,23% 67%,13% 59%,20% 48%,12% 37%,22% 29%,19% 17%)}.tear-cut{background:linear-gradient(170deg,#80c5f3 5%,#8bcbf5 58%,#bce3f8 100%)}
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
diff --git a/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs b/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs
new file mode 100644
index 0000000..56ae7cc
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-sky-tear/variant.mjs
@@ -0,0 +1,50 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory } from '../../js/story.mjs';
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
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+document.title = `RAGIFY — ${t('sky.answer')}`;
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+initStory(document.getElementById('hero-canvas'));
+document.addEventListener('langchange', () => { document.title = `RAGIFY — ${t('sky.answer')}`; });
```
