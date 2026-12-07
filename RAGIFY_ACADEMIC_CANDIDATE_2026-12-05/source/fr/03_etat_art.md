# État de l’art

Ce chapitre présente les travaux sur lesquels RAGIFY s’appuie. Il suit l’évolution des méthodes de recherche, de la recherche lexicale à la recherche dense et hybride, puis décrit la génération augmentée par la recherche, le reclassement, les approches fondées sur les graphes de connaissances et les méthodes d’évaluation. Il se termine par les manques identifiés et le positionnement du projet.

## Recherche d’information traditionnelle et recherche lexicale

Les systèmes de recherche classiques représentent les documents par les termes qu’ils contiennent et classent les documents selon une fonction de pondération. Le cadre probabiliste de pertinence a conduit à BM25, qui reste une référence solide plus de trente ans après son introduction [@robertson2009bm25]. BM25 combine trois idées : un terme rare dans la collection est plus informatif (IDF), la répétition d’un terme dans un document augmente le score mais avec saturation (paramètre k₁), et un document long contient mécaniquement plus de termes, ce qui justifie une normalisation par la longueur (paramètre b).

La recherche lexicale est rapide, explicable (on peut dire quels termes ont contribué au score) et efficace sur les noms propres, les références et les codes. Sa faiblesse est le décalage de vocabulaire : un passage qui dit « remboursé » ne sera pas trouvé par une question qui dit « payé en retour ». Le banc d’essai BEIR a montré que BM25 reste difficile à battre hors du domaine d’entraînement des modèles neuronaux, ce qui motive son maintien comme condition de référence [@thakur2021beir].

## Recherche dense

La recherche dense représente questions et passages par des plongements et retrouve les passages les plus proches. Sentence-BERT a montré qu’un encodeur de type BERT entraîné sur des paires de phrases produit des plongements comparables par similarité cosinus [@reimers2019sbert]. Dense Passage Retrieval (DPR) a entraîné deux encodeurs, l’un pour les questions et l’autre pour les passages, et dépassé BM25 en réponse à des questions en domaine ouvert [@karpukhin2020dpr]. ColBERT a introduit l’interaction tardive : chaque jeton est représenté par un vecteur et la pertinence est calculée par correspondances jeton à jeton, ce qui améliore la précision au prix d’un index plus volumineux [@khattab2020colbert; @santhanam2022colbertv2].

Le classement MTEB compare les modèles de plongement sur de nombreuses tâches [@muennighoff2023mteb]. Les travaux de NVIDIA sur NV-Embed et NV-Retriever décrivent l’entraînement de modèles de plongement pour la recherche [@lee2024nvembed; @moreira2024nvretriever]. RAGIFY utilise un modèle de plongement hébergé par NVIDIA, `nvidia/nemotron-3.5-embed-1b`, retenu parmi les modèles disponibles sur le service (chapitre 4) ; ces articles ne décrivent pas ce modèle précis. Il produit des représentations distinctes pour les requêtes et les passages.

Pour passer à l’échelle, la recherche dense s’appuie sur des index de plus proches voisins approchés. HNSW organise les vecteurs en graphe de proximité à plusieurs niveaux et permet une recherche en temps sous-linéaire avec un rappel élevé [@malkov2018hnsw]. C’est la structure des index vectoriels de Neo4j utilisée par RAGIFY.

## Génération augmentée par la recherche

REALM a intégré un module de recherche au pré-entraînement d’un modèle de langage [@guu2020realm]. Lewis et al. ont proposé le terme RAG pour un modèle qui génère une réponse conditionnée par des passages retrouvés par DPR [@lewis2020rag]. Fusion-in-Decoder a montré qu’un générateur exploite mieux un grand nombre de passages lorsqu’il les encode séparément puis les combine dans le décodeur [@izacard2021fid].

