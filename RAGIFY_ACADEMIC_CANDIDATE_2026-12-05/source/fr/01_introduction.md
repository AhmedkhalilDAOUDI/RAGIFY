# Introduction générale

## Contexte

Dans la plupart des organisations, la connaissance utile au travail quotidien n’est pas rangée dans une base de données structurée. Elle se trouve dans des documents : rapports d’activité, contrats fournisseurs, manuels internes, procès-verbaux, spécifications techniques. Ces documents sont nombreux, de formats variés, parfois numérisés sans couche de texte, et leur contenu se recoupe. Retrouver une information précise demande souvent d’ouvrir plusieurs fichiers et de relier soi-même des faits dispersés.

La recherche par mots-clés renvoie des documents plutôt que des réponses, et elle peut manquer un passage qui n’emploie pas les mêmes mots que la question. Depuis l’apparition des grands modèles de langage (LLM), il est possible de poser une question en langage naturel et d’obtenir une réponse rédigée. Un LLM utilisé seul ne connaît pas pour autant les documents privés d’une organisation, et il peut produire des réponses plausibles et fausses : c’est ce qu’on appelle une hallucination [@huang2023hallucination].

La génération augmentée par la recherche (Retrieval-Augmented Generation, RAG) combine les deux approches : un module de recherche sélectionne des passages pertinents dans une collection de documents, puis un modèle de langage rédige la réponse à partir de ces passages [@lewis2020rag; @gao2023ragsurvey]. Cette architecture permet d’interroger une base documentaire privée avec un LLM sans réentraîner le modèle.

## Motivation

Une réponse générée n’est utile en contexte professionnel que si l’on peut la vérifier. Un utilisateur doit pouvoir savoir, pour chaque affirmation, de quel document et de quelle page elle provient. Le projet en tire deux exigences : chaque phrase factuelle de la réponse doit porter une citation vers un passage stocké, et, si les passages ne suffisent pas, le système doit le dire. L’invite demande ces citations ; le système vérifie les numéros cités et mesure la part des phrases qui en portent.

Une seconde motivation concerne les questions dites multi-sauts, dont la réponse dépend de plusieurs faits situés dans des documents différents. Par exemple, pour comprendre pourquoi des livraisons ont été retardées, il peut falloir relier un rapport d’exploitation (le changement de logiciel d’un entrepôt), un contrat (la clause qui couvre les retards du fournisseur de cet entrepôt) et un échange de messages. Une recherche qui traite chaque passage isolément peut trouver le premier fait et manquer les autres, parce qu’ils ne partagent ni les mots ni le sens général de la question. Les approches GraphRAG proposent d’exploiter les relations entre entités pour atteindre ces passages [@edge2024graphrag; @peng2024graphragsurvey].

## Problématique

Le projet part de la question suivante : comment construire une plateforme qui permette à un utilisateur d’interroger ses propres documents en langage naturel, avec des réponses vérifiables passage par passage, et comment mesurer, à conditions égales, ce que chaque technique de recherche (dense, lexicale, hybride, reclassement, graphe de connaissances) apporte à la qualité des réponses ?

Elle demande d’abord un travail d’ingénierie : concevoir et réaliser un système complet, depuis l’import des fichiers jusqu’à l’affichage des citations, avec des contraintes de sécurité (isolation des documents de chaque utilisateur, protection de la clé d’accès aux modèles) et de ressources (machine de développement à 8 Go de mémoire, inférence entièrement hébergée). Elle demande ensuite un protocole : des conditions comparables, des métriques et des tests statistiques qui limitent les biais quand on compare l’apport de chaque composant.

## Questions de recherche

Le protocole d’évaluation (chapitre 7) formalise quatre questions de recherche :

