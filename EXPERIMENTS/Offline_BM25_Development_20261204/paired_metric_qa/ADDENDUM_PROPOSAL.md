# Proposed preregistration addendum: AnyHit@8 and AllEvidence@8 in paired same-query comparisons

Status: **PROPOSAL, NOT APPROVED.** `EXPERIMENTS/PROTOCOL.md` is not edited. Nothing here applies until Khalil approves it, and the decision is logged before any test-split result exists.

## Motivation (dev split only)

The BM25 dev miss analysis (`../miss_analysis/RESULTS.md`, 150 answerable dev queries) shows:
- Hit@8 = 0.993, but only 73 of 150 questions (48.7 %) have every evidence article in their 8 chunks; 76 are partial and 1 has no hit.
- All 109 missed evidence articles are ranking misses: 39 at chunk ranks 9–16, 70 later, none unindexed and none without lexical overlap.

Multi-hop answers need all their evidence, so "at least one hit" overstates retrieval adequacy. These are development numbers, used only to motivate the metric. No parameter is changed.

## Proposed additions

1. **Two secondary retrieval metrics**, computed for C2–C6 on the same headline lists of exactly 8 chunks, mapped to articles with first-rank deduplication as the protocol already does:
   - **AnyHit@8** = the existing `hit@8` (`evaluation/metrics.py:hit_rate_at_k`). Renamed in tables only.
   - **AllEvidence@8** = 1 if every distinct gold article is among the deduplicated articles of the 8 chunks, else 0. Null queries are excluded and counted.
   - Prototype: `paired_metrics.all_evidence_at_k`, built on the real `recall_at_k`.
2. **Pairing rule for these two metrics.** Same question IDs, same split, same `doc_map`, same k. A comparison refuses to run unless both modes have exactly the expected answerable question set, with at most one successful record per question.
3. **Technical failures in retrieval.** A retrieval record with an error scores 0 on AnyHit@8 and AllEvidence@8 for that pair, and the failure count is reported per mode. Today `evaluation/report.py` drops such records, so the paired tests use the intersection with a smaller `n_pairs`. Primary metrics (Recall@8, nDCG@8) keep the current protocol rule. The new rule applies only to the two added metrics.
4. **Comparisons.** The existing pre-registered pairs (C6–C5, C5–C4, C4–C2, C4–C3), plus C6 and C4 against sparse (C3) for these two metrics, with the same sign-flip test, bootstrap CIs and Holm correction as the protocol, as a separate secondary family. No new primary hypothesis.

## Verified in the real code (unchanged)

| Behavior | Location | Verified |
|---|---|---|
| Hit@k, Recall@k; empty gold returns None | `evaluation/metrics.py` | yes |
| Repeated chunks of one article count once | `metrics.document_ranking`, `report._doc_ranking` | yes |
| Repeated evidence URLs deduplicated at load | `multihop_rag.load` (`dict.fromkeys`) | yes |
| Technical failure is neither an abstention nor correct, including legacy failure texts; a genuine `INSUFFICIENT_EVIDENCE` on a null query is a correct abstention | `report.technical_failure`, `report.generation_metrics` | yes |
| Duplicate (question, mode) records collapse: a success beats an error, and the latest success wins silently | `report.final_outcomes` | yes (gap) |
| Paired tests use the intersection of question IDs, with no refusal, only a smaller `n_pairs` | `report.summarize` | yes (gap) |
| AllEvidence@k | absent | added in isolation here |

## Test

From `RAG/CODE`:

```bash
env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 bash scripts/test.sh -v -p no:cacheprovider ../../EXPERIMENTS/Offline_BM25_Development_20261204/paired_metric_qa/test_paired_metric_qa.py
```

Result on 4 December 2026: **9 passed** in 0.05 s, on synthetic data only. It covers:
- 6 tests of the real code: the rows in the table above;
- 3 tests of the extension:
  - AllEvidence handles complete, partial, beyond-k and empty-gold cases;
  - a retrieval failure scores 0 and is counted, while the null query is excluded and counted;
  - missing, extra and duplicate question IDs are refused.

## What this does not do

- It does not edit the protocol, the evaluation code or any result. `paired_metrics.py` is not wired into `report.py`.
- It does not tune anything, and it does not touch the test split.
- It makes no claim about hybrid or GraphRAG performance; no such run exists.
- Approving the addendum would need Khalil's decision, logged as a protocol amendment before held-out results, followed by integration and review of `report.py`, which Codex owns.
