## Handoff: p8-frontend

Objective / Agent / Dependencies: Build the Phase 8 RAGIFY frontend against the existing FastAPI contract. Codex. Requires the backend to mount `RAG/CODE/frontend/` as same-origin static files; no frontend packages or build step.

Files changed:
- `RAG/CODE/frontend/index.html` — landing, workspace, auth and delete dialogs.
- `RAG/CODE/frontend/css/style.css` — responsive visual system and reduced-motion styling.
- `RAG/CODE/frontend/js/main.mjs` — auth, document upload/library/delete, SSE chat, citations and research UI.
- `RAG/CODE/frontend/js/hero.js` — WebGL2 instanced-sphere hero and static canvas fallback.
- `RAG/CODE/frontend/js/api.mjs`, `citations.mjs`, `sse.mjs`, `research.mjs` — importable pure logic.
- `RAG/CODE/frontend/tests/index.js`, `logic.test.mjs` — Node built-in tests.

How to view it: Mount `RAG/CODE/frontend/` at the FastAPI site root using static-file HTML serving, then open the server origin. All API requests use relative `/api/...` paths. Sign in with a server account; registration appears until the server returns 403, then the option is hidden. The backend mount is outside this task's file ownership.

Decisions (and alternatives rejected): One HTML page switches between the public landing and signed-in workspace. The hero uses raw WebGL2 with 144 instanced spheres, CPU motion and a static 2D fallback. Source and model text is written with `textContent` and text nodes. Bearer tokens use `sessionStorage`; no frontend key or secret. Upload progress uses `XMLHttpRequest` because `fetch` does not expose upload progress. No dependencies, downloaded fonts, CDN assets or build step.

Tests run:
- `node --test RAG/CODE/frontend/tests/` -> 5 passed, 0 failed.
- `node --check RAG/CODE/frontend/js/main.mjs` and module syntax check of `hero.js` -> passed.
- `UV_OFFLINE=1 UV_CACHE_DIR=/private/tmp/ragify-p8-uv-cache RAG/CODE/scripts/test.sh -q` -> 124 passed, 12 skipped, 17 upstream deprecation warnings. The default uv cache was read-only in this sandbox, so a writable temporary copy was used.
- `git diff --check` -> passed.
- Static search for `NVIDIA_API_KEY`, `innerHTML`, `eval(` and inline event handlers in frontend -> no matches.

Known limitations / open questions: Browser and live API checks could not run in this sandbox: binding a local HTTP server returned `PermissionError: Operation not permitted`. WebGL appearance/frame rate, actual backend mounting, and end-to-end auth/upload/chat need a browser smoke pass after integration. Registration availability is learned from a 403 when attempted because the API has no public capability endpoint. Upload/indexing is one synchronous request, so there is no separate server-side job progress endpoint.

Next actions: Mount the static directory in FastAPI, then check desktop/mobile, reduced motion, WebGL fallback, and a live account/document/query flow in a browser. Review before merge.
