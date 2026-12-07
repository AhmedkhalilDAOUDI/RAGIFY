"""Draw the report figures as SVG, in French and English, then render them to PNG with headless Chrome.

Usage: python3 figures.py   (writes source/figures/{fr,en}/*.png)
"""
import html
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

INK = "#1F2A3C"
MUTED = "#5B6577"
FILL = {"client": "#EEF2F7", "backend": "#FFFFFF", "store": "#EAF3EE", "nim": "#FDF3E6", "plain": "#FFFFFF"}
EDGE = {"client": "#7A8BA6", "backend": INK, "store": "#4F8A68", "nim": "#C08A3E", "plain": INK}


def esc(s):
    return html.escape(s, quote=True)


class SVG:
    def __init__(self, w, h):
        self.w, self.h, self.parts = w, h, []

    def box(self, x, y, w, h, lines, kind="backend", bold_first=True, size=14, r=8, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{FILL[kind]}" '
                          f'stroke="{EDGE[kind]}" stroke-width="1.5"{d}/>')
        n = len(lines)
        lh = size * 1.3
        y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.35
        for i, t in enumerate(lines):
            weight = "600" if (i == 0 and bold_first) else "400"
            col = INK if i == 0 else MUTED
            fs = size if i == 0 else size - 2
            self.parts.append(f'<text x="{x + w / 2}" y="{y0 + i * lh}" text-anchor="middle" font-size="{fs}" '
                              f'font-weight="{weight}" fill="{col}">{esc(t)}</text>')

    def text(self, x, y, t, size=13, anchor="middle", weight="400", col=MUTED, italic=False):
        st = ' font-style="italic"' if italic else ""
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" '
                          f'fill="{col}"{st}>{esc(t)}</text>')

    def arrow(self, pts, label=None, lx=None, ly=None, dash=False, col=INK, anchor="middle"):
        d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
        da = ' stroke-dasharray="5 4"' if dash else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.4"{da} marker-end="url(#ah)"/>')
        if label:
            if lx is None:
                (x1, y1), (x2, y2) = pts[0], pts[-1]
                lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 6
            self.text(lx, ly, label, size=12, anchor=anchor)

    def group(self, x, y, w, h, title, kind):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{FILL[kind]}" '
                          f'stroke="{EDGE[kind]}" stroke-width="1.2" stroke-dasharray="6 4"/>')
        self.text(x + 14, y + 22, title, size=14, anchor="start", weight="600", col=EDGE[kind])

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">'
                f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>'
                f'<rect width="100%" height="100%" fill="#fff"/>' + "".join(self.parts) + "</svg>")


