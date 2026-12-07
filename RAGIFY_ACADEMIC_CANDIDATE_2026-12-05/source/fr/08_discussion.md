# Discussion

En l’absence de résultats comparatifs, ce chapitre ne tranche aucune question de recherche. Il distingue ce que le projet établit, ce qui reste à établir et ce que l’on peut raisonnablement attendre, en le signalant comme une hypothèse.

## Ce que le projet établit

Les six modes de recherche s’exécutent de bout en bout sur des services réels : import avec OCR, découpage page par page, plongements, BM25, fusion RRF, reclassement, graphe validé par la preuve, contexte borné, génération diffusée et citations vérifiées. La suite de tests de l’instantané publié (`d07fe38` : 145 tests Python réussis, 17 tests de l’interface) et les essais de bout en bout le montrent.

Chaque citation renvoie à un passage stocké, avec son document et sa page ; les numéros de source invalides sont rejetés ; la couverture des citations est mesurée pour chaque réponse. Dans la vue détaillée, l’utilisateur voit les rangs dans chaque liste, les contributions des termes BM25, les scores de reclassement et les chemins du graphe, ce qui répond au manque de traçabilité relevé au chapitre 3.

Les essais ont vérifié qu’un utilisateur ne retrouve aucun passage d’un autre utilisateur et ne peut pas supprimer ses documents, et qu’une instruction injectée dans un document a été ignorée par les modèles d’extraction testés. Ce dernier point repose sur un seul essai : il montre que les protections fonctionnent dans ce cas, non qu’elles résistent à toute attaque.

Hormis l’invite propre à C1, qui n’a pas de sources, les six conditions ne diffèrent que par le mode de recherche, et le graphe dispose d’emplacements réservés à l’intérieur du même nombre de sources. Avec le protocole figé avant toute exécution, cette conception permet de comparer l’apport de chaque composant à conditions égales.

## Ce qui reste à établir

Les quatre questions de recherche restent ouvertes :

- **RQ1.** Le classement relatif des conditions de recherche sur MultiHop-RAG n’est pas mesuré.
- **RQ2.** L’effet de la recherche sur la justesse, les citations, la fidélité et l’abstention n’est pas mesuré.
- **RQ3.** Les essais donnent un ordre de grandeur (la génération domine la latence, BM25 est négligeable, l’extraction du graphe est l’étape la plus coûteuse à l’indexation), mais pas de mesure systématique.
- **RQ4.** La sensibilité au nombre de passages et à leur taille n’est pas mesurée.

## Hypothèses à tester

Les attentes suivantes s’appuient sur la littérature ; ce sont des hypothèses, que l’évaluation confirmera ou réfutera.

- La fusion hybride devrait égaler ou dépasser la meilleure des deux recherches simples, puisque BM25 et la recherche dense échouent sur des cas différents [@thakur2021beir; @cormack2009rrf].
- Le reclassement devrait améliorer surtout les premiers rangs [@nogueira2019rerank].
- L’effet du graphe est incertain. Les questions de comparaison, qui mettent en relation des entités de plusieurs articles, sont celles où il pourrait aider. Mais son effet dépend du rappel de l’extraction, et les emplacements réservés peuvent aussi remplacer un passage pertinent par un passage moins utile. Un résultat nul ou négatif pour C6 contre C5 serait un résultat valable, qui serait rapporté comme tel.

## Coût de la construction du graphe

Sur le jeu d’évaluation, l’extraction du graphe a demandé environ deux minutes par article en médiane, contre moins d’une seconde pour le découpage, les plongements et le stockage (figure fig-indexcost) : c’est la mesure la plus nette du projet. Par ailleurs, 251 articles sur 609 avaient un statut d’échec, enregistré avant la correction du statut du graphe (section 7.7). Le choix d’un modèle d’extraction rapide a réduit ce coût d’un facteur six environ sur un passage de test, au prix d’un rappel possiblement plus faible. Tout gain éventuel du GraphRAG devra donc être mis en regard de ce coût, et l’évaluation de RAGIFY prévoit de mesurer les deux.

## Limites

- **Pas de résultats expérimentaux comparatifs**, ce qui est la limite principale du travail.
- **Expansion à un saut.** Le parcours du graphe se limite aux voisins directs ; les questions qui demandent plusieurs sauts entre entités ne sont pas couvertes au-delà.
- **Extraction par passage.** Les entités sont extraites passage par passage et fusionnées par nom normalisé, sans résolution de coréférence : deux formes d’un même nom peuvent donner deux entités.
- **Estimation des jetons.** Le budget de contexte estime un jeton pour quatre caractères ; le nombre réel de jetons peut s’en écarter, surtout en français.
- **Dépendance aux services hébergés.** Disponibilité, latence et versions des modèles échappent au projet.
- **Déploiement local.** Le système n’est pas déployé en production, et ses performances sous charge ne sont pas mesurées.
- **Affichage des échecs.** L’API ne transmet pas de champ d’échec : dans l’interface, un échec technique de génération s’affiche comme une absence de preuve. Seule la chaîne d’évaluation corrigée distingue les deux cas.
- **Règle des doublons.** Un passage est écarté du contexte s’il partage plus de 90 % de ses mots avec un passage déjà retenu, la proportion étant calculée sur le plus court des deux. Un passage réduit à un titre, s’il est retenu en premier, peut ainsi faire écarter un passage plus long qui contient les mêmes mots.
- **Mots vides.** L’index BM25 ne retire pas les mots vides ; un mot vide rare dans le corpus peut favoriser un passage hors sujet.

## Synthèse du chapitre

L’intérêt relatif des modes de recherche, et en particulier celui du graphe, reste à mesurer. La seule observation chiffrée porte sur le coût de construction du graphe : environ deux minutes par article, qui pèseront sur l’intérêt pratique de GraphRAG quel que soit son effet sur la qualité.
