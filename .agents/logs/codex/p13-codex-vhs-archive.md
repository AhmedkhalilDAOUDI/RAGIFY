# Codex result: p13-codex-vhs-archive

## Codex final message
Built the **codex-vhs-archive** landing page with a 3D document cover flow, timeline scrubber, bilingual labels, six retrieval modes, and the existing ten-step story and Present controls.

**Handoff:** [index.html](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-vhs-archive/RAG/CODE/frontend/variants/codex-vhs-archive/index.html), [style.css](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-vhs-archive/RAG/CODE/frontend/variants/codex-vhs-archive/style.css), [variant.mjs](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-vhs-archive/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs), and [NOTES.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-vhs-archive/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md) were added. `node --check` passed; `node --test RAG/CODE/frontend/tests/` passed **12/12**. Static checks confirmed all story steps, workspace links, and local module paths.

Skipped: visual and console verification. Chrome failed to launch, and the sandbox blocked the local server, so browser behavior remains the open check.

Codex session ID: 01a238be-2ee0-7732-bdd0-048152420612
Resume in Codex: codex resume 01a238be-2ee0-7732-bdd0-048152420612

## Diff vs main
```diff
 .../frontend/variants/codex-vhs-archive/NOTES.md   |  6 ++
 .../frontend/variants/codex-vhs-archive/index.html | 89 ++++++++++++++++++++++
 .../frontend/variants/codex-vhs-archive/style.css  | 13 ++++
 .../variants/codex-vhs-archive/variant.mjs         | 83 ++++++++++++++++++++
 4 files changed, 191 insertions(+)
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md b/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md
new file mode 100644
index 0000000..040b7d1
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/NOTES.md
@@ -0,0 +1,6 @@
+# Archive variant
+
+- Adapted the reference's pale archival surface, receding 3D document spines, centered cover, oversized edge glyphs and bottom timeline.
+- The ten document titles already used on RAGIFY's landing page form a keyboard accessible archive. The range control and covers select a document; the centered cover and label update in English or French.
+- The existing ten-step canvas story is reused without changes. All art is CSS; no external assets or requests.
+- Unfinished: none known.
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/index.html b/RAG/CODE/frontend/variants/codex-vhs-archive/index.html
new file mode 100644
index 0000000..96d28ca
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
+          <canvas id="hero-canvas"></canvas>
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
index 0000000..c7c712e
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/style.css
@@ -0,0 +1,13 @@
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
diff --git a/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs b/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs
new file mode 100644
index 0000000..4dcfbe2
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vhs-archive/variant.mjs
@@ -0,0 +1,83 @@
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
+initStory(document.getElementById('hero-canvas'));
```
