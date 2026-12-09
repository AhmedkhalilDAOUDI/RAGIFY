# Acceptance: upload to cited answer through the real API (v2)

**Status.** These are self-checks by the pipeline owner. The independent review of v1
(`INDEPENDENT_REVIEW_v1.md`) withheld sign-off. v2 addresses each of its findings, and is waiting for the
independent recheck.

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

Rescored with the stricter checker, the v1 files give baseline 2/14 and candidate 14/14 on the 14 original rows.
Each also gets one new failing row, because v1 never uploaded `corrupt.pdf`.

On the candidate code (`../release_check/candidate/`):
- graph positive control: 2/2 PASS
- release checks before restart: 20/20
- release checks after restart: 2/2
- recorded browser flow: 6/6

Unit suite: 245 passed, 21 skipped. Checker tests: 28 passed (20 original and 8 from the independent review).
