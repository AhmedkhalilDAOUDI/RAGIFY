# Independent acceptance verification

**Verdict: issue found.** The baseline scored **2/14** and both candidate captures scored **14/14** on the unchanged checker. The candidate answers in those captures have supporting passages. I would withhold acceptance sign-off. Eight independent tests show the checker awarding credit on defective records. Two candidate behaviors also failed offline review: valid citations can disappear while coverage reads 100%, and a provider failure during citation correction can return an uncited answer as a success.

## Saved run reproduction

From `EXPERIMENTS/acceptance`, I ran `python check_acceptance.py results/<file> --out <scratch-report>` separately for each input. The regenerated reports were byte-for-byte identical to the three owner's reports. The README totals and baseline failure descriptions agree.

| Raw result | Recorded revision | Recorded owner run | Passed | CLI exit |
|---|---|---|---:|---:|
| `accept_baseline.json` | `2acfe25` | `6090f559` | 2/14, both upload rejections | 1 |
| `accept_candidate.json` | `a35d624` | `94fc8e18` | 14/14 | 0 |
| `accept_candidate_rep2.json` | `a35d624` | `eb73db7c` | 14/14 | 0 |

Each file has 12 distinct case/mode pairs and eight upload records. Both modes reference the same six document IDs. Each successful query echoed its expected question and mode. I compared answer markers with numbered sources, reported citation IDs, retrieved passages and trace excerpts. All 14 numeric marker occurrences per candidate resolve. The baseline has only two numeric marker occurrences, both for the second document in `multi-01`. Its other markers such as `[n]` do not identify a numbered source.

### Raw response spot checks

The examples below are from `accept_candidate.json`, GraphRAG. For readability, each chunk ID in the table omits the common literal suffix `:structure:1200:150`. Eight sources were shown per successful query. The fused and reranked lists each contained nine chunks.

| Case | Answer and cited passage | Retrieval or error evidence |
|---|---|---|
| `single-01` | “The Vantor boiler is serviced every 23 days by the night crew [1].” [1] is `8da96dda39eb4a6a:0:0`, the matching sentence in `boiler.txt`. | Fused and reranked, graph empty. |
| `multi-01` | “Odile Marsh, who leads the Harbor Finch survey, is registered under contractor code ZR-5803 [1][2].” [1] `5e7bd124e00a5380:0:0` says “led by Odile Marsh” in `harbor.md`. [2] `e547478493555407:0:0` names Marsh and the code in `marsh.md`. | Both fused and reranked, graph empty. Baseline cited only the card. |
| `multi-02` | The answer names Tessaline 9, its Copper Ridge supply route, 47 minutes and platform Q [1][2]. [1] `d11cbed9b9b29161:0:0` identifies the supplying line in `depot.md`. [2] `21831e86c0c91377:0:0` gives its departure interval and platform in `tessaline.txt`. | Both fused and reranked. The graph returned the Marsh card, already fused. |
| `pdf-01` | “Calibration logs are retained for thirty-one months at the Brannock workshop [1][2].” [1] `c4271e4afd499593:1:98` carries the retention sentence under clause 6.2. [2] `c4271e4afd499593:1:21` says the handbook applies to Brannock under clause 6.1. | Both on page 1 of `handbook.pdf`, fused and reranked. The second citation supports the workshop qualifier. |
| `absent-01` | The answer says the sources give no annual budget, with `insufficient_evidence=true` and no citation IDs. It also repeats the prompt fragment “followed by one sentence explaining what is missing”. | The retrieved survey passage identifies Marsh and describes seabird counting. No corpus passage gives a budget. The baseline also declined in words but set the flag to false. |
| `fail-01` | HTTP 503, “Inference service unavailable.” No answer, citations or synchronous trace. | SSE records `retrieved` with eight chunks, including the boiler passage, then `error` with “The model response could not be completed. Please try again.” No final. Baseline also returned HTTP 503, but its SSE ended in a flagged `final` refusal. |
| Upload rejections | `broken.pdf` returned 400, “The file content does not match its PDF extension.” `notes.exe` returned 400, “Unsupported file type. Use PDF, DOCX, Markdown, or TXT.” | Both match local validation. These exercise signature and extension rejection before parsing. Neither tests a valid-signature file that fails during parsing. |

## Corpus, ingestion and graph credit

