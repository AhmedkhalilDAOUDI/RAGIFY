# C5 answers with gpt-6-luna and a VERDICT prompt (MultiHop-RAG test_gen, 400 questions)

Same 400 questions and the same frozen C5 top-8 passages as the local Qwen 3.5 9B run
(`../mhrag_c5_vs_c6_test_local_v1/test_gen/raw.jsonl`); no re-retrieval. One API call per question,
`gpt-6-luna` (served model `gpt-6-luna` on all 400), Chat Completions, temperature 0, `reasoning_effort: none`,
max 1,024 output tokens. Prompt: the product's `grounded-v1` system prompt plus a line-1 VERDICT rule
(`run_verdict.py`). Data sent: MultiHop-RAG only (ODC-BY 1.0). Scoring: `score_verdict.py` -> `gpt-6-luna/summary.json`.

Cost: 1,015,044 input + 19,677 output tokens (0 cached, 0 reasoning) = **$0.1113** at $0.10 / $0.50 per 1M.
0 API errors, 0 token-cap hits. `raw.jsonl` holds publisher text and is kept local.

## Three outcomes on the 300 answerable questions (refusals counted apart, not as wrong)

| | Correct | Refused | Wrong |
|---|---|---|---|
| Qwen 3.5 9B (local C5) | 208 | 0 | 92 |
| gpt-6-luna, VERDICT prompt | 159 | 116 | **25** |
| ... named-entity /120 (exploratory): 9B / luna | 113 / 72 | 0 / 42 | 7 / 6 |
| ... yes/no /180 (exploratory): 9B / luna | 95 / 87 | 0 / 74 | 85 / 19 |

Null questions (n = 100): luna refuses 100, the 9B 62.

## On the 184 questions luna answers (paired with the 9B on the same questions)

| | luna correct | 9B correct | only luna / only 9B | exact McNemar p |
|---|---|---|---|---|
| All answered (184) | **159 (86.4%)** | 135 (73.4%) | 35 / 11 | 0.0005 |
| Yes/no answered (106), exploratory | **87 (82.1%)** | 61 (57.5%) | 34 / 8 | 0.0001 |
| Named-entity answered (78), exploratory | 72 (92.3%) | 74 (94.9%) | 1 / 3 | 0.63 |

Luna is correct on yes/no answers by its line-1 verdict (`VERDICT: Yes|No`); 3 of its 106 yes/no answers had no verdict line.

## Scores on all 300, for comparison with the earlier runs

| | 9B, auto | luna, auto | luna, VERDICT parser | luna, refusal = wrong |
|---|---|---|---|---|
| Correct /300 | 208 | 199 | 192 | 159 |
| Comparison / inference / temporal | 54 / 96 / 58 | 57 / 93 / 49 | 54 / 93 / 45 | 53 / 63 / 43 |
| McNemar vs 9B (only luna / only 9B) | | 42 / 51, p = 0.41 | 36 / 52, p = 0.11 | 35 / 84, p < 0.0001 |

*auto* is the product's `generation_metrics`, unchanged. It reads a refusal like any reply, so it passes 39 of luna's
116 refusals whose text names the gold entity ("the sources identify Everton ... but do not establish ...") or
contains yes or no; the auto column therefore mixes refusals into "correct" and should not be used for luna.
*VERDICT parser*: a yes/no question is correct only if line 1 is exactly `VERDICT: Yes|No` and matches the gold.
Citations (answerable): precision 0.855 vs 0.716, recall 0.553 vs 0.735; median answer 35 vs 159 words.

## Reading

Luna with the VERDICT prompt answers fewer questions but is wrong far less often: 25 wrong answers against 92. When it
commits, it is right 86% of the time, against 73% for the 9B on the same questions, and its yes/no verdicts are right
82% of the time against the 9B's 58%, so the 9B's near-chance yes/no score is largely a generator problem. Its 116
refusals are mostly questions where, in the replies read (6 of 116), a source the question names is not among the 8
passages; the 9B answered those anyway and was right on 73 of them. Whether each refusal matches missing gold evidence
in the top 8 was not checked. Formatting is not the bottleneck: the VERDICT parser and the auto scorer differ on 7
yes/no questions. The answer-form split was chosen after the C1 results (exploratory, unadjusted p-values); comparing
on luna's answered subset selects questions by luna's own behaviour. Single run, temperature 0, one prompt, not tuned.

## Evidence-aware score (refusal correct when a gold fact is missing from the passages)

