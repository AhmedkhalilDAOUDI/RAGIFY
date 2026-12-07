# Leçon 4 — Recherche hybride, fusion RRF et reclassement

## Intuition

On a deux classements qui se trompent différemment : BM25 (mots exacts) et dense (sens). On veut un seul classement qui garde le meilleur des deux.

**Problème** : leurs scores ne sont pas comparables. Un BM25 de 4,3 et un cosinus de 0,95 ne sont pas sur la même échelle. Additionner les scores n'a pas de sens.

**Solution de RRF** (*Reciprocal Rank Fusion*, Cormack et al., 2009) : oublier les scores et n'utiliser que les **rangs**.

```
RRF(d) = somme sur les listes de  poids / (k + rang de d dans la liste)        k = 60, poids égaux
```

Un passage absent d'une liste n'en reçoit rien. Le k = 60 aplatit les écarts : être 1ᵉʳ (1/61) ou 3ᵉ (1/63) diffère peu. Ce qui compte surtout, c'est d'être bien placé **dans les deux** listes.

## Exemple fil rouge (fusion réelle, sur le classement BM25 réel et le classement dense jouet)

Sortie §4 (dans la sortie, la clé `0` = rang dense, `1` = rang BM25) :

| Rang fusionné | Passage | Rang dense | Rang BM25 | Score RRF |
|---|---|---|---|---|
| 1 | B3 | 1 | 3 | 0,032266 |
| 2 | C3 | 4 | 1 | 0,032018 |
| 3 | C2 | 3 | 6 | 0,031025 |
| 4 | B1 | 5 | 4 | 0,031010 |
| 5 | B4 | 8 | 2 | 0,030835 |
| 6 | C1 | 2 | 8 | 0,030835 |
| 8 | A2 | 7 | 7 | 0,029851 |
| 9 | A1 | 9 | absent | 0,014493 |

Ce qu'on y voit :

- **B3 passe 1ᵉʳ** alors qu'il n'est premier que d'une liste : il est bon dans les deux.
- **B4 et C1 sont à égalité exacte** (1/68 + 1/62 dans les deux cas). Le code départage par identifiant de passage (`retrieval/fusion.py:38-41`) : le classement est donc déterministe, et deux exécutions identiques donnent le même ordre.
- **A1 et A3, absents de BM25**, sont loin derrière : une seule liste leur donne des points.
- **A2 reste 8ᵉ.** La fusion ne crée pas d'information : si les deux recherches classent mal un passage, la fusion le classe mal aussi.

Le code propose aussi une fusion par scores normalisés min-max (`retrieval/fusion.py:42`, `min_max`). RAGIFY utilise RRF par défaut.

## Reclassement (*reranking*)

Les deux premières recherches sont rapides parce qu'elles comparent la question à chaque passage **séparément** : un vecteur contre un vecteur, des mots contre des mots. Un **reclasseur** (*cross-encoder*) lit la question **et** le passage ensemble, dans un même réseau, et donne un score de pertinence. Il est plus précis mais beaucoup plus lent. On ne le passe donc que sur les meilleurs candidats.

| Élément | Valeur réelle | Où |
|---|---|---|
| Modèle | `nvidia/nemotron-3.5-rerank-1b`, hébergé | `backend/nim/client.py:187` (`rerank`) |
| Profondeur | 40 candidats fusionnés, jamais moins que le nombre de sources demandé | `pipeline/service.py:240` (`_depth`) |
| Score | un **logit** brut par passage, comparable seulement à l'intérieur d'une même question | `client.py`, champ `logit` |

`_depth` = max(min(40, candidats), top_k). Avec 40 candidats et 8 sources : 40.

Dans le fil rouge, les scores du reclasseur sont **jouets** (sortie §6) : deux scénarios, selon que le reclasseur sous-note ou note bien A2. Avec 10 passages et une profondeur de 40, le reclasseur voit **tout le corpus**. Dans le scénario (a), le mode `hybrid_rerank` garde B3, C3, C2, B4 : la moitié de la réponse (A2) manque. Sur un vrai corpus de 7 485 passages, la profondeur de 40 laisse au contraire de côté presque tout le corpus.

## Les six modes, en une phrase chacun

| Mode (code) | Condition | Ce qui tourne |
|---|---|---|
| `llm_only` | C1 | aucun document, invite distincte |
| `dense` | C2 | plongement de la question + index vectoriel |
| `sparse` | C3 | BM25 |
| `hybrid` | C4 | dense + BM25 + RRF |
| `hybrid_rerank` | C5 | C4 + reclasseur sur 40 candidats |
| `graphrag` | C6 | C4 + expansion par le graphe + reclasseur + places réservées (leçon 5) |

Le graphe d'exécution (LangGraph) est déclaré dans `pipeline/service.py` vers les lignes 158-171 : `dense` et `sparse` partent en parallèle, `fuse` les attend, puis la suite dépend du mode.

## Exercice

1. Vérifiez le score RRF de B3.
2. Pourquoi ne pas simplement additionner le cosinus et le score BM25 ?
3. Un passage est 1ᵉʳ en dense et absent de BM25. Un autre est 10ᵉ dans les deux listes. Lequel RRF préfère-t-il (k = 60) ?

## Solution

1. 1/(60+1) + 1/(60+3) = 0,016393 + 0,015873 = **0,032266** (sortie §9, vérifié contre le code).
2. Les échelles diffèrent (BM25 sans borne supérieure, cosinus entre −1 et 1) et dépendent de la question et du corpus. Une somme brute serait dominée par BM25. Il faudrait normaliser (min-max) ; RRF évite cette étape en n'utilisant que les rangs.
3. Premier : 1/61 = 0,016393. Second : 2/70 = 0,028571. **Le second l'emporte** : RRF récompense l'accord entre les deux listes plus qu'une seule première place.
