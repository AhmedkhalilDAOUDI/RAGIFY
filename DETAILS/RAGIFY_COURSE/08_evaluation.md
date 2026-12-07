# Leçon 8 — Évaluation équitable

## Intuition

Dire « GraphRAG répond mieux » demande une preuve qui résiste à quatre objections :

1. **« Vous avez changé autre chose en même temps. »** → Tout est fixé sauf le mode de recherche.
2. **« Vous avez réglé les paramètres sur les questions de test. »** → Réglage sur un jeu de développement séparé, test touché une seule fois.
3. **« L'écart vient du hasard. »** → Intervalles de confiance et test apparié.
4. **« Vous avez testé vingt comparaisons et gardé la meilleure. »** → Comparaisons fixées à l'avance et correction pour comparaisons multiples.

Le protocole (`EXPERIMENTS/PROTOCOL.md`, version 1, figé avant toute exécution sur le test) répond à ces quatre points. **Aucune comparaison n'a encore été exécutée** : le cours explique la méthode, pas des résultats.

## Le jeu de données

MultiHop-RAG (Tang et Yang, 2024), révision figée et vérifiée par SHA-256 (`EXPERIMENTS/DATASETS.md`) :

- 609 articles de presse en anglais, 2 556 questions ;
- types : comparaison 856, inférence 816, temporelle 583, sans réponse (*null*) 301 ;
- 0 à 4 articles de preuve par question.

Pourquoi ce jeu : un **corpus commun** (comme une base documentaire réelle), des questions dont la preuve s'étend sur plusieurs documents (le cas du graphe), des articles de preuve connus (métriques de recherche), des réponses courtes (justesse) et des questions sans réponse (abstention).

## Le découpage des questions

Une seule fois, graine 20261202, stratifié par type :

- **développement** : 200 questions (50 par type), seules utilisées pour régler ;
- **test** : 2 356 questions, métriques de recherche de C2 à C6 ;
- **test de génération** : 400 questions (100 par type), pour C1 à C6. La génération coûte beaucoup plus cher que la recherche.

Seuls quatre paramètres sont réglables, sur le développement : places réservées au graphe, nombre d'entrées du graphe, profondeur de reclassement, k de RRF.

## Les métriques

**Recherche** (`evaluation/metrics.py`), pertinence au niveau du document : un passage compte s'il vient d'un article de preuve. On garde le premier rang de chaque article.

| Métrique | Question à laquelle elle répond |
|---|---|
| Recall@k | quelle part des articles de preuve est dans les k premiers ? |
| Precision@k | quelle part des k premiers sont des articles de preuve ? |
| Hit@k | au moins un article de preuve dans les k premiers ? |
| MRR | à quel rang arrive le premier article de preuve ? (1/rang) |
| nDCG@k | les articles de preuve sont-ils en haut ? (pénalité logarithmique du rang) |

k ∈ {1, 2, 4, 8, 16} ; **k = 8** est la métrique principale, car c'est le nombre de sources reçues par le modèle.

**Génération** (`evaluation/report.py:76`, `generation_metrics`) : justesse (la réponse de référence normalisée est **contenue** dans la réponse), F1 sur les tokens, précision et rappel des citations (articles cités contre articles de preuve), couverture, abstention correcte (questions sans réponse), abstention à tort (questions avec réponse), tokens, latence.

## Comment un enregistrement est classé (réel, sortie §8)

Le script passe chaque réponse simulée de la leçon 6 dans la vraie fonction `generation_metrics`, une fois comme question avec réponse (référence « Sara Benali »), une fois comme question sans réponse :

| Cas | Question avec réponse | Question sans réponse |
|---|---|---|
| réponse citée | justesse 1 · précision des citations 1,0 · rappel des citations 1,0 · couverture 0,667 | abstention correcte **0** |
| citation invalide (seul A2 cité) | justesse 1 · rappel des citations **0,5** | abstention correcte 0 |
| abstention | justesse 0 · **abstention à tort 1** · rappel des citations 0,0 | **abstention correcte 1** |
| échec technique | justesse 0 · abstention à tort 0 · `technical_failure` 1 | abstention correcte **0** · `technical_failure` 1 |

À savoir expliquer :