- **RQ1 (recherche).** Sur des questions multi-sauts posées à un corpus fermé, comment se comparent la recherche dense, BM25, la fusion hybride RRF, la fusion hybride suivie d’un reclassement, et la fusion hybride avec reclassement et expansion par graphe de connaissances, pour retrouver les documents de preuve ?
- **RQ2 (génération).** Une meilleure recherche se traduit-elle par des réponses plus correctes, mieux citées et plus fidèles aux sources qu’un LLM sans recherche, à générateur fixé (avec une invite distincte pour le LLM sans recherche) ? Le système s’abstient-il sur les questions sans réponse ?
- **RQ3 (coût).** Quelle latence et quel coût en jetons chaque étape ajoute-t-elle (plongement, reclassement, expansion par graphe, génération) ?
- **RQ4 (sensibilité, secondaire).** Dans quelle mesure la qualité de la recherche dépend-elle du nombre de passages retenus et de la taille des passages ?

## Objectifs

Les objectifs du projet sont les suivants :

1. Réaliser une plateforme web permettant d’importer des documents PDF, Word, Markdown et texte, y compris des pages numérisées, et de les interroger en langage naturel.
2. Implémenter un pipeline RAG complet et explicable : découpage en passages, plongements, index vectoriel, index lexical BM25, fusion, reclassement, graphe de connaissances, construction du contexte et génération avec citations.
3. Garantir la traçabilité : chaque citation renvoie à un passage stocké, avec son document et sa page ; le système répond « preuves insuffisantes » lorsque les sources ne permettent pas de répondre.
4. Rendre les six modes de recherche sélectionnables pour comparer leurs effets, et afficher, dans une vue détaillée (le « Mode recherche » de l’interface), les classements et les scores réels de chaque étape.
5. Définir et outiller un protocole d’évaluation reproductible sur un jeu de données public, avec métriques de recherche, de génération et de coût.
6. Respecter les contraintes de sécurité et de ressources : clé d’API côté serveur uniquement, isolation des données par utilisateur, inférence hébergée, aucune exécution locale de modèle.

## Méthodologie

Le travail suit une démarche incrémentale. Une phase de cadrage a fixé les technologies à partir de la spécification du projet et de vérifications documentaires (chapitre 4). Le système a ensuite été construit étape par étape, dans l’ordre du flux des données : client d’inférence, ingestion, prétraitement, stockage et recherche, génération, orchestration du pipeline, graphe de connaissances, API, interface, puis outils d’évaluation. Chaque composant a été livré avec ses tests, puis vérifié par un essai de bout en bout sur les services réels (base Neo4j et modèles hébergés). Les choix structurants sont consignés dans un journal de décisions, et le protocole d’évaluation a été rédigé et figé avant toute exécution sur les données de test, afin qu’aucun paramètre ne soit ajusté sur les résultats.

## Contributions

Les contributions de ce projet sont :

- une plateforme fonctionnelle d’interrogation de documents avec réponses citées, de l’import des fichiers à l’affichage des sources ;
- un pipeline unique où les six conditions expérimentales sont des modes sélectionnables partageant le même corpus et le même générateur, et, de C2 à C6, la même invite, pour comparer les modes à conditions égales ;
- une méthode d’intégration du graphe de connaissances à nombre de sources constant (emplacements réservés dans un contexte de taille fixe), pour que l’effet éventuel du graphe ne s’explique pas par un contexte plus long ;
- une extraction d’entités et de relations où chaque relation conservée doit citer un extrait exact du passage qui l’énonce ;
- un protocole d’évaluation préenregistré, avec métriques, tests statistiques appariés et règles de reproductibilité, et le code qui l’exécute.

## Organisation du rapport

Le chapitre 2 présente les fondements théoriques : modèles de langage, Transformers, plongements et recherche d’information. Le chapitre 3 passe en revue l’état de l’art de la recherche lexicale et dense, du RAG, de la recherche hybride, du reclassement, du GraphRAG et de l’évaluation, puis situe RAGIFY. Le chapitre 4 énonce les exigences et la méthodologie, y compris le choix des technologies. Le chapitre 5 décrit l’architecture, et le chapitre 6 l’implémentation de chaque composant. Le chapitre 7 présente le protocole expérimental et l’état actuel de l’évaluation. Le chapitre 8 discute les apports et les limites, et le chapitre 9 conclut et propose des perspectives.
