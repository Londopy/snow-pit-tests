import functools
import http.server
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
READY = "document.getElementById('caption').textContent.indexOf('Loading') === -1"
# software WebGL, so the 3D view draws on a machine with no GPU
GL = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def site():
    handler = functools.partial(Quiet, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        chromium = p.chromium.launch(args=GL)
        yield chromium
        chromium.close()


@pytest.fixture
def context(browser, request):
    """A fresh browser profile. Parametrize it indirectly to change the options, such as the viewport."""
    options = {"viewport": {"width": 1280, "height": 900}, **getattr(request, "param", {})}
    ctx = browser.new_context(**options)
    yield ctx
    ctx.close()


@pytest.fixture
def errors():
    return []


@pytest.fixture
def load(context, site, errors):
    """Open the page at a hash and wait for the first scene. Any console error fails the test."""

    def watch(page):
        # the software renderer logs GL_ warnings that real browsers do not
        page.on("console", lambda m: m.type == "error" and "GL_" not in m.text and errors.append(m.text))
        page.on("pageerror", lambda e: errors.append(str(e)))

    def go(hash="", page=None):
        if page is None:
            page = context.new_page()
            watch(page)
        page.goto(site + hash)
        page.wait_for_function(READY)
        return page

    yield go
    assert errors == []


@pytest.fixture
def page(load):
    return load()


def press_twice(page, selector):
    """Press a button that asks for confirmation, with the pause a person leaves between presses.

    The presses are sent straight to the button. A full click first waits for the button to hold still over
    two animation frames, which on a slow runner drawing the 3D view in software can outlast the 4 s the
    button stays armed.
    """
    page.dispatch_event(selector, "click")
    page.wait_for_timeout(350)
    page.dispatch_event(selector, "click")
