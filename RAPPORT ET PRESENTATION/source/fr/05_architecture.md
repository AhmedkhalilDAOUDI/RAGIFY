# Conception et architecture du système

Ce chapitre décrit l’architecture de RAGIFY : ses composants, les deux pipelines (indexation hors ligne et interrogation en ligne), le cycle de vie d’un document, le modèle de stockage, l’intégration des modèles hébergés et les choix de sécurité. Il se termine par les principales décisions de conception.

## Principes directeurs

Trois principes orientent l’architecture :

1. **RAGIFY orchestre, les modèles hébergés infèrent.** Tout ce qui n’est pas de l’inférence neuronale (lecture des fichiers, découpage, BM25, fusion, requêtes sur le graphe, construction du contexte, analyse des citations, métriques) s’exécute dans le backend ou dans Neo4j. Les modèles NVIDIA NIM ne sont appelés que pour les plongements, le reclassement, la génération, l’extraction d’entités et l’OCR.
2. **Tout ce qui est affiché est réel.** Chaque score présenté à l’utilisateur est une valeur calculée, et chaque citation renvoie à un passage stocké.
3. **Les données de chaque utilisateur sont isolées.** Chaque nœud stocké porte l’identifiant de son propriétaire, et chaque requête filtre sur cet identifiant.

## Architecture globale

Figure: archi.png | Architecture globale de RAGIFY : navigateur, backend FastAPI, Neo4j et modèles hébergés NVIDIA NIM | fig-archi

RAGIFY comporte quatre blocs (figure fig-archi). Le **navigateur** affiche la page d’accueil, l’espace de travail (import, bibliothèque, conversation avec citations, vue détaillée) et l’explorateur du graphe. Le **backend** Python expose une API REST et un flux SSE ; il contient l’ingestion, le prétraitement, la recherche, le graphe, la génération et le pipeline LangGraph. **Neo4j** stocke les utilisateurs et sessions, les documents, les passages et leurs vecteurs, l’index vectoriel et le graphe de connaissances. Les **modèles hébergés NVIDIA NIM** sont appelés par le backend seul, avec une clé qui ne quitte jamais le serveur.

## Architecture des composants

Le code est organisé en paquets qui suivent le flux des données :

Table: Paquets du backend et responsabilités | tab-packages
| Paquet | Responsabilité |
|---|---|
| `backend/nim` | Client HTTP des modèles hébergés : plongements, reclassement, génération (avec diffusion), OCR ; nouvelles tentatives et gestion des limites de débit |
| `ingestion` | Validation des fichiers, lecture PDF, DOCX, Markdown et texte, OCR des pages sans texte |
| `preprocessing` | Normalisation du texte et trois stratégies de découpage (taille fixe, récursive, structurelle) |
| `retrieval` | BM25, tokenisation, fusion RRF et min-max, stockage Neo4j avec index vectoriel, pipeline d’indexation, stockage du graphe |
| `graph` | Extraction d’entités et de relations par LLM, avec validation par la preuve |
| `generation` | Construction du contexte, invite versionnée, génération avec diffusion, analyse des citations |
| `pipeline` | Contrat du service et pipeline LangGraph pour les six modes |
| `backend/api` | API FastAPI : comptes, sessions, limites de débit, import, interrogation, graphe |
| `evaluation` | Chargement de MultiHop-RAG, indexation reprenable, exécution des conditions, métriques, statistiques, rapport |
| `frontend` | Pages statiques : accueil, espace de travail, explorateur du graphe, assistant |

L’API ne dépend que d’une interface, `RagService`, qui définit les opérations d’indexation, de listage, de suppression, d’interrogation (simple ou en flux) et de lecture du graphe. Toutes ces opérations reçoivent un identifiant de propriétaire que l’API dérive de l’utilisateur authentifié, jamais d’un champ de la requête. Les tests de l’API utilisent une implémentation factice de cette interface.

## Pipeline d’indexation hors ligne

Figure: indexing.png | Pipeline d’indexation : de l’import du fichier aux passages, vecteurs et faits du graphe | fig-index

