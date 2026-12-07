"""Proposed additional figures for the French report (review pass; not inserted in the thesis).

    uv run --no-project --with matplotlib python proposed_figures.py

A, B, C are diagrams (an explicitly labelled illustration and two protocol diagrams).
D is the only data plot: indexing cost per article from the real evaluation index log.
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "source", "figures"))
from figures import SVG, INK, MUTED, render  # noqa: E402


def evidence_graph():
    s = SVG(1000, 640)
    s.text(500, 28, "Illustration reconstruite à partir de l’essai du 2026-12-02 (1 document, 4 passages) — pas un résultat",
           size=13, weight="600", col="#9A3B2E")
    s.box(300, 50, 400, 54, ["Question", "« Qui consulter sur la base de données du projet d’optimisation des tournées ? »"],
          "client", size=13)
    s.box(40, 160, 270, 76, ["Passage d’entrée", "top hybride, mentionne Neo4j"])
    s.box(370, 160, 260, 76, ["Entité : Neo4j", "TECHNOLOGY"], "store")
    s.box(690, 160, 270, 76, ["Entité : Sara Benali", "PERSON"], "store")
    s.arrow([(500, 104), (175, 160)], "fusion RRF", 300, 128)
    s.arrow([(310, 198), (370, 198)], "MENTIONS", 340, 190)
    s.arrow([(630, 198), (690, 198)])
    s.text(660, 150, "EXPERT_IN", size=12, weight="600", col=INK)
    s.text(660, 254, "relation attestée dans le compte rendu,", size=11)
    s.text(660, 268, "avec son extrait justificatif stocké", size=11)
    s.box(690, 310, 270, 76, ["Passage « équipe plateforme »", "atteint par le graphe (poids 0,5)"])
    s.arrow([(825, 236), (825, 310)], "MENTIONS", 870, 280)
    s.box(370, 310, 260, 76, ["Reclassement de l’union", "cross-encoder"])
    s.arrow([(690, 348), (630, 348)])
    s.arrow([(175, 236), (175, 348), (370, 348)])
    s.box(370, 420, 260, 76, ["Sélection", "emplacement réservé au graphe"])
    s.arrow([(500, 386), (500, 420)])
    s.box(250, 530, 500, 76, ["Réponse avec citations", "[n] vérifié → passage stocké → document, page"], "client")
    s.arrow([(500, 496), (500, 530)])
    s.text(500, 628, "Ce schéma montre le chemin de preuve ; il ne montre pas que GraphRAG améliore les réponses.", size=12,
           col=MUTED)
    return s.svg()


def protocol():
    s = SVG(1000, 600)
    s.group(20, 20, 960, 150, "Paramètres prévus pour les conditions", "plain")
    fixed = ["Corpus MultiHop-RAG (609 articles)", "Découpage structurel 1 200 / 150", "Mêmes modèles (NIM)",
             "C1 : invite propre ; C2–C6 : grounded-v1 ; T = 0", "C2–C6 : 8 sources, 40 candidats", "C2–C6 : budget 4 096 jetons"]
    for i, f in enumerate(fixed):
        x = 40 + (i % 3) * 310
        y = 50 + (i // 3) * 55
        s.box(x, y, 290, 44, [f], "plain", size=12, bold_first=False)
    s.text(500, 200, "Mode de recherche variable ; C1 répond sans sources", size=14, weight="600", col=INK)
    modes = ["C1 LLM seul", "C2 dense", "C3 lexical", "C4 hybride", "C5 + reclassement", "C6 GraphRAG"]
    for i, m in enumerate(modes):
        x = 30 + i * 160
        s.box(x, 220, 140, 50, [m], "store" if i == 5 else "backend", size=12)
        s.arrow([(x + 70, 270), (x + 70, 320)])
    s.box(30, 320, 940, 60, ["Mêmes questions, même découpage dev / test / test-gen (graine 20261202)",
                             "dev 200 · test 2 356 · test-gen 400"], "client", size=13)
    s.arrow([(500, 380), (500, 410)])
    s.box(30, 410, 940, 56, ["Métriques par question : Recall@k, nDCG@k, MRR · justesse, citations, abstention · latence, jetons"],
          "plain", size=13, bold_first=False)
    s.arrow([(500, 466), (500, 496)])
    s.box(30, 496, 940, 70, ["Comparaisons appariées préenregistrées",
                             "C6–C5 (principale) · C5–C4 · C4–C2 · C4–C3 · meilleure recherche–C1 ; "
                             "code actuel : C6–C1 · bootstrap 10 000, permutation, Holm-Bonferroni"], "backend", size=13)
    s.text(500, 590, "Diagramme du protocole (EXPERIMENTS/PROTOCOL.md v1) — aucune de ces comparaisons n’a encore été exécutée.",
           size=12, col="#9A3B2E")
    return s.svg()


def scoring():
    s = SVG(1000, 700)
    s.text(500, 26, "Classement d’un enregistrement de génération (evaluation/report.py sur main, commit c6fc447)",
           size=13, weight="600", col=INK)
    s.box(380, 44, 240, 48, ["Enregistrement (question × condition)"], "client", size=12)
    s.box(330, 120, 340, 62, ["Échec technique ?", "champ failure, usage.error, ou texte d’échec connu"], size=12)
    s.arrow([(500, 92), (500, 120)])
    s.box(700, 110, 290, 82, ["ÉCHEC D’EXÉCUTION", "compté à part (technical_failure) ;", "vaut 0 en justesse et en abstention"], "nim", size=12)
    s.arrow([(670, 151), (700, 151)], "oui", 685, 143)
    s.box(330, 220, 340, 56, ["Question sans réponse (null) ?"], size=12)
    s.arrow([(500, 182), (500, 220)], "non", 520, 205, anchor="start")
    # null branch
    s.box(40, 320, 280, 56, ["INSUFFICIENT_EVIDENCE ?"], size=12)
    s.arrow([(330, 248), (180, 248), (180, 320)], "oui", 250, 240)
    s.box(20, 420, 150, 60, ["ABSTENTION", "CORRECTE"], "store", size=12)
    s.box(190, 420, 150, 60, ["RÉPONSE À TORT", "(pas d’abstention)"], "nim", size=12)
    s.arrow([(130, 376), (95, 420)], "oui", 95, 400)
    s.arrow([(230, 376), (265, 420)], "non", 270, 400)
    # answerable branch
    s.box(600, 320, 300, 56, ["INSUFFICIENT_EVIDENCE ?"], size=12)
    s.arrow([(670, 248), (750, 248), (750, 320)], "non", 712, 240)
    s.box(820, 420, 160, 60, ["ABSTENTION", "À TORT"], "nim", size=12)
    s.arrow([(840, 376), (900, 420)], "oui", 885, 400)
    s.box(470, 420, 300, 60, ["Réponse rédigée", "justesse : référence incluse ?"], size=12)
    s.arrow([(700, 376), (620, 420)], "non", 640, 400)
    s.box(400, 530, 170, 56, ["JUSTE"], "store", size=12)
    s.box(590, 530, 170, 56, ["FAUSSE"], "nim", size=12)
    s.arrow([(580, 480), (485, 530)])
    s.arrow([(660, 480), (675, 530)])
    s.box(250, 620, 620, 60, ["Citations, mesurées à part pour chaque réponse (sauf LLM seul) :",
                              "précision / rappel vs articles de preuve ; couverture = phrases citées / phrases"],
          "plain", size=12)
    s.text(20, 560, "Une réponse sans citation n’est pas une", size=11, anchor="start")
    s.text(20, 575, "catégorie à part : elle apparaît comme", size=11, anchor="start")
    s.text(20, 590, "couverture 0 et rappel des citations 0.", size=11, anchor="start")
    return s.svg()


def index_cost_plot(out_png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    log = os.path.join(ROOT, "EXPERIMENTS", "results", "index_mhrag", "index_log.jsonl")
    cfg = json.load(open(os.path.join(ROOT, "EXPERIMENTS", "results", "index_mhrag", "index_config.json")))
    recs = [json.loads(l) for l in open(log)]
    first = {}
    for r in recs:  # first indexing record per article: parse/embed/store timings
        if not r.get("duplicate") and r.get("chunks") and r["i"] not in first:
            first[r["i"]] = r
    graph_ok = [r["timings_s"]["graph"] for r in recs if r.get("graph_status") == "done" and "graph" in r.get("timings_s", {})]
    stages = {"lecture": [r["timings_s"]["parse"] for r in first.values()],
              "plongements": [r["timings_s"]["embed"] for r in first.values()],
              "stockage": [r["timings_s"]["store"] for r in first.values()],
              "graphe\n(tentatives réussies)": graph_ok}
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
    data = list(stages.values())
    ax.boxplot(data, orientation="horizontal", tick_labels=list(stages.keys()), showfliers=True, flierprops={"markersize": 2})
    ax.set_xscale("log")
    ax.set_xlabel("secondes par article (échelle log)")
    for i, d in enumerate(data, 1):
        ax.text(ax.get_xlim()[1], i, f"  n={len(d)} enreg., médiane {statistics.median(d):.2f} s", va="center", fontsize=8)
    ax.set_title("Coût d’indexation par article — index d’évaluation MultiHop-RAG", fontsize=10)
    fig.text(0.01, 0.01, f"Source : EXPERIMENTS/results/index_mhrag/index_log.jsonl (démarré {cfg['started']}, commit "
             f"{cfg['commit'][:7]}, {len(recs)} enregistrements). Une seule exécution, services hébergés sous charge "
             "variable : pas une comparaison de conditions.", fontsize=6.5, wrap=True)
    fig.tight_layout(rect=(0, 0.06, 0.82, 1))
    fig.savefig(out_png)
    return {k: (len(v), statistics.median(v)) for k, v in stages.items()}


if __name__ == "__main__":
    for name, fn in (("A_evidence_graph", evidence_graph), ("B_fair_protocol", protocol), ("C_scoring_flow", scoring)):
        svg = fn()
        open(os.path.join(HERE, name + ".svg"), "w").write(svg)
        render(svg, os.path.join(HERE, name + ".png"))
        print(name)
    print("D", index_cost_plot(os.path.join(HERE, "D_index_cost.png")))
