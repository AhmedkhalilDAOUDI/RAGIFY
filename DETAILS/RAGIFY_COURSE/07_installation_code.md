# Leçon 7 — Installation et visite du code

## Intuition

Le jury peut demander « montrez-moi où se fait X ». Il faut savoir aller du concept au fichier en moins d'une minute. Cette leçon donne la carte du dépôt et les commandes réelles.

## Ce qu'il faut sur la machine

| Besoin | Pourquoi | Vérifier |
|---|---|---|
| `uv` | installe un environnement Python isolé à la volée (`uv run --no-project --with …`) | `uv --version` |
| Docker (Colima ou Docker Desktop) | Neo4j tourne dans un conteneur | `docker ps` |
| Une clé NVIDIA NIM | tous les modèles sont hébergés | dans `.env` à la racine, **jamais** affichée ni versionnée |
| Node | tests de l'interface | `node --version` |

Le fichier `.env.example` liste les variables sans valeurs : `NVIDIA_API_KEY`, `NVIDIA_BASE_URL`, `NVIDIA_RERANKING_URL`, `NVIDIA_CV_URL`, `NVIDIA_LLM_MODEL`, `NVIDIA_EMBEDDING_MODEL`, `NVIDIA_RERANKING_MODEL`, `NVIDIA_OCR_MODEL`, `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`, `NVIDIA_EXTRACTION_MODEL`, `RAGIFY_BUILD_GRAPH`. Copier ce fichier en `.env` et le remplir soi-même.

## Commandes

Démarrer Neo4j (depuis la racine du dépôt) :

```bash
docker compose --env-file .env -f RAG/CODE/configs/docker-compose.yml up -d
```

Lancer l'API et l'interface sur http://127.0.0.1:8000 :

```bash
RAG/CODE/scripts/serve.sh
```

