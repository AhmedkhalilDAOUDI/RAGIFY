# Leçon 10 — Projet de synthèse reproductible

## But

Refaire tout le chemin seul, prédire chaque résultat **avant** de lancer le code, puis vérifier. Si vos prédictions tiennent, vous savez expliquer RAGIFY.

## Reproductibilité

- Le script `labs/fil_rouge.py` n'appelle ni réseau, ni modèle, ni Neo4j. Son exécution est déterministe.
- Sortie de référence, réglages par défaut (top_k 4, budget réduit 150) : `labs/fil_rouge_sortie.json`, sha256 `52e9f4e7fbb7854cee592e59fe77ccb44bd51f69dbcfb80fa3c053626fec4c85` au 2026-12-04, sur le code `main` `658c38b`. Si le code change, l'empreinte peut changer : relancez et comparez les sections, pas seulement l'empreinte.
- Options : `--top-k N`, `--budget N`, `--out fichier.json`.

```bash
DETAILS/RAGIFY_COURSE/labs/run.sh
```

```bash
shasum -a 256 DETAILS/RAGIFY_COURSE/labs/fil_rouge_sortie.json
```

## Étape 1 — Refaire les calculs à la main

Sur papier, sans regarder la sortie :

1. les tokens de la question (leçon 2) ;
2. la contribution de `projet` au score de B4 (indices : df(`projet`) = 4 sur 10, f = 1, avgdl = 14,5 ; comptez vous-même L(B4) en tokens, titre `## Calendrier` compris) ;
3. le score RRF de C3 (rang dense 4, rang BM25 1) ;
4. le score de graphe de B2 (une seule entité, Projet Tournées, df = 4).

## Étape 2 — Changer le nombre de sources

Prédisez, puis lancez `labs/run.sh --top-k 2 --out k2.json` et `--top-k 8 --out k8.json` :

1. Combien de places le graphe reçoit-il avec top_k = 2 ?
2. Dans le scénario (a), quelles sont les deux sources de `graphrag` et de `hybrid_rerank` ?
3. Dans le scénario (b), que perd `graphrag` ?
4. Avec top_k = 8, les deux modes diffèrent-ils ?

## Étape 3 — Changer le budget

Avec top_k = 4, trouvez le plus petit budget pour lequel A2 entre dans le contexte. Vérifiez avec `--budget`.

## Étape 4 — Lire le score

Pour la réponse citée, expliquez chaque valeur de la sortie §8 (question avec réponse) : justesse, précision et rappel des citations, couverture.

## Étape 5 — Le dire en deux minutes

Racontez le chemin complet de la question, du fichier à la réponse citée, sans notes. Nommez une limite à chaque étape.

## Solutions (vérifiées en lançant le script)

**Étape 1**

1. `qui consulter sur la base de donnees du projet tournees` (sortie §2).
2. L(B4) = **11** tokens : calendrier, la, mise, en, production, du, projet, est, prevue, pour, mars. idf = ln(1 + 6,5/4,5) = 0,8938 ; dénominateur = 1 + 1,2 · (0,25 + 0,75 · 11/14,5) = 1,9828 ; contribution = 0,8938 · 2,2 / 1,9828 = **0,9917** (sortie §2c). Une erreur fréquente est d'oublier le mot du titre : avec L = 10, on trouverait 1,0238. Comptez avec `tokenize`, pas à l'œil.
3. 1/64 + 1/61 = 0,015625 + 0,016393 = **0,032018** (sortie §4).
4. 1/ln(6) = **0,5581** (sortie §5).

**Étape 2** (fichiers `k2.json`, `k8.json`)

1. min(2, 2 // 2, 3) = **1** place.
2. (a) `graphrag` : **B3, A2** ; `hybrid_rerank` : **B3, C3**. Avec une seule place, le graphe amène quand même A2 : le contexte contient les deux moitiés de la preuve (157 tokens).
3. (b) `graphrag` : **A2, B1** ; `hybrid_rerank` : **A2, B3**. Ici, la place réservée **remplace B3**, l'autre moitié de la preuve, par B1, un passage d'introduction. Le graphe nuit dans ce cas.
4. Non : avec 8 sources sur 10 passages, les deux modes prennent les mêmes 8 passages. Sur un si petit corpus, on ne peut rien conclure, comme à l'essai du 2026-12-02.

**Étape 3** — B3 (77) + C3 (64) + A2 (80) = **221**. Avec `--budget 220`, A2 est écarté et B2 (76) entre à sa place (217 tokens), car le parcours continue après un passage trop gros. Avec `--budget 221`, A2 entre et B2 est écarté.

**Étape 4** — Justesse 1 : « sara benali » est contenu dans la réponse normalisée. Précision des citations 1,0 : les deux documents cités (annuaire, compte rendu) sont des documents de preuve. Rappel 1,0 : les deux documents de preuve sont cités. Couverture 0,667 : 2 phrases citées sur 3, la conclusion « Il faut donc consulter Sara Benali. » n'a pas de marqueur.

**Étape 5** — Exemple de trame :

1. **Import** : validation, empreinte, lecture (OCR si la page n'a pas de texte), découpage par titres en passages localisés. Limite : coupure en fin de page.
2. **Recherche** : BM25 (mots, explicable ; rate A2, promeut B4 à cause de « du ») et dense (sens ; coût réseau) fusionnés par RRF (rangs, k = 60). Limite : la fusion ne rattrape pas un passage mal classé deux fois.
3. **Graphe** : de B3 à Neo4j, puis à A2 (et à Sara Benali par EXPERT_IN), place réservée. Limite : peut aussi remplacer un bon passage (scénario b, top_k 2) ; coût de l'extraction.
4. **Reclassement**. Limite : profondeur de 40 sur un grand corpus.
5. **Contexte** : budget, doublons, raisons enregistrées. Limite : un passage-titre peut écarter un passage utile.
6. **Génération et vérification** : invite `grounded-v1`, citations vérifiées, couverture, abstention par préfixe. Limite : un échec technique ressemble à une abstention dans l'interface.
7. **Évaluation** : protocole figé, appariement, bootstrap, permutation, Holm. État : aucune comparaison exécutée.