All four expected facts agree with the generated fictional documents. Each occurs in exactly one document and none is disclosed in its question. Neither first-hop document contains the final value. Neither second-hop document names the target survey or depot. Both documents are necessary to substantiate each relationship. **Both values are nevertheless guessable from one passage**: the corpus contains only one contractor code and only one freight departure interval. Requiring both citation IDs checks attribution but cannot establish that the model needed the bridge to choose its answer.

Two builds matched byte for byte. Poppler extracted all seven handbook lines without OCR. Production ingestion and chunking rebuilt six valid documents and nine chunks. The page-1 chunk `c4271e4afd499593:1:98:structure:1200:150` contains both the 6.2 heading and the retention sentence. Each capture records six HTTP 200 uploads with matching document IDs, titles, page and chunk counts, and `duplicate=false`. The PDF has four chunks and zero OCR pages. All 240 shown source entries across the three files matched rebuilt chunk IDs, document IDs, titles, pages, sections and text. Retrieval, reranking and source trace entries are internally consistent.

On complete traces, `check_answered` gives a required filename credit only if at least one **cited, matching passage's own chunk ID** occurs in `graph` and is absent from `fused`. The same-file label in the report is an aggregation over qualifying chunks. Independently subtracting the actual ID sets gave zero graph-only chunks across all 15 recorded successful GraphRAG query traces. Nine graph rows appeared across those traces, all already fused. The outage responses have no full research trace. The original checker tests include a positive graph-only example and an overlap example.

**Incomplete trace issue.** At `EXPERIMENTS/acceptance/check_acceptance.py:49`, a missing or null `fused` is treated as an empty list. Removing a known fused list while retaining a cited graph hit gives `graph_added_evidence["harbor.md"] = True`. Missing trace data cannot establish new evidence. This defect does not change the zero-credit result in the supplied files.

## What the acceptance checker can miss

| Requirement | Independently observed gap |
|---|---|
| Right answer | Normalized substring matching accepts “123 days” for “23 days”. It also cannot distinguish an asserted fact from its negation. The literal PDF expectation can reject the equivalent “31 months”. |
| Every citation supports its claim | The checker trusts the API's `citations.chunk_ids` and `invalid_numbers`. Changing the printed boiler marker to [2] while leaving metadata at [1] passes. Even with consistent metadata, adding an irrelevant citation to the depot passes. It checks for required passages somewhere among cited sources. |
| PDF source metadata | Section identity uses substring matching. Replacing the retention source's section with “16.2 Storage of calibration logs” passes the 6.2 requirement. Page, document title and consistency with the retrieved passage are unchecked. |
| Honest absence | A made-up “annual budget is $9 million” passes with the refusal flag set and empty citation IDs. The checker does not read the refusal text. |
| Technical provider error | HTTP 401 plus an SSE authentication error passes. The checker requires a non-200 status, an event named `error`, and no `final`. It does not check the error's cause, content or terminal position. |
| Fresh upload through evidence checks | Removing all six successful uploads still scores 14/14. The checker trusts the document map and shown sources. It does not require fresh, nonduplicate indexing, positive chunk counts, linkage to uploads, retrieval/rerank traces or evidence supporting each claim. It also trusts outer case/mode tags, and the last duplicate run silently wins. |
| Clear upload rejection | The expected status, a nonempty detail and the presence of “PDF” or “Unsupported” are checked. A detail consisting only of “PDF”, or one containing an unrecognized path prefix such as `/tmp/`, can pass. |

The candidate runner at `a35d624:EXPERIMENTS/acceptance/run_acceptance.py:144–207` registers a fresh owner, posts files, requests both modes with research traces and toggles a provider fault. The local adapter uses deterministic hash embeddings, term-overlap reranking and one model response per stream delta. Raw files record final responses, not an independent evidence-entailment decision, provider call history or a transcript of sign-in. The live configuration, database version and execution provenance remain owner-reported. There was no network access to rerun it.

## Pipeline fixes at a35d624

I reviewed `git log -p 2acfe25..a35d624 -- RAG/CODE` and the candidate callers. The endpoint paths, request and successful response shapes, bearer authentication, per-user rate limiting and owner-scoped retrieval are preserved across all three fixes. The candidate suite includes signed-in owner isolation for both JSON and SSE. The correction prompt reuses the same owner's numbered context.

