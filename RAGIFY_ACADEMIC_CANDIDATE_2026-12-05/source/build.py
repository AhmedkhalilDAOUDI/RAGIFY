"""Build the RAGIFY report (DOCX and PDF) from the Markdown sources.

    uv run --no-project --with python-docx --with pypdf python build.py fr|en

Sources: source/<lang>/NN_*.md, figures in source/figures/<lang>/, references in RESEARCH PAPERS/REFERENCES.bib.
DOCX: the EHTP cover template, filled, followed by the body (Word refreshes the tables of contents on open).
PDF: the cover exported by Pages, followed by the body printed by headless Chrome (two passes for page numbers).
"""
import glob
import html
import os
import re
import subprocess
import sys
import tempfile
import time

import docx
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from pypdf import PdfReader, PdfWriter

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.dirname(OUT)
COVER = os.path.join(ROOT, "Page_de_garde_Rapport_PP_MSDE-ed7.docx")
BIB = os.path.join(ROOT, "RESEARCH PAPERS", "REFERENCES.bib")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

AUTHOR = "Khalil DAOUDI"
SUPERVISOR = "Dr. Abdelali El Bouchti"
TITLES = {
    "fr": "RAGIFY : une plateforme RAG hybride avec graphe de connaissances pour interroger ses documents "
          "avec des réponses citées",
    "en": "RAGIFY: a hybrid RAG platform with a knowledge graph for querying one's documents with cited answers",
}
L = {
    "fr": dict(chapter="Chapitre {n} : {t}", figure="Figure", table="Tableau", toc="Table des matières",
               lof="Liste des figures", lot="Liste des tableaux", refs="Références bibliographiques",
               remerciements="Remerciements", resume="Résumé", motscles="Mots-clés", abstract="Abstract",
               keywords="Keywords", abreviations="Liste des abréviations", sep=" : ", annex_prefix="Annexe",
               abbr_head=("Abréviation", "Signification"), et_al="et al.", in_="dans", page="Page"),
    "en": dict(chapter="Chapter {n}: {t}", figure="Figure", table="Table", toc="Contents",
               lof="List of figures", lot="List of tables", refs="References",
               remerciements="Acknowledgements", resume="Résumé", motscles="Mots-clés", abstract="Abstract",
               keywords="Keywords", abreviations="List of abbreviations", sep=": ", annex_prefix="Appendix",
               abbr_head=("Abbreviation", "Meaning"), et_al="et al.", in_="in", page="Page"),
}
FRONT_ORDER = {"fr": ["remerciements", "resume", "motscles", "abstract", "keywords", "abreviations"],
               "en": ["remerciements", "abstract", "keywords", "resume", "motscles", "abreviations"]}
EXTRA_BIB = {
    "tang2024multihoprag": dict(
        type="inproceedings", title="MultiHop-RAG: Benchmarking Retrieval-Augmented Generation for Multi-Hop Queries",
        author="Yixuan Tang and Yi Yang", year="2024", booktitle="Conference on Language Modeling (COLM)",
        eprint="2401.15391", archiveprefix="arXiv", url="https://arxiv.org/abs/2401.15391"),
}

# ----------------------------------------------------------------------------------------------- parsing


def parse_bib(path):
    text = open(path, encoding="utf-8").read()
    entries = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.S):
        fields = {"type": m.group(1).lower()}
        for f in re.finditer(r"(\w+)\s*=\s*\{(.*?)\},?\s*$", m.group(3), re.M):
            fields[f.group(1).lower()] = f.group(2)
        entries[m.group(2).strip()] = fields
    entries.update(EXTRA_BIB)
    return entries


def parse_blocks(text):
    """Markdown subset -> list of blocks."""
    lines = text.split("\n")
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith(":::"):
            kind = ln[3:].strip()
            j = i + 1
            body = []
            while not lines[j].startswith(":::"):
                body.append(lines[j])
                j += 1
            blocks.append(("front", kind, "\n".join(body).strip()))
            i = j + 1
            continue
        m = re.match(r"(#{1,3}) (.*)", ln)
        if m:
            blocks.append(("h", len(m.group(1)), m.group(2).strip()))
            i += 1
            continue
        if ln.startswith("Figure: "):
            f, cap, fid = [x.strip() for x in ln[8:].split("|")]
            blocks.append(("figure", f, cap, fid))
            i += 1
            continue
        if ln.startswith("Equation: "):
            eq, eid = [x.strip() for x in ln[10:].rsplit("|", 1)]
            blocks.append(("eq", eq, eid))
            i += 1
            continue
        if ln.startswith("Table: "):
            cap, tid = [x.strip() for x in ln[7:].rsplit("|", 1)]
            rows = []
            i += 1
            while i < len(lines) and lines[i].startswith("|"):
                cells = split_row(lines[i])
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", cap, tid, rows))
            continue
        if re.match(r"- ", ln):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip())
                i += 1
            blocks.append(("ul", items))
            continue
        if re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(re.sub(r"^\d+\. ", "", lines[i]).strip())
                i += 1
            blocks.append(("ol", items))
            continue
        para = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"(#|- |\d+\. |Figure: |Table: |Equation: |:::|\|)",
                                                                   lines[i]):
            para.append(lines[i].strip())
            i += 1
        blocks.append(("p", " ".join(para)))
    return blocks


