# Codex result: p13-codex-coastal-cards

## Codex final message
Built the [coastal-cards variant](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-coastal-cards/RAG/CODE/frontend/variants/codex-coastal-cards/index.html) with a pastel card fan, bilingual landing page, six retrieval modes, and the existing ten-step story.

**Handoff:** Changed `index.html`, `style.css`, `variant.mjs`, and `NOTES.md` in the variant folder. `node --test RAG/CODE/frontend/tests/` passed **12/12**; module syntax and structural checks passed.

Visual browser QA remains open: the sandbox blocked the local server, and headless Chrome exited before rendering. No dependencies were added.

Codex session ID: 01a238be-8d28-7bd3-aea4-437934e40c85
Resume in Codex: codex resume 01a238be-8d28-7bd3-aea4-437934e40c85

## Diff vs main
```diff
 .../frontend/variants/codex-coastal-cards/NOTES.md |   5 ++
 .../variants/codex-coastal-cards/index.html        | 100 +++++++++++++++++++++
 .../variants/codex-coastal-cards/style.css         |  11 +++
 .../variants/codex-coastal-cards/variant.mjs       |  36 ++++++++
 4 files changed, 152 insertions(+)
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md b/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md
new file mode 100644
index 0000000..e1cf346
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/NOTES.md
@@ -0,0 +1,5 @@
+# Coastal cards variant
+
+- Took the reference's soft grey ground, spare navigation, centered headline, and fan of tall rounded cards rising from the bottom edge.
+- Adapted the cards into abstract documents, passages, linked evidence, and a cited answer. Their pastel art is CSS drawn and purely decorative. The original ten-step canvas story follows on a light surface.
+- Visual browser QA remains unverified: the sandbox denied the local server, headless Chrome exited before rendering, and browser access was unavailable. Static structure and frontend tests passed.
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/index.html b/RAG/CODE/frontend/variants/codex-coastal-cards/index.html
new file mode 100644
index 0000000..3a771ff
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
+        <div class="hero-art" role="img" data-i18n-attr="aria-label:story.art" aria-label="A worked example: three documents are split into passages, embedded, indexed and linked into a graph; a question retrieves, expands and reranks passages, and the answer cites three of them">
+          <canvas id="hero-canvas"></canvas>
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
index 0000000..58ca31d
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/style.css
@@ -0,0 +1,11 @@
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
diff --git a/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs b/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs
new file mode 100644
index 0000000..df1ca55
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-coastal-cards/variant.mjs
@@ -0,0 +1,36 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory } from '../../js/story.mjs';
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
+    'coastal.back': 'Back to top ↑'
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
+    'coastal.back': 'Retour en haut ↑'
+  }
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+initStory(document.getElementById('hero-canvas'));
+document.title = `RAGIFY — ${t('hero.title')}`;
+document.addEventListener('langchange', () => { document.title = `RAGIFY — ${t('hero.title')}`; });
```