T = {
    "fr": dict(
        browser="Navigateur", pages=["Accueil, espace de travail,", "graphe, assistant"],
        backend="Backend Python (FastAPI)", api=["API REST + SSE", "session, limites de débit"],
        pipe=["Pipeline LangGraph", "six modes"], ingest=["Ingestion", "PDF, DOCX, MD, OCR"],
        ret=["Recherche", "BM25, RRF, reclassement"], graph=["Graphe", "extraction validée"],
        gen=["Génération", "contexte, invite, citations"], neo=["Neo4j", "documents, passages, vecteurs HNSW,",
                                                               "graphe, utilisateurs"],
        nim="Modèles hébergés NVIDIA NIM", nimm=["plongements · reclassement", "génération · extraction · OCR"],
        https="HTTPS (clé côté serveur)", bolt="Bolt", httpq="HTTP + jeton de session",
        # indexing
        i_steps=[("Validation", "type, 25 Mo, 500 pages"), ("Déduplication", "empreinte SHA-256"),
                 ("Lecture", "couche texte ou OCR"), ("Découpage", "structurel, page par page"),
                 ("Plongements", "lots de 32, 2 048 dim."), ("Stockage", "une transaction Neo4j"),
                 ("Graphe", "entités, relations, preuve")],
        i_file="Fichier importé", i_ocr="OCR si < 10 caractères", i_out="Passages, vecteurs, BM25, faits du graphe",
        i_hosted="appel hébergé",
        # query
        q_question="Question", q_router="Routage selon le mode", q_llm=["LLM seul", "sans recherche"],
        q_dense=["Dense", "index vectoriel, 40"], q_sparse=["Lexical", "BM25, 40"],
        q_fuse=["Fusion RRF", "k = 60"], q_rerank=["Reclassement", "cross-encoder, 40"],
        q_expand=["Expansion par le graphe", "≤ 10 passages, à un saut"], q_slots=["Sélection", "emplacements réservés"],
        q_ctx=["Contexte", "doublons, 4 096 jetons"], q_gen=["Génération", "grounded-v1, diffusion"],
        q_cit=["Citations", "vérification, couverture"], q_ans="Réponse citée",
        q_legend=["dense, lexical : sortie directe", "hybride : fusion", "hybride + reclassement : fusion → reclassement",
                  "GraphRAG : fusion → graphe → reclassement → sélection"],
        q_modes="Modes",
        # sequence
        s_actors=["Navigateur", "API", "Pipeline", "Neo4j", "NVIDIA NIM"],
        s_msgs=["POST /api/query/stream", "session, débit", "requête (propriétaire)", "plongement de la question",
                "vecteur", "recherche vectorielle + BM25", "candidats", "fusion RRF", "expansion par le graphe",
                "passages atteints", "reclassement", "scores", "génération (flux)", "fragments",
                "retrieved", "delta …", "final (réponse, citations, durées)"],
        # data model
        d_doc=["Document", "owner, sha256, titre,", "config. de découpage"],
        d_chunk=["Chunk", "texte, page, section,", "positions, vecteur 2 048"],
        d_ent=["Entity", "clé = propriétaire + nom,", "type, description"],
        d_meta=["IndexMeta", "modèle, dimension"], d_user=["User, Session", "jeton haché, expiration"],
        d_rel="RELATED {type, evidence, chunk_id}", d_idx="Index HNSW cosinus, filtre owner",
    ),
    "en": dict(
        browser="Browser", pages=["Home, workspace,", "graph, assistant"],
        backend="Python backend (FastAPI)", api=["REST API + SSE", "session, rate limits"],
        pipe=["LangGraph pipeline", "six modes"], ingest=["Ingestion", "PDF, DOCX, MD, OCR"],
        ret=["Retrieval", "BM25, RRF, reranking"], graph=["Graph", "validated extraction"],
        gen=["Generation", "context, prompt, citations"], neo=["Neo4j", "documents, chunks, HNSW vectors,",
                                                              "graph, users"],
        nim="NVIDIA NIM hosted models", nimm=["embedding · reranking", "generation · extraction · OCR"],
        https="HTTPS (server-side key)", bolt="Bolt", httpq="HTTP + session token",
        i_steps=[("Validation", "type, 25 MB, 500 pages"), ("Deduplication", "SHA-256 hash"),
                 ("Parsing", "text layer or OCR"), ("Chunking", "structure, page-local"),
                 ("Embedding", "batches of 32, 2,048-d"), ("Storage", "one Neo4j transaction"),
                 ("Graph", "entities, relations, evidence")],
        i_file="Uploaded file", i_ocr="OCR if < 10 characters", i_out="Chunks, vectors, BM25, graph facts",
        i_hosted="hosted call",
        q_question="Question", q_router="Route by mode", q_llm=["LLM only", "no retrieval"],
        q_dense=["Dense", "vector index, 40"], q_sparse=["Lexical", "BM25, 40"],
        q_fuse=["RRF fusion", "k = 60"], q_rerank=["Reranking", "cross-encoder, 40"],
        q_expand=["Graph expansion", "≤ 10 chunks, one hop"], q_slots=["Selection", "reserved slots"],
        q_ctx=["Context", "duplicates, 4,096 tokens"], q_gen=["Generation", "grounded-v1, streaming"],
        q_cit=["Citations", "validation, coverage"], q_ans="Cited answer",
        q_legend=["dense, sparse: direct output", "hybrid: fusion", "hybrid + rerank: fusion → reranking",
                  "GraphRAG: fusion → graph → reranking → selection"],
        q_modes="Modes",
        s_actors=["Browser", "API", "Pipeline", "Neo4j", "NVIDIA NIM"],
        s_msgs=["POST /api/query/stream", "session, rate", "query (owner)", "embed the question",
                "vector", "vector search + BM25", "candidates", "RRF fusion", "graph expansion",
                "reached chunks", "rerank", "scores", "generate (stream)", "fragments",
                "retrieved", "delta …", "final (answer, citations, timings)"],
        d_doc=["Document", "owner, sha256, title,", "chunking config"],
        d_chunk=["Chunk", "text, page, section,", "offsets, 2,048-d vector"],
        d_ent=["Entity", "key = owner + name,", "type, description"],
        d_meta=["IndexMeta", "model, dimensions"], d_user=["User, Session", "hashed token, expiry"],
        d_rel="RELATED {type, evidence, chunk_id}", d_idx="Cosine HNSW index, owner filter",
    ),
}


