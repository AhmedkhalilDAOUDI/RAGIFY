"""Browser end-to-end test of the workspace (no sign-in) against the real API and frontend, with a fake pipeline.

Run: RAG/CODE/scripts/e2e.sh   (skipped by the unit suite when Playwright is not installed)
"""

from pathlib import Path
import socket
import threading
import time

import pytest

playwright = pytest.importorskip("playwright.sync_api")
import uvicorn  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from backend.api import create_app  # noqa: E402
from backend.api.settings import ApiSettings  # noqa: E402
from tests.test_api import FakeService  # noqa: E402

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"


@pytest.fixture(scope="module")
def server():
    app = create_app(FakeService(), ApiSettings())
    app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    srv = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning"))
    thread = threading.Thread(target=srv.run, daemon=True)
    thread.start()
    for _ in range(100):
        if srv.started:
            break
        time.sleep(0.05)
    yield f"http://127.0.0.1:{port}"
    srv.should_exit = True
    thread.join(5)


@pytest.fixture
def page():
    with playwright.sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        yield pg
        browser.close()
        assert not errors, errors


def test_workspace_opens_without_sign_in_upload_ask_cite(server, page, tmp_path):
    page.goto(f"{server}/workspace/")
    assert page.locator("#auth-dialog").count() == 0
    doc = tmp_path / "policy.md"
    doc.write_text("# Policy\n\nA fact.\n")
    page.set_input_files("#file-input", str(doc))
    playwright.expect(page.locator("#document-list")).to_contain_text("policy.md")

    page.fill("#question", "What is the fact?")
    page.click("#send")
    playwright.expect(page.locator("#conversation")).to_contain_text("A fact")
