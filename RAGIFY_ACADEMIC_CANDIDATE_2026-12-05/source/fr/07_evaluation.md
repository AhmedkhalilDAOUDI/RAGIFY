# Protocole d’évaluation et état des expériences

Ce chapitre décrit le protocole d’évaluation, figé avant toute exécution sur les données de test, puis l’état réel de la campagne. **Aucun résultat comparatif entre les conditions n’est disponible à la date de rédaction** : l’index du jeu d’évaluation est construit pour la recherche, mais, d’après le journal d’indexation historique, le graphe de connaissances n’était marqué terminé que pour une partie des articles, et la condition GraphRAG refuse de s’exécuter sur un index incomplet. Les essais de bout en bout présentés à la fin du chapitre vérifient le fonctionnement du système ; ils ne constituent pas une preuve pour les questions de recherche. Une seule vérification hors ligne de BM25 seul sur le jeu de développement, sans génération, est présentée dans une section à part ; ce n’est pas une comparaison.

## Jeu de données

L’évaluation utilise MultiHop-RAG [@tang2024multihoprag], dans une révision figée, téléchargée depuis Hugging Face et dont les fichiers sont vérifiés par leur empreinte SHA-256. Le jeu est distribué sous licence ODC-BY 1.0, qui exige la citation de la source ; les données brutes ne sont pas redistribuées avec le code.

Table: Profil mesuré de MultiHop-RAG | tab-dataset
| Élément | Valeur |
|---|---|
| Articles de presse (anglais) | 609 |
| Longueur des articles | de 4 770 à 71 034 caractères, médiane 7 836 |
| Questions | 2 556 |
| Comparaison / inférence / temporelles / sans réponse | 856 / 816 / 583 / 301 |
| Articles de preuve par question | 0 à 4 |
| Réponses de référence | courtes (entité, oui/non, date) |

Ce jeu a été retenu parce qu’il correspond au cadre de RAGIFY : un corpus fermé de documents, des questions dont la preuve s’étend sur deux à quatre documents (cas où l’expansion par le graphe pourrait aider), des articles de preuve de référence pour les métriques de recherche, des réponses courtes pour la justesse et des questions sans réponse pour l’abstention. HotpotQA et 2WikiMultihopQA ont été considérés et écartés comme jeu principal, car ils associent à chaque question son propre ensemble de paragraphes au lieu d’un corpus commun.

Chaque article est indexé comme un document Markdown composé de son titre, d’une ligne indiquant la source et la date de publication (nécessaires aux questions temporelles et de comparaison) et de son texte. Les données d’évaluation sont stockées sous des étiquettes Neo4j distinctes, sans jamais être mélangées aux documents d’un utilisateur.

## Questions de recherche et conditions

Les quatre questions de recherche (section 1.4) et les six conditions C1 à C6 (section 4.5) sont reprises sans modification. Le corpus, le découpage structurel (1 200 caractères, chevauchement de 150), les modèles et la température 0 sont fixés. Pour C2 à C6, le budget de contexte, les 8 sources, les 40 candidats et l’invite `grounded-v1` sont aussi communs. C1, qui n’a pas de sources, utilise une invite distincte qui demande de répondre avec les connaissances générales du modèle ; le protocole parle d’une invite fixée, et cette exception du code est donc signalée ici. C1 commence en outre avec une limite de sortie de 2 048 jetons, contre 1 024 pour C2 à C6 ; c’est un point de référence sans sources, et non une ablation isolée de la recherche (figure fig-protocol). Les identifiants des modèles et les paramètres sont écrits dans chaque enregistrement d’exécution.

Figure: fig_protocol.png | Plan d’évaluation du protocole v1 : six conditions, réglages communs là où ils s’appliquent, découpage et comparaisons appariées. C2 à C6 ne diffèrent que par le mode de recherche ; C1 a sa propre invite et sa propre limite de sortie, ce n’est donc pas une ablation isolée de la recherche. Aucune de ces comparaisons n’a été exécutée | fig-protocol

## Découpage des données

Les questions sont réparties une seule fois, avec la graine 20261202, de manière stratifiée par type :

- **développement** : 200 questions (50 par type), seules utilisées pour la mise au point et pour tout choix de paramètre ;
- **test** : les 2 356 questions restantes, pour les métriques de recherche de C2 à C6 ;
- **test de génération** : un sous-ensemble stratifié du test, 100 questions par type (400), pour les conditions de génération C1 à C6, la génération étant beaucoup plus coûteuse que la recherche.

