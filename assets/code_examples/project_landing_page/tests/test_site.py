from __future__ import annotations

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "styles.css").read_text(encoding="utf-8")


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[str] = []
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.h1_count = 0
        self.title_text = ""
        self._in_title = False
        self.meta_names: dict[str, str] = {}
        self.stylesheets: list[str] = []
        self.scripts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag)
        data = {key: value or "" for key, value in attrs}
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "a" and "href" in data:
            self.hrefs.append(data["href"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "title":
            self._in_title = True
        if tag == "meta" and data.get("name"):
            self.meta_names[data["name"]] = data.get("content", "")
        if tag == "link" and data.get("rel") == "stylesheet":
            self.stylesheets.append(data.get("href", ""))
        if tag == "script" and data.get("src"):
            self.scripts.append(data["src"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_text += data.strip()


class LandingPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.parser = SiteParser()
        cls.parser.feed(HTML)

    def test_required_semantic_structure(self) -> None:
        for tag in ("header", "nav", "main", "section", "footer"):
            self.assertIn(tag, self.parser.tags)
        self.assertEqual(self.parser.h1_count, 1)
        self.assertTrue(self.parser.title_text)

    def test_viewport_and_local_assets(self) -> None:
        self.assertIn("width=device-width", self.parser.meta_names.get("viewport", ""))
        self.assertEqual(self.parser.stylesheets, ["styles.css"])
        self.assertEqual(self.parser.scripts, [])

    def test_internal_links_resolve(self) -> None:
        internal = [href[1:] for href in self.parser.hrefs if href.startswith("#")]
        self.assertTrue(internal)
        self.assertEqual([], sorted(target for target in internal if target not in self.parser.ids))

    def test_contact_and_fictional_disclosure_exist(self) -> None:
        self.assertRegex(HTML, r'href="mailto:[^"]+"')
        self.assertIn("fictional business", HTML.lower())

    def test_css_has_focus_and_responsive_controls(self) -> None:
        self.assertIn(":focus-visible", CSS)
        self.assertRegex(CSS, re.compile(r"@media\s*\("))


if __name__ == "__main__":
    unittest.main()
