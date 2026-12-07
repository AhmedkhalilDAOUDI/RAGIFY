# Seconde revue du rapport français : style, avec Humanizer 4.0.0 (2026-12-04)

Objet : les sources `RAPPORT ET PRESENTATION/source/fr/` et `Final_Report_FR.pdf` (54 pages, sha256 `8b6c1dca…79a2`). C'est la version reconstruite après la décision B1 (`d07fe38` pour le système, `main` pour la chaîne d'évaluation). Revue en lecture seule : aucune source ni aucun export n'a été modifié.

**Outil.** Humanizer 4.0.0 (`~/.claude/skills/humanizer/SKILL.md`, `version: "4.0.0"`) a été chargé par l'outil Skill : cela a fonctionné, sans passer par la lecture manuelle du fichier. La grille appliquée est celle de la compétence (§1 à §26). Les numéros § ci-dessous renvoient à ses motifs. Les motifs de l'anglais ont été transposés au français : « non pas X mais Y », formules de clôture, triades, gras décoratif, gonflement, phrases sur le document lui-même. Les guillemets « » sont la norme française et ne sont pas relevés.

**Pages.** p. N = numéro imprimé ; PDF N = page physique (Résumé = p. ii, PDF 3 ; chapitre 1 = p. 1, PDF 12).

**Règle suivie.** Chaque remplacement garde les faits, les chiffres, les citations `[@…]`, les limites et les mises en garde. Quand un passage est aussi factuellement inexact (relevé dans `REVIEW_FR_p18.md`), le remplacement corrige le fait et le signale par « (fait : Mx) ».

## Bilan rapide

Le texte est déjà sobre : aucun tiret cadratin (—) dans les cinq fichiers revus, très peu de mots typiques des modèles, et les mises en garde sur l'absence de résultats sont claires. Les tics restants sont structurels :

1. **Paragraphes à étiquette en gras** (§19) au ch. 8 et aux perspectives du ch. 9.
2. **Clôtures qui répètent** (§2) : synthèses de chapitre et phrases du type « C'est la limite principale du travail. ».
3. **Gonflement** (§13) : « la manière standard », « le constat le plus net », « oriente tout le projet ».
4. **Mises en scène** (§3, §4) : « Cette question a deux faces », « un besoin simple à énoncer ».
5. **Garanties plus fortes que le code** : « chaque phrase est citée », « conclure sans biais ». Ce sont à la fois des tics de style et des erreurs de fait.

Les tirets demi-cadratins (–) restants sont des notations (C6–C5, cellules vides de tableau) : à garder.

## Priorités

| Priorité | Lieu | Pourquoi |
|---|---|---|
| 1 | Résumé, ch. 9 §9.1 : « chaque phrase est reliée / est citée » | promesse que le code ne tient pas (fait : M6) ; le jury peut la tester |
| 2 | Ch. 8 §8.1 et ch. 9 §9.2 : paragraphes à étiquette en gras | motif le plus visible de tout le rapport |
| 3 | Fins de chapitre 7, 8 et 9 | trois clôtures du même moule |
| 4 | Ch. 1 §1.1, §1.3 et ch. 8 §8.4 : gonflement et affirmations sans source | faits à préserver, formules à retirer |

## Résumé (p. ii, PDF 3)

| # | Original | Motif | Remplacement proposé |
|---|---|---|---|
| R1 | « de les interroger en obtenant des réponses dont chaque phrase est reliée au passage source. » | garantie trop forte (fait : M6) | « de les interroger et d'obtenir des réponses citées : chaque citation renvoie au passage source, et le système mesure la part des phrases citées. » |
| R2 | « La génération augmentée par la recherche (RAG) répond à ce problème en fournissant au modèle des passages retrouvés dans les documents, mais elle traite ces passages indépendamment les uns des autres. » | correct ; seule la fin reste vague | « La génération augmentée par la recherche (RAG) fournit au modèle des passages retrouvés dans les documents, mais elle classe chaque passage séparément, sans tenir compte des liens entre documents. » |
| R3 | « Le système est implémenté et testé (tests unitaires et d'intégration, essais de bout en bout sur des services réels). » | correct ; il manque la précision sur la version, qu'un lecteur du seul résumé n'aura pas | « Le système est implémenté et testé (tests unitaires et d'intégration, essais de bout en bout sur des services réels) ; le code décrit est l'instantané public du dépôt, complété par deux corrections de la chaîne d'évaluation. » (facultatif) |

