"""Fil rouge du cours : le petit corpus de trois documents passé dans les vraies fonctions de RAGIFY.

Lancer depuis la racine du dépôt (aucun appel réseau, aucun modèle, aucune base Neo4j) :

    labs/run.sh            # ou la commande uv écrite dans run.sh

Ce qui est RÉEL : lecture des fichiers (ingest), découpage (chunk_document), tokenisation, BM25, RRF,
sélection finale (_select), construction du contexte, invite, analyse des citations, détection de
l'abstention et score d'évaluation : ce sont les fonctions du code de RAGIFY (branche main).

Ce qui est JOUET (étiqueté comme tel dans la sortie) : les vecteurs denses (3 axes choisis à la main
au lieu des 2 048 dimensions du modèle hébergé), le graphe (entités écrites à la main au lieu de
l'extraction par le modèle, puis formule de graph_store.expand recalculée en Python au lieu de Cypher),
les scores du reclassement et les réponses du modèle (client simulé).
"""
import argparse
import json
import math
import os
import sys
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, "..", "..", "..", "RAG", "CODE"))
sys.path.insert(0, CODE)

from backend.nim.client import NimTokenBudgetError  # noqa: E402
from evaluation.report import generation_metrics, technical_failure  # noqa: E402
from generation.context import Candidate, approx_tokens, build_context  # noqa: E402
from generation.generate import answer  # noqa: E402
from generation.prompts import grounded_messages, source_block  # noqa: E402
from ingestion.pipeline import ingest  # noqa: E402
from pipeline.contracts import QuerySettings  # noqa: E402
from pipeline.service import RagPipeline, PipelineSettings  # noqa: E402
from preprocessing.strategies import chunk_document  # noqa: E402
from retrieval.bm25 import BM25Index  # noqa: E402
from retrieval.fusion import rrf  # noqa: E402
from retrieval.tokenize import tokenize  # noqa: E402

ARGS = argparse.ArgumentParser(description="Fil rouge du cours RAGIFY")
ARGS.add_argument("--top-k", type=int, default=4, help="nombre de sources (défaut 4)")
ARGS.add_argument("--budget", type=int, default=150, help="budget réduit de la section 7b (défaut 150)")
ARGS.add_argument("--out", default="fil_rouge_sortie.json", help="fichier de sortie, relatif à labs/")
ARGS = ARGS.parse_args()
QUESTION = "Qui consulter sur la base de données du projet Tournées ?"
OUT = {}


def show(title, value):
    OUT[title] = value
    print(f"\n== {title} ==")
    print(json.dumps(value, ensure_ascii=False, indent=2) if not isinstance(value, str) else value)


# 1. Documents -> pages -> passages -------------------------------------------------------------
docs, chunks = {}, []
for name in sorted(os.listdir(os.path.join(HERE, "corpus"))):
    data = open(os.path.join(HERE, "corpus", name), "rb").read()
    doc = ingest(data, name)  # validation, lecture Markdown, normalisation
    docs[doc.doc_id] = doc
    # Taille 300 caractères au lieu de 1 200 pour que chaque section devienne un passage visible.
    chunks += chunk_document(doc, "structure", 300, 50)

short = {}  # identifiant court lisible (A1, A2...) -> passage
letters = {d: "ABC"[i] for i, d in enumerate(sorted(docs, key=lambda d: docs[d].filename))}
count = {}
for c in chunks:
    count[c.doc_id] = count.get(c.doc_id, 0) + 1
    short[f"{letters[c.doc_id]}{count[c.doc_id]}"] = c
sid = {c.chunk_id: s for s, c in short.items()}
show("1. passages", {s: {"document": docs[c.doc_id].filename, "section": " > ".join(c.section_path),
                        "texte": c.text.strip(), "début": c.start, "fin": c.end} for s, c in short.items()})
show("1b. identifiant réel d'un passage", next(iter(short.values())).chunk_id)

