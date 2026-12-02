# Evaluation datasets: provenance and licences

Raw data is not redistributed: `EXPERIMENTS/data/` is gitignored. Re-download with the commands below.

## MultiHop-RAG (primary)
- Source: Hugging Face `yixuantt/MultiHopRAG`, revision `71ac0d0bd1f951d2d6b70311f7d2ae404e1ffa82` (last modified 2024-01-30).
  Paper: Tang & Yang, "MultiHop-RAG: Benchmarking Retrieval-Augmented Generation for Multi-Hop Queries", arXiv:2401.15391 (COLM 2024).
- Licence: ODC-BY 1.0 (GitHub README "License" section; Hugging Face metadata `license:odc-by`). Attribution required; the
  report cites the paper and states that the evaluation corpus is a public news-article benchmark.
- Downloaded 2026-12-02 (student's approval) to `EXPERIMENTS/data/multihop-rag/`:
  | File | Bytes | SHA-256 |
  |---|---|---|
  | corpus.json | 6,785,567 | 20b61b5ab84de84a927420c5d265b7ec8d859ae49980699958a787ade9e4d28f |
  | MultiHopRAG.json | 5,171,312 | 03cfb4926461f868684903aadc8024447bdda5bb3f6804741424cce338515bff |
  ```
  R=71ac0d0bd1f951d2d6b70311f7d2ae404e1ffa82
  for f in corpus.json MultiHopRAG.json; do curl -sSfL -o EXPERIMENTS/data/multihop-rag/$f \
    https://huggingface.co/datasets/yixuantt/MultiHopRAG/resolve/$R/$f; done
  ```
- Profile (measured): 609 English news articles (fields title, body, source, published_at, author, category, url;
  body 4,770-71,034 characters, median 7,836, total 6.30 M). 2,556 queries: 856 comparison, 816 inference,
  583 temporal, 301 null (answer "Insufficient information.", no evidence). Gold evidence: 0-4 articles per query with a
  supporting fact; all 6,084 evidence references resolve to corpus articles (by URL and title). Answers are short
  (entity names, yes/no, dates).
- Why this dataset: a closed document corpus (the setting RAGIFY serves), multi-hop questions whose evidence spans 2-4
  documents (where graph expansion could matter), gold evidence for retrieval metrics, short reference answers for
  correctness, and null queries for abstention. Considered and not used as primary: HotpotQA (CC BY-SA 4.0; per-question
  Wikipedia paragraph sets rather than one corpus) and 2WikiMultihopQA (Apache-2.0 per repository sidebar; same
  per-question structure). Either can be added as a secondary set later.
- Privacy: articles are public news; sending them to NVIDIA-hosted inference for embedding/extraction is acceptable.
  Evaluation data lives under separate Neo4j labels (`Eval*`), never mixed with user documents.
