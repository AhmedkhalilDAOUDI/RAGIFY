::: remerciements
Je remercie mon encadrant pédagogique, Dr. Abdelali El Bouchti, pour son encadrement tout au long de ce projet.

Je remercie également l’équipe pédagogique de l’Executive Master Data Engineering de l’École Hassania des Travaux Publics pour la formation dispensée, ainsi que les membres du jury pour le temps consacré à l’évaluation de ce travail.
:::

::: resume
Quand une réponse dépend de plusieurs documents internes, retrouver un passage pertinent ne suffit pas toujours. Il faut aussi relier les éléments de preuve et permettre au lecteur de revenir aux sources. C'est le problème abordé dans ce projet.

RAGIFY permet d’importer un corpus documentaire, de l’interroger en langage naturel et d’ouvrir les passages cités. La plateforme associe la recherche sémantique à BM25, fusionne leurs classements par rang réciproque, puis peut reclasser les passages ou compléter la recherche à l’aide d’un graphe de connaissances. Neo4j stocke les vecteurs et le graphe ; LangGraph orchestre le traitement et la génération s’appuie sur les modèles hébergés par NVIDIA NIM. Le système vérifie les identifiants de citation et mesure la part des phrases citées. Cette mesure ne prouve pas, à elle seule, que la source étaye chaque affirmation.

Des essais de bout en bout ont vérifié le fonctionnement de la chaîne sur des cas ciblés. Le protocole MultiHop-RAG prévoit une comparaison entre six conditions, du modèle sans documents à la recherche enrichie par le graphe. L’index de recherche est prêt, mais le graphe du corpus d’évaluation reste incomplet. La comparaison n’a donc pas encore été exécutée et rien ne permet, à ce stade, de conclure que le graphe améliore les résultats. Une vérification hors ligne de BM25 seul sur les questions de développement trouve au moins un article de preuve pour 149 des 150 questions avec réponse, mais tous pour 73 seulement.
:::

::: motscles
Génération augmentée par la recherche ; recherche hybride ; BM25 ; plongements sémantiques ; reclassement ; graphe de connaissances ; GraphRAG ; Neo4j ; LangGraph ; NVIDIA NIM ; citations.
:::

::: abstract
A question about internal documents can require evidence from more than one file. Finding a relevant passage may not be enough: the system also has to bring the evidence together and let the reader check it. That is the problem this project addresses.

RAGIFY lets users upload a document collection, ask questions in natural language and open the passages cited in an answer. It combines semantic retrieval and BM25 through reciprocal rank fusion, with optional reranking and expansion through a knowledge graph. Neo4j stores the vectors and the graph, LangGraph coordinates the pipeline, and generation uses NVIDIA NIM hosted models. RAGIFY checks citation identifiers and measures how many sentences carry citations. That measure alone cannot show that the cited passages support every claim.

Targeted end-to-end tests established that the pipeline works on the cases tested. The MultiHop-RAG protocol compares six conditions, from a language model without documents to graph-augmented retrieval. The search index is ready, but the evaluation graph is incomplete. The comparison has not yet been run, so the report does not conclude that the graph improves the results. An offline check of BM25 alone on the development questions finds at least one evidence article for 149 of 150 answerable questions, but all of them for only 73.
:::

::: keywords
Retrieval-augmented generation; hybrid retrieval; BM25; semantic embeddings; reranking; knowledge graph; GraphRAG; Neo4j; LangGraph; NVIDIA NIM; citations.
:::

::: abreviations
API | Application Programming Interface (interface de programmation)
BM25 | Best Matching 25 (fonction de pondération lexicale)
CPU | Central Processing Unit
DOCX | Format de document Word (Office Open XML)
HNSW | Hierarchical Navigable Small World (index de plus proches voisins approchés)
HTTP | HyperText Transfer Protocol
IDF | Inverse Document Frequency (fréquence documentaire inverse)
JSON | JavaScript Object Notation
LLM | Large Language Model (grand modèle de langage)
MRR | Mean Reciprocal Rank
nDCG | normalized Discounted Cumulative Gain
NIM | NVIDIA Inference Microservices
NLP | Natural Language Processing (traitement automatique du langage)
OCR | Optical Character Recognition (reconnaissance optique de caractères)
PDF | Portable Document Format
RAG | Retrieval-Augmented Generation (génération augmentée par la recherche)
REST | Representational State Transfer
RQ | Research Question (question de recherche)
RRF | Reciprocal Rank Fusion (fusion par rang réciproque)
SHA-256 | Secure Hash Algorithm, 256 bits
SSE | Server-Sent Events
TF | Term Frequency (fréquence du terme)
:::
