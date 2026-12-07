# Leçon 11 — Jury blanc

Pour chaque question : lisez-la, répondez à voix haute en moins d'une minute, puis comparez avec la réponse. Les réponses ne disent que ce que le dépôt prouve.

## Le problème et le choix du RAG

**1. Pourquoi ne pas simplement envoyer les documents au modèle ?**
Le contexte d'un modèle est limité et chaque token coûte du temps et du quota. Il faudrait renvoyer tous les documents à chaque question. Le RAG ne sélectionne que les passages utiles et permet de **citer** la source de chaque phrase.

**2. Pourquoi pas un affinage (*fine-tuning*) sur les documents ?**
Un modèle affiné ne cite pas ses sources, se met à jour mal quand un document change, et demanderait du calcul que la machine de 8 Go n'a pas. La consigne interdit aussi d'exécuter des modèles en local.

## Recherche

**3. Pourquoi BM25 en plus du dense ?**
Le dense trouve les reformulations, BM25 les correspondances exactes (noms rares, codes) et s'explique mot par mot. Fil rouge : BM25 met B3 3ᵉ ; le dense jouet le met 1ᵉʳ ; la fusion le met 1ᵉʳ.

**4. Pourquoi RRF et pas une moyenne des scores ?**
Les échelles ne sont pas comparables. RRF n'utilise que les rangs (1/(60 + rang)), sans normalisation, et récompense l'accord entre les deux listes.

**5. Pourquoi BM25 n'est-il pas fait par Neo4j ?**
D'après la documentation consultée en phase 1, la recherche plein texte de Neo4j n'est pas documentée comme du BM25. Le calcul dans le backend donne des scores contrôlés et explicables, avec les contributions par terme (décision D-005).

**6. À quoi sert le reclassement ?**
Un cross-encoder lit question et passage ensemble : plus précis, plus lent. Il ne passe que sur 40 candidats. Ses logits ne sont comparables qu'à l'intérieur d'une même question.

## Graphe

**7. Qu'apporte le graphe, concrètement ?**
Il relie des passages par des entités partagées. Si une question demande deux faits de deux documents, l'expansion part des meilleurs passages et atteint ceux qui partagent une entité, ou une entité voisine à un saut. Jusqu'à deux places de la sélection finale leur sont réservées (au plus top_k/2).

**8. GraphRAG est-il meilleur ?**
**Non démontré.** Sur l'essai du 2026-12-02, avec top_k = 2, il a amené le passage décisif ; avec top_k = 3, les deux modes ont retrouvé les mêmes passages. Le fil rouge montre aussi un cas où il remplace un bon passage. La comparaison C6 contre C5 sur MultiHop-RAG n'est pas encore exécutée.

**9. Comment évitez-vous que le modèle invente des relations ?**
Chaque relation doit porter un extrait exact, de 300 caractères au plus, présent dans le passage, sinon elle est rejetée. Les types sont fermés (11 et 11). L'invite traite le passage comme une donnée non fiable. L'instruction injectée « HACKED » a été ignorée lors de l'essai.

