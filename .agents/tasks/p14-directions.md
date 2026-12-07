# p14 directions: one motion language per build

Each family has its own motion vocabulary, and the two takes in a family use different primitives. Folder:
`RAG/CODE/frontend/variants/<folder>/`. "Primitive" is the movement that must carry the explanation.

## A. Redesign How it works + Present for the 12 existing variants

| folder | primitive | step-by-step idea |
|---|---|---|
| claude-sky-tear (reference) | tear + thread | Paper tears open to reveal what sits behind each step; a yellow thread ties evidence together. 1 three documents pinned on the sky, the scan gets an OCR tear; 2 a document rips along passage boundaries into strips (page tag on each); 3 strips float to sky heights by topic; 4 two paper ledgers (vector / keyword) receive torn stubs; 5 thread stitches entities between strips; 6 question strip is taped into the sky; 7 tears open over nearest + keyword strips; 8 the thread runs from passage 1 through entities to the clause strip that tears open last; 9 strips peel off in reranker order, three stay taped; 10 answer note with [1][2][3]; each citation's thread pulls its source tear open. |
| codex-sky-tear | collage cut-and-layer | Flat paper cut-outs slide in as layered collage strata; clouds part horizontally like curtains between steps; things are pinned with pins, not taped; no tearing, no thread. |
| claude-book-library | open covers + pull tabs | Covers swing open on a hinge (rotateY); pages slice into passage cards with page tabs; relevant cards' tabs pull up; the graph clause is a tab pulled from another book; citations reopen the book at the passage. Create the folder by porting the current main landing (`RAG/CODE/frontend/index.html` hero + shelf styles, `js/shelf.mjs`) without the workspace; the main site itself is not edited. |
| codex-book-library | catalogue card flip + re-sort | A card-catalogue grid: cards flip on rotateX to show passage backs, re-sort into rows with FLIP layout transitions; search chips filter; rankings are drawer orders. |
| claude-facet-glass | fracture + realign | The document fractures into shards along passage lines; shards drift to depths by topic; the question is a beam; relevant shards rotate to face the beam and align; the graph clause refracts in from another plane. |
| codex-facet-glass | sliding glass panes | Parallel glass panes slide sideways and stack like lens elements; each index is a pane; retrieval = panes aligning so a light path passes through; rerank = panes fogging/clearing. |
| claude-vasari-shelf | spine pull-out | A horizontal shelf of spines; steps pull a spine out (translate + turn face-on) and open it to a marked passage; search pulls several part-way; rerank pushes rejects back; answer opens the three. |
| codex-vasari-shelf | ladder + filing slots | A rolling library ladder travels along numbered slots; spines rotate 90deg to file into slots by topic; a ledger stamps entries; the ladder stops at evidence; the clause comes from a higher shelf. |
| claude-vhs-archive | cover-flow + scrubber | A 3D arc of cassettes rotates; a timeline scrubber below advances frame by frame; each step is a frame where evidence accumulates on a "recording" overlay; scrolling scrubs. |
| codex-vhs-archive | filmstrip + timecode | A horizontal filmstrip of frames with a playhead, timecode and chapter markers; frames advance and stack; evidence builds as captions burned into frames; no 3D arc. |
| claude-coastal-cards | fan + regroup on arc | The fan of cards rotates; passages are cards; clusters gather on the arc; ranking regroups the fan in score order; kept cards rise, the rest sink below the edge. |
| codex-coastal-cards | deal + stack | Cards are dealt flat onto a table into piles (documents, then topic piles), shuffled into candidate stacks, and squared into a ranked hand; no rotating arc. |

## B. Fifteen new variants (landing hero AND its own How it works + Present)
Interpretations are RAGIFY adaptations of public catalogue references; do not copy any original site.

| folder | direction |
|---|---|
| codex-paper-cupboard | An evidence cabinet opens; folders lift out, narrow to chunks, and reveal the cited sentence. |
| codex-scanner-comparison | A side-by-side evidence scanner runs hybrid + rerank and GraphRAG on the same question; only the extra passage the graph found is highlighted (passage 6 via `PATH`). Worked example only: no scores, no benchmark claims. |
| codex-sun-timeline | A step-controlled timeline separating upload/indexing from question/answering, visible milestones (no timestamps: there are no real timings), final source reveal. |
| codex-lens-grid | A clean contact sheet of passages with a moving focus lens; relevant passages sharpen while others stay readable but recede; selecting a citation locks the lens to its source. |
| codex-paper-craft | One document unfolds along passage boundaries into citation-ready chunks, then folds into ordered evidence slips; split boundaries are legible. (The chunker in this app does not overlap passages in the example; do not show overlap as a feature unless you label it a general technique.) |
| codex-box-set | Open an archival case, pull out document volumes, slide out numbered inserts that reconstruct the answer. |
| codex-infinity-zoom | Controlled steps zoom corpus -> document -> paragraph -> sentence, then back out to the answer with the citation connected. No continuous zoom under reduced motion. |
| codex-neural-pathway | Evidence nodes light along the real two-hop example (`PATH`, `data.relations`), each link labelled with why it retrieved a passage; no generic particle field. |
| codex-intelligence-layer | Stacked transparent planes for keyword and semantic rankings, merging into a reranked evidence stack; each signal labelled. |
| codex-experiments-gallery | A wall of case cards reorganises into a worked-example route; each exhibit opens the actual passage behind its citation. Visibly different from the comparison gallery page. |
| codex-ai-workflow | A swimlane of explicit indexing and retrieval stages traces one question. RAGIFY has no autonomous agents: lanes are pipeline stages, never "agents". |
| codex-forge-gate | A restrained chapter reveal for upload, retrieval, answering; each gate opens only when its stage has produced its artifact (passage, candidate evidence, cited answer). |
| codex-transform-data | A before/after typesetting lab: raw text -> normalised passages -> metadata -> candidate rankings -> cited answer. Technical and legible, not paper-themed. |
| codex-halftone-faq | A tactile printed FAQ: a question expands into the worked example; halftone ink resolves into a readable answer; a separate source flap opens the exact cited sentence. Works by keyboard and touch, not hover only. |
| codex-data-signal | An analytical signal board: keyword and semantic ranks as different signals, animated fusion and reranking changing the order, the winning citation traced to its passage. Label it a worked example; scores are not calibrated confidence. |
