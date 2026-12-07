# Codex result: p13-codex-vasari-shelf

## Codex final message
Built the **Vasari shelf** landing-page variant in [codex-vasari-shelf](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-vasari-shelf/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html). It includes the document-spine hero, featured source, filters, bilingual controls, ten-step story, retrieval modes, and workspace links.

**Handoff:** Changed `index.html`, `style.css`, `variant.mjs`, and `NOTES.md` in that folder. `node --check` passed; `node --test RAG/CODE/frontend/tests/` passed **12/12**. Static checks confirmed the story markup, shelf controls, and local-only assets.

**Open issue:** I could not verify the rendered page: the sandbox blocked the local HTTP server, and headless Chrome exited before taking a screenshot. Visual layout and browser console behavior remain unchecked.

Codex session ID: 01a238bd-ecc5-78a1-8efc-f85fc9b675bd
Resume in Codex: codex resume 01a238bd-ecc5-78a1-8efc-f85fc9b675bd

## Diff vs main
```diff
 .../frontend/variants/codex-vasari-shelf/NOTES.md  |   5 +
 .../variants/codex-vasari-shelf/index.html         | 110 +++++++++++++++++++++
 .../frontend/variants/codex-vasari-shelf/style.css |  13 +++
 .../variants/codex-vasari-shelf/variant.mjs        |  88 +++++++++++++++++
 4 files changed, 216 insertions(+)
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md b/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md
new file mode 100644
index 0000000..41f7dc4
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/NOTES.md
@@ -0,0 +1,5 @@
+# Vasari shelf variant
+
+A warm paper catalogue, narrow document spines, filter tabs, small navigation arrows and a pulled-out source cover take the reference template's collector structure. The source names are the current RAGIFY site's example documents. The cover's emblem is an original geometric drawing; the ten-step pipeline, six retrieval modes and bilingual copy use the existing site modules and strings.
+
+The shelf is an illustrative collection, not a live view of a user's documents. No known unfinished work.
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html b/RAG/CODE/frontend/variants/codex-vasari-shelf/index.html
new file mode 100644
index 0000000..88349ec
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
+          <canvas id="hero-canvas"></canvas>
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
index 0000000..0addba9
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/style.css
@@ -0,0 +1,13 @@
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
diff --git a/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs b/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs
new file mode 100644
index 0000000..954cbf0
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-vasari-shelf/variant.mjs
@@ -0,0 +1,88 @@
+import { applyI18n, getLang, mountLangSwitch, addStrings, t } from '../../js/i18n.mjs';
+import { mountLogo } from '../../js/logo.mjs';
+import { initStory } from '../../js/story.mjs';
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
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+mountLogo(document.querySelector('[data-logo]'));
+initStory(document.getElementById('hero-canvas'));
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
```
