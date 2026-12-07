# Codex result: p8-frontend

## Codex final message
I’ll address the review findings in three parts: keep the hero visible through its scroll phases, make research rows readable, and put the library first on mobile. I’ll then format the touched CSS and JavaScript, rerun both suites, and update the handoff.

Codex session ID: 01a237be-a005-71b2-9747-1b637929bbd8
Resume in Codex: codex resume 01a237be-a005-71b2-9747-1b637929bbd8

## Diff vs main
```diff
 RAG/CODE/backend/main.py               |  11 +-
 RAG/CODE/frontend/css/style.css        |   8 +
 RAG/CODE/frontend/index.html           |  48 +++++
 RAG/CODE/frontend/js/api.mjs           |  43 +++++
 RAG/CODE/frontend/js/citations.mjs     |  24 +++
 RAG/CODE/frontend/js/hero.js           | 314 +++++++++++++++++++++++++++++++++
 RAG/CODE/frontend/js/main.mjs          | 310 ++++++++++++++++++++++++++++++++
 RAG/CODE/frontend/js/research.mjs      |  32 ++++
 RAG/CODE/frontend/js/sse.mjs           |  43 +++++
 RAG/CODE/frontend/tests/index.js       |   1 +
 RAG/CODE/frontend/tests/logic.test.mjs |  88 +++++++++
 agent-out/p8-frontend.handoff.md       |  26 +++
 12 files changed, 947 insertions(+), 1 deletion(-)
diff --git a/RAG/CODE/backend/main.py b/RAG/CODE/backend/main.py
index 6b0e46c..944596e 100644
--- a/RAG/CODE/backend/main.py
+++ b/RAG/CODE/backend/main.py
@@ -6,6 +6,9 @@ Configuration comes from the environment (see .env.example); secrets are never l
 
 from functools import partial
 import os
+from pathlib import Path
+
+from fastapi.staticfiles import StaticFiles
 
 from backend.api import create_app
 from backend.api.settings import ApiSettings
@@ -39,6 +42,12 @@ def build_service():
     return RagPipeline(store, nim, PipelineSettings(), graph=graph, extractor=extractor), users
 
 
+FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"
+
+
 def build_app():
     service, users = build_service()
-    return create_app(service, users, ApiSettings.from_env())
+    app = create_app(service, users, ApiSettings.from_env())
+    # Same origin as the API: no CORS needed. Mounted last so /api routes take precedence.
+    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
+    return app
diff --git a/RAG/CODE/frontend/css/style.css b/RAG/CODE/frontend/css/style.css
new file mode 100644
index 0000000..d6cd461
--- /dev/null
+++ b/RAG/CODE/frontend/css/style.css
@@ -0,0 +1,8 @@
+:root{font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#252923;background:#f5f4ef;font-synthesis:none}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-width:320px}button,input,select,textarea{font:inherit}button{cursor:pointer}button:disabled{cursor:wait;opacity:.55}a{color:inherit;text-decoration:none}a:hover,.text-button:hover{text-decoration:underline}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,.dropzone:focus-within{outline:3px solid #a1bb81;outline-offset:3px}[hidden]{display:none!important}.site-header{height:82px;display:flex;align-items:center;justify-content:space-between;padding:0 clamp(22px,5vw,88px);border-bottom:1px solid #deded6;background:#f5f4ef;position:relative;z-index:2}.brand{font-size:18px;font-weight:800;letter-spacing:.12em}.brand-mark{color:#7b9d66;font-size:26px;vertical-align:-2px}.nav,.account{display:flex;align-items:center;gap:36px}.nav a,.nav button,.account{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}.text-button{border:0;background:none;color:inherit;padding:7px 0}.eyebrow{font-size:11px;letter-spacing:.19em;text-transform:uppercase;font-weight:750;color:#648058;margin:0 0 22px}.hero{min-height:720px;display:grid;grid-template-columns:48% 52%;align-items:center;padding:0 clamp(22px,5vw,88px);overflow:hidden}.hero-copy{padding:80px 0;z-index:1}.hero h1,.section h2,.end-cta h2,.workspace-head h1{font-family:ui-serif,Georgia,serif;font-weight:400;letter-spacing:-.055em;line-height:.99}.hero h1{font-size:clamp(64px,7.3vw,124px);margin:0 0 36px}.hero em{font-weight:400;color:#718b65}.lede{font-size:17px;line-height:1.7;max-width:430px;color:#62685f;margin:0 0 36px}.primary,.secondary,.danger{border:1px solid #26362a;border-radius:3px;padding:15px 21px;font-size:12px;font-weight:750;letter-spacing:.07em}.primary{background:#26362a;color:white;display:inline-flex;gap:26px;justify-content:space-between;align-items:center}.primary:hover{background:#405541}.secondary{background:transparent;color:#26362a}.danger{background:#8e3e31;border-color:#8e3e31;color:white}.hero-note{font-size:11px;letter-spacing:.08em;color:#899087;margin:28px 0 0}.hero-art{height:min(72vw,680px);min-height:450px;position:relative;margin-right:-7vw}#hero-canvas{width:100%;height:100%;display:block}.art-caption{position:absolute;bottom:25px;left:12%;right:10%;display:flex;justify-content:space-between;font-size:10px;letter-spacing:.16em;color:#80877d}.section{padding:110px clamp(22px,7vw,120px);border-top:1px solid #deded6}.section h2,.end-cta h2{font-size:clamp(48px,6vw,86px);margin:0 0 70px}.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:35px}.steps article{border-top:1px solid #849a7e;padding-top:20px}.steps article>span{font-size:11px;color:#648058}.steps h3,.mode-grid h3{font-family:ui-serif,Georgia,serif;font-size:29px;font-weight:400;margin:32px 0 12px}.steps p,.mode-grid p,.research-promo>p{line-height:1.7;color:#62685f;max-width:330px}.modes{background:#eaece5}.mode-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#d0d5cc;border:1px solid #d0d5cc}.mode-grid article{padding:22px 28px 38px;background:#eaece5}.mode-grid h3{margin:16px 0 7px}.mode-grid p{margin:0}.research-promo{display:grid;grid-template-columns:2fr 1fr;gap:40px;align-items:end}.research-promo h2{margin-bottom:0}.research-promo>p{font-size:18px}.end-cta{text-align:center;background:#dfe6d8;padding:100px 20px}.end-cta h2{margin-bottom:35px}.site-footer{padding:32px clamp(22px,5vw,88px);display:flex;justify-content:space-between;color:#777d73;font-size:11px;letter-spacing:.1em;text-transform:uppercase}
+dialog{border:1px solid #d2d9ce;box-shadow:0 25px 90px #24302535;background:#f7f7f2;color:#252923;max-width:min(460px,calc(100% - 26px));width:100%;padding:35px}dialog::backdrop{background:#24302699}.auth-form{display:grid;gap:18px}.auth-form h2,.confirm h2{font:400 44px ui-serif,Georgia,serif;letter-spacing:-.04em;margin:0}.auth-form p:not(.eyebrow),.confirm p{color:#62685f;line-height:1.5;margin:0}.auth-form label{display:grid;gap:7px;font-size:12px;font-weight:700}.auth-form input{padding:12px;border:1px solid #bec7b8;background:white;border-radius:2px;width:100%}.auth-form .primary{justify-content:center}.auth-form .error,.error{color:#9a3e30!important;font-size:13px}.dialog-close{position:absolute;right:20px;top:15px;background:none;border:0;font-size:28px}.confirm{display:grid;gap:22px}.confirm>div{display:flex;gap:10px;justify-content:flex-end}
+#workspace{padding:55px clamp(16px,4vw,68px) 100px}.workspace-head{display:flex;align-items:end;justify-content:space-between;gap:35px;margin-bottom:48px}.workspace-head h1{font-size:clamp(48px,5vw,76px);margin:0}.workspace-head>p{max-width:330px;color:#697168;line-height:1.6}.workspace-grid{display:grid;grid-template-columns:minmax(260px,340px) minmax(0,1fr);gap:16px;align-items:start}.panel{background:#fffefa;border:1px solid #dcdfd6;border-radius:5px}.library{padding:23px}.chat{min-height:690px;display:flex;flex-direction:column}.chat>.panel-head{padding:23px 27px;border-bottom:1px solid #e5e6df}.panel-head{display:flex;justify-content:space-between;align-items:start;gap:15px}.panel-head .eyebrow{margin:0 0 8px}.panel-head h2{font:400 31px ui-serif,Georgia,serif;margin:0;letter-spacing:-.03em}.icon-button{background:none;border:1px solid #d5ddd1;border-radius:50%;width:32px;height:32px;font-size:19px}.research-switch{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:650;white-space:nowrap}.research-switch input{accent-color:#4e694f}.dropzone{display:grid;justify-items:center;text-align:center;gap:7px;border:1px dashed #aab9a5;background:#f5f8f1;padding:23px 12px;margin:25px 0 15px;cursor:pointer;border-radius:3px}.dropzone.drag{background:#e8f0e2;border-color:#527a50}.dropzone strong{font-size:13px}.dropzone span:not(.upload-icon){font-size:11px;color:#777e74;line-height:1.5}.upload-icon{font-size:28px;color:#5f8358}.dropzone input{position:absolute;width:1px;height:1px;opacity:0}.status{font-size:12px;color:#62685f;min-height:17px}.document-card,.upload-card{border-top:1px solid #e5e8df;padding:16px 0}.document-card h3,.upload-card strong{font-size:14px;margin:0 0 5px;overflow-wrap:anywhere}.document-card p,.upload-card p{font-size:11px;color:#71796e;line-height:1.5;margin:3px 0}.document-card button{border:0;background:none;color:#8e3e31;padding:5px 0;font-size:11px;text-decoration:underline}.upload-card progress{width:100%;height:5px;accent-color:#718b65}.upload-card.failed{color:#963e30}.upload-card.done{color:#527854}.conversation{padding:28px;flex:1;min-height:380px;max-height:700px;overflow:auto}.chat-empty{text-align:center;margin:100px auto;color:#7d857a}.chat-empty h3{font:400 32px ui-serif,Georgia,serif;color:#333a31;margin:12px 0}.chat-empty p{font-size:13px}.empty-symbol{font-size:42px;color:#9bb391}.turn{margin-bottom:42px}.user-question{font-size:18px;font-weight:650;line-height:1.45;margin:0 0 20px}.answer{font-size:15px;line-height:1.8;white-space:pre-wrap;overflow-wrap:anywhere}.answer.insufficient{border-left:3px solid #af8751;padding-left:16px;background:#faf7ef}.answer-error{color:#963e30}.citation{border:0;background:#e3eadd;color:#294b31;border-radius:3px;padding:0 4px;font-size:.85em;font-weight:700;vertical-align:baseline}.source-list{display:grid;gap:9px;margin:18px 0}.source-card{border:1px solid #dfe6da;background:#f7faf5;padding:12px;border-radius:3px;scroll-margin-top:20px}.source-card:focus,.source-card.highlight{outline:3px solid #93b77f}.source-card h4{margin:0 0 5px;font-size:13px}.source-card p{margin:4px 0;font-size:12px;line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere}.source-meta{color:#687468}.research-view{border-top:1px solid #e2e6dc;margin-top:20px;padding-top:14px}.research-view h4{font-size:13px;text-transform:uppercase;letter-spacing:.1em}.stage{border-top:1px solid #e3e6dd;padding:12px 0}.stage summary{font-size:13px;cursor:pointer;font-weight:700}.stage p,.stage li,.research-view p{font-size:12px;line-height:1.55;overflow-wrap:anywhere}.stage ol{padding-left:21px}.composer{border-top:1px solid #e2e5dd;padding:18px 26px 24px;display:grid;gap:9px}.composer>label{font-size:11px;text-transform:uppercase;font-weight:750;letter-spacing:.1em}.composer textarea{width:100%;resize:vertical;border:1px solid #cbd3c7;border-radius:3px;padding:12px;background:#fff;min-height:70px}.composer-controls{display:flex;gap:14px;align-items:end;flex-wrap:wrap}.composer-controls label{display:grid;gap:5px;font-size:11px;color:#5b655a}.composer select,.composer input{border:1px solid #cbd3c7;background:white;padding:10px;border-radius:3px;color:#26362a}.composer select{max-width:280px}.composer input{width:70px}.composer-controls .primary{margin-left:auto;padding:12px 17px}
+@media(max-width:900px){.hero{grid-template-columns:1fr;min-height:auto}.hero-copy{padding:95px 0 0}.hero-art{height:500px;min-height:0;margin:0 -25px}.workspace-grid{grid-template-columns:1fr}.library{order:2}.chat{order:1}.research-promo{grid-template-columns:1fr}.section{padding-top:75px;padding-bottom:75px}}@media(max-width:600px){.site-header{height:64px}.nav{gap:13px}.nav a{display:none}.hero h1{font-size:clamp(58px,14vw,80px)}.hero-art{height:370px}.section h2,.end-cta h2{font-size:48px}.steps,.mode-grid{grid-template-columns:1fr}.workspace-head{display:block}.workspace-head>p{font-size:13px}.chat>.panel-head{padding:19px}.conversation{padding:18px}.composer{padding:15px}.composer-controls{align-items:stretch}.composer-controls label:first-child{width:100%}.composer select{max-width:none;width:100%}.composer-controls .primary{margin-left:0}.site-footer{gap:10px;flex-wrap:wrap}.account{gap:8px}.nav:has(+ .account:not([hidden])){display:none}}
+@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
+.hero{height:250vh;min-height:0;display:block;padding:0;overflow:visible}.hero-pin{position:sticky;top:0;height:100vh;display:grid;grid-template-columns:48% 52%;align-items:center;padding:0 clamp(22px,5vw,88px);overflow:hidden}.hero-art{margin-right:0;min-width:0}
+@media(max-width:900px){.hero-pin{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr)}.hero-copy{padding:32px 0 0}.hero-art{height:100%;min-height:0;margin:0}}
+@media(max-width:600px){.hero h1{font-size:clamp(52px,13vw,72px);margin-bottom:18px}.hero-copy .eyebrow{margin-bottom:12px}.hero-copy .lede{font-size:14px;line-height:1.5;margin-bottom:18px}.hero-copy .hero-note{margin-top:12px}.hero-art{height:100%}.art-caption{bottom:12px;left:5%;right:5%}}
diff --git a/RAG/CODE/frontend/index.html b/RAG/CODE/frontend/index.html
new file mode 100644
index 0000000..3707de6
--- /dev/null
+++ b/RAG/CODE/frontend/index.html
@@ -0,0 +1,48 @@
+<!doctype html>
+<html lang="en">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <meta name="theme-color" content="#f5f4ef">
+  <meta name="description" content="RAGIFY: explore documents through grounded answers and visible sources.">
+  <title>RAGIFY — Document intelligence</title>
+  <link rel="stylesheet" href="./css/style.css">
+  <script type="module" src="./js/main.mjs"></script>
+</head>
+<body>
+  <header class="site-header">
+    <a class="brand" href="#top" aria-label="RAGIFY home"><span class="brand-mark" aria-hidden="true">✳</span> RAGIFY</a>
+    <nav aria-label="Main navigation" class="nav"><a href="#process">Process</a><a href="#modes">Modes</a><a href="#research">Research</a><button id="nav-signin" class="text-button" type="button">Sign in <span aria-hidden="true">↗</span></button></nav>
+    <div id="account" class="account" hidden><span id="username"></span><button id="signout" type="button" class="text-button">Sign out</button></div>
+  </header>
+
+  <main id="landing">
+    <section class="hero" id="top" aria-labelledby="hero-title">
+      <div class="hero-pin">
+      <div class="hero-copy"><p class="eyebrow">Documents into connected knowledge</p><h1 id="hero-title">Find the thread<br><em>in everything.</em></h1><p class="lede">Upload documents, ask a question, and follow each answer back to its source.</p><button id="hero-signin" class="primary" type="button">Enter workspace <span aria-hidden="true">↗</span></button><p class="hero-note">Grounded answers · Visible sources · Research trace</p></div>
+      <div class="hero-art" aria-label="Animated document fragments forming a connected knowledge graph" role="img"><canvas id="hero-canvas"></canvas><div class="art-caption"><span>01 / FRAGMENTS</span><span>SCROLL TO CONNECT ↓</span></div></div>
+      </div>
+    </section>
+    <section id="process" class="section process"><p class="eyebrow">01 / The workflow</p><h2>From source material<br>to a source you can inspect.</h2><div class="steps"><article><span>01</span><h3>Upload</h3><p>Bring PDF, Word, Markdown, and text documents into one library.</p></article><article><span>02</span><h3>Index</h3><p>Documents become searchable chunks and connected knowledge.</p></article><article><span>03</span><h3>Ask</h3><p>Get an answer with links to the exact source passages used.</p></article></div></section>
+    <section id="modes" class="section modes"><p class="eyebrow">02 / Choose a route</p><h2>Six ways to look closer.</h2><div class="mode-grid"><article><h3>LLM only</h3><p>A baseline answer without document retrieval.</p></article><article><h3>Dense</h3><p>Find passages close in meaning to your question.</p></article><article><h3>Sparse</h3><p>Find passages using matching terms.</p></article><article><h3>Hybrid</h3><p>Combine meaning and term rankings.</p></article><article><h3>Hybrid + rerank</h3><p>Reorder combined results for the question.</p></article><article><h3>GraphRAG</h3><p>Expand results through connected entities before reranking.</p></article></div></section>
+    <section id="research" class="section research-promo"><div><p class="eyebrow">03 / Research mode</p><h2>See the path<br>behind the answer.</h2></div><p>Inspect returned rankings, selected context, dropped passages, and stage timings. Every value comes from the server’s trace.</p></section>
+    <section class="end-cta"><p class="eyebrow">Your documents, your questions</p><h2>Start with a source.</h2><button id="footer-signin" class="primary" type="button">Enter workspace <span aria-hidden="true">↗</span></button></section>
+  </main>
+
+  <main id="workspace" hidden>
+    <div class="workspace-head"><div><p class="eyebrow">Private workspace</p><h1>Knowledge, in context.</h1></div><p>Work with your library and inspect the evidence behind an answer.</p></div>
+    <div class="workspace-grid">
+      <aside class="library panel" aria-labelledby="library-title"><div class="panel-head"><div><p class="eyebrow">01 / Sources</p><h2 id="library-title">Library</h2></div><button id="refresh-docs" class="icon-button" type="button" aria-label="Refresh documents">↻</button></div>
+        <label id="dropzone" class="dropzone" for="file-input"><span aria-hidden="true" class="upload-icon">↥</span><strong>Drop documents here</strong><span>or choose files · PDF, DOCX, MD, TXT · up to 25 MB each</span><input id="file-input" type="file" accept=".pdf,.docx,.md,.txt" multiple></label>
+        <div id="upload-list" aria-live="polite"></div><p id="library-status" class="status" role="status"></p><div id="document-list" class="document-list"></div></aside>
+      <section class="chat panel" aria-labelledby="chat-title"><div class="panel-head"><div><p class="eyebrow">02 / Explore</p><h2 id="chat-title">Ask your library</h2></div><label class="research-switch"><input id="research-toggle" type="checkbox"><span>Research mode</span></label></div>
+        <div id="conversation" class="conversation" aria-live="polite"><div class="chat-empty"><span class="empty-symbol" aria-hidden="true">✳</span><h3>Begin with a question.</h3><p>Answers and citations appear here. Your conversation stays in this tab.</p></div></div>
+        <form id="query-form" class="composer"><label for="question">Your question</label><textarea id="question" rows="2" maxlength="4000" required placeholder="What do these documents say about…"></textarea><div class="composer-controls"><label for="mode">Retrieval <select id="mode"><option value="graphrag">GraphRAG · connected knowledge</option><option value="hybrid_rerank">Hybrid + rerank · refined results</option><option value="hybrid">Hybrid · meaning + terms</option><option value="dense">Dense · semantic</option><option value="sparse">Sparse · keywords</option><option value="llm_only">LLM only · no documents</option></select></label><label for="top-k">Sources <input id="top-k" type="number" min="1" max="40" value="8" inputmode="numeric"></label><button id="send" class="primary" type="submit">Ask <span aria-hidden="true">↗</span></button></div></form></section>
+    </div>
+  </main>
+
+  <dialog id="auth-dialog" aria-labelledby="auth-title"><form id="auth-form" class="auth-form"><button id="close-auth" class="dialog-close" type="button" aria-label="Close">×</button><p class="eyebrow">Your workspace</p><h2 id="auth-title">Welcome back.</h2><p>Sign in to explore your documents.</p><label>Username<input id="auth-user" name="username" autocomplete="username" required minlength="3"></label><label>Password<input id="auth-password" name="password" type="password" autocomplete="current-password" required></label><p id="auth-error" class="error" role="alert"></p><button class="primary" type="submit">Sign in ↗</button><button id="register-switch" class="text-button" type="button">Create an account</button></form></dialog>
+  <dialog id="delete-dialog" aria-labelledby="delete-title"><div class="confirm"><h2 id="delete-title">Delete document?</h2><p id="delete-message"></p><p>This removes the document and its indexed content.</p><div><button id="cancel-delete" class="secondary" type="button">Cancel</button><button id="confirm-delete" class="danger" type="button">Delete document</button></div></div></dialog>
+  <footer class="site-footer"><span>RAGIFY</span><span>Document intelligence / EHTP</span></footer>
+</body>
+</html>
diff --git a/RAG/CODE/frontend/js/api.mjs b/RAG/CODE/frontend/js/api.mjs
new file mode 100644
index 0000000..a207072
--- /dev/null
+++ b/RAG/CODE/frontend/js/api.mjs
@@ -0,0 +1,43 @@
+export class ApiError extends Error {
+  constructor(status, message, retryAfter = null) {
+    super(message);
+    this.name = 'ApiError';
+    this.status = status;
+    this.retryAfter = retryAfter;
+  }
+}
+
+export function mapApiError(status, detail, retryAfter = null) {
+  const fallback = {
+    401: 'Your session has expired. Please sign in again.',
+    403: 'This action is not allowed.',
+    409: 'This mode is unavailable. Try Hybrid + reranking.',
+    413: 'The file exceeds the server size limit.',
+    429: 'Too many requests. Please wait and try again.',
+  };
+  const message = status >= 500 ? 'The service is temporarily unavailable.'
+    : (typeof detail === 'string' && detail.trim()) || fallback[status] || 'The request could not be completed.';
+  return new ApiError(status, message, retryAfter);
+}
+
+export async function errorFromResponse(response) {
+  const payload = await response.json().catch(() => ({}));
+  return mapApiError(response.status, payload.detail, response.headers.get('Retry-After'));
+}
+
+export async function apiRequest(path, { token, method = 'GET', body, fetchImpl = fetch, raw = false } = {}) {
+  if (!path.startsWith('/api/')) throw new TypeError('API paths must be same-origin /api/ URLs.');
+  const headers = { Accept: raw ? 'text/event-stream' : 'application/json' };
+  if (token) headers.Authorization = `Bearer ${token}`;
+  if (body !== undefined && !(body instanceof FormData)) headers['Content-Type'] = 'application/json';
+  const response = await fetchImpl(path, {
+    method,
+    headers,
+    body: body === undefined ? undefined : body instanceof FormData ? body : JSON.stringify(body),
+    cache: 'no-store',
+  });
+  if (!response.ok) {
+    throw await errorFromResponse(response);
+  }
+  return raw ? response : response.json();
+}
diff --git a/RAG/CODE/frontend/js/citations.mjs b/RAG/CODE/frontend/js/citations.mjs
new file mode 100644
index 0000000..dbc43b9
--- /dev/null
+++ b/RAG/CODE/frontend/js/citations.mjs
@@ -0,0 +1,24 @@
+const MARKER = /\[\s*\d+(?:\s*(?:,|-)\s*\d+)*\s*\]/g;
+
+export function tokenizeCitations(text) {
+  const tokens = [];
+  let position = 0;
+  for (const match of text.matchAll(MARKER)) {
+    if (match.index > position) tokens.push({ type: 'text', value: text.slice(position, match.index) });
+    const body = match[0].slice(1, -1);
+    const numbers = body.includes('-')
+      ? range(body)
+      : body.split(',').map(Number);
+    tokens.push({ type: 'citation', label: match[0], numbers: [...new Set(numbers)] });
+    position = match.index + match[0].length;
+  }
+  if (position < text.length) tokens.push({ type: 'text', value: text.slice(position) });
+  return tokens;
+}
+
+function range(body) {
+  const [first, last] = body.split('-').map(Number);
+  // The API allows at most 200 candidate chunks; avoid expanding untrusted ranges beyond that.
+  if (first > last || last - first >= 200) return [];
+  return Array.from({ length: last - first + 1 }, (_, index) => first + index);
+}
diff --git a/RAG/CODE/frontend/js/hero.js b/RAG/CODE/frontend/js/hero.js
new file mode 100644
index 0000000..ed80edc
--- /dev/null
+++ b/RAG/CODE/frontend/js/hero.js
@@ -0,0 +1,314 @@
+const COUNT = 144;
+const TAU = Math.PI * 2;
+const clamp = (value, min, max) => Math.max(min, Math.min(max, value));
+const graphPoint = (index) => {
+  const column = index % 12;
+  const row = Math.floor(index / 12);
+  return {
+    x: (column - 5.5) * .115 + Math.sin(row * 2.1) * .035,
+    y: (5.5 - row) * .105 + Math.cos(column * 1.8) * .026,
+  };
+};
+
+function compile(gl, type, source) {
+  const shader = gl.createShader(type);
+  gl.shaderSource(shader, source);
+  gl.compileShader(shader);
+  if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) {
+    const reason = gl.getShaderInfoLog(shader);
+    gl.deleteShader(shader);
+    throw new Error(reason);
+  }
+  return shader;
+}
+
+function program(gl, vertex, fragment) {
+  const result = gl.createProgram();
+  const shaders = [
+    compile(gl, gl.VERTEX_SHADER, vertex),
+    compile(gl, gl.FRAGMENT_SHADER, fragment),
+  ];
+  shaders.forEach((shader) => gl.attachShader(result, shader));
+  gl.linkProgram(result);
+  shaders.forEach((shader) => gl.deleteShader(shader));
+  if (!gl.getProgramParameter(result, gl.LINK_STATUS)) {
+    throw new Error(gl.getProgramInfoLog(result));
+  }
+  return result;
+}
+
+function sphereMesh() {
+  const points = [];
+  const rings = 8;
+  const sides = 12;
+  const vertex = (ring, side) => {
+    const latitude = Math.PI * ring / rings;
+    const longitude = TAU * side / sides;
+    return [
+      Math.sin(latitude) * Math.cos(longitude),
+      Math.cos(latitude),
+      Math.sin(latitude) * Math.sin(longitude),
+    ];
+  };
+  for (let ring = 0; ring < rings; ring++) {
+    for (let side = 0; side < sides; side++) {
+      const a = vertex(ring, side);
+      const b = vertex(ring + 1, side);
+      const c = vertex(ring, side + 1);
+      const d = vertex(ring + 1, side + 1);
+      points.push(...a, ...b, ...c, ...c, ...b, ...d);
+    }
+  }
+  return new Float32Array(points);
+}
+
+function staticFallback(canvas, nodes) {
+  const context = canvas.getContext('2d');
+  if (!context) return;
+  const width = canvas.width;
+  const height = canvas.height;
+  context.clearRect(0, 0, width, height);
+  const scale = Math.min(width, height);
+  for (const [index, node] of nodes.entries()) {
+    const spread = Math.sqrt((index + .5) / nodes.length);
+    const x = width / 2 + Math.cos(node.seed) * spread * scale * .34;
+    const y = height / 2 - Math.sin(node.seed) * spread * scale * .27;
+    const radius = node.r * scale * .43;
+    const gradient = context.createRadialGradient(x - radius * .34, y - radius * .4, radius * .06, x, y, radius);
+    gradient.addColorStop(0, node.accent ? '#fff3df' : '#ffffff');
+    gradient.addColorStop(.55, node.accent ? '#d48e5f' : '#b4b4b1');
+    gradient.addColorStop(1, node.accent ? '#8e4f30' : '#747672');
+    context.fillStyle = gradient;
+    context.beginPath();
+    context.arc(x, y, radius, 0, TAU);
+    context.fill();
+  }
+}
+
+/** Start the landing visual. Returns a cleanup function. */
+export function initHero(canvas) {
+  if (!canvas) return () => {};
+  const nodes = Array.from({ length: COUNT }, (_, index) => {
+    const angle = index * 2.399963229728653;
+    const radial = Math.sqrt((index + .5) / COUNT);
+    return {
+      x: Math.cos(angle) * radial * .8,
+      y: Math.sin(angle) * radial * .6 + .8,
+      z: Math.sin(index * 1.7) * .15,
+      vx: 0, vy: 0,
+      r: .018 + (index % 7) * .0024,
+      accent: index % 19 === 0,
+      cluster: index % 4,
+      seed: angle,
+    };
+  });
+  const media = window.matchMedia('(prefers-reduced-motion: reduce)');
+  let gl = null;
+  try { if (!media.matches) gl = canvas.getContext('webgl2', { alpha: true, antialias: true }); } catch { /* fallback */ }
+  let sphereProgram;
+  let lineProgram;
+  let sphereVao;
+  let lineVao;
+  let instanceBuffer;
+  let lineBuffer;
+  let vertexCount = 0;
+  if (gl) {
+    try {
+      sphereProgram = program(gl, `#version 300 es
+        layout(location=0) in vec3 position;
+        layout(location=1) in vec4 instance;
+        layout(location=2) in float accent;
+        uniform float aspect;
+        out vec3 normal;
+        out float tint;
+        void main() {
+          normal = position;
+          tint = accent;
+          vec3 world = position * instance.w + instance.xyz;
+          gl_Position = vec4(world.x / aspect, world.y, world.z * .15, 1.0);
+        }`, `#version 300 es
+        precision highp float;
+        in vec3 normal;
+        in float tint;
+        out vec4 color;
+        void main() {
+          vec3 n = normalize(normal);
+          vec3 light = normalize(vec3(-.55, .8, 1.0));
+          float diffuse = max(dot(n, light), 0.0);
+          float specular = pow(max(dot(reflect(-light, n), vec3(0, 0, 1)), 0.0), 24.0);
+          vec3 base = mix(vec3(.58, .59, .58), vec3(.71, .39, .23), tint);
+          color = vec4(base * (.48 + .52 * diffuse) + vec3(.31 * specular), 1.0);
+        }`);
+      lineProgram = program(gl, `#version 300 es
+        layout(location=0) in vec3 position;
+        uniform float aspect;
+        void main() { gl_Position = vec4(position.x / aspect, position.y, position.z * .15, 1.0); }`, `#version 300 es
+        precision highp float;
+        out vec4 color;
+        void main() { color = vec4(.47, .48, .46, .32); }`);
+      const mesh = sphereMesh();
+      vertexCount = mesh.length / 3;
+      sphereVao = gl.createVertexArray();
+      gl.bindVertexArray(sphereVao);
+      const meshBuffer = gl.createBuffer();
+      gl.bindBuffer(gl.ARRAY_BUFFER, meshBuffer);
+      gl.bufferData(gl.ARRAY_BUFFER, mesh, gl.STATIC_DRAW);
+      gl.enableVertexAttribArray(0);
+      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
+      instanceBuffer = gl.createBuffer();
+      gl.bindBuffer(gl.ARRAY_BUFFER, instanceBuffer);
+      gl.bufferData(gl.ARRAY_BUFFER, COUNT * 5 * 4, gl.DYNAMIC_DRAW);
+      gl.enableVertexAttribArray(1);
+      gl.vertexAttribPointer(1, 4, gl.FLOAT, false, 20, 0);
+      gl.vertexAttribDivisor(1, 1);
+      gl.enableVertexAttribArray(2);
+      gl.vertexAttribPointer(2, 1, gl.FLOAT, false, 20, 16);
+      gl.vertexAttribDivisor(2, 1);
+      lineVao = gl.createVertexArray();
+      gl.bindVertexArray(lineVao);
+      lineBuffer = gl.createBuffer();
+      gl.bindBuffer(gl.ARRAY_BUFFER, lineBuffer);
+      gl.enableVertexAttribArray(0);
+      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
+      gl.bindVertexArray(null);
+      gl.enable(gl.DEPTH_TEST);
+      gl.enable(gl.BLEND);
+      gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
+    } catch {
+      gl = null;
+    }
+  }
+
+  let visible = true;
+  let frame = 0;
+  let last = 0;
+  const cursor = { x: 0, y: 0, active: false };
+  const resize = () => {
+    const bounds = canvas.getBoundingClientRect();
+    const ratio = Math.min(window.devicePixelRatio || 1, 2);
+    canvas.width = Math.max(1, Math.round(bounds.width * ratio));
+    canvas.height = Math.max(1, Math.round(bounds.height * ratio));
+    if (gl) gl.viewport(0, 0, canvas.width, canvas.height);
+    else staticFallback(canvas, nodes);
+  };
+  const onPointer = (event) => {
+    const bounds = canvas.getBoundingClientRect();
+    const aspect = bounds.width / Math.max(bounds.height, 1);
+    cursor.x = ((event.clientX - bounds.left) / bounds.width * 2 - 1) * aspect;
+    cursor.y = 1 - (event.clientY - bounds.top) / bounds.height * 2;
+    cursor.active = true;
+  };
+  const onLeave = () => { cursor.active = false; };
+  const onVisibility = () => { if (!document.hidden && visible && gl && !frame) frame = requestAnimationFrame(render); };
+  const observer = new IntersectionObserver((entries) => {
+    visible = entries[0].isIntersecting;
+    if (visible && gl && !document.hidden && !frame) frame = requestAnimationFrame(render);
+  });
+
+  function render(time) {
+    frame = 0;
+    if (!gl || document.hidden || !visible) return;
+    const dt = Math.min((time - (last || time)) / 16.67, 2);
+    last = time;
+    const scroll = clamp(window.scrollY / (window.innerHeight * 1.7), 0, 1);
+    const clusterPhase = clamp((scroll - .18) / .42, 0, 1);
+    const graphPhase = clamp((scroll - .58) / .42, 0, 1);
+    const aspect = canvas.width / canvas.height;
+    for (let i = 0; i < COUNT; i++) {
+      const node = nodes[i];
+      const angle = node.seed;
+      const ring = Math.floor(i / 4) / (COUNT / 4);
+      const centers = [[-.54, .32], [.54, .32], [-.54, -.34], [.54, -.34]];
+      const center = centers[node.cluster];
+      const clusterX = center[0] + Math.cos(angle) * Math.sqrt(ring) * .26;
+      const clusterY = center[1] + Math.sin(angle) * Math.sqrt(ring) * .22;
+      const column = i % 12;
+      const row = Math.floor(i / 12);
+      const graphX = (column - 5.5) * .115 + Math.sin(row * 2.1) * .035;
+      const graphY = (5.5 - row) * .105 + Math.cos(column * 1.8) * .026;
+      const looseX = Math.cos(angle) * Math.sqrt((i + .5) / COUNT) * .78;
+      const looseY = Math.sin(angle) * Math.sqrt((i + .5) / COUNT) * .65;
+      const targetX = looseX * (1 - clusterPhase) + clusterX * clusterPhase * (1 - graphPhase) + graphX * graphPhase;
+      const targetY = looseY * (1 - clusterPhase) + clusterY * clusterPhase * (1 - graphPhase) + graphY * graphPhase;
+      node.vx += (targetX - node.x) * .009 * dt;
+      node.vy += ((targetY - node.y) * (.012 + clusterPhase * .013) - (1 - clusterPhase) * .0015) * dt;
+      if (cursor.active) {
+        const dx = node.x - cursor.x;
+        const dy = node.y - cursor.y;
+        const distance = dx * dx + dy * dy + .003;
+        if (distance < .14) {
+          const force = (node.accent ? -.0005 : .0016) / distance * dt;
+          node.vx += dx * force;
+          node.vy += dy * force;
+        }
+      }
+      node.vx *= .94;
+      node.vy *= .94;
+      node.x += node.vx * dt;
+      node.y += node.vy * dt;
+    }
+    for (let i = 0; i < COUNT; i++) {
+      for (let j = i + 1; j < COUNT; j++) {
+        const a = nodes[i];
+        const b = nodes[j];
+        const dx = b.x - a.x;
+        const dy = b.y - a.y;
+        const minimum = (a.r + b.r) * .72;
+        const distance2 = dx * dx + dy * dy;
+        if (distance2 > .000001 && distance2 < minimum * minimum) {
+          const separation = (minimum - Math.sqrt(distance2)) / Math.sqrt(distance2) * .15;
+          a.x -= dx * separation;
+          a.y -= dy * separation;
+          b.x += dx * separation;
+          b.y += dy * separation;
+        }
+      }
+    }
+    const instances = new Float32Array(COUNT * 5);
+    nodes.forEach((node, index) => instances.set([node.x, node.y, node.z, node.r, Number(node.accent)], index * 5));
+    gl.clearColor(0, 0, 0, 0);
+    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
+    if (graphPhase > .05) {
+      const lines = [];
+      for (let i = 0; i < COUNT; i++) {
+        const a = nodes[i];
+        for (let j = i + 1; j < COUNT; j++) {
+          const b = nodes[j];
+          const dx = a.x - b.x;
+          const dy = a.y - b.y;
+          if (dx * dx + dy * dy < .018 && lines.length < 2700) lines.push(a.x, a.y, a.z, b.x, b.y, b.z);
+        }
+      }
+      gl.useProgram(lineProgram);
+      gl.uniform1f(gl.getUniformLocation(lineProgram, 'aspect'), aspect);
+      gl.bindVertexArray(lineVao);
+      gl.bindBuffer(gl.ARRAY_BUFFER, lineBuffer);
+      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(lines), gl.DYNAMIC_DRAW);
+      gl.drawArrays(gl.LINES, 0, lines.length / 3);
+    }
+    gl.useProgram(sphereProgram);
+    gl.uniform1f(gl.getUniformLocation(sphereProgram, 'aspect'), aspect);
+    gl.bindVertexArray(sphereVao);
+    gl.bindBuffer(gl.ARRAY_BUFFER, instanceBuffer);
+    gl.bufferSubData(gl.ARRAY_BUFFER, 0, instances);
+    gl.drawArraysInstanced(gl.TRIANGLES, 0, vertexCount, COUNT);
+    frame = requestAnimationFrame(render);
+  }
+
+  resize();
+  const resizeObserver = new ResizeObserver(resize);
+  resizeObserver.observe(canvas);
+  canvas.addEventListener('pointermove', onPointer);
+  canvas.addEventListener('pointerleave', onLeave);
+  document.addEventListener('visibilitychange', onVisibility);
+  observer.observe(canvas);
+  if (gl && !media.matches) frame = requestAnimationFrame(render);
+  return () => {
+    cancelAnimationFrame(frame);
+    observer.disconnect();
+    resizeObserver.disconnect();
+    canvas.removeEventListener('pointermove', onPointer);
+    canvas.removeEventListener('pointerleave', onLeave);
+    document.removeEventListener('visibilitychange', onVisibility);
+  };
+}
diff --git a/RAG/CODE/frontend/js/main.mjs b/RAG/CODE/frontend/js/main.mjs
new file mode 100644
index 0000000..78d6505
--- /dev/null
+++ b/RAG/CODE/frontend/js/main.mjs
@@ -0,0 +1,310 @@
+import { initHero } from './hero.js';
+import { apiRequest, mapApiError } from './api.mjs';
+import { createSSEParser } from './sse.mjs';
+import { tokenizeCitations } from './citations.mjs';
+import { buildResearchView } from './research.mjs';
+
+const $ = id => document.getElementById(id);
+const node = (tag, className, content) => {
+  const element = document.createElement(tag);
+  if (className) element.className = className;
+  if (content != null) element.textContent = String(content);
+  return element;
+};
+let token = sessionStorage.getItem('ragify-token');
+let registerMode = false;
+let pendingDelete = null;
+let busy = false;
+
+initHero($('hero-canvas'));
+for (const id of ['nav-signin', 'hero-signin', 'footer-signin']) $(id).addEventListener('click', () => $('auth-dialog').showModal());
+$('close-auth').addEventListener('click', () => $('auth-dialog').close());
+$('auth-dialog').addEventListener('close', () => { $('auth-error').textContent = ''; });
+$('register-switch').addEventListener('click', () => {
+  registerMode = !registerMode;
+  $('auth-title').textContent = registerMode ? 'Create an account.' : 'Welcome back.';
+  $('auth-form').querySelector('.primary').textContent = registerMode ? 'Create account ↗' : 'Sign in ↗';
+  $('register-switch').textContent = registerMode ? 'Already have an account? Sign in' : 'Create an account';
+  $('auth-password').autocomplete = registerMode ? 'new-password' : 'current-password';
+  $('auth-error').textContent = '';
+});
+
+function showLanding() {
+  token = null;
+  sessionStorage.removeItem('ragify-token');
+  $('workspace').hidden = true;
+  $('landing').hidden = false;
+  $('account').hidden = true;
+  $('nav-signin').hidden = false;
+  window.scrollTo(0, 0);
+}
+
+async function showWorkspace(user) {
+  $('username').textContent = user.username;
+  $('landing').hidden = true;
+  $('workspace').hidden = false;
+  $('account').hidden = false;
+  $('nav-signin').hidden = true;
+  $('auth-dialog').close();
+  window.scrollTo(0, 0);
+  await loadDocuments();
+}
+
+function handleError(error, target) {
+  if (error?.status === 401 && token) {
+    showLanding();
+    $('auth-dialog').showModal();
+  }
+  if (target) target.textContent = error?.message || 'The request could not be completed.';
+}
+
+$('auth-form').addEventListener('submit', async event => {
+  event.preventDefault();
+  const username = $('auth-user').value.trim();
+  const password = $('auth-password').value;
+  const button = $('auth-form').querySelector('.primary');
+  button.disabled = true;
+  $('auth-error').textContent = '';
+  try {
+    if (registerMode) {
+      await apiRequest('/api/auth/register', { method: 'POST', body: { username, password } });
+      $('register-switch').click();
+    }
+    const result = await apiRequest('/api/auth/login', { method: 'POST', body: { username, password } });
+    token = result.access_token;
+    sessionStorage.setItem('ragify-token', token);
+    $('auth-password').value = '';
+    await showWorkspace(await apiRequest('/api/auth/me', { token }));
+  } catch (error) {
+    if (registerMode && error.status === 403) { $('register-switch').click(); $('register-switch').hidden = true; }
+    handleError(error, $('auth-error'));
+  } finally { button.disabled = false; }
+});
+
+$('signout').addEventListener('click', async () => {
+  try { await apiRequest('/api/auth/logout', { method: 'POST', token }); } catch (_) { /* Local token must still be cleared. */ }
+  showLanding();
+  $('conversation').replaceChildren(node('div', 'chat-empty', 'Ask a question to begin.'));
+});
+
+async function loadDocuments() {
+  const list = $('document-list');
+  $('library-status').textContent = 'Loading documents…';
+  list.replaceChildren();
+  try {
+    const documents = await apiRequest('/api/documents', { token });
+    $('library-status').textContent = documents.length ? `${documents.length} document${documents.length === 1 ? '' : 's'}` : 'No documents yet. Add one above.';
+    for (const document of documents) {
+      const card = node('article', 'document-card');
+      card.append(node('h3', '', document.title || document.filename || 'Untitled document'));
+      card.append(node('p', '', document.filename || ''));
+      const facts = [document.pages != null ? `${document.pages} pages` : null, document.chunks != null ? `${document.chunks} chunks` : null, document.indexed_at ? new Date(document.indexed_at).toLocaleDateString() : null].filter(Boolean);
+      card.append(node('p', '', facts.join(' · ')));
+      if (document.status) card.append(node('p', '', document.status));
+      for (const warning of document.warnings || []) card.append(node('p', 'error', warning));
+      const remove = node('button', '', 'Delete');
+      remove.type = 'button';
+      remove.addEventListener('click', () => {
+        pendingDelete = document.doc_id;
+        $('delete-message').textContent = document.title || document.filename || 'This document';
+        $('delete-dialog').showModal();
+      });
+      card.append(remove);
+      list.append(card);
+    }
+  } catch (error) { handleError(error, $('library-status')); }
+}
+$('refresh-docs').addEventListener('click', loadDocuments);
+$('cancel-delete').addEventListener('click', () => $('delete-dialog').close());
+$('confirm-delete').addEventListener('click', async () => {
+  if (!pendingDelete) return;
+  const button = $('confirm-delete');
+  button.disabled = true;
+  try {
+    await apiRequest(`/api/documents/${encodeURIComponent(pendingDelete)}`, { token, method: 'DELETE' });
+    $('delete-dialog').close();
+    pendingDelete = null;
+    await loadDocuments();
+  } catch (error) { handleError(error, $('library-status')); $('delete-dialog').close(); }
+  finally { button.disabled = false; }
+});
+
+const allowed = /\.(pdf|docx|md|txt)$/i;
+const MAX_BYTES = 25 * 1024 * 1024;
+function uploadFiles(files) { for (const file of files) uploadFile(file); }
+function uploadFile(file) {
+  const card = node('div', 'upload-card');
+  card.append(node('strong', '', file.name));
+  const state = node('p', '', 'Uploading…');
+  const progress = node('progress');
+  progress.max = 100;
+  progress.value = 0;
+  card.append(state, progress);
+  $('upload-list').prepend(card);
+  if (!allowed.test(file.name) || file.size > MAX_BYTES) {
+    card.classList.add('failed');
+    state.textContent = !allowed.test(file.name) ? 'Unsupported file type.' : 'File exceeds 25 MB.';
+    progress.remove();
+    return;
+  }
+  const request = new XMLHttpRequest();
+  request.open('POST', '/api/documents');
+  request.setRequestHeader('Authorization', `Bearer ${token}`);
+  request.upload.onprogress = event => {
+    if (event.lengthComputable) progress.value = Math.round(event.loaded / event.total * 100);
+  };
+  request.upload.onload = () => { state.textContent = 'Indexing…'; progress.value = 100; };
+  request.onload = async () => {
+    progress.remove();
+    if (request.status >= 200 && request.status < 300) {
+      try {
+        const report = JSON.parse(request.responseText);
+        card.classList.add('done');
+        state.textContent = report.duplicate ? 'Already indexed.' : `Done · ${report.pages} pages · ${report.chunks} chunks`;
+        for (const warning of report.warnings || []) card.append(node('p', 'error', warning));
+        await loadDocuments();
+      } catch (_) { state.textContent = 'Indexed; could not read the server report.'; }
+    } else {
+      let detail;
+      try { detail = JSON.parse(request.responseText).detail; } catch (_) { /* Generic message below. */ }
+      const error = mapApiError(request.status, detail, request.getResponseHeader('Retry-After'));
+      card.classList.add('failed');
+      state.textContent = error.message;
+      handleError(error);
+    }
+  };
+  request.onerror = () => { progress.remove(); card.classList.add('failed'); state.textContent = 'Upload failed. Check your connection and retry.'; };
+  const body = new FormData();
+  body.append('file', file);
+  request.send(body);
+}
+$('file-input').addEventListener('change', event => { uploadFiles(event.target.files); event.target.value = ''; });
+for (const name of ['dragenter', 'dragover']) $('dropzone').addEventListener(name, event => { event.preventDefault(); $('dropzone').classList.add('drag'); });
+for (const name of ['dragleave', 'drop']) $('dropzone').addEventListener(name, event => { event.preventDefault(); $('dropzone').classList.remove('drag'); });
+$('dropzone').addEventListener('drop', event => uploadFiles(event.dataTransfer.files));
+
+function sourceCard(source) {
+  const candidate = source.candidate || source;
+  const number = source.number;
+  const card = node('article', 'source-card');
+  card.id = `source-${number}-${Math.random().toString(36).slice(2)}`;
+  card.tabIndex = -1;
+  card.dataset.sourceNumber = String(number);
+  card.append(node('h4', '', `[${number}] ${candidate.title || 'Untitled document'}`));
+  const section = Array.isArray(candidate.section_path) ? candidate.section_path.join(' › ') : candidate.section_path;
+  card.append(node('p', 'source-meta', [candidate.page != null ? `Page ${candidate.page}` : null, section || null].filter(Boolean).join(' · ')));
+  card.append(node('p', '', candidate.text || ''));
+  return card;
+}
+function renderAnswer(container, text, sources) {
+  container.replaceChildren();
+  for (const part of tokenizeCitations(text)) {
+    if (part.type === 'text') { container.append(document.createTextNode(part.value)); continue; }
+    const targets = part.numbers.map(number => ({ number, card: sources.querySelector(`[data-source-number="${number}"]`) })).filter(item => item.card);
+    if (!targets.length) { container.append(document.createTextNode(part.label)); continue; }
+    container.append(document.createTextNode('['));
+    targets.forEach(({ number, card }, index) => {
+      if (index) container.append(document.createTextNode(', '));
+      const button = node('button', 'citation', number);
+      button.type = 'button';
+      button.setAttribute('aria-label', `Show source ${number}`);
+      button.addEventListener('click', () => { card.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth', block: 'center' }); card.focus(); card.classList.add('highlight'); setTimeout(() => card.classList.remove('highlight'), 1800); });
+      container.append(button);
+    });
+    container.append(document.createTextNode(']'));
+  }
+}
+function renderResearch(result) {
+  const data = buildResearchView(result);
+  const section = node('section', 'research-view');
+  section.append(node('h4', '', 'Pipeline trace'));
+  section.append(node('p', '', `Question: ${data.question ?? 'not returned'}`));
+  for (const stage of data.stages) {
+    const details = node('details', 'stage');
+    details.append(node('summary', '', `${stage.label} · ${stage.ran ? `${stage.rows.length} results` : 'not run'}`));
+    if (stage.ran) {
+      const list = node('ol');
+      for (const row of stage.rows) list.append(node('li', '', `${row.chunkId} · score ${row.score}${row.terms ? ` · terms ${JSON.stringify(row.terms)}` : ''}${row.explanation ? ` · path ${JSON.stringify(row.explanation)}` : ''}`));
+      details.append(list);
+    }
+    section.append(details);
+  }
+  const selected = node('details', 'stage');
+  selected.append(node('summary', '', `Selected context · ${data.selected.length} chunks`));
+  const selectedList = node('ol');
+  for (const item of data.selected) selectedList.append(node('li', '', `[${item.number}] ${item.title || item.chunk_id} · ${item.text || ''}`));
+  selected.append(selectedList);
+  section.append(selected);
+  const dropped = node('details', 'stage');
+  dropped.append(node('summary', '', `Dropped context · ${data.dropped.length} chunks`));
+  const droppedList = node('ol');
+  for (const item of data.dropped) droppedList.append(node('li', '', `${item.chunkId} · ${item.reason}`));
+  dropped.append(droppedList);
+  section.append(dropped);
+  section.append(node('p', '', `Citation coverage: ${data.coverage ?? 'not returned'} · Prompt: ${data.promptVersion ?? 'not returned'} · Model: ${data.model ?? 'not returned'}`));
+  section.append(node('p', '', `Timings (s): ${data.timings.length ? data.timings.map(item => `${item.stage} ${item.seconds}`).join(' · ') : 'not returned'}`));
+  return section;
+}
+
+async function ask(question, mode, topK, research) {
+  const conversation = $('conversation');
+  if (conversation.querySelector('.chat-empty')) conversation.replaceChildren();
+  const turn = node('article', 'turn');
+  turn.append(node('h3', 'user-question', question));
+  const answer = node('div', 'answer', 'Searching…');
+  answer.setAttribute('aria-live', 'polite');
+  answer.setAttribute('aria-atomic', 'false');
+  const sources = node('div', 'source-list');
+  turn.append(answer, sources);
+  conversation.append(turn);
+  conversation.scrollTop = conversation.scrollHeight;
+  let partial = '';
+  let completed = false;
+  const parser = createSSEParser(({ event, data }) => {
+    if (event === 'retrieved') { /* The final event supplies the selected source list. */ }
+    if (event === 'delta') { partial += data; answer.textContent = partial; conversation.scrollTop = conversation.scrollHeight; }
+    if (event === 'reset') { partial = ''; answer.textContent = 'Retrying answer…'; }
+    if (event === 'error') throw new Error(`${data.detail || 'Query could not be completed.'} Try Hybrid + rerank if this mode is unavailable.`);
+    if (event === 'final') {
+      completed = true;
+      answer.classList.toggle('insufficient', Boolean(data.insufficient_evidence));
+      sources.replaceChildren(...(data.sources || []).map(sourceCard));
+      renderAnswer(answer, data.answer || '', sources);
+      if (research) turn.append(renderResearch(data));
+    }
+  });
+  try {
+    const response = await apiRequest('/api/query/stream', { token, method: 'POST', body: { question, mode, top_k: topK, research }, raw: true });
+    const reader = response.body.getReader();
+    const decoder = new TextDecoder();
+    for (;;) {
+      const { value, done } = await reader.read();
+      if (done) break;
+      parser.push(decoder.decode(value, { stream: true }));
+    }
+    parser.push(decoder.decode());
+    parser.finish();
+    if (!completed) throw new Error('The answer stream ended before completion.');
+  } catch (error) {
+    answer.textContent = error.message || 'Query could not be completed.';
+    answer.classList.add('answer-error');
+    if (error.status === 409) answer.append(document.createTextNode(' Try Hybrid + rerank.'));
+    handleError(error);
+  }
+}
+$('query-form').addEventListener('submit', async event => {
+  event.preventDefault();
+  if (busy) return;
+  const question = $('question').value.trim();
+  const topK = Number($('top-k').value);
+  if (!question || !Number.isInteger(topK) || topK < 1 || topK > 40) { $('top-k').reportValidity(); return; }
+  busy = true;
+  $('send').disabled = true;
+  $('question').value = '';
+  await ask(question, $('mode').value, topK, $('research-toggle').checked);
+  busy = false;
+  $('send').disabled = false;
+});
+$('question').addEventListener('keydown', event => { if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); $('query-form').requestSubmit(); } });
+
+if (token) apiRequest('/api/auth/me', { token }).then(showWorkspace).catch(() => { showLanding(); $('auth-dialog').showModal(); });
diff --git a/RAG/CODE/frontend/js/research.mjs b/RAG/CODE/frontend/js/research.mjs
new file mode 100644
index 0000000..cc09d61
--- /dev/null
+++ b/RAG/CODE/frontend/js/research.mjs
@@ -0,0 +1,32 @@
+const STAGES = [
+  ['dense', 'Dense retrieval'],
+  ['sparse', 'BM25 retrieval'],
+  ['fused', 'RRF fusion'],
+  ['graph', 'Graph expansion'],
+  ['rerank', 'Reranking'],
+];
+
+export function buildResearchView(result) {
+  const trace = result?.trace ?? {};
+  return {
+    question: result?.question ?? null,
+    stages: STAGES.map(([key, label]) => ({
+      key, label,
+      ran: Array.isArray(trace[key]),
+      rows: Array.isArray(trace[key]) ? trace[key].map(([chunkId, score, detail], index) => ({
+        rank: index + 1, chunkId, score,
+        ...(key === 'sparse' ? { terms: detail ?? {} } : {}),
+        ...(key === 'graph' ? { explanation: detail ?? null } : {}),
+      })) : [],
+    })),
+    selected: Array.isArray(result?.sources) ? result.sources.map(source => ({
+      number: source.number, ...source.candidate,
+    })) : [],
+    dropped: Array.isArray(trace.context_dropped)
+      ? trace.context_dropped.map(([chunkId, reason]) => ({ chunkId, reason })) : [],
+    timings: Object.entries(result?.timings_s ?? {}).map(([stage, seconds]) => ({ stage, seconds })),
+    coverage: result?.citations?.coverage ?? null,
+    promptVersion: result?.prompt_version ?? null,
+    model: result?.model ?? null,
+  };
+}
diff --git a/RAG/CODE/frontend/js/sse.mjs b/RAG/CODE/frontend/js/sse.mjs
new file mode 100644
index 0000000..52854ab
--- /dev/null
+++ b/RAG/CODE/frontend/js/sse.mjs
@@ -0,0 +1,43 @@
+// Feed decoded text chunks from a ReadableStream; events may span any number of chunks.
+export function createSSEParser(onEvent) {
+  let buffer = '';
+  let event = 'message';
+  let data = [];
+
+  function dispatch() {
+    if (data.length) {
+      const raw = data.join('\n');
+      onEvent({ event, data: JSON.parse(raw) });
+    }
+    event = 'message';
+    data = [];
+  }
+
+  function line(value) {
+    if (!value) return dispatch();
+    if (value.startsWith(':')) return;
+    const separator = value.indexOf(':');
+    const field = separator < 0 ? value : value.slice(0, separator);
+    const raw = separator < 0 ? '' : value.slice(separator + 1);
+    const content = raw.startsWith(' ') ? raw.slice(1) : raw;
+    if (field === 'event') event = content;
+    if (field === 'data') data.push(content);
+  }
+
+  return {
+    push(chunk) {
+      buffer += chunk;
+      let end;
+      while ((end = buffer.indexOf('\n')) >= 0) {
+        const current = buffer.slice(0, end);
+        buffer = buffer.slice(end + 1);
+        line(current.endsWith('\r') ? current.slice(0, -1) : current);
+      }
+    },
+    finish() {
+      if (buffer) line(buffer.endsWith('\r') ? buffer.slice(0, -1) : buffer);
+      dispatch();
+      buffer = '';
+    },
+  };
+}
diff --git a/RAG/CODE/frontend/tests/index.js b/RAG/CODE/frontend/tests/index.js
new file mode 100644
index 0000000..3b0fa20
--- /dev/null
+++ b/RAG/CODE/frontend/tests/index.js
@@ -0,0 +1 @@
+import('./logic.test.mjs');
diff --git a/RAG/CODE/frontend/tests/logic.test.mjs b/RAG/CODE/frontend/tests/logic.test.mjs
new file mode 100644
index 0000000..c4a1d70
--- /dev/null
+++ b/RAG/CODE/frontend/tests/logic.test.mjs
@@ -0,0 +1,88 @@
+import test from 'node:test';
+import assert from 'node:assert/strict';
+import { createSSEParser } from '../js/sse.mjs';
+import { tokenizeCitations } from '../js/citations.mjs';
+import { ApiError, apiRequest, mapApiError } from '../js/api.mjs';
+import { buildResearchView } from '../js/research.mjs';
+
+test('SSE handles split lines, CRLF, multiline data, and a final unterminated event', () => {
+  const events = [];
+  const parser = createSSEParser(event => events.push(event));
+  for (const chunk of [
+    ': heartbeat\r\nev', 'ent: retrieved\r\ndata: [1,\r\n', 'data: 2]\r\n\r\n',
+    'event: delta\ndata: "partial"\n\n', 'event: reset\ndata: "token_budget"\n\n',
+    'event: final\ndata: {"answer":"done"}',
+  ]) parser.push(chunk);
+  parser.finish();
+  assert.deepEqual(events, [
+    { event: 'retrieved', data: [1, 2] },
+    { event: 'delta', data: 'partial' },
+    { event: 'reset', data: 'token_budget' },
+    { event: 'final', data: { answer: 'done' } },
+  ]);
+});
+
+test('citation tokenizer preserves text and expands the supported markers', () => {
+  assert.deepEqual(tokenizeCitations('A [1], B [1, 2], C [2-3].'), [
+    { type: 'text', value: 'A ' },
+    { type: 'citation', label: '[1]', numbers: [1] },
+    { type: 'text', value: ', B ' },
+    { type: 'citation', label: '[1, 2]', numbers: [1, 2] },
+    { type: 'text', value: ', C ' },
+    { type: 'citation', label: '[2-3]', numbers: [2, 3] },
+    { type: 'text', value: '.' },
+  ]);
+  assert.deepEqual(tokenizeCitations('plain'), [{ type: 'text', value: 'plain' }]);
+  assert.deepEqual(tokenizeCitations('[1-999999]')[0].numbers, []);
+});
+
+test('API errors map authentication, authorization, conflict, upload, rate and service responses', async () => {
+  const details = new Map([[401, 'Invalid credentials.'], [403, 'Registration disabled.'], [409, 'Graph index missing.'], [413, 'Too big.'], [429, 'Rate limit exceeded.'], [503, 'secret internal error']]);
+  for (const [status, detail] of details) {
+    await assert.rejects(apiRequest('/api/query', {
+      fetchImpl: async () => new Response(JSON.stringify({ detail }), {
+        status, headers: { 'Content-Type': 'application/json', 'Retry-After': '12' },
+      }),
+    }), error => error instanceof ApiError && error.status === status
+      && error.message === (status >= 500 ? 'The service is temporarily unavailable.' : detail)
+      && error.retryAfter === '12');
+  }
+  assert.match(mapApiError(409).message, /Hybrid/);
+});
+
+test('API client sends JSON or multipart to same-origin paths without leaking token into URL', async () => {
+  const calls = [];
+  const fetchImpl = async (...args) => {
+    calls.push(args);
+    return new Response('{"ok":true}', { headers: { 'Content-Type': 'application/json' } });
+  };
+  assert.deepEqual(await apiRequest('/api/auth/me', { token: 'abc', fetchImpl }), { ok: true });
+  assert.equal(calls[0][0], '/api/auth/me');
+  assert.equal(calls[0][1].headers.Authorization, 'Bearer abc');
+  const form = new FormData();
+  form.append('file', new Blob(['x']), 'a.txt');
+  await apiRequest('/api/documents', { method: 'POST', body: form, fetchImpl });
+  assert.equal(calls[1][1].body, form);
+  assert.equal('Content-Type' in calls[1][1].headers, false);
+  await assert.rejects(apiRequest('https://example.com/api/query'), /same-origin/);
+});
+
+test('research view uses exact trace rows and marks absent stages not run', () => {
+  const view = buildResearchView({
+    question: 'What?', trace: {
+      sparse: [['c1', 2.5, { what: 2.5 }]],
+      graph: [['c2', 0.7, { path: ['A', 'B'] }]],
+      context_dropped: [['c3', 'budget']],
+    },
+    sources: [{ number: 1, candidate: { chunk_id: 'c1', title: 'Source', text: 'Fact' } }],
+    timings_s: { bm25: 0.04, total: 0.3 }, citations: { coverage: 0.5 },
+    prompt_version: 'v1', model: 'hosted-model',
+  });
+  assert.deepEqual(view.stages.map(stage => stage.ran), [false, true, false, true, false]);
+  assert.deepEqual(view.stages[1].rows[0], { rank: 1, chunkId: 'c1', score: 2.5, terms: { what: 2.5 } });
+  assert.deepEqual(view.stages[3].rows[0].explanation, { path: ['A', 'B'] });
+  assert.deepEqual(view.selected[0], { number: 1, chunk_id: 'c1', title: 'Source', text: 'Fact' });
+  assert.deepEqual(view.dropped, [{ chunkId: 'c3', reason: 'budget' }]);
+  assert.equal(view.coverage, 0.5);
+  assert.deepEqual(buildResearchView({}).stages.map(stage => stage.ran), [false, false, false, false, false]);
+});
diff --git a/agent-out/p8-frontend.handoff.md b/agent-out/p8-frontend.handoff.md
new file mode 100644
index 0000000..9cb0555
--- /dev/null
+++ b/agent-out/p8-frontend.handoff.md
@@ -0,0 +1,26 @@
+## Handoff: p8-frontend
+
+Objective / Agent / Dependencies: Build the Phase 8 RAGIFY frontend against the existing FastAPI contract. Codex. Requires the backend to mount `RAG/CODE/frontend/` as same-origin static files; no frontend packages or build step.
+
+Files changed:
+- `RAG/CODE/frontend/index.html` — landing, workspace, auth and delete dialogs.
+- `RAG/CODE/frontend/css/style.css` — responsive visual system and reduced-motion styling.
+- `RAG/CODE/frontend/js/main.mjs` — auth, document upload/library/delete, SSE chat, citations and research UI.
+- `RAG/CODE/frontend/js/hero.js` — WebGL2 instanced-sphere hero and static canvas fallback.
+- `RAG/CODE/frontend/js/api.mjs`, `citations.mjs`, `sse.mjs`, `research.mjs` — importable pure logic.
+- `RAG/CODE/frontend/tests/index.js`, `logic.test.mjs` — Node built-in tests.
+
+How to view it: Mount `RAG/CODE/frontend/` at the FastAPI site root using static-file HTML serving, then open the server origin. All API requests use relative `/api/...` paths. Sign in with a server account; registration appears until the server returns 403, then the option is hidden. The backend mount is outside this task's file ownership.
+
+Decisions (and alternatives rejected): One HTML page switches between the public landing and signed-in workspace. The hero uses raw WebGL2 with 144 instanced spheres, CPU motion and a static 2D fallback. Source and model text is written with `textContent` and text nodes. Bearer tokens use `sessionStorage`; no frontend key or secret. Upload progress uses `XMLHttpRequest` because `fetch` does not expose upload progress. No dependencies, downloaded fonts, CDN assets or build step.
+
+Tests run:
+- `node --test RAG/CODE/frontend/tests/` -> 5 passed, 0 failed.
+- `node --check RAG/CODE/frontend/js/main.mjs` and module syntax check of `hero.js` -> passed.
+- `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p8-uv-cache RAG/CODE/scripts/test.sh -q` -> 124 passed, 12 skipped, 17 upstream deprecation warnings. The default uv cache was read-only in this sandbox, so a writable temporary copy was used.
+- `git diff --check` -> passed.
+- Static search for `NVIDIA_API_KEY`, `innerHTML`, `eval(` and inline event handlers in frontend -> no matches.
+
+Known limitations / open questions: Browser and live API checks could not run in this sandbox: binding a local HTTP server returned `PermissionError: Operation not permitted`. WebGL appearance/frame rate, actual backend mounting, and end-to-end auth/upload/chat need a browser smoke pass after integration. Registration availability is learned from a 403 when attempted because the API has no public capability endpoint. Upload/indexing is one synchronous request, so there is no separate server-side job progress endpoint.
+
+Next actions: Mount the static directory in FastAPI, then check desktop/mobile, reduced motion, WebGL fallback, and a live account/document/query flow in a browser. Review before merge.
```