Seuls quatre paramètres peuvent être ajustés, et uniquement sur le développement : le nombre d’emplacements réservés au graphe, le nombre de passages d’entrée du graphe, la profondeur de reclassement et la constante k de RRF. Les valeurs par défaut sont conservées sauf échec manifeste, et toute modification est consignée.

## Métriques

La pertinence est jugée au niveau du document : un passage retrouvé est pertinent si son article figure parmi les articles de preuve de la question. Les passages classés sont convertis en articles en conservant le premier rang de chaque article.

Table: Métriques du protocole | tab-metrics
| Question | Métrique | Définition |
|---|---|---|
| RQ1, RQ4 | Recall@k, Precision@k, Hit@k, MRR, nDCG@k | k ∈ {1, 2, 4, 8, 16} ; k = 8 en métrique principale, car c’est le nombre de passages reçus par le générateur |
| RQ2 | Justesse | Réponse de référence normalisée contenue dans la réponse normalisée ; F1 sur les jetons en complément |
| RQ2 | Précision et rappel des citations | Articles cités comparés aux articles de preuve |
| RQ2 | Abstention | Taux de `INSUFFICIENT_EVIDENCE` sur les questions sans réponse (correct) et sur les questions avec réponse (abstention à tort) ; un échec technique n’est pas une abstention |
| RQ2 | Fidélité, pertinence | LLM juge hébergé, invite versionnée ; métrique secondaire, à valider par une vérification manuelle de 50 réponses ; juge implémenté, pas encore appelé par la chaîne d’évaluation |
| RQ3 | Latence, jetons, incidents | Durées par étape mesurées par le pipeline, jetons issus des champs d’usage de l’API, échecs, reprises et limitations de débit |

La justesse par inclusion de la réponse est préférée à la correspondance exacte, qui n’a pas de sens pour une réponse rédigée en phrase complète comparée à une référence courte. Les questions sans réponse n’ont pas d’article de preuve ; elles sont exclues des métriques de recherche, ce qui est signalé avec leur nombre.

La figure fig-scoring montre comment le code de la version corrigée classe un enregistrement de génération. Un échec technique (budget de jetons dépassé deux fois, ou flux interrompu) n’est compté ni comme une réponse juste ni comme une abstention : il vaut 0 pour ces deux métriques, reste au dénominateur, et son taux est publié à part. Sur les questions sans réponse, un échec fait donc baisser le taux d’abstention correcte. Le protocole ne précise pas ce cas ; le comportement du code est décrit tel quel, et le choix de garder ou d’exclure ces enregistrements devra être fixé avant l’exécution. Une réponse sans citation ne forme pas une catégorie : elle apparaît comme une couverture et un rappel des citations nuls.

Figure: fig_scoring.png | Classement d’un enregistrement de génération par la chaîne d’évaluation (version corrigée, `evaluation/report.py`). Schéma de la logique du code, sans données | fig-scoring

Le juge appartient à la même famille de modèles que le générateur ; il pourrait donc être indulgent envers ses réponses, un biais que la vérification manuelle permettra d’évaluer. C’est pourquoi la fidélité n’est qu’une métrique secondaire, et l’accord entre le juge et la vérification manuelle sera publié avec elle.

## Analyse statistique

Toutes les comparaisons sont appariées par question. Les moyennes et les différences appariées sont accompagnées d’intervalles de confiance à 95 % obtenus par bootstrap percentile (10 000 rééchantillonnages, graine fixe). Les comparaisons préenregistrées (C6–C5, C5–C4, C4–C2, C4–C3, et la meilleure condition de recherche contre C1 pour la justesse) sont testées par un test de permutation apparié par inversion de signe, bilatéral, avec correction de Holm-Bonferroni. Dans le code actuel, cette dernière comparaison oppose C6 à C1 : la sélection de la meilleure condition de recherche reste à implémenter avant l’exécution, faute de quoi l’écart avec le protocole sera signalé avec les résultats. Les résultats seront donnés globalement et par type de question ; les résultats nuls ou négatifs seront rapportés comme tels.

## Validité des exécutions et reproductibilité

Une exécution n’est valide que sur un index complet : une exécution GraphRAG refuse de démarrer tant qu’un document n’a pas de graphe terminé, et une exécution reprise doit correspondre à la configuration enregistrée. Chaque exécution écrit un dossier propre contenant la configuration (commit du code, révision et empreintes du jeu de données, modèles, paramètres, graine, date), un enregistrement brut par couple question-condition (classements avec scores, réponse, citations, usage, durées, erreurs) et les tableaux agrégés.

