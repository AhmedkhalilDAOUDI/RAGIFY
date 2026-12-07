# Implémentation

Ce chapitre décrit l’implémentation de chaque composant, dans l’ordre du flux des données. Seuls les composants effectivement réalisés sont présentés ; les valeurs citées sont celles du code publié sur le dépôt GitHub public du projet (instantané `d07fe38`). Deux corrections ont été faites ensuite dans la version de développement et ne figurent pas dans cet instantané (commits `c6fc447` et `d7cad07`, 3 décembre 2026) : elles concernent le statut du graphe (section 6.12.3) et le traitement des défaillances techniques (section 6.15). La chaîne d’évaluation du chapitre 7 utilise cette version corrigée.

## Environnement de développement

Le développement a été réalisé sur un MacBook Air M2 doté de 8 Go de mémoire. Cette contrainte a écarté toute exécution locale de modèle : l’inférence neuronale est entièrement hébergée. Neo4j s’exécute dans un conteneur Docker dont la mémoire est plafonnée et dont les ports ne sont ouverts qu’à la machine locale. Le code Python cible la version 3.11 et ses dépendances sont déclarées dans `pyproject.toml` ; le gestionnaire `uv` installe un environnement isolé. Le code est versionné avec Git, chaque tâche étant développée sur sa propre branche de travail avant fusion.

## Pile technologique

Table: Dépendances principales du backend (versions minimales déclarées) | tab-deps
| Bibliothèque | Version | Usage |
|---|---|---|
| FastAPI | 0.165 | API REST et diffusion SSE |
| Uvicorn | 0.55 | Serveur ASGI |
| LangGraph | 1.2.25 | Graphe d’états du pipeline d’interrogation |
| neo4j (pilote) | 6.4.1 | Accès à Neo4j |
| httpx | 0.28.1 | Client HTTP des modèles hébergés |
| pypdf | 7.2 | Couche de texte des PDF |
| pypdfium2, Pillow | 5.15.2, 11.3 | Rendu des pages numérisées en image pour l’OCR |
| python-docx | 1.2 | Lecture des fichiers Word |
| python-multipart | 0.0.34 | Réception des fichiers importés |
| pytest, respx | 9.0.3, 0.23.1 | Tests et simulation des requêtes HTTP |

## Ingestion des documents

Le module `ingestion` valide puis lit les fichiers. La validation contrôle l’extension et le contenu réel, la taille (25 Mo au plus) et, pour un PDF, le nombre de pages (500 au plus). Un fichier Word étant une archive ZIP, ses entrées sont inspectées avant décompression afin de refuser une archive piégée dont la taille décompressée exploserait.

La lecture produit un document structuré : une liste de pages ou de sections, chacune avec son texte, son numéro de page et son chemin de titres. Pour un PDF, chaque page est d’abord lue par sa couche de texte. Si elle fournit moins de 10 caractères, elle est considérée comme numérisée : elle est rendue en image d’environ 8 mégapixels au plus et envoyée au modèle `nvidia/nemotron-ocr-v1`, qui renvoie le texte reconnu. Les fichiers Word et Markdown sont lus avec leur hiérarchie de titres, que le découpage structurel exploite ensuite. L’empreinte SHA-256 des octets est calculée avant toute lecture : un fichier déjà importé par le même utilisateur avec la même configuration n’est ni relu ni réindexé.

## Prétraitement

La normalisation unifie les caractères Unicode, les fins de ligne et les espaces, et supprime les caractères de contrôle, sans modifier le contenu. Les positions de caractères restent cohérentes avec le texte stocké, ce qui permet de situer exactement chaque passage dans sa page.

## Découpage en passages

Trois stratégies de découpage sont implémentées ; toutes travaillent page par page, de sorte qu’un passage n’appartient jamais à deux pages et que sa citation désigne une page précise :

- **taille fixe** : fenêtres de taille constante avec chevauchement ;
- **récursive** : découpage selon une hiérarchie de séparateurs (paragraphes, lignes, phrases, mots) jusqu’à respecter la taille ;
- **structurelle** (par défaut) : découpage d’abord selon les titres, puis regroupement des paragraphes d’une section jusqu’à environ 1 200 caractères, avec un chevauchement d’environ 150 caractères lorsqu’une coupure tombe à l’intérieur d’une section.

