# RAGIFY academic evaluation addendum / Complément au rapport

7 December / décembre 2026

| Measure / Mesure | Result / Résultat |
| --- | ---: |
| Pages in the source PDF / Pages du PDF source | 42 |
| Native section headings / Titres de section extraits | 66 |
| Chunks with source-derived labels / Fragments associés à une section vérifiée | 78 / 208 |
| All reference spans in the top eight / Références complètes parmi les huit premiers résultats | 91 / 100 |
| All reference spans in the packed model context / Références complètes dans le contexte préparé pour le modèle | 90 / 100 |

## English

The updated parser and chunker rebuilt a separate local index from one private French ISO 9001:2015 PDF. Sparse BM25 selected the top eight excerpts. The benchmark contains 100 answerable and 20 unsupported questions, plus eight supplemental probes tracked separately. References were checked after retrieval and did not influence clause assignment or ranking. The hosted index was unchanged.

These results measure retrieval and prompt packing, not answer quality. The earlier 28% and 82% were reply rates with frozen excerpts. No new model answers were generated for this update. Accuracy, refusal rates and citation grounding from fresh ingestion remain to be measured.

The current backend worktree passed 152 tests, with 13 skipped, in the cached Python 3.14 environment with FastAPI 0.165.1 and OpenTelemetry API 1.45.3. A separate cached environment with OpenTelemetry API 1.46.0 hit a logger signature mismatch in 11 API tests; the compatible rerun passed those tests. No production dependency settings were changed.

## Français

Le parseur et le découpage mis à jour ont permis de reconstruire un index local distinct à partir d’un unique PDF privé de la norme ISO 9001:2015 en français. La recherche BM25 a retenu les huit premiers extraits. Le jeu comprend 100 questions auxquelles la source permet de répondre et 20 sans réponse étayée, ainsi que huit cas supplémentaires suivis séparément. Les références ont été contrôlées après la recherche, sans participer à l’attribution des clauses ni au classement. L’index hébergé n’a pas été modifié.

Ces résultats mesurent la recherche et la conservation des passages dans le contexte, pas la qualité des réponses. Les taux précédents de 28 % et 82 % mesuraient la fréquence des réponses sur des extraits figés. Le modèle n’a généré aucune nouvelle réponse pour ce complément. L’exactitude, les refus et l’appui des citations restent à mesurer après la nouvelle indexation.

Sur le code serveur actuellement testé, 152 tests ont réussi et 13 ont été ignorés dans l’environnement Python 3.14, avec FastAPI 0.165.1 et OpenTelemetry API 1.45.3. Avec OpenTelemetry API 1.46.0, un écart de signature du journaliseur a fait échouer onze tests d’API. Ces tests réussissent dans l’environnement compatible. Les dépendances de production n’ont pas été modifiées.