# 2. Tokenisation et BM25 --------------------------------------------------------------------------
show("2. tokens de la question", tokenize(QUESTION))
show("2b. tokens avec mots vides retirés", tokenize(QUESTION, stopwords=True))
bm25 = BM25Index()  # k1 = 1.2, b = 0.75, sans liste de mots vides : les réglages de RAGIFY
for c in chunks:
    bm25.add_document(c.chunk_id, c.text)
sparse = bm25.search(QUESTION, top_k=40)
show("2c. classement BM25", [{"rang": i, "passage": sid[h.id], "score": round(h.score, 4),
                              "contributions": {t: round(v, 4) for t, v in h.term_contributions.items()}}
                             for i, h in enumerate(sparse, 1)])
show("2d. statistiques BM25", {"N": len(chunks), "longueur moyenne (tokens)": round(sum(len(tokenize(c.text)) for c in chunks) / len(chunks), 2),
                               "df(neo4j)": sum("neo4j" in tokenize(c.text) for c in chunks),
                               "df(base)": sum("base" in tokenize(c.text) for c in chunks)})

bm25_sw = BM25Index(stopwords=True)  # variante : mots vides retirés (RAGIFY ne le fait PAS par défaut)
for c in chunks:
    bm25_sw.add_document(c.chunk_id, c.text)
show("2e. variante BM25 avec mots vides retirés (pas le réglage de RAGIFY)",
     [{"rang": i, "passage": sid[h.id], "score": round(h.score, 4)} for i, h in enumerate(bm25_sw.search(QUESTION, 40), 1)])

# 3. Recherche dense (JOUET) -----------------------------------------------------------------------
# Axes choisis à la main : [logistique, données/stockage, personnes/équipe]. Le vrai modèle produit
# 2 048 dimensions sans signification lisible ; seule la mécanique (cosinus, classement) est la même.
TOY = {"A1": [0.0, 0.1, 0.9], "A2": [0.0, 0.3, 0.9], "A3": [0.1, 0.0, 0.8],
       "B1": [0.8, 0.2, 0.1], "B2": [0.9, 0.1, 0.0], "B3": [0.5, 0.8, 0.0], "B4": [0.7, 0.0, 0.0],
       "C1": [0.0, 0.5, 0.1], "C2": [0.0, 0.7, 0.1], "C3": [0.0, 0.8, 0.0]}
QV = [0.5, 0.8, 0.3]


def cos(u, v):
    return sum(a * b for a, b in zip(u, v)) / (math.sqrt(sum(a * a for a in u)) * math.sqrt(sum(b * b for b in v)))


assert set(TOY) == set(short), "les identifiants jouets doivent couvrir tous les passages"
dense = sorted(short, key=lambda s: (-cos(QV, TOY[s]), s))
show("3. classement dense (JOUET)", [{"rang": i, "passage": s, "cosinus": round(cos(QV, TOY[s]), 4)}
                                     for i, s in enumerate(dense, 1)])

# 4. Fusion RRF (réelle, sur les deux classements) -------------------------------------------------
dense_ids = [short[s].chunk_id for s in dense]
sparse_ids = [h.id for h in sparse]
fused = rrf([dense_ids, sparse_ids], k=60)
show("4. fusion RRF k=60", [{"rang": i, "passage": sid[h.id], "score": round(h.score, 6),
                             "rangs (dense, bm25)": h.ranks} for i, h in enumerate(fused, 1)])

# 5. Graphe (JOUET pour l'extraction, formule réelle recalculée) -----------------------------------
# Entités et relation imaginées comme le ferait l'extraction ; la relation porte son extrait justificatif.
MENTIONS = {"A1": ["Équipe plateforme"], "A2": ["Sara Benali", "Neo4j", "Karim Idrissi"], "A3": ["Équipe plateforme"],
            "B1": ["Projet Tournées"], "B2": ["Projet Tournées"], "B3": ["Projet Tournées", "Neo4j"],
            "B4": ["Projet Tournées"], "C1": [], "C2": [], "C3": []}
