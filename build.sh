#!/usr/bin/env python3
"""Compile only reviewed articles. Never walk the vault or change Git state."""
import json
import os
import re
import subprocess
from collections import defaultdict
from html import escape
from pathlib import Path

from illustrations import figure, reviewed, sidebar

ROOT = Path(__file__).resolve().parent
OUT = Path(os.environ.get("JACKIPEDIA_OUT", "/var/www/jackipedia")).resolve()
if OUT in (ROOT, Path("/")) or OUT in ROOT.parents or any(d == OUT or d in OUT.parents for d in (ROOT / "wiki", ROOT / "reviewed", ROOT / "assets", ROOT / "raw", ROOT / ".git")):
    raise ValueError("Use a separate output directory")
TEMPLATE = (ROOT / "template.html").read_text()
SOURCES = json.loads((ROOT / "sources.json").read_text())
SLUG = r"[a-z0-9-]+/[a-z0-9-]+"
LINK = re.compile(r"\[\[(" + SLUG + r")\|([^\[\]]+)\]\]")
POINT = re.compile(r"(> .+?|.+?[.?!][\"”]?) ((?:\[\^[a-z0-9-]+\])+?) <!-- ([a-z0-9-]+) -->")
CATALOG = {}
ARTICLES = {}
INCOMING = defaultdict(list)
# Old sources remain unmodified. Never fall back to unreviewed Markdown.
REVIEW = json.loads((ROOT / "review-73.json").read_text())
RESTORED = {row["key"] for row in REVIEW if row["decision"] == "restore"}
HELD = {row["key"] for row in REVIEW if row["decision"] in {"personal", "stub"}}
ARCHIVE = {k for k in (ROOT / "retired.txt").read_text().splitlines()
           if re.fullmatch(SLUG, k) and (ROOT / "wiki" / (k + ".md")).is_file()}
if (len(REVIEW) != 73 or len(RESTORED) + len(HELD) != len(REVIEW)
        or RESTORED & HELD or RESTORED | HELD != ARCHIVE):
    raise ValueError("Incomplete or invalid archive review")


def source_path(key):
    return ROOT / ("reviewed" if key in RESTORED else "wiki") / (key + ".md")


def url(key):
    return "/wiki/" + key + ".html"


def link(key, label=None, anchor=""):
    return f'<a href="{url(key)}{anchor}">{escape(label or CATALOG[key])}</a>'


def safe_inline(text, current):
    pieces, start = [], 0
    for m in LINK.finditer(text):
        pieces.extend([escape(text[start:m.start()]), escape(m[2]) if current == m[1] else link(m[1], m[2])])
        start = m.end()
    return "".join(pieces) + escape(text[start:])


def plain(text):
    return LINK.sub(lambda m: m[2], text)


def load():
    for line in (ROOT / "index.md").read_text().splitlines():
        if not line.startswith("- "):
            continue
        m = re.fullmatch(r"- \[\[(" + SLUG + r")\]\] (.+)", line)
        if not m or m[1] in CATALOG:
            raise ValueError("Invalid or duplicate index entry: " + line)
        CATALOG[m[1]] = m[2]
    if HELD.intersection(CATALOG) or RESTORED - CATALOG.keys():
        raise ValueError("Public catalog does not match review decisions")
    for key, title in CATALOG.items():
        path = source_path(key)
        if path.resolve() != path:
            raise ValueError("Publication through symlinks is disabled")
        lines = path.read_text().splitlines()
        if lines[0] != "# " + title:
            raise ValueError("Title differs from catalog: " + key)
        parts, ids, refs, topics = [], set(), [], []
        for line in lines[1:]:
            if not line or line.startswith("## "):
                parts.append(line)
                continue
            match = POINT.fullmatch(line)
            if not match or match[3] in ids:
                raise ValueError(f"{key}: expected sourced sentence and unique point id: {line}")
            text, citations, pid = match.groups()
            if "[[" in plain(text) or "]]" in plain(text) or "[^" in text:
                raise ValueError(f"{key}: malformed link")
            ids.add(pid)
            numbers = []
            for ref in re.findall(r"\[\^([^\]]+)\]", citations):
                label, target = SOURCES[ref]
                if not label or (target and not target.startswith("https://")):
                    raise ValueError("Invalid source: " + ref)
                if ref not in refs:
                    refs.append(ref)
                numbers.append(refs.index(ref) + 1)
            for dest in dict.fromkeys(m[1] for m in LINK.finditer(text)):
                if dest not in CATALOG or key == dest:
                    raise ValueError(f"{key}: invalid target {dest}")
                if dest not in topics:
                    topics.append(dest)
                INCOMING[dest].append((key, pid, text))
            parts.append((pid, text, numbers))
        if len(ids) < 3 or not refs:
            raise ValueError("Incomplete article: " + key)
        ARTICLES[key] = parts, refs, topics


