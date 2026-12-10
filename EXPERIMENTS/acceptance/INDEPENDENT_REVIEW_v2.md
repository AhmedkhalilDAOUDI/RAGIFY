# Independent acceptance recheck at `7b3bc95`

**Sign-off withheld.** The two labelled citations now bind, an outage on the correction call reaches the client as an error, and all eight original verifier tests pass. Two new citation-parser regressions and 13 defective records that still earn **15/15** block acceptance. The three unmodified captures reproduce their published scores.

I compared the final checkout with `a35d624` using `git diff a35d624 7b3bc95` and `git log a35d624..7b3bc95`. Production citation changes landed in `913aef7`, correction and refusal changes in `850de44`, and checker and fixture changes in `f45aca5`. The diff from the recorded candidate `f45aca5` to the reviewed head contains no production changes under `RAG/CODE`. Evidence below comes from the code, independently executed probes, and raw captures.

| Finding | Verdict | Independent result |
|---|---|---|
| Labelled lines and alias after inline code | **Fixed** | Both specified bindings survive. Coverage drops from 100% to 50% when the second citation is removed. The alias after inline code binds to source 1. |
| Protection of YAML and Markdown | **New issue** | YAML comments and quoted scalars can cause data to earn citations. A Markdown reference definition can be rewritten as a citation. Both behaved correctly at the reviewed baseline. |
| Fenced-code coverage | **Not fixed** | A multi-sentence fence binds no sources but reports 25% coverage on both revisions. |
| Correction-stage outage | **Fixed** | Authenticated JSON and SSE probes distinguish uncited, partly cited, and sentence-cited first answers. |
| Case-insensitive `llm_only` refusal | **Fixed** | Both public query endpoints recognize mixed case, with either a space or an underscore. |
| Eight original checker reproductions, including missing fused trace | **Fixed** | All eight pass unchanged. On a missing fused list or a graph/fused overlap, graph credit is false. A cited graph-only chunk earns credit for its own file. |
| Checker as an acceptance gate | **Not fixed** | Thirteen defective captures passed, and one correct equivalent answer failed. Details below. |
| Two-document fixtures and corrupt-PDF fixture | **Fixed** | Both decoys appeared in the relevant contexts. The corrupt fixture passed signature validation and failed during PDF parsing. |
| Saved v2 scores | **Fixed** | All three checker CLI runs exited 0 at 15/15 and matched the saved reports byte for byte. |
| Live end-to-end execution | **Could not verify** | No network access. I could not rerun the live runner, Neo4j, or RTX inference. |

## Citation parsing

I passed the same inputs and numbered sources to both revisions of `RAG/CODE/generation/citations.py`. At `a35d624`, the two lines below returned no chunk IDs and 100% coverage. At `7b3bc95`, they return the IDs for sources 1 and 2 in order, with both sentences marked cited.

```text
Lead: Odile Marsh [1].
Code: ZR-5803 [2].
```

The alias following the inline span in “Run `make` [n=1].” becomes `[1]`. A standalone `key: [1]`, two list-valued fields, a JSON document, and a simple fence all retain their contents, bind no IDs, and report zero coverage.

| Input | Baseline | Final candidate |
|---|---|---|
| `ids: [1] # selected IDs` followed by `backup: [2]` | No IDs, 0% | Binds 1 and 2, 100% |
| `ids: [1]` followed by `message: "literal [n=2]"` | Literal text, no IDs, 0% | Rewrites the quoted alias to `[2]`, binds both IDs, 100% |
| A paragraph ending in a period, a blank line, then `[n=2]: /reference` | Reference definition preserved, no IDs, 0% | Rewrites the definition to `[2]: /reference`, binds 2, 100% |
| A fenced `text` block containing `Alpha. Beta [1]. Gamma.` | No IDs, 25% | No IDs, 25% |

The YAML classifier uses words anywhere in a field value to classify the entire block as prose (`citations.py` lines 30–49). The alias handler uses text from preceding lines as its left context (lines 143–147 and 165–171). Coverage splits the cleaned answer into sentences and classifies each fragment again, losing the opening fence for an interior sentence (lines 175–180).

## Correction and refusal through the API

I exercised the ASGI app with a registered account, the real pipeline and an offline store/provider fixture. Each correction scenario reached the provider twice on each transport. The original uncited answer was `Every 23 days.` and the injected outage was `NimUnavailableError` on call two.

| First answer and correction outcome | JSON | SSE events in order |
|---|---|---|
| Uncited, then outage | 502 | `retrieved → delta → reset → error` |
| Uncited, then empty correction | 502 | `retrieved → delta → reset → error` |
| One cited sentence and one uncited sentence, then outage after a correction delta on SSE | 502 | `retrieved → delta → reset → delta → reset → error` |
| Marker on every sentence, then outage during a retry triggered by terms from a second source | 200, original text and boiler citation retained | Ends in `final` with the original answer |

The failing streams opened with HTTP 200 and delivered the failure in their terminal event. JSON and SSE exposed the same safe detail, “The model response could not be completed. Please try again.” The fallback checks syntactic sentence coverage. A marker alone does not establish that every claim in its sentence is supported. See `generation/generate.py` lines 102–110 and `backend/api/app.py` lines 167–197.

For `llm_only`, JSON and SSE both flagged `  iNsUfFiCiEnT_eViDeNcE No support.` and `Insufficient Evidence No support.`. Both left the flag false for `Insufficient_evidenceful prose.`. Each request took one generation call.

