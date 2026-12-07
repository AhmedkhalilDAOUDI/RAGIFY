# RAGIFY : point d'avancement du 4 décembre 2026

Destinataire : encadrant pédagogique. Auteur : Khalil Daoudi. État au 4 décembre 2026, 19 h 40 UTC.

## En bref

- Le système et le rapport n'ont pas changé de périmètre. Aucune exécution comparative n'a eu lieu : **aucun résultat comparatif n'existe**, et rien n'est affirmé sur l'apport du graphe.
- Le travail du jour est une **préparation hors ligne** de la reprise de l'évaluation. Elle comprend un planificateur de reprise en lecture seule, un point de reprise verrouillé pour l'indexation, une règle plus stricte pour déclarer un graphe complet, et une règle de sélection de la meilleure condition qui n'utilise que le jeu de développement.
- Ces modifications sont **locales et non intégrées** : non commitées, non publiées, non déployées. Elles doivent être relues avant intégration.
- Les tests hors ligne passent : **151 réussis, 13 ignorés** (tests d'intégration sans base Neo4j). Il faut toutefois figer une version de dépendance (voir « Blocages »).
- Aucun appel payant ou réel n'a été fait : ni modèle hébergé, ni Neo4j, ni benchmark, ni réindexation.

## Ce qui a été fait hors ligne

| Élément | Fichiers (non commités) | Rôle |
|---|---|---|
| Planificateur de reprise | `evaluation/graph_retry_plan.py` et son test | Lit le journal d'indexation historique et liste, de façon déterministe, les articles à reprendre, par lots plafonnés. Ne lance aucune indexation et n'appelle aucun service. |
| Point de reprise verrouillé | `evaluation/index_checkpoint.py`, `evaluation/build_index.py` et un test | Avant d'ouvrir Neo4j, l'indexeur vérifie l'empreinte du jeu de données, du code, des paramètres et de la table des documents. Le journal est en ajout seul, sous verrou exclusif. Il s'arrête proprement à la première panne du fournisseur ou de la base, et il refuse de reprendre si les paramètres ont changé. |
| Statut du graphe plus strict | `pipeline/service.py` et un test | Un document n'est « terminé » que si chaque passage attendu a exactement une extraction valide. Les sorties manquantes, invalides, en double ou étrangères ne comptent pas ; une extraction valide sans entité compte. Une reprise qui échoue ne supprime pas les faits valides déjà enregistrés. |
| Meilleure condition contre C1 | `evaluation/report.py` et un test | Choisit la meilleure des cinq conditions avec recherche (C2 à C6) sur le seul jeu de développement : Recall@8, puis nDCG@8, puis l'ordre C2 à C6 en cas d'égalité. Les empreintes de l'exécution de développement sont enregistrées. Sans exécution de développement approuvée, le rapport indique « comparaison avec C1 non exécutée ». Le contraste porte sur la justesse, car C1 n'a pas de sources. |

Le protocole figé (`EXPERIMENTS/PROTOCOL.md`) **n'a pas été modifié**. La règle de sélection ci-dessus est une précision proposée, à valider avant toute lecture des résultats du jeu de test.

## Preuves

| Vérification | Résultat |
|---|---|
| Suite Python, hors ligne, sans identifiants (`NEO4J_PASSWORD` et clé NVIDIA retirés de l'environnement) | Avec les modifications locales : 151 réussis, 13 ignorés, 0 échec. Condition : `opentelemetry-api` 1.45.3 (même résultat avec 1.44.0), pris dans le cache local. |
| Même suite avec les dernières versions des dépendances | 11 échecs, tous dans les tests de l'API, tous dus à la même `TypeError` dans le module de télémétrie de FastAPI 0.165.x avec `opentelemetry-api` 1.46.0. Le commit `658c38b` sans les modifications échoue sur les mêmes 11 tests (133 réussis) : la cause est une dérive de dépendance, pas le code. |
| Tests de l'interface | 12 sur 12 réussis (Node 22). |
| Planificateur, deux exécutions | Sorties identiques octet par octet. Lecture : 1 166 tentatives, 609 documents, 358 « terminés » à revalider, 251 en échec. Empreinte du journal : `98956368…5761`. |
| Intégrité de l'index historique | Empreintes SHA-256 de `index_log.jsonl`, `index_config.json` et `doc_map.json` identiques avant et après les vérifications. |
| Rapport et soutenance | Non modifiés par ce travail. Exports actuels : rapport FR 57 pages, rapport EN 56 pages, support de soutenance EN 9 pages. |

## Ce que dit le journal d'indexation (données historiques)

- Les 251 échecs portent tous le même avertissement générique d'échec de l'extraction. Ils ont été enregistrés le 2 décembre (commit `8f6366a`), **avant** les corrections du statut du graphe. Ce sont des statuts historiques, pas l'état actuel de la base.
- 245 de ces articles n'ont eu qu'une tentative, 4 en ont eu deux et 2 en ont eu trois. Le journal compte aussi 7 indisponibilités du service hébergé.
- Les échecs sont concentrés en fin de corpus : aucun parmi les 150 premiers articles, 4 parmi les 300 premiers, 42 parmi les 400 premiers, 142 parmi les 500 premiers.
- Ils représentent 2 961 passages (9 en médiane par article). Sur les 358 extractions terminées, la durée médiane est de 11,6 s par passage (90ᵉ centile : 16,2 s).

## Plan de reprise borné (proposé, non lancé)

Chaque étape demande un accord explicite avant tout appel réel. Les durées sont des estimations tirées du journal historique (11,6 s par passage en médiane, 16,2 s au 90ᵉ centile), avec un appel d'extraction par passage, plus un en cas de troncature.

| Étape | Contenu | Borne | Critère d'arrêt |
|---|---|---|---|
| 0. Décisions (hors ligne) | Relire et intégrer les modifications locales ; valider la règle de sélection ; décider si les échecs techniques restent au dénominateur de l'abstention ; fixer `opentelemetry-api` < 1.46 | aucun appel | – |
| 1. Constat de l'état réel | Lire les statuts actuels des 609 documents dans Neo4j, sans écriture, et les comparer au journal historique | lecture seule | écart inexpliqué : arrêt et analyse |
| 2. Lot pilote | Indexeur verrouillé, **nouveau** dossier de sortie (l'ancien reste intact), `--limit 300` : 4 articles en échec, 97 passages | environ 19 min (26 min au 90ᵉ centile) ; plafond 45 min | arrêt automatique à la première panne du fournisseur ou de la base ; arrêt si un article sur deux reste en échec |
| 3. Lot 2 | `--limit 400` : 38 articles de plus, 409 passages | environ 1 h 20 (1 h 50) ; plafond 2 h 30 | plus de 20 % d'échecs dans le lot, ou panne |
| 4. Lot 3 | `--limit 500` : 100 articles, 1 078 passages | environ 3 h 30 (4 h 50) ; plafond 6 h | mêmes critères |
| 5. Lot 4 | sans limite : 109 articles, 1 377 passages | environ 4 h 25 (6 h 10) ; plafond 7 h 30 | mêmes critères |
| 6. Clôture | Au plus deux reprises par article. Un article qui échoue encore est déclaré comme écart de couverture de C6 ; on n'en exclut aucun sans le signaler comme écart au protocole | – | – |

Au total : environ 9 h 30 de traitement en médiane, 13 h au 90ᵉ centile, réparties sur plusieurs sessions. Les articles déjà terminés sont sautés par la détection des doublons de l'indexeur.

Aucune exécution des conditions C1 à C6 n'aura lieu avant que la couverture du graphe (609 sur 609 selon les règles corrigées) et un instantané cohérent du graphe soient vérifiés. Viennent ensuite l'exécution de développement, le gel de la sélection, puis le jeu de test.

## Blocages et points ouverts

1. **Intégration du code** : les modifications de préparation ne sont pas commitées et doivent être relues avant d'être intégrées.
2. **Dérive de dépendance** : la dernière version d'`opentelemetry-api` (1.46.0) casse les tests de l'API avec FastAPI 0.165.x. Le script de test n'épingle pas les versions ; il faut épingler `opentelemetry-api` en dessous de 1.46 avant toute exécution.
3. **Décisions méthodologiques à prendre avant les résultats** : la règle de sélection de la meilleure condition (précision du protocole) et le traitement des échecs techniques dans le dénominateur de l'abstention.
4. **Lots et planificateur** : l'indexeur n'accepte pas la liste du planificateur, seulement un préfixe du corpus (`--limit`). Les lots ci-dessus suivent donc l'ordre du corpus. Le planificateur sert d'inventaire et de contrôle.
5. **État réel inconnu** : la base Neo4j de l'évaluation passe par un tunnel SSH, et aucune requête n'y a été envoyée. Les 358 « terminés » et les 251 échecs sont des statuts historiques.
6. **Page de garde** : l'organisme d'accueil et l'encadrant professionnel restent à confirmer.

## Ce qui n'a pas été fait

Aucun appel aux modèles hébergés, aucun accès à Neo4j, aucune réindexation, aucun benchmark, aucun commit, aucune publication, aucun déploiement. Les sources et exports du rapport, le support de soutenance et le protocole figé n'ont pas été touchés.