Le dernier paragraphe (« La campagne d'évaluation comparative n'a pas encore été exécutée… ») est à garder tel quel : c'est la mise en garde principale, et elle est nette.

## Chapitre 1 — Introduction générale

| # | Lieu | Original | Motif | Remplacement proposé |
|---|---|---|---|---|
| I1 | §1.1, p. 1 | « La recherche par mots-clés, longtemps la seule aide disponible, renvoie des documents plutôt que des réponses et échoue dès que la question n'emploie pas les mêmes mots que le texte. » | §13 gonflement (« longtemps la seule ») ; affirmation absolue (« échoue dès que ») | « La recherche par mots-clés renvoie des documents plutôt que des réponses, et elle peut manquer un passage qui n'emploie pas les mêmes mots que la question. » |
| I2 | §1.1, p. 1 | « Mais un LLM utilisé seul ne connaît pas les documents privés d'une organisation, et il peut produire des réponses plausibles mais fausses, un phénomène appelé hallucination [@huang2023hallucination]. » | deux « mais » dans la même phrase | « Un LLM utilisé seul ne connaît pas pour autant les documents privés d'une organisation, et il peut produire des réponses plausibles et fausses : c'est ce qu'on appelle une hallucination [@huang2023hallucination]. » |
| I3 | §1.1, p. 1 | « Cette architecture est devenue la manière standard d'interroger une base documentaire privée avec un LLM. » | §13 gonflement, sans source pour la prévalence (fait : E12) | « Cette architecture permet d'interroger une base documentaire privée avec un LLM sans réentraîner le modèle. » |
| I4 | §1.2, p. 1 | « Cette exigence de traçabilité oriente tout le projet : chaque phrase factuelle de la réponse doit porter une citation qui renvoie à un passage stocké, et le système doit savoir dire qu'il ne dispose pas de preuves suffisantes plutôt qu'inventer une réponse. » | §13 (« oriente tout le projet ») ; §1 contraste « plutôt qu'inventer » sans contradicteur | « Le projet en tire deux exigences : chaque phrase factuelle de la réponse doit porter une citation vers un passage stocké, et, si les passages ne suffisent pas, le système doit le dire. » |
| I5 | §1.3, p. 1 | « …et comment mesurer honnêtement ce que chaque technique de recherche… apporte à la qualité des réponses ? » | §4 adverbe de mise en scène | « …et comment mesurer, à conditions égales, ce que chaque technique de recherche… apporte à la qualité des réponses ? » |
| I6 | §1.3, p. 2 | « Cette question a deux faces. La première est une face d'ingénierie : … La seconde est une face expérimentale : définir des conditions comparables, des métriques et un protocole statistique qui permettent de conclure sans biais sur l'apport de chaque composant. » | §4 annonce mise en scène ; « sans biais » promet trop | « Elle demande d'abord un travail d'ingénierie : concevoir et réaliser un système complet… (suite inchangée). Elle demande ensuite un protocole : des conditions comparables, des métriques et des tests statistiques qui limitent les biais quand on compare l'apport de chaque composant. » |
| I7 | §1.6, p. 2 | Objectif 4 : « …et exposer en mode « recherche » les classements et scores réels de chaque étape. » | collision de termes (fait : M10) : « mode recherche » contre « modes de recherche » | « …et afficher, dans une vue détaillée, les classements et les scores réels de chaque étape. » (à répercuter partout où « mode recherche » désigne cette vue) |
| I8 | §1.8, p. 3 | « …partageant le même corpus, le même générateur et la même invite, ce qui rend les comparaisons équitables ; » | §13 léger ; « la même invite » est inexact pour C1 (fait : m1) | « …partageant le même corpus et le même générateur, et, de C2 à C6, la même invite, pour comparer les modes à conditions égales ; » |
| I9 | §1.8, p. 3 | « une extraction d'entités et de relations validée par la preuve : chaque relation conservée doit citer un extrait du passage qui l'énonce ; » | formule de jargon (« validée par la preuve ») déjà expliquée après les deux-points | « une extraction d'entités et de relations où chaque relation conservée doit citer un extrait exact du passage qui l'énonce ; » |

