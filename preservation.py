"""Editor-only recovery and work list. Never write these results to the site."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGINAL = "fa98f84c43f6a3a3fbab5e928d409234453bb7da"


def git(*args):
    p = subprocess.run(["git", *args], cwd=ROOT, check=False, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit("Original revision unavailable. Use a full checkout with history.")
    return p.stdout


def inventory():
    all_pages = {p.relative_to(ROOT / "wiki").as_posix()[:-3] for p in (ROOT / "wiki").rglob("*.md")}
    public = set(re.findall(r"^- \[\[([^\]]+)\]\]", (ROOT / "index.md").read_text(), re.MULTILINE))
    legacy = set((ROOT / "retired.txt").read_text().splitlines())
    parked = all_pages - public
    return all_pages, public, legacy, parked


def audit():
    pages, public, legacy, parked = inventory()
    listing = git("ls-tree", "-rz", "--name-only", ORIGINAL, "--", "wiki", "assets")
    paths = listing.rstrip("\0").split("\0")
    missing = [name for name in paths if not (ROOT / name).is_file() or (ROOT / name).is_symlink()]
    changed = git("diff", "--no-renames", "--name-only", "-z", ORIGINAL, "--", "assets").split("\0")
    altered = sorted(set(changed).intersection(paths))
    old_pages = [name for name in paths if name.startswith("wiki/") and name.endswith(".md")]
    originals = {name: git("show", ORIGINAL + ":" + name) for name in old_pages}
    photos = re.findall(r"/assets/photos/[\w./-]+", "\n".join(originals.values()))
    for key in public:
        name = "wiki/" + key + ".md"
        source = ROOT / "reviewed" / (key + ".md")
        for line in (source if source.is_file() else ROOT / name).read_text().splitlines():
            if line.startswith("> ") and line[2:].split(" [^")[0] not in originals.get(name, ""):
                raise SystemExit("Check excerpt against original in " + name)
    print(len(old_pages), "archived pages,", len(photos), "placements,", len(set(photos)), "photo paths")
    print(len(pages), "current sources,", len(public), "published English articles,", len(parked), "other sources")
    untracked = parked - legacy
    if untracked:
        print("New hidden drafts without historical URLs", len(untracked))
    if missing or altered:
        raise SystemExit(f"Missing originals {missing}, altered assets {altered}")
    if len(old_pages) != 144 or len(photos) != 131:
        raise SystemExit("Check that the full archive is available.")


def queue():
    _, public, _, parked = inventory()
    decisions = {r["key"]: r for r in json.loads((ROOT / "review-73.json").read_text())}
    for key in sorted(parked):
        if key in decisions:
            print(key, decisions[key]["decision"], decisions[key]["note"])
            continue
        if key.endswith((".zh", ".ja")):
            task = "Compare with the current article and review the translation."
        elif key.startswith(("dreams/", "people/", "fitness/")):
            task = "Hold for privacy review. Do not publish by default."
        elif key.startswith("writings/"):
            task = "Find the public text. Preserve a distinctive passage and check attribution."
        else:
            task = "Verify the subject and public sources. Expand a stub or check its redirect."
        print(f"{key}    {task}")
    print("Current articles with short bodies to expand")
    for key in sorted(public):
        path = ROOT / "reviewed" / (key + ".md")
        page = (path if path.is_file() else ROOT / "wiki" / (key + ".md")).read_text()
        if page.count("<!-- ") < 5:
            print(key, "   Add one concrete example and an incoming sentence from a related article.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--queue", action="store_true")
    choice.add_argument("--original", metavar="SECTION/SLUG")
    choice.add_argument("--photos", action="store_true")
    args = parser.parse_args()
    if args.queue:
        queue()
    elif args.original:
        if not re.fullmatch(r"[a-z0-9-]+/[a-z0-9-]+(?:\.(?:zh|ja))?", args.original):
            parser.error("Use a section and slug")
        print(git("show", ORIGINAL + ":wiki/" + args.original + ".md"), end="")
    elif args.photos:
        reviewed = {item['file'] for batch in json.loads((ROOT / "illustrations.json").read_text()).values()
                    for item in batch}
        for line in git("grep", "-hoE", "/assets/photos/[a-zA-Z0-9._/-]+", ORIGINAL, "--", "wiki").splitlines():
            name = line.removeprefix("/assets/photos/")
            state = "reviewed" if name in reviewed else "hold"
            if not (ROOT / line[1:]).is_file():
                state = "missing"
            print(state, name)
    else:
        audit()


if __name__ == "__main__":
    main()