def recent(key):
    r = subprocess.run(["git", "log", "-n", "10", "--format=%h %as", "--", str(source_path(key).relative_to(ROOT)), "wiki/" + key + ".md"],
                       text=True, cwd=ROOT, check=False, capture_output=True)
    return [s.split() for s in r.stdout.splitlines() if re.fullmatch(r"[0-9a-f]+ \d{4}-\d\d-\d\d", s)]


def article(key, revisions, photos):
    parts, refs, topics = ARTICLES[key]
    body, paragraph, sentences = [sidebar(key, photos, CATALOG, link)], [], []
    headings = [part[3:] for part in parts if isinstance(part, str) and part]
    section = 0

    def flush():
        if paragraph:
            body.append("<p>" + " ".join(paragraph) + "</p>")
            paragraph.clear()

    for part in parts:
        if isinstance(part, str):
            flush()
            if part:
                if section == 0 and len(headings) >= 2:
                    entries = [(f"section-{i}", name) for i, name in enumerate(headings, 1)]
                    if len(photos.get(key, [])) > 1:
                        entries.append(("gallery", "Gallery"))
                    entries.extend([("connections", "In other articles"), ("references", "References")])
                    links = "".join(f'<li><a href="#{target}">{escape(name)}</a></li>' for target, name in entries)
                    body.append(f'<details class="toc" open><summary>Contents</summary><ol>{links}</ol></details>')
                section += 1
                body.append(f'<h2 id="section-{section}">{escape(part[3:])}</h2>')
            continue
        pid, text, nums = part
        if text.startswith("> "):
            flush()
            text = text[2:]
            cite = "".join(f'<a href="#ref-{n}" aria-label="Reference {n}">[{n}]</a>' for n in nums)
            credit = {
                ("writings/steins-gate", "company"): "Operation Frosh, as quoted in the Steins;Gate entry",
                ("writings/nostalgia-burnout-georgia-tech", "question"): "Excerpt from the February 2025 conversation",
                ("history/philmont-2019", "assessment"): "Opening of the Philmont account as quoted in Jackipedia",
                ("fitness/running-project-2021", "laps-note"): "Jack Luo, running notes, 2021",
                ("dreams/vending-machine-2023", "order"): "Vending Machine, 2023",
                ("dreams/roguelike-card-game", "descent"): "Roguelike Card Game",
                ("dreams/japanese-stores-phantom-friends", "presence"): "Japanese Stores and the Phantom Friends",
                ("dreams/great-america", "fragment"): "Great America, closing words",
                ("dreams/cloud-code-hierarchy", "sessions"): "Cloud Code Hierarchy, opening note",
                ("books/goodreads", "carnegie"): "Jack Luo, review of How to Win Friends and Influence People",
                ("writings/biggest-unsolved-question", "question"): "Jack Luo, The Biggest Unsolved Question",
                ("writings/vivarium", "first-line"): "Opening line of Vivarium, by Jack Luo",
                ("books/goodreads", "voice"): "Jack Luo, review of The Hard Thing About Hard Things",
                ("writings/mit-operation-frosh", "voice"): "Jack Luo, Operation Frosh",
                ("writings/walk-in-the-park", "quote"): "Jack Luo, Walk in the Park",
                ("interests/wikipedia-contributions", "quote"): "Jack Luo, description of his Wikipedia editing",
                ("dreams/vending-machine-dreams", "method"): "Jack Luo, Vending Machine Dreams",
            }.get((key, pid), "From the earlier Jackipedia entry")
            body.append(f'<blockquote class="original"><span id="p-{pid}" class="point">{safe_inline(text, key)}<sup>{cite}</sup></span><cite>{credit}</cite></blockquote>')
            sentences.append(plain(text))
            continue
        cite = "".join(f'<a href="#ref-{n}" aria-label="Reference {n}">[{n}]</a>' for n in nums)
        paragraph.append(f'<span id="p-{pid}" class="point">{safe_inline(text, key)}<sup>{cite}</sup></span>')
        sentences.append(plain(text))
    flush()
    if len(photos.get(key, [])) > 1:
        gallery = ''.join(figure(item) for item in photos[key][1:])
        body.append('<h2 id="gallery">Gallery</h2><div class="gallery">' + gallery + '</div>')
    if topics:
        body.append('<nav class="topics" aria-label="Linked topics"><b>Topics</b> ' + ' · '.join(link(d) for d in topics) + '</nav>')
    points = []
    seen = set(sentences)
    for src, pid, text in sorted(INCOMING[key], key=lambda row: (row[0].endswith("/index"), CATALOG[row[0]])):
        if plain(text) in seen:
            continue
        seen.add(plain(text))
        origin = link(src, CATALOG[src], "#p-" + pid)
        points.append(f'<li>{safe_inline(text, key)} <span class="origin">From {origin}</span></li>')
    if points:
        body.append('<h2 id="connections">In other articles</h2><ul class="connections">' + "".join(points[:6]) + "</ul>")
        if len(points) > 6:
            body.append(f'<details><summary>{len(points)-6} more passages</summary><ul class="connections">' + "".join(points[6:]) + "</ul></details>")
    body.append('<h2 id="references">References</h2><ol class="references">')
    for i, ref in enumerate(refs, 1):
        label, target = SOURCES[ref]
        display = f'<a href="{escape(target)}">{escape(label)}</a>' if target else escape(label)
        body.append(f'<li id="ref-{i}">{display}</li>')
    body.append('</ol><details id="page-history"><summary>Revision history</summary>')
    for sha, date in revisions:
        body.append(f'<p>{date} · <code>{sha}</code></p>')
    body.append('</details>')
    return ''.join(body), sentences, len(points)