def split_row(line):
    # split on | not inside backticks
    cells, cur, tick = [], "", False
    for ch in line.strip().strip("|"):
        if ch == "`":
            tick = not tick
        if ch == "|" and not tick:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


class Doc:
    """The whole report as numbered blocks, shared by the DOCX and HTML writers."""

    def __init__(self, lang):
        self.lang, self.l = lang, L[lang]
        files = sorted(glob.glob(os.path.join(SRC, lang, "*.md")))
        self.front = {}
        self.body = []  # (blocks of each file with chapter info)
        self.ids = {}
        self.cites = []
        bib = parse_bib(BIB)
        chap = 0
        for f in files:
            blocks = parse_blocks(open(f, encoding="utf-8").read())
            if os.path.basename(f).startswith("00"):
                for b in blocks:
                    if b[0] == "front":
                        self.front[b[1]] = b[2]
                continue
            annex = os.path.basename(f).startswith("10")
            if not annex:
                chap += 1
            self.body.append((annex, chap, blocks))
        self.number()
        missing = [c for c in self.cites if c not in bib]
        if missing:
            sys.exit(f"unknown citation keys: {missing}")
        self.bib = [(k, bib[k]) for k in self.cites]

    def number(self):
        """Assign numbers to headings, figures, tables and equations; collect citations in order."""
        self.items = []  # flat list of (kind, payload...) ready to write
        cite_re = re.compile(r"\[@([^\]]+)\]")
        all_text = []
        for annex, chap, blocks in self.body:
            label = str(chap)
            h2 = h3 = 0
            cnt = {"figure": 0, "table": 0, "eq": 0}
            for b in blocks:
                if b[0] == "h":
                    lvl, t = b[1], b[2]
                    if lvl == 1:
                        num = None if annex else label
                        self.items.append(("h1", num, t))
                    elif lvl == 2:
                        if annex:
                            m = re.match(r"(Annexe|Appendix) ([A-Z])", t)
                            label = m.group(2) if m else label
                            cnt = {"figure": 0, "table": 0, "eq": 0}
                            self.items.append(("h2", None, t))
                        else:
                            h2 += 1
                            h3 = 0
                            self.items.append(("h2", f"{label}.{h2}", t))
                    else:
                        h3 += 1
                        self.items.append(("h3", f"{label}.{h2}.{h3}", t))
                    continue
                if b[0] in ("figure", "table", "eq"):
                    cnt[b[0]] += 1
                    n = f"{label}.{cnt[b[0]]}"
                    bid = b[3] if b[0] == "figure" else b[2]
                    self.ids[bid] = n
                    self.items.append(b + (n,))
                    if b[0] == "table":
                        all_text.append(b[1])
                        all_text.extend(c for r in b[3] for c in r)
                    else:
                        all_text.append(b[2] if b[0] == "figure" else b[1])
                    continue
                self.items.append(b)
                if b[0] == "p":
                    all_text.append(b[1])
                elif b[0] in ("ul", "ol"):
                    all_text.extend(b[1])
        for t in all_text:
            for m in cite_re.finditer(t):
                for k in m.group(1).split(";"):
                    k = k.strip().lstrip("@")
                    if k not in self.cites:
                        self.cites.append(k)

    def resolve(self, text):
        """Replace citation keys and cross-reference ids."""
        def cite(m):
            nums = sorted(self.cites.index(k.strip().lstrip("@")) + 1 for k in m.group(1).split(";"))
            return "[" + ", ".join(map(str, nums)) + "]"
        text = re.sub(r"\[@([^\]]+)\]", cite, text)

        def ref(m):
            return self.ids.get(m.group(0), m.group(0))
        return re.sub(r"\b(?:fig|tab|eq)-[a-z0-9-]+", ref, text)

    def bib_entry(self, e):
        names = [a.strip() for a in e.get("author", "").split(" and ") if a.strip()]
        def short(n):
            parts = n.split()
            return " ".join(p[0] + "." for p in parts[:-1]) + " " + parts[-1] if len(parts) > 1 else n
        if len(names) > 3:
            auth = short(names[0]) + ", " + self.l["et_al"]
        else:
            auth = ", ".join(short(n) for n in names)
        venue = e.get("booktitle") or e.get("journal") or ""
        s = f"{auth}, « {e['title']} »" if self.lang == "fr" else f"{auth}, “{e['title']}”"
        if venue and "arxiv" not in venue.lower():
            s += f", {self.l['in_']} {venue}" if e["type"] == "inproceedings" else f", {venue}"
        s += f", {e.get('year', '')}."
        if e.get("eprint"):
            s += f" arXiv:{e['eprint']}."
        elif e.get("doi"):
            s += f" doi:{e['doi']}."
        return s


INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")


def inline_parts(text):
    """-> list of (text, style) with style in {'', 'b', 'i', 'code'}."""
    out = []
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            out.append((part[2:-2], "b"))
        elif part.startswith("`"):
            out.append((part[1:-1], "code"))
        elif part.startswith("*") and len(part) > 2:
            out.append((part[1:-1], "i"))
        else:
            out.append((part, ""))
    return out


def eq_parts(text):
    """Equation text -> (text, is_subscript) pieces: x_{abc} and x_abc become subscripts."""
    out, pos = [], 0
    for m in re.finditer(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", text):
        out.append((text[pos:m.start()], False))
        out.append((m.group(1) if m.group(1) is not None else m.group(2), True))
        pos = m.end()
    out.append((text[pos:], False))
    return [p for p in out if p[0]]

# ----------------------------------------------------------------------------------------------- DOCX


FONT = "Times New Roman"
BLUE = RGBColor(0x1F, 0x2A, 0x44)


def set_cell_text(par, text):
    runs = par.runs
    if not runs:
        par.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


def field(par, instr, placeholder=""):
    r = par.add_run()
    b = OxmlElement("w:fldChar")
    b.set(qn("w:fldCharType"), "begin")
    r._r.append(b)
    r2 = par.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2._r.append(it)
    r3 = par.add_run()
    s = OxmlElement("w:fldChar")
    s.set(qn("w:fldCharType"), "separate")
    r3._r.append(s)
    par.add_run(placeholder)
    r4 = par.add_run()
    e = OxmlElement("w:fldChar")
    e.set(qn("w:fldCharType"), "end")
    r4._r.append(e)


def borders(table):
    tbl = table._tbl
    pr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "8A94A6")
        b.append(el)
    pr.append(b)


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), color)
    tcPr.append(sh)


def page_numbers(section, fmt, start=1):
    sectPr = section._sectPr
    pg = sectPr.find(qn("w:pgNumType"))  # add_section copies the previous sectPr, including its pgNumType
    if pg is None:
        pg = OxmlElement("w:pgNumType")
        cols = sectPr.find(qn("w:cols"))
        if cols is not None:
            cols.addprevious(pg)
        else:
            sectPr.append(pg)
    pg.set(qn("w:fmt"), fmt)
    pg.set(qn("w:start"), str(start))
    section.footer.is_linked_to_previous = False
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.text = ""
    field(fp, "PAGE", "1")
    for r in fp.runs:
        r.font.size = Pt(10)
        r.font.name = FONT


def fill_cover(doc, lang, drop_blank=5):
    """Fill the cover placeholders; drop a few empty spacer paragraphs so the cover stays on one page."""
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for p in list(c.paragraphs):
                    tx = p.text
                    if tx == "[Titre du projet professionnel]":
                        set_cell_text(p, TITLES[lang])
                    elif tx == "[Prénom NOM]":
                        set_cell_text(p, AUTHOR)
                    elif tx == "[Prénom NOM — si binôme]":
                        p._p.getparent().remove(p._p)
                    elif tx == "[Pr. Prénom NOM]":
                        set_cell_text(p, SUPERVISOR)
    # Institutional cover: Khalil requested omitting these unconfirmed fields.
    omitted = {"Organisme d'accueil (s'il y en a)", "[Nom de l'organisme]",
               "[Ville]", "Encadrant professionnel (s'il y en a)",
               "[M./Mme Prénom NOM — fonction]", "Soutenu le [jj/mm/aaaa]"}
    for p in doc.element.body.xpath(".//w:p"):
        if p.xpath("ancestor::w:txbxContent"):
            continue
        tx = " ".join("".join(n.text or "" for n in p.xpath(".//w:t")).replace("’", "'").split())
        if tx not in omitted:
            continue
        parent = p.getparent()
        parent.remove(p)
        if parent.tag.endswith("}tc") and not parent.xpath("./w:p"):
            parent.append(OxmlElement("w:p"))
    paras = doc.paragraphs
    blanks = [p for p in paras[8:16] if not p.text.strip() and not p._p.xpath(".//w:drawing|.//w:pict|.//w:sectPr")]
    for p in blanks[:drop_blank]:
        p._p.getparent().remove(p._p)


