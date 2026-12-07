# RAGIFY: defense rehearsal notes

**Khalil Daoudi · Executive Master Data Engineering, academic year 2025–2026 · Supervisor: Dr. Abdelali El Bouchti**

Plan: 10 minutes, plus questions. Open `Defense_Deck_EN.html` in a browser. The evidence example is fictional and built into the deck. It runs without an internet connection, an API key or a database. The walkthrough explains the implementation; it is not a recorded system experiment.

## 1 · RAGIFY (0:00–0:35)
“I wanted to build document question answering in a way that lets a user check where an answer came from. Once the evidence becomes visible, a second question is possible: does following relationships between documents actually help us retrieve better evidence?”

## 2 · The research question (0:35–1:30)
Use the two-stage question on the slide. Ask the audience to imagine two pieces of evidence that do not use the same words. “My comparison isolates the effect of graph expansion by testing it against an already-reranked hybrid baseline. I don’t have a validated comparative result yet.”

## 3 · From Documents to Cited Answers (1:30–2:45)
Follow the data flow on the slide. Before any question, upload, extract text and preserve document/page provenance for each chunk. Dense retrieval handles semantic similarity, while BM25 relies on terms. After fusion and reranking, give the generator a bounded set of passages. Show the difference between producing a citation and showing that a cited passage actually supports a claim.

## 4 · The graph may add a passage (2:45–4:00)
Use the built-in illustrative example. Document A connects Project Cedar to Nadia El Amrani. Document B gives a date but never mentions Project Cedar. The entity is the bridge. “In this prototype, expansion follows direct graph neighbors. A question can require combining evidence even though the implemented traversal is one hop.” Point to the documented provenance requirement for retained relations.

## 5 · The comparison that tests the graph (4:00–5:15)
Explain C5 and C6 before listing the other conditions. “Both use the same questions, corpus, generator, grounded prompt and maximum passage count. GraphRAG reserves some of those passages for the graph rather than adding an unlimited amount of evidence. Actual context lengths can still differ.” Clarify that the LLM-only condition uses neither the same prompt nor the same output budget, so it is a broad reference point, not the clean attribution contrast.

## 6 · How the study measures success (5:15–6:30)
Use the planned data split and metrics without giving an effect estimate. Explain why retrieval recall and answer correctness answer different questions. Mention latency and API consumption because a relevant passage is only useful if the additional work is acceptable. Explain why technical errors must be distinct from a supported abstention.

## 7 · What the tests establish (6:30–7:35)
Separate software evidence from performance evidence. “The tests show that the evaluation code can recognize a failed answer, and that an invalid extraction is no longer treated as valid empty output. They do not measure whether traversal improves evidence recall for the dataset.” Then give the one measurement: “Offline, on the development split only, BM25 alone retrieves at least one evidence article for 149 of 150 answerable questions but all of them for only 73; evidence Recall@8 is 75.11%. No answer was generated, so this says nothing about correctness, abstention or the graph.” Keep a technical failure distinct from an abstention: the scoring code never counts a failure as an abstention. State that the website design source is on GitHub, but avoid claiming a production deployment.

## 8 · Demonstration (7:35–9:05)
1. Read the question before opening either source.
2. Reveal A and mark the entity connecting the passages; A cannot establish the date.
3. Reveal B and explain the evidence chain. Then open the illustrative answer.
4. Hide B mentally: reply “The available evidence does not establish the date.” This is abstention.
5. Separate a malformed response or provider error from genuine insufficient evidence.
If you already have a local app open with a prepared public/test corpus, you can optionally repeat this trace there. Avoid opening private files or introducing a new API request merely for rehearsal. If the app is unavailable, stay in the deck. Do not present the illustrative trace as logged retrieval output.

## 9 · What remains open (9:05–10:00)
“RAGIFY gives me a common pipeline and visible evidence for comparing the methods. The open question is whether the graph adds enough value to justify its extraction cost. I would first verify the corrected index on a small sample, then use a controlled run to report accuracy and cost together.” Stop there. Do not claim that GraphRAG wins.

## Questions worth rehearsing

- **Why BM25 and embeddings?** They rank using different evidence. BM25 responds to exact or rare terms, while dense retrieval can recover paraphrases. The experiments are designed to test whether combining them helps on this corpus.
- **Why Neo4j?** Entity-to-passage relationships and direct neighbor queries fit a graph database. That design decision is independent of whether a graph improves the measured result.
- **Does a citation prove the answer is faithful?** No. It identifies a passage to inspect. Faithfulness asks whether that passage actually supports the cited claim.
- **How do you test a fair graph comparison?** Compare C6 with C5 on the same held-out questions and shared passage limit. Record the actual context and separate failed runs from abstentions.
- **Why not publish numbers now?** The completed work verifies behavior of the implementation and evaluation tooling, not the comparative research result. Graph coverage and a completed controlled evaluation are prerequisites.
- **What can make graph expansion worse?** Missing or false edges, inconsistent entity naming, and a graph-selected passage displacing stronger passage evidence within the cap.

## Sources
- RAGIFY, Final Report (EN), sections 1.6–1.7 and chapters 5–8.
- RAGIFY project repository, experiment protocol and dataset notes: https://github.com/AhmedkhalilDAOUDI/RAGIFY/tree/main/EXPERIMENTS
- Tang and Yang, *MultiHop-RAG: Benchmarking Retrieval-Augmented Generation for Multi-Hop Queries*, arXiv:2401.15391: https://arxiv.org/abs/2401.15391

