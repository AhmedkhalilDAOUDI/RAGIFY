# Codex result: p13-codex-facet-glass

## Codex final message
Built the **facet-glass** landing-page variant with a dark faceted hero, the existing ten-step scroll story on a light canvas, six retrieval modes, EN/FR controls, Present mode, and workspace links.

**Handoff:** Changed [index.html](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-facet-glass/RAG/CODE/frontend/variants/codex-facet-glass/index.html), [style.css](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-facet-glass/RAG/CODE/frontend/variants/codex-facet-glass/style.css), [variant.mjs](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-facet-glass/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs), and [NOTES.md](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-codex-facet-glass/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md). `node --test RAG/CODE/frontend/tests/` passed **12/12**; module syntax and static story-markup checks passed.

Skipped: visual browser verification. The sandbox denied the local server, and headless Chrome produced no screenshot, so rendered layout and console behavior remain unverified.

Codex session ID: 01a238bd-b89f-7e41-a2de-a433524d325f
Resume in Codex: codex resume 01a238bd-b89f-7e41-a2de-a433524d325f

## Diff vs main
```diff
 .../frontend/variants/codex-facet-glass/NOTES.md   |   6 ++
 .../frontend/variants/codex-facet-glass/index.html | 106 +++++++++++++++++++++
 .../frontend/variants/codex-facet-glass/style.css  |  14 +++
 .../variants/codex-facet-glass/variant.mjs         |  36 +++++++
 4 files changed, 162 insertions(+)
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md b/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md
new file mode 100644
index 0000000..bf2aabe
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/NOTES.md
@@ -0,0 +1,6 @@
+# Facet glass variant
+
+- Took the reference's near-black field, angular glass planes, hairline highlights, single glint, restrained navigation, and large left-aligned editorial headline.
+- Adapted the shards as linked document passages. The ten-step worked example sits on a separate light surface so its existing canvas remains legible. Retrieval modes use a numbered evidence ledger rather than decorative feature cards.
+- The page is static and self-contained; workspace links open the existing application at `/#workspace`.
+- Browser visual QA remains unverified in this sandbox: local HTTP binding was denied and headless Chrome did not produce a screenshot. Static markup, module syntax and the frontend suite passed.
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/index.html b/RAG/CODE/frontend/variants/codex-facet-glass/index.html
new file mode 100644
index 0000000..db08b88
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
+          <canvas id="hero-canvas"></canvas>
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
index 0000000..c5ca500
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/style.css
@@ -0,0 +1,14 @@
+:root{--night:#080b12;--night-2:#0d1420;--line:#354456;--mist:#aebbc9;--white:#f7f9fb;--paper:#f5f7fb;--ink:#111a36;--slate:#4b5870;--rule:#d8dfea;--surface:#fff;--blue:#2f5bea;--faint:#71809a;--ease-out:cubic-bezier(.2,.8,.2,1)}
+*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--night);color:var(--white);font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,a{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #9ddcff;outline-offset:4px}svg{display:block}h1,h2,p{margin-top:0}.section-inner{width:min(1360px,calc(100% - 96px));margin-inline:auto}.eyebrow{font-size:11px;line-height:1.5;font-weight:700;letter-spacing:.22em;color:#a8cce1;text-transform:uppercase}
+.site-header{position:absolute;z-index:10;top:0;left:0;right:0;border-bottom:1px solid rgba(215,235,255,.14)}.site-header .bar{width:min(1500px,calc(100% - 96px));height:84px;margin:auto;display:flex;align-items:center;gap:50px}.brand{display:inline-flex;align-items:center;gap:10px;font-size:17px;letter-spacing:.17em;font-weight:750;white-space:nowrap}.brand-mark{width:29px;height:29px;overflow:visible}.brand-mark path{fill:none;stroke:#c8e5f5;stroke-width:1.2}.brand-mark circle{fill:#d8eff9}.nav{display:flex;align-items:center;gap:36px;margin-left:auto}.nav>a,.nav-workspace{font-size:13px;font-weight:600;color:#d7e0e9;white-space:nowrap}.nav a:hover,.nav-workspace:hover{color:#fff}.nav-workspace{border:1px solid rgba(216,238,255,.5);padding:11px 16px}.lang-switch{display:inline-flex;border:1px solid rgba(216,238,255,.24);padding:3px;gap:2px}.lang-switch button{background:transparent;color:#b3c3d0;border:0;padding:4px 7px;font-size:11px;font-weight:700}.lang-switch button[aria-pressed=true]{background:#daeaf2;color:#0b1420}
+.opening{position:relative;min-height:760px;height:100svh;max-height:1180px;display:flex;align-items:center;isolation:isolate;overflow:hidden;background:radial-gradient(circle at 71% 43%,#172639 0,#0c111d 38%,#080b12 73%)}.facets{position:absolute;inset:0;z-index:-1;opacity:.88;overflow:hidden;mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.12) 30%,#000 54%)}.facets svg{width:100%;height:100%;min-width:850px}.shard-lines path{stroke:#7d9cba;stroke-opacity:.42;stroke-width:1.3}.hairline{stroke:#c4eaff;stroke-opacity:.4;stroke-width:1.5}.opening:after{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(90deg,#080b12 0%,rgba(8,11,18,.92) 28%,transparent 75%);pointer-events:none}.opening-copy{width:min(1500px,calc(100% - 96px));margin:80px auto 0}.opening-copy>.eyebrow{margin-bottom:36px}.opening h1{max-width:790px;font-size:clamp(54px,6.1vw,104px);line-height:1.02;letter-spacing:-.065em;font-weight:650;text-wrap:balance;margin-bottom:30px}.lede{max-width:510px;font-size:clamp(16px,1.3vw,19px);line-height:1.65;color:#bfccd8}.hero-actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:36px}.button{min-height:47px;padding:13px 22px;display:inline-flex;align-items:center;justify-content:center;text-align:center;font-size:13px;font-weight:700;letter-spacing:.01em;transition:background .25s,color .25s,border-color .25s}.button-primary{background:#f4f8fa;color:#0a111a;border:1px solid #f4f8fa}.button-primary:hover{background:#bfe9f5;border-color:#bfe9f5}.button-outline{border:1px solid rgba(220,238,248,.65);color:#f5f8fb;background:rgba(10,20,32,.24)}.button-outline:hover{background:rgba(220,238,248,.14)}.present-link{padding:12px;color:#c4d5e1;background:none;border:0;font-size:13px;font-weight:650}.present-link:hover{text-decoration:underline;color:#fff}.opening-bottom{position:absolute;left:48px;right:48px;bottom:35px;display:flex;align-items:center;gap:16px;color:#9eb2c3;font-size:10px;letter-spacing:.2em;font-weight:700}.opening-bottom .fine-rule{width:40px;height:1px;background:#8ba9bc}.opening-bottom span:last-child{margin-left:auto}
+.story-intro{background:var(--paper);color:var(--ink);padding:110px 0 38px}.story-intro .section-inner{max-width:1360px}.story-intro .eyebrow{color:#34567b}.story-intro h2{font-size:clamp(38px,4vw,66px);line-height:1.08;letter-spacing:-.055em;max-width:750px;margin:16px 0}.story-intro p:last-child{color:var(--slate);font-size:18px;line-height:1.5;max-width:600px}
+/* Existing ten-step story: light canvas and the same sticky scroll contract. */
+.hero{height:1000vh;position:relative;background:var(--paper);color:var(--ink)}.hero-pin{position:sticky;top:0;height:100vh;width:min(1480px,calc(100% - 80px));margin:0 auto;display:grid;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);gap:36px;align-items:center;overflow:hidden}.story{grid-area:1/1;display:flex;flex-direction:column;gap:36px;align-self:center}.steps{display:flex;flex-wrap:wrap;gap:14px 22px}.phase p{margin-bottom:8px;font-size:13px;font-weight:650;color:var(--slate)}.phase>div{display:flex;gap:6px}.steps button{width:34px;height:34px;padding:0;border:1.5px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--faint);font-size:13px;font-weight:700;font-variant-numeric:tabular-nums;transition:background-color .3s,border-color .3s,color .3s,transform .3s}.steps button:hover{border-color:var(--blue);color:var(--blue)}.steps button.done{border-color:var(--blue);background:var(--blue);color:#fff}.steps button[aria-current=step]{border-color:var(--ink);background:var(--ink);color:#fff;transform:scale(1.14)}.captions{display:grid}.captions article{grid-area:1/1;opacity:0;transform:translateY(10px);visibility:hidden;transition:opacity .35s,transform .45s,visibility 0s linear .35s}.captions article.active{opacity:1;transform:none;visibility:visible;transition:opacity .45s .08s,transform .55s .08s,visibility 0s}.captions h2{display:flex;align-items:baseline;gap:14px;font-size:clamp(32px,3.2vw,48px);font-weight:750;letter-spacing:-.03em}.caption-n{font-size:.5em;font-weight:700;letter-spacing:0;color:var(--blue);font-variant-numeric:tabular-nums}.captions p{margin-top:16px;max-width:34ch;font-size:clamp(17px,1.35vw,21px);line-height:1.55;color:var(--slate)}.hero-art{position:relative;height:min(860px,calc(100vh - 80px));min-width:0;background:#f5f7fb;border:1px solid #e1e7f0;box-shadow:0 25px 80px rgba(17,26,54,.09)}#hero-canvas{display:block;width:100%;height:100%}.story-tip{position:absolute;z-index:2;max-width:300px;padding:9px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--surface);box-shadow:0 8px 24px rgba(17,26,54,.12);font-size:13.5px;line-height:1.45;color:var(--ink);pointer-events:none}.scroll-hint{position:absolute;left:0;right:0;bottom:4px;text-align:center;font-size:13px;color:var(--faint);transition:opacity .4s}.hero-pin:not([data-stage="0"]) .scroll-hint{opacity:0}
+.present-bar{display:none}body.presenting{overflow:hidden}body.presenting .site-header,body.presenting .scroll-hint{display:none}body.presenting .hero-pin{position:fixed;inset:0;z-index:50;width:100vw;height:100vh;padding:4vh 3vw;gap:3vw;grid-template-columns:minmax(340px,26fr) 74fr;background:var(--paper)}body.presenting .hero-art{height:calc(100vh - 8vh)}body.presenting .captions h2{font-size:clamp(36px,3.6vw,64px)}body.presenting .captions p{font-size:clamp(20px,1.7vw,30px);max-width:30ch}body.presenting .steps button{width:40px;height:40px;font-size:15px}body.presenting .present-bar{position:absolute;left:3vw;bottom:4vh;display:flex;align-items:center;gap:8px;color:var(--slate);font-size:14px}.present-bar button{display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid var(--rule);border-radius:50%;background:var(--surface);color:var(--ink)}.present-bar button:hover{border-color:var(--ink)}.present-bar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.present-bar span{margin-left:8px;font-variant-numeric:tabular-nums}
+.modes-section{background:#0b111b;padding:130px 0 150px;border-top:1px solid #182434}.modes-layout{display:grid;grid-template-columns:minmax(260px,1fr) minmax(0,1.35fr);gap:clamp(60px,9vw,160px)}.modes-heading{position:sticky;top:60px;align-self:start}.modes-heading h2{font-size:clamp(45px,4.7vw,78px);line-height:1.05;letter-spacing:-.06em;margin:20px 0 24px}.modes-heading>p:last-child{max-width:490px;color:#b7c7d4;font-size:17px;line-height:1.65}.mode-list{margin:0;border-top:1px solid #405366}.mode-list>div{padding:28px 0 30px;border-bottom:1px solid #354456}.mode-list dt{display:flex;align-items:baseline;gap:28px;font-size:clamp(22px,2.1vw,32px);font-weight:580;letter-spacing:-.025em}.mode-number{font-size:11px;letter-spacing:.1em;color:#9bbdd1;font-weight:700}.mode-list dd{margin:10px 0 0 53px;color:#b5c5d3;font-size:15px;line-height:1.55;max-width:48ch}
+.closing{position:relative;overflow:hidden;background:linear-gradient(130deg,#142333,#0b111b 68%);padding:145px 0 160px;border-top:1px solid #354456}.closing .section-inner{position:relative;z-index:1}.closing h2{font-size:clamp(50px,6vw,92px);letter-spacing:-.06em;line-height:1.05;max-width:850px;margin:18px 0}.closing p:not(.eyebrow){font-size:18px;color:#b8cbd8;line-height:1.5;margin-bottom:34px}.closing-crystal{position:absolute;right:-10%;top:-45%;width:65%;aspect-ratio:1;transform:rotate(21deg);border:1px solid #8fb3c566;background:linear-gradient(120deg,transparent 22%,#99bdd211 50%,transparent 80%);clip-path:polygon(10% 0,80% 8%,100% 70%,38% 100%,0 55%);box-shadow:inset 80px 30px 100px #a9d8e615}.site-footer{background:#080b12;border-top:1px solid #2a3949;padding:45px 0 55px}.site-footer .section-inner{display:flex;justify-content:space-between;align-items:end;gap:24px}.site-footer p,.site-footer .section-inner>span{font-size:12px;line-height:1.5;color:#9baebd}.site-footer p{margin:18px 0 0}
+@media(max-width:900px){.site-header .bar{width:calc(100% - 48px);gap:20px}.nav{gap:16px}.nav-workspace{display:none}.opening-copy{width:calc(100% - 48px)}.opening-bottom{left:24px;right:24px}.section-inner{width:calc(100% - 48px)}.opening h1{max-width:700px}.hero-pin{width:calc(100% - 36px);grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:8px;align-items:start}.hero-art{height:100%}.story{gap:14px;padding-top:14px}.steps{gap:8px 14px}.phase p{margin-bottom:4px;font-size:11.5px}.phase>div{gap:4px}.steps button{width:26px;height:26px;font-size:11px}.captions h2{font-size:24px}.captions p{margin-top:6px;max-width:none;font-size:15.5px}.modes-layout{grid-template-columns:1fr;gap:44px}.modes-heading{position:static}}
+@media(max-width:600px){.site-header .bar{height:68px}.brand{font-size:14px}.brand-mark{width:24px;height:24px}.nav>a{display:none}.nav{margin-left:auto}.opening{min-height:710px;max-height:none}.opening-copy{margin-top:75px}.opening-copy>.eyebrow{font-size:9px;letter-spacing:.16em;margin-bottom:26px}.opening h1{font-size:clamp(46px,12vw,65px);line-height:1.02;max-width:560px}.lede{font-size:15px;line-height:1.6;max-width:38ch}.hero-actions{gap:8px}.button{padding:11px 14px;font-size:12px}.present-link{padding-left:4px}.facets{opacity:.55;mask-image:linear-gradient(90deg,transparent,#000 60%)}.story-intro{padding:75px 0 25px}.story-intro h2{font-size:40px}.hero-pin{grid-template-rows:auto minmax(0,1fr)}.steps{display:grid;gap:5px}.phase p{font-size:10px}.phase>div{gap:4px}.steps button{width:25px;height:25px}.captions p{font-size:14px;line-height:1.4}.hero-art{min-height:0}.modes-section{padding:85px 0 100px}.modes-heading h2{font-size:47px}.mode-list dt{gap:16px;font-size:23px}.mode-list dd{margin-left:35px;font-size:14px}.closing{padding:100px 0 110px}.closing h2{font-size:55px}.site-footer .section-inner{display:block}.site-footer .section-inner>span{display:block;margin-top:35px}body.presenting .hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);padding:2vh 4vw;gap:5px}body.presenting .story{padding-top:0}body.presenting .hero-art{height:100%;min-height:0}body.presenting .captions h2{font-size:24px}body.presenting .captions p{font-size:14px}body.presenting .steps button{width:27px;height:27px;font-size:11px}body.presenting .present-bar{left:auto;right:4vw;bottom:1vh;z-index:2}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}.hero{height:auto}.hero-pin.reduced{position:static;height:auto;min-height:760px;grid-template-columns:minmax(300px,3fr) minmax(0,7fr);grid-template-rows:auto auto;padding:48px 0}.hero-pin.reduced .story{grid-area:auto;grid-column:1;opacity:1;transform:none;pointer-events:auto}.hero-pin.reduced .hero-art{grid-column:2;grid-row:1/span 2}.scroll-hint{display:none}}
+@media(prefers-reduced-motion:reduce) and (max-width:900px){.hero-pin.reduced{grid-template-columns:1fr;grid-template-rows:auto 420px;min-height:0}.hero-pin.reduced .hero-art{grid-column:1;grid-row:auto;height:420px}}
diff --git a/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs b/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs
new file mode 100644
index 0000000..41d13fc
--- /dev/null
+++ b/RAG/CODE/frontend/variants/codex-facet-glass/variant.mjs
@@ -0,0 +1,36 @@
+import { initStory } from '../../js/story.mjs';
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
+  },
+});
+
+document.documentElement.lang = getLang();
+applyI18n();
+mountLangSwitch(document.querySelector('[data-lang-switch]'));
+document.querySelectorAll('[data-logo]').forEach(mountLogo);
+initStory(document.getElementById('hero-canvas'));
+
+const meta = document.querySelector('meta[name="description"]');
+if (meta) meta.content = t('meta.description');
+document.addEventListener('langchange', () => { if (meta) meta.content = t('meta.description'); });
```
