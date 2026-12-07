# RAGIFY retrieval demo: a fictional quality incident

Alder Lantern Works, its people, and its records are fictional. This folder includes original local procedure and incident records, **not ISO 9001 text**, an ISO interpretation, or a compliance claim. It is separate from the frozen thesis benchmark and does not modify its results.

## Reproduce

From this directory, using the existing RAGIFY Python dependencies:

```sh
env -i HOME="$HOME" PATH="$PATH" python3 -I -B demo.py
```

The script blocks network hooks, uses production RAGIFY Markdown ingestion, structure chunking and BM25, and ranks up to three chunks per prompt. It displays retrieved excerpts with filename citations. It does not use expected evidence to rank, generate an answer, start an application, or connect to Neo4j/NVIDIA.

## Two-minute demonstration

1. Run the script and find **D3**. Compare the older visual-only SOP with the current gauge-check procedure; open both named sources.
2. Find **D5**. Open `CA41_action.md` to show what the team changed, then `EV41_closure.md` to show the later closure decision and its limited verification window. A corrective action record does not establish that it worked.
3. Find **D7**. The corpus contains no spectrophotometer material. The script reports no lexical match and offers no answer. It does not infer that a nonzero lexical match guarantees answerability.

Observed: six documents and six chunks; all labeled evidence was present in the top three for all six hand-authored answerable prompts. The deliberately out-of-vocabulary seventh prompt produced no retrieval. This tiny, easy corpus is a demonstration of provenance and document changes, not a general retrieval-quality or abstention estimate; it measures neither graph benefit nor answer accuracy.