À garder : la RQ1 à la RQ4, la méthodologie et l'organisation du rapport (§25 ne s'applique pas à un plan de mémoire, qui est attendu).

## Chapitre 7 — Protocole d'évaluation et état des expériences

| # | Lieu | Original | Motif | Remplacement proposé |
|---|---|---|---|---|
| E1 | intro, p. 32 | « **Aucun résultat comparatif entre les conditions n'est disponible à la date de rédaction** : » | §19 gras | Garder le gras : c'est la mise en garde principale du chapitre, et le seul passage en gras qui porte une information. Aucun changement. |
| E2 | §7.1, p. 32 | « Ce jeu a été retenu parce qu'il correspond au cadre de RAGIFY : un corpus fermé de documents, des questions dont la preuve s'étend sur deux à quatre documents (cas où l'expansion par le graphe pourrait jouer), des articles de preuve de référence pour les métriques de recherche, des réponses courtes pour la justesse et des questions sans réponse pour l'abstention. » | énumération longue mais réelle (cinq critères, chacun vérifié) | Garder. Seul « pourrait jouer » peut devenir « pourrait aider ». |
| E3 | §7.4, p. 33 | « Le juge appartient à la même famille de modèles que le générateur, ce qui peut le rendre indulgent envers ses réponses. » | affirmation présentée comme établie sans source (fait : E14) | « Le juge appartient à la même famille de modèles que le générateur ; il pourrait donc être indulgent envers ses réponses. » |
| E4 | §7.6, p. 34 | « Une exécution n'est valide que sur un index complet : … » (paragraphe de huit phrases) | §11 passif en série, un seul bloc | Couper en deux paragraphes après « …et les tableaux agrégés. ». Le second commence par : « Les enregistrements bruts servent de cache… ». Texte inchangé. |
| E5 | §7.7, p. 34 | « L'extraction du graphe, qui appelle le modèle d'extraction pour chacun des passages, est de loin l'étape la plus longue : environ deux minutes par article en médiane, avec des échecs dus à la charge des services hébergés. » | correct ; « de loin » est appuyé par le chiffre, à garder | Préciser la méthode (fait : m7) : « …environ deux minutes par article en médiane (125 s sur la dernière tentative chronométrée de chaque article), avec des échecs dus à la charge des services hébergés. » |
| E6 | §7.8, p. 35 | « Cet essai a également révélé un défaut de conception : … » | correct ; le paragraphe enchaîne deux essais distincts (fait : m10) | Commencer le paragraphe par : « Un second essai, sur un corpus de quatre passages, a testé l'API complète avec le graphe. » |
| E7 | §7.10, p. 36 | « Le protocole est complet et figé : jeu de données public vérifié, découpage stratifié, métriques de recherche, de génération et de coût, analyse appariée avec correction des comparaisons multiples. L'outillage est implémenté et testé. L'index de recherche est complet, mais le graphe ne l'est que pour 358 articles sur 609, et aucune condition n'a encore été exécutée sur les données de test. Le chapitre suivant discute donc ce que le projet établit et ce qui reste à établir, sans s'appuyer sur des résultats comparatifs. » | §2 récapitulatif ; « implémenté et testé » trop fort (fait : M5) ; §25 dernière phrase sur le document | « Le protocole est figé avant toute exécution sur le test. Les métriques automatiques, le bootstrap et le test de permutation sont implémentés et testés ; le juge et la vérification manuelle restent à brancher. L'index de recherche est complet, le graphe ne l'est que pour 358 articles sur 609, et aucune condition n'a encore été exécutée sur les données de test. » |

À garder : la table des métriques, les menaces sur la validité (étiquettes en gras utiles ici, car chacune nomme une menace distincte), et les trois conséquences de « Il en découle que ».

## Chapitre 8 — Discussion

| # | Lieu | Original | Motif | Remplacement proposé |
|---|---|---|---|---|
| D1 | §8.1, p. 37 | Quatre paragraphes qui commencent par une étiquette en gras : « **Une plateforme RAG complète et fonctionnelle.** », « **La traçabilité.** », « **L'isolation et la robustesse.** », « **Une comparaison à conditions égales.** » | §19 étiquettes en gras sur chaque paragraphe | Retirer le gras et ouvrir chaque paragraphe par sa phrase de fait. Exemples ci-dessous (D2 à D5). |
| D2 | §8.1, p. 37 | « **Une plateforme RAG complète et fonctionnelle.** Les six modes de recherche s'exécutent de bout en bout sur des services réels : … La suite de tests (145 tests Python réussis, 17 tests de l'interface) et les essais de bout en bout en attestent. » | §19 ; doublet « complète et fonctionnelle » ; comptage non daté (fait : m9) | « Les six modes de recherche s'exécutent de bout en bout sur des services réels : … (liste inchangée). La suite de tests de l'instantané publié (145 tests Python réussis, 17 tests de l'interface) et les essais de bout en bout le montrent. » |
| D3 | §8.1, p. 37 | « **La traçabilité.** Chaque citation renvoie à un passage stocké… En mode recherche, l'utilisateur voit… Ce niveau de transparence répond au manque de traçabilité relevé au chapitre 3. » | §19 ; §2 clôture qui qualifie ; collision « mode recherche » | « Chaque citation renvoie à un passage stocké, avec son document et sa page ; les numéros de source invalides sont rejetés ; la couverture des citations est mesurée pour chaque réponse. Dans la vue détaillée, l'utilisateur voit les rangs dans chaque liste, les contributions des termes BM25, les scores de reclassement et les chemins du graphe, ce qui répond au manque de traçabilité relevé au chapitre 3. » |
| D4 | §8.1, p. 37 | « **L'isolation et la robustesse.** Les essais ont vérifié qu'un utilisateur ne retrouve aucun passage… Ce dernier point repose sur un seul essai : il montre que les protections fonctionnent dans ce cas, non qu'elles résistent à toute attaque. » | §19 ; « robustesse » plus fort que la preuve. Le contraste « non que » est **à garder** : il corrige une lecture qu'un jury pourrait faire (§1, exception) | « Les essais ont vérifié qu'un utilisateur ne retrouve aucun passage d'un autre utilisateur et ne peut pas supprimer ses documents, et qu'une instruction injectée dans un document a été ignorée par les modèles d'extraction testés. Ce dernier point repose sur un seul essai : il montre que les protections fonctionnent dans ce cas, non qu'elles résistent à toute attaque. » |
| D5 | §8.1, p. 37 | « **Une comparaison à conditions égales.** … Cette conception, ainsi que le protocole figé avant toute exécution, répondent au manque de comparaisons contrôlées identifié dans la littérature. » | §19 ; affirmation sur la littérature sans source précise (fait : E11) | « Les six conditions ne diffèrent que par le mode de recherche, et le graphe dispose d'emplacements réservés à l'intérieur du même nombre de sources. Avec le protocole figé avant toute exécution, cette conception permet de comparer l'apport de chaque composant à conditions égales. » |
| D6 | §8.4, p. 38 | « Le coût de l'extraction est le constat le plus net du projet. Sur le jeu d'évaluation, l'extraction a demandé environ deux minutes par article en médiane, … » | §3 et §13 : la première phrase annonce au lieu d'informer | « Sur le jeu d'évaluation, l'extraction du graphe a demandé environ deux minutes par article en médiane, contre moins d'une seconde pour le découpage, les plongements et le stockage : c'est la mesure la plus nette du projet. » |
| D7 | §8.4, p. 38 | « …et l'extraction restait à reprendre pour 251 articles sur 609 après des échecs. » | cohérence avec la phrase ajoutée au §7.7 (statuts d'avant la correction) | « …et 251 articles sur 609 avaient un statut d'échec, enregistré avant la correction du statut du graphe (section 7.7). » |
| D8 | §8.4, p. 38 | « Tout gain éventuel du GraphRAG devra donc être mis en regard de ce coût, ce que la littérature fait rarement. » | affirmation sans source (fait : M8) | « Tout gain éventuel du GraphRAG devra donc être mis en regard de ce coût, et l'évaluation de RAGIFY mesure les deux. » |
| D9 | §8.5, p. 38 | « - **Pas de résultats expérimentaux.** C'est la limite principale du travail. » | §2 clôture d'une seule phrase | « - **Pas de résultats expérimentaux comparatifs**, ce qui est la limite principale du travail. » (les étiquettes en gras de cette liste de limites peuvent rester : chacune nomme une limite distincte) |
| D10 | §8.6, p. 38 | « Le projet établit une plateforme complète, traçable et isolée, et un cadre de comparaison à conditions égales. Il n'établit pas encore l'intérêt relatif des modes de recherche, ni en particulier celui du graphe. La principale observation chiffrée porte sur le coût de construction du graphe, qui conditionnera l'intérêt pratique de GraphRAG quel que soit son effet sur la qualité. » | §2 récapitulatif ; §6 triade « complète, traçable et isolée » | « L'intérêt relatif des modes de recherche, et en particulier celui du graphe, reste à mesurer. La seule observation chiffrée porte sur le coût de construction du graphe : environ deux minutes par article, qui pèseront sur l'intérêt pratique de GraphRAG quel que soit son effet sur la qualité. » |

