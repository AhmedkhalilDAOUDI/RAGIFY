# p14 brief: codex-neural-pathway

Folder you own: `RAG/CODE/frontend/variants/codex-neural-pathway/` (write nothing else).

Read: `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-present-spec.md` (the contract), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p13-variants-spec.md` (page rules), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-directions.md` (all directions; yours must stay distinct from every other row).

## Your direction
Evidence nodes light along the real two-hop example (`PATH`, `data.relations`), each link labelled with why it retrieved a passage; no generic particle field.

## Scope
A new, complete landing page in this direction: header, hero, How it works (your own renderer on the shared story controller), retrieval modes, closing call to action, footer, Present mode. Follow p13-variants-spec.md for content and page rules, and p14-present-spec.md for the story and Present.

## Codex notes
Your sandbox cannot run a browser or bind a port. Do static checks: `node --check` every .mjs, `node --test RAG/CODE/frontend/tests/`, and check by reading that every step 0..10 has a visible state, reduced-motion stills, Present layout, FR strings and mobile rules. The reviewer will render it and send fixes. Commit nothing.
