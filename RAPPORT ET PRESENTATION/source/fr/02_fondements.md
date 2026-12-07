# Fondements théoriques

Ce chapitre rassemble les notions nécessaires pour comprendre RAGIFY. Il part de l’apprentissage automatique et du traitement automatique du langage, présente l’architecture Transformer et les grands modèles de langage, puis les représentations vectorielles et la recherche d’information. Il se termine par les limites d’un modèle de langage utilisé seul, qui justifient l’approche RAG.

## Intelligence artificielle et apprentissage automatique

L’intelligence artificielle désigne l’ensemble des méthodes qui permettent à une machine d’accomplir des tâches associées à l’intelligence humaine, comme comprendre un texte ou répondre à une question. L’apprentissage automatique en est la branche dans laquelle un modèle apprend une fonction à partir d’exemples plutôt que de règles écrites à la main. Un modèle est une fonction paramétrée ; l’apprentissage ajuste ses paramètres pour minimiser une erreur mesurée sur des données d’entraînement.

L’apprentissage profond utilise des réseaux de neurones composés de nombreuses couches. Chaque couche transforme une représentation numérique en une autre ; les couches successives captent des régularités de plus en plus abstraites. Ce sont ces réseaux, entraînés sur de très grands corpus de textes, qui produisent les modèles de langage et les modèles de plongement utilisés dans ce projet.

## Traitement automatique du langage

Le traitement automatique du langage (NLP) étudie la manière dont une machine peut analyser, représenter et produire du langage humain. Les tâches qui concernent directement RAGIFY sont la recherche de passages pertinents pour une question, l’évaluation de la pertinence d’un passage, l’extraction d’entités nommées et de relations, et la génération d’une réponse rédigée.

Un texte doit d’abord être converti en unités manipulables. La **tokenisation** découpe le texte en jetons (tokens). Les modèles récents utilisent des sous-mots : un mot fréquent forme un seul jeton, un mot rare est découpé en plusieurs fragments, ce qui permet de représenter n’importe quel texte avec un vocabulaire fini. Le nombre de jetons détermine le coût d’un appel à un modèle et la quantité de texte qu’il peut lire en une fois. Dans RAGIFY, la taille du contexte transmis au générateur est bornée en jetons (section 6.13).

La recherche lexicale BM25 de RAGIFY utilise une tokenisation plus simple, en mots : le texte est mis en minuscules, ses accents sont supprimés, puis il est découpé selon les caractères non alphanumériques, sans racinisation, afin que chaque terme qui contribue à un score reste identifiable. Cette différence est volontaire : BM25 compare des mots exacts, alors que les modèles neuronaux comparent des représentations apprises.

## Plongements et représentations vectorielles

Un plongement (embedding) est un vecteur de nombres réels qui représente un texte. Un modèle de plongement est entraîné pour que des textes de sens proche aient des vecteurs proches, même lorsqu’ils n’emploient pas les mêmes mots [@reimers2019sbert; @karpukhin2020dpr]. Dans RAGIFY, chaque passage est représenté par un vecteur de 2 048 dimensions produit par le modèle hébergé `nvidia/nemotron-3.5-embed-1b`.

La proximité entre deux vecteurs se mesure habituellement par la similarité cosinus, qui ne dépend que de l’angle entre eux :

Equation: cos(q, d) = (q · d) / (‖q‖ ‖d‖) | eq-cosine

où q est le vecteur de la question, d celui du passage, q · d leur produit scalaire et ‖·‖ la norme euclidienne. La valeur vaut 1 pour deux vecteurs de même direction, 0 pour deux vecteurs orthogonaux. Les modèles de plongement destinés à la recherche distinguent souvent la représentation d’une requête de celle d’un passage : RAGIFY envoie les passages avec le type « passage » et les questions avec le type « query », au même modèle, et ne mélange jamais des vecteurs produits par des modèles différents.

## Transformers et mécanisme d’attention

L’architecture Transformer [@vaswani2017attention] est à la base des modèles de langage et de plongement actuels. Son élément central est l’attention : pour construire la représentation d’un jeton, le modèle pondère les représentations de tous les autres jetons de la séquence selon leur pertinence. L’attention par produit scalaire normalisé s’écrit :

Equation: Attention(Q, K, V) = softmax(Q Kᵀ / √d_k) V | eq-attention

Q, K et V sont les matrices de requêtes, de clés et de valeurs obtenues par projections linéaires des représentations d’entrée, et dₖ est la dimension des clés ; la division par √dₖ stabilise les gradients. Plusieurs têtes d’attention travaillent en parallèle sur des projections différentes, et leurs sorties sont concaténées. Contrairement aux réseaux récurrents, l’attention traite tous les jetons simultanément, ce qui permet d’entraîner des modèles sur de très grands volumes de texte.

