# Next actions

00. 2026-12-04 (p18): coordinated French-report review written to RAPPORT ET PRESENTATION/review/REVIEW_FR_p18.md
    (Codex p18-review-fr + Claude); proposed figures A-D in review/proposed_figures/ (not inserted). Course in
    DETAILS/RAGIFY_COURSE/ (11 lessons, lab, PDF), checked by Codex p18-course-check. Report files untouched.
    Waiting on Khalil: B1 version choice, M3 abstention denominator, M2 best-condition code, figures to insert,
    K1/K2 code observations, host organisation for the cover.
0. Done 2026-12-03: Director's Cut chosen and published (GitHub main 21a8bc9). Review server for the release:
   127.0.0.1:8769 from .worktrees/p16-publish (stop when no longer needed).
   Merged into main as 658c38b (technical failures are not abstentions; per-passage graph outcomes; failed
   retries keep earlier facts). Next: the remaining benchmark fixes (index preservation, reproducibility,
   Word tables). The indexer task bgclevt2o ended with httpx.ReadError (connection reset); not restarted, resume
   needs approval. Rebuild any graph status recorded before c6fc447 only with approval (no full reindex).

1. GitHub: public repo AhmedkhalilDAOUDI/RAGIFY (public by the student's choice, confirmed 2026-12-03), clean
   snapshot lineage, sole contributor Khalil. Source: orphan branch `publish` in `.worktrees/publish` = main minus
   CLAUDE.md, AGENTS.md, .agents/, scripts/agents/, docs/agent-collaboration.md, agent-out/, docs/ROADMAP.md,
   DETAILS/IMPLEMENTATION_JOURNAL.txt, with AI-tool wording neutralised in DECISIONS, ARCHITECTURE,
   TECHNOLOGY_STACK, TECHNOLOGY_SELECTION, the smoke note and .gitignore. To update: re-copy main's tree into the
   worktree, re-apply the same exclusions and edits, re-scan (names, secrets, data), commit as Khalil, push
   `publish:main` by URL. Never push other branches. Never push local main (it has the no-sign-in backend).
   Last push: 21a8bc9 (Director's Cut home page + gallery), built differently from a full re-copy: only the
   reviewed frontend files were applied on top of `publish` (via .worktrees/p16-publish), keeping sign-in.
2. Indexing (task `bgclevt2o`, NVIDIA_MAX_RETRIES=8): ~529 documents left at ~19 s each. When it ends with 0
   failures: dev retrieval + generation runs (sanity, no tuning on test), then test retrieval and test_gen (400 x 6).
3. LLM judge + manual 50-answer check; charts from real results; error analysis; RQ4 chunk-size sensitivity;
   note the BM25 stopword finding in the discussion.
4. Delete test account `uitest_local` and its document `atlas-notes.md` (main User/Session/Document labels).
5. Confirm venues for the 10 preprint-marked references in REFERENCES.bib.
6. Optional: self-hosted display font (needs download approval).
