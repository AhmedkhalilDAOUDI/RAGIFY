# Codex result: p3-chunk

## Codex final message
Implemented fixed, recursive, and structure-aware document chunking in [strategies.py](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-chunk/RAG/CODE/preprocessing/strategies.py), with page-local offsets, section paths, deterministic IDs, and optional token-estimate sizing. Added invariant coverage in [test_strategies.py](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-chunk/RAG/CODE/tests/test_strategies.py). The required [handoff](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/p3-chunk/agent-out/p3-chunk.handoff.md) records the decisions and results.

**Tests:** 17 focused strategy and legacy chunking tests passed using `/opt/anaconda3/bin/python` (Python 3.11). Syntax checks passed.

**Open issue:** `RAG/CODE/scripts/test.sh -q` could not start because the sandbox blocks its uv cache; the Anaconda full suite cannot collect without `python-docx` and `respx`. Full-suite verification remains for the configured environment.

Codex session ID: 01a23756-9fa1-72e1-9c06-41e362d72cef
Resume in Codex: codex resume 01a23756-9fa1-72e1-9c06-41e362d72cef

## Diff vs main
```diff
 RAG/CODE/preprocessing/strategies.py | 141 +++++++++++++++++++++++++++++++++++
 RAG/CODE/tests/test_strategies.py    | 106 ++++++++++++++++++++++++++
 agent-out/p3-chunk.handoff.md        |  22 ++++++
 3 files changed, 269 insertions(+)
diff --git a/RAG/CODE/preprocessing/strategies.py b/RAG/CODE/preprocessing/strategies.py
new file mode 100644
index 0000000..d4fe7b8
--- /dev/null
+++ b/RAG/CODE/preprocessing/strategies.py
@@ -0,0 +1,141 @@
+"""Page-local chunking strategies for reproducible retrieval experiments.
+
+``length_fn`` counts sizing units; ``len`` counts characters and
+``whitespace_token_length`` gives a cheap token estimate. NIM model tokenizers
+differ, so estimated token counts must not be treated as NIM token limits.
+"""
+
+from dataclasses import dataclass
+import re
+from typing import Callable
+
+from ingestion.models import ParsedDocument
+from preprocessing.chunking import chunk_text
+
+
+@dataclass(frozen=True)
+class DocChunk:
+    chunk_id: str
+    doc_id: str
+    text: str
+    page: int | None
+    section_path: tuple[str, ...]
+    start: int
+    end: int
+    strategy: str
+    size: int
+    overlap: int
+
+
+def whitespace_token_length(text: str) -> int:
+    """Estimate tokens as whitespace-separated words; NIM tokenizers differ."""
+    return len(text.split())
+
+
+_BREAKS = (
+    re.compile(r"(?:\r?\n[^\S\r\n]*){2,}"),
+    re.compile(r"(?<=[.!?])\s+"),
+    re.compile(r"\s+"),
+)
+
+
+def _windows(text: str, size: int, overlap: int, length_fn: Callable[[str], int],
+             recursive: bool) -> list[tuple[int, int]]:
+    """Return covering ranges, assuming a monotone, nonnegative length function."""
+    ranges = []
+    covered = 0
+    while covered < len(text):
+        start = covered
+        if overlap and ranges:
+            lo, hi = ranges[-1][0], covered
+            while lo < hi:
+                mid = (lo + hi) // 2
+                if length_fn(text[mid:covered]) <= overlap:
+                    hi = mid
+                else:
+                    lo = mid + 1
+            start = lo
+        # Keep the next character beyond the old frontier, even when overlap
+        # consumes the entire size budget.
+        if length_fn(text[start:covered + 1]) > size:
+            start = covered
+        lo, hi = covered + 1, len(text)
+        if length_fn(text[start:lo]) > size:
+            raise ValueError("length_fn counts one character above size")
+        while lo < hi:
+            mid = (lo + hi + 1) // 2
+            if length_fn(text[start:mid]) <= size:
+                lo = mid
+            else:
+                hi = mid - 1
+        end = lo
+        if recursive and end < len(text):
+            for pattern in _BREAKS:
+                ends = [m.end() for m in pattern.finditer(text, start, end) if m.end() > covered]
+                if ends:
+                    end = ends[-1]
+                    break
+        ranges.append((start, end))
+        covered = end
+    return ranges
+
+
+def chunk_document(doc: ParsedDocument, strategy: str, size: int, overlap: int,
+                   length_fn: Callable[[str], int] = len) -> list[DocChunk]:
+    """Chunk each page independently; size and overlap use ``length_fn`` units.
+
+    The default counts characters. ``whitespace_token_length`` is an estimate;
+    NIM tokenizers differ. Custom length functions must be monotone on text
+    slices and count nonnegative units.
+    """
+    if strategy not in {"fixed", "recursive", "structure"}:
+        raise ValueError(f"unknown chunking strategy: {strategy}")
+    if size <= 0 or overlap < 0 or overlap >= size:
+        raise ValueError("require size > 0 and 0 <= overlap < size")
+
+    output = []
+    for page in doc.pages:
+        if not page.text.strip():
+            continue
+        sections = (
+            sorted(page.sections, key=lambda section: section.start)
+            if strategy == "structure" else []
+        )
+        regions = []
+        path: list[tuple[int, str]] = []
+        previous = 0
+        for section in sections:
+            if section.start > previous:
+                regions.append((previous, section.start, tuple(title for _, title in path)))
+            path = [(level, title) for level, title in path if level < section.level]
+            path.append((section.level, section.title))
+            previous = section.start
+        if previous < len(page.text):
+            regions.append((previous, len(page.text), tuple(title for _, title in path)))
+
+        for base, stop, section_path in regions or [(0, len(page.text), ())]:
+            fragment = page.text[base:stop]
+            if strategy == "fixed":
+                ranges = _windows(fragment, size, overlap, length_fn, False)
+            elif length_fn is len:
+                ranges = [(part.start, part.end) for part in chunk_text(fragment, size, overlap)]
+                if not ranges and fragment:
+                    ranges = _windows(fragment, size, overlap, length_fn, False)
+            else:
+                ranges = _windows(fragment, size, overlap, length_fn, True)
+            last_start = -1
+            last_end = 0
+            for start, end in ranges:
+                start += base
+                end += base
+                if last_start >= start:
+                    start = last_end
+                if start >= end:
+                    continue
+                last_start, last_end = start, end
+                output.append(DocChunk(
+                    f"{doc.doc_id[:16]}:{page.number or 0}:{start}:{strategy}:{size}:{overlap}",
+                    doc.doc_id, page.text[start:end], page.number, section_path,
+                    start, end, strategy, size, overlap,
+                ))
+    return output
diff --git a/RAG/CODE/tests/test_strategies.py b/RAG/CODE/tests/test_strategies.py
new file mode 100644
index 0000000..cda7a90
--- /dev/null
+++ b/RAG/CODE/tests/test_strategies.py
@@ -0,0 +1,106 @@
+from dataclasses import FrozenInstanceError
+
+import pytest
+
+from ingestion.models import Page, ParsedDocument, Section
+from preprocessing.chunking import chunk_text
+from preprocessing.strategies import chunk_document, whitespace_token_length
+
+
+def document(*pages):
+    return ParsedDocument("abcdef0123456789" * 4, "x.md", "text/markdown", "hash", 1,
+                          "Example", list(pages), [])
+
+
+@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
+def test_invariants_across_sizes_and_overlaps(strategy):
+    texts = [
+        "alpha beta gamma delta epsilon",
+        "First. Second!\n\nThird paragraph with more words.",
+        "a" * 37,
+        "  heading\nbody\n",
+    ]
+    for text in texts:
+        doc = document(Page(1, text, "text", []))
+        for size in (1, 2, 5, 11, 30):
+            for overlap in (0, size // 2, size - 1):
+                chunks = chunk_document(doc, strategy, size, overlap)
+                assert chunks == chunk_document(doc, strategy, size, overlap)
+                assert len({chunk.chunk_id for chunk in chunks}) == len(chunks)
+                assert chunks[0].start == 0
+                assert chunks[-1].end == len(text)
+                assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
+                assert all(len(chunk.text) <= size for chunk in chunks)
+                assert all(chunk.strategy == strategy and chunk.size == size
+                           and chunk.overlap == overlap for chunk in chunks)
+                assert all(left.end >= right.start and left.end < right.end
+                           and left.end - right.start <= overlap
+                           for left, right in zip(chunks, chunks[1:]))
+                with pytest.raises(FrozenInstanceError):
+                    chunks[0].text = "changed"
+
+
+def test_recursive_reuses_existing_behavior_and_fixed_ignores_boundaries():
+    text = "First. Next words here"
+    doc = document(Page(None, text, "text", []))
+    assert [(c.start, c.end) for c in chunk_document(doc, "recursive", 18, 0)] == [
+        (c.start, c.end) for c in chunk_text(text, 18, 0)
+    ]
+    assert chunk_document(doc, "fixed", 18, 0)[0].text == text[:18]
+
+
+def test_section_paths_and_boundaries():
+    text = "Intro\n# One\n" + "body " * 8 + "\n## Child\nchild text\n# Two\nlast"
+    first = text.index("# One")
+    child = text.index("## Child")
+    second = text.index("# Two")
+    doc = document(Page(None, text, "text", [
+        Section("One", 1, first, first + 5),
+        Section("Child", 2, child, child + 8),
+        Section("Two", 1, second, second + 5),
+    ]))
+    chunks = chunk_document(doc, "structure", 12, 3)
+    regions = [
+        (0, first, ()), (first, child, ("One",)),
+        (child, second, ("One", "Child")), (second, len(text), ("Two",)),
+    ]
+    assert all(any(c.start >= start and c.end <= end and c.section_path == path
+                   for start, end, path in regions) for c in chunks)
+    assert all(any(c.start >= start and c.end <= end and c.section_path == path
+                   for c in chunks) for start, end, path in regions)
+    assert all([c.start for c in chunks if start <= c.start < end][0] == start
+               and [c.end for c in chunks if start < c.end <= end][-1] == end
+               for start, end, _ in regions)
+    assert chunks[-1].end == len(text)
+
+
+@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
+def test_pages_and_empty_pages(strategy):
+    doc = document(Page(1, "alpha beta", "text", []), Page(2, " \n", "text", []),
+                   Page(3, "gamma delta", "ocr", []))
+    chunks = chunk_document(doc, strategy, 6, 2)
+    assert {c.page for c in chunks} == {1, 3}
+    assert len({c.chunk_id for c in chunks}) == len(chunks)
+    assert all(c.text == doc.pages[c.page - 1].text[c.start:c.end] for c in chunks)
+    assert chunks[0].chunk_id == f"{doc.doc_id[:16]}:1:0:{strategy}:6:2"
+
+
+@pytest.mark.parametrize("strategy", ["fixed", "recursive", "structure"])
+def test_whitespace_token_sizing(strategy):
+    text = "alpha beta gamma delta epsilon zeta"
+    doc = document(Page(1, text, "text", []))
+    chunks = chunk_document(doc, strategy, 3, 1, length_fn=whitespace_token_length)
+    assert chunks[0].start == 0 and chunks[-1].end == len(text)
+    assert all(c.text == text[c.start:c.end] and whitespace_token_length(c.text) <= 3
+               for c in chunks)
+    assert all(left.end >= right.start and left.end < right.end
+               and whitespace_token_length(text[right.start:left.end]) <= 1
+               for left, right in zip(chunks, chunks[1:]))
+
+
+def test_invalid_configuration():
+    doc = document(Page(1, "text", "text", []))
+    for strategy, size, overlap in [("unknown", 4, 0), ("fixed", 0, 0),
+                                    ("recursive", 2, -1), ("structure", 2, 2)]:
+        with pytest.raises(ValueError):
+            chunk_document(doc, strategy, size, overlap)
diff --git a/agent-out/p3-chunk.handoff.md b/agent-out/p3-chunk.handoff.md
new file mode 100644
index 0000000..0cd6f69
--- /dev/null
+++ b/agent-out/p3-chunk.handoff.md
@@ -0,0 +1,22 @@
+## Handoff: p3-chunk
+
+Objective / Agent / Dependencies: Implement page-local fixed, recursive, and structure-aware chunking for experiments; uses existing ingestion models and `chunk_text`.
+
+Files changed:
+- `RAG/CODE/preprocessing/strategies.py` — frozen `DocChunk`, deterministic IDs, three strategies, optional length function and whitespace-token estimate.
+- `RAG/CODE/tests/test_strategies.py` — invariant loops, section and page provenance, token sizing, configuration checks.
+- `agent-out/p3-chunk.handoff.md` — this handoff.
+
+Decisions (and alternatives rejected): Reused `chunk_text` for default recursive sizing so its existing behavior and public API remain intact. Fixed windows intentionally ignore text boundaries. Section regions start at heading offsets; heading hierarchy determines the title path. Custom length functions are assumed monotone on slices. No dependency added.
+
+Tests run:
+- `PYTHONPATH=RAG/CODE python -m pytest RAG/CODE/tests/test_strategies.py RAG/CODE/tests/test_chunking.py -q` using `/opt/anaconda3/bin/python` (Python 3.11) -> 17 passed.
+- `python -m py_compile RAG/CODE/preprocessing/strategies.py RAG/CODE/tests/test_strategies.py` -> passed.
+- `git diff --check` -> passed.
+- `RAG/CODE/scripts/test.sh -q` -> could not start: sandbox denies access to the default uv cache.
+- `UV_CACHE_DIR=/private/tmp/ragify-p3-uv-cache UV_OFFLINE=1 RAG/CODE/scripts/test.sh RAG/CODE/tests/test_strategies.py -q` -> could not resolve pytest from an empty offline cache.
+- `PYTHONPATH=RAG/CODE python -m pytest RAG/CODE/tests -q` -> collection blocked by missing `python-docx` and `respx` in Anaconda.
+
+Known limitations / open questions: The full repository suite needs a usable uv cache or an environment with the declared dependencies. Whitespace token counts are estimates and can differ from NIM tokenizers. The specified ID format assumes page numbers distinguish pages within a document, as the ingestion parsers currently provide.
+
+Next actions: Run `RAG/CODE/scripts/test.sh -q` in the configured environment, review this diff, then move this handoff into `.agents/handoffs/` before merge.
```