RELATED = [("Projet Tournées", "USES", "Neo4j", "stocke le réseau routier dans Neo4j"),
           ("Sara Benali", "EXPERT_IN", "Neo4j", "Sara Benali est experte Neo4j"),
           ("Sara Benali", "MEMBER_OF", "Équipe plateforme", "Sara Benali est experte Neo4j et administre")]
for s, _, t, excerpt in RELATED:  # même règle que la validation : l'extrait doit figurer dans un passage
    assert any(excerpt in short[p].text for p in short), excerpt
settings = PipelineSettings()
q = QuerySettings(mode="graphrag", top_k=ARGS.top_k)
seeds = [sid[h.id] for h in fused[: min(settings.graph_seeds, q.top_k)]]
qnorm = " " + " ".join("".join(ch if ch.isalnum() else " " for ch in QUESTION.casefold()).split()) + " "
names = sorted({e for es in MENTIONS.values() for e in es})
entry = {e for s in seeds for e in MENTIONS[s]} | {e for e in names if len(e) >= 3 and f" {e.casefold()} " in qnorm}
neigh = {}
for a, typ, b, _ in RELATED:
    for x, y in ((a, b), (b, a)):
        if x in entry and y not in entry:
            neigh.setdefault(y, f"{x} -{typ}- {y}")
df = {e: sum(e in m for m in MENTIONS.values()) for e in names}
score, why = {}, {}
for p, ents in MENTIONS.items():
    if p in seeds:
        continue
    for e in ents:
        if e in entry or e in neigh:
            w = (1.0 if e in entry else 0.5) / math.log(2 + df[e])
            score[p] = score.get(p, 0.0) + w
            why.setdefault(p, []).append(e if e in entry else neigh[e])
graph = sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))[: settings.graph_limit]
show("5. graphe : entrées et expansion (extraction JOUET, formule réelle)",
     {"passages d'entrée": seeds, "entités d'entrée": sorted(entry), "voisins à un saut": neigh,
      "df": df, "passages atteints": [{"passage": p, "score": round(v, 4), "pourquoi": why[p]} for p, v in graph]})

# 6. Reclassement (JOUET) puis sélection finale (réelle : RagPipeline._select) -----------------
depth = max(min(settings.rerank_depth, q.candidates), q.top_k)
pool = [sid[h.id] for h in fused][:depth]
pool += [p for p, _ in graph if p not in pool]
# Deux scénarios JOUETS de reclassement : (a) le reclasseur sous-note A2 (cas de l'essai du 2026-12-02 où le mode
# hybride a répondu à côté), (b) il le note bien. On regarde ce que les places réservées au graphe changent.
SCENARIOS = {
    "a_reclasseur_sous_note_A2": {"B3": 6.0, "C3": 3.1, "C2": 2.4, "B4": 1.0, "A2": 0.8, "B2": 0.2, "B1": -0.5,
                                  "C1": -1.0, "A1": -1.5, "A3": -2.0},
    "b_reclasseur_note_bien_A2": {"A2": 6.1, "B3": 5.2, "C3": 1.4, "C2": 0.9, "B2": -0.5, "B1": -1.0, "A3": -1.5,
                                  "B4": -2.0, "C1": -2.5, "A1": -3.0},
}
holder = SimpleNamespace(settings=settings)
graph_ids = [short[p].chunk_id for p, _ in graph]
for name, logits in SCENARIOS.items():
    reranked = sorted(pool, key=lambda p: -logits[p])
    row = {"ordre du reclassement (JOUET)": reranked}
    for mode, ids in (("graphrag", graph_ids), ("hybrid_rerank", [])):
        row[f"sélection {mode}"] = [sid[c] for c in RagPipeline._select(holder, [short[p].chunk_id for p in reranked], ids, q.top_k)]
    show(f"6. scénario {name}", row)
reranked = sorted(pool, key=lambda p: -SCENARIOS["a_reclasseur_sous_note_A2"][p])

