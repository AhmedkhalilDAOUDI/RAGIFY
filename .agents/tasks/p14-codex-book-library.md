# p14 brief: codex-book-library

Folder you own: `RAG/CODE/frontend/variants/codex-book-library/` (write nothing else).

Read: `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-present-spec.md` (the contract), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p13-variants-spec.md` (page rules), `/Users/khalildaoudi/Desktop/RAGIFY/.agents/tasks/p14-directions.md` (all directions; yours must stay distinct from every other row).

## Your direction
catalogue card flip + re-sort — A card-catalogue grid: cards flip on rotateX to show passage backs, re-sort into rows with FLIP layout transitions; search chips filter; rankings are drawer orders.

## Scope
Keep your hero. Replace the shared canvas story with your own renderer and redesign How it works and Present mode in your hero's visual language, per p14-present-spec.md. Restyle the rest of the page only where it must match.

## Codex notes
Your sandbox cannot run a browser or bind a port. Do static checks: `node --check` every .mjs, `node --test RAG/CODE/frontend/tests/`, and check by reading that every step 0..10 has a visible state, reduced-motion stills, Present layout, FR strings and mobile rules. The reviewer will render it and send fixes. Commit nothing.