def build_docx(d, path):
    lang, l = d.lang, d.l
    doc = docx.Document(COVER)
    fill_cover(doc, lang)

    # --- styles
    st = doc.styles
    body = st.add_style("Corps", 1)
    body.base_style = st["Normal"]
    body.font.name, body.font.size = FONT, Pt(12)
    body.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    body.paragraph_format.space_after = Pt(6)
    body.paragraph_format.line_spacing = 1.15
    for name, size, before in (("Heading 1", 18, 0), ("Heading 2", 14, 14), ("Heading 3", 12, 10)):
        h = st[name]
        h.font.name, h.font.size, h.font.bold, h.font.color.rgb = FONT, Pt(size), True, BLUE
        rpr = h.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(10 if name == "Heading 1" else 6)
        h.paragraph_format.keep_with_next = True
    for name in ("Légende figure", "Légende tableau"):
        c = st.add_style(name, 1)
        c.base_style = body
        c.font.size, c.font.italic = Pt(10.5), True
        c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.paragraph_format.space_after = Pt(10)
    st["Légende tableau"].paragraph_format.keep_with_next = True
    unnum = st.add_style("Titre non numéroté", 1)
    unnum.base_style = st["Heading 1"]
    unnum.font.name, unnum.font.size, unnum.font.bold, unnum.font.color.rgb = FONT, Pt(18), True, BLUE
    unnum.paragraph_format.space_after = Pt(12)
    lst = st.add_style("Titre liste", 1)
    lst.base_style = body
    lst.font.name, lst.font.size, lst.font.bold, lst.font.color.rgb = FONT, Pt(18), True, BLUE
    lst.paragraph_format.space_after = Pt(12)
    lst.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    def para(text, style="Corps", resolve=True):
        p = doc.add_paragraph(style=style)
        add_inline(p, d.resolve(text) if resolve else text)
        return p

    def add_inline(p, text, size=None):
        for t, s in inline_parts(text):
            r = p.add_run(t)
            if s == "b":
                r.bold = True
            elif s == "i":
                r.italic = True
            elif s == "code":
                r.font.name = "Courier New"
                r.font.size = Pt(10.5)
            if size:
                r.font.size = Pt(size)

    def toc_heading(text):
        # front-matter title: shown in the TOC (outline level 1) without a number
        p = doc.add_paragraph(text, style="Titre non numéroté")
        return p

    def new_page():
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # --- front matter, new section, roman numbering
    front_sec = doc.add_section(WD_SECTION.NEW_PAGE)
    # end the cover section on its last paragraph instead of an extra empty one (which spills onto a 2nd page)
    brk = doc.paragraphs[-1]._p
    prev = brk.getprevious()
    prev.get_or_add_pPr().append(brk.pPr.sectPr)
    brk.getparent().remove(brk)
    page_numbers(front_sec, "lowerRoman")
    first = True
    for kind in FRONT_ORDER[lang]:
        content = d.front.get(kind)
        if content is None:
            continue
        if kind in ("motscles", "keywords"):
            p = doc.add_paragraph(style="Corps")
            r = p.add_run(l[kind] + l["sep"] if lang == "fr" else l[kind] + ": ")
            r.bold = True
            p.add_run(content)
            continue
        if not first:
            new_page()
        first = False
        toc_heading(l[kind])
        if kind == "abreviations":
            rows = [x.split("|", 1) for x in content.split("\n") if x.strip()]
            tb = doc.add_table(rows=len(rows) + 1, cols=2)
            borders(tb)
            tb.alignment = WD_TABLE_ALIGNMENT.CENTER
            for j, h in enumerate(l["abbr_head"]):
                tb.cell(0, j).text = h
                tb.cell(0, j).paragraphs[0].runs[0].bold = True
                shade(tb.cell(0, j), "E8ECF2")
            for i, (a, b) in enumerate(rows, 1):
                tb.cell(i, 0).text, tb.cell(i, 1).text = a.strip(), b.strip()
            for row in tb.rows:
                row.cells[0].width, row.cells[1].width = Cm(3.2), Cm(13.5)
                for c in row.cells:
                    for r in c.paragraphs[0].runs:
                        r.font.size, r.font.name = Pt(11), FONT
            continue
        for chunk in content.split("\n\n"):
            para(chunk.replace("\n", " "), resolve=False)

    for title, instr in ((l["toc"], 'TOC \\o "1-3" \\h \\z \\u'),
                         (l["lof"], 'TOC \\h \\z \\t "Légende figure,1"'),
                         (l["lot"], 'TOC \\h \\z \\t "Légende tableau,1"')):
        new_page()
        doc.add_paragraph(title, style="Titre liste")
        p = doc.add_paragraph(style="Corps")
        field(p, instr, "")

    # --- body, arabic numbering
    body_sec = doc.add_section(WD_SECTION.NEW_PAGE)
    page_numbers(body_sec, "decimal")
    first_chapter = True
    content_w = Cm(16)

    def write_item(it):
        nonlocal first_chapter
        k = it[0]
        if k == "h1":
            if not first_chapter:
                new_page()
            first_chapter = False
            text = l["chapter"].format(n=it[1], t=it[2]) if it[1] else it[2]
            if it[1]:
                doc.add_paragraph(text, style="Heading 1")
            else:
                toc_heading(text)
        elif k in ("h2", "h3"):
            text = f"{it[1]} {it[2]}" if it[1] else it[2]
            doc.add_paragraph(text, style="Heading 2" if k == "h2" else "Heading 3")
        elif k == "p":
            para(it[1])
        elif k in ("ul", "ol"):
            for n, item in enumerate(it[1], 1):
                p = doc.add_paragraph(style="Corps")
                p.paragraph_format.left_indent = Cm(0.9)
                p.paragraph_format.first_line_indent = Cm(-0.5)
                p.paragraph_format.space_after = Pt(3)
                p.add_run(("•" if k == "ul" else f"{n}.") + "\t")
                p.paragraph_format.tab_stops.add_tab_stop(Cm(0.9))
                add_inline(p, d.resolve(item))
        elif k == "figure":
            _, f, cap, fid, n = it
            p = doc.add_paragraph(style="Corps")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(os.path.join(SRC, "figures", lang, f), width=content_w)
            doc.add_paragraph(f"{l['figure']} {n}{l['sep']}{d.resolve(cap)}", style="Légende figure")
        elif k == "table":
            _, cap, tid, rows, n = it
            doc.add_paragraph(f"{l['table']} {n}{l['sep']}{d.resolve(cap)}", style="Légende tableau")
            tb = doc.add_table(rows=len(rows), cols=len(rows[0]))
            borders(tb)
            tb.alignment = WD_TABLE_ALIGNMENT.CENTER
            for i, row in enumerate(rows):
                for j, cell in enumerate(row):
                    c = tb.cell(i, j)
                    p = c.paragraphs[0]
                    add_inline(p, d.resolve(cell), size=10)
                    for r in p.runs:
                        if r.font.name is None:
                            r.font.name = FONT
                        if i == 0:
                            r.bold = True
                    if i == 0:
                        shade(c, "E8ECF2")
            trPr = tb.rows[0]._tr.get_or_add_trPr()
            th = OxmlElement("w:tblHeader")
            th.set(qn("w:val"), "true")
            trPr.append(th)
            doc.add_paragraph(style="Corps").paragraph_format.space_after = Pt(2)
        elif k == "eq":
            _, eq, eid, n = it
            p = doc.add_paragraph(style="Corps")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            ts = p.paragraph_format.tab_stops
            ts.add_tab_stop(Cm(8.5), WD_TAB_ALIGNMENT.CENTER)
            ts.add_tab_stop(Cm(17), WD_TAB_ALIGNMENT.RIGHT)
            p.add_run("\t")
            for t, sub in eq_parts(eq):
                r = p.add_run(t)
                r.font.name, r.font.size = "Cambria Math", Pt(11.5)
                r.font.subscript = sub
            p.add_run(f"\t({n})")

    items = d.items
    annex_start = next((i for i, it in enumerate(items) if it[0] == "h1" and it[1] is None), len(items))
    for it in items[:annex_start]:
        write_item(it)
    # bibliography before the appendices
    new_page()
    toc_heading(l["refs"])
    for n, (key, e) in enumerate(d.bib, 1):
        p = doc.add_paragraph(style="Corps")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(1.0))
        p.add_run(f"[{n}]\t")
        p.add_run(d.bib_entry(e)).font.size = Pt(11)
    for it in items[annex_start:]:
        write_item(it)

    # outline level for the unnumbered titles so they appear in the TOC
    ppr = st["Titre non numéroté"].element.get_or_add_pPr()
    ol = OxmlElement("w:outlineLvl")
    ol.set(qn("w:val"), "0")
    ppr.append(ol)
    # ask Word to refresh fields (tables of contents) on open
    settings = doc.settings.element
    uf = OxmlElement("w:updateFields")
    uf.set(qn("w:val"), "true")
    settings.append(uf)
    doc.core_properties.title = TITLES[lang]
    doc.core_properties.author = AUTHOR
    doc.save(path)

