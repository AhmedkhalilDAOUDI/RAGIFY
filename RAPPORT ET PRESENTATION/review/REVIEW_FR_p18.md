# Revue coordonnée du rapport français — p18 (2026-12-04)

Objet : `RAPPORT ET PRESENTATION/Final_Report_FR.pdf` (54 pages, sha256 `7e6cbd79…734b`) et ses sources `source/fr/*.md`, dans leur état actuel. Aucun fichier du rapport n'a été modifié ; aucune exécution payante, aucun commit, aucun envoi.

Références de page : **p. N** = numéro imprimé (corps du texte, chiffres arabes) ; **PDF N** = page physique du PDF (couverture = PDF 1, pages liminaires i–x = PDF 2–11, p. 1 = PDF 12).

## 1. Déroulement de la revue

| Élément | Fait constaté |
|---|---|
| Tâche Codex | `p18-review-fr`, lancée par `scripts/agents/agents.sh delegate` le 2026-12-04 à 13:59:39 UTC ; job `task-mx91vnz7-19juai`, session Codex `01a2415a-842a-73d1-9c3a-188434bbf6f7` |
| Statut | terminé (« Phase: done »), durée 6 min 44 s ; collecté (`.agents/logs/codex/p18-review-fr.md`) |
| Entrées | archive en lecture seule `.agents/snapshots/review-fr-20261204.tar` (sha256 `2d17aa23…ac88`, 29 fichiers : sources FR, figures, build, PDF, journal d'index) ; Codex a vérifié l'empreinte |
| Retour de Codex | `.worktrees/p18-review-fr/REVIEW_p18.md` : 17 constats (E1–E17), contrôles réussis, points non vérifiés, commandes exécutées |
| Ce que Codex n'a pas pu faire | relancer la suite Python (cache uv inaccessible dans son bac à sable) ; consulter le réseau (statut GitHub, articles complets) |
| no-ai-slop | disponible pour Codex seulement (`~/.codex/skills`), appliqué par Codex aux chapitres 1, 7 et 8 en mode détection |
| Humanizer | **non installé** sur cette machine ; la revue du style, de la structure et de la terminologie a été faite à la main |
| Seconde tâche Codex | `p18-course-check` (job `task-mx92rtk9-oum5mt`, lancé le 2026-12-04 à 14:24:40 UTC, 4 min 27 s, terminé) : vérification du cours `DETAILS/RAGIFY_COURSE/` contre le code et recalcul indépendant du graphique D. Six formulations corrigées dans le cours ; labo non relancé par Codex (paquets uv absents hors ligne), recalcul en bibliothèque standard à la place |
| Travail en parallèle | pendant le job Codex : relecture du récit, de la structure, de la terminologie et des figures, puis schémas proposés (section 4) |

J'ai revérifié les constats de Codex qui changent le texte (E1, E4, E5, E6) sur le code. **E16 est rejeté** : Codex a lu les lignes 3 à 9 de `.agents/NEXT_ACTIONS.md`, mais la ligne 11 du même fichier indique que le dépôt est public par choix de l'étudiant (confirmé le 2026-12-03). La phrase « dépôt GitHub public » du §6.19 est donc juste.

## 2. Constats classés par priorité

Origine : **C** = Codex (identifiant E…), **R** = ma relecture, **C+R** = trouvé par les deux.

### Bloquant

| # | Lieu | Constat | Preuve | Correction proposée | Origine |
|---|---|---|---|---|---|
| B1 | intro ch. 6, p. 26 ; §5.9 p. 22 ; §6.12.3 p. 29 ; §6.15 p. 29 ; §7.6 p. 34 ; aussi §4 (EF1), §5.12, §6.16, table des routes | **Deux versions du code mélangées.** Le ch. 6 annonce l'instantané `d07fe38` (qui a la connexion, les routes `/api/auth`, les comptes, les comptages de tests). Mais quatre comportements décrits n'existent que sur `main` : l'extraction valide vide qui termine (§5.9), l'écriture des seules extractions réussies (§6.12.3, E4), l'échec technique distinct de l'abstention (§6.15, E1) et son comptage (§7.6). Sur `d07fe38`, le texte d'échec commence par `INSUFFICIENT_EVIDENCE` et est compté comme abstention. Or `main` n'a plus de connexion. Ma phrase « instantané d07fe38 » ajoutée au ch. 6 est donc fausse pour ces passages. | `git show d07fe38:RAG/CODE/generation/generate.py` l. 44-47, 101-102 ; `d07fe38:evaluation/report.py` l. 68-70 ; `d07fe38:pipeline/service.py` l. 111-119 ; corrections `c6fc447`, `d7cad07` ; retrait de la connexion `5c40c51` | **Décision de Khalil.** Option (a) : décrire `main` et retirer connexion et comptes. Option (b) : décrire `d07fe38` et présenter les quatre corrections comme travaux ultérieurs. Option (c) : garder `d07fe38` pour le système et dire explicitement que la chaîne d'évaluation suit `main` (commit cité). L'option (c) colle le mieux à la réalité : système publié = `d07fe38`, chaîne d'évaluation = `main` (commit à citer). L'index d'évaluation a été construit au commit `8f6366a`, avant les corrections, et aucune exécution de génération n'existe encore. | C+R |

### Majeur

| # | Lieu | Constat | Preuve | Correction proposée | Origine |
|---|---|---|---|---|---|
| M1 | §6.12.1, p. 28 | « de 2 048 à 4 096 » est faux pour l'extraction : la limite configurée est 4 096, doublée à 8 192 après troncature. | `backend/main.py:37` et `evaluation/build_index.py:40` (`max_tokens=4096`) ; `graph/extraction.py:105` (`max_tokens * 2`) ; idem sur `d07fe38` | « limite de 4 096 jetons, portée à 8 192 après troncature » | C (E5), vérifié |
| M2 | §7.5, p. 34 (Analyse statistique) | Le protocole prévoit « la meilleure condition de recherche contre C1 », mais le code fixe `best = "graphrag"`. | `evaluation/report.py:219` ; même code sur `d07fe38` | Corriger le code avant l'exécution, ou écrire : « le code compare actuellement C6 à C1 ; la sélection de la meilleure condition reste à implémenter » | C (E6), vérifié |
| M3 | §6.15, p. 29 ; table des métriques §7.4, p. 33 | « afin de ne pas fausser la mesure de l'abstention » est imprécis. Sur `main`, un échec technique vaut 0 en abstention correcte et en justesse, **mais reste au dénominateur**. Il pèse donc contre le taux au lieu d'en être exclu. | `evaluation/report.py:82-99` ; `evaluation/run.py:55` | Décrire le comportement réel (« compté à part, il vaut 0 et reste au dénominateur »), ou décider de l'exclure et corriger le code avant l'exécution | C+R (E3) |
| M4 | §7.6, p. 34 | « Les erreurs sont comptées par résultat final » : seules les erreurs d'appel de premier niveau sont dédupliquées par couple question-condition. Les échecs de génération (`failure="token_budget"`) passent par la métrique `technical_failure`, pas par `errors`. | `evaluation/report.py:172-182, 196-226` ; `evaluation/run.py:113-129` | « Les erreurs d'appel finales sont comptées par couple question-condition, les tentatives remplacées à part ; les échecs techniques de génération forment une métrique distincte » | C (E2) |
| M5 | §7.4 p. 33 ; synthèse §7.10 p. 36 | « L'outillage est implémenté et testé » : le juge existe et est testé (`evaluation/judge.py`), mais `run.py` et `report.py` ne l'appellent pas. La vérification manuelle de 50 réponses n'existe pas encore. | `evaluation/judge.py:52-74`, absence d'appel dans `run.py`/`report.py` | « Les métriques automatiques sont outillées ; l'intégration du juge et la vérification manuelle restent à faire » | C (E7) |
| M6 | §9.1, p. 39 | « chaque phrase est citée » est une garantie que le système ne donne pas. L'invite le demande ; le code vérifie les numéros et mesure la couverture, sans rejeter une phrase non citée. | `generation/prompts.py:9-13` ; `generation/citations.py:73-93` | « l'invite exige une citation par phrase factuelle ; le système vérifie les numéros et mesure la couverture » | C (E8) |
| M7 | §3.9 p. 11 ; §9.2 p. 39 | Les résumés de communautés sont attribués à GraphRAG (Microsoft), LightRAG et HippoRAG. D'après les résumés locaux, seul GraphRAG utilise des résumés de communautés ; HippoRAG utilise un PageRank personnalisé et LightRAG une recherche à deux niveaux. | `RESEARCH PAPERS/arxiv_metadata.xml:259, 508, 749` | Attribuer les résumés de communautés à Edge et al. seuls ; une demi-phrase par méthode pour les deux autres | C (E10) |
| M8 | §3.8 p. 10-11 ; §8.4 p. 38 | « ce coût est rarement mis en regard du gain » : ni source ni comparaison. Le résumé d'HippoRAG discute justement coût et vitesse. | `03_etat_art.md:57-60, 75` ; `arxiv_metadata.xml:508` | Présenter le point comme une exigence de l'évaluation de RAGIFY, pas comme un constat sur la littérature | C (E11) |
| M9 | table « État de l'index », §7.7 p. 34 | Les 251 échecs ont été enregistrés le 2026-12-02 (commit `8f6366a`), **avant** la correction `c6fc447` qui compte comme réussie une extraction valide sans entité. Avec les règles actuelles, une partie de ces articles pourrait passer en réussite : le chiffre est un état historique. | `EXPERIMENTS/results/index_mhrag/index_config.json` (commit `8f6366a`) | Ajouter : « statuts enregistrés avant la correction du 2026-12-03 ; à recalculer à la reprise » | R |
| M10 | ch. 4 à 7 | **Collision de termes.** (1) « mode recherche » / « vue recherche » (la vue détaillée, 9 emplois) contre « modes de recherche » (les conditions C1-C6, 9 emplois). (2) « jeton » désigne à la fois les tokens du modèle, les jetons du seau de limitation de débit et le jeton de session. | décompte dans `source/fr` | Renommer la vue en « vue détaillée » (ou « mode analyse »). Écrire « jeton de session » et « seau à jetons » à chaque fois, et réserver « jeton » seul aux tokens du modèle | R |
| M11 | table des exigences, §4.3-4.4 p. 13-14 ; §5.12 p. 24 ; §6.16 p. 30 | L'exigence EF1 « Créer un compte » contredit « les comptes sont créés par une commande d'administration ». | `04_exigences.md`, `05_architecture.md`, `06_implementation.md` | EF1 : « Se connecter avec un compte créé par l'administrateur » (lié à la décision B1) | R |

### Mineur

| # | Lieu | Constat | Correction proposée | Origine |
|---|---|---|---|---|
| m1 | §4.5 p. 15 ; §7.2 p. 32 | « invite `grounded-v1` fixée pour toutes les conditions » : C1 (LLM seul) utilise une invite distincte (`LLM_ONLY_SYSTEM_PROMPT`). | « C2 à C6 partagent `grounded-v1` ; C1, sans documents, utilise une invite distincte » | C (E9) |
| m2 | §6.15 p. 29 | « 1 024 puis 2 048 » : en mode LLM seul, la génération part directement à 2 048 (`retry_max_tokens`). | Préciser l'exception | R |
| m3 | §1.1 p. 1 ; §3.5 p. 9 | « la manière standard d'interroger… » et « la recherche lexicale échoue dès que… » : affirmations absolues, sans source. | « permet d'interroger » ; « peut manquer certains passages » | C (E12) |
| m4 | §3.2 p. 8 | La phrase relie NV-Embed/NV-Retriever au modèle hébergé `nemotron-3.5-embed-1b` ; les résumés ne disent pas que ce modèle en fait partie. | Séparer la recherche citée et le choix du modèle (justifié par la découverte NIM) | C (E13) |
| m5 | §3.7 p. 10 ; §7.4 p. 33 | Le biais d'un juge de la même famille est présenté comme établi, sans source. | « un biais du juge est possible ; la vérification manuelle permettra de l'évaluer » | C (E14) |
| m6 | §4.3 p. 13 | « 29 références vérifiées », alors que la bibliographie en compte 30 : 29 dans `REFERENCES.bib`, plus MultiHop-RAG ajoutée depuis `DATASETS.md`. | « 29 références vérifiées, plus l'article du jeu de données » | C+R |
| m7 | §7.7 p. 34 | « environ 125 s » : la méthode n'est pas dite. 124,57 s = médiane des 284 derniers enregistrements par article qui portent une durée de graphe ; 112,03 s = médiane des 358 enregistrements terminés (`done`) et chronométrés (511 enregistrements `done` au total). | Indiquer la méthode, par exemple « médiane 125 s, dernier enregistrement de chaque article (284 portent une durée) » | C+R |
| m8 | §7.7 p. 34 | 7 485 passages = dernier enregistrement **non dupliqué** par article ; le dernier enregistrement brut donne 2 836, car les reprises sont marquées `duplicate`. | Une note de bas de tableau sur la méthode de comptage | C |
| m9 | §6.18 p. 31 ; §8.1 p. 37 | Les comptages 145/14/17 sont ceux de `d07fe38` (17 tests d'interface confirmés : 13 + 4). Sur `main`, l'interface en a 12. Python n'a pas été relancé dans cette revue. | Dater le comptage et citer le commit | C (E15) |
| m10 | §7.8 p. 35 | Deux essais distincts sont racontés à la suite : le tableau (5 passages, sans GraphRAG) et l'essai de l'API (4 passages, avec GraphRAG). | Séparer les deux paragraphes et nommer chaque essai | C (E17) |

### Style (no-ai-slop, chapitres 1, 7, 8 — détection seulement)

- §1.1, p. 1 : « la manière standard d'interroger… » : formule d'importance (voir m3).
- §7.10, p. 36 : « Le protocole est complet et figé » : récapitulatif trop assuré ; finir sur la comparaison qui manque (voir M5).
- §8.4, p. 38 : « Le coût de l'extraction est le constat le plus net » : métadiscours ; commencer par la médiane mesurée et le nombre de reprises.
- §8.6, p. 38 : « Le projet établit une plateforme complète, traçable et isolée » : récapitulatif ; finir sur ce qui reste à établir.

Ma relecture : le français est clair et prudent. Les hypothèses sont distinguées des résultats, et aucune phrase ne dit que GraphRAG est meilleur (§8.3 et §9.1 l'excluent explicitement ; Codex le confirme). Termes : « plongement » (45) et « reclassement » (48) sont cohérents ; « embedding » (3), « reranking » (3) et « prompt » (1) apparaissent en anglais. Garder l'anglais entre parenthèses à la première occurrence seulement.

Structure : une section « Planification » (calendrier réel du projet) manque souvent dans les rapports de PFE. Elle ne doit être écrite qu'à partir des dates réelles de `DETAILS/IMPLEMENTATION_JOURNAL.txt`.

### Vérifié sans problème (Codex, résumé)

- Les 52 citations renvoient à 30 clés ; aucune clé orpheline.
- Profil MultiHop-RAG et découpage dev/test/test-gen conformes à `DATASETS.md` et `PROTOCOL.md`.
- Paramètres de l'annexe A conformes au code (top_k 8, candidats 40, découpage 1 200/150, BM25 1,2/0,75, RRF 60, reclassement 40, graphe 5/10/2, budget 4 096, génération 1 024→2 048, limites d'import et de débit, OCR < 10 caractères, lots de 32). Seule exception : M1.
- Tableau des essais et durées du §7.8, et chiffres d'extraction du ch. 4 (30,0 s contre 4,8 s), conformes aux notes de `EXPERIMENTS/results/smoke/`.
- Aucun fichier d'exécution d'évaluation (`config.json`, `raw.jsonl`, `results.json`) dans l'arborescence : « aucun résultat comparatif » est cohérent.

### Observations sur le code (relevées en écrivant le cours ; aucune modification faite)

| # | Constat | Preuve | Effet |
|---|---|---|---|
| K1 | Le test de doublon divise les mots communs par le nombre de mots du **plus court** passage. Un passage réduit à un titre (« # Projet Tournées », 2 mots), s'il est gardé en premier, fait écarter comme doublon tout passage qui contient ces mots. Le découpeur `structure` produit de tels passages quand un titre est suivi directement d'un sous-titre. | `generation/context.py:67-70` ; reproduit par `DETAILS/RAGIFY_COURSE/labs/fil_rouge.py`, sortie §7c′ (B3 écarté) | un passage utile peut sortir du contexte |
| K2 | Pour un échec technique, l'API renvoie `insufficient_evidence: true` sans champ d'échec. L'interface ne peut pas distinguer « pas de preuve » de « panne ». Seule l'évaluation fait la différence (`run.py:55`). | `generation/generate.py:47-52, 74-75` ; `backend/api/app.py:76-82` | message trompeur pour l'utilisateur |
| K3 | BM25 garde les mots vides en production (`BM25Index()` par défaut). Un mot vide rare (« du ») peut promouvoir un passage hors sujet. | `pipeline/service.py:93` ; sortie §2c (B4 2ᵉ) | à mentionner comme choix ; non réglable selon le protocole |

Vérification indépendante de D par Codex (tâche `p18-course-check`, recalcul à partir du seul journal, sans réutiliser le script) : n et médianes identiques pour les quatre étapes ; légende conforme.

## 3. Les cinq figures existantes

| Figure | Avis |
|---|---|
| Architecture (fig. 5.1) | Juste et lisible. Si l'option (a) de B1 est retenue, retirer le bloc d'authentification. |
| Indexation | Juste. Ajouter le statut par passage (ok / invalide / échec) si le texte suit `main`. |
| Interrogation | La plus chargée : six modes sur un seul schéma. Elle se lit mieux avec les étapes communes en haut et les variantes par mode en encadré. |
| Séquence | Ne montre ni la vérification de session ni le seau à jetons, que le texte décrit au §6.16. Ajouter une ligne ou alléger le texte. |
| Modèle de données | Les liens `owner` vers `User` manquent, alors que l'isolation par propriétaire est un argument central. |

## 4. Figures proposées (non insérées ; fichiers dans `review/proposed_figures/`)

Script : `proposed_figures.py` (`uv run --no-project --with matplotlib --with pillow python proposed_figures.py`). Il reprend le style de `source/figures/figures.py`.

| Fichier | Contenu | Statut des données |
|---|---|---|
| `A_evidence_graph.png` | Chemin de preuve : question → passage d'entrée → Neo4j –EXPERT_IN→ Sara Benali → passage atteint → reclassement → place réservée → réponse citée | Illustration reconstruite à partir de l'essai du 2026-12-02 ; seule la relation EXPERT_IN est attestée (`api_graphrag_smoke.md`). Étiquetée « pas un résultat ». |
| `B_fair_protocol.png` | Ce qui est fixé, C1-C6, découpage, métriques, comparaisons appariées | Diagramme de `PROTOCOL.md` v1 ; étiqueté « aucune de ces comparaisons n'a été exécutée ». **À corriger avant insertion** : C1 a son invite propre (m1) et la comparaison « meilleure recherche–C1 » n'est pas implémentée (M2). |
| `C_scoring_flow.png` | Classement d'un enregistrement : échec d'exécution, abstention correcte, réponse à tort, abstention à tort, juste, fausse ; citations mesurées à part | D'après `evaluation/report.py` sur `main` (`c6fc447`). Montre qu'une réponse sans citation n'est pas une catégorie : elle apparaît comme couverture 0 et rappel 0. Ne vaut pour le rapport qu'avec l'option (a) ou (c) de B1. |
| `D_index_cost.png` | Durée par article et par étape (lecture, plongements, stockage, graphe), boîtes à moustaches, échelle log | **Données réelles**, `index_log.jsonl` (démarré 2026-12-02T19:41:19Z, commit `8f6366a`, 1 166 enregistrements) : lecture n=609, méd. 0,014 s ; plongements n=609, méd. 0,547 s ; stockage n=609, méd. 0,085 s ; graphe n=358 enregistrements `done` chronométrés, méd. 112,03 s. Une seule exécution, pas une comparaison. |

**Aucun graphique comparatif n'a été produit** (recherche, citations, latence ou coût entre conditions) : aucun artefact d'exécution comparable n'existe. Toute intervalle de confiance attendra les exécutions C2-C6.

Remarque sur D : sa médiane de graphe (112 s, enregistrements `done` chronométrés) diffère des « environ 125 s » du tableau (dernier enregistrement par article). Si D entre dans le rapport, il faut une seule définition des deux côtés (m7).

## 5. Décisions qui reviennent à Khalil

1. B1 : **tranché le 2026-12-04, option (c)**. Sources FR et EN corrigées (intro ch. 6, §5.9, §6.12.3, §6.15, §7.6, §7.7) et rapports régénérés ; les exports précédents sont copiés dans `review/exports_avant_B1_20261204/`.
2. M3 : les échecs techniques doivent-ils rester au dénominateur de l'abstention ou en être exclus ? Cela change le code avant toute exécution.
3. M2 : implémenter la sélection de la meilleure condition de recherche avant l'exécution, ou réécrire le protocole.
4. Quelles figures A à D insérer, après les corrections ci-dessus.
5. K1 et K2 : à corriger avant l'exécution de l'évaluation, ou à citer comme limites.
6. Toujours ouvert : organisme d'accueil et encadrant professionnel pour la page de garde.
