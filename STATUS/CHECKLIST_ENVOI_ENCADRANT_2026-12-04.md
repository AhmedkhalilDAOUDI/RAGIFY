# Liste de contrôle avant envoi à l'encadrant : 4 décembre 2026

Audit en lecture seule, fait le 4 décembre 2026 vers 20 h 15 UTC. Aucun fichier existant n'a été modifié ; aucun appel réseau, aucun envoi, aucun commit.

## Pièces inspectées

| Pièce | Pages | Date du fichier (UTC) | SHA-256 (début) |
|---|---|---|---|
| `RAPPORT ET PRESENTATION/RAGIFY_Synthese_Encadrant_FR.pdf` | 2 | 4 déc., 20:02 | `9a78541352e4` |
| `RAPPORT ET PRESENTATION/RAGIFY_Tableau_Avancement_FR.pdf` | 1 | 4 déc., 20:02 | `bc8506cc0751` |
| `RAPPORT ET PRESENTATION/Final_Report_FR.pdf` et `.docx` | 57 | 4 déc., 19:59 | `3785816cda47` (PDF) |
| `RAPPORT ET PRESENTATION/Final_Report_EN.pdf` et `.docx` | 56 | 4 déc., 19:59 | `c5abd7a11164` (PDF) |
| `RAPPORT ET PRESENTATION/DEFENSE_DRAFT/Defense_Deck_EN.pdf` et `Defense_Rehearsal_EN.md` | 9 | 4 déc., 18:36 | `9ad519725259` (PDF) |

Méthode : extraction du texte (`pdftotext`, python-docx), rendu visuel de la page de garde FR et EN, de la synthèse et du tableau, et comparaison avec les sources, le journal d'indexation et `git`. Les comptes de tests ont été relancés hors ligne, sans identifiants : `env -u NVIDIA_API_KEY -u NEO4J_PASSWORD -u NEO4J_URI UV_OFFLINE=1 bash scripts/test.sh -q -p no:cacheprovider` donne **153 réussis, 13 ignorés**, et l'interface **12 sur 12**.

## Vérifié et conforme

