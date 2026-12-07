# Cours RAGIFY — de zéro à la soutenance

Support personnel d'apprentissage. **Ce n'est pas une partie du rapport remis à l'école.** Il explique, à partir des principes, chaque brique de RAGIFY, en français avec les termes techniques anglais entre parenthèses, et renvoie au vrai code.

## Comment l'utiliser

1. Lire les leçons dans l'ordre : chacune suppose la précédente.
2. Lancer le fil rouge une fois (`labs/run.sh`, aucune clé ni base nécessaire) et garder `labs/fil_rouge_sortie.json` ouvert : les leçons citent ses sections sous la forme **(sortie §4)**.
3. Faire chaque exercice avant de lire sa solution.
4. Finir par le projet de synthèse (leçon 10) puis le jury blanc (leçon 11).

## Plan

| # | Leçon | Ce qu'on sait faire à la fin |
|---|---|---|
| 1 | [Documents, PDF, OCR, passages](01_documents_passages.md) | Expliquer comment un fichier devient des passages citables |
| 2 | [Mots-clés et BM25](02_mots_cles_bm25.md) | Calculer un score BM25 à la main et lire ses contributions |
| 3 | [Vecteurs, plongements, cosinus](03_vecteurs_cosinus.md) | Expliquer la recherche dense et ses limites |
| 4 | [Recherche hybride, RRF, reclassement](04_hybride_rrf_reclassement.md) | Fusionner deux classements et justifier le reclassement |
| 5 | [Graphe, Neo4j, multi-sauts](05_graphe_neo4j.md) | Suivre une expansion par le graphe et ses places réservées |
| 6 | [Contexte, citations, abstention](06_contexte_citations.md) | Dire ce que reçoit le modèle et comment la réponse est vérifiée |
| 7 | [Installation et visite du code](07_installation_code.md) | Lancer RAGIFY et retrouver chaque étape dans le dépôt |
| 8 | [Évaluation équitable](08_evaluation.md) | Expliquer le protocole, les métriques et le classement des réponses |
| 9 | [Interprétation et limites](09_limites.md) | Dire ce que le projet établit et ce qu'il n'établit pas |
| 10 | [Projet de synthèse reproductible](10_projet_synthese.md) | Refaire tout le chemin sur un cas modifié |
| 11 | [Jury blanc](11_jury.md) | Répondre aux questions probables de la soutenance |

## Le fil rouge

Trois petits documents Markdown dans `labs/corpus/` (une entreprise fictive) et une seule question :

> **« Qui consulter sur la base de données du projet Tournées ? »**

| Fichier | Lettre | Contenu utile |
|---|---|---|
| `annuaire_plateforme.md` | A | Sara Benali est experte Neo4j (passage A2) |
| `compte_rendu_tournees.md` | B | Le projet Tournées stocke son réseau routier dans Neo4j (passage B3) |
| `guide_securite.md` | C | Mots de passe et sauvegardes « des bases de données » (distracteurs) |

La réponse (Sara Benali) demande **deux** passages de deux documents différents : B3 dit quelle base utilise le projet, A2 dit qui en est l'experte. Aucun passage ne contient à lui seul la question et la réponse. C'est le cas que la recherche multi-sauts (*multi-hop*) et le graphe cherchent à traiter.

Les passages sont nommés A1, A2… dans l'ordre du document (lettre = fichier).

## Réel ou jouet : la règle du cours

| Réel (vraies fonctions de RAGIFY) | Jouet (étiqueté dans la sortie) |
|---|---|
| lecture et normalisation (`ingest`), découpage (`chunk_document`), tokenisation, BM25, fusion RRF, sélection finale (`RagPipeline._select`), contexte (`build_context`), invite, analyse des citations, détection de l'abstention et de l'échec technique, score d'évaluation (`generation_metrics`) | vecteurs denses à 3 axes au lieu de 2 048 dimensions ; entités du graphe écrites à la main au lieu de l'extraction par le modèle ; formule d'expansion recalculée en Python au lieu de Cypher ; scores du reclasseur ; réponses du modèle (client simulé) |

Aucun chiffre jouet n'est un résultat de RAGIFY. Le fil rouge montre **la mécanique**, jamais une performance.

## Quelle version du code ?

Le cours suit la branche locale `main` (commit `658c38b` au 2026-12-04). Deux différences avec l'instantané public `d07fe38` comptent pour la soutenance :

- `main` n'a plus de connexion (commit `5c40c51`) : un seul propriétaire local. `d07fe38` a les comptes, la connexion et les routes `/api/auth`.
- `main` a les corrections d'évaluation `c6fc447` et `d7cad07` : un échec technique n'est plus une abstention, et seules les extractions valides du graphe sont écrites. `d07fe38` ne les a pas.

Le rapport mélange aujourd'hui les deux versions (voir `RAPPORT ET PRESENTATION/review/REVIEW_FR_p18.md`, constat B1). Tant que ce choix n'est pas fait, dites toujours de quelle version vous parlez.

## Notes existantes réutilisées

`DETAILS/IMPLEMENTATION_JOURNAL.txt` (chronologie réelle), `NVIDIA_NIM_MODELS.txt` (modèles sondés), `TECHNOLOGY_SELECTION_AND_JUSTIFICATION.txt` et `TECHNOLOGY_STACK.txt` (choix techniques). Elles datent de la phase 1 : certaines lignes disent « planned » ou « provisional ». Le cours ne reprend que ce que le code actuel confirme.

## Fichiers

- `labs/corpus/` : les trois documents.
- `labs/fil_rouge.py` : le script ; `labs/run.sh` : la commande ; `labs/fil_rouge_sortie.json` : la sortie de référence.
- `RAGIFY_COURSE.pdf` : version imprimable de toutes les leçons.