def archi(t):
    s = SVG(1000, 490)
    s.box(20, 230, 200, 90, [t["browser"]] + t["pages"], "client")
    s.group(290, 20, 400, 430, t["backend"], "plain")
    s.box(320, 60, 340, 64, t["api"])
    s.box(320, 160, 340, 64, t["pipe"])
    s.box(320, 260, 160, 64, t["ingest"])
    s.box(500, 260, 160, 64, t["ret"])
    s.box(320, 360, 160, 64, t["graph"])
    s.box(500, 360, 160, 64, t["gen"])
    s.box(740, 80, 240, 120, t["neo"], "store")
    s.box(740, 330, 240, 120, [t["nim"]] + t["nimm"], "nim", size=13)
    s.arrow([(220, 275), (255, 275), (255, 92), (320, 92)])
    s.text(150, 360, t["httpq"], size=12)
    s.arrow([(490, 124), (490, 160)])
    s.arrow([(400, 224), (400, 260)])
    s.arrow([(580, 224), (580, 260)])
    s.arrow([(400, 324), (400, 360)])
    s.arrow([(580, 324), (580, 360)])
    s.arrow([(660, 190), (700, 190), (700, 140), (740, 140)])
    s.text(712, 132, t["bolt"], size=12, anchor="start")
    s.arrow([(660, 392), (740, 392)])
    s.text(860, 475, t["https"], size=12)
    return s.svg()


def indexing(t):
    s = SVG(1000, 380)
    steps = t["i_steps"]
    w, gap, y = 122, 18, 120
    x0 = 20
    s.box(x0, 20, 200, 50, [t["i_file"]], "client")
    s.arrow([(x0 + 100, 70), (x0 + 61, y)])
    for i, (a, b) in enumerate(steps):
        x = x0 + i * (w + gap)
        kind = "store" if a in ("Stockage", "Storage") else "backend"
        s.box(x, y, w, 80, [a] + b.split(", ", 1), kind, size=13)
        if i:
            s.arrow([(x - gap, y + 40), (x, y + 40)])
    # hosted calls: parsing (OCR), embedding, graph
    for i in (2, 4, 6):
        x = x0 + i * (w + gap) + w / 2
        s.box(x - 56, 260, 112, 40, ["NIM"], "nim", size=13)
        s.arrow([(x, y + 80), (x, 260)], dash=True)
    s.text(x0 + 2 * (w + gap) + w / 2, 322, t["i_ocr"], size=12)
    s.text(x0 + 4 * (w + gap) + w / 2, 322, t["i_hosted"], size=12)
    s.text(x0 + 6 * (w + gap) + w / 2, 322, t["i_hosted"], size=12)
    s.text(500, 362, t["i_out"], size=13, weight="600", col=INK)
    return s.svg()


def query(t):
    s = SVG(1000, 760)
    cx = 400
    s.box(cx - 90, 20, 180, 44, [t["q_question"]], "client")
    s.box(cx - 120, 96, 240, 44, [t["q_router"]])
    s.arrow([(cx, 64), (cx, 96)])
    s.box(40, 190, 170, 60, t["q_llm"])
    s.box(270, 190, 170, 60, t["q_dense"])
    s.box(470, 190, 170, 60, t["q_sparse"])
    s.arrow([(cx - 60, 140), (125, 190)])
    s.arrow([(cx - 20, 140), (355, 190)])
    s.arrow([(cx + 20, 140), (555, 190)])
    s.box(370, 290, 170, 60, t["q_fuse"])
    s.arrow([(355, 250), (430, 290)])
    s.arrow([(555, 250), (480, 290)])
    s.box(640, 290, 200, 60, t["q_expand"], "store")
    s.arrow([(540, 320), (640, 320)], "GraphRAG", 590, 312)
    s.box(370, 390, 170, 60, t["q_rerank"])
    s.arrow([(455, 350), (455, 390)])
    s.arrow([(740, 350), (740, 420), (540, 420)])
    s.box(640, 480, 200, 60, t["q_slots"])
    s.arrow([(540, 440), (740, 440), (740, 480)], "GraphRAG", 790, 466)
    # generation chain
    s.box(cx - 100, 580, 200, 50, t["q_ctx"])
    s.box(cx - 100, 650, 200, 50, t["q_gen"])
    s.arrow([(455, 450), (455, 580)])
    s.arrow([(640, 510), (480, 510), (480, 580)])
    s.arrow([(125, 250), (125, 675), (cx - 100, 675)])
    s.arrow([(270, 230), (230, 230), (230, 600), (cx - 100, 600)], dash=True)
    s.arrow([(640, 220), (870, 220), (870, 600), (cx + 100, 600)], dash=True)
    s.arrow([(370, 335), (340, 335), (340, 580)], dash=True)
    s.arrow([(cx, 630), (cx, 650)])
    s.box(cx + 160, 650, 180, 50, t["q_cit"])
    s.arrow([(cx + 100, 675), (cx + 160, 675)])
    s.text(cx + 250, 730, t["q_ans"], size=13, weight="600", col=INK)
    s.arrow([(cx + 250, 700), (cx + 250, 714)])
    s.text(900, 40, t["q_modes"], size=13, anchor="end", weight="600", col=INK)
    for i, l in enumerate(t["q_legend"]):
        s.text(990, 62 + i * 18, l, size=12, anchor="end")
    s.text(990, 62 + 4 * 18, "- - -  " + ("vers la génération" if t is T["fr"] else "to generation"), size=12,
           anchor="end")
    return s.svg()