# ----------------------------------------------------------------------------------------------- HTML / PDF


CSS = """
@page { size: A4; margin: 2.2cm 2cm 2.2cm 2cm;
  @bottom-center { content: counter(page, FMT); font: 10pt 'Times New Roman', serif; color: #333; } }
html { font-family: 'Times New Roman', Times, serif; font-size: 12pt; line-height: 1.38; color: #111; }
body { margin: 0; }
section + section { break-before: page; }
h1 { font-size: 20pt; color: #1F2A44; margin: 0 0 18pt; line-height: 1.2; }
h2 { font-size: 14.5pt; color: #1F2A44; margin: 16pt 0 6pt; break-after: avoid; }
h3 { font-size: 12.5pt; color: #1F2A44; margin: 12pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; text-align: justify; hyphens: auto; }
ul, ol { margin: 0 0 7pt; padding-left: 1.4em; }
li { margin-bottom: 3pt; text-align: justify; }
code { font-family: 'Courier New', monospace; font-size: 10.5pt; hyphens: none; }
figure { margin: 10pt 0 12pt; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; max-height: 19cm; }
figcaption, .tcap { font-size: 10.5pt; font-style: italic; text-align: center; margin-top: 5pt; }
.tcap { margin: 10pt 0 4pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 10pt; line-height: 1.3; margin-bottom: 10pt; }
th, td { border: 0.6pt solid #8A94A6; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #E8ECF2; }
thead { display: table-header-group; }
.tcap + table tr:nth-child(-n+2) { break-after: avoid; }
tr { break-inside: avoid; }
.eq { display: flex; align-items: center; margin: 8pt 0 10pt; font-family: 'Cambria Math', 'STIX Two Math', serif;
  font-size: 12pt; }
.eq span.m { flex: 1; text-align: center; }
.toc { list-style: none; padding: 0; margin: 0; }
.toc li { display: flex; margin: 0 0 3pt; text-align: left; }
.toc li .t { flex: 0 1 auto; }
.toc li .dots { flex: 1; border-bottom: 1px dotted #777; margin: 0 4pt 4pt; min-width: 1em; }
.toc li .pg { min-width: 1.6em; text-align: right; }
.toc li.l1 { font-weight: bold; margin-top: 7pt; }
.toc li.l2 { padding-left: 1.4em; }
.toc li.l3 { padding-left: 2.8em; font-size: 11pt; }
.bib p { padding-left: 2.6em; text-indent: -2.6em; text-align: left; font-size: 11pt; }
.kw { margin-top: 10pt; }
.abbr td:first-child { width: 22%; font-weight: bold; }
"""


