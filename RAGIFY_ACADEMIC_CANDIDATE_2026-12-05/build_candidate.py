"""Build the candidate reports with source/build.py unchanged, except the cover step.

Pages timed out (AppleEvent -1712) when exporting the cover on 4 December 2026. The cover content does not
depend on any candidate edit (fill_cover only uses the language), so the independently saved, verified page 1
for the same language is reused as the cover PDF. The DOCX cover is still filled from the template.

    cd RAGIFY_ACADEMIC_CANDIDATE_2026-12-05 && uv run --no-project --with python-docx --with pypdf python build_candidate.py fr en
"""

from pathlib import Path
import sys

from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
APPROVED_COVERS = HERE / "approved_pdf_covers"
sys.path.insert(0, str(HERE / "source"))
import build  # noqa: E402


def cover_from_assets(docx_cover, pdf_path):
    lang = Path(docx_cover).parent.name.upper()
    writer = PdfWriter()
    writer.add_page(PdfReader(APPROVED_COVERS / f"Approved_Cover_{lang}.pdf").pages[0])
    with open(pdf_path, "wb") as f:
        writer.write(f)


if __name__ == "__main__":
    build.cover_pdf = cover_from_assets
    for lg in sys.argv[1:] or ["fr", "en"]:
        build.build(lg)
