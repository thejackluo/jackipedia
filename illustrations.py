"""Only serve hand-reviewed, unchanged images from the original photo collection."""
import json
import re
from hashlib import sha256
from html import escape
from pathlib import Path

BOXES = {
    "books/agents-in-the-long-game": [("Authors", "Marjorie McShane, Sergei Nirenburg and Jesse English"),
        ("Subject", "Cognitive modeling"), ("Collection", "books/index")],
    "books/billion-dollar-whale": [("Authors", "Tom Wright and Bradley Hope"),
        ("Subject", "1MDB"), ("Collection", "books/index")],
    "books/life-30": [("Author", "Max Tegmark"),
        ("Subject", "Artificial intelligence"), ("Collection", "books/index")],
    "books/power-why-some-people": [("Author", "Jeffrey Pfeffer"),
        ("Subject", "Organizational behavior"), ("Collection", "books/index")],
    "books/the-courage-to-be-disliked": [("Authors", "Ichiro Kishimi and Fumitake Koga"),
        ("Subject", "Adlerian psychology"), ("Collection", "books/index")],
    "books/why-nations-fail": [("Authors", "Daron Acemoglu and James Robinson"),
        ("Subject", "Political economy"), ("Collection", "books/index")],
    "books/zero-to-one": [("Authors", "Peter Thiel with Blake Masters"),
        ("Subject", "Entrepreneurship"), ("Collection", "books/index")],
    "people/jack-luo": [("Field", "Computer science"), ("Education", "history/georgia-tech-era"),
                        ("Software", "projects/agent-school"), ("Writing", "concepts/writing-archive")],
    "projects/jackipedia": [("First edition", "April 2026"), ("Format", "Online encyclopedia"),
                            ("Author", "people/jack-luo")],
    "books/three-body-problem": [("Author", "Liu Cixin"), ("Translator", "Ken Liu (English)"),
                                 ("Series", "Remembrance of Earth’s Past"), ("Volume", "1")],
    "writings/philmont-2019": [("Genre", "Travel journal"), ("Place", "New Mexico"),
                                ("Year", "2019"), ("Duration", "12 days"), ("Distance", "65 miles")],
    "writings/limbinal": [("Author", "people/jack-luo"), ("Format", "Manga"),
                          ("Manuscript", "Limbinal (2023)"), ("Followed by", "writings/vivarium")],
}


def reviewed(root, out, catalog):
    photos = json.loads((root / "illustrations.json").read_text())
    if (photos.keys() | BOXES.keys()) - catalog.keys():
        raise ValueError("Illustration or infobox outside the public catalog")
    copies = {}
    for items in photos.values():
        for item in items:
            name = item["file"]
            if not re.fullmatch(r"(?:commons/)?[a-z0-9-]+\.(?:jpg|png)", name):
                raise ValueError("Invalid photo path")
            path = Path("assets/photos") / name
            src, dest = root / path, out / path
            if src.resolve() != src or dest.resolve() != dest or src == dest:
                raise ValueError("Unexpected asset path")
            data = src.read_bytes()
            magic = b"\xff\xd8\xff" if name.endswith(".jpg") else b"\x89PNG\r\n\x1a\n"
            if not data.startswith(magic) or sha256(data).hexdigest() != item["sha256"]:
                raise ValueError("Unreviewed image bytes for " + name)
            if dest.exists() and dest.read_bytes() != data:
                raise ValueError("Preserve existing asset and build in a fresh directory")
            if not all(item[k].strip() for k in ("caption", "alt")):
                raise ValueError("Missing caption or description")
            copies[dest] = data
    return photos, copies


def figure(item):
    name = item['file']
    src = '/assets/photos/' + name
    credit = ''
    if name.startswith("commons/"):
        credit = ('<small>Jack Luo · <a href="https://creativecommons.org/licenses/by-sa/4.0/">'
                  'CC BY-SA 4.0</a></small>')
    return (f'<figure class="thumb"><a class="enlarge" href="{src}" aria-label="Enlarge photograph">'
            f'<img loading="lazy" width="{int(item["width"])}" height="{int(item["height"])}" '
            f'src="{src}" alt="{escape(item["alt"])}"></a>'
            f'<figcaption>{escape(item["caption"])}{credit}</figcaption></figure>')


def sidebar(key, photos, catalog, link):
    images = photos.get(key, [])
    title = f'<strong>{escape(catalog[key])}</strong>' if key in BOXES else ''
    rows = []
    for field, value in BOXES.get(key, []):
        label = link(value) if "/" in value else escape(value)
        rows.append(f'<dt>{escape(field)}</dt><dd>{label}</dd>')
    details = '<dl>' + ''.join(rows) + '</dl>' if rows else ''
    image = figure(images[0]) if images else ''
    if not image and not rows:
        return ''
    return f'<aside class="infopanel">{title}{image}{details}</aside>'
