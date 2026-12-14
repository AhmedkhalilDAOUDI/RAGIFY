"""Write the fictional acceptance corpus deterministically: python build_corpus.py OUTDIR"""

import json
from pathlib import Path
import sys

DOCS = {
    "harbor.md": "# Harbor Finch survey\n\nThe Harbor Finch survey is led by Odile Marsh.\nIt counts seabird nests on the east jetty.\n",
    "marsh.md": "# Contractor card: Odile Marsh\n\nOdile Marsh is registered under contractor code ZR-5803.\nShe is based in Pellow Quay.\n",
    "depot.md": "# Copper Ridge depot\n\nThe Copper Ridge depot is supplied by the freight line Tessaline 9.\nThe depot stores road salt.\n",
    "tessaline.txt": "Freight line notes\n\nTessaline 9 departs every 47 minutes from platform Q.\n",
    "boiler.txt": "Vantor boiler log\n\nThe Vantor boiler is serviced every 23 days by the night crew.\n",
    # decoys: a second value of each bridged type, so neither answer can be picked from one document
    "tull.md": "# Contractor card: Bram Tull\n\nBram Tull is registered under contractor code ZR-6117.\nHe is based in Corrow Mill.\n",
    "marrow.txt": "Freight line notes\n\nMarrow 4 departs every 31 minutes from platform K.\n",
}
PDF_LINES = ["Calibration handbook", "6.1 Purpose of this handbook", "This handbook applies to the Brannock workshop.",
             "6.2 Storage of calibration logs", "Calibration logs are retained for thirty-one months.",
             "6.3 Audit schedule details", "Audits take place every October."]
MANIFEST = [("harbor.md", "ok"), ("marsh.md", "ok"), ("depot.md", "ok"), ("tessaline.txt", "ok"), ("boiler.txt", "ok"),
            ("tull.md", "ok"), ("marrow.txt", "ok"), ("handbook.pdf", "ok"), ("broken.pdf", "error"),
            ("corrupt.pdf", "error"), ("notes.exe", "error")]


def text_pdf(lines: list[str]) -> bytes:
    """Minimal single-page PDF with a real text layer (Helvetica), one line per text operator."""
    body = "\n".join(["BT /F1 11 Tf 40 760 Td 14 TL"] + [f"({line}) Tj T*" for line in lines] + ["ET"]).encode()
    objects = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
               b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
               b"/Resources << /Font << /F1 5 0 R >> >> >>",
               b"<< /Length %d >>\nstream\n" % len(body) + body + b"\nendstream",
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    out, offsets = b"%PDF-1.4\n", []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % i + obj + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1) + b"".join(b"%010d 00000 n \n" % o for o in offsets)
    return out + b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)


def build(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for name, text in DOCS.items():
        (out / name).write_text(text)
    (out / "handbook.pdf").write_bytes(text_pdf(PDF_LINES))
    (out / "broken.pdf").write_bytes(b"This file is plain text with a PDF extension.\n")
    # passes the PDF signature check, then fails in the parser
    (out / "corrupt.pdf").write_bytes(b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 9 0 R >>\nendobj\ntruncated")
    (out / "notes.exe").write_bytes(b"MZ not a document\n")
    (out / "manifest.json").write_text(json.dumps([{"filename": f, "expect_upload": e} for f, e in MANIFEST], indent=1))


if __name__ == "__main__":
    build(Path(sys.argv[1]))