# 7. Contexte, invite, réponse simulée, citations ---------------------------------------------------
top = RagPipeline._select(holder, [short[p].chunk_id for p in reranked], [short[p].chunk_id for p, _ in graph], q.top_k)
cands = [Candidate(c.chunk_id, c.doc_id, docs[c.doc_id].title, c.page, " > ".join(c.section_path), c.text, {})
         for c in (next(x for x in chunks if x.chunk_id == cid) for cid in top)]
ctx = build_context(cands, 4096)
show("7. contexte (budget 4 096)", {"sources": [(s.number, sid[s.candidate.chunk_id]) for s in ctx.sources],
                                    "écartés": [(sid[d.chunk_id], d.reason) for d in ctx.dropped],
                                    "jetons estimés": ctx.tokens})
costs = {sid[c.chunk_id]: approx_tokens(source_block(i, c)) for i, c in enumerate(cands, 1)}
small = build_context(cands, ARGS.budget)
show("7b. même contexte, budget réduit", {"coût de chaque bloc <source> (jetons estimés)": costs,
                                              "sources": [sid[s.candidate.chunk_id] for s in small.sources],
                                              "écartés": [(sid[d.chunk_id], d.reason) for d in small.dropped],
                                              "jetons utilisés": small.tokens})
dup = build_context(cands[:1] + cands[:1], 4096)
show("7c. doublon exact", [(sid[d.chunk_id], d.reason) for d in dup.dropped])
title = Candidate("titre-seul", cands[0].doc_id, "Projet Tournées", None, "Projet Tournées", "# Projet Tournées", {})
b3 = next(c for c in cands if sid[c.chunk_id] == "B3")
quirk = build_context([title, b3], 4096)
show("7c'. passage réduit à un titre placé avant B3", {"gardés": [s.candidate.chunk_id if s.candidate.chunk_id == "titre-seul" else sid[s.candidate.chunk_id] for s in quirk.sources],
                                                      "écartés": [(d.chunk_id if d.chunk_id == "titre-seul" else sid[d.chunk_id], d.reason) for d in quirk.dropped]})
msgs = grounded_messages(QUESTION, ctx.sources)
show("7d. message utilisateur envoyé au modèle", msgs[1]["content"])

nums = {sid[s.candidate.chunk_id]: s.number for s in ctx.sources}


class FakeClient:  # JOUET : remplace le modèle hébergé ; renvoie un texte fixé d'avance
    settings = SimpleNamespace(llm_model="modele-simule")

    def __init__(self, text=None, budget_error=False):
        self.text, self.budget_error = text, budget_error

    def chat(self, messages, model=None, max_tokens=1024, **_):
        if self.budget_error:
            raise NimTokenBudgetError("length", 200)
        return SimpleNamespace(text=self.text, usage={"total_tokens": 321}, reasoning_tokens=0)


gen = settings.generation
cases = {"abstention": "INSUFFICIENT_EVIDENCE Les sources ne nomment aucun responsable de la base."}
if {"A2", "B3"} <= set(nums):  # la réponse simulée cite les deux passages de la preuve, s'ils sont dans le contexte
    cases = {
        "réponse citée": f"Le projet Tournées stocke son réseau routier dans Neo4j [{nums['B3']}]. "
                         f"Sara Benali est experte Neo4j [{nums['A2']}]. Il faut donc consulter Sara Benali.",
        "citation invalide": f"Sara Benali est experte Neo4j [{nums['A2']}][9].",
        **cases}
else:
    show("7e. réponse citée impossible", f"A2 ou B3 absent du contexte {sorted(nums)} : la preuve n'atteint pas le modèle")
results = {}
for label, text in cases.items():
    r = answer(QUESTION, cands, FakeClient(text), gen)
    results[label] = r
    show(f"7e. {label}", {"texte": r.text, "abstention": r.insufficient_evidence, "échec": r.failure,
                          "passages cités": [sid[c] for c in r.citations.chunk_ids],
                          "numéros invalides": r.citations.invalid_numbers,
                          "couverture": round(r.citations.coverage, 3)})
