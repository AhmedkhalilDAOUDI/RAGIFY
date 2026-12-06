# PDF clause attribution: implementation status

RAGIFY's answer prompt already renders a stored section heading. The PDF parser previously returned no section metadata. This branch extracts conservative numbered headings from text PDFs, carries a compatible section across page boundaries, and starts a new section at a new heading. Inline cross-references do not change the current section. Ambiguous transitions and OCR-only pages are left unlabeled.

The synthetic tests exercise heading offsets, heading changes and continuity, stale labels, cross-references, and propagation into the prompt. The focused local suite passed 73 tests. The full backend suite was not run because required packages were unavailable in the offline environment.

The earlier 120-question comparison used fixed excerpts. It showed a higher reply rate, not independently verified accuracy, and a matching excerpt hash is not sufficient evidence that its clause label is correct. The separate eight-case probe used fixed excerpts from correctly identified clauses that omitted the requested detail; all eight were refused with and without labels. That probe was not a test of this new parser.

Before rollout, validate against a freshly ingested disposable index. An existing index does not gain section labels automatically. No private standard, case inputs, excerpts, or row-level results are included here.