À garder : §8.2 (RQ1 à RQ4 en liste, étiquettes utiles) et §8.3 (hypothèses clairement présentées comme telles, avec la phrase sur un résultat nul ou négatif).

## Chapitre 9 — Conclusion générale et perspectives

| # | Lieu | Original | Motif | Remplacement proposé |
|---|---|---|---|---|
| C1 | §9.1, p. 39 | « Ce projet est parti d'un besoin simple à énoncer : interroger ses propres documents en langage naturel et obtenir des réponses vérifiables. » | §4 entrée en matière mise en scène | « Ce projet répond à un besoin : interroger ses propres documents en langage naturel et obtenir des réponses vérifiables. » |
| C2 | §9.1, p. 39 | « RAGIFY réalise cette approche sous la forme d'une plateforme web complète. » | §18 tournure indirecte | « RAGIFY est une plateforme web qui met en œuvre cette approche. » |
| C3 | §9.1, p. 39 | « …un graphe de connaissances, dont chaque relation est justifiée par un extrait, est extrait à l'import. » | répétition « extrait / est extrait » | « …un graphe de connaissances, dont chaque relation est justifiée par un extrait du texte, est construit à l'import. » |
| C4 | §9.1, p. 39 | « Les réponses sont diffusées au fil de l'eau, chaque phrase est citée, et le système répond « preuves insuffisantes » lorsque les sources ne suffisent pas. » | garantie trop forte (fait : M6) | « Les réponses sont diffusées au fil de l'eau, leurs citations sont vérifiées et leur couverture mesurée, et le système répond « preuves insuffisantes » lorsque les sources ne suffisent pas. » |
| C5 | §9.1, p. 39 | « L'interface bilingue explique le fonctionnement du système et, en mode recherche, montre les scores réels de chaque étape. » | collision « mode recherche » (fait : M10) | « L'interface bilingue explique le fonctionnement du système et, dans sa vue détaillée, montre les scores réels de chaque étape. » |
| C6 | §9.2, p. 39 | Cinq paragraphes à étiquette en gras : « **Terminer l'évaluation.** », « **Améliorer le graphe.** », « **Recherche adaptative.** », « **Industrialisation.** », « **Évaluation élargie.** » | §19 étiquettes en gras | Liste à puces sans gras, une phrase complète par perspective (C7 à C10), ou garder les étiquettes en texte normal suivies d'un deux-points. |
| C7 | §9.2, p. 39 | « Reprendre l'extraction des 251 articles restants, exécuter les conditions C1 à C6 selon le protocole, puis rapporter les résultats, y compris s'ils sont nuls ou négatifs. C'est la suite immédiate du travail. » | §2 clôture | « La suite immédiate est de terminer l'évaluation : recalculer les statuts du graphe, reprendre l'extraction des articles en échec, exécuter les conditions C1 à C6 selon le protocole, puis rapporter les résultats, y compris s'ils sont nuls ou négatifs. » |
| C8 | §9.2, p. 39 | « …étendre le parcours à plusieurs sauts, et évaluer des approches à résumés de communautés [@edge2024graphrag; @guo2024lightrag]. » | attribution inexacte (fait : M7) ; les deux citations sont gardées | « …étendre le parcours à plusieurs sauts, et évaluer d'autres façons d'exploiter le graphe, comme les résumés de communautés [@edge2024graphrag] ou la recherche à deux niveaux de LightRAG [@guo2024lightrag]. » |
| C9 | §9.2, p. 39 | « **Recherche adaptative.** Réécriture de la question, document hypothétique [@gao2023hyde] et vérification de la qualité des passages avant génération [@yan2024crag], pour décider quand chercher davantage. » | phrase sans verbe principal | « Tester une recherche adaptative, qui décide quand chercher davantage : réécriture de la question, document hypothétique [@gao2023hyde] et vérification de la qualité des passages avant génération [@yan2024crag]. » |
| C10 | §9.2, p. 39 | « **Industrialisation.** Conteneur du backend, intégration continue, observabilité, déploiement hébergé avec Neo4j persistant, puis mesures de performance sous charge. » | phrase sans verbe | « Industrialiser le système : conteneur du backend, intégration continue, observabilité, déploiement hébergé avec Neo4j persistant, puis mesures de performance sous charge. » |

