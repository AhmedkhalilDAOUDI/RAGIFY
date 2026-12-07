# Leçon 3 — Vecteurs, plongements et cosinus

## Intuition

BM25 rate A2 parce que « experte Neo4j » et « base de données » ne partagent aucun mot. Pourtant, un humain voit que les deux parlent de stockage de données. Il faut une représentation du **sens**.

Un **plongement** (*embedding*) est une liste de nombres (un vecteur) produite par un réseau de neurones. Le modèle est entraîné pour que deux textes de sens proche donnent deux vecteurs proches. On compare alors des directions, et non plus des mots.

Mesure de proximité : le **cosinus** de l'angle entre deux vecteurs.

```
cos(u, v) = (u · v) / (‖u‖ · ‖v‖)        de −1 (opposés) à 1 (même direction)
```

Le cosinus ignore la longueur des vecteurs : un passage long et un passage court sur le même sujet restent proches.

## Exemple fil rouge (JOUET)

Le vrai modèle produit 2 048 nombres sans signification lisible. Pour voir la mécanique, le script donne à chaque passage **3 axes choisis à la main** : [logistique/projet, données/stockage, personnes]. La question vaut [0,5 ; 0,8 ; 0,3].

Classement dense jouet (sortie §3) :

| Rang | Passage | Cosinus |
|---|---|---|
| 1 | B3 (base de données du projet) | 0,953 |
| 2 | C1 (introduction du guide de sécurité) | 0,852 |
| 3 | C2 (mots de passe des bases) | 0,843 |
| 7 | A2 (Sara Benali) | 0,543 |

Les vecteurs sont inventés : ce tableau **ne dit rien** de la qualité du vrai modèle. Il montre seulement que la recherche dense peut trouver B3 en tête sans aucun mot commun obligatoire, et qu'un passage peut rester mal classé si son sens est loin de la question. A2 parle surtout de personnes, et la question est surtout « données ». Le passage décisif peut donc être manqué par les deux recherches à la fois : c'est ce qui motive l'expansion par le graphe (leçon 5).

Calcul de B3 : u = [0,5 ; 0,8 ; 0,3], v = [0,5 ; 0,8 ; 0]. u·v = 0,25 + 0,64 = 0,89 ; ‖u‖ = √0,98 = 0,9899 ; ‖v‖ = √0,89 = 0,9434. cos = 0,89 / 0,9339 = **0,953**.

## Ce que fait le vrai RAGIFY

| Élément | Valeur réelle | Où |
|---|---|---|
| Modèle | `nvidia/nemotron-3.5-embed-1b`, hébergé (NVIDIA NIM) | `.env` (`NVIDIA_EMBEDDING_MODEL`), `DETAILS/NVIDIA_NIM_MODELS.txt` |
| Dimension | 2 048 | vérifiée en direct le 2026-12-02 (`EXPERIMENTS/results/nim_discovery/`) |
| Type d'entrée | `passage` à l'indexation, `query` pour la question | `backend/nim/client.py:152` (`embed`) |
| Lots | 32 textes par requête ; troncature à la fin (`truncate: END`) | `backend/nim/config.py:42`, `client.py:165` |
| Index | index vectoriel Neo4j, similarité cosinus, propriété `owner` déclarée comme filtre **dans** l'index | `retrieval/store.py:74-76` |
| Recherche | clause Cypher 25 `SEARCH … VECTOR INDEX … WHERE c.owner = $o LIMIT $k` | `retrieval/store.py:155` (`dense_search`) |
| Garde-fou | modèle et dimension enregistrés ; si la configuration change, refus de démarrer (`IndexModelMismatch`) | `retrieval/store.py:62` |

Deux points à savoir expliquer :

- **Pourquoi `query` et `passage` ?** Ces modèles sont entraînés de façon asymétrique : une question courte et un passage long ne s'écrivent pas pareil. Le type d'entrée dit au modèle de quel côté il encode.
- **Pourquoi le filtre dans l'index ?** Si l'on cherchait les 40 voisins les plus proches parmi **tous** les utilisateurs, puis qu'on filtrait par propriétaire, on pourrait en garder moins de 40, voire zéro. Avec le filtre dans l'index, les k voisins sont calculés parmi les seuls passages du propriétaire.

Aucun modèle ne tourne sur la machine : le MacBook Air M2 (8 Go) n'aurait pas la mémoire nécessaire, et la consigne l'interdit. Chaque plongement est un appel réseau facturé au quota de la clé.

## Forces et limites

| Dense | Lexical (BM25) |
|---|---|
| trouve des paraphrases et des synonymes | trouve les correspondances exactes (codes, noms rares, références) |
| scores peu lisibles | chaque point de score s'explique par un mot |
| dépend d'un modèle et d'un appel réseau | calcul local, instantané (0,2 ms dans l'essai du 2026-12-02) |
| peut confondre des sujets voisins (C2 « bases de données » contre B3) | rate les reformulations (A2) |

D'où l'idée de combiner les deux (leçon 4).

## Exercice

1. Calculez le cosinus jouet de C3 = [0 ; 0,8 ; 0] avec la question [0,5 ; 0,8 ; 0,3].
2. On remplace le modèle de plongement par un modèle de 4 096 dimensions sans réindexer. Que se passe-t-il ?
3. Pourquoi la recherche dense seule ne suffit-elle pas pour une question contenant une référence exacte comme « clause 7.3 » ?

## Solution

1. u·v = 0,64 ; ‖v‖ = 0,8 ; cos = 0,64 / (0,9899 · 0,8) = **0,8081** (sortie §3, rang 4).
2. Au démarrage, la dimension et le modèle enregistrés dans Neo4j diffèrent de la configuration : RAGIFY refuse de démarrer et demande une réindexation complète (`IndexModelMismatch`). Même à dimension égale, mélanger deux modèles comparerait des vecteurs de deux espaces sans rapport.
3. Le plongement résume le sens global. Un numéro de clause pèse très peu dans ce résumé, alors que BM25 lui donne un IDF élevé s'il est rare. La recherche hybride garde cette force.
