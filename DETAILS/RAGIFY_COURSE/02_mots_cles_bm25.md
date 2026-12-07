# Leçon 2 — Mots-clés et BM25

## Intuition

Première idée pour trouver un passage : chercher ceux qui contiennent les mots de la question. Trois règles affinent cette idée :

1. **Un mot rare compte plus qu'un mot fréquent.** « Neo4j » dans 2 passages sur 10 est plus informatif que « de », qui est partout. C'est l'IDF (*inverse document frequency*).
2. **Répéter un mot aide, mais de moins en moins.** Le 5ᵉ « Neo4j » d'un passage apporte peu de plus que le 2ᵉ. C'est la saturation, réglée par **k₁**.
3. **Un passage long contient plus de mots par hasard**, donc on le pénalise un peu. C'est la normalisation par la longueur, réglée par **b**.

BM25 (*Best Matching 25*, Robertson et Zaragoza) combine ces trois règles. C'est la recherche lexicale (*lexical* ou *sparse retrieval*) de RAGIFY.

## La formule, telle que le code la calcule

Pour chaque terme t de la question et chaque passage d qui le contient :

```
idf(t)        = ln(1 + (N − df + 0,5) / (df + 0,5))
contribution  = qf · idf(t) · f · (k₁ + 1) / ( f + k₁ · (1 − b + b · L / avgdl) )
score(d)      = somme des contributions des termes de la question
```

- N : nombre de passages ; df : nombre de passages contenant t.
- f : nombre d'occurrences de t dans d ; qf : nombre d'occurrences de t dans la question.
- L : longueur de d en tokens ; avgdl : longueur moyenne des passages.
- RAGIFY : **k₁ = 1,2**, **b = 0,75** (`retrieval/bm25.py:20-21`).

Le `1 +` dans l'IDF garantit un IDF toujours positif : un terme présent partout ne fait jamais baisser un score. Le code garde **chaque contribution** (`ScoredHit.term_contributions`) : la vue détaillée de l'interface montre ainsi quel mot a rapporté combien.

## La tokenisation d'abord

BM25 compare des **tokens**, pas des mots bruts. Le tokeniseur de RAGIFY (`retrieval/tokenize.py:24`) :

- met en minuscules (*casefold*) ;
- retire les accents (normalisation NFKD) : « données » devient `donnees` ;
- découpe sur tout ce qui n'est ni lettre ni chiffre ;
- ne fait **pas** de racinisation (*stemming*), volontairement : « base » et « bases » restent deux tokens différents (commentaire `tokenize.py:7-8`) ;
- **garde les mots vides** (*stopwords*) par défaut : la liste FR/EN existe (`tokenize.py:9`), mais `BM25Index()` est créé avec `stopwords=False`, en production aussi (`pipeline/service.py:93`).

Sortie §2 : la question donne `qui, consulter, sur, la, base, de, donnees, du, projet, tournees`.

## Exemple fil rouge

Classement BM25 réel (sortie §2c) :

| Rang | Passage | Score | D'où vient le score |
|---|---|---|---|
| 1 | C3 (sauvegardes) | 4,3412 | base 1,594 · donnees 1,232 · la 0,962 · de 0,554 |
| 2 | B4 (calendrier) | 4,1942 | **du 2,211** · la 0,992 · projet 0,992 |
| 3 | B3 (base de données) | 4,0721 | base, donnees, projet, tournees, de |
| 4 | B1 (titre du compte rendu) | 4,0609 | tournees, projet, la, de |
| 7 | A2 (Sara Benali) | 0,5278 | de seulement |

Trois leçons :

1. **Le bon passage pour la moitié de la réponse (B3) n'est que 3ᵉ.** C3 parle de « la base de données » sans rapport avec le projet, mais a les mêmes mots.
2. **Un mot vide rare peut fausser le classement.** « du » n'apparaît que dans B4 (« du projet »). Son IDF est donc élevé, et il apporte à lui seul 2,2 points à un passage sur le calendrier. Avec les mots vides retirés (sortie §2e, réglage que RAGIFY n'utilise **pas**), B3 passe 1ᵉʳ et B4 tombe au 6ᵉ rang.
3. **A2, l'autre moitié de la réponse, est presque invisible** : il ne partage avec la question que « de ». Il dit « experte Neo4j », alors que la question dit « base de données ». C'est la limite structurelle du lexical : **pas de correspondance de sens** (*vocabulary mismatch*).

## Dans le code

- `retrieval/bm25.py:17` : `BM25Index` (ajout, suppression, `search` ligne 57, sérialisation).
- `pipeline/service.py:88` : `_owner_bm25`, un index **par propriétaire**, reconstruit depuis Neo4j au premier besoin.
- `pipeline/service.py` : nœud `_sparse`, qui garde pour la trace les contributions par terme.
- Tests : `tests/test_bm25.py`.

Pourquoi BM25 dans le backend et pas dans Neo4j ? D'après la documentation de Neo4j consultée en phase 1, la recherche plein texte n'est pas documentée comme du BM25. Le calcul a donc été écrit dans le backend pour le contrôler et l'expliquer (décision D-005, `DETAILS/IMPLEMENTATION_JOURNAL.txt`).

## Exercice

1. Avec N = 10, avgdl = 14,5 et df(`tournees`) = 3, calculez la contribution de `tournees` au score de B1 (f = 1, L = 9 tokens, qf = 1).
2. Pourquoi la contribution de `tournees` est-elle plus forte dans B1 que dans B3 (0,9236), alors que le mot y apparaît une fois dans les deux ?
3. Faut-il retirer les mots vides dans RAGIFY ? Donnez un argument pour et un contre.

## Solution

1. idf = ln(1 + (10 − 3 + 0,5)/(3 + 0,5)) = ln(1 + 2,1429) = **1,1451**. Dénominateur : 1 + 1,2 · (0,25 + 0,75 · 9/14,5) = 1 + 1,2 · 0,7155 = 1,8586. Contribution = 1,1451 · 1 · 2,2 / 1,8586 = **1,3555** (sortie §9, vérifié par assertion contre le code).
2. B1 est plus court que la moyenne (9 tokens contre 14,5) et B3 plus long. La normalisation par b = 0,75 favorise le passage court, où le mot pèse une plus grande part du texte.
3. Pour : le fil rouge montre qu'un mot vide rare (« du ») peut promouvoir un passage hors sujet. Contre : la liste est générique ; retirer un mot peut casser une correspondance exacte voulue (« qui » dans une question de type « qui… », noms propres courts). De plus, le protocole d'évaluation fige les réglages : ce choix ne peut changer qu'avant l'exécution, sur le jeu de développement, et en étant consigné. Le changer n'est pas prévu dans les quatre paramètres ajustables du protocole.
