"""Surgical edits applied to this candidate copy only. Each target must occur exactly once."""

from pathlib import Path

HERE = Path(__file__).resolve().parent

EN_SECTION = """## Offline development check of BM25

On 4 December 2026, after the campaign was paused, the lexical retriever used by C3 (BM25) was run alone on the development split, offline: no embedding, reranking, graph, generation or hosted-model call. The run uses the repository's loader, which checks both dataset checksums, the frozen split (seed 20261202), the structure chunker (1,200 characters, 150 overlap) and `BM25Index` with its default settings, over one in-memory index of the 609 articles (7,485 passages). Nothing was tuned and the test split was not scored. A second run gave identical figures.

Table: BM25-only retrieval on the development split (8 passages per question, article-level relevance, offline run of 4 December 2026) | tab-bm25-dev
| Measure | Value |
|---|---|
| Development questions | 200 |
| Null questions (no evidence), excluded and counted separately | 50 |
| Answerable questions scored | 150 |
| Evidence Recall@8 (mean over questions) | 75.11% |
| Questions with at least one evidence article among the 8 passages | 149 of 150 |
| Questions with all of their evidence articles among the 8 passages | 73 of 150 |

All 109 missed evidence articles were indexed and ranked lower (39 with a passage at ranks 9 to 16, 70 beyond). These figures are development data, which the protocol reserves for debugging; they are not a held-out estimate. No answer was generated, so they say nothing about correctness, citations or abstention, and they say nothing about the graph or the other retrieval modes. The gap between at least one and all evidence articles is the situation multi-hop retrieval is meant to address; whether C4 to C6 narrow it remains to be measured.

"""

FR_SECTION = """## Vérification hors ligne de BM25 sur le jeu de développement

Le 4 décembre 2026, après la pause de la campagne, la recherche lexicale utilisée par C3 (BM25) a été exécutée seule sur le jeu de développement, hors ligne : aucun plongement, reclassement, graphe, génération ni appel à un modèle hébergé. L’exécution utilise le chargeur du dépôt, qui vérifie les deux empreintes du jeu de données, le découpage figé (graine 20261202), le découpage structurel (1 200 caractères, chevauchement de 150) et `BM25Index` avec ses réglages par défaut, sur un index en mémoire des 609 articles (7 485 passages). Aucun réglage n’a été ajusté et le jeu de test n’a pas été évalué. Une deuxième exécution a donné des chiffres identiques.

Table: Recherche BM25 seule sur le jeu de développement (8 passages par question, pertinence au niveau de l’article, exécution hors ligne du 4 décembre 2026) | tab-bm25-dev
| Mesure | Valeur |
|---|---|
| Questions de développement | 200 |
| Questions sans réponse (aucune preuve), exclues et comptées à part | 50 |
| Questions avec réponse évaluées | 150 |
| Rappel des preuves @8 (moyenne par question) | 75,11 % |
| Questions avec au moins un article de preuve parmi les 8 passages | 149 sur 150 |
| Questions avec tous leurs articles de preuve parmi les 8 passages | 73 sur 150 |

Les 109 articles de preuve manqués étaient tous indexés et classés plus bas (39 avec un passage aux rangs 9 à 16, 70 au-delà). Ces chiffres portent sur le jeu de développement, que le protocole réserve à la mise au point ; ce n’est pas une estimation sur données réservées. Aucune réponse n’a été générée : ils ne disent rien de la justesse, des citations ni de l’abstention, ni du graphe ou des autres modes de recherche. L’écart entre au moins un article et tous les articles de preuve correspond au cas que la recherche multi-sauts doit traiter ; reste à mesurer si C4 à C6 le réduisent.

"""