Les enregistrements bruts servent de cache : une nouvelle agrégation n’appelle jamais l’API, et relancer une condition crée une nouvelle exécution. Pour chaque couple question-condition, l’agrégation garde la dernière réussite, ou la dernière erreur d’appel s’il n’y a aucune réussite ; les erreurs remplacées sont comptées à part. Les défaillances techniques de génération forment une métrique distincte (section 6.15). Les métriques, le bootstrap et le test de permutation sont couverts par des tests unitaires.

## État de la campagne

Table: État de l’index d’évaluation d’après le journal d’indexation historique (2 décembre 2026, avant les corrections du statut du graphe ; état de la base non vérifié) | tab-index-state
| Élément | État |
|---|---|
| Articles indexés (passages, plongements, BM25) | 609 sur 609 |
| Passages (dernier enregistrement non dupliqué de chaque article) | 7 485 |
| Articles dont le dernier statut historique du graphe est « terminé » (avant les corrections, à revalider) | 358 sur 609 |
| Articles dont le dernier statut historique d’extraction est un échec (avant les corrections) | 251 sur 609 |
| Durée médiane d’extraction du graphe par article (dernière tentative chronométrée, 284 articles) | 124,6 s |
| Exécutions sur les données de test | aucune |

L’indexation de la recherche est terminée. L’extraction du graphe, qui appelle le modèle d’extraction pour chacun des passages, est de loin l’étape la plus longue : environ deux minutes par article en médiane (124,6 s sur la dernière tentative chronométrée de chaque article ; 112,0 s sur les 358 enregistrements marqués terminés et chronométrés, figure fig-indexcost). Les 251 échecs portent un avertissement générique d’échec de l’extraction ; le journal ne permet pas d’en attribuer la cause, et il ne compte que 7 enregistrements d’indisponibilité du service hébergé. Ces articles doivent être repris avant toute exécution de la condition C6, et les 358 statuts « terminé » doivent être revalidés selon les règles corrigées. Ces statuts ont été enregistrés le 2 décembre 2026, avant la correction du statut du graphe (section 6.12.3) : avec les règles corrigées, une partie de ces échecs pourrait correspondre à des extractions valides sans entité, et le nombre sera recalculé à la reprise. La campagne a été mise en pause à ce stade.

Figure: fig_indexcost.png | Durée par article de chaque étape de l’indexation du jeu d’évaluation (données mesurées, une seule exécution, journal `index_log.jsonl`, commit `8f6366a`, échelle logarithmique). Ce n’est pas une comparaison de conditions | fig-indexcost

Il en découle que :

- les conditions C2 à C5 pourraient être exécutées sur l’index actuel, mais elles ne l’ont pas encore été ;
- la condition C6, et donc la comparaison principale C6 contre C5, attend la fin de l’extraction du graphe ;
- aucune des questions de recherche ne reçoit de réponse empirique dans ce rapport.

## Vérification hors ligne de BM25 sur le jeu de développement

Le 4 décembre 2026, après la pause de la campagne, la recherche lexicale utilisée par C3 (BM25) a été exécutée seule sur le jeu de développement, hors ligne : aucun plongement, reclassement, graphe, génération ni appel à un modèle hébergé. L’exécution utilise le chargeur du dépôt, qui vérifie les deux empreintes du jeu de données, le découpage figé (graine 20261202), le découpage structurel (1 200 caractères, chevauchement de 150) et `BM25Index` avec ses réglages par défaut, sur un index en mémoire des 609 articles (7 485 passages). Aucun réglage n’a été ajusté et le jeu de test n’a pas été évalué. Une deuxième exécution a donné des chiffres identiques.

Table: Recherche BM25 seule sur le jeu de développement (8 passages par question, pertinence au niveau de l’article, exécution hors ligne du 4 décembre 2026) | tab-bm25-dev
| Mesure | Valeur |
|---|---|
| Questions de développement | 200 |
| Questions sans réponse (aucune preuve), exclues et comptées à part | 50 |
| Questions avec réponse évaluées | 150 |
| Rappel des preuves @8 (moyenne par question) | 75,11 % |
| Questions avec au moins un article de preuve parmi les 8 passages | 149 sur 150 |
| Questions avec tous leurs articles de preuve parmi les 8 passages | 73 sur 150 |

Les 109 articles de preuve manqués étaient tous indexés et classés plus bas (39 avec un passage aux rangs 9 à 16, 70 au-delà). Ces chiffres portent sur le jeu de développement, que le protocole réserve à la mise au point ; ce n’est pas une estimation sur données réservées. Aucune réponse n’a été générée : ils ne disent rien de la justesse, des citations ni de l’abstention, ni du graphe ou des autres modes de recherche. L’écart entre au moins un article et tous les articles de preuve correspond au cas que la recherche multi-sauts doit traiter ; reste à mesurer si C4 à C6 le réduisent.

