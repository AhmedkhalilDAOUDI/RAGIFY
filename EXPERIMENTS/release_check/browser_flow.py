"""Checklist item 4 in a real browser, recorded: sign in, upload two documents, ask a two-document question in
GraphRAG, check that the answer cites both documents and that each citation highlights its passage, sign out.

python browser_flow.py --base URL --out DIR       (credentials: RC_USER_B / RC_PASS_B, an account with no documents)
Writes DIR/flow.webm (fallback recording), DIR/answer.png and DIR/browser_flow.json.
"""

import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

from playwright.sync_api import expect, sync_playwright

from release_check import DOCS, FACT, MULTI

PASSAGES = {"harbor.md": "led by Odile Marsh", "marsh.md": "contractor code ZR-5803"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rows = []

    def check(name, ok, detail=""):
        rows.append({"check": name, "pass": bool(ok), "detail": detail})
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)

    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        paths = []
        for name, text in DOCS.items():
            (Path(tmp) / name).write_text(text)
            paths.append(str(Path(tmp) / name))
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 800}, record_video_dir=tmp,
                                      record_video_size={"width": 1280, "height": 800})
        page = context.new_page()
        page.goto(args.base.rstrip("/") + "/workspace/")
        if not page.locator("#auth-dialog").is_visible():
            page.click("#nav-signin")
        page.fill("#auth-user", os.environ["RC_USER_B"])
        page.fill("#auth-password", os.environ["RC_PASS_B"])
        page.locator("#auth-form").evaluate("f => f.requestSubmit()")
        expect(page.locator("#workspace")).to_be_visible()
        check("sign-in through the page", True)

        page.set_input_files("#file-input", paths)
        for name in DOCS:
            expect(page.locator("#document-list")).to_contain_text(name, timeout=600_000)
        check("both documents uploaded and listed", True)

        page.select_option("#mode", "graphrag")
        page.fill("#question", MULTI)
        page.click("#send")
        expect(page.locator("#conversation")).to_contain_text(FACT, timeout=600_000)
        check("GraphRAG answer contains the fact", True)
        buttons = page.locator("#conversation button.citation")
        cited = {}
        for i in range(buttons.count()):
            number = buttons.nth(i).get_attribute("data-source-number")
            card = page.locator(f'#conversation :not(button)[data-source-number="{number}"]').last
            text = card.inner_text()
            buttons.nth(i).click()
            highlighted = "highlight" in (card.get_attribute("class") or "")
            for name, passage in PASSAGES.items():
                if passage.casefold() in text.casefold():
                    cited[name] = cited.get(name, False) or highlighted
        check("answer cites both documents' passages", set(cited) == set(PASSAGES), f"cited {sorted(cited)}")
        check("clicking each citation highlights its passage", bool(cited) and all(cited.values()), json.dumps(cited))
        page.screenshot(path=str(args.out / "answer.png"))

        page.click("#signout")
        expect(page.locator("#workspace")).to_be_hidden()
        check("sign-out through the page", True)
        video = page.video.path()
        context.close()
        browser.close()
        Path(video).replace(args.out / "flow.webm")

    (args.out / "browser_flow.json").write_text(json.dumps({"base": args.base, "rows": rows}, indent=1))
    print(f"{sum(r['pass'] for r in rows)}/{len(rows)} passed")
    return 0 if all(r["pass"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