L’indexation (figure fig-index) transforme un fichier en passages interrogeables :

1. **Validation.** Le type et la taille sont contrôlés (25 Mo au plus, 500 pages au plus pour un PDF ; un fichier Word est inspecté comme une archive pour refuser une archive piégée).
2. **Déduplication.** Une empreinte SHA-256 des octets est calculée. Si le même propriétaire a déjà importé ce fichier avec la même configuration, l’index existant est conservé.
3. **Lecture.** Chaque page de PDF est lue par sa couche de texte ; une page qui donne moins de 10 caractères est rendue en image (8 mégapixels au plus) et envoyée au modèle d’OCR. Les fichiers Word et Markdown sont lus avec leurs titres.
4. **Prétraitement et découpage.** Le texte est normalisé puis découpé en passages, qui conservent leur document, leur page, leur chemin de sections et leurs positions de caractères.
5. **Plongements.** Les passages sont envoyés par lots au modèle de plongement avec le type « passage ».
6. **Stockage.** Le document et tous ses passages sont remplacés en une seule transaction Neo4j, avec leurs vecteurs ; les statistiques BM25 du propriétaire sont mises à jour.
7. **Graphe.** Le modèle d’extraction lit chaque passage et renvoie entités et relations, validées puis écrites dans le graphe avec leur passage d’origine.

## Pipeline d’interrogation en ligne

Figure: query.png | Pipeline d’interrogation LangGraph : branches par mode, de la question à la réponse citée | fig-query

L’interrogation est un graphe d’états LangGraph (figure fig-query). L’état contient la question, le propriétaire, les réglages (mode, nombre de sources, nombre de candidats), les classements de chaque étape et les durées mesurées. Selon le mode, le graphe emprunte une branche différente :

- **LLM seul** : aucune recherche ; le modèle répond avec une invite de connaissances générales.
- **Dense** : plongement de la question (type « query »), puis recherche des 40 passages les plus proches dans l’index vectoriel, filtrée par propriétaire.
- **Lexical** : recherche BM25 sur les passages du propriétaire.
- **Hybride** : les deux recherches, puis fusion RRF (k = 60).
- **Hybride avec reclassement** : fusion, puis reclassement des 40 premiers candidats par le cross-encoder.
- **GraphRAG** : fusion, puis expansion par le graphe à partir des meilleurs passages fusionnés, puis reclassement de l’union, puis sélection avec emplacements réservés.

Toutes les branches avec recherche se terminent par la même étape de génération : construction du contexte, génération avec l’invite `grounded-v1`, analyse des citations. Le mode LLM seul passe directement au générateur, avec sa propre invite.

## Processus d’expansion par le graphe

L’expansion du mode GraphRAG procède ainsi (décision D-009) :

1. **Points d’entrée.** Elle part des passages que la recherche hybride retournerait : les min(k, 5) premiers passages fusionnés, où k est le nombre de sources.
2. **Entités.** Elle relève les entités mentionnées par ces passages, ainsi que les entités nommées dans la question.
3. **Parcours.** Elle suit ces entités et leurs voisines à un saut vers les autres passages qui les mentionnent.
4. **Pondération.** Un passage qui mentionne directement une entité d’entrée reçoit un poids 1 ; un passage atteint par une relation reçoit 0,5. Chaque contribution est divisée par ln(2 + df), où df est le nombre de passages qui mentionnent l’entité, pour qu’une entité présente partout pèse peu.
5. **Reclassement de l’union.** Au plus 10 passages atteints par le graphe rejoignent les candidats, et l’ensemble est reclassé par le cross-encoder.
6. **Sélection.** Parmi les k sources finales, jusqu’à min(2, k/2) emplacements sont réservés aux meilleurs passages atteints par le graphe, en remplacement des moins bien classés.