**10. Pourquoi des places réservées ?**
À l'essai API du 2026-12-02, sur un corpus de 4 passages, les passages d'entrée (jusqu'à cinq) couvraient tout le corpus et l'ordre du reclasseur décidait seul : le graphe ne pouvait rien changer. Les places réservées (décision D-009) remplacent des sources sans en ajouter, pour que tous les modes reçoivent le même nombre de sources.

**11. Combien coûte le graphe ?**
L'extraction appelle le modèle pour chaque passage. Médiane d'environ deux minutes par article sur l'index d'évaluation (112 s sur les 358 enregistrements terminés et chronométrés, 125 s sur le dernier enregistrement de chaque article quand il porte une durée), contre une demi-seconde pour les plongements. 251 articles sur 609 sont à reprendre.

## Génération et confiance

**12. Comment savez-vous qu'une réponse est fondée ?**
L'invite exige une citation par phrase factuelle. Le code retire les numéros invalides, relie chaque citation à son passage et mesure la couverture. Il ne rejette pas une phrase non citée : il la mesure. L'interface rend chaque citation cliquable jusqu'au document et à la page.

**13. Que se passe-t-il quand les documents ne contiennent pas la réponse ?**
Le modèle doit répondre `INSUFFICIENT_EVIDENCE` suivi d'une phrase. S'il n'y a aucune source, la réponse est produite sans appel au modèle. L'évaluation mesure l'abstention correcte sur les 301 questions sans réponse.

**14. Une panne peut-elle passer pour une abstention ?**
Dans l'évaluation sur `main`, non : l'échec est un champ à part, qui vaut 0 et reste au dénominateur. Dans l'API, la réponse porte `insufficient_evidence: true` sans champ d'échec : l'utilisateur ne voit pas la différence. C'est une amélioration à faire.

**15. Comment résistez-vous à l'injection d'invite ?**
Sources marquées comme données non fiables dans l'invite, balises `<source>` neutralisées dans les documents, extraits du graphe vérifiés, températures à 0. Aucun audit externe n'a été fait.

## Évaluation

**16. Pourquoi MultiHop-RAG ?**
Corpus commun de 609 articles (comme une base documentaire), preuves réparties sur 2 à 4 documents, articles de preuve connus, réponses courtes, 301 questions sans réponse. HotpotQA et 2WikiMultihopQA donnent à chaque question ses propres paragraphes au lieu d'un corpus commun.

**17. Comment garantissez-vous une comparaison équitable ?**
Tout est fixé sauf le mode. Réglage uniquement sur 200 questions de développement. Comparaisons préenregistrées et appariées par question, bootstrap à 10 000 tirages, test de permutation, correction de Holm-Bonferroni. Les résultats nuls seront publiés.

**18. Pourquoi n'avez-vous pas de résultats ?**
L'extraction du graphe est longue, et 251 articles ont un statut d'échec, enregistré sous la charge des services hébergés et avant la correction du 2026-12-03 : ce nombre est à recalculer à la reprise. La condition C6 refuse de tourner sur un graphe incomplet. C2 à C5 pourraient tourner, mais la campagne a été mise en pause. Le rapport le dit au lieu de présenter des chiffres partiels.

**19. Votre juge LLM est-il fiable ?**
Il appartient à la même famille que le générateur, ce qui peut le rendre indulgent. C'est pour cela que la fidélité est une métrique secondaire, qui sera validée à la main sur 50 réponses. Le juge n'est pas encore branché dans le script d'exécution.

## Version et organisation

**20. Quelle version du code le rapport décrit-il ?**
**Réponse en attente de la décision de Khalil (revue, constat B1).** Faits à connaître : le dépôt public est l'instantané `d07fe38`, avec connexion. La branche locale `main` a retiré la connexion (`5c40c51`) et ajouté les corrections d'évaluation (`c6fc447`, `d7cad07`). Le rapport doit dire laquelle il décrit, et pour quelle partie.

**21. Comment avez-vous travaillé ?**
Développement par tâches, chacune sur sa branche de travail, avec tests et revue avant fusion. Le journal `DETAILS/IMPLEMENTATION_JOURNAL.txt` donne la chronologie réelle. Pour vous préparer, relisez-le et citez ses incidents (dépendance cachée, BM25 d'abord partagé entre propriétaires, doublon vérifié après l'OCR) et comment ils ont été corrigés.

**22. Qu'auriez-vous fait avec plus de temps ?**
Reprendre les 251 extractions avec les règles corrigées. Exécuter C2 à C6 sur le test. Brancher le juge et la vérification manuelle. Implémenter la sélection de la meilleure condition contre C1. Distinguer échec et abstention dans l'interface. Déployer un conteneur avec intégration continue.

## Questions pièges

**23. « Votre budget de 4 096 tokens est-il exact ? »**
C'est une **estimation** : 1 token pour 4 caractères (`approx_tokens`). Les vrais tokeniseurs des modèles NIM diffèrent. Le budget est donc approximatif, mais le même pour tous les modes.

**24. « Si deux passages ont le même score, l'ordre est-il aléatoire ? »**
Non. BM25, RRF et l'expansion départagent par identifiant : à entrées égales, le classement est le même. Le fil rouge en montre un cas (B4 et C1 à égalité exacte en RRF).

**25. « Pourquoi des passages de 1 200 caractères ? »**
Défaut raisonnable : quelques paragraphes, assez pour une idée complète, et 8 passages tiennent largement dans 4 096 tokens. Ce n'est pas un optimum mesuré. La taille est fixée dans le protocole, car la changer changerait tous les modes à la fois.
