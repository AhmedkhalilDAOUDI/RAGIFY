"""Browser end-to-end test of the signed-in workspace against the real API and frontend, with a fake pipeline.

Run: RAG/CODE/scripts/e2e.sh   (skipped by the unit suite when Playwright is not installed)
"""

from pathlib import Path
import secrets
import socket
import threading
import time

import pytest

playwright = pytest.importorskip("playwright.sync_api")
import uvicorn  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from backend.api import create_app  # noqa: E402
from backend.api.auth import InMemoryUserStore  # noqa: E402
from backend.api.settings import ApiSettings  # noqa: E402
from tests.test_api import FakeService  # noqa: E402

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"


@pytest.fixture(scope="module")
def server():
    users = InMemoryUserStore()
    username, password = "e2e-reader", secrets.token_urlsafe(16)  # generated per run, local only
    users.create_user(username, password)
    app = create_app(FakeService(), users, ApiSettings())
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
    yield f"http://127.0.0.1:{port}", username, password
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


def sign_in(page, base, username, password):
    page.goto(f"{base}/workspace/")
    if not page.locator("#auth-dialog").is_visible():
        page.click("#nav-signin")
    page.fill("#auth-user", username)
    page.fill("#auth-password", password)
    page.locator("#auth-form").evaluate("f => f.requestSubmit()")
    playwright.expect(page.locator("#workspace")).to_be_visible()


def test_wrong_password_is_refused(server, page):
    base, username, _ = server
    page.goto(f"{base}/workspace/")
    if not page.locator("#auth-dialog").is_visible():
        page.click("#nav-signin")
    page.fill("#auth-user", username)
    page.fill("#auth-password", "not-the-password-123")
    page.locator("#auth-form").evaluate("f => f.requestSubmit()")
    playwright.expect(page.locator("#auth-error")).not_to_be_empty()
    playwright.expect(page.locator("#workspace")).to_be_hidden()


def test_sign_in_upload_ask_cite_sign_out(server, page, tmp_path):
    base, username, password = server
    sign_in(page, base, username, password)
    doc = tmp_path / "policy.md"
    doc.write_text("# Policy\n\nA fact.\n")
    page.set_input_files("#file-input", str(doc))
    playwright.expect(page.locator("#document-list")).to_contain_text("policy.md")

    page.fill("#question", "What is the fact?")
    page.click("#send")
    playwright.expect(page.locator("#conversation")).to_contain_text("A fact")
    citation = page.locator("#conversation").get_by_role("button", name="1").first
    playwright.expect(citation).to_be_visible()

    page.click("#signout")
    playwright.expect(page.locator("#workspace")).to_be_hidden()
    assert page.evaluate("() => Object.keys(localStorage).filter(k => /token/i.test(k)).map(k => localStorage[k]).filter(Boolean)") == []