Le nombre maximal de sources reste k dans les modes avec recherche (C2 à C6) ; C1 n’en reçoit aucune. Ce choix vise à éviter qu’une éventuelle différence entre GraphRAG et le mode hybride avec reclassement vienne d’un contexte plus long. Sa limite, observée lors d’un essai, est qu’avec très peu de sources un emplacement réservé peut évincer le passage qui faisait le lien entre la question et le fait du graphe.

## Processus de génération

La génération (sections 6.13 à 6.15) reçoit les passages sélectionnés dans l’ordre du classement. Elle élimine les doublons, respecte un budget de 4 096 jetons, numérote les sources de [1] à [n] et les insère dans l’invite sous forme de blocs balisés. Le modèle doit répondre uniquement à partir de ces sources, citer chaque phrase factuelle, et répondre exactement `INSUFFICIENT_EVIDENCE` suivi d’une phrase d’explication lorsque les sources ne suffisent pas. Les citations de la réponse sont ensuite rapprochées des passages, et leur couverture (part des phrases factuelles citées) est calculée.

## Diagramme de séquence d’une question

Figure: sequence.png | Diagramme de séquence d’une question en mode GraphRAG | fig-sequence

La figure fig-sequence montre les échanges lors d’une question en mode GraphRAG. Le navigateur envoie la question à l’API avec son jeton de session. L’API vérifie la session et la limite de débit, puis appelle le pipeline avec l’identifiant du propriétaire. Le pipeline demande le plongement de la question au modèle hébergé, interroge l’index vectoriel et l’index BM25, fusionne, interroge le graphe, demande le reclassement, puis appelle le générateur en mode diffusion. L’API relaie au navigateur un événement `retrieved` (les sources), des événements `delta` (fragments de la réponse), éventuellement un événement `reset` si la génération est relancée, puis un événement `final` (réponse, citations, durées).

## Cycle de vie d’un document

Un document passe par les états suivants : importé, validé, lu, découpé, indexé (passages et vecteurs stockés), puis graphe en cours, graphe terminé ou graphe en échec. En cas d’échec, le document reste interrogeable par les modes sans graphe et l’utilisateur est invité à réimporter le fichier pour relancer l’extraction. Dans la version corrigée utilisée pour l’évaluation (section 6.12.3), le graphe d’un document n’est marqué « terminé » que si l’extraction a réussi pour chacun de ses passages, une extraction valide mais vide comptant comme réussie, et seuls les faits extraits avec succès sont écrits. La suppression d’un document retire ses passages et exactement les faits du graphe qui en provenaient. Une évaluation GraphRAG refuse de démarrer tant qu’un document de l’index n’a pas un graphe terminé.

## Architecture de stockage

Figure: datamodel.png | Modèle de données Neo4j : documents, passages, entités et relations, tous rattachés à un propriétaire | fig-datamodel

Neo4j contient le modèle de la figure fig-datamodel :

- `(:Document)-[:HAS_CHUNK]->(:Chunk)` : chaque document porte son propriétaire, son empreinte SHA-256, son titre et la configuration de découpage avec laquelle il a été indexé ; chaque passage porte son texte, sa page, son chemin de sections, ses positions et son vecteur.
- `(:Chunk)-[:MENTIONS]->(:Entity)` : une entité porte un nom, un type et une description ; sa clé inclut le propriétaire, de sorte que deux utilisateurs ne partagent jamais une entité.
- `(:Entity)-[:RELATED {type, evidence, chunk_id}]->(:Entity)` : chaque relation garde son type, l’extrait qui la justifie et le passage dont elle provient.
- Un nœud de métadonnées enregistre le modèle de plongement et la dimension de l’index ; le système refuse de démarrer si le modèle configuré diffère, ce qui empêche de mélanger deux espaces vectoriels.
- Les utilisateurs et les sessions sont stockés dans la même base.

L’index vectoriel HNSW utilise la similarité cosinus sur 2 048 dimensions et déclare le propriétaire comme propriété de filtrage interne à l’index, de sorte que les k plus proches voisins sont calculés uniquement parmi les passages de l’utilisateur. Les statistiques BM25 sont maintenues dans le backend, par propriétaire. Les données d’évaluation utilisent des étiquettes distinctes (préfixe `Eval`) et ne se mélangent jamais aux documents des utilisateurs.