def shell(title, html, nav, tab):
    return (TEMPLATE.replace("NAV_PLACEHOLDER", nav).replace("TRANSLATION_PLACEHOLDER", "")
            .replace("TABS_PLACEHOLDER", tab).replace("CONTENT_PLACEHOLDER", html)
            .replace("<title>Jackipedia</title>", "<title>" + escape(title) + " | Jackipedia</title>"))


def main():
    load()
    photos, copies = reviewed(ROOT, OUT, CATALOG)
    translations = json.loads((ROOT / "translations.json").read_text())
    if translations.keys() - CATALOG.keys():
        raise ValueError("Translation missing a canonical article")
    nav, directory = "", ""
    for section in dict.fromkeys(k.split("/")[0] for k in CATALOG):
        keys = sorted((k for k in CATALOG if k.startswith(section + "/")), key=CATALOG.get)
        nav += f'<div class="nav-heading">{section.title()}</div>' + "".join(link(k) for k in keys)
        directory += f'<section><h3>{section.title()}</h3><ul>' + "".join(f'<li>{link(k)}</li>' for k in keys) + '</ul></section>'
    if any(not INCOMING[k] for k in CATALOG):
        raise ValueError("Each article needs a contextual incoming link")
    files, search, changes = {}, [], []
    tab = '<a class="tab active" href="/index.html">Main page</a><a class="tab" href="/index.html#directory">All articles</a>'
    count = points = 0
    for k, title in CATALOG.items():
        revisions = recent(k)
        changes.extend((date, sha, k) for sha, date in revisions)
        body, sentences, n = article(k, revisions, photos)
        points += n
        count += len(sentences)
        tabs = '<a class="tab active" href="#article">Article</a>'
        if n:
            tabs += '<a class="tab" href="#connections">Connections</a>'
        tabs += '<a class="tab" href="#references">References</a><a class="tab" href="#page-history">History</a>'
        html = f'<article id="article"><h1>{escape(title)}</h1>{body}</article>'
        language_links = []
        for lang, (heading, *paras) in translations.get(k, {}).items():
            label = {"zh": "中文摘要", "ja": "日本語の要約"}[lang]
            translated = f'<h1>{escape(heading)}</h1>' + "".join(f"<p>{escape(t)}</p>" for t in paras)
            translated += '<p>' + link(k, "English") + ' · ' + link(k, "References", "#references") + '</p>'
            legacy = "projects/ces-2025" if k == "history/ces" else k
            dest = url(legacy + "." + lang)
            files[dest] = shell(heading, f'<article lang="{lang}">{translated}</article>', nav, tab)
            language_links.append(f'<a href="{dest}" lang="{lang}">{label}</a>')
        if language_links:
            html = html.replace("</h1>", "</h1>" + " · ".join(language_links), 1)
        files[url(k)] = shell(title, html, nav, tabs)
        search.append({"title": title, "url": url(k), "summary": sentences[0], "body": " ".join(sentences),
                           "cat": k.split("/")[0], "tags": ", ".join(CATALOG[t] for t in ARTICLES[k][2])})
    home = f"""<h1>Jackipedia</h1>
<p class="lead">An encyclopedia of {link('people/jack-luo', 'Jack Luo’s')} software, writing and creative work. Explore {len(search)} articles or follow a sentence to the subject it describes.</p>
<div class="front">
<section><h2>Featured article</h2>
<p>Why can a difficult game hold someone’s attention long after a much easier job has become tiresome?</p>
<p>In {link('philosophy/walk-in-the-park-framework','The Walk in the Park reflection')}, Luo looks for an answer in the way a player can see progress. In {link('interests/factorio','Factorio')}, a row of idle furnaces gives the player a choice. Follow the empty belt back to the mine or the full one to the machines that use the iron?</p>
<p><b>{link('philosophy/walk-in-the-park-framework','Read the full article')}</b></p></section>
<section><h2>From the photograph archive</h2>
{figure(photos['interests/city-skylines'][0])}
<p>Look closely at the top of the tower. What happens to a familiar landmark when one letter disappears?</p>
<p>{link('interests/city-skylines','City photography')} · {link('interests/wikimedia-commons','More photographs')}</p></section>
</div>
<h2>Where to start</h2>
<div class="routes">
<section><h3>What should an assistant remember?</h3><p>Start with {link('projects/rolo')}, a search for a forgotten name. Follow {link('concepts/agent-memory','agent memory')} to {link('projects/juno')}, where the thing worth remembering is how to do a job.</p></section>
<section><h3>What makes a street look empty?</h3><p>Compare the opening of {link('writings/limbinal')} with the Queensboro Bridge in {link('writings/vivarium')}. Follow the {link('interests/city-skylines','photographs')} into the music collection.</p></section>
<section><h3>Can you beat the train on foot?</h3><p>In {link('projects/t-run')}, a short run can change a day’s route through {link('history/boston')}. A timetable and a map give different answers to the same question.</p></section>
</div>
<h2>From the archive</h2>
<div class="routes">
<section><h3>Across a city</h3><p>Start with the {link('history/miami','Miami photographs')}, then take the {link('history/salem-bike-trip','bike ride to Facebook')} or follow a choir to {link('history/vienna-austria','Vienna')}.</p></section>
<section><h3>Scenes that come back</h3><p>A {link('dreams/vending-machine-2023','machine dispenses tags')}. Two years later, {link('dreams/vending-machine-dreams','the same kind of machine')} offers fireworks instead of food.</p></section>
<section><h3>From the bookshelf</h3><p>Compare {link('books/goodreads','short reviews')} with the {link('concepts/reading-list','wider reading list')}, including the books still open at the time.</p></section>
</div>
<h2 id="directory">All articles</h2><div class="directory">{directory}</div>"""
    files["/index.html"] = shell("Main page", home, nav, tab)
    history = "".join(f'<li>{date} · {link(k)} · <code>{sha}</code></li>' for date, sha, k in sorted(changes, reverse=True)[:200])
    files["/meta/history.html"] = shell("Recent changes", '<h1>Recent changes</h1><ul>'+history+'</ul>', nav, tab)
    log = subprocess.run(["pandoc","--from=markdown-raw_html","--to=html"], input=(ROOT/"log.md").read_text(), text=True, capture_output=True, check=True)
    files["/log.html"] = shell("Editorial log", log.stdout, nav, tab)
    files["/search.html"] = (ROOT / "search.html").read_text()
    # A preview uses the public lead and one approved image, never source Markdown.
    previews = {}
    for row in search:
        key = row["url"][6:-5]
        image = photos.get(key, [])
        previews[row["url"]] = {
            "title": row["title"], "summary": row["summary"].removeprefix("> "),
            "image": "/assets/photos/" + image[0]["file"] if image else None,
        }
    files["/previews.json"] = json.dumps(previews, ensure_ascii=False)
    files["/search-index.json"] = json.dumps(search, ensure_ascii=False)
    files["/random-articles.js"] = "var JACKIPEDIA_ARTICLES = " + json.dumps([a["url"] for a in search]) + ";\n"
    # Replace only known output from previous editions. No recursive deletion of the web root.
    for old in (ROOT/"retired.txt").read_text().splitlines():
        if not re.fullmatch(SLUG + r"(?:\.(zh|ja))?", old):
            raise ValueError("Unexpected legacy path")
        files.setdefault(url(old), '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Jackipedia</title><p>This entry is outside the current edition. <a href="/index.html">Browse Jackipedia</a></p>')
    for k in HELD:
        if 'name="robots" content="noindex"' not in files.get(url(k), ""):
            raise ValueError("Missing placeholder for held article")
    for route, doc in files.items():
        if re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|[\w.+-]+@[\w.-]+\.\w+|/raw/|notion\.so|\[\[", doc, re.IGNORECASE):
            raise ValueError("Publication check failed: " + route)
        if (OUT / route[1:]).resolve() != OUT / route[1:]:
            raise ValueError("Unexpected output symlink")
    for route, doc in files.items():
        target = OUT / route[1:]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(doc)
    for target, data in copies.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            with target.open("xb") as f:
                f.write(data)
    print(f"{len(copies)} reviewed original images")
    print(f"{len(search)} articles, {count} sourced passages, {points} reverse links, {len(files)} outputs in {OUT}")


if __name__ == "__main__":
    main()
