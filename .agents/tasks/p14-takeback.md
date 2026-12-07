# p14 take-back: rework one variant's How it works + Present scene

Codex hit its usage limit before reworking this variant. The landing hero is fine; the story scene is still a
text table. Rework only the story scene (renderer in `variant.mjs`, its CSS in `style.css`, and story markup in
`index.html` only if needed) so that it meets the spec and the round-1 review.

Read first:
- `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-present-spec.md` (contract; "Done means")
- `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-feedback-round1.md` (common section + this build's entry)
- `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-directions.md` (this build's direction)
- `RAG/CODE/frontend/js/story.mjs` (data + controller: `initStory(el, { render, resize })`)
- A finished example of the approach: `RAG/CODE/frontend/variants/claude-sky-tear/variant.mjs` (persistent DOM
  objects, transforms keyed on `stage`, eased by `local`; reduced motion shows finished states).

Working copy: `/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p13-claude` (branch agent/claude/p13-claude).
Write ONLY inside `RAG/CODE/frontend/variants/<folder>/`. Do not commit, do not touch git, do not edit other folders.

Rules:
- Each step is a picture first, in the hero's visual language and palette; one persistent set of 12 passage
  objects moves between steps (split out of documents, group by topic, index, light on search, graph clause arrives,
  rerank reorders and drops, three kept attach to citations). At most ~12 labels per step. Text >= 12px desktop,
  >= 11px mobile; nothing overlapping.
- Real data only from `example(lang)`, `GRAPH`, `PATH`, `RERANK` (label RERANK as the example's reranker scores).
  No invented numbers or claims. EN/FR via data and `addStrings`.
- Keep the controller markup (`.hero` > `.hero-pin` > `.story` with steps/captions, `.present-bar`, `.hero-art` >
  `#story-stage`), all inside `.hero-pin`. Present full-screen in the variant's look. Reduced motion: no movement,
  each step's finished state, no infinite animations. Visible :focus-visible on every focusable element.
- No external requests, fonts or libraries. Never write the words Claude, Anthropic or Codex in any file.

Verify in a real browser before you finish (the server on 127.0.0.1:8768 serves this worktree live):
  cd /private/tmp/claude-501/-Users-khalildaoudi--claude-spares-spare-FRD9iO/2c41b637-dc79-4b43-b2ad-e81235f4c5b8/scratchpad
  node accept.mjs <folder> d ; node accept.mjs <folder> m
Each prints a JSON verdict (`ok`, `problems`) and writes `acc/<folder>-<d|m>-sheet.png` (hero, steps 0-10,
Present, FR, reduced-motion frames). Read the sheets with the Read tool and fix what you see (overlap, empty boxes,
tiny text, motion not visible) until both runs are ok and the sheets look right. Also run
`node --test RAG/CODE/frontend/tests/` from the worktree root. Update the folder's NOTES.md (motion language, one
line per step, what you did not verify). Report: files changed, accept results, and anything unresolved.
