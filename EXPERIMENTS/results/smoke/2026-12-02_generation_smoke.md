# Generation smoke check (illustrative, not an experiment)

Date: 2026-12-02. Model: NIM chat model configured as NVIDIA_LLM_MODEL (nemotron-3.5-super-vl-120b-a12b). Two hand-written candidate passages (BM25 defaults k1 = 1.2, b = 0.75; RRF k = 60). Question: "What default values do BM25 and RRF use?"

- Non-streaming `answer`: both sentences cited ([1], [2]), citation coverage 1.0, chunk ids mapped to c1, c2, no invalid numbers. Before review round 1 the sentence splitter broke on decimals and reported 0.5 for an equivalent answer.
- Streaming `answer_stream`: 11 deltas, first delta after 1.15 s, total 1.47 s, same text, coverage 1.0, 127 reasoning tokens, no StreamReset.

Single run, n = 2 passages; latency depends on the hosted endpoint load. Not used as evidence for any research question.
