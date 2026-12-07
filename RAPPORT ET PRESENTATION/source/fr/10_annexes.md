# Annexes

## Annexe A : Paramètres de configuration

Table: Paramètres par défaut du système | tab-params
| Paramètre | Valeur |
|---|---|
| Mode par défaut | GraphRAG |
| Sources transmises au générateur (top_k) | 8 (entre 1 et le nombre de candidats) |
| Candidats par recherche | 40 (au plus 200) |
| Découpage | structurel, 1 200 caractères, chevauchement de 150 |
| BM25 | k₁ = 1,2, b = 0,75 |
| Fusion | RRF, k = 60, poids égaux |
| Profondeur de reclassement | 40 |
| Graphe : passages d’entrée, passages atteints au plus, emplacements réservés | 5, 10, 2 (au plus la moitié des sources) |
| Graphe : poids d’une entité directe / voisine | 1,0 / 0,5, divisé par ln(2 + nombre de passages de l’entité) |
| Extraction : entités et relations par passage | 20 au plus |
| Budget de contexte | 4 096 jetons (un jeton pour quatre caractères) |
| Jetons de sortie du générateur | 1 024, puis 2 048 en cas de troncature ; 2 048 d’emblée en mode LLM seul |
| Jetons de sortie de l’extraction | 4 096, puis 8 192 en cas de troncature |
| Taille d’import | 25 Mo ; 500 pages par PDF |
| Seuil d’OCR | moins de 10 caractères de texte sur la page |
| Longueur d’une question | 4 000 caractères |
| Limitation de débit | seau à jetons de capacité 20, recharge de 10 par minute |
| Lots de plongements | 32 textes |

## Annexe B : Modèles hébergés

Table: Modèles NVIDIA NIM utilisés | tab-models
| Rôle | Identifiant |
|---|---|
| Plongements (2 048 dimensions) | `nvidia/nemotron-3.5-embed-1b` |
| Reclassement | `nvidia/nemotron-3.5-rerank-1b` |
| Génération | `nvidia/nemotron-3.5-super-vl-120b-a12b` |
| Extraction du graphe | `nvidia/nemotron-3.5-bolt-e4b` |
| OCR | `nvidia/nemotron-ocr-v1` |

## Annexe C : Organisation du code

Table: Organisation du dépôt (dossier RAG/CODE) | tab-tree
| Dossier | Contenu |
|---|---|
| `backend/` | Application FastAPI, routes de l’API, client NIM, gestion des utilisateurs |
| `ingestion/` | Validation et lecture des fichiers, OCR |
| `preprocessing/` | Normalisation et stratégies de découpage |
| `retrieval/` | Recherche dense, BM25, fusion et reclassement |
| `graph/` | Extraction, validation, stockage et parcours du graphe |
| `generation/` | Construction du contexte, invites, génération et citations |
| `pipeline/` | Pipelines d’indexation et d’interrogation (LangGraph) |
| `evaluation/` | Chargement du jeu de données, exécution des conditions, métriques et statistiques |
| `frontend/` | Interface web |
| `configs/`, `scripts/` | Configuration et scripts de lancement |
| `tests/` | Tests unitaires et d’intégration |