def h(text):
    return html.escape(text, quote=False)


def html_inline(text):
    out = []
    for t, s in inline_parts(text):
        t = h(t)
        out.append({"b": f"<strong>{t}</strong>", "i": f"<em>{t}</em>", "code": f"<code>{t}</code>"}.get(s, t))
    return "".join(out)


def page_doc(lang, title, body, fmt):
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{h(title)}</title>'
            f'<style>{CSS.replace("FMT", fmt)}</style></head><body>{body}</body></html>')


def build_html(d, pages=None):
    """-> (front_html, body_html, front_anchors, body_anchors). pages: anchor -> page label for the TOCs."""
    lang, l = d.lang, d.l
    pages = pages or {}
    toc, lof, lot = [], [], []
    n = [0]

    def anchor():
        n[0] += 1
        return f"a{n[0]}"

    front, front_anchors = [], []
    for kind in FRONT_ORDER[lang]:
        content = d.front.get(kind)
        if content is None:
            continue
        if kind in ("motscles", "keywords"):
            front.insert(len(front) - 1, f'<p class="kw"><strong>{h(l[kind])}{h(l["sep"])}</strong>{h(content)}</p>')
            continue
        a = anchor()
        toc.append((1, l[kind], a))
        front_anchors.append(a)
        sec = [f'<section><h1 id="{a}">{h(l[kind])}</h1>']
        if kind == "abreviations":
            sec.append(f'<table class="abbr"><tr><th>{h(l["abbr_head"][0])}</th><th>{h(l["abbr_head"][1])}</th></tr>')
            for x in content.split("\n"):
                if x.strip():
                    a_, b_ = x.split("|", 1)
                    sec.append(f"<tr><td>{h(a_.strip())}</td><td>{h(b_.strip())}</td></tr>")
            sec.append("</table>")
        else:
            for chunk in content.split("\n\n"):
                sec.append(f"<p>{html_inline(chunk.replace(chr(10), ' '))}</p>")
        front.append("".join(sec))
        front.append("</section>")

    main, body_anchors = [], []
    open_sec = False
    items = d.items
    annex_start = next((i for i, it in enumerate(items) if it[0] == "h1" and it[1] is None), len(items))

    def write(it):
        nonlocal open_sec
        k = it[0]
        if k == "h1":
            if open_sec:
                main.append("</section>")
            open_sec = True
            text = l["chapter"].format(n=it[1], t=it[2]) if it[1] else it[2]
            a = anchor()
            toc.append((1, text, a))
            body_anchors.append(a)
            main.append(f'<section><h1 id="{a}">{h(text)}</h1>')
        elif k in ("h2", "h3"):
            text = f"{it[1]} {it[2]}" if it[1] else it[2]
            a = anchor()
            toc.append((2 if k == "h2" else 3, text, a))
            body_anchors.append(a)
            main.append(f'<{k} id="{a}">{h(text)}</{k}>')
        elif k == "p":
            main.append(f"<p>{html_inline(d.resolve(it[1]))}</p>")
        elif k in ("ul", "ol"):
            main.append(f"<{k}>" + "".join(f"<li>{html_inline(d.resolve(x))}</li>" for x in it[1]) + f"</{k}>")
        elif k == "figure":
            _, f, cap, fid, num = it
            a = anchor()
            cap_t = f"{l['figure']} {num}{l['sep']}{d.resolve(cap)}"
            lof.append((1, cap_t, a))
            body_anchors.append(a)
            src = "file://" + os.path.join(SRC, "figures", lang, f)
            main.append(f'<figure><img src="{src}"><figcaption id="{a}">{h(cap_t)}</figcaption></figure>')
        elif k == "table":
            _, cap, tid, rows, num = it
            a = anchor()
            cap_t = f"{l['table']} {num}{l['sep']}{d.resolve(cap)}"
            lot.append((1, cap_t, a))
            body_anchors.append(a)
            main.append(f'<div class="tcap" id="{a}">{h(cap_t)}</div><table><thead>')
            for i, row in enumerate(rows):
                tag = "th" if i == 0 else "td"
                main.append("<tr>" + "".join(f"<{tag}>{html_inline(d.resolve(c))}</{tag}>" for c in row) + "</tr>")
                if i == 0:
                    main.append("</thead><tbody>")
            main.append("</tbody></table>")
        elif k == "eq":
            _, eq, eid, num = it
            m = "".join(f"<sub>{h(t)}</sub>" if sub else h(t) for t, sub in eq_parts(eq))
            main.append(f'<div class="eq"><span class="m">{m}</span><span>({num})</span></div>')

    for it in items[:annex_start]:
        write(it)
    if open_sec:
        main.append("</section>")
    a = anchor()
    toc.append((1, l["refs"], a))
    body_anchors.append(a)
    main.append(f'<section class="bib"><h1 id="{a}">{h(l["refs"])}</h1>')
    for i, (key, e) in enumerate(d.bib, 1):
        main.append(f"<p>[{i}]&ensp;{h(d.bib_entry(e))}</p>")
    main.append("</section>")
    open_sec = False
    for it in items[annex_start:]:
        write(it)
    if open_sec:
        main.append("</section>")

    def toc_html(title, entries, plain=False):
        rows = "".join(f'<li class="l{0 if plain else lv}"><span class="t">{h(t)}</span><span class="dots"></span>'
                       f'<span class="pg">{pages.get(a, "")}</span></li>' for lv, t, a in entries)
        return f'<section><h1>{h(title)}</h1><ul class="toc">{rows}</ul></section>'
    front.append(toc_html(l["toc"], toc) + toc_html(l["lof"], lof, True) + toc_html(l["lot"], lot, True))
    return (page_doc(lang, TITLES[lang], "".join(front), "lower-roman"),
            page_doc(lang, TITLES[lang], "".join(main), "decimal"), front_anchors, body_anchors)


