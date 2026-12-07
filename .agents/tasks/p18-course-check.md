# p18-course-check: verify the RAGIFY course against the real code, and independently recompute plot D (read-only)

## Goal
A first-principles course (French) was written in `DETAILS/RAGIFY_COURSE/`. Check that every code example, number, setting and repository pointer in it is true for the code on this branch (`main`), and independently recompute the data behind one plot. You do not edit the course. Write one findings file.

## Inputs
- `course-check-20261204.tar` in the worktree root (sha256 fc4b1f97c626b5758b78fe0d339621fa28c690a31898f102204958067b200a45). Extract it into `snapshot/` (`mkdir snapshot && tar -xf course-check-20261204.tar -C snapshot`). It contains:
  - `DETAILS/RAGIFY_COURSE/00_INDEX.md` … `11_jury.md`: the lessons.
  - `DETAILS/RAGIFY_COURSE/labs/`: `fil_rouge.py` (runs the real RAGIFY functions on a three-document toy corpus), `run.sh`, `corpus/*.md`, and the reference output `fil_rouge_sortie.json` (sha256 52e9f4e7fbb7854cee592e59fe77ccb44bd51f69dbcfb80fa3c053626fec4c85).
  - `RAPPORT ET PRESENTATION/review/proposed_figures/proposed_figures.py` and `D_index_cost.png`, plus `source/figures/figures.py` (imported by it).
  - `EXPERIMENTS/results/index_mhrag/index_log.jsonl` and `index_config.json` (untracked in git, hence the snapshot).
- The code is in this worktree under `RAG/CODE/` (branch from `main`). Tracked evidence: `EXPERIMENTS/PROTOCOL.md`, `EXPERIMENTS/DATASETS.md`, `EXPERIMENTS/results/smoke/*.md`, `DETAILS/*.txt`.

## Tasks
1. **Lab reproduction.** Try `snapshot/DETAILS/RAGIFY_COURSE/labs/run.sh --out /tmp/p18_lab.json`. Note: `fil_rouge.py` resolves `RAG/CODE` as `../../../RAG/CODE` relative to itself, so either run it from a copy placed at `DETAILS/RAGIFY_COURSE/labs/` inside this worktree (copy, do not commit), or adjust `PYTHONPATH`/the path in a scratch copy. If `uv` cannot install packages offline in your sandbox, say so, and instead recompute with the Python standard library the values the lessons quote: BM25 scores and per-term contributions (k1 = 1.2, b = 0.75, idf = ln(1 + (N − df + 0.5)/(df + 0.5)), tokenizer = casefold + NFKD accent stripping + `[^\W_]+`, no stopword removal), RRF with k = 60, the toy cosines, the graph expansion formula (1.0/ln(2+df) for entry entities, 0.5/ln(2+df) for one-hop neighbours), the context costs (`(len+3)//4` on the full source block) and the citation coverage. Compare with `fil_rouge_sortie.json`.
2. **Lessons vs output.** Every number a lesson quotes with "(sortie §X)" must match section X of `fil_rouge_sortie.json`. Every exercise solution must be arithmetically correct.
3. **Lessons vs code.** For every repository pointer (`path:line` or symbol name) in the lessons, check the file exists, the symbol exists, and the line is at or near the named symbol (±5 lines is fine; flag larger drift). For every claim about behaviour or default settings (chunking, OCR threshold, BM25 settings and stopwords, RRF tie-break, rerank depth, graph seeds/limit/slots and weights, extraction limits and outcomes, context budget and duplicate rule, prompt rules, citation parsing, abstention detection, technical-failure handling in `generation/generate.py`, `evaluation/run.py`, `evaluation/report.py` and `backend/api/app.py`, API routes and limits on `main`), check it against the code. Where a lesson says something about `d07fe38`, check it with `git show d07fe38:<path>` (read-only).
4. **Real vs toy labelling.** Flag any place where a toy value (dense vectors, hand-written entities, reranker logits, simulated model answers) is presented as a RAGIFY result, and any sentence that could be read as claiming GraphRAG is better.
5. **Plot D, independent recomputation.** From `index_log.jsonl` alone, write your own script (do not reuse `proposed_figures.py`) to recompute, for each of the four stages in D (parse, embed, store, graph), the record selection, n and median, then compare with what `proposed_figures.py` computes and with the caption/labels in `D_index_cost.png` (n=609 / 609 / 609 / 358; medians 0.014 / 0.547 / 0.085 / 112.03 s). State the selection rule each uses ("first non-duplicate record with chunks per article" for parse/embed/store; "every record with graph_status=done and a graph timing" for graph) and whether it is a defensible choice. Also report the median graph time over the last record per article that has a graph timing, so the two definitions used in the course (≈112 s and ≈125 s) are both checked.

## Output
Write `COURSE_CHECK_p18.md` in the worktree root, in English, with:
- whether the lab ran (exact command and result) or which stdlib recomputations you did instead;
- a findings table: id, severity (wrong / imprecise / pointer-drift / labelling), lesson file + section, quoted text (short), evidence (file:line, command output), suggested fix;
- a "Verified OK" list (one line per check);
- the plot D recomputation table and verdict;
- "Not checked" with reasons, and the exact commands you ran.

## Constraints
- Read-only: do not edit anything under `snapshot/` or any tracked file. Create only `COURSE_CHECK_p18.md` (and scratch copies outside git, deleted or left untracked).
- No network, no hosted model calls, no Neo4j, no benchmark runs. Do not read `.env`.
- Do not invent evidence. If something cannot be verified, put it under "Not checked".
