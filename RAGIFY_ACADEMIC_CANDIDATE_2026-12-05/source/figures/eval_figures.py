"""Chapter 7 figures, in French and English: evidence path (illustration), evaluation plan, scoring flow, indexing cost.

    uv run --no-project --with matplotlib python eval_figures.py   (writes source/figures/{fr,en}/fig_*.png)

fig_evidence is an illustration reconstructed from the 2026-12-02 API run; fig_protocol and fig_scoring are diagrams of
EXPERIMENTS/PROTOCOL.md v1 and evaluation/report.py; fig_indexcost is the only data plot (real index log, one run).
"""
import json
import os
import statistics

from figures import SVG, INK, MUTED, render

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
WARN = "#9A3B2E"

T = {
    "fr": dict(
        ev_head="Illustration reconstruite à partir de l’essai du 2026-12-02 (1 document, 4 passages) : pas un résultat",
        ev_q=["Question", "« Qui consulter sur la base de données du projet d’optimisation des tournées ? »"],
        ev_entry=["Passage d’entrée", "top hybride, mentionne Neo4j"], ev_fusion="fusion RRF",
        ev_e1=["Entité : Neo4j", "TECHNOLOGY"], ev_e2=["Entité : Sara Benali", "PERSON"],
        ev_att=("relation attestée dans le compte rendu,", "avec son extrait justificatif stocké"),
        ev_reached=["Passage « équipe plateforme »", "atteint par le graphe (poids 0,5)"],
        ev_rerank=["Reclassement de l’union", "cross-encoder"], ev_sel=["Sélection", "emplacement réservé au graphe"],
        ev_ans=["Réponse avec citations", "[n] vérifié → passage stocké → document, page"],
        ev_foot="Ce schéma montre le chemin de preuve ; il ne montre pas que GraphRAG améliore les réponses.",
        pr_group="Paramètres prévus pour les conditions",
        pr_fixed=["Corpus MultiHop-RAG (609 articles)", "Découpage structurel 1 200 / 150", "Mêmes modèles (NIM), T = 0",
                  "C1 : invite propre, sans sources", "C2–C6 : invite grounded-v1", "C2–C6 : 8 sources, 40 candidats, 4 096 jetons"],
        pr_var="C2–C6 : seul le mode de recherche varie ; C1 a sa propre invite et sa limite de sortie",
        pr_modes=["C1 LLM seul", "C2 dense", "C3 lexical", "C4 hybride", "C5 + reclassement", "C6 GraphRAG"],
        pr_split=["Mêmes questions, même découpage dev / test / test-gen (graine 20261202)", "dev 200, test 2 356, test-gen 400"],
        pr_metrics="Métriques par question : Recall@k, nDCG@k, MRR ; justesse, citations, abstention ; latence, jetons",
        pr_cmp=["Comparaisons appariées préenregistrées", "C6–C5 (principale), C5–C4, C4–C2, C4–C3, meilleure recherche–C1",
                "code actuel : C6–C1 ; bootstrap 10 000, permutation, Holm-Bonferroni"],
        pr_foot="Diagramme du protocole (EXPERIMENTS/PROTOCOL.md v1) : aucune de ces comparaisons n’a encore été exécutée.",
        sc_head="Classement d’un enregistrement de génération (evaluation/report.py, version corrigée c6fc447)",
        sc_rec=["Enregistrement (question × condition)"],
        sc_fail=["Échec technique ?", "champ failure, usage.error, ou texte d’échec connu"],
        sc_failbox=["ÉCHEC D’EXÉCUTION", "taux publié à part (technical_failure) ;", "0 en justesse et en abstention,",
                    "reste au dénominateur"],
        yes="oui", no="non", sc_null=["Question sans réponse (null) ?"],
        sc_ok=["ABSTENTION", "CORRECTE"], sc_wrong=["RÉPONSE À TORT", "(pas d’abstention)"],
        sc_false=["ABSTENTION", "À TORT"], sc_written=["Réponse rédigée", "justesse : référence incluse ?"],
        sc_right=["JUSTE"], sc_bad=["FAUSSE"],
        sc_cit=["Citations, mesurées à part pour chaque réponse (sauf LLM seul) :",
                "précision et rappel contre les articles de preuve ; couverture = phrases citées / phrases"],
        sc_note=("Une réponse sans citation n’est pas une", "catégorie à part : elle apparaît comme",
                 "couverture 0 et rappel des citations 0."),
        ix_stages=("lecture", "plongements", "stockage", "graphe\n(extractions\nterminées)"),
        ix_x="secondes par article (échelle logarithmique)", ix_lab="  n = {n}, médiane {m} s",
        ix_title="Coût d’indexation par article, index d’évaluation MultiHop-RAG (données mesurées)",
        ix_foot=("Source : index_log.jsonl (démarré {start}, commit {commit}, {n} enregistrements). Lecture, plongements, "
                 "stockage : premier enregistrement non dupliqué de chaque article. Graphe : enregistrements terminés et "
                 "chronométrés. Une seule exécution, services hébergés sous charge variable : pas une comparaison de conditions."),
        dec=",",
    ),
    "en": dict(
        ev_head="Illustration reconstructed from the 2026-12-02 run (1 document, 4 passages): not a result",
        ev_q=["Question", "“Who should I ask about the database of the route-optimisation project?”"],
        ev_entry=["Entry passage", "hybrid top hit, mentions Neo4j"], ev_fusion="RRF fusion",
        ev_e1=["Entity: Neo4j", "TECHNOLOGY"], ev_e2=["Entity: Sara Benali", "PERSON"],
        ev_att=("relation attested in the run report,", "with its stored supporting excerpt"),
        ev_reached=["“Platform team” passage", "reached through the graph (weight 0.5)"],
        ev_rerank=["Reranking of the union", "cross-encoder"], ev_sel=["Selection", "reserved graph slot"],
        ev_ans=["Answer with citations", "[n] checked → stored passage → document, page"],
        ev_foot="This diagram shows the evidence path; it does not show that GraphRAG improves the answers.",
        pr_group="Settings planned for the conditions",
        pr_fixed=["MultiHop-RAG corpus (609 articles)", "Structure chunking 1,200 / 150", "Same models (NIM), T = 0",
                  "C1: own prompt, no sources", "C2–C6: grounded-v1 prompt", "C2–C6: 8 sources, 40 candidates, 4,096 tokens"],
        pr_var="C2–C6 differ only in retrieval; C1 has its own prompt and output limit (not an ablation)",
        pr_modes=["C1 LLM only", "C2 dense", "C3 lexical", "C4 hybrid", "C5 + reranking", "C6 GraphRAG"],
        pr_split=["Same questions, same dev / test / test-gen split (seed 20261202)", "dev 200, test 2,356, test-gen 400"],
        pr_metrics="Per-question metrics: Recall@k, nDCG@k, MRR; correctness, citations, abstention; latency, tokens",
        pr_cmp=["Preregistered paired comparisons", "C6–C5 (primary), C5–C4, C4–C2, C4–C3, best retrieval–C1",
                "current code: C6–C1; bootstrap 10,000, permutation, Holm-Bonferroni"],
        pr_foot="Diagram of the protocol (EXPERIMENTS/PROTOCOL.md v1): none of these comparisons has been run yet.",
        sc_head="How a generation record is scored (evaluation/report.py, corrected version c6fc447)",
        sc_rec=["Record (question × condition)"],
        sc_fail=["Technical failure?", "failure field, usage.error, or known failure text"],
        sc_failbox=["RUN FAILURE", "rate reported separately (technical_failure);", "0 for correctness and abstention,",
                    "stays in the denominator"],
        yes="yes", no="no", sc_null=["Unanswerable (null) question?"],
        sc_ok=["CORRECT", "ABSTENTION"], sc_wrong=["WRONGLY ANSWERED", "(no abstention)"],
        sc_false=["FALSE", "ABSTENTION"], sc_written=["Written answer", "correctness: reference included?"],
        sc_right=["CORRECT"], sc_bad=["WRONG"],
        sc_cit=["Citations, measured separately for each answer (except LLM only):",
                "precision and recall against evidence articles; coverage = cited sentences / sentences"],
        sc_note=("An answer without citations is not a", "category of its own: it shows up as",
                 "coverage 0 and citation recall 0."),
        ix_stages=("parsing", "embeddings", "storage", "graph\n(completed\nextractions)"),
        ix_x="seconds per article (log scale)", ix_lab="  n = {n}, median {m} s",
        ix_title="Indexing cost per article, MultiHop-RAG evaluation index (measured data)",
        ix_foot=("Source: index_log.jsonl (started {start}, commit {commit}, {n} records). Parsing, embeddings, storage: "
                 "first non-duplicate record of each article. Graph: completed, timed records. A single run, hosted "
                 "services under variable load: not a comparison of conditions."),
        dec=".",
    ),
}


