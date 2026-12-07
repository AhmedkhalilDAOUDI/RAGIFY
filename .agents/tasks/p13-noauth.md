# p13-noauth: remove sign-in; the workspace opens directly

## Goal
RAGIFY becomes a single-user local application. There is no account, no sign-in, no registration and no
session token. "Open workspace" on the landing page takes the visitor straight into the workspace.

## Decisions (already made, do not revisit)
- Every API request acts as one fixed local owner. `User(id=<owner>, username="local")` where `<owner>` is
  read from `RAGIFY_OWNER_ID` (default `"local"`). All per-owner scoping in the service stays as it is; only the
  source of the owner changes.
- Remove the endpoints `/api/auth/register`, `/api/auth/login`, `/api/auth/logout`, `/api/auth/me`.
- Rate limiting stays. Key the per-request bucket by client host (`request.client.host`, fallback `"unknown"`).
- The server keeps binding to 127.0.0.1 by default (scripts/serve.sh is unchanged). Add one line to README
  "Run locally": there is no sign-in, so anyone who can reach the port can use the app and its NVIDIA key;
  keep `RAGIFY_HOST` on localhost.
- Remove now-dead code: `Credentials` schema, login limiters, `allow_registration`, `session_hours`,
  `login_rate_*` settings and their env vars, `backend/api/auth.py` user/session/password code and
  `backend/users_neo4j.py` if nothing else uses them, the user store construction in `backend/main.py`,
  and the README paragraph about `RAGIFY_ALLOW_REGISTRATION`. Grep before deleting; keep anything still used.
  Do not touch Neo4j data or write migrations.

## Frontend (RAG/CODE/frontend)
- index.html: remove the auth dialog, the nav "Sign in" button, the footer sign-in button, the account area
  (username + Sign out). Rename the hero button id `hero-signin` to `open-workspace`; keep its label key
  `hero.open`. Any other "sign in" call to action becomes "Open workspace" with the same behaviour.
- js/main.mjs: no token, no sessionStorage, no 401 handling that shows a sign-in dialog. `apiRequest` calls go
  without Authorization. "Open workspace" shows the workspace and loads documents. A "Back to home" control
  (reuse the existing landing/home navigation if present, else the brand link) returns to the landing page.
  Loading the page with `#workspace` in the URL opens the workspace immediately (other pages link to
  `/#workspace`).
- js/api.mjs: drop the token option if it becomes unused; keep error mapping. 401 messages no longer apply.
- js/i18n.mjs and js/i18n-workspace.mjs: delete keys that are no longer referenced (auth.*, nav.signin,
  nav.signout, api.expired if unused). Keep EN and FR in step.
- Keep the landing page, story, shelf hero, presentation mode, language switch, graph explorer, research mode
  and assistant working exactly as now.

## Owned files
RAG/CODE/backend/**, RAG/CODE/tests/** (Python), RAG/CODE/frontend/index.html, RAG/CODE/frontend/js/main.mjs,
RAG/CODE/frontend/js/api.mjs, RAG/CODE/frontend/js/i18n.mjs, RAG/CODE/frontend/js/i18n-workspace.mjs,
RAG/CODE/frontend/tests/**, RAG/CODE/frontend/css/style.css (only to delete dead auth/account styles), README.md.
Do not touch RAG/CODE/frontend/variants/**, js/story.mjs, js/shelf.mjs.

## Acceptance
- `RAG/CODE/scripts/test.sh` passes (update or delete tests for removed auth; add an API test that
  `/api/documents` works with no Authorization header and that `/api/auth/login` returns 404 or 405).
- `node --test RAG/CODE/frontend/tests/` passes; the i18n key test still finds every referenced key in EN and FR.
- `grep -rniE "sign ?in|signin|login|password|register|ragify-token" RAG/CODE/frontend` returns nothing except
  unrelated words (report what remains and why).
- No secrets in code or logs. Commit nothing; leave changes in the worktree.