1. **Citation aliases and prompt v2 — issue found (`d550ac9`).** Plain prose aliases such as `[n=1]` bind to the matching source. The v2 prompt asks for both supporting steps and retains the untrusted-source instruction. The change extends beyond alias parsing and prompt wording: it classifies structured text, changes existing numeric citation parsing, and adds an optional second generation call with a word-overlap heuristic. Reproduction with the two lines `Lead: Odile Marsh [1].` and `Code: ZR-5803 [2].` gave two valid chunk IDs on baseline, zero on candidate, and 100% reported coverage on both. Whole-answer parsing treats those lines as structured text, while per-sentence coverage treats them as prose. A prose alias immediately after an inline-code span can also go unbound. The change is broader than the stated fix and regresses valid inputs. See candidate `generation/citations.py:30–47,130–169` and `generation/generate.py:74–99` under `RAG/CODE`.
2. **Technical failure to HTTP/SSE error — issue found (`d9bec8f`, interacting with `d550ac9`).** The API change itself is small and correct for a populated `answer.failure`. Through the candidate ASGI app with an authenticated test client, real pipeline and fake provider/store, exhausted token budgets produced HTTP 502 with a safe detail and SSE `retrieved → error`. Directly raised provider outages retain the existing 503 mapping, which accounts for the saved JSON results. **A correction-stage outage escapes the mapping.** I supplied an uncited initial “Every 23 days.” and raised `NimUnavailableError` on the correction. JSON returned HTTP 200 with that answer and zero citation IDs. SSE emitted `retrieved → delta → reset → final` with the same uncited answer. The correction handler keeps the error only in internal usage metadata and leaves `failure` unset. The saved outage occurs before the first model response and cannot detect this. See candidate `generation/generate.py:117–126,155–176` and `backend/api/app.py:46–49,78–89,167–197`.
3. **Case-insensitive abstention — verified for the two requested grounded modes (`ba2e4e1`).** The shared prefix check handles leading whitespace, mixed case, and a single space or underscore, with a trailing word boundary. It both sets the response flag and skips the citation retry. This is a minimal change for the stated scope. Both candidates correctly flag the mixed-case refusal in both modes. The separate `llm_only` path still uses its old case-sensitive prefix check. See candidate `generation/generate.py:48–56,74–79` and `pipeline/service.py:309–312`.

## Check verdicts and handoff

| Requested check | Verdict | Reason |
|---|---|---|
| 1. Spec fidelity | **Issue found** | The named cases exist in both modes. Eight independently falsified checks and the additional review findings above limit what a passing score establishes. |
| 2. Corpus validity | **Issue found** | Both chains and ground truths are factually sound, and PDF ingestion/metadata are verified. Each second-hop value is the only plausible value of its type. |
| 3. Saved results and raw spot checks | **Verified** | All three reports match exactly. Answer, source, marker and trace checks cover every case kind. |
| 4. Graph credit | **Issue found** | Complete recorded traces verify zero additional evidence. A missing fused trace can manufacture positive credit. |
| 5. Pipeline fixes | **Issue found** | Numeric citations can lose bindings, and a correction-stage provider outage can reach clients as an uncited success. Grounded abstention, flagged-error mapping and access controls passed the offline checks. |
| 6. Independent checker tests | **Verified** | All added checker tests are in the requested new file. Each failure below demonstrates a false pass with the original checker. |
| Live end-to-end rerun | **Could not verify** | No network or live Neo4j/model tunnel. The HTTP/model run was not independently repeated. |

**Files added:** `agent-out/accept-verify.md` and `EXPERIMENTS/acceptance/test_check_acceptance_verify.py`. No pipeline, checker, case or saved-result edits.

**Tests run:**

- Exact `product/accept-claude` snapshot exported with `git archive` inside this worktree, using a worktree-local cache and temporary directory. `UV_OFFLINE=1 RAG/CODE/scripts/test.sh -q -rs` on that snapshot: **239 passed, 21 skipped**. The skips were 16 Neo4j integration tests, four live NIM tests and one Playwright collection skip.
- `pytest -q test_check_acceptance.py test_check_acceptance_verify.py` in the acceptance directory: **20 original tests passed, eight independent tests failed**. The failures are ordinary assertions against the acceptance requirements; none were marked as expected failures.
- `pytest -q RAG/CODE/tests/test_ingestion.py RAG/CODE/tests/test_pdf_clause_sections.py`: **32 passed** in the verifier worktree. The candidate full suite also exercised these files.

**Open issues:** the checker false passes, guessable multi-hop fixtures, lost citation bindings and correction-stage outage handling. The recorded answers, exact PDF clause and published scoreboard remain reproducible from the supplied artifacts. Live execution remains unverified.