def chrome_pdf(html_text, pdf_path):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html_text)
        page = f.name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", f"file://{page}"], check=True, capture_output=True, timeout=180)
    os.unlink(page)


def find_pages(pdf_path, html_text, anchors, roman):
    """Anchor -> page label: the first page (in document order) whose text contains the anchor's text."""
    titles = {a: re.sub(r"<[^>]+>", "", t) for a, t in re.findall(r'id="(a\d+)">(.*?)</', html_text)}
    texts = [re.sub(r"\s+", "", p.extract_text() or "") for p in PdfReader(pdf_path).pages]
    res, start = {}, 0
    for a in anchors:
        t = re.sub(r"\s+", "", html.unescape(titles.get(a, "")))[:40]
        for i in range(start, len(texts)):
            if t and t in texts[i]:
                res[a] = to_roman(i + 1) if roman else str(i + 1)
                start = i
                break
    missing = [a for a in anchors if a not in res]
    if missing:
        print("warning: page not found for", len(missing), "entries, e.g.", [titles.get(a) for a in missing[:3]])
    return res


def to_roman(n):
    vals = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def cover_pdf(docx_cover, pdf_path):
    """Export the filled cover (first page of the DOCX) with Pages."""
    subprocess.run(["open", "-ga", "Pages"], check=True)
    for _ in range(20):
        if subprocess.run(["pgrep", "-x", "Pages"], capture_output=True).returncode == 0:
            break
        time.sleep(1)
    time.sleep(3)
    script = f'''
    tell application "Pages"
        set d to open POSIX file "{docx_cover}"
        delay 2
        export d to POSIX file "{pdf_path}" as PDF
        close d saving no
    end tell'''
    subprocess.run(["osascript", "-e", script], check=True, capture_output=True, timeout=180)


