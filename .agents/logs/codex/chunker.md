# Codex result: chunker

## Codex final message
Implemented the offset-preserving chunker and tests for split priority, overlap, validation, long words, and French text.

## Handoff

Files changed: [chunking.py](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/chunker/src/ragify/chunking.py), [test_chunking.py](/Users/khalildaoudi/Desktop/RAGIFY/.worktrees/chunker/tests/test_chunking.py)  
Tests run: `PYTHONPATH=src /opt/anaconda3/bin/python -m pytest tests/test_chunking.py -q` → **5 passed**. Python compilation and `git diff --check` passed.  
Open issues: The exact requested command could not run because the default `python3` has no `pytest`; the installed Anaconda Python ran the same tests successfully.

Skipped package and project configuration files because they belong to another task.

Codex session ID: 01a2372d-15ed-7a42-8c6e-4ac4892e24be
Resume in Codex: codex resume 01a2372d-15ed-7a42-8c6e-4ac4892e24be

## Diff vs main
```diff
 src/ragify/chunking.py | 62 ++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_chunking.py | 59 +++++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 121 insertions(+)
diff --git a/src/ragify/chunking.py b/src/ragify/chunking.py
new file mode 100644
index 0000000..c48b554
--- /dev/null
+++ b/src/ragify/chunking.py
@@ -0,0 +1,62 @@
+"""Split source text into offset-preserving chunks."""
+
+from dataclasses import dataclass
+import re
+
+
+@dataclass(frozen=True)
+class Chunk:
+    text: str
+    index: int
+    start: int
+    end: int
+    source: str | None = None
+
+
+_BREAKS = (
+    re.compile(r"(?:\r?\n[^\S\r\n]*){2,}"),
+    re.compile(r"(?<=[.!?])\s+"),
+    re.compile(r"\s+"),
+)
+_WORD_START = re.compile(r"(?<!\S)\S")
+
+
+def chunk_text(
+    text: str, max_chars: int = 1200, overlap: int = 150, source: str | None = None
+) -> list[Chunk]:
+    """Return ordered chunks whose offsets refer to the unmodified input."""
+    if max_chars <= 0 or overlap < 0 or overlap >= max_chars:
+        raise ValueError("require max_chars > 0 and 0 <= overlap < max_chars")
+    if not text.strip():
+        return []
+
+    chunks: list[Chunk] = []
+    covered = 0
+    while covered < len(text):
+        start = covered
+        if overlap:
+            starts = list(_WORD_START.finditer(text, max(0, covered - overlap), covered))
+            if starts:
+                start = starts[0].start()
+
+        for candidate in (start, covered) if start != covered else (covered,):
+            limit = min(candidate + max_chars, len(text))
+            if limit == len(text):
+                start, end = candidate, limit
+                break
+            end = None
+            for pattern in _BREAKS:
+                for match in pattern.finditer(text, candidate, limit):
+                    if match.end() > covered:
+                        end = match.end()
+                if end is not None:
+                    break
+            if end is not None:
+                start = candidate
+                break
+        else:
+            start, end = covered, min(covered + max_chars, len(text))
+
+        chunks.append(Chunk(text[start:end], len(chunks), start, end, source))
+        covered = end
+    return chunks
diff --git a/tests/test_chunking.py b/tests/test_chunking.py
new file mode 100644
index 0000000..5dd0f6b
--- /dev/null
+++ b/tests/test_chunking.py
@@ -0,0 +1,59 @@
+from dataclasses import FrozenInstanceError
+
+import pytest
+
+from ragify.chunking import Chunk, chunk_text
+
+
+def test_empty_and_invalid_arguments():
+    assert chunk_text("") == []
+    assert chunk_text(" \n\t ") == []
+    for max_chars, overlap in ((0, 0), (-1, 0), (10, -1), (10, 10), (10, 11)):
+        with pytest.raises(ValueError):
+            chunk_text("hello", max_chars, overlap)
+    with pytest.raises(ValueError):
+        chunk_text("", 0, 0)
+
+
+def test_chunk_fields_offsets_and_french_text():
+    text = "Élève à l'école. Café crème ! Voilà la réponse ?\n\nDeuxième paragraphe."
+    chunks = chunk_text(text, max_chars=30, overlap=5, source="mémoire.txt")
+    assert chunks
+    assert chunks[0].start == 0
+    assert chunks[-1].end == len(text)
+    assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
+    assert all(chunk.index == i and chunk.source == "mémoire.txt" for i, chunk in enumerate(chunks))
+    assert all(len(chunk.text) <= 30 for chunk in chunks)
+    assert all(left.end >= right.start and left.end < right.end for left, right in zip(chunks, chunks[1:]))
+    with pytest.raises(FrozenInstanceError):
+        chunks[0].text = "changed"
+    assert Chunk("x", 0, 0, 1).source is None
+
+
+def test_prefers_paragraph_then_sentence_then_whitespace():
+    assert chunk_text("First. Next\n\nThird. Last", 19, 0)[0].text == "First. Next\n\n"
+    assert chunk_text("First. Next words here", 18, 0)[0].text == "First. "
+    assert chunk_text("alpha beta gamma", 11, 0)[0].text == "alpha beta "
+
+
+def test_overlap_uses_word_start_and_still_advances():
+    text = "alpha beta gamma delta epsilon"
+    chunks = chunk_text(text, 12, 5)
+    assert len(chunks) > 1
+    assert any(right.start < left.end for left, right in zip(chunks, chunks[1:]))
+    assert all(left.end - right.start <= 5 for left, right in zip(chunks, chunks[1:]))
+    assert all(right.start == 0 or text[right.start - 1].isspace() for right in chunks[1:])
+    assert all(left.end < right.end for left, right in zip(chunks, chunks[1:]))
+
+
+def test_hard_split_only_when_word_is_too_long():
+    long_word = "supercalifragilistic"
+    chunks = chunk_text(long_word, 7, 0)
+    assert [chunk.text for chunk in chunks] == ["superca", "lifragi", "listic"]
+    text = "abc defghij klm"
+    chunks = chunk_text(text, 7, 3)
+    assert all(chunk.text == text[chunk.start:chunk.end] for chunk in chunks)
+    assert all(
+        chunk.end == len(text) or text[chunk.end - 1].isspace() or text[chunk.end].isspace()
+        for chunk in chunks
+    )
```
