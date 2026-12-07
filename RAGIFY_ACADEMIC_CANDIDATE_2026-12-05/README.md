# RAGIFY academic candidate, 5 December 2026 (not yet the official package)

This is a staged copy. The official package in `RAPPORT ET PRESENTATION/` (exports, deck, supervisor PDFs) and its `source/` are unchanged: the SHA-256 of all 9 official export files and 75 source files matched before and after both QA rounds. The frozen protocol is untouched.

## Final manifest (release QA, 4 December 2026)

| File | Pages | SHA-256 | Official |
|---|---|---|---|
| `Final_Report_FR.pdf` | 58 | `1f7c5019446198a68371b23205a7b89bd3e1200d30e9cb30335e2db208a74892` | 57 p. |
| `Final_Report_FR.docx` | – | `f4b259d29f0f88bb0bfd6cefbb06d71549b590bc1f5538c67a31395780f8fe83` | |
| `Final_Report_EN.pdf` | 58 | `a5dfccb8e04937bbac7f3e71778a304a1bb05f0cebe456c07901943b3a5f5cd9` | 56 p. |
| `Final_Report_EN.docx` | – | `3aa14f17da8a85663a0eb98c7dfcb7b40ff7289fccbbda91ad1f60f32b053188` | |
| `DEFENSE_DRAFT/Defense_Deck_EN.pdf` | 9 | `be073c25c8bf7ac10e724fcb9ba756510555d5fa0b27cc4179b88bd850702c7a` | 9 p. |
| `DEFENSE_DRAFT/Defense_Deck_EN.html` (source) | – | `f2bf327e618f2b06ec5479d9398c4629ab83093528892e886382d296b0b0e3df` | |
| `DEFENSE_DRAFT/Defense_Rehearsal_EN.md` | – | `2aea9d2e9a0f63a6fcc03122ed918a4a08aaf7b2ebb70027c4176f5bcdc11c91` | |

Exports are the files listed above. Source drafts are `source/` and the deck HTML and Markdown.

## Originals versus candidate

- **Chapter 7, FR and EN.**
  - New §7.8 with Table 7.4, BM25 on the development split, offline: 200 questions, 50 null questions excluded and counted separately, 150 scored, evidence Recall@8 75.11 %, at least one evidence article 149/150, all of them 73/150.
  - It states: no generation, so no correctness or abstention figure; not held-out; nothing about the graph.
  - The chapter summary states that a technical failure is never counted as an abstention, and keeps the 358/609 historical statuses "to be revalidated".
- **C1.** The text says C1 has its own prompt and starts at 2,048 output tokens versus 1,024 for C2–C6, so it is not an isolated retrieval ablation. Checked in `generation/generate.py:17–18` and `pipeline/service.py:315–316`.
- **Protocol figure.**
  - EN Figure 7.2 now reads "C2–C6 differ only in retrieval; C1 has its own prompt and output limit (not an ablation)", with a matching caption.
  - **FR (this round):** the corrected figure is now Figure 7.1, placed right after the §7.2 paragraph that cites it (p. 33). Its caption explains that C1's prompt and output limit make it no isolated retrieval ablation. The FR figures that follow are renumbered automatically (scoring 7.2, indexing cost 7.3). The text uses label references only, and no hard-coded figure number exists.
- **Abstract and résumé:** one sentence on the BM25 check; each still fits on one page.
- **Deck and rehearsal:**
  - The label is "Executive Master Data Engineering", as on the official cover.
  - Slide 7 carries the BM25 dev figures and keeps "No production deployment is claimed". Slide 5 carries the C1 note.
  - The rehearsal notes have the corrected author name and the failure-versus-abstention line.

All edits from round 1 are in `apply_candidate_edits.py`. The round-2 FR figure insertion was two exact, once-only replacements in `source/fr/07_evaluation.md`.

## Release QA checks (this round)

- **Build.** FR rebuilt with `build_candidate.py` (cover reuse, see below): 58 pages, the same count as round 1.
- **Visual.**
  - Cover p. 1 (EHTP template, Executive Master Data Engineering, Khalil DAOUDI, supervisor, 2025–2026).
  - FR p. 33: §7.2 text, Figure 7.1 and caption, §7.3 start; legible.
  - FR p. 34: Table 7.2 and the reference to Figure 7.2.
  - Page numbers are present. In round 1: EN p. 47 and FR p. 48 (BM25 table; FR now p. 49), and deck slides 1 and 7.
- **Text extraction**, each phrase present in both the PDF and the DOCX:
  - FR and EN: 75,11 % / 75.11%, 149 sur/of 150, 73 sur/of 150, the null-exclusion row, the C1 non-ablation sentence, "technical failure never counted as an abstention", 358/609 "to be revalidated", "no answer was generated".
  - Deck PDF: 75.11%, 149 of 150, 73, 50 null excluded, the C1 note, the no-deployment line.
  - Absent from all three: "MDSE", "Ahmed Khalil", "Only the retrieval mode varies".
- **Source-to-export parity.** Each phrase above comes from the edited sources and is found in the matching exports. The deck PDF was printed from the edited HTML.

## Known remaining items (not changed)

- **Programme label in EN.** The EN acknowledgements say "Executive Master in Data Engineering", while the cover and the FR text say "Executive Master Data Engineering". Fixing it needs an EN rebuild, which was outside this round, so it is left as found.
- **Cover in the candidate PDFs.** Pages timed out (AppleEvent -1712) when exporting the cover, so `build_candidate.py` runs `source/build.py` unchanged but uses page 1 of the official PDF of the same language as the cover. The cover does not depend on any edit. The DOCX cover is filled from the template.
- **Not rebuilt:** the supervisor summary (Synthèse) and the dashboard (their source is not in this tree), and the PPTX and venues.
- No full page-by-page proofread. Nothing was published or sent.