def evidence_graph(t):
    s = SVG(1000, 640)
    s.text(500, 28, t["ev_head"], size=13, weight="600", col=WARN)
    s.box(250, 50, 500, 54, t["ev_q"], "client", size=13)
    s.box(40, 160, 270, 76, t["ev_entry"])
    s.box(370, 160, 260, 76, t["ev_e1"], "store")
    s.box(690, 160, 270, 76, t["ev_e2"], "store")
    s.arrow([(500, 104), (175, 160)], t["ev_fusion"], 300, 128)
    s.arrow([(310, 198), (370, 198)])
    s.text(340, 150, "MENTIONS", size=12)
    s.arrow([(630, 198), (690, 198)])
    s.text(660, 150, "EXPERT_IN", size=12, weight="600", col=INK)
    s.text(660, 254, t["ev_att"][0], size=11)
    s.text(660, 268, t["ev_att"][1], size=11)
    s.box(690, 310, 270, 76, t["ev_reached"])
    s.arrow([(825, 236), (825, 310)], "MENTIONS", 870, 280)
    s.box(370, 310, 260, 76, t["ev_rerank"])
    s.arrow([(690, 348), (630, 348)])
    s.arrow([(175, 236), (175, 348), (370, 348)])
    s.box(370, 420, 260, 76, t["ev_sel"])
    s.arrow([(500, 386), (500, 420)])
    s.box(250, 530, 500, 76, t["ev_ans"], "client")
    s.arrow([(500, 496), (500, 530)])
    s.text(500, 628, t["ev_foot"], size=12, col=MUTED)
    return s.svg()


