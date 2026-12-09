# RAGIFY

[Open the live RAGIFY demo](https://daoudiahmedkhalil.com/RAGIFY/) · Walkthrough, design gallery, and evaluation. Live uploads and chat are not enabled on this deployment.

Question answering over your own documents, with every answer linked to the passages it was written from.
RAGIFY indexes PDF, Word, Markdown and text files, builds a Neo4j knowledge graph of the entities and relations
they mention, and compares six retrieval strategies, from keyword search to GraphRAG.


## Evaluation at a glance

![RAGIFY evaluation: keyword, dense, and hybrid search compared on top-8 retrieval, expected-page citations, and correct refusals](docs/evaluation/evaluation-comparison.svg)

On this exploratory set, keyword search found an expected page for **24/24** answerable questions and cited one for **14/24**. All three methods correctly refused **8/8** unsupported questions. A page match does not verify answer correctness; this is not an end-to-end GraphRAG benchmark.

[Methodology and full comparison](docs/evaluation/README.md) · [Aggregate CSV](docs/evaluation/evaluation-comparison.csv)

### Clause metadata: fixed-evidence comparison

![RAGIFY clause-label comparison: 28 to 82 replies per 100 answerable questions](docs/evaluation/clause-metadata-comparison.svg)

On 120 frozen questions, adding verified clause labels raised the reply rate from **28% to 82%** on the 100 answerable cases. This measures response behavior, not answer accuracy. [See the protocol, all counts, and limitations](docs/evaluation/clause-metadata.md).

## What it does

- **Ingestion**: PDF, DOCX, MD and TXT up to 25 MB; scanned pages go through hosted OCR. Documents are split into
  passages that keep their section headings and page numbers. Duplicate uploads are detected.
- **Indexing**: passages are embedded and stored in a Neo4j vector index; a BM25 index is kept per user. A language
  model extracts entities and relations from each passage into an owner-scoped knowledge graph, with each fact
  linked to the passage that states it.
- **Six retrieval modes**: GraphRAG (hybrid search, graph expansion, reranking), hybrid with reranking, hybrid
  (reciprocal rank fusion), dense, sparse (BM25), and an LLM-only baseline.
- **Grounded answers**: the model sees only the selected passages and cites them; citations are validated and the
  answer streams over server-sent events. When the passages do not support an answer, it says so.
- **Research mode**: every ranking, score, dropped passage and timing behind an answer.
- **Web app**: accounts, document library, chat with clickable citations, an interactive knowledge-graph explorer,
  and a floating assistant on every page.
- **Evaluation harness**: MultiHop-RAG loader, resumable indexer, retrieval and generation runs, metrics and report
  (protocol in `EXPERIMENTS/PROTOCOL.md`).

All models are called through NVIDIA NIM APIs from the server; no model runs locally and no key reaches the browser.

## Layout

```
RAG/CODE/
  backend/        FastAPI app, accounts, rate limits, NIM client
  ingestion/      validation and parsing (PDF, DOCX, MD, TXT, OCR)
  preprocessing/  normalisation and chunking strategies
  retrieval/      Neo4j store, BM25, fusion, knowledge-graph store
  graph/          entity and relation extraction
  generation/     context selection, prompts, citations, streaming
  pipeline/       retrieval graph (LangGraph) and the six modes
  evaluation/     dataset loader, indexer, run and report CLIs
  frontend/       static web app (no build step)
  tests/          unit, API and Neo4j integration tests
  configs/        docker-compose for Neo4j
docs/             architecture, decisions, technology matrix
DETAILS/          technology stack, model selection, NIM model notes
EXPERIMENTS/      datasets, protocol, results
RESEARCH PAPERS/  verified bibliography
```

## Run locally

Requirements: Python 3.11+, [uv](https://docs.astral.sh/uv/), Docker (for Neo4j), an NVIDIA API key.

```bash
cp .env.example .env            # fill in the NVIDIA key and a Neo4j password
docker compose --env-file .env -f RAG/CODE/configs/docker-compose.yml up -d
RAG/CODE/scripts/serve.sh       # http://127.0.0.1:8000
```

Self-registration is off by default. Set `RAGIFY_ALLOW_REGISTRATION=true` in `.env` to create accounts from the
sign-in dialog. Other settings (session length, upload size, rate limits, allowed origins) are read from
`RAGIFY_*` variables in `RAG/CODE/backend/api/settings.py`.

## Run locally with Docker

For first-time setup, copy `.env.example` to `.env` in the repository root. Fill in the NVIDIA API key and model settings, and set `NEO4J_PASSWORD` to a password of at least eight characters.
Run `docker compose up --build -d --wait`, then open <http://127.0.0.1:8000>. Use `docker compose down` to stop the stack. Neo4j data persists in a named volume.

## Tests

```bash
RAG/CODE/scripts/test.sh                      # Python suite; Neo4j tests run when NEO4J_* is set
node --test RAG/CODE/frontend/tests/          # frontend logic
```

## Continuous integration

Every push and pull request runs the Python suite both offline from Neo4j and against a fresh Neo4j instance, runs the frontend tests on Node LTS, builds the Docker image, and scans the full Git history with Gitleaks.

## Data

Datasets are not included. MultiHop-RAG (ODC-BY) is downloaded separately; see `EXPERIMENTS/DATASETS.md`.

## Reports and evaluation

- [Academic report (English)](docs/reports/Final_Report_EN.pdf)
- [Rapport académique (français)](docs/reports/Final_Report_FR.pdf)
- [Side-by-side evaluation comparison and aggregate data](docs/evaluation/README.md)
- [Engineering walkthrough: from CRAG to clause provenance](docs/reports/RAGIFY_From_CRAG_to_Clause_Provenance.pdf)

## Deploy

Build with `docker build -f RAG/CODE/Dockerfile .` and deploy the `render.yaml` web service on Render. Set the listed unsynced environment variables in Render, using an AuraDB `neo4j+s://` URI. Registration stays disabled; create an account with `python -m backend.manage create-user` from `/app` in the running service. The web app and `/api` share one origin. This live prototype is separate from the PFE evaluation.
