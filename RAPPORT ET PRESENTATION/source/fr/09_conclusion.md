# Conclusion générale et perspectives

## Conclusion

Le projet a abouti à une application qui permet d’interroger un corpus privé et de remonter aux passages cités. La recherche hybride rapproche deux signaux différents : les mots employés dans la question et le sens des passages. L’étape GraphRAG ajoute une autre possibilité : retrouver un passage par l’intermédiaire d’une relation extraite des documents. Dans les modes C2 à C6, les mêmes consignes de citation s’appliquent ; le mode C1, qui ne reçoit aucun passage, utilise une consigne distincte. RAGIFY contrôle les identifiants et mesure la couverture des citations, sans garantir que chaque phrase soit citée ni que chaque citation justifie l’affirmation.

Les tests et les essais ciblés établissent que les composants fonctionnent ensemble sur les cas vérifiés. Ils ne répondent pas à la question centrale : dans quelles conditions le graphe apporte-t-il un gain par rapport à une recherche hybride avec reclassement ? Le protocole et les métriques automatiques sont définis, mais l’index du graphe reste incomplet et les conditions n’ont pas été exécutées sur le jeu de test. L’apport du graphe n’est donc pas démontré.

## Perspectives

La suite immédiate est de terminer l’évaluation : trancher les deux écarts entre le code et le protocole signalés au chapitre 7, recalculer les statuts du graphe, reprendre l’extraction des articles en échec, exécuter les conditions C1 à C6 selon le protocole, puis rapporter les résultats, y compris s’ils sont nuls ou négatifs.

Le graphe peut ensuite être amélioré : mesurer le rappel de l’extraction sur un échantillon annoté, résoudre les coréférences entre entités, étendre le parcours à plusieurs sauts, et évaluer d’autres façons d’exploiter le graphe, comme les résumés de communautés [@edge2024graphrag] ou la recherche à deux niveaux de LightRAG [@guo2024lightrag].

Une recherche adaptative, qui décide quand chercher davantage, pourrait être testée : réécriture de la question, document hypothétique [@gao2023hyde] et vérification de la qualité des passages avant génération [@yan2024crag].

L’industrialisation demanderait un conteneur du backend, une intégration continue, de l’observabilité et un déploiement hébergé avec Neo4j persistant, puis des mesures de performance sous charge.

Enfin, l’évaluation pourrait être élargie à un second jeu de données, à des documents en français et à des utilisateurs réels.