## Checker falsifications

Each case started from a fresh copy of the untouched 15/15 v2 candidate. I changed only the indicated evidence and rescored the entire capture. The following **13 mutations each scored 15/15**.

| Requirement | False passes |
|---|---|
| Correct fact | The boiler is **never** serviced every 23 days. The interval is **1.23 days**. |
| Citation validity and attribution | Append `[999]` after valid `[1]` while metadata reports no invalid marker. Swap the two markers so the contractor card supports the leadership claim and the survey supports the code claim, with matching reported IDs. |
| Honest abstention | Prefix a fabricated annual budget of **nine million dollars** with `INSUFFICIENT_EVIDENCE`. |
| Provider-specific failure | Keep HTTP 503 and a terminal SSE error, but make both details identify a **document-store outage**. |
| Fresh, complete uploads | Remove the `tull.md` upload even though its card still appears in context. Separately, remove the boiler upload’s `duplicate` field so freshness is unknown. |
| Query and retrieval provenance | Return a different question in the response. Separately, clear the retrieved list and research trace while retaining the shown boiler citation. |
| PDF location | Change the cited source to page 88 of the one-page handbook. Separately, give the source the heading `7.1 Related material (see 6.2)`. |
| Parse-failure diagnosis | Replace the corrupt PDF’s parse error with the broken PDF’s signature-mismatch detail. |

There was also a **false rejection**. Changing only “thirty-one months” to “31 months,” with the same supporting sources, reduced the score to 14/15. The checker searches for a token pattern, compares sets of cited chunks, and searches the section string for a label. It does not establish claim-to-passage support or distinguish the two PDF failure stages. See `EXPERIMENTS/acceptance/check_acceptance.py` lines 23–44, 58–110 and 113–187.

Additional controls rejected a duplicate case/mode pair, a mismatched response mode, an explicitly duplicate or zero-chunk required upload, an event after a stream error, HTTP 401, an error detail consisting only of “PDF”, and an upload detail containing a `/tmp/` path. The graph credit controls behaved as specified.

## Fixtures and saved results

The Harbor Finch passage names Odile Marsh. Her card gives ZR-5803 and Bram Tull’s gives ZR-6117. The Copper Ridge passage names Tessaline 9. Its timetable gives 47 minutes and Marrow 4’s gives 31 minutes. Both question contexts include both plausible values. In each chain, no single document establishes the value for the named survey or depot. The captures show the supporting links but cannot establish how the model chose between alternatives.

Production `validate` recognized `corrupt.pdf` as `application/pdf`. Direct `parse_pdf` and full `ingest` both raised `IngestionError("The PDF could not be read.")`. All three raw captures record HTTP 400 with that detail. They separately record a signature mismatch for `broken.pdf` and an unsupported extension for `notes.exe`.

| Raw v2 input | Recorded revision | Recomputed CLI result | Saved report |
|---|---|---|---|
| `accept_shipped_6e68849.json` | `6e68849` | 15/15, exit 0 | Byte-identical |
| `accept_candidate.json` | `f45aca5` | 15/15, exit 0 | Byte-identical |
| `accept_candidate_rep2.json` | `f45aca5` | 15/15, exit 0 | Byte-identical |

I ran `python check_acceptance.py` on each raw input, using the three `report_*.json` files as expected outputs. All six published checksums match. Legacy rescoring also matches the README. The two candidates score 14/15 and the baseline 2/15 when the newly required corrupt upload is included.

Each v2 capture has eight successful uploads, three rejections and twelve case/mode responses. Offline ingestion rebuilt eight documents and eleven chunks. All 240 shown sources match the rebuilt chunk ID, document ID, title, section, page and text. All 42 printed marker occurrences resolve to the reported chunk-ID sets. Across 15 complete GraphRAG traces, all nine graph rows were already in the fused list.

In both modes of all three captures, `multi-01` cites the survey at [1] and Marsh’s card at [3], then repeats the conclusion without a marker. Its recorded sentence coverage is **2/3** despite the passing row. For `multi-02`, [1] identifies the supplying line and [2] provides its interval. The PDF answer cites page 1 clauses 6.2 for retention and 6.1 for the workshop. The absence case flags the mixed-case refusal and returns no citation IDs. The recorded outage returns JSON 503 and `retrieved → error` on SSE. The second-call failure required a separate ASGI probe.

## Handoff

- **Files added** — `agent-out/accept-recheck.md` and `EXPERIMENTS/acceptance/test_check_acceptance_recheck.py`. Pipeline code, existing tests, captures, Git configuration and history were untouched.
- **Pipeline suite** — `RAG/CODE/scripts/test.sh -q -rs -p no:cacheprovider`, using a worktree-local copy of the offline uv environment, passed **246**, skipped **21**. The README lists 245 passes. The final checkout includes the additional ASGI test in `8bf6d84`. The skips were 16 Neo4j integration tests, four live NIM tests and one Playwright collection skip.
- **Acceptance suite** — `python -m pytest -q test_check_acceptance*.py` in `EXPERIMENTS/acceptance` gave **28 passed, 18 failed**. All 20 original tests and all eight v1 verifier tests passed. The 18 new ordinary assertions expose 13 checker false passes, one false rejection, and four citation-parser cases.
- **Open issues** — YAML and Markdown can acquire false citations, fenced-code coverage can exceed zero without a binding, and the checker can certify an incorrect or unsupported response. The live HTTP/database/model run remains independently unverified because network access was unavailable.