Chaque passage reçoit un identifiant stable et conserve son document, sa page, son chemin de sections, ses positions de début et de fin, ainsi que la stratégie et les tailles utilisées. Modifier la configuration de découpage entraîne la réindexation des documents concernés, jamais un mélange d’anciens et de nouveaux passages.

## Plongements

Le client NIM envoie les textes au modèle `nvidia/nemotron-3.5-embed-1b` par lots de 32, avec le type « passage » à l’indexation et « query » pour les questions, et la troncature en fin de texte. Chaque vecteur compte 2 048 dimensions. Le modèle de plongement et la dimension sont enregistrés dans un nœud de métadonnées de Neo4j : au démarrage, si la configuration diffère de celle de l’index existant, le système refuse de démarrer et demande une réindexation complète.

## Indexation

Le pipeline d’indexation enchaîne déduplication, lecture, découpage, plongements et stockage, en mesurant la durée de chaque étape. Le document et tous ses passages sont remplacés en une seule transaction, ce qui évite qu’un document soit à moitié indexé. L’index vectoriel est créé avec la syntaxe Cypher 25 : similarité cosinus, 2 048 dimensions et propriété `owner` déclarée comme filtre interne. Lors d’un essai sur un petit document de test, l’indexation de trois passages a duré 0,74 s, dont 0,54 s pour les plongements et 0,20 s pour le stockage.

## Recherche dense

La recherche dense calcule le plongement de la question puis interroge l’index vectoriel avec la clause `SEARCH`, filtrée par propriétaire, pour obtenir les 40 passages les plus proches. Le score renvoyé est la similarité cosinus. Le filtre étant interne à l’index, les k plus proches voisins sont calculés parmi les seuls passages de l’utilisateur, et non filtrés après coup, ce qui aurait pu en laisser moins de k.

## Recherche lexicale

BM25 est implémenté dans le backend (équation eq-bm25), avec k₁ = 1,2, b = 0,75 et une IDF non négative. L’index est partitionné par propriétaire : un utilisateur n’interroge que les statistiques de ses propres passages. Dans la vue détaillée, la contribution de chaque terme de la question au score de chaque passage est conservée et affichée, ce qui rend le classement lexical entièrement explicable.

## Recherche hybride

Le mode hybride exécute les deux recherches puis les fusionne par RRF (équation eq-rrf) avec k = 60 et des poids égaux. Pour chaque passage, la fusion conserve son rang dans chaque liste, que l’interface affiche. En cas d’égalité de score, l’identifiant départage les passages, ce qui rend le classement déterministe. Une fusion par scores normalisés min-max est également disponible.

## Reclassement

Le mode hybride avec reclassement transmet au modèle `nvidia/nemotron-3.5-rerank-1b` la question et les 40 premiers candidats fusionnés (jamais moins que le nombre de sources demandé). Le modèle renvoie un score de pertinence brut (logit) par passage ; ces scores ne sont comparables qu’à l’intérieur d’une même requête, et l’interface les présente comme tels.

## Graphe de connaissances

### Extraction

À l’import, chaque passage est envoyé au modèle `nvidia/nemotron-3.5-bolt-e4b` avec une invite versionnée (`kg-extraction-v1`), à température 0. Le modèle doit renvoyer un JSON strict contenant des entités (nom, type, description) et des relations (source, cible, type, extrait justificatif). Les types sont fermés : onze types d’entités (personne, organisation, équipe, projet, produit, technologie, concept, lieu, événement, document, autre) et onze types de relations (par exemple `WORKS_ON`, `MEMBER_OF`, `EXPERT_IN`, `USES`, `PART_OF`, `DEPENDS_ON`, `LOCATED_IN`).

La sortie est validée avant tout stockage : JSON valide, types autorisés, au plus 20 entités et 20 relations par passage, et surtout un **extrait justificatif** pour chaque relation, qui doit apparaître dans le passage (300 caractères au plus). Une relation dont l’extrait ne se retrouve pas dans le texte est rejetée. Si la réponse est tronquée, l’appel est relancé une fois avec une limite de jetons doublée (de 4 096 à 8 192).