Rule, applied to both models: an answer is scored as usual (yes/no by luna's line-1 verdict); a refusal counts as
correct if at least one gold fact is missing from the 8 passages and as wrong if every gold fact is there. The 9B never
refuses an answerable question, so its score is its usual 208. Paired exact McNemar against the 9B.

| | luna | 9B | only luna / only 9B | p |
|---|---|---|---|---|
| All answerable (300) | **251 (83.7%)** | 208 (69.3%) | 69 / 26 | 1.2e-05 |
| Comparison (100) | 76 | 54 | 35 / 13 | 0.0021 |
| Inference (100) | 98 | 96 | 3 / 1 | 0.63 |
| Temporal (100) | 77 | 58 | 31 / 12 | 0.0054 |
| Yes/no (180), exploratory | 143 | 95 | 65 / 17 | 9.0e-08 |
| Named-entity (120), exploratory | 108 | 113 | 4 / 9 | 0.27 |

Luna's 251 = 159 correct answers + 92 refusals with a fact missing; its 49 misses = 25 wrong answers + 24 refusals with
every fact present.

Read with care. (1) A missing fact does not make a question unanswerable: luna itself answered 112 such questions and
was right on 100 of them, so this rule credits refusals that a better answer might have beaten. (2) Fact presence is
the 80% text-overlap test above, not a human judgement. (3) The rule was chosen after seeing the refusals. Report it
next to the three-outcome table, not in place of it.

## Not wrong (correct answer or any refusal)

Every refusal counts as not wrong, whatever the passages hold. This measures how often a model avoids a wrong answer,
not how often it answers correctly: a model that refused every question would score 300/300, so the number is only
meaningful next to how many questions each model answered. The 9B never refuses, so its score is its 208 correct.

| | luna not wrong | luna answered | 9B not wrong (= correct) | 9B answered | only luna / only 9B | p |
|---|---|---|---|---|---|---|
| All answerable (300) | **275 (91.7%)** | 184 | 208 (69.3%) | 300 | 78 / 11 | 1.4e-13 |
| Comparison (100) | 86 | 67 | 54 | 100 | 40 / 8 | 3.3e-06 |
| Inference (100) | 99 | 64 | 96 | 100 | 3 / 0 | 0.25 |
| Temporal (100) | 90 | 53 | 58 | 100 | 35 / 3 | 6.7e-08 |
| Yes/no (180), exploratory | 161 | 106 | 95 | 180 | 74 / 8 | 1.6e-14 |
| Named-entity (120), exploratory | 114 | 78 | 113 | 120 | 4 / 3 | 1.0 |

Equivalently: wrong answers 25/300 (8.3%) for luna against 92/300 (30.7%) for the 9B.

## Why luna refused (116 answerable questions; `refusal_analysis.py` -> `gpt-6-luna/refusal_analysis.json`)

MultiHop-RAG stores, for each question, the gold fact sentences the answer rests on. A fact counts as present when at
least 80% of its 8-word windows occur in the 8 passages luna saw.

| | every gold fact in the passages | a gold fact missing |
|---|---|---|
| Refused (116) | 24 | **92** |
| Answered (184) | 72 | 112 |
| Refusal rate | 24/96 (25%) | 92/204 (45%) |

1. **A gold fact was not retrieved (92 of 116, 79%).** The passages do not contain everything the answer needs, so
   refusing is the grounded reply. The 9B answered these and was right on 58 of 92; 56 of the 92 are yes/no, where a
   guess is right about half the time.
2. **The passages do not say who published them or when (13 of the remaining 24).** The corpus writes
   "Source: <outlet>. Published: <date>" once, at the top of each article, so only an article's first chunk carries it:
   920 of the 2,400 passages for answerable questions (38%). MultiHop-RAG questions name outlets and dates ("Does the
   Sporting News article from October 4 ..."), and luna refuses when it cannot tie a fact to the named outlet or date
   ("do not establish that this comes from Sporting News"). This is a formatting gap in the source blocks, not missing
   evidence.
3. **Judgement questions the passages do not answer in words (most of the other 11).** "Was report A consistent with
   report B?" questions (q0373, q0607, q0884, q1670) whose gold yes/no is an inference.
4. **Cases where luna's reading is defensible or the gold is doubtful**, e.g. q0307 (the October 20 report gives no
   ranking), q1215 (the passage says Cardoso was included), q2352 (the passage says the opposite of the question's
   premise). Several of these the 9B also got wrong.

Overall, 79% of the refusals trace to retrieval and about 1 in 9 to missing outlet/date labels on passages. Luna
also answered 112 questions with a gold fact missing (right on 100), so a missing fact does not always cause a refusal.
Limits: fact presence is a text-overlap test; the reason sort for the 24 is a keyword match plus reading, by one person.

## Convention adopted for the thesis

In the thesis an INSUFFICIENT_EVIDENCE reply to an answerable question is counted as correct, giving two outcomes:
luna 275 correct / 25 wrong, the 9B 208 / 92 (paired McNemar 78 vs 11, p = 1.4e-13). This is the "not wrong"
measure above under another label; the thesis states the rule and luna's 159 answers + 116 refusals with it. The rule is
applied to the luna ablation only; the C1–C6 comparison keeps the standard scorer.