Tests Python (les tests d'intégration sont sautés sans base Neo4j de test) :

```bash
RAG/CODE/scripts/test.sh -q
```

Tests de l'interface :

```bash
node --test RAG/CODE/frontend/tests/*.test.mjs
```

Fil rouge du cours (aucune clé, aucune base) :

```bash
DETAILS/RAGIFY_COURSE/labs/run.sh
```

Le conteneur Neo4j est dimensionné pour la machine de 8 Go : 512 Mo de tas, 256 Mo de cache de pages, 1 200 Mo au plus pour le conteneur, ports ouverts sur `127.0.0.1` seulement (`RAG/CODE/configs/docker-compose.yml`).

## Carte du dépôt (`RAG/CODE/`)

| Dossier | Rôle | Fichiers clés (leçon) |
|---|---|---|
| `ingestion/` | validation, lecture PDF/Word/Markdown/texte, OCR conditionnel | `validation.py:83`, `parsers.py:22`, `pipeline.py:13` (1) |
| `preprocessing/` | normalisation, découpage | `normalize.py:7`, `strategies.py:83` (1) |
| `retrieval/` | tokenisation, BM25, fusion, stockage Neo4j, index vectoriel, graphe, indexation | `tokenize.py:24`, `bm25.py:17`, `fusion.py:21`, `store.py:155`, `graph_store.py:134`, `indexing.py:40` (2–5) |
| `graph/` | extraction des entités et relations | `extraction.py:88` (5) |
| `generation/` | contexte, invites, génération, citations | `context.py:50`, `prompts.py:9`, `generate.py:59`, `citations.py:73` (6) |
| `pipeline/` | orchestration LangGraph, modes, sélection finale | `contracts.py:14` (`MODES`), `service.py:77` (`RagPipeline`), `:254` (`_select`), `:301` (`query`) (4–6) |
| `backend/nim/` | client des modèles hébergés : plongements, reclassement, chat, OCR | `client.py:152`, `:187`, `:211`, `:238` |
| `backend/api/` | FastAPI : routes, limites, seau à jetons | `app.py:27` (`create_app`), `settings.py`, `ratelimit.py` |
| `backend/main.py` | assemble tout ; `build_app` sert aussi l'interface | `main.py:44` |
| `evaluation/` | MultiHop-RAG, construction de l'index, exécution, métriques, statistiques, juge | `run.py`, `report.py`, `metrics.py`, `stats.py`, `judge.py` (8) |
| `frontend/` | HTML/CSS/JS sans framework | `index.html`, `js/*.mjs` |
| `tests/` | tests unitaires et d'intégration | `test_*.py` |

## Le trajet d'une question, fichier par fichier

1. `POST /api/query` ou `/api/query/stream` (`backend/api/app.py:120`, `:124`) : limite de 4 000 caractères, seau à jetons (capacité 20, recharge 10 par minute).
2. `RagPipeline.query` (`pipeline/service.py:301`), puis `retrieve` : le graphe LangGraph lance `_dense` et `_sparse` en parallèle, puis `_fuse`, puis `_expand` et `_rerank` selon le mode.
3. `_select` : top_k passages, avec les places réservées au graphe en mode `graphrag`.
4. `generation/generate.py` : `build_context`, `grounded_messages`, appel du modèle, `parse_citations`.
5. Réponse JSON ou flux SSE (événements `retrieved`, `delta`, `reset`, `final`).

## Les routes (branche `main`)

| Route | Rôle |
|---|---|
| `POST /api/documents`, `GET /api/documents`, `DELETE /api/documents/{doc_id}` | importer, lister, supprimer |
| `POST /api/query`, `POST /api/query/stream` | question, réponse complète ou diffusée |
| `GET /api/graph`, `GET /api/graph/entities/{ekey}` | vue du graphe, détail d'une entité |
| `GET /api/health` | santé du service |

Sur `main`, il n'y a pas de connexion : un seul propriétaire local (`ApiSettings.owner_id`), et le seau à jetons est indexé par adresse du client. Sur `d07fe38` (dépôt public), il y a en plus `POST /api/auth/login`, `POST /api/auth/logout`, `GET /api/auth/me`, des comptes créés par une commande d'administration, et un seau par utilisateur.

## Réglages par défaut (à connaître par cœur)

| Réglage | Valeur | Où |
|---|---|---|
| Découpage | `structure`, 1 200 caractères, chevauchement 150 | `retrieval/indexing.py:14-16` |
| Sources / candidats | top_k 8, 40 candidats par recherche (max 200) | `pipeline/contracts.py:22-32` |
| BM25 | k₁ 1,2 · b 0,75 · mots vides gardés | `retrieval/bm25.py:20-21` |
| RRF | k 60, poids égaux | `pipeline/service.py:41-46` |
| Reclassement | 40 candidats | `pipeline/service.py:41-46` |
| Graphe | 5 entrées, 10 atteints, 2 places réservées ; poids 1,0 / 0,5 ; ln(2 + df) | `pipeline/service.py:44-46`, `retrieval/graph_store.py:15-21` |
| Contexte | 4 096 tokens, 4 caractères par token | `generation/generate.py:15-19`, `context.py:42` |
| Génération | 1 024 puis 2 048 tokens | `generation/generate.py:15-19` |
| Extraction | 4 096 puis 8 192 tokens | `backend/main.py:37` |
| Import | 25 Mo, 500 pages PDF, OCR sous 10 caractères | `ingestion/validation.py`, `parsers.py:39` |

## Exercice

1. Où est décidé l'ordre `dense ∥ sparse → fuse → (graph) → rerank` ?
2. Un utilisateur dit que le mode GraphRAG renvoie une erreur 409. Que vérifiez-vous ?
3. Quelle commande lance les tests sans toucher à l'index existant ?

## Solution

1. Dans `RagPipeline._build_graph`, `pipeline/service.py` (vers les lignes 157-171) : deux arêtes depuis `START`, une arête jointe vers `fuse`, une arête conditionnelle selon le mode.
2. Un mode qui ne peut pas tourner renvoie 409 (`ModeUnavailable`, `pipeline/contracts.py`). Pour GraphRAG : l'index du graphe est-il configuré (`GraphIndexMissing`) ? L'extraction est-elle activée (`RAGIFY_BUILD_GRAPH`) ? Le graphe de ses documents est-il construit ?
3. `RAG/CODE/scripts/test.sh -q`. Les tests unitaires remplacent les modèles par des réponses HTTP simulées. Les tests d'intégration n'utilisent que des étiquettes Neo4j de test et ne tournent que si une base de test est fournie. Ils ne touchent jamais à l'index d'évaluation.
