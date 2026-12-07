# p18-review-fr: evidence audit and editorial spot-check of the French thesis report (read-only)

## Goal
Audit the CURRENT French report of RAGIFY for evidence problems and write one findings file. You do not edit the report. Claude reviews the narrative in parallel and merges your findings into a single review.

## Inputs
- `review-fr-20261204.tar` in the worktree root: a read-only snapshot (sha256 2d17aa23ce2a35a52c00dfb65c6bf10b77187b0383461e8fb2581ea33b44ac88). Extract it into `snapshot/` (`mkdir snapshot && tar -xf review-fr-20261204.tar -C snapshot`). It contains:
  - `RAPPORT ET PRESENTATION/source/fr/00_front.md` … `10_annexes.md`: the Markdown sources of the report.
  - `RAPPORT ET PRESENTATION/Final_Report_FR.pdf`: the matching 54-page PDF (page 1 = cover, pages i–x front matter, then body pages 1–43 in arabic numerals). Use `pypdf` if available to map sections to printed page numbers; otherwise cite section numbers.
  - `RAPPORT ET PRESENTATION/source/figures/fr/*.png` and `figures.py`: the five figures.
  - `EXPERIMENTS/results/index_mhrag/`: the evaluation index log (untracked in git, hence the snapshot).
- Tracked evidence in this worktree (branch from `main`): `RESEARCH PAPERS/REFERENCES.bib`, `RESEARCH PAPERS/REFERENCE_VERIFICATION.md`, `RESEARCH PAPERS/verified_metadata.json`, `EXPERIMENTS/PROTOCOL.md`, `EXPERIMENTS/DATASETS.md`, `EXPERIMENTS/results/smoke/*.md`, `EXPERIMENTS/results/nim_discovery/*.json`, and the code in `RAG/CODE/`.
- Version caveat: the report says it describes the public snapshot `d07fe38` (which still has sign-in). `main` removed sign-in afterwards and added evaluation fixes (`c6fc447`, `d7cad07`). Where a claim depends on the version, check both: read `d07fe38` with `git show d07fe38:<path>` / `git grep <pattern> d07fe38` (read-only). If git reads are blocked by the sandbox, say so explicitly and check `main` only.

## Tasks
1. **Literature citations.** For every `[@key]` in the sources: the key exists in `REFERENCES.bib` (or is `tang2024multihoprag`, added by the build from `EXPERIMENTS/DATASETS.md`); the sentence it supports is consistent with that paper's title/abstract metadata in `verified_metadata.json` / `REFERENCE_VERIFICATION.md`. Flag over-claims (a sentence attributing to a paper something its metadata does not support), misattributions and any claim that needs a citation but has none. You have no network: judge from the local metadata and say when you cannot decide.
2. **Evaluation and numeric claims.** Check every number and factual claim in chapters 4, 6, 7, 8, 9 and the annexes against code, protocol, smoke notes and the index log. Mandatory checks:
   - **Abstentions vs failures:** the report says a technical failure (token budget exceeded, interrupted stream) is recorded as a failure and not as an abstention, and that the protocol counts errors per final outcome with superseded attempts counted separately. Verify in the evaluation and generation code which version implements this (`main` vs `d07fe38`), how `INSUFFICIENT_EVIDENCE` is detected, and whether abstention metrics exclude failures. Report exactly what the code does.
   - Index state table (609/609 articles, 7,485 passages, 358 complete graphs, 251 to retry, median graph time ≈125 s): recompute from `index_log.jsonl` (use the last record per article index `i`; explain your method).
   - Smoke-test table and text in 7.8 vs `EXPERIMENTS/results/smoke/*.md`.
   - Test counts (145 passed, 14 skipped, 17 frontend): you may run `RAG/CODE/scripts/test.sh -q` if dependencies are available offline; otherwise say it was not run. Do not start Neo4j or call any hosted API.
   - Parameters in Annexe A and chapter 6 (top_k, candidates, RRF k, BM25 k1/b, graph seeds/limit/slots, weights, context budget, token limits, upload/question/rate limits, OCR threshold, batch size) against the code.
   - The claim that no comparative results exist and that no test-split run happened.
   - Any statement that could be read as claiming GraphRAG is better.
3. **Editorial spot-check.** If the `no-ai-slop` skill is available to you, apply it to chapters 1, 7 and 8 (French) and list the concrete passages it flags (quote under 20 words each, give section). If it is not available, say so and skip.

## Output
Write `REVIEW_p18.md` in the worktree root, in English, with:
- A table of findings: id, severity (blocker / major / minor), report location (section number and PDF page), quoted claim (short), evidence (file:line or command output), verdict (wrong / unsupported / imprecise / OK-but-note), suggested fix wording.
- A section "Verified OK" listing the checks that passed (one line each).
- A section "Not checked / could not decide" with reasons.
- The exact commands you ran.

## Constraints
- Read-only with respect to the report: do not edit anything under `snapshot/` or any tracked file. The only file you create is `REVIEW_p18.md` (plus the extracted `snapshot/`).
- No network, no hosted model calls, no Neo4j, no benchmark runs.
- Do not invent evidence. If something cannot be verified, put it under "Not checked".
