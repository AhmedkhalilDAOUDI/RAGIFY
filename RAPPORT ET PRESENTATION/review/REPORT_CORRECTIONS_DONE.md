# Report correction handoff — 2026-12-04

## Scope and status

- [x] Preserved the earlier French and English source edits and the pre-correction backup in `review/backup_avant_corrections_20261204/`.
- [x] Completed the remaining French consistency edits in chapters 1, 3, 4 and 5. C1 uses its own no-source generation prompt; C2–C6 share `grounded-v1`. Shared parameters are described only where they apply.
- [x] Kept citation behavior precise: the prompt requests citations for factual sentences; the system validates cited source numbers and measures coverage. It does not guarantee a citation on every sentence.
- [x] Kept the published system snapshot `d07fe38` distinct from the evaluation pipeline after corrections `c6fc447` and `d7cad07`. The historical index status remains identified as predating those corrections.
- [x] Kept comparative results explicitly unavailable. The end-to-end examples and measured indexing costs are not presented as evidence that one condition outperforms another.
- [x] Added the corrected scoring-flow diagram as Figure 7.1, captioned as an illustration of corrected code logic without data, and the indexing-duration chart as Figure 7.2, captioned as measured data from one run (`index_log.jsonl`, `8f6366a`). The other proposed diagrams were not needed for the French revision.
- [x] Preserved the cover placeholders for the defense date, host organization and professional supervisor.

## Exports and checks

- [x] Rebuilt `Final_Report_FR.docx` from `source/fr/` with the existing `source/build.py` document builder: 300 items.
- [x] Regenerated `Final_Report_FR.pdf` from the revised document using Pages/Preview after the scripted Chrome/Pages PDF route failed in this environment.
- [x] `pdfinfo`: 58 pages, A4, 1,631,570 bytes. `pdftotext` confirms the revised C1 wording, no comparative results, the version distinction, cover date placeholder and both new figure captions. `pdfimages -list` confirms seven body images plus the cover image.
- [x] `unzip -t Final_Report_FR.docx`: no compressed-data errors. Document XML contains the revised wording, version identifiers and both Figure 7 captions; eight images are embedded. The cover date placeholder is present in document XML.
- [x] Visually inspected the PDF cover and the pages containing Figures 7.1 and 7.2; the charts and captions are legible.

## Remaining decisions and limits

- [ ] Before any comparative evaluation, decide how technical generation failures affect abstention denominators and implement the protocol's selection of the best retrieval condition for comparison with C1. The report names both current code/protocol differences; no benchmark was run here.
- [ ] English exports were not rebuilt. The English source still says, for example, that the number of sources is the same in *all* conditions and that everything else is fixed across conditions, despite C1 having no sources and its own prompt. Its substantive alignment needs a separate pass.
- [ ] The existing cover placeholders require Khalil's confirmed details before final submission.

No application code, tests, benchmarks, commits, pushes, school contact or publication were performed for this revision.