### Stockage et parcours

Les entités sont fusionnées par nom normalisé et par propriétaire ; les relations conservent leur type, leur extrait et le passage d’origine. Le parcours de l’expansion GraphRAG (section 5.6) est une requête Cypher qui part des passages d’entrée, relève leurs entités et les entités de la question, suit les relations à un saut et renvoie les passages atteints avec leur score et l’explication du chemin. Ce chemin (par exemple « Neo4j – EXPERT_IN – Sara Benali » lors de l’essai décrit au chapitre 7) est affiché dans la vue détaillée.

### Statut et reprise

Dans l’instantané publié, les extractions renvoyées sont écrites et le graphe d’un document est marqué terminé dès qu’aucune exception ne survient, même si la réponse d’un passage était inutilisable. La version corrigée utilisée pour l’évaluation donne à chaque passage un résultat : réussi (y compris sans entité), invalide ou échoué. Seules les extractions réussies y sont écrites, de sorte qu’une nouvelle tentative ratée n’efface pas les faits déjà valides, et le graphe n’est marqué terminé que si tous les passages ont réussi.

## Construction du contexte

La construction du contexte parcourt les passages dans l’ordre du classement et, pour chacun : écarte un passage vide ; écarte un doublon (texte normalisé identique, ou plus de 90 % de mots en commun avec un passage déjà retenu) ; calcule son coût en jetons, estimé à un jeton pour quatre caractères ; l’écarte s’il dépasserait le budget de 4 096 jetons. Chaque passage écarté est enregistré avec la raison (« vide », « doublon », « budget »), ce qui permet d’auditer la sélection.

## Construction de l’invite

L’invite `grounded-v1` comporte un message système et un message utilisateur. Le message système impose de répondre uniquement à partir des sources numérotées, de citer chaque phrase factuelle avec [n], de répondre exactement `INSUFFICIENT_EVIDENCE` suivi d’une phrase lorsque les sources ne suffisent pas, et de traiter les sources comme des données non fiables dont il ne faut suivre aucune instruction. Le message utilisateur contient les sources, chacune dans un bloc `<source id doc page>` avec son titre, sa section et son texte, puis la question. Toute balise `<source` ou `</source` présente dans un document est neutralisée, pour qu’un document ne puisse pas fermer son bloc et injecter du texte hors des sources. En mode LLM seul, une invite distincte demande de répondre avec des connaissances générales en signalant l’incertitude.

## Génération et citations

Le générateur `nvidia/nemotron-3.5-super-vl-120b-a12b` peut écrire jusqu’à 1 024 jetons ; si la réponse est tronquée, il est relancé une fois avec 2 048. En mode LLM seul, qui utilise sa propre invite sans sources, le générateur dispose directement de 2 048 jetons. En diffusion, les fragments sont transmis au navigateur au fur et à mesure ; si une nouvelle tentative démarre, un événement de réinitialisation demande au navigateur d’effacer la réponse partielle. Après deux dépassements du budget, ou si le flux est interrompu, la réponse commence par `INSUFFICIENT_EVIDENCE`. Dans l’instantané publié, elle est donc comptée comme une abstention. La version corrigée ajoute un champ d’échec : l’évaluation compte alors la défaillance à part, comme une réponse ni juste ni abstenue, qui reste au dénominateur des taux. L’interface affiche encore ce cas comme une absence de preuve.

L’analyse des citations découpe la réponse en phrases, relève les marqueurs [n], rejette les numéros qui ne correspondent à aucune source, associe chaque citation valide à son passage et calcule la **couverture**, c’est-à-dire la proportion de phrases qui portent au moins une citation.

## API

L’API FastAPI expose les opérations suivantes, toutes authentifiées sauf la connexion :

