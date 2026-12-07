"""Assemble the lessons into RAGIFY_COURSE.pdf (headless Chrome).

    uv run --no-project --with markdown python DETAILS/RAGIFY_COURSE/build_pdf.py
"""
import glob
import os
import re
import subprocess
import tempfile

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """
@page { size: A4; margin: 18mm 17mm 18mm 17mm; }
body { font-family: "Charter", "Georgia", serif; font-size: 10.5pt; line-height: 1.5; color: #1d1d1f; }
h1 { font-size: 19pt; margin: 0 0 10pt; padding-bottom: 6pt; border-bottom: 1.5pt solid #1d1d1f; }
h2 { font-size: 13.5pt; margin: 16pt 0 6pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; }
section { break-before: page; }
section:first-of-type { break-before: auto; }
p, li { orphans: 3; widows: 3; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9pt; break-inside: auto; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td { border: 0.6pt solid #b8b8bd; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #f0f0f2; }
code { font-family: "SF Mono", "Menlo", monospace; font-size: 8.6pt; background: #f4f4f6; padding: 0 2pt; border-radius: 2pt; }
pre { background: #f4f4f6; padding: 6pt 8pt; border-radius: 3pt; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; }
blockquote { margin: 8pt 0; padding: 4pt 10pt; border-left: 3pt solid #8a8a90; color: #333; }
a { color: inherit; text-decoration: none; }
.cover { text-align: left; padding-top: 60mm; }
.cover h1 { font-size: 28pt; border: none; }
.cover p { font-size: 12pt; max-width: 120mm; }
"""


def main():
    files = sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]_*.md")))
    ids = {os.path.basename(f): os.path.basename(f)[:-3] for f in files}
    parts = ['<section class="cover"><h1>Cours RAGIFY</h1><p>De zéro à la soutenance. Support personnel '
             'd’apprentissage, hors rapport remis à l’école. Version du 2026-12-04, code <code>main</code> '
             '<code>658c38b</code>.</p></section>']
    for f in files:
        text = open(f, encoding="utf-8").read()
        for name, anchor in ids.items():  # links between lessons become in-document anchors
            text = text.replace(f"]({name})", f"](#{anchor})")
        body = markdown.markdown(text, extensions=["tables", "fenced_code"])
        parts.append(f'<section id="{ids[os.path.basename(f)]}">{body}</section>')
    page = f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Cours RAGIFY</title><style>{CSS}</style><body>{"".join(parts)}</body></html>'
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(page)
    out = os.path.join(HERE, "RAGIFY_COURSE.pdf")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}",
                    f"file://{tmp.name}"], check=True, capture_output=True, timeout=180)
    os.unlink(tmp.name)
    unresolved = re.findall(r'href="(?!#|https?:)([^"]+)"', page)
    print(out, "unresolved links:", unresolved)


if __name__ == "__main__":
    main()