Deux familles de modèles dérivent de cette architecture. Les **encodeurs**, comme BERT [@devlin2019bert], lisent toute la séquence dans les deux sens et produisent des représentations ; ils servent à la classification, au plongement et au reclassement. Les **décodeurs** génèrent un texte jeton par jeton, chaque jeton dépendant des précédents ; ce sont les grands modèles de langage génératifs.

## Grands modèles de langage

Un grand modèle de langage est un décodeur Transformer comportant des milliards de paramètres, pré-entraîné à prédire le jeton suivant sur un très grand corpus, puis ajusté pour suivre des instructions. Il peut répondre à une question, résumer un texte ou extraire des informations structurées à partir d’une simple consigne en langage naturel (l’invite, ou prompt).

Certains modèles récents produisent, avant leur réponse, un raisonnement interne dont les jetons sont facturés mais non affichés. Les essais réalisés pendant le projet ont montré que plusieurs modèles hébergés testés sont de ce type, ce qui a deux conséquences pratiques : la limite de jetons de sortie doit prévoir ce raisonnement, et les mesures de coût doivent compter ces jetons à part.

## Recherche d’information

La recherche d’information consiste à retrouver, dans une collection, les documents ou passages pertinents pour un besoin exprimé par une requête. Deux grandes familles de méthodes existent.

La **recherche lexicale** (ou creuse) compare les mots de la requête à ceux des documents. Sa forme de référence est BM25 [@robertson2009bm25], qui attribue à un document d un score pour une requête q :

Equation: BM25(q, d) = Σ_{t ∈ q} IDF(t) · f(t, d) · (k₁ + 1) / ( f(t, d) + k₁ · (1 − b + b · |d| / avgdl) ) | eq-bm25

f(t, d) est le nombre d’occurrences du terme t dans d, |d| la longueur de d en mots, avgdl la longueur moyenne des documents de la collection, k₁ un paramètre qui contrôle la saturation de la fréquence et b un paramètre qui contrôle la normalisation par la longueur. IDF(t) donne plus de poids aux termes rares. RAGIFY utilise k₁ = 1,2, b = 0,75 et une IDF non négative de la forme log(1 + (N − nₜ + 0,5) / (nₜ + 0,5)), où N est le nombre de passages et nₜ le nombre de passages qui contiennent t.

La **recherche dense** compare les plongements de la requête et des documents (équation eq-cosine). Elle retrouve des paraphrases, mais elle est moins fiable sur les noms propres, les codes et les termes rares, que BM25 traite bien. Pour retrouver rapidement les plus proches voisins parmi des milliers ou millions de vecteurs, on utilise des index approchés ; RAGIFY s’appuie sur l’index HNSW de Neo4j, un graphe de proximité hiérarchique qui donne un bon compromis entre rapidité et rappel [@malkov2018hnsw].

## Similarité sémantique et pertinence

Similarité et pertinence ne sont pas synonymes. Deux textes peuvent traiter du même sujet sans que l’un réponde à l’autre. Les modèles de plongement de type bi-encodeur calculent séparément le vecteur de la question et celui du passage, ce qui permet de pré-calculer les vecteurs des passages mais limite la finesse de la comparaison. Un **cross-encoder** lit au contraire la question et le passage ensemble et produit directement un score de pertinence [@nogueira2019rerank]. Il est plus précis mais beaucoup plus coûteux, car il doit être appelé pour chaque paire. D’où l’organisation en deux temps utilisée dans RAGIFY : une recherche rapide sélectionne quelques dizaines de candidats, puis un cross-encoder les reclasse.

## Limites d’un modèle de langage utilisé seul

Un LLM utilisé seul présente plusieurs limites pour interroger des documents d’organisation :

- **Connaissance figée et générale.** Ses connaissances s’arrêtent à ses données d’entraînement et ne contiennent pas les documents privés de l’organisation.
- **Hallucinations.** Il peut produire des réponses fluides mais fausses, sans signaler son incertitude [@huang2023hallucination].
- **Absence de traçabilité.** Il ne peut pas indiquer de quel document provient une affirmation.
- **Contexte limité.** On ne peut pas lui transmettre une collection entière à chaque question ; et même lorsque le contexte est long, l’information placée au milieu d’un long contexte est moins bien exploitée [@liu2024lostmiddle].

La génération augmentée par la recherche répond à ces limites en ne transmettant au modèle que quelques passages choisis, numérotés, et en lui demandant de répondre uniquement à partir d’eux et de les citer. Le chapitre suivant présente l’état de l’art de cette approche.

## Synthèse du chapitre

Les textes sont transformés en jetons pour les modèles neuronaux et en mots pour BM25. Les plongements placent les textes de sens voisin à proximité dans un espace vectoriel, ce qui permet une recherche par le sens ; BM25 permet une recherche par les mots exacts. Les Transformers, grâce à l’attention, fournissent à la fois les modèles de plongement, les cross-encoders de reclassement et les grands modèles génératifs. Un LLM seul ne connaît pas les documents privés et ne cite pas ses sources ; c’est la recherche qui lui fournit des preuves vérifiables.