- **Une réponse sans citation n'est pas une catégorie à part.** Elle se voit dans la couverture (0) et le rappel des citations (0).
- **Pour une question sans réponse**, justesse et citations valent `None` (non définies) : elles sont exclues des moyennes au lieu de compter pour 0.
- **En mode `llm_only`**, les métriques de citation valent `None` : il n'y a rien à citer.
- **L'échec technique** (`evaluation/report.py:41`, `technical_failure`) est reconnu par le champ `failure`, par `usage.error`, ou, pour les anciens enregistrements sans ces champs, par le texte exact de l'échec (sortie §8b). Il n'est jamais une abstention. Mais il **reste au dénominateur** : sur une question sans réponse, il compte comme une abstention correcte manquée (0). C'est un choix à assumer ou à changer avant l'exécution (revue, constat M3). Le schéma `RAPPORT ET PRESENTATION/review/proposed_figures/C_scoring_flow.png` résume ce flux.

Si un couple question-condition a été tenté plusieurs fois, `final_outcomes` (`report.py:172`) garde la dernière réussite, ou la dernière erreur s'il n'y a aucune réussite, et compte à part les erreurs d'appel remplacées.

## L'analyse statistique (`evaluation/stats.py`)

- Tout est **apparié par question** : on compare C6 et C5 sur les **mêmes** questions. La variabilité d'une question à l'autre (certaines sont dures pour tous les modes) s'annule.
- **Bootstrap percentile** (`bootstrap_ci`, `paired_bootstrap_diff`) : on rééchantillonne 10 000 fois les questions avec remise, et on lit les quantiles 2,5 % et 97,5 % de la moyenne ou de la différence. Cela donne un intervalle de confiance à 95 % sans supposer de loi normale.
- **Test de permutation par inversion de signe** (`paired_randomization_test`) : si les deux modes étaient équivalents, le signe de chaque différence serait aléatoire. On inverse des signes au hasard 10 000 fois et on regarde si la différence observée est extrême.
- **Holm-Bonferroni** (`holm_bonferroni`) : avec plusieurs comparaisons, on resserre les seuils pour ne pas trouver un « effet » par chance.

Comparaisons préenregistrées : C6–C5 (principale), C5–C4, C4–C2, C4–C3, et la meilleure condition de recherche contre C1. **Écart actuel** : le code fixe `best = "graphrag"` (`report.py:219`) au lieu de choisir la meilleure condition (revue, constat M2). Le juge LLM existe (`evaluation/judge.py`) mais n'est pas encore branché dans `run.py` ni `report.py` (constat M5).

## Ce qui existe vraiment aujourd'hui

- Index d'évaluation : 609/609 articles indexés pour la recherche, 7 485 passages. Graphe terminé pour 358 articles ; 251 à reprendre. Statuts enregistrés avant la correction du 2026-12-03 (`EXPERIMENTS/results/index_mhrag/`).
- Exécutions sur le test : **aucune**. Résultats comparatifs : **aucun**.
- Seul graphique tiré de données réelles : `review/proposed_figures/D_index_cost.png`, coût d'indexation par article et par étape, une seule exécution. Ce n'est pas une comparaison de conditions.

## Exercice

1. Pourquoi un test apparié plutôt que comparer deux moyennes indépendantes ?
2. Le mode C6 a 2 % d'échecs techniques de plus que C5 sur les questions sans réponse. Comment cela affecte-t-il son taux d'abstention correcte, avec le code actuel ?
3. Pourquoi la justesse par inclusion plutôt que la correspondance exacte ?

## Solution

1. Les questions n'ont pas toutes la même difficulté. Apparier retire cette source de variance : on mesure l'écart **sur chaque question**. Avec la même taille d'échantillon, le test détecte des écarts plus petits.
2. Chaque échec vaut 0 en abstention correcte et reste au dénominateur. Le taux de C6 baisse mécaniquement, de 0,02 au plus si toutes ces questions auraient été des abstentions correctes. On mesurerait alors la fiabilité du service autant que la qualité de la recherche. D'où l'intérêt de publier `technical_failure` à côté, ou d'exclure ces enregistrements, en décidant **avant** l'exécution.
3. Le modèle répond en phrase complète (« Il faut consulter Sara Benali. ») alors que la référence est courte (« Sara Benali »). La correspondance exacte vaudrait toujours 0. L'inclusion, après normalisation, compte la réponse juste. Sa limite : une réponse qui énumère plusieurs noms serait comptée juste aussi. Le F1 sur les tokens complète la mesure.