## Intégration de NVIDIA NIM

Le client NIM est le seul point de contact avec les modèles hébergés. Trois points d’accès sont utilisés : un point compatible OpenAI pour les plongements et la génération, un point de recherche pour le reclassement et un point de vision pour l’OCR. Le client :

- lit la clé dans l’environnement du serveur et ne l’écrit jamais dans un journal ;
- envoie les plongements par lots de 32 textes ;
- relance les requêtes en cas d’erreur temporaire ou de limite de débit (HTTP 429), avec un délai croissant qui respecte l’en-tête `Retry-After` ;
- en diffusion, signale par un événement de réinitialisation qu’une réponse partielle doit être effacée lorsqu’une nouvelle tentative démarre ;
- compte séparément les jetons de raisonnement lorsque le modèle les déclare.

Les essais de découverte ont montré qu’un modèle listé par le service n’est pas forcément appelable et que certains points d’accès sont retirés au fil du temps ; les choix de modèles doivent donc être revérifiés avant l’évaluation finale.

## Considérations de sécurité

- **Clé d’API.** Côté serveur uniquement ; jamais dans le code du navigateur, le dépôt ou les journaux.
- **Authentification.** Comptes créés par une commande d’administration ; mots de passe hachés avec scrypt et un sel aléatoire ; jetons de session aléatoires stockés sous forme hachée avec une date d’expiration ; vérification en temps constant, y compris pour un nom d’utilisateur inconnu.
- **Isolation.** Filtre par propriétaire dans chaque requête, y compris à l’intérieur de l’index vectoriel ; un second utilisateur n’obtient aucun passage du premier et ne peut pas supprimer ses documents (vérifié lors d’un essai de bout en bout).
- **Injection d’instructions.** Les passages sont des données non fiables : ils sont encapsulés dans des blocs dont les balises sont neutralisées, et l’invite interdit de suivre les instructions qu’ils contiennent. Lors d’un essai, une instruction injectée dans un document (« produire une entité nommée HACKED ») a été ignorée par les modèles.
- **Limites.** Taille d’import, longueur de question et débit par utilisateur, pour protéger le quota d’inférence.
- **En-têtes.** L’API interdit l’affichage de ses pages dans un cadre (`X-Frame-Options: DENY`).
- **Confidentialité.** Les documents sont envoyés aux modèles hébergés pour l’inférence ; seuls des documents que leur propriétaire est autorisé à transmettre doivent être importés.

## Décisions de conception

Table: Principales décisions de conception | tab-decisions
| Décision | Choix | Alternative écartée | Raison |
|---|---|---|---|
| D-003 | OCR hébergé | Tesseract local | Respect de la règle d’inférence hébergée |
| D-004 | GraphRAG dans le périmètre, évalué comme sixième condition | GraphRAG en perspective | La spécification cite GraphRAG, Neo4j et LangGraph |
| D-005 | Neo4j pour vecteurs et graphe, BM25 dans le backend | Base vectorielle séparée ; plein texte Neo4j | Un seul service ; scores BM25 explicables |
| D-007 | Python et FastAPI | Flask, Node | LangGraph en Python ; asynchrone et SSE |
| D-008 | Extraction par `bolt-e4b` | Extraction par le générateur | Environ six fois plus rapide sur le passage testé |
| D-009 | Emplacements réservés au graphe, nombre de sources constant | Ajouter les passages du graphe au contexte | Isoler l’effet du graphe de la longueur du contexte |

## Synthèse du chapitre

RAGIFY sépare l’orchestration, exécutée localement dans le backend et Neo4j, de l’inférence, confiée à des modèles hébergés. Un pipeline d’indexation produit passages, vecteurs et faits du graphe ; un pipeline d’interrogation LangGraph décline six modes sur une même étape de génération citée. Le stockage unique dans Neo4j, filtré par propriétaire, sert à la fois la recherche dense, le graphe et l’authentification.
