"""Build a clean public edition and verify the complete internal navigation graph."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.points, self.bullets = set(), [], {}, {}
        self.point = self.bullet = None
        self.images = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if ident := d.get("id"):
            if ident in self.ids:
                raise AssertionError("Duplicate anchor " + ident)
            self.ids.add(ident)
        if tag == "img" and "src" in d:
            self.images.append(d["src"])
            if not d.get("alt"):
                raise AssertionError("Missing alt text")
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
                   "build.sh", "template.html", "search.html", "illustrations.py", "illustrations.json", "review-73.json"):
            shutil.copy(ROOT / fn, self.base)
        shutil.copytree(ROOT / "wiki", self.base / "wiki")
        shutil.copytree(ROOT / "reviewed", self.base / "reviewed")
        self.pictures = {}
        for group in json.loads((ROOT / "illustrations.json").read_text()).values():
            for item in group:
                path = "assets/photos/" + item["file"]
                self.pictures["/" + path] = item["sha256"]
                (self.base / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / path, self.base / path)
        self.out = self.base / "dist"

    def build(self):
        return subprocess.run([sys.executable, "build.sh"], cwd=self.base, check=False, capture_output=True, text=True,
                              env=dict(os.environ, JACKIPEDIA_OUT=str(self.out)))

    def test_graph_and_boundaries(self):
        for row in json.loads((self.base / "review-73.json").read_text()):
            raw = self.base / "wiki" / (row["key"] + ".md")
            raw.write_text("never-print-this-marker")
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
            if p.is_file() and p.suffix not in (".jpg", ".png"):
                self.assertNotIn("never-print-this-marker", p.read_text())
        pages = {"/"+p.relative_to(self.out).as_posix(): Page(p) for p in self.out.rglob("*.html")}
        rendered = {src for page in pages.values() for src in page.images}
        self.assertEqual(rendered, set(self.pictures))
        self.assertGreaterEqual(len(rendered), 13)
        self.assertGreaterEqual(sum(len(page.images) for page in pages.values()), 17)
        for route in ("index", "wiki/people/jack-luo", "wiki/writings/limbinal", "wiki/interests/wikimedia-commons"):
            self.assertTrue(pages["/" + route + ".html"].images, route)
        output = {"/"+p.relative_to(self.out).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in (self.out / "assets").rglob("*") if p.is_file()}
        self.assertEqual(output, self.pictures)
        for route, page in pages.items():
            for href in page.links:
                target, _, anchor = href.partition("#")
                if target in rendered:
                    continue
                other = pages[target or route]
                if anchor:
                    self.assertIn(anchor, other.ids, (route, href))
            for href, text in page.bullets.items():
                target, anchor = href.split("#")
                self.assertEqual(text.removesuffix(" From"), pages[target].points[anchor], href)
        index = json.loads((self.out / "search-index.json").read_text())
        expected = set(re.findall(r"^- \[\[(.+?)\]\]", (self.base / "index.md").read_text(), re.MULTILINE))
        published = {"/wiki/" + key + ".html" for key in expected}
        self.assertEqual({row["url"] for row in index}, published)
        previews = json.loads((self.out / "previews.json").read_text())
        self.assertEqual(set(previews), published)
        for row in index:
            preview = previews[row["url"]]
            self.assertEqual(preview["title"], row["title"])
            self.assertEqual(preview["summary"], row["summary"].removeprefix("> "))
            if preview["image"]:
                self.assertIn(preview["image"], pages[row["url"]].images)
        self.assertEqual(set(json.loads((self.out / "random-articles.js").read_text().split(" = ")[1].rstrip(";\n"))), published)
        for route in published:
            self.assertTrue(pages[route].bullets, route)
            self.assertGreaterEqual(len(pages[route].points), 3)
        self.assertEqual(sum(len(p.bullets) for p in pages.values()), int(re.search(r"(\d+) reverse links", r.stdout)[1]))

    def test_archive_review(self):
        rows = json.loads((self.base / "review-73.json").read_text())
        self.assertEqual([r["id"] for r in rows], list(range(1, 74)))
        restored = {r["key"] for r in rows if r["decision"] == "restore"}
        self.assertEqual(restored, {p.relative_to(self.base / "reviewed").as_posix()[:-3]
                                    for p in (self.base / "reviewed").rglob("*.md")})
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        listed = (self.out / "index.html").read_text()
        for row in rows:
            key = row["key"]
            raw = (self.base / "wiki" / (key + ".md")).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), row["original_sha256"], key)
            path = "wiki/" + key + ".html"
            page = (self.out / path).read_text()
            self.assertEqual("noindex" in page, key not in restored, key)
            self.assertEqual(path in listed, key in restored, key)
            if key not in restored:
                self.assertNotIn("<article", page)
        self.assertGreaterEqual(sum(len(Page(f).images) for f in self.out.rglob("*.html")), 40)

    def test_missing_review_never_falls_back(self):
        path = self.base / "reviewed/books/goodreads.md"
        path.unlink()
        self.assertNotEqual(self.build().returncode, 0)
        self.assertFalse(self.out.exists())
        ledger = self.base / "review-73.json"
        ledger.write_text(json.dumps(json.loads(ledger.read_text())[1:]))
        self.assertIn("invalid archive review", self.build().stderr)
        self.assertFalse(self.out.exists())

    def test_hidden_sources_and_preserved_passages(self):
        parked = set((ROOT / "retired.txt").read_text().splitlines())
        historic_only = {"history/ucsc-era", "people/social-profiles", "people/heath-sun"}
        for name in parked - historic_only:
            p = ROOT / "wiki" / (name + ".md")
            self.assertTrue(p.is_file() and p.read_text().strip(), name)
        for key, terms in {
            "writings/vivarium": ["noodles had gone slick", "inside the vivarium"],
            "interests/blue-prince": ["the building still remembers", "Pieces arrive out of order"],
            "interests/city-skylines": ["The skyline is the promise"],
            "interests/factorio": ["Human attention becomes the scarce resource"],
            "writings/limbinal": ["the school hallway in summer"],
            "history/boston": ["what kind of person does this city make me"],
            "philosophy/walk-in-the-park-framework": ["Work feels dull"],
        }.items():
            page = (ROOT / "wiki" / (key + ".md")).read_text()
            for term in terms:
                self.assertIn(term, page)
        self.assertEqual(self.build().returncode, 0)
        held = self.out / "wiki/fitness/weight-loss-tracker.html"
        self.assertIn("noindex", held.read_text())
        self.assertNotIn("fitness/weight-loss-tracker", (self.out / "index.html").read_text())

    def test_changed_photo_stops_build_and_preserves_old_output(self):
        path = "assets/photos/jack-main.jpg"
        prior = self.out / path
        prior.parent.mkdir(parents=True)
        prior.write_bytes(b"previous file")
        self.assertNotEqual(self.build().returncode, 0)
        self.assertEqual(prior.read_bytes(), b"previous file")
        self.assertFalse((self.out / "index.html").exists())
        (self.base / path).write_bytes(b"<html>not an image</html>")
        self.assertIn("Unreviewed image", self.build().stderr)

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