EDITS = {
    "source/en/07_evaluation.md": [
        ("they are not evidence for the research questions.",
         "they are not evidence for the research questions. A single offline check of BM25 alone on the development "
         "split, with no generation, is reported in its own section; it is not a comparison."),
        ("explicit departures when interpreting comparisons with retrieval modes (Figure fig-protocol).",
         "explicit departures when interpreting comparisons with retrieval modes (Figure fig-protocol). C1 is "
         "therefore a reference point without sources, not an isolated retrieval ablation."),
        ("C1's no-source prompt and output limit differ in code; none of these comparisons has been run",
         "C2 to C6 differ only in retrieval mode; C1 has its own prompt and output limit and is not a retrieval-only "
         "ablation; none of these comparisons has been run"),
        ("## End-to-end runs\n", EN_SECTION + "## End-to-end runs\n"),
        ("No condition has been run on the test data yet, and no comparative result is available.",
         "No condition has been run on the test data yet, and no comparative result is available. The only "
         "measurement is an offline BM25-only check on the development split (evidence Recall@8 75.11%; at least one "
         "evidence article for 149 of 150 answerable questions, all of them for 73; 50 null questions excluded). It "
         "involves no generation, so it gives no correctness or abstention figure; in the scoring code, a technical "
         "failure is never counted as an abstention."),
    ],
    "source/fr/07_evaluation.md": [
        ("ils ne constituent pas une preuve pour les questions de recherche.",
         "ils ne constituent pas une preuve pour les questions de recherche. Une seule vérification hors ligne de "
         "BM25 seul sur le jeu de développement, sans génération, est présentée dans une section à part ; ce n’est "
         "pas une comparaison."),
        ("et cette exception du code est donc signalée ici.",
         "et cette exception du code est donc signalée ici. C1 commence en outre avec une limite de sortie de "
         "2 048 jetons, contre 1 024 pour C2 à C6 ; c’est un point de référence sans sources, et non une ablation "
         "isolée de la recherche."),
        ("## Essais de bout en bout\n", FR_SECTION + "## Essais de bout en bout\n"),
        ("Aucune condition n’a encore été exécutée sur les données de test, et aucun résultat comparatif n’est disponible.",
         "Aucune condition n’a encore été exécutée sur les données de test, et aucun résultat comparatif n’est "
         "disponible. La seule mesure est une vérification hors ligne de BM25 seul sur le jeu de développement "
         "(rappel des preuves @8 de 75,11 % ; au moins un article de preuve pour 149 des 150 questions avec réponse, "
         "tous pour 73 ; 50 questions sans réponse exclues). Elle ne comporte aucune génération et ne donne donc ni "
         "justesse ni abstention ; dans le code d’évaluation, un échec technique n’est jamais compté comme une "
         "abstention."),
    ],
    "source/en/00_front.md": [
        ("so the report does not conclude that the graph improves the results.",
         "so the report does not conclude that the graph improves the results. An offline check of BM25 alone on the "
         "development questions finds at least one evidence article for 149 of 150 answerable questions, but all of "
         "them for only 73."),
    ],
    "source/fr/00_front.md": [
        ("so the report does not conclude that the graph improves the results.",
         "so the report does not conclude that the graph improves the results. An offline check of BM25 alone on the "
         "development questions finds at least one evidence article for 149 of 150 answerable questions, but all of "
         "them for only 73."),
        ("rien ne permet, à ce stade, de conclure que le graphe améliore les résultats.",
         "rien ne permet, à ce stade, de conclure que le graphe améliore les résultats. Une vérification hors ligne "
         "de BM25 seul sur les questions de développement trouve au moins un article de preuve pour 149 des 150 "
         "questions avec réponse, mais tous pour 73 seulement."),
    ],
    "source/figures/eval_figures.py": [
        ('pr_var="Seul le mode de recherche varie ; C1 répond sans sources"',
         'pr_var="C2–C6 : seul le mode de recherche varie ; C1 a sa propre invite et sa limite de sortie"'),
        ('pr_var="Only the retrieval mode varies; C1 answers without sources"',
         'pr_var="C2–C6 differ only in retrieval; C1 has its own prompt and output limit (not an ablation)"'),
    ],
    "DEFENSE_DRAFT/Defense_Deck_EN.html": [
        ("<title>RAGIFY — MDSE Defense Rehearsal</title>",
         "<title>RAGIFY — Executive Master Data Engineering defense</title>"),
        ('<p class="eyebrow">MDSE final project</p>',
         '<p class="eyebrow">Executive Master Data Engineering, final project</p>'),
        ("C1 is a separate LLM-only reference point.",
         "C1 has its own prompt and output limit: a reference point, not a retrieval ablation."),
        ("<p>The current design source is on GitHub. The project does not claim production deployment.</p>",
         "<p>Offline BM25-only check, development split: evidence Recall@8 75.11%; at least one evidence article "
         "for 149 of 150 answerable questions, all of them for 73 (50 null questions excluded). No answers were "
         "generated; not a held-out or graph result.</p>"),
    ],
    "DEFENSE_DRAFT/Defense_Rehearsal_EN.md": [
        ("**Ahmed Khalil Daoudi · MDSE, academic year 2025–2026",
         "**Khalil Daoudi · Executive Master Data Engineering, academic year 2025–2026"),
        ("They do not measure whether traversal improves evidence recall for the dataset.”",
         "They do not measure whether traversal improves evidence recall for the dataset.” Then give the one "
         "measurement: “Offline, on the development split only, BM25 alone retrieves at least one evidence article "
         "for 149 of 150 answerable questions but all of them for only 73; evidence Recall@8 is 75.11%. No answer "
         "was generated, so this says nothing about correctness, abstention or the graph.” Keep a technical failure "
         "distinct from an abstention: the scoring code never counts a failure as an abstention."),
    ],
}

for rel, pairs in EDITS.items():
    path = HERE / rel
    text = path.read_text()
    for old, new in pairs:
        assert text.count(old) == 1, (rel, old[:60], text.count(old))
        text = text.replace(old, new)
    path.write_text(text)
    print("edited", rel, len(pairs))