def build(lang):
    d = Doc(lang)
    tag = lang.upper()
    out_docx = os.path.join(OUT, f"Final_Report_{tag}.docx")
    out_pdf = os.path.join(OUT, f"Final_Report_{tag}.pdf")
    build_docx(d, out_docx)
    print("docx", out_docx)

    tmp = os.path.join(SRC, ".build", lang)
    os.makedirs(tmp, exist_ok=True)
    # cover only: the template with filled fields, nothing appended
    cov = docx.Document(COVER)
    fill_cover(cov, lang)
    cov_docx = os.path.join(tmp, "cover.docx")
    cov.save(cov_docx)
    cov_pdf = os.path.join(tmp, "cover.pdf")
    cover_pdf(cov_docx, cov_pdf)
    if len(PdfReader(cov_pdf).pages) != 1:
        sys.exit("cover does not fit on one page")

    body_pdf, front_pdf = os.path.join(tmp, "body.pdf"), os.path.join(tmp, "front.pdf")
    fh, bh, fa, ba = build_html(d)
    chrome_pdf(bh, body_pdf)
    pages = find_pages(body_pdf, bh, ba, roman=False)
    fh, bh, fa, ba = build_html(d, pages)
    chrome_pdf(fh, front_pdf)
    pages.update(find_pages(front_pdf, fh, fa, roman=True))
    fh, bh, fa, ba = build_html(d, pages)
    chrome_pdf(fh, front_pdf)
    for name, text in (("front", fh), ("body", bh)):
        with open(os.path.join(tmp, name + ".html"), "w", encoding="utf-8") as f:
            f.write(text)
    print("html in", tmp)

    w = PdfWriter()
    cr = PdfReader(cov_pdf)
    w.add_page(cr.pages[0])
    for src in (front_pdf, body_pdf):
        for p in PdfReader(src).pages:
            w.add_page(p)
    w.add_metadata({"/Title": TITLES[lang], "/Author": AUTHOR})
    with open(out_pdf, "wb") as f:
        w.write(f)
    print("pdf", out_pdf, len(w.pages), "pages")


if __name__ == "__main__":
    for lg in sys.argv[1:] or ["fr"]:
        build(lg)