- [x] **Synthèse et tableau, tests** : « 153 tests Python réussis, 13 ignorés ; 12 tests d'interface » correspond à la relance hors ligne.
- [x] **Synthèse et tableau, graphe** : « 609 articles ; 358 indiqués comme terminés, 251 en échec, avant correction de la règle de statut, à revalider dans la base » correspond au journal (`index_log.jsonl`, empreinte `98956368…5761`). Le texte ne parle ni de couverture en direct ni de comparaison. Le pourcentage de 58,8 % est juste (358 sur 609) et il est étiqueté « couverture historique, pas état en direct ».
- [x] **Absence de résultat comparatif** : la synthèse (« aucun gain de GraphRAG ne peut encore être affirmé »), le tableau, les deux rapports, le support et les notes de répétition ne prétendent aucune amélioration.
- [x] **C1 et citations** : C1 a sa propre consigne (synthèse, support). Les citations sont contrôlées et leur couverture mesurée, sans garantie phrase par phrase (synthèse, rapports).
- [x] **Essai à blanc de trois articles** : conforme à `EXPERIMENTS/Offline_Readiness_20261204/PILOT_PREFLIGHT.md`.
- [x] **Calculs du tableau** : 4 sur 5 donne 80 %, 3 sur 5 donne 60 %, 3 sur 4 donne 75 %. Les éléments « prêts » et « à faire » correspondent à ces nombres.
- [x] **Pages de garde FR et EN, PDF et DOCX** : les trois champs non confirmés (organisme d'accueil, encadrant professionnel, date de soutenance) ont disparu. Il ne reste aucun crochet, ni « Soutenu le », ni « Organisme ». Nom, titre, encadrant pédagogique et année sont présents, et le rendu est propre.
- [x] **Rapport EN** : aucune formule « même nombre de sources dans toutes les conditions » ne subsiste.

## À corriger ou à trancher avant l'envoi

1. **Le rapport parle de « graphe complet », la synthèse parle de statuts historiques.** Les rapports écrivent « Articles dont le graphe est complet : 358 sur 609 » (tableau 7.3 ; EN : Table 7.3, « Articles with a complete graph ») et « le graphe ne l'est que pour 358 articles sur 609 » (§7.10 ; EN : « complete for only 358 of 609 »). La synthèse et le tableau disent, à juste titre, « indiqués comme terminés dans le journal, à revalider ». Il faut aligner les rapports sur cette formulation, sans quoi l'encadrant lira deux affirmations différentes.
2. **Deux comptes de tests sans explication.** Les rapports citent 145 réussis, 14 ignorés et 17 tests d'interface pour l'instantané publié `d07fe38`. La synthèse et le tableau citent 153, 13 et 12 sans dire de quelle version il s'agit. C'est la version de travail locale, qui contient des modifications non commitées, dont l'épinglage d'`opentelemetry-api`. Il faut ajouter cette précision dans la synthèse ou le tableau.
3. **Temps du verbe dans la synthèse (p. 2).** « Les paramètres sont fixés à partir du jeu de développement avant d'examiner les résultats » se lit comme un fait accompli. Aucune exécution de développement n'a eu lieu, et la règle de sélection attend validation. Écrire plutôt « seront fixés ».
4. **Nom de l'auteur.** Le support porte « Ahmed Khalil Daoudi ». Les rapports, la page de garde, la synthèse et le tableau portent « Khalil Daoudi » ou « Khalil DAOUDI ». Khalil choisit la forme à garder partout.
5. **Renvois du support.** La diapositive de la question de recherche cite « §§1.5–1.7 » (Objectifs, Méthodologie, Contributions), alors que le cas multi-sauts est au §1.2 et les questions de recherche au §1.4. Le renvoi « §8.5 » (Limites) est correct.
6. **Version citée dans le support.** Le support cite « Public design revision 2fe9110 » ; les rapports nomment l'instantané public `d07fe38`. D'après `git`, `2fe9110` est un ancêtre de la branche `publish`, dont la tête locale est `d07fe38`. Mieux vaut citer `d07fe38`, ou préciser que la révision est incluse dans `d07fe38`. L'état réel de GitHub n'a pas été vérifié, faute d'accès réseau.
7. **Document superflu.** `STATUS/STATUT_ENCADRANT_2026-12-04.md` et sa version PDF de 4 pages affichent l'ancien compte de 151 tests réussis. Ne pas les joindre, ou les remplacer par la synthèse.

## Limites restantes, à mentionner si l'encadrant pose la question

- Aucune évaluation comparative n'a été exécutée (C1 à C6) ; aucune question de recherche n'a de réponse empirique.
- Les comptes de graphe (358 et 251) sont des statuts historiques du 2 décembre, antérieurs aux corrections. L'état réel de la base n'a pas été consulté.
- Deux décisions de méthode restent à prendre avant les résultats : la règle de sélection de la meilleure condition et le traitement des échecs techniques dans l'abstention.
- Les modifications de préparation de l'évaluation (point de reprise, planificateur, statut strict, épinglage) sont locales et non commitées.
- Le support de soutenance existe en anglais seulement, dans `DEFENSE_DRAFT/`. Son titre « MDSE FINAL PROJECT » diffère de l'intitulé officiel « Executive Master Data Engineering ».
- La page de garde EN garde les libellés institutionnels en français (« Rapport de projet professionnel », « Réalisé par »), ce qui est cohérent avec le modèle de l'école.
- La version diffusée de l'interface n'a pas été vérifiée de bout en bout (point « à faire » du tableau).

## Blocage

Aucun blocage technique. L'envoi dépend des points 1 à 4 ci-dessus. Les points 1, 3 et 5 demandent une modification des rapports, de la synthèse ou du support, qui sort du périmètre de cet audit.