À garder : le paragraphe sur les objectifs atteints (§9.1, troisième paragraphe). Il est précis, il dit que l'objectif 5 n'est atteint qu'en partie, et il refuse explicitement de prétendre que GraphRAG améliore les réponses.

## Après le premier passage : ce qui tient encore

Relecture des remplacements selon l'étape 3 de la compétence :

- Contrastes (§1) : le seul gardé est D4 (« non qu'elles résistent à toute attaque »), parce qu'il corrige une lecture plausible.
- Clôtures (§2) : D6 garde « c'est la mesure la plus nette du projet » ; la phrase porte désormais le chiffre avant le jugement. Si l'on veut aller au bout, la couper.
- Triades (§6) : les énumérations restantes (métriques, menaces, étapes du pipeline) correspondent à des éléments réels et distincts.
- Gras (§19) : gardé seulement pour la mise en garde du ch. 7 et les étiquettes des listes de menaces et de limites, qui nomment chacune une chose différente.
- Faits : aucun chiffre, date, nom ou citation n'a été retiré. Les seules modifications de fond sont les corrections déjà documentées (M5, M6, M7, M8, M10, m1, m7, m9, m10, E11, E12, E14), signalées par « (fait : …) ».

## Hors priorité

Les chapitres 2 à 6 et les annexes n'ont pas été revus dans ce passage. Un repérage rapide n'y trouve aucun tiret cadratin. Les collisions de termes (« mode recherche », « jeton ») y reviennent : les corriger en même temps que I7, D3 et C5 pour garder un vocabulaire cohérent.