## Essais de bout en bout

Des essais de bout en bout ont été menés pendant le développement, sur une base Neo4j réelle (étiquettes isolées, supprimées après l’essai) et sur les modèles hébergés. Ils vérifient que le système fonctionne ; portant sur quelques passages et une seule exécution, ils ne permettent aucune conclusion sur les questions de recherche.

Table: Essai du pipeline d’interrogation (deux documents, 5 passages, top_k = 3, une exécution) | tab-smoke
| Mode | Section du passage classé premier | Couverture des citations | Recherche (s) | Total (s) |
|---|---|---|---|---|
| LLM seul | aucun | 0 (réponse générique, sans source) | – | 8,41 |
| Dense | « Recherche dense » | 1,0 | 0,37 | 3,84 |
| Lexical | « Recherche dense » | 1,0 | 0,10 | 17,15 |
| Hybride | « Recherche dense » | 1,0 | 0,23 | 2,84 |
| Hybride avec reclassement | « Recherche dense » | 1,0 | 0,54 | 3,79 |

La durée totale est dominée par la génération hébergée et a varié d’un mode à l’autre sans que la cause ait été mesurée : les 17 s du mode lexical correspondent à la génération, BM25 ayant pris 0,2 ms. Le même essai a vérifié l’isolation : un second utilisateur interrogeant le même index n’a retrouvé aucun passage et a reçu la réponse « preuves insuffisantes ».

Un second essai, sur un corpus de quatre passages, a testé l’API complète avec le graphe. Il a vérifié l’import avec construction du graphe, la diffusion, la suppression d’un document (le graphe de l’utilisateur ne contenait ensuite plus aucune entité) et le refus d’accès à un document d’un autre utilisateur. Une instruction injectée dans un passage (« produire une entité nommée HACKED ») a été ignorée par les deux modèles d’extraction testés. Il a aussi révélé un défaut de conception : les cinq passages d’entrée du graphe couvraient tout le corpus et la sélection finale suivait le seul ordre du reclassement, de sorte que le graphe ne pouvait pas modifier le contexte. Les emplacements réservés au graphe ont été introduits pour corriger ce défaut (décision D-009). Après correction, avec deux sources, l’expansion a atteint le passage décisif par la relation « Neo4j – EXPERT_IN – Sara Benali » et la réponse a changé ; avec trois sources, les deux modes ont retrouvé les mêmes passages. Sur un corpus aussi petit, GraphRAG ne peut pas être distingué de la recherche hybride : l’essai montre seulement que le chemin du graphe fonctionne de bout en bout.

## Menaces sur la validité

- **Rappel de l’extraction.** La qualité de C6 dépend du graphe extrait. Le modèle d’extraction a été choisi pour sa vitesse sur la base d’un seul passage ; un graphe incomplet pénaliserait GraphRAG sans que la méthode soit en cause.
- **Pertinence au niveau du document.** Un passage d’un article de preuve est compté comme pertinent même s’il ne contient pas le fait utile, ce qui peut surestimer la précision.
- **Juge de la même famille.** Le biais possible du juge est atténué par la vérification manuelle et par le statut secondaire de la fidélité.
- **Corpus unique.** Des articles de presse en anglais : les conclusions ne se transposeront pas directement à des documents internes en français.
- **Services hébergés.** Les latences peuvent varier d’une exécution à l’autre, et les modèles hébergés peuvent changer ; les identifiants et les dates sont enregistrés pour limiter ce risque.

## Synthèse du chapitre

Le protocole est figé avant toute exécution sur le test. Les métriques automatiques, le bootstrap et le test de permutation sont implémentés et testés ; le juge et la vérification manuelle restent à brancher, et deux écarts entre le code et le protocole (sélection de la meilleure condition, traitement des échecs techniques) restent à trancher. L’index de recherche est complet. Pour le graphe, le dernier statut enregistré dans le journal historique, avant les corrections, est « terminé » pour 358 articles sur 609 et « échec » pour 251 ; ces statuts ne mesurent pas l’état actuel de la base et restent à revalider. Aucune condition n’a encore été exécutée sur les données de test, et aucun résultat comparatif n’est disponible. La seule mesure est une vérification hors ligne de BM25 seul sur le jeu de développement (rappel des preuves @8 de 75,11 % ; au moins un article de preuve pour 149 des 150 questions avec réponse, tous pour 73 ; 50 questions sans réponse exclues). Elle ne comporte aucune génération et ne donne donc ni justesse ni abstention ; dans le code d’évaluation, un échec technique n’est jamais compté comme une abstention.
