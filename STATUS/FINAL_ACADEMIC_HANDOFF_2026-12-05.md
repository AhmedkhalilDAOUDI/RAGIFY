# RAGIFY: final academic handoff, 5 December 2026

Written 4 December 2026, evening UTC, from files on this Mac only. No hosted network, database, provider or paid call; no Git action.

**Bottom line.** The academic package (reports, supervisor summary, dashboard, deck) is ready for final spot-check. The decision to omit unconfirmed cover fields is already resolved. The comparative benchmark (C1–C6 on the test split) has **not** been run. No result shows that GraphRAG beats any other condition.

## DONE (checked on disk)

- **Reports.**
  - Final report FR (57 p.) and EN (56 p.), PDF and DOCX, rebuilt on 4 Dec at 20:12. The source of chapter 7 was last edited at 20:11, so the exports postdate it.
  - Chapter 7 calls the graph figures the latest historical log statuses before the fixes (358 done, 251 failed of 609), "to be revalidated". The FR export no longer says "graphe complet", and the unsupported causal claim about provider load is gone from both.
- **Supervisor package.** The FR summary (2 p.) now reads « seront fixés », and the dashboard (1 p.) is unchanged.
- **Deck.** The deck (`DEFENSE_DRAFT/Defense_Deck_EN.pdf`, rebuilt 20:10) now:
  - names the author as Khalil Daoudi;
  - cites §§1.2 and 1.4;
  - cites the published revision d07fe38.
- **Earlier audits reused.** Codex's and the checklist's corrections (`RAPPORT ET PRESENTATION/review/REPORT_CORRECTIONS_DONE.md`, `STATUS/CHECKLIST_ENVOI_ENCADRANT_2026-12-04.md`) are the basis for the items above. I did not run a new full review.
- **Standalone BM25 development benchmark** (`EXPERIMENTS/Offline_BM25_Development_20261204/`). It is real, run offline and reproducible, on the frozen dev split only:
  - 150 answerable questions scored; 50 null questions excluded and counted separately; 7,485 chunks.
  - Evidence Recall@8 75.11 %. At least one evidence article in the 8 chunks: 149/150. All evidence articles: 73/150.
  - All 109 missed evidence articles are ranking misses, none unindexed (`miss_analysis/`).
- **Metric proposal** (`paired_metric_qa/`). An unapproved addendum for AnyHit@8 and AllEvidence@8, with 9 tests on synthetic data only. The frozen protocol is unchanged.
- **Pilot safeguards** (`EXPERIMENTS/Offline_Readiness_20261204/operator_proof/`): gate first, a shared attempt ledger, and fail-closed restart. Synthetic tests only; there is no live executor.
- **Offline software tests:** 153 Python passed, 13 skipped; 12 of 12 frontend tests.

## OPEN

| # | Item | Blocks |
|---|---|---|
| 1 | Cover: unconfirmed fields were removed with Khalil’s approval | Resolved; not a blocker |
| 2 | Test counts: the reports cite 145/14/17 for d07fe38, and the summary/dashboard cite 153/13/12 for the local tree. Check that the summary says which version it means | 1-line check |
| 3 | `STATUS/STATUT_ENCADRANT_2026-12-04.*` shows an outdated 151: **do not send it** | nothing |
| 4 | Deck title "MDSE FINAL PROJECT" versus the official programme name | Khalil's choice |
| 5 | The local evaluation-readiness code is uncommitted and unreviewed | not needed for hand-in |
| 6 | Live comparative benchmark: a graph retry, verified 609/609 coverage, then dev, then test | needs a verified endpoint, an executor and a spend approval; timing cannot be confirmed |

## Last edits, in order

1. Keep the approved covers unchanged. Confirm the deck title and attachment preferences only if needed.
2. Update the deck title only if requested, and check that the summary distinguishes local tests from the published snapshot.
3. If a file changes, rebuild the relevant exports once: `cd "RAPPORT ET PRESENTATION/source" && uv run --no-project --with python-docx --with pypdf python build.py fr en`.
4. Spot-check the cover, Table 7.3 and §7.10 in both PDFs, and page 2 of the summary.
5. Send only: Final_Report_FR.pdf (plus EN if requested), the Synthèse, the Tableau and, if requested, the deck. Not the STATUT_ENCADRANT note.

## Minimal owner input (Khalil)

No cover input is needed. Optional preferences: title of the deck and which attachments/languages the supervisor should receive.

## 2-minute defense wording

> RAGIFY is a document question-answering system designed to ground answers in uploaded sources and check its citations. I built six conditions to answer one question: does a knowledge graph help retrieval on multi-hop questions, compared with the strongest pipeline without a graph?
>
> The system, the evaluation protocol and the test harness are complete. The protocol was frozen before any results: a fixed dev/test split, paired tests and Holm correction.
>
> What I have not done is the comparative run. Graph extraction failed for part of the corpus under the earlier status rules, so the 358 "done" statuses must be revalidated and 251 documents retried before a fair comparison is possible. I therefore claim no gain for GraphRAG.
>
> What I did measure, offline and with no paid calls, is a BM25 baseline on the development split. It retrieves at least one evidence article for 149 of 150 questions, but all the evidence for only 73. That gap is exactly what multi-hop retrieval, and the graph, are meant to close. In simulation, the offline retry prototype rejected a mismatched database identity and enforced the request cap. There is no live executor yet.
>
> Next steps: a verified retry, full graph coverage, then the frozen evaluation.

## Readiness, in one line each

- **Academic handoff:** ready for final spot-check, with approved cover omissions; rebuild only if something changes.
- **Live comparative benchmark:** not run. No measured GraphRAG superiority. It is blocked on a verified endpoint identity, a guarded executor and an explicit spend approval.