r = answer(QUESTION, cands, FakeClient(budget_error=True), gen)
results["échec technique"] = r
show("7f. échec technique (budget dépassé deux fois)", {"texte": r.text, "abstention": r.insufficient_evidence,
                                                        "échec": r.failure, "usage": r.usage})

# 8. Score d'évaluation (evaluation/report.py, réel) ------------------------------------------------
def record(r):
    return {"mode": "graphrag", "answer": r.text, "insufficient": r.insufficient_evidence and not r.failure,
            "failure": r.failure, "usage": r.usage, "coverage": r.citations.coverage,
            "cited_docs": sorted({next(x.doc_id for x in chunks if x.chunk_id == c) for c in r.citations.chunk_ids})}


gold = SimpleNamespace(type="inference_query", answer="Sara Benali",
                       evidence_urls=[d for d in docs if docs[d].filename != "guide_securite.md"])
null = SimpleNamespace(type="null_query", answer="", evidence_urls=[])
table = {}
for label, r in results.items():
    rec = record(r)
    for qname, qq in (("question avec réponse", gold), ("question sans réponse", null)):
        m = generation_metrics(rec, qq, {})
        table[f"{label} / {qname}"] = {k: m[k] for k in ("accuracy", "abstained", "correct_abstention", "false_abstention",
                                                         "citation_precision", "citation_recall", "citation_coverage",
                                                         "technical_failure")}
show("8. score de chaque cas (evaluation.report.generation_metrics)", table)
show("8b. technical_failure sur un ancien enregistrement sans champ failure",
     technical_failure({"answer": "INSUFFICIENT_EVIDENCE The model's answer exceeded the token budget."}))

# 9. Solutions des exercices, recalculées à la main (bibliothèque standard) et comparées au code réel -----
toks = {p: tokenize(c.text) for p, c in short.items()}
n, avgdl = len(toks), sum(map(len, toks.values())) / len(toks)
df_t = sum("tournees" in t for t in toks.values())
idf_t = math.log1p((n - df_t + 0.5) / (df_t + 0.5))
f, L = toks["B1"].count("tournees"), len(toks["B1"])
hand_bm25 = idf_t * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * L / avgdl))
real_bm25 = next(h for h in sparse if sid[h.id] == "B1").term_contributions["tournees"]
assert abs(hand_bm25 - real_bm25) < 1e-12
rb = next(h for h in fused if sid[h.id] == "B3")
hand_rrf = 1 / (60 + rb.ranks[0]) + 1 / (60 + rb.ranks[1])
assert abs(hand_rrf - rb.score) < 1e-12
hand_graph = 1 / math.log(2 + 2) + 0.5 / math.log(2 + 1)
assert abs(hand_graph - dict(graph)["A2"]) < 1e-12
show("9. solutions vérifiées", {
    "ex. BM25 'tournees' dans B1": {"n": n, "avgdl": avgdl, "df": df_t, "idf": round(idf_t, 4), "tf": f, "longueur": L,
                                     "contribution": round(hand_bm25, 4)},
    "ex. RRF de B3": {"rangs": rb.ranks, "score": round(hand_rrf, 6)},
    "ex. cosinus B3 (JOUET)": round(cos(QV, TOY["B3"]), 4),
    "ex. score graphe de A2": {"formule": "1/ln(2+2) + 0.5/ln(2+1)", "score": round(hand_graph, 4)},
    "ex. couverture de la réponse citée": "2 phrases citées sur 3 = 0.667",
})

OUT["paramètres"] = {"top_k": ARGS.top_k, "budget réduit": ARGS.budget}
json.dump(OUT, open(os.path.join(HERE, ARGS.out), "w"), ensure_ascii=False, indent=2)
print(f"\nÉcrit : labs/{ARGS.out}")
