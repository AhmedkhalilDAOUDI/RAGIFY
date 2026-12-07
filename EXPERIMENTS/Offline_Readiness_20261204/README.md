# RAGIFY: offline benchmark-readiness follow-up, 4 December 2026

Status: the attached source patch was tested on an isolated plain-file copy of the Mac checkout, then applied locally without staging. See the local application update below. The reports and defense deck were not edited.

## What the historical checkpoint says

There are 1,166 recorded attempts and 609 unique document URLs, all matching the recorded document IDs. Taking the latest complete row per URL yields 358 marked done and 251 failed. Six of the failures are duplicate attempts. These are historical records from before corrected status classification, not current Neo4j counts or performance results. The Mac’s usual Bolt socket is an SSH tunnel rather than a local Neo4j process. No request was sent through it.

The patch adds a standalone planner that reads the checkpoint and prints a deterministic capped batch of candidates to recheck. It never starts an index or calls a provider. Its checkpoint digest identifies the exact historical input. Replanning from the same checkpoint returns the same set; regenerating from a newer confirmed checkpoint excludes newly done candidates. Historical “done” documents must still be checked against corrected state before C6.

The offline inventory command from RAG/CODE is:

    python -m evaluation.graph_retry_plan --index ../../EXPERIMENTS/results/index_mhrag --limit 25

The planner is read-only and does not execute retries. The separate index-driver guard below protects config and map on future retries. For the actual resumable hosted job, freeze input hashes and model settings, validate live state, then run small batches with an append-only log, an explicit cost stop and no full benchmark until coverage has been verified. The overnight work did not run the hosted phase.

## Best retrieval condition versus C1

The frozen protocol calls for a best-grounded-versus-C1 accuracy contrast but does not define exactly how to choose “best”. The proposed clarification selects among all five grounded conditions on the complete answerable development retrieval split only. It ranks Recall@8 first, nDCG@8 second and uses the fixed C2–C6 ordering on exact ties. It requires the same dataset, index identity as recorded by its configured path and graph totals, models, pipeline and candidate budget in development and generation. It records the SHA-256 of the selected dev config and raw data. It uses no held-out score to choose a winner. These checks do not prove that two provider runs used unchanged graph contents: the experiment should capture an immutable graph snapshot or independently verify its contents when run.

Pass the approved development run explicitly to the held-out report with `--dev-retrieval-run`. Otherwise, the report labels the C1 contrast not run. C1 has no sources, so the contrast is presented on answer accuracy, not citation metrics. The original frozen protocol was not edited. Get the selection clarification agreed before viewing held-out outputs.

## Verified behavior and limits

The existing evaluator tests confirm that a technical generation failure is not a correct abstention. The patch additionally requires exactly one valid extraction outcome per expected passage before declaring a document complete. Missing, invalid, duplicated and foreign outcomes cannot qualify. Valid empty outcomes can qualify. Good prior facts are kept when a retry fails.

Results on the isolated Python suite: 147 passed, 13 skipped (including live integration), and 17 upstream dependency deprecation warnings. The CLI retry independently verified a baseline of 144 passed, 13 skipped and did not modify the project. These software tests are not a comparative benchmark. No graph benefit, public deployment, or current full-index readiness was established.


## Local application update

The offline readiness patch and the index checkpoint guard are applied to the Mac working tree only. They are not staged, committed, pushed, or deployed. Neither academic report nor the defense deck was changed.

The new index driver checks its pinned dataset, source, settings and document map before opening Neo4j or creating an inference client. The matching checkpoint keeps its original metadata and appends attempts under an exclusive process lock. One terminal provider or database error is written to the checkpoint before the driver stops; the row does not copy provider exception text. Reusing the same output directory requires the same settings. A malformed or incomplete checkpoint fails closed. The historical evaluation directory predates the pinning contract. Keep it intact and use a new output directory if a corrected indexing run is later approved.

No live resume was executed. Before any comparative run, independently confirm corrected graph coverage and a consistent graph snapshot; an old completed flag or a matching Neo4j connection setting alone cannot establish either. The original method choice awaits approval before held-out results are consulted.