def protocol(t):
    s = SVG(1000, 620)
    s.group(20, 20, 960, 150, t["pr_group"], "plain")
    for i, f in enumerate(t["pr_fixed"]):
        s.box(40 + (i % 3) * 310, 50 + (i // 3) * 55, 290, 44, [f], "plain", size=12, bold_first=False)
    s.text(500, 200, t["pr_var"], size=14, weight="600", col=INK)
    for i, m in enumerate(t["pr_modes"]):
        x = 30 + i * 160
        s.box(x, 220, 140, 50, [m], "store" if i == 5 else "backend", size=12)
        s.arrow([(x + 70, 270), (x + 70, 320)])
    s.box(30, 320, 940, 60, t["pr_split"], "client", size=13)
    s.arrow([(500, 380), (500, 410)])
    s.box(30, 410, 940, 56, [t["pr_metrics"]], "plain", size=13, bold_first=False)
    s.arrow([(500, 466), (500, 496)])
    s.box(30, 496, 940, 84, t["pr_cmp"], "backend", size=13)
    s.text(500, 606, t["pr_foot"], size=12, col=WARN)
    return s.svg()


def scoring(t):
    s = SVG(1000, 700)
    s.text(500, 26, t["sc_head"], size=13, weight="600", col=INK)
    s.box(360, 44, 280, 48, t["sc_rec"], "client", size=12)
    s.box(330, 120, 340, 62, t["sc_fail"], size=12)
    s.arrow([(500, 92), (500, 120)])
    s.box(700, 100, 290, 100, t["sc_failbox"], "nim", size=12)
    s.arrow([(670, 151), (700, 151)], t["yes"], 685, 143)
    s.box(330, 220, 340, 56, t["sc_null"], size=12)
    s.arrow([(500, 182), (500, 220)], t["no"], 520, 205, anchor="start")
    s.box(40, 320, 280, 56, ["INSUFFICIENT_EVIDENCE ?"], size=12)
    s.arrow([(330, 248), (180, 248), (180, 320)], t["yes"], 250, 240)
    s.box(20, 420, 150, 60, t["sc_ok"], "store", size=12)
    s.box(190, 420, 150, 60, t["sc_wrong"], "nim", size=12)
    s.arrow([(130, 376), (95, 420)], t["yes"], 95, 400)
    s.arrow([(230, 376), (265, 420)], t["no"], 270, 400)
    s.box(600, 320, 300, 56, ["INSUFFICIENT_EVIDENCE ?"], size=12)
    s.arrow([(670, 248), (750, 248), (750, 320)], t["no"], 712, 240)
    s.box(820, 420, 160, 60, t["sc_false"], "nim", size=12)
    s.arrow([(840, 376), (900, 420)], t["yes"], 885, 400)
    s.box(470, 420, 300, 60, t["sc_written"], size=12)
    s.arrow([(700, 376), (620, 420)], t["no"], 640, 400)
    s.box(400, 530, 170, 56, t["sc_right"], "store", size=12)
    s.box(590, 530, 170, 56, t["sc_bad"], "nim", size=12)
    s.arrow([(580, 480), (485, 530)])
    s.arrow([(660, 480), (675, 530)])
    s.box(250, 620, 680, 60, t["sc_cit"], "plain", size=12)
    for i, line in enumerate(t["sc_note"]):
        s.text(20, 560 + 15 * i, line, size=11, anchor="start")
    return s.svg()


def index_stages():
    """Selection rules, independently re-checked by Codex (task p18-course-check)."""
    d = os.path.join(ROOT, "EXPERIMENTS", "results", "index_mhrag")
    recs = [json.loads(line) for line in open(os.path.join(d, "index_log.jsonl"))]
    cfg = json.load(open(os.path.join(d, "index_config.json")))
    first = {}
    for r in recs:  # first indexing record per article: parse/embed/store timings
        if not r.get("duplicate") and r.get("chunks") and r["i"] not in first:
            first[r["i"]] = r
    graph = [r["timings_s"]["graph"] for r in recs if r.get("graph_status") == "done" and "graph" in r.get("timings_s", {})]
    data = [[r["timings_s"][k] for r in first.values()] for k in ("parse", "embed", "store")] + [graph]
    return data, cfg, len(recs)


def index_cost_plot(t, data, cfg, nrec, out_png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 4.4), dpi=200)
    ax.boxplot(data, orientation="horizontal", tick_labels=list(t["ix_stages"]), showfliers=True,
               flierprops={"markersize": 2})
    ax.set_xscale("log")
    ax.set_xlabel(t["ix_x"])
    for i, d in enumerate(data, 1):
        m = f"{statistics.median(d):.3f}" if statistics.median(d) < 1 else f"{statistics.median(d):.2f}"
        ax.text(ax.get_xlim()[1], i, t["ix_lab"].format(n=len(d), m=m.replace(".", t["dec"])), va="center", fontsize=8)
    fig.suptitle(t["ix_title"], fontsize=10, x=0.02, ha="left")
    fig.text(0.01, 0.01, t["ix_foot"].format(start=cfg["started"], commit=cfg["commit"][:7], n=nrec), fontsize=6.5, wrap=True)
    fig.tight_layout(rect=(0, 0.08, 0.80, 1))
    fig.savefig(out_png)
    plt.close(fig)


if __name__ == "__main__":
    data, cfg, nrec = index_stages()
    assert [len(d) for d in data] == [609, 609, 609, 358], [len(d) for d in data]  # values quoted in chapter 7
    assert round(statistics.median(data[3]), 2) == 112.03
    for lang, t in T.items():
        out = os.path.join(HERE, lang)
        for name, fn in (("fig_evidence", evidence_graph), ("fig_protocol", protocol), ("fig_scoring", scoring)):
            svg = fn(t)
            open(os.path.join(out, name + ".svg"), "w", encoding="utf-8").write(svg)
            render(svg, os.path.join(out, name + ".png"))
        index_cost_plot(t, data, cfg, nrec, os.path.join(out, "fig_indexcost.png"))
        print(lang, "ok", [(len(d), round(statistics.median(d), 3)) for d in data])
