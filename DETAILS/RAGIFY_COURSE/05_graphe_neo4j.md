# Leçon 5 — Graphe de connaissances, Neo4j et multi-sauts

## Intuition

Après les leçons 2 à 4, A2 (« Sara Benali est experte Neo4j ») reste mal classé. La recherche compare la question à chaque passage **un par un**, et aucun passage seul ne relie « base de données du projet Tournées » à « Sara Benali ». Le lien passe par un **intermédiaire** : Neo4j.

- B3 : le projet Tournées utilise **Neo4j**.
- A2 : Sara Benali est experte **Neo4j**.

Un **graphe de connaissances** (*knowledge graph*) rend cet intermédiaire explicite :

- des **nœuds** (*nodes*) pour les entités (personnes, projets, technologies) ;
- des **arêtes** (*edges*, *relationships*) pour les relations, par exemple « Sara Benali EXPERT_IN Neo4j » ;
- des liens de chaque passage vers les entités qu'il mentionne.

Partir des bons passages et suivre une arête (un **saut**, *hop*) permet d'atteindre des passages que la question seule ne trouverait pas. C'est l'idée du **multi-sauts** (*multi-hop*). Ce n'est pas une garantie : le graphe peut aussi amener du bruit (scénario b plus bas).

## Construction du graphe à l'import

| Étape | Valeur réelle | Où |
|---|---|---|
| Modèle d'extraction | `nvidia/nemotron-3.5-bolt-e4b`, température 0, invite versionnée `kg-extraction-v1` | `graph/extraction.py:88`, `:18`, `backend/main.py:22` |
| Sortie demandée | JSON strict : entités (nom, type, description) et relations (source, cible, type, **extrait justificatif**) | `graph/extraction.py:19-23` (`_PROMPT`) |
| Types fermés | 11 types d'entités (PERSON, ORGANIZATION, TEAM, PROJECT, PRODUCT, TECHNOLOGY, CONCEPT, LOCATION, EVENT, DOCUMENT, OTHER) et 11 types de relations (WORKS_ON, MEMBER_OF, EXPERT_IN, USES, PART_OF, DEPENDS_ON, AUTHORED, LOCATED_IN, RELATED_TO, DEFINES, PRODUCES) | `graph/extraction.py:10-17` |
| Validation | types autorisés, ≤ 20 entités et ≤ 20 relations par passage, extrait ≤ 300 caractères **présent dans le passage** ; sinon la relation est rejetée | `graph/extraction.py:161` |
| Troncature | limite 4 096 tokens dans le serveur, doublée (8 192) en cas de réponse tronquée | `backend/main.py:37`, `graph/extraction.py:105` |
| Issue par passage (`main`) | `ok` (même sans entité), `invalid` (JSON inutilisable), `failed` (aucune sortie) | `graph/extraction.py`, champ `outcome` |
| Écriture (`main`) | seules les extractions `ok` sont écrites ; le graphe d'un document n'est « terminé » que si tous ses passages sont `ok` | `pipeline/service.py:114-121` |

Le rapport actuel donne « de 2 048 à 4 096 » pour l'extraction : c'est faux, voir la revue (constat M1).

Schéma dans Neo4j (`retrieval/graph_store.py:4-5`) :

```
(:Chunk)-[:MENTIONS]->(:Entity {owner, name, type, description})
(:Entity)-[:RELATED {owner, type, evidence, chunk_id}]->(:Entity)
```

Il n'y a qu'un type d'arête, `RELATED`. Le type métier (`EXPERT_IN`…) est une propriété, à côté de l'extrait justificatif et du passage source. Les entités sont fusionnées par nom normalisé **et par propriétaire**.

**Pourquoi l'extrait justificatif ?** Un modèle peut inventer une relation. Exiger une citation exacte du passage, puis la vérifier, rend chaque arête vérifiable. C'est aussi une défense contre l'injection : dans l'essai du 2026-12-02, l'instruction « produire une entité nommée HACKED », cachée dans un passage, a été ignorée par les deux modèles testés (`EXPERIMENTS/results/smoke/2026-12-02_api_graphrag_smoke.md`).

## Expansion à la question

Le code (`retrieval/graph_store.py:134`, `expand`, appelé par `pipeline/service.py:206`) :

