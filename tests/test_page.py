"""Offline checks for the static campaign replacement."""

import base64
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path


PUBLIC = Path(__file__).resolve().parents[1] / "public"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.text = []
        self.in_body = False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "body":
            self.in_body = True

    def handle_endtag(self, tag):
        if tag == "body":
            self.in_body = False

    def handle_data(self, data):
        if self.in_body:
            self.text.extend(data.split())


class ThankYouPage(unittest.TestCase):
    def test_message(self):
        page = Page()
        page.feed((PUBLIC / "index.html").read_text(encoding="utf-8"))
        page.close()
        self.assertEqual(" ".join(page.text), "Thank you for your support. Blake Durrett")
        tags = [tag for tag, _ in page.tags]
        self.assertEqual(tags.count("h1"), 1)
        self.assertEqual(tags[tags.index("body"):], ["body", "main", "h1", "span", "p"])

    def test_self_contained(self):
        self.assertEqual(list(PUBLIC.iterdir()), [PUBLIC / "index.html"])
        source = (PUBLIC / "index.html").read_text(encoding="utf-8")
        page = Page()
        page.feed(source)
        page.close()
        for tag, attrs in page.tags:
            self.assertNotIn(tag, {"script", "iframe", "object", "embed", "base"})
            self.assertFalse(any(key.startswith("on") or key == "src" for key in attrs))
            if tag == "link":
                self.assertIn((attrs["rel"], attrs["href"]), {
                    ("canonical", "https://blakedurrett.com/"), ("icon", "data:,")
                })
        self.assertNotRegex(source, r"(?i)@import\b")
        urls = re.findall(r"""(?i)url\(\s*["']?([^"')]+)""", source)
        self.assertEqual(len(urls), 3)
        for url in urls:
            prefix, encoded = url.split(",", 1)
            self.assertEqual(prefix, "data:font/woff2;base64")
            self.assertEqual(base64.b64decode(encoded, validate=True)[:4], b"wOF2")
