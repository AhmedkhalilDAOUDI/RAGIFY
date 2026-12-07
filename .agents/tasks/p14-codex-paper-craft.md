# p14 brief: codex-paper-craft

Folder you own: `RAG/CODE/frontend/variants/codex-paper-craft/` (write nothing else).

Read: `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-present-spec.md` (the contract), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p13-variants-spec.md` (page rules), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-directions.md` (all directions; yours must stay distinct from every other row).

## Your direction
One document unfolds along passage boundaries into citation-ready chunks, then folds into ordered evidence slips; split boundaries are legible. (The chunker in this app does not overlap passages in the example; do not show overlap as a feature unless you label it a general technique.)

## Scope
A new, complete landing page in this direction: header, hero, How it works (your own renderer on the shared story controller), retrieval modes, closing call to action, footer, Present mode. Follow p13-variants-spec.md for content and page rules, and p14-present-spec.md for the story and Present.

## Codex notes
Your sandbox cannot run a browser or bind a port. Do static checks: `node --check` every .mjs, `node --test RAG/CODE/frontend/tests/`, and check by reading that every step 0..10 has a visible state, reduced-motion stills, Present layout, FR strings and mobile rules. The reviewer will render it and send fixes. Commit nothing.