1. **Passages d'entrée** (*seeds*) : les min(5, top_k) premiers du classement fusionné.
2. **Entités d'entrée** : celles que mentionnent les passages d'entrée, plus celles dont le nom (≥ 3 caractères) figure en mot entier dans la question.
3. **Voisins** : entités à **un** saut d'une entité d'entrée par une arête `RELATED` (au plus 50).
4. **Score** de chaque passage atteint (hors passages d'entrée) : pour chaque entité qu'il mentionne,
   - entité d'entrée : + 1,0 / ln(2 + df) ;
   - voisin : + 0,5 / ln(2 + df) ;
   où df est le nombre de passages qui mentionnent cette entité. Une entité citée partout (un « hub ») pèse donc moins.
5. On garde les 10 meilleurs (`graph_limit`), avec **pourquoi** : entités directes et chemins des voisins.

Ensuite :

6. Ces passages rejoignent le lot du reclasseur.
7. Dans la **sélection finale**, au plus `graph_slots = 2` places (et au plus top_k/2) sont **réservées** aux passages atteints par le graphe (`pipeline/service.py:254`, `_select`). Le nombre total de sources reste top_k : on **remplace**, on n'ajoute pas, pour que tous les modes reçoivent le même nombre de sources.

Les places réservées viennent d'un défaut trouvé à l'essai du 2026-12-02 (décision D-009). Sans elles, l'ordre du reclasseur décidait seul et le graphe ne pouvait rien changer au contexte.

## Exemple fil rouge (entités JOUETS, formule réelle recalculée, sélection réelle)

Les entités sont écrites à la main, comme l'extraction aurait pu les produire. Chaque extrait justificatif est vérifié présent dans un passage (`assert` dans le script). Sortie §5 :

- passages d'entrée (top_k = 4) : **B3, C3, C2, B1** ;
- entités d'entrée : **Neo4j** (mentionnée par B3), **Projet Tournées** (B3, B1, et le nom figure dans la question) ;
- voisin à un saut : **Sara Benali**, par `Neo4j -EXPERT_IN- Sara Benali`.

| Passage atteint | Score | Pourquoi |
|---|---|---|
| **A2** | 1,1765 | entité directe Neo4j (1/ln 4 = 0,7213) + voisin Sara Benali (0,5/ln 3 = 0,4551) |
| B2 | 0,5581 | entité directe Projet Tournées (df = 4 : 1/ln 6) |
| B4 | 0,5581 | idem |

A2, 8ᵉ de la fusion, devient le **premier** passage atteint par le graphe.

Sélection finale réelle (`_select`, top_k = 4), selon deux reclasseurs jouets (sortie §6) :

| Scénario | `hybrid_rerank` | `graphrag` |
|---|---|---|
| (a) le reclasseur sous-note A2 | B3, C3, C2, B4 — **pas de A2** | B3, C3, **A2**, B2 |
| (b) le reclasseur note bien A2 | A2, B3, C3, C2 | A2, B3, B2, B4 |

- En (a), les places réservées amènent le passage décisif. C'est le cas observé à l'essai du 2026-12-02 avec top_k = 2 : le mode hybride a nommé le chef de projet et le mode graphe a nommé Sara Benali.
- En (b), les deux modes ont A2. Le graphe remplace C3 et C2, hors sujet, par B2 et B4, hors sujet aussi : il n'apporte rien. À l'essai du 2026-12-02 avec top_k = 3, les deux modes ont aussi retrouvé les mêmes passages.

Sur un corpus aussi petit, on ne peut pas dire si le graphe aide **en général**. Seule l'évaluation sur MultiHop-RAG le dira.

## Coût

L'extraction appelle le modèle **pour chaque passage**. Index d'évaluation (`EXPERIMENTS/results/index_mhrag/index_log.jsonl`, démarré le 2026-12-02, commit `8f6366a`) : médiane de 112 s par article sur les 358 enregistrements terminés (`done`) et chronométrés ; 124,6 s si l'on prend le dernier enregistrement de chaque article et garde les 284 qui portent une durée, contre 0,55 s pour les plongements. 251 articles sur 609 ont pour dernier statut un échec, enregistré avant la correction du 2026-12-03 (revue, constat M9). C'est le coût principal de GraphRAG.

## Exercice

1. Vérifiez le score de A2.
2. Pourquoi diviser par ln(2 + df) plutôt que ne rien diviser ?
3. Avec top_k = 8, combien de places sont réservées au graphe ? Et avec top_k = 3 ?
4. Le reclasseur classe A2 9ᵉ sur 10. Avec top_k = 4, A2 entre-t-il dans la sélection `graphrag` ?

## Solution

1. 1/ln(2+2) + 0,5/ln(2+1) = 0,7213 + 0,4551 = **1,1765** (sortie §9, vérifié).
2. Une entité mentionnée par presque tous les passages (le nom de l'entreprise, par exemple) relierait tout à tout. L'amortissement par ln(2 + df) réduit son poids. Le 2 évite ln(1) = 0 pour df = 0 et une division par une valeur nulle.
3. slots = min(2, top_k // 2, nombre de passages atteints). Avec top_k = 8 : min(2, 4, …) = **2**. Avec top_k = 3 : min(2, 1, …) = **1**.
4. Oui, si A2 est le premier passage atteint par le graphe. `_select` prend les k − slots = 2 premiers du reclassement, puis les passages du graphe dans l'ordre de leur score de graphe, quel que soit leur rang de reclassement, pourvu qu'ils soient dans le classement.
