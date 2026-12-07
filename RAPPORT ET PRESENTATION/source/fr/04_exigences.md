# Exigences et méthodologie

Ce chapitre énonce ce que le système doit faire et sous quelles contraintes, puis décrit la démarche suivie : méthode de recherche, choix des technologies, conception expérimentale et mode de développement.

## Exigences fonctionnelles

Les exigences fonctionnelles découlent de la spécification du projet. Elles sont résumées dans le tableau suivant, avec leur état.

Table: Exigences fonctionnelles et état d’implémentation | tab-fr
| N° | Exigence | État |
|---|---|---|
| EF1 | Se connecter avec un compte créé par l’administrateur, et se déconnecter ; chaque utilisateur ne voit que ses documents | Implémenté |
| EF2 | Importer des documents PDF, DOCX, Markdown et texte | Implémenté |
| EF3 | Lire les pages numérisées sans couche de texte par OCR | Implémenté |
| EF4 | Détecter un fichier déjà importé et ne pas le réindexer | Implémenté |
| EF5 | Lister et supprimer ses documents, la suppression retirant aussi les passages et les faits du graphe | Implémenté |
| EF6 | Poser une question en langage naturel et recevoir une réponse diffusée au fil de l’eau | Implémenté |
| EF7 | Afficher les citations de la réponse, chacune reliée au passage source, avec document et page | Implémenté |
| EF8 | Répondre « preuves insuffisantes » lorsque les sources ne permettent pas de répondre | Implémenté |
| EF9 | Choisir parmi six modes de recherche (LLM seul, dense, lexical, hybride, hybride avec reclassement, GraphRAG) | Implémenté |
| EF10 | Vue détaillée (« Mode recherche » dans l’interface) : afficher les classements, scores et durées de chaque étape | Implémenté |
| EF11 | Explorer le graphe de connaissances extrait de ses documents | Implémenté |
| EF12 | Évaluer les modes sur un jeu de données public avec des métriques reproductibles | Outillé, campagne non exécutée |

## Exigences non fonctionnelles

Table: Exigences non fonctionnelles | tab-nf
| N° | Exigence | Mise en œuvre |
|---|---|---|
| ENF1 | Sécurité de la clé d’accès aux modèles | Clé lue côté serveur uniquement, jamais transmise au navigateur ni enregistrée dans le dépôt |
| ENF2 | Isolation des données | Chaque requête de stockage et de graphe est filtrée par l’identifiant du propriétaire, dérivé de la session et jamais de la requête |
| ENF3 | Documents non fiables | Les passages sont présentés au modèle comme des données ; l’invite interdit de suivre les instructions qu’ils contiennent |
| ENF4 | Protection du quota d’inférence | Limites de taille d’import (25 Mo), de longueur de question (4 000 caractères) et de débit (seau à jetons, 10 requêtes par minute) |
| ENF5 | Ressources limitées | Machine de développement à 8 Go de mémoire : aucune inférence locale, Neo4j limité en mémoire |
| ENF6 | Explicabilité | Tous les scores affichés sont des valeurs calculées réelles ; chaque citation renvoie à un passage stocké |
| ENF7 | Reproductibilité | Invites versionnées, identifiants de modèles et paramètres enregistrés avec chaque exécution d’évaluation |
| ENF8 | Accessibilité et bilinguisme | Interface en français et en anglais, mode de mouvement réduit, mise en page mobile |
| ENF9 | Testabilité | Tests unitaires et d’intégration pour chaque module ; services externes simulés dans les tests unitaires |

## Méthodologie de recherche

Le projet relève de la recherche en ingénierie : il construit un artefact, puis l’évalue de manière contrôlée. La démarche comporte quatre temps :

1. **Cadrage.** Lecture de la spécification, recensement de la littérature (une bibliographie de 29 références, dont chaque entrée a été vérifiée auprès des métadonnées arXiv et Semantic Scholar, plus l’article du jeu de données MultiHop-RAG), vérification des modèles hébergés disponibles par des appels réels.
2. **Construction.** Réalisation incrémentale du système, chaque composant étant livré avec ses tests et vérifié sur des services réels.
3. **Préenregistrement.** Rédaction d’un protocole d’évaluation figé avant toute exécution sur les données de test : questions de recherche, conditions, métriques, découpage des données, tests statistiques.
4. **Évaluation et analyse.** Exécution des conditions sur le jeu de données, puis analyse appariée. Cette étape n’est pas encore réalisée (chapitre 7).

## Choix des technologies

Les technologies ont été retenues à partir de la spécification du projet (qui cite LangGraph, Neo4j et GraphRAG), des contraintes de ressources et de vérifications documentaires et expérimentales. Chaque choix est consigné dans le journal de décisions du projet.

