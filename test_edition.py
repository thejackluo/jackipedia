"""Build a clean public edition and verify the complete internal navigation graph."""
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.points, self.bullets = set(), [], {}, {}
        self.point = self.bullet = None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if ident := d.get("id"):
            if ident in self.ids:
                raise AssertionError("Duplicate anchor " + ident)
            self.ids.add(ident)
        if tag == "a" and d.get("href", "").startswith(("/", "#")):
            self.links.append(d["href"])
            if self.bullet is not None and "#p-" in d["href"]:
                self.bullets[d["href"]] = self.bullet.strip()
        if tag == "li":
            self.bullet = ""
        if tag == "span" and d.get("class") == "point":
            self.point = d["id"]
            self.points[self.point] = ""
        if tag == "sup":
            self.point = None

    def handle_data(self, data):
        if self.point:
            self.points[self.point] += data
        if self.bullet is not None:
            self.bullet += data

    def handle_endtag(self, tag):
        if tag == "li":
            self.bullet = None


class Edition(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        for fn in ("index.md", "log.md", "sources.json", "translations.json", "retired.txt",
                   "build.sh", "template.html", "search.html"):
            shutil.copy(ROOT / fn, self.base)
        shutil.copytree(ROOT / "wiki", self.base / "wiki")
        self.out = self.base / "dist"

    def build(self):
        return subprocess.run([sys.executable, "build.sh"], cwd=self.base, capture_output=True, text=True,
                              env=dict(os.environ, JACKIPEDIA_OUT=str(self.out)))

    def test_graph_and_boundaries(self):
        for name in ["raw/notes.md", "wiki/projects/unlisted.md", "assets/no.txt"]:
            p = self.base / name
            p.parent.mkdir(exist_ok=True)
            p.write_text("never-print-this-marker")
        for key in (self.base / "retired.txt").read_text().splitlines():
            p = self.out / "wiki" / (key + ".html")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("never-print-this-marker")
        r = self.build()
        self.assertEqual(r.returncode, 0, r.stderr)
        for p in self.out.rglob("*"):
            if p.is_file():
                self.assertNotIn("never-print-this-marker", p.read_text())
        pages = {"/"+p.relative_to(self.out).as_posix(): Page(p) for p in self.out.rglob("*.html")}
        for route, page in pages.items():
            for href in page.links:
                target, _, anchor = href.partition("#")
                other = pages[target or route]
                if anchor:
                    self.assertIn(anchor, other.ids, (route, href))
            for href, text in page.bullets.items():
                target, anchor = href.split("#")
                self.assertEqual(text.removesuffix(" From"), pages[target].points[anchor], href)
        index = json.loads((self.out / "search-index.json").read_text())
        expected = set(re.findall(r"^- \[\[(.+?)\]\]", (self.base / "index.md").read_text(), re.M))
        published = {"/wiki/" + key + ".html" for key in expected}
        self.assertEqual({row["url"] for row in index}, published)
        self.assertEqual(set(json.loads((self.out / "random-articles.js").read_text().split(" = ")[1].rstrip(";\n"))), published)
        for route in published:
            self.assertTrue(pages[route].bullets, route)
            self.assertGreaterEqual(len(pages[route].points), 3)
        self.assertEqual(sum(len(p.bullets) for p in pages.values()), int(re.search(r"(\d+) reverse links", r.stdout)[1]))

    def test_unreviewed_edits_fail_before_output(self):
        p = self.base / "wiki/projects/rolo.md"
        original = p.read_text()
        for broken in [original+"Unsourced sentence.\n", original.replace("[^rolo]", "[^missing]"),
                       original.replace("people/jack-luo", "people/absent"),
                       original.replace("<!-- idea -->", "<!-- intro -->"), original.replace("Rolo is", "a@example.org is")]:
            p.write_text(broken)
            self.assertNotEqual(self.build().returncode, 0)
            self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