def sequence(t):
    actors = t["s_actors"]
    m = t["s_msgs"]
    s = SVG(1000, 760)
    xs = [90, 290, 490, 690, 890]
    kinds = ["client", "backend", "backend", "store", "nim"]
    for x, a, k in zip(xs, actors, kinds):
        s.box(x - 75, 20, 150, 40, [a], k, size=13)
        s.parts.append(f'<line x1="{x}" y1="60" x2="{x}" y2="740" stroke="#B8C0CC" stroke-dasharray="4 4"/>')
    B, A, P, N, M = xs
    rows = [
        (B, A, m[0]), (A, A, m[1]), (A, P, m[2]), (P, M, m[3]), (M, P, m[4]), (P, N, m[5]), (N, P, m[6]),
        (P, P, m[7]), (P, N, m[8]), (N, P, m[9]), (P, M, m[10]), (M, P, m[11]), (P, M, m[12]),
        (M, P, m[13]), (A, B, m[14]), (A, B, m[15]), (A, B, m[16]),
    ]
    y = 96
    for a, b, label in rows:
        if a == b:
            s.parts.append(f'<path d="M {a} {y} h 40 v 16 h -38" fill="none" stroke="{INK}" stroke-width="1.4" '
                           f'marker-end="url(#ah)"/>')
            s.text(a + 48, y + 12, label, size=12, anchor="start")
            y += 38
            continue
        back = b < a
        s.arrow([(a, y), (b + (6 if back else -6), y)], dash=back)
        s.text((a + b) / 2, y - 6, label, size=12)
        y += 38
    return s.svg()


def datamodel(t):
    s = SVG(1000, 460)
    s.box(40, 60, 220, 90, t["d_doc"], "store")
    s.box(390, 60, 220, 90, t["d_chunk"], "store")
    s.box(740, 60, 220, 90, t["d_ent"], "store")
    s.arrow([(260, 105), (390, 105)], "HAS_CHUNK", 325, 96)
    s.arrow([(610, 105), (740, 105)], "MENTIONS", 675, 96)
    s.parts.append(f'<path d="M 800 150 C 800 250, 900 250, 900 158" fill="none" stroke="{INK}" stroke-width="1.4" '
                   f'marker-end="url(#ah)"/>')
    s.text(850, 262, t["d_rel"], size=12)
    s.box(390, 220, 220, 50, [t["d_idx"]], "plain", size=12, dash=True)
    s.arrow([(500, 220), (500, 150)], dash=True)
    s.box(40, 330, 220, 70, t["d_meta"], "plain")
    s.box(390, 330, 220, 70, t["d_user"], "plain")
    return s.svg()


FIGS = {"archi": archi, "indexing": indexing, "query": query, "sequence": sequence, "datamodel": datamodel}


def render(svg, out_png):
    w = int(svg.split('width="')[1].split('"')[0])
    h = int(svg.split('height="')[1].split('"')[0])
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(f'<html><body style="margin:0">{svg}</body></html>')
        page = f.name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                    "--force-device-scale-factor=2", f"--screenshot={out_png}", f"file://{page}"],
                   check=True, capture_output=True)
    os.unlink(page)


if __name__ == "__main__":
    for lang, t in T.items():
        os.makedirs(os.path.join(HERE, lang), exist_ok=True)
        for name, fn in FIGS.items():
            svg = fn(t)
            with open(os.path.join(HERE, lang, name + ".svg"), "w") as f:
                f.write(svg)
            render(svg, os.path.join(HERE, lang, name + ".png"))
            print(lang, name)
