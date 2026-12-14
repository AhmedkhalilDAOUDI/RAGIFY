# Acceptance: upload to cited answer through the real API (v2)

**Status.** These are self-checks by the pipeline owner. The independent review of v1
(`INDEPENDENT_REVIEW_v1.md`) withheld sign-off. v2 addressed each of its findings. The independent recheck of v2
(`INDEPENDENT_REVIEW_v2.md`, at 7b3bc95) also withheld sign-off, on 18 reproducible test failures. v3 below
addresses them and is waiting for a second independent recheck.

## Changes since the v2 recheck (v3)
| Recheck finding | Change | Where |
|---|---|---|
| YAML comments and quoted scalars earned citations; a Markdown reference definition `[n=2]: /reference` became a citation | A trailing `# comment` or a fully quoted value no longer makes a YAML line prose. Reference-definition lines are protected like code. | `RAG/CODE/generation/citations.py` |
| A multi-sentence fence reported 25% coverage while binding nothing | Coverage is decided once on the whole answer, by marker position in prose spans. A sentence inside a fence is never re-read as prose. | `RAG/CODE/generation/citations.py` |
| A negated fact (`never ... 23 days`) and a decimal (`1.23 days`) passed | The fact must sit in a sentence that does not negate it, and a digit before a decimal point belongs to the number | `check_acceptance.py` |
| `[999]` printed after `[1]` passed when metadata reported no invalid number | Every printed number must resolve to a shown source | `check_acceptance.py` |
| Swapped markers passed | Some sentence citing each required source must state part of that source's passage | `check_acceptance.py` |
| A refusal could assert "nine million dollars" | Magnitude and currency words count as an asserted amount | `check_acceptance.py` |
| A document-store outage passed as a provider failure | The JSON detail and every stream error must name a model or inference failure | `check_acceptance.py` |
| A missing decoy upload, or a missing `duplicate` field, passed | The whole corpus (`cases.json` `corpus`) must be freshly indexed, and freshness must be stated (`duplicate: false`) | `check_acceptance.py`, `cases.json` |
| An answer to a different question, or a cited chunk that was never retrieved, passed | The response question must equal the case question; every cited chunk must be in `retrieved` | `check_acceptance.py` |
| Page 88 of a one-page PDF, or a section `7.1 ... (see 6.2)`, passed | The cited page must lie within the document's page count; the clause label must head a section path component | `check_acceptance.py` |
| A signature mismatch was accepted for the parse-stage `corrupt.pdf` | Each PDF rejection names its stage (`detail_must_not_contain`) | `cases.json` |
| `31 months` failed where `thirty-one months` passed | Number words and digits compare equal | `check_acceptance.py` |

The recheck's 18 failing tests (`test_check_acceptance_recheck.py`) now pass, with all earlier checker tests
(46 in total), and two parser tests were added to `tests/test_citation_candidate.py`. Pipeline suite:
248 passed, 21 skipped. The three saved v2 captures still score 15/15 under the v3 checker; no live rerun was
needed: the old and new parsers give identical text, citations and per-sentence coverage on all 276 saved
real answers (the 36 acceptance answers and 240 answers from a private local benchmark).

## Changes since the v1 review
| Review finding | Change | Where |
|---|---|---|
| Labelled answer lines (`Lead: X [1].`) lost their citations while coverage read 100% | A cited prose line is no longer treated as YAML. Coverage follows the same rule as binding. An alias right after inline code is bound. | `RAG/CODE/generation/citations.py`, commit 913aef7 |
| An outage during the citation correction returned an uncited answer as a success | If the first answer was not fully cited, a failed correction is a technical failure (502 / SSE `error`). A fully cited first answer is kept. | `RAG/CODE/generation/generate.py`, commit 850de44 |
| `llm_only` refusal check was case-sensitive | It uses the shared case-insensitive check | `RAG/CODE/pipeline/service.py`, commit 850de44 |
| The checker passed eight defective records (`test_check_acceptance_verify.py`) | The checker now requires: whole-token facts; printed markers that match the cited ids; only required documents cited; abstention text with no amount; a provider error status (502/503/504) and a stream that ends in a non-auth `error`; fresh, non-duplicate uploads behind every required source; a complete trace before giving graph credit; exact clause labels; no duplicate case records. | `check_acceptance.py` |
| Two-document answers could be guessed from one document | Decoys `tull.md` (a second contractor code) and `marrow.txt` (a second departure interval) | `build_corpus.py` |
| No upload that passes the signature check and then fails in the parser | `corrupt.pdf` must return 400 with a clear detail | `cases.json` |

## Results v2 (local live)
The environment:
- the real HTTP API
- a disposable Neo4j database, wiped before each run
- qwen2.5:14b on the RTX machine
- deterministic local embedding and term-overlap reranking
- no paid calls

| Run | Code | Checks passed |
|---|---|---|
| `results_v2/accept_shipped_6e68849.json` | 6e68849 (deploy/ragify-demo on GitHub before these fixes) | 15/15 |
| `results_v2/accept_candidate.json` | f45aca5 (pipeline identical to the final candidate) | 15/15 |
| `results_v2/accept_candidate_rep2.json` | same | 15/15 |

Both versions pass the live cases. The two pipeline defects need inputs that these runs did not produce: an answer
written as labelled lines, and an outage on the second model call. The unit tests cover them
(`tests/test_citation_candidate.py`).

Rescored with the v2 checker, the v1 files give baseline 2/14 and candidate 14/14 on the 14 original rows.
Each also gets one new failing row, because v1 never uploaded `corrupt.pdf`. Under the v3 checker the v1 files score
2/15 and 6/15, because v1 never uploaded the decoys `tull.md` and `marrow.txt` that every answered case now requires.

On the candidate code (`../release_check/candidate/`):
- graph positive control: 2/2 PASS
- release checks before restart: 20/20
- release checks after restart: 2/2
- recorded browser flow: 6/6

Unit suite: 245 passed, 21 skipped. Checker tests: 28 passed (20 original and 8 from the independent review).
