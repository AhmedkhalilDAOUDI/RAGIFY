# Codex result: p13-codex-book-library

## Codex final message
Built the book-library landing variant in [codex-book-library](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-book-library/RAG/CODE/frontend/variants/codex-book-library/index.html). It has angled document covers, a centered editorial headline, searchable sample covers, format filters, the ten-step story, six retrieval modes, EN/FR controls, Present mode, and workspace links.

**Handoff**

- **Files:** [index.html](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-book-library/RAG/CODE/frontend/variants/codex-book-library/index.html), [style.css](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-book-library/RAG/CODE/frontend/variants/codex-book-library/style.css), [variant.mjs](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-book-library/RAG/CODE/frontend/variants/codex-book-library/variant.mjs), [NOTES.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-book-library/RAG/CODE/frontend/variants/codex-book-library/NOTES.md).
- **Checks:** `node --check` passed; `node --test RAG/CODE/frontend/tests/` passed **12/12**. Static checks confirmed all story steps and captions, local assets, and the four-file scope.
- **Open issue:** I could not verify the rendered page or browser console. The sandbox denied the local server, headless Chrome exited, and browser access was unavailable.

Skipped live visual QA; responsive layout and interactions still need a browser check.

Codex session ID: 01a238bd-8f79-7410-b79c-ab4522c45079
Resume in Codex: codex resume 01a238bd-8f79-7410-b79c-ab4522c45079

## Diff vs main
```diff
 .../frontend/variants/codex-book-library/NOTES.md  |   7 ++
 .../variants/codex-book-library/index.html         | 107 +++++++++++++++++++++
 .../frontend/variants/codex-book-library/style.css |  12 +++
 .../variants/codex-book-library/variant.mjs        |  58 +++++++++++
 4 files changed, 184 insertions(+)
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
```