Avec les grands modèles de langage suivant des instructions, le RAG est devenu une architecture d’assemblage : un module de recherche indépendant, puis un modèle générique auquel on transmet les passages dans l’invite. La revue de Gao et al. distingue le RAG « naïf » (indexer, rechercher, générer), le RAG « avancé » (optimisations avant et après la recherche : réécriture de requête, reclassement, compression du contexte) et le RAG « modulaire » (composants interchangeables et flux adaptatifs) [@gao2023ragsurvey]. Plusieurs travaux ajoutent une forme d’auto-évaluation : Self-RAG entraîne le modèle à décider quand chercher et à critiquer ses propres sorties [@asai2024selfrag] ; Corrective RAG évalue la qualité des passages retrouvés et déclenche une recherche corrective lorsqu’ils sont insuffisants [@yan2024crag] ; HyDE génère un document hypothétique et recherche les passages proches de celui-ci [@gao2023hyde].

Un point d’attention récurrent est la manière dont le modèle utilise le contexte. Liu et al. ont montré que la performance baisse lorsque l’information pertinente se trouve au milieu d’un long contexte [@liu2024lostmiddle]. Cela plaide pour transmettre peu de passages, bien classés, plutôt qu’un contexte maximal.

## Recherche hybride

La recherche lexicale et la recherche dense échouent sur des cas différents, d’où l’intérêt de les combiner. La difficulté est que leurs scores ne sont pas comparables : un score BM25 n’a pas d’échelle fixe, alors qu’une similarité cosinus est comprise entre −1 et 1. Deux familles de fusion existent : la fusion par scores, après normalisation (par exemple min-max), et la fusion par rangs. La fusion par rang réciproque (RRF) de Cormack et al. ignore les scores et additionne, pour chaque document, l’inverse de son rang dans chaque liste, décalé par une constante k [@cormack2009rrf] :

Equation: RRF(d) = Σ_r w_r / (k + rang_r(d)) | eq-rrf

où rangᵣ(d) est le rang (à partir de 1) du document d dans la liste r, wᵣ un poids (1 par défaut) et k une constante, habituellement 60. Un document absent d’une liste n’y contribue pas. RRF est simple, sans paramètre à apprendre, et robuste ; c’est la fusion par défaut de RAGIFY, la fusion min-max étant également implémentée.

## Reclassement

Le reclassement applique un modèle plus coûteux à un petit nombre de candidats. Nogueira et Cho ont montré qu’un cross-encoder BERT qui lit la question et le passage ensemble améliore nettement le classement des premiers résultats [@nogueira2019rerank]. Le schéma « recherche rapide puis reclassement » est devenu standard dans les pipelines RAG avancés [@gao2023ragsurvey]. Dans RAGIFY, un modèle de reclassement hébergé reçoit la question et jusqu’à 40 candidats, et renvoie un score de pertinence pour chacun.

## Graphes de connaissances et GraphRAG

Un graphe de connaissances représente des entités (personnes, organisations, produits, lieux) et les relations typées qui les relient. Les approches GraphRAG utilisent un tel graphe, souvent extrait automatiquement des documents par un LLM, pour améliorer la recherche ou la génération. La revue de Peng et al. distingue l’indexation fondée sur le graphe, la recherche guidée par le graphe et la génération enrichie par le graphe [@peng2024graphragsurvey].

Le GraphRAG de Microsoft construit un graphe d’entités, le partitionne en communautés et génère des résumés de communautés pour répondre à des questions globales sur un corpus entier [@edge2024graphrag]. LightRAG combine un graphe et des vecteurs avec une recherche à deux niveaux (entités précises et thèmes généraux) et une mise à jour incrémentale [@guo2024lightrag]. HippoRAG s’inspire de la mémoire humaine et applique un PageRank personnalisé sur le graphe à partir des entités de la question [@gutierrez2024hipporag]. Ces travaux montrent l’intérêt des relations entre entités pour les questions qui demandent de relier plusieurs faits, mais ils reposent sur une extraction par LLM coûteuse et dont la qualité varie.

## Évaluation des systèmes RAG

