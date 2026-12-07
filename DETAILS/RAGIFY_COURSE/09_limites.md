# Leçon 9 — Interprétation et limites

## Intuition

Un jury apprécie un candidat qui sait exactement ce qu'il a démontré, et ce qu'il n'a pas démontré. Cette leçon sépare trois niveaux : ce qui est **établi** (preuve dans le dépôt), ce qui est **conçu mais non mesuré**, et ce qui reste **ouvert**.

## Établi (avec la preuve)

| Affirmation | Preuve |
|---|---|
| La chaîne complète fonctionne : import, OCR, découpage, recherche dans 6 modes, graphe, réponse citée, diffusion | essais du 2026-12-02 dans `EXPERIMENTS/results/smoke/` ; tests unitaires |
| Les citations sont vérifiées : numéros invalides retirés, couverture mesurée | `generation/citations.py`, leçon 6, sortie §7e |
| Les données sont isolées par propriétaire (filtre dans l'index vectoriel, BM25 par propriétaire, entités par propriétaire) | `retrieval/store.py`, `pipeline/service.py:88` ; essai : un second utilisateur n'a retrouvé aucun passage |
| Le chemin du graphe peut changer le contexte (places réservées) | essai du 2026-12-02 avec top_k = 2 ; leçon 5, scénario (a) |
| L'extraction du graphe est le coût dominant | `index_log.jsonl` : médiane ≈ 112 à 125 s par article selon la méthode, contre 0,55 s pour les plongements |
| Le protocole est écrit et figé avant toute exécution | `EXPERIMENTS/PROTOCOL.md` v1 |

## Conçu, non mesuré

- Que GraphRAG améliore le rappel, la justesse ou les citations sur des questions multi-sauts.
- Que le reclassement améliore la recherche hybride.
- Que le coût supplémentaire du graphe en vaille la peine.

Le fil rouge montre les deux cas (scénarios a et b) : le graphe peut aider ou ne rien apporter. **Ne jamais dire que GraphRAG est meilleur.** La formulation correcte : « RAGIFY permet de mesurer si l'expansion par le graphe aide ; la mesure reste à faire ».

## Limites connues, à citer soi-même

| Limite | Effet | Où en parler |
|---|---|---|
| Graphe incomplet (358/609), statuts d'avant correction | C6 ne peut pas encore tourner ; certains « échecs » pourraient être des extractions valides vides | ch. 7 du rapport |
| Modèle d'extraction choisi sur un seul passage (vitesse : 4,8 s contre 30,0 s) | rappel de l'extraction inconnu ; un graphe pauvre pénaliserait C6 sans que la méthode soit en cause | menaces sur la validité |
| Pertinence au niveau du document | un passage d'un bon article compte même sans le fait utile | métriques |
| Juge de la même famille que le générateur, pas encore branché | la fidélité restera secondaire et devra être validée à la main | métriques |
| Corpus unique, en anglais | pas de transfert direct vers des documents internes en français | généralisation |
| Services hébergés | latences variables, modèles qui changent ; identifiants et dates enregistrés | reproductibilité |
| Mots vides gardés dans BM25 | un mot vide rare peut promouvoir un passage (leçon 2) | discussion technique |
| Test de doublon par le plus court passage | un passage-titre peut écarter un passage utile (leçon 6) | discussion technique |
| Échec technique affiché comme abstention dans l'API | l'utilisateur ne distingue pas « pas de preuve » de « panne » (leçon 6) | travaux futurs |

## Le piège des versions

Le rapport actuel décrit l'instantané public `d07fe38` (avec connexion), mais quatre comportements qu'il décrit n'existent que sur `main` (sans connexion). Avant la soutenance, il faut une phrase claire qui dit quelle version est décrite, et pour quoi. La décision appartient à Khalil (revue, constat B1).

## Exercice

Réécrivez chaque phrase pour qu'elle ne dise que ce qui est établi :

1. « GraphRAG améliore les réponses multi-sauts. »
2. « Chaque phrase de la réponse est citée. »
3. « Le système est sécurisé. »

## Solution

1. « Sur un essai de quatre passages, l'expansion par le graphe a amené le passage décisif et changé la réponse ; l'effet général reste à mesurer sur MultiHop-RAG (condition C6 contre C5). »
2. « L'invite exige une citation par phrase factuelle ; le système retire les numéros invalides et mesure la part de phrases citées. »
3. « Le système isole les données par propriétaire, neutralise les balises de source dans les documents, valide les fichiers avant lecture et limite le débit. Ces mesures sont testées. Aucun audit de sécurité externe n'a été fait. »