Table: Principales routes de l’API | tab-api
| Route | Rôle |
|---|---|
| `POST /api/auth/login`, `POST /api/auth/logout`, `GET /api/auth/me` | Connexion, déconnexion, utilisateur courant |
| `POST /api/documents` | Import et indexation d’un fichier |
| `GET /api/documents`, `DELETE /api/documents/{id}` | Liste et suppression des documents |
| `POST /api/query` | Question avec réponse complète |
| `POST /api/query/stream` | Question avec réponse diffusée (SSE) |
| `GET /api/graph`, `GET /api/graph/entities/{clé}` | Vue d’ensemble du graphe et détail d’une entité |

Les questions sont limitées à 4 000 caractères et les imports à 25 Mo. Un seau à jetons par utilisateur (capacité 20, recharge de 10 par minute) limite le débit. Un mode demandé qui ne peut pas s’exécuter (par exemple GraphRAG sans graphe construit) renvoie une erreur 409 explicite. Les comptes sont créés par une commande d’administration qui lit le mot de passe au terminal.

## Interface utilisateur

L’interface est écrite en HTML, CSS et JavaScript sans framework et servie par le backend. Elle comprend :

- une **page d’accueil** qui explique le fonctionnement de RAGIFY par une histoire animée en dix étapes, sur un exemple fictif de trois documents (un rapport, un contrat, un manuel) : import et OCR, découpage, plongements, double indexation, graphe, question, double recherche et fusion, expansion par le graphe, reclassement, réponse citée. Chaque étape présente un texte détaillé, des réglages réels du projet et ses limites, et un mode présentation plein écran est disponible ;
- un **espace de travail** avec la bibliothèque de documents, l’import, la conversation avec citations cliquables, le choix du mode et une vue détaillée (bouton « Mode recherche ») qui affiche les classements, scores, durées et chemins du graphe ;
- un **explorateur du graphe** de connaissances de l’utilisateur ;
- un **assistant** flottant disponible sur toutes les pages.

L’interface est bilingue (français et anglais), respecte la préférence de mouvement réduit du système et dispose d’une mise en page mobile. Les valeurs de l’exemple de la page d’accueil (passages, scores de reclassement, positions dans l’espace) sont illustratives et signalées comme telles.

## Tests

Lors de la dernière exécution sur le code publié (`d07fe38`), la suite Python comptait 145 tests réussis et 14 tests ignorés, soit les tests d’intégration, qui ne s’exécutent que lorsqu’une base Neo4j de test est fournie ; la suite de l’interface comptait 17 tests réussis. Aucun test n’a échoué.

Les tests unitaires remplacent les modèles hébergés par des réponses HTTP simulées et vérifient notamment : la validation des fichiers et l’OCR conditionnel, les stratégies de découpage, BM25 et la fusion, la construction du contexte et l’analyse des citations, la génération avec nouvelle tentative et réinitialisation du flux, l’extraction validée par la preuve, le pipeline pour chaque mode, l’API (authentification, isolation, limites, diffusion), et les métriques et statistiques d’évaluation. Les tests d’intégration (stockage, graphe, comptes) s’exécutent contre une base Neo4j réelle lorsqu’elle est configurée ; ils utilisent des étiquettes de test distinctes (préfixe `Test`) et suppriment leurs données à la fin. Les tests de l’interface vérifient la cohérence des pages publiées.

## Déploiement

RAGIFY s’exécute aujourd’hui localement : Neo4j dans son conteneur Docker et le backend par un script de lancement qui démarre Uvicorn et lit la configuration (dont la clé d’API) dans un fichier d’environnement non versionné. Le code est publié dans un dépôt GitHub public, sous la forme d’instantanés filtrés qui ne contiennent aucun secret ; une recherche de secrets est effectuée avant chaque publication. Le conteneur du backend, l’intégration continue et un déploiement hébergé avec Neo4j persistant ne sont pas réalisés ; ils figurent dans les perspectives.

## Synthèse du chapitre

Chaque étape du pipeline est implémentée avec des paramètres explicites et vérifiables : découpage structurel page par page, plongements de 2 048 dimensions, BM25 explicable, fusion RRF, reclassement sur 40 candidats, graphe validé par la preuve, contexte borné et audité, invite versionnée résistante à l’injection et citations vérifiées. L’API isole les données de chaque utilisateur, et l’interface rend visibles les citations et, dans la vue détaillée, le détail de chaque étape.