L’évaluation d’un système RAG porte sur deux niveaux. La **recherche** se mesure avec des métriques classiques, à partir de jugements de pertinence : rappel et précision aux k premiers résultats, taux de succès (au moins un document pertinent), rang réciproque moyen (MRR) et nDCG, qui pénalise les documents pertinents classés bas [@thakur2021beir]. La **génération** se mesure par la justesse de la réponse par rapport à une réponse de référence, la fidélité aux sources (la réponse n’affirme-t-elle que ce que les passages soutiennent ?) et la pertinence de la réponse.

RAGAS propose des métriques sans réponse de référence, calculées par un LLM juge, pour la fidélité, la pertinence de la réponse et la qualité du contexte [@es2024ragas]. ARES entraîne des juges légers et utilise un petit ensemble annoté pour calibrer les estimations [@saadfalcon2024ares]. Un LLM juge peut être biaisé, en particulier s’il appartient à la même famille que le modèle évalué ; ce biais n’est pas mesuré dans ce travail, et une vérification humaine permet de l’évaluer.

Pour les questions multi-sauts, le jeu de données MultiHop-RAG fournit un corpus fermé d’articles de presse, des questions dont la preuve s’étend sur deux à quatre articles, les articles de preuve de référence et des questions sans réponse [@tang2024multihoprag]. Il correspond au cadre de RAGIFY : un corpus fermé interrogé par des questions qui exigent de relier plusieurs documents.

## Manques identifiés

L’examen de ces travaux fait apparaître plusieurs manques au regard de l’objectif du projet :

- **Comparaisons à conditions égales.** Les travaux GraphRAG comparent souvent des systèmes complets qui diffèrent aussi par le modèle, l’invite ou la quantité de contexte. Il est alors difficile d’attribuer une différence au graphe lui-même.
- **Coût de l’extraction.** La construction du graphe par LLM est coûteuse, et sa qualité dépend du modèle d’extraction ; pour RAGIFY, tout gain du graphe devra être mis en regard de ce coût, mesuré à l’indexation (section 7.7).
- **Traçabilité dans un produit utilisable.** Les prototypes de recherche montrent rarement à l’utilisateur final, phrase par phrase, de quel passage provient chaque affirmation, ni les scores réels de chaque étape.
- **Abstention.** La capacité à répondre « preuves insuffisantes » est moins souvent mesurée que la justesse.

## Positionnement de RAGIFY

RAGIFY se situe dans la famille du RAG avancé et modulaire. Il ne propose pas un nouvel algorithme de recherche ; il combine des techniques établies (BM25, recherche dense HNSW, RRF, reclassement cross-encoder, expansion par graphe) dans une plateforme utilisable, et organise ces techniques en six conditions comparables. Par rapport aux travaux cités :

- l’expansion par graphe de RAGIFY est locale et guidée par les passages : elle part des passages que la recherche hybride retournerait et suit les entités qu’ils mentionnent, sans résumés de communautés ;
- le nombre maximal de sources transmises au générateur est le même de C2 à C6, le graphe disposant d’emplacements réservés afin d’isoler son effet ; C1 ne reçoit aucune source ;
- chaque relation extraite doit être justifiée par un extrait du passage, et les données de chaque utilisateur sont isolées dans le graphe ;
- l’interface expose les citations et, dans une vue détaillée, les classements et scores réels de chaque étape.

Les approches adaptatives (Self-RAG, Corrective RAG, HyDE) et les autres façons d’exploiter le graphe (résumés de communautés du GraphRAG de Microsoft, recherche à deux niveaux de LightRAG, PageRank personnalisé d’HippoRAG) relèvent pour RAGIFY des perspectives : elles sont considérées mais non implémentées.

## Synthèse du chapitre

La recherche lexicale et la recherche dense sont complémentaires, et leur fusion par rangs est simple et robuste. Le reclassement par cross-encoder améliore les premiers résultats. Le GraphRAG exploite les relations entre entités mais à un coût d’extraction élevé, et ses gains sont difficiles à isoler dans les comparaisons publiées. RAGIFY assemble ces techniques en une plateforme traçable et les rend comparables à conditions égales.
