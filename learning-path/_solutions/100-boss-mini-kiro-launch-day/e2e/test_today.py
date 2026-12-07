"""
mini-Kiro end to end: the real server, the built page, a real browser.

    npm run build                      # the server serves dist/
    python3 -m unittest discover -s e2e -v      (or: npm run e2e)

Needs Playwright for Python:  pip install playwright==1.63.0
                               python3 -m playwright install chromium
"""

import json
import pathlib
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request

from playwright.sync_api import expect, sync_playwright

PROJECT = pathlib.Path(__file__).resolve().parent.parent


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class Today(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        if not (PROJECT / "dist" / "index.html").is_file():
            raise unittest.SkipTest("no dist/: run npm run build first")
        cls.folder = tempfile.TemporaryDirectory()
        cls.port = free_port()
        cls.server = subprocess.Popen(
            [sys.executable, "server.py", "--port", str(cls.port), "--db", f"{cls.folder.name}/e2e.db"],
            cwd=PROJECT, stdout=subprocess.DEVNULL)
        cls.base = f"http://localhost:{cls.port}"
        for _ in range(50):                           # wait up to 5 s for it to answer
            try:
                urllib.request.urlopen(cls.base + "/api/metrics", timeout=1)
                break
            except OSError:
                time.sleep(0.1)
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.terminate()
        cls.server.wait()
        cls.folder.cleanup()

    def api(self, method, path, body):
        request = urllib.request.Request(self.base + path, json.dumps(body).encode(), method=method,
                                         headers={"X-Kiro": "1", "Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(request))

    def setUp(self):
        self.page = self.browser.new_page()
        self.addCleanup(self.page.close)

    def test_log_a_glass_and_it_stays(self):
        self.api("POST", "/api/metrics", {"name": "Water", "kind": "count"})
        page = self.page
        page.goto(self.base + "/")
        card = page.locator(".metric-card", has_text="Water")
        expect(card.locator(".metric-value")).to_have_text("0")
        card.get_by_role("button", name="Add 1 to Water").click()
        expect(card.locator(".metric-value")).to_have_text("1")
        expect(page.locator(".toast-text")).to_have_text("Water is now 1")
        page.reload()
        expect(page.locator(".metric-card", has_text="Water").locator(".metric-value")).to_have_text("1")

    def test_the_nav_reaches_every_page(self):
        page = self.page
        page.goto(self.base + "/")
        page.get_by_role("link", name="Metrics").click()
        expect(page).to_have_url(self.base + "/metrics")
        page.get_by_role("link", name="Insights").click()
        expect(page).to_have_url(self.base + "/insights")
        page.get_by_role("link", name="Entries").click()
        expect(page).to_have_url(self.base + "/entries")

    def test_delete_an_entry(self):
        self.api("POST", "/api/metrics", {"name": "Reading", "kind": "number"})
        self.api("POST", "/api/log", {"metric": "Reading", "date": "2026-12-01", "mode": "set", "value": 30})
        page = self.page
        page.goto(self.base + "/entries")
        page.select_option("#entry-metric", "Reading")
        row = page.locator("tr.entry", has_text="Reading")
        expect(row).to_have_count(1)
        row.get_by_role("button", name="Delete Reading on Tuesday 1 December 2026").click()
        page.get_by_role("button", name="Delete", exact=True).click()
        expect(page.locator("tr.entry")).to_have_count(0)


if __name__ == "__main__":
    unittest.main()