Table: Technologies et statut | tab-tech
| Rôle | Technologie | Justification principale | Statut |
|---|---|---|---|
| Langage et API | Python 3.11, FastAPI | LangGraph est d’abord conçu pour Python ; FastAPI apporte validation typée, entrées-sorties asynchrones et diffusion SSE | Implémenté |
| Orchestration | LangGraph | Cité par la spécification ; le pipeline est un graphe d’états avec branches par mode | Implémenté |
| Stockage, vecteurs et graphe | Neo4j 2026.10.2 Community | Un seul service pour documents, passages, index vectoriel HNSW et graphe de connaissances ; pas de base vectorielle séparée sur une machine de 8 Go | Implémenté |
| Recherche lexicale | BM25 implémenté dans le backend | L’index plein texte de Neo4j renvoie un score Lucene dont la documentation n’expose pas les paramètres ; une implémentation propre rend k₁, b et la contribution de chaque terme visibles | Implémenté |
| Fusion | RRF (k = 60), min-max | RRF est robuste et sans apprentissage [@cormack2009rrf] | Implémenté |
| Plongements | `nvidia/nemotron-3.5-embed-1b` (2 048 dimensions) | Disponible et vérifié par appel réel ; latence et stockage inférieurs au modèle 8B | Implémenté |
| Reclassement | `nvidia/nemotron-3.5-rerank-1b` | Seul modèle de reclassement accessible lors de la vérification | Implémenté |
| Génération | `nvidia/nemotron-3.5-super-vl-120b-a12b` | Réponse correcte et citée lors des essais ; choix provisoire à confirmer par l’évaluation | Implémenté |
| Extraction du graphe | `nvidia/nemotron-3.5-bolt-e4b` | Environ six fois plus rapide que le générateur sur un passage de test, sans jetons de raisonnement | Implémenté |
| OCR | `nvidia/nemotron-ocr-v1` | Inférence hébergée ; Tesseract, réseau neuronal local, aurait enfreint la règle d’inférence hébergée | Implémenté |
| Interface | HTML, CSS et JavaScript sans framework | Pages statiques servies par le backend, sans étape de compilation | Implémenté |
| Conteneurisation de Neo4j | Docker Compose | Ports limités à la machine locale, mémoire plafonnée | Implémenté |
| Fusion par apprentissage, ColBERT | — | Considérés ; non nécessaires au protocole | Considéré |
| Réécriture de requête, HyDE, auto-correction | — | Considérés comme améliorations adaptatives | Perspective |
| Conteneur du backend, intégration continue, observabilité | — | Non commencés | Perspective |

Deux choix méritent d’être détaillés. **L’OCR hébergé** : la spécification demande l’OCR sans désigner de moteur. Tesseract, l’outil habituel, repose depuis sa version 4 sur un réseau de neurones LSTM ; l’exécuter localement aurait contredit la règle selon laquelle toute inférence neuronale est hébergée. Le modèle `nvidia/nemotron-ocr-v1` a répondu correctement lors d’un essai réel. **Le modèle d’extraction** : sur un même passage de test, le modèle génératif a mis 30 s et produit 3 630 jetons, dont 3 145 de raisonnement, pour extraire 8 entités et 7 relations ; le modèle `bolt-e4b` a mis 4,8 s sans raisonnement et conservé 7 entités et 5 relations. Sur un document de 100 passages, cela représente environ 8 minutes au lieu de 50. Cette comparaison ne porte que sur un passage ; le rappel de l’extraction est donc une menace pour la validité de la condition GraphRAG, discutée au chapitre 7.

## Conception expérimentale

L’évaluation compare six conditions qui correspondent aux six modes du système (décision D-004) :

- **C1 LLM seul** : le modèle répond sans document ;
- **C2 dense** : recherche par plongements ;
- **C3 lexical** : recherche BM25 ;
- **C4 hybride** : fusion RRF de C2 et C3 ;
- **C5 hybride avec reclassement** : C4 suivi du cross-encoder ;
- **C6 GraphRAG** : C5 avec expansion par le graphe de connaissances.

Le corpus, le découpage (stratégie structurelle, 1 200 caractères, chevauchement de 150), le modèle de génération et la température 0 sont fixés. De C2 à C6, l’invite `grounded-v1`, le budget de contexte, la limite de 8 sources et les 40 candidats sont communs ; C1, sans recherche ni sources, utilise une invite distincte. Les modèles de plongement et de reclassement interviennent uniquement dans les conditions qui emploient ces étapes. La comparaison principale est C6 contre C5 : le graphe apporte-t-il quelque chose à la meilleure chaîne sans graphe ? Les comparaisons secondaires sont C5 contre C4 (reclassement), C4 contre C2 et C3 (fusion), et C2 à C6 contre C1 (apport de la recherche). Le détail du protocole est donné au chapitre 7.

## Méthodologie d’évaluation

Les métriques de recherche sont calculées au niveau du document : un passage retrouvé est pertinent si son article figure parmi les articles de preuve de la question. Les métriques de génération mesurent la justesse de la réponse, la précision et le rappel des citations, et le taux d’abstention sur les questions sans réponse. La fidélité est mesurée par un LLM juge, en métrique secondaire validée par une vérification manuelle. Les comparaisons sont appariées par question, avec intervalles de confiance par bootstrap et tests de permutation corrigés par la méthode de Holm-Bonferroni.

## Démarche de développement

Le développement est incrémental, guidé par les tests et organisé en tâches courtes, chacune développée sur sa propre branche de travail, relue, puis fusionnée. Les tests unitaires remplacent les services externes par des simulations (requêtes HTTP simulées pour les modèles hébergés), et les tests d’intégration s’exécutent contre une base Neo4j réelle. Chaque étape importante a été suivie d’un essai de bout en bout sur les services réels, consigné dans un compte rendu daté, présenté explicitement comme illustratif et non comme un résultat expérimental.

## Synthèse du chapitre

Les exigences portent sur l’import et l’interrogation de documents avec citations, la sélection de modes de recherche et l’évaluation, sous des contraintes de sécurité, d’isolation et de ressources. Les technologies retenues suivent la spécification et des vérifications réelles. La conception expérimentale fixe les paramètres communs et explicite les différences propres à chaque condition, notamment l’invite sans sources de C1.
