#!/usr/bin/env python3
"""Mirror project posts from rolanfonseca.com into this repo.

The website is the original. Each post becomes <slug>/README.md plus
<slug>/images/, in this format:

    # <title from <h1>>

    [Original post](<post URL>)

    <featured (hero) <img>, if the post has one>

    <body of <div class="entry">, unchanged except image paths>

Images under /wp-content/uploads/ that the hero or the body use (src and
href) are downloaded into images/ under their file names, the HTML points at
images/<name>, and srcset/sizes are removed. Nothing else in the HTML is
changed. The root README.md index is rebuilt from the folders, sorted by
title.

Only public pages are read (the WordPress REST API answers 401). The script
never commits or pushes: it writes the files and prints a summary, and you
review `git status` / `git diff` before committing.

Usage (run from anywhere; it works on the repo it sits in):

    python3 mirror.py list                  # posts on the site vs. the repo
    python3 mirror.py post <URL> [<URL>...] # mirror one or more posts
    python3 mirror.py sync                  # re-sync every post on the site
    python3 mirror.py sync --dry-run        # show what would change, write nothing
"""

import argparse
import hashlib
import html
import re
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SITE = "https://rolanfonseca.com"
PROJECTS = SITE + "/index.php/projects/"
REPO = Path(__file__).resolve().parent
UA = "Mozilla/5.0 (compatible; portfolio-mirror/1.0)"
UPLOAD_RE = re.compile(
    r"https?://(?:www\.)?rolanfonseca\.com/wp-content/uploads/[^\"'\s<>?#]+"
)
INDEX_HEAD = (
    "# Infrastructure Projects\n\n"
    "Copies of the project posts from [rolanfonseca.com](https://rolanfonseca.com/). "
    "The website is the original: [all projects](https://rolanfonseca.com/index.php/projects/).\n\n"
)


def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            return data if binary else data.decode("utf-8")
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(2)


# ---------------------------------------------------------------- listing

def post_urls():
    """Every post link on the projects page and its /page/N/ pages, in order."""
    post_re = re.compile(r'href="(https://rolanfonseca\.com/index\.php/projects/([^/"]+)/)"')
    urls, n = [], 1
    while True:
        page = PROJECTS if n == 1 else f"{PROJECTS}page/{n}/"
        try:
            text = fetch(page)
        except urllib.error.HTTPError as e:
            if e.code == 404 and n > 1:
                break
            raise
        new = [u for u, s in post_re.findall(text)
               if s not in ("page", "feed") and u not in urls]
        if not new:
            break
        urls.extend(new)
        n += 1
    return urls


def slug_of(url):
    return urllib.parse.urlparse(url).path.rstrip("/").split("/")[-1]


# ---------------------------------------------------------------- parsing

def matching_div_end(text, start):
    """Index of the </div> that closes the <div ...> opening at `start`."""
    depth = 0
    tag = re.compile(r"<(/?)div\b[^>]*>", re.I)
    for m in tag.finditer(text, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.start()
    raise ValueError("unclosed <div class=\"entry\">")


def parse_post(page):
    art = re.search(r"<article\b.*?</article>", page, re.S)
    if not art:
        raise ValueError("no <article>")
    art = art.group(0)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", art, re.S)
    if not h1:
        raise ValueError("no <h1>")
    title = h1.group(1).strip()
    hero = None
    fig = re.search(r'<figure class="entry__hero">\s*(<img\b[^>]*>)', art, re.S)
    if fig:
        hero = fig.group(1)
    m = re.search(r'<div class="entry">', art)
    if not m:
        raise ValueError('no <div class="entry">')
    body = art[m.end():matching_div_end(art, m.start())].strip()
    return title, hero, body


def localize(fragment, images):
    """Point upload URLs at images/<name>; drop srcset/sizes. Fills `images`."""
    fragment = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", fragment)

    def repl(m):  # the query string (e.g. WordPress's ?_=1 on audio) is dropped
        url = html.unescape(m.group(1))
        name = urllib.parse.unquote(urllib.parse.urlparse(url).path.split("/")[-1])
        prev = images.setdefault(name, url)
        if prev != url:
            raise ValueError(f"two different images named {name}: {prev} / {url}")
        return "images/" + name

    return re.sub(r'(?<=(?:src|ref)=")(' + UPLOAD_RE.pattern + r')(?:[?#][^"]*)?', repl, fragment)


def build(url, dest):
    """Write <dest>/README.md and <dest>/images/. Returns the title."""
    title, hero, body = parse_post(fetch(url))
    images = {}
    parts = [f"# {title}", f"[Original post]({url})"]
    if hero:
        parts.append(localize(hero, images))
    parts.append(localize(body, images))
    dest.mkdir(parents=True)
    (dest / "README.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    if images:
        (dest / "images").mkdir()
    for name, img_url in images.items():
        data = fetch(img_url, binary=True)
        if not data:
            raise ValueError(f"empty image {img_url}")
        (dest / "images" / name).write_bytes(data)
    return title


# ---------------------------------------------------------------- compare/apply

def tree(folder):
    if not folder.exists():
        return {}
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*") if p.is_file()}


def diff(old, new):
    a, b = tree(old), tree(new)
    added = sorted(set(b) - set(a))
    removed = sorted(set(a) - set(b))
    changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    return added, removed, changed


def mirror(urls, dry_run):
    results = []  # (slug, status, detail)
    with tempfile.TemporaryDirectory() as tmp:
        for url in urls:
            slug = slug_of(url)
            staged = Path(tmp) / slug
            try:
                build(url, staged)
            except Exception as e:  # report and go on with the other posts
                results.append((slug, "FAILED", str(e)))
                continue
            target = REPO / slug
            added, removed, changed = diff(target, staged)
            if not target.exists():
                status, detail = "new", f"{len(added)} files"
            elif added or removed or changed:
                status = "updated"
                detail = "; ".join(
                    f"{label}: {', '.join(files)}"
                    for label, files in (("added", added), ("changed", changed), ("removed", removed))
                    if files)
            else:
                status, detail = "unchanged", ""
            if status in ("new", "updated") and not dry_run:
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(staged, target)
            results.append((slug, status, detail))
    return results


def index_text():
    entries = []
    for readme in REPO.glob("*/README.md"):
        first = readme.read_text(encoding="utf-8").split("\n", 1)[0]
        if first.startswith("# "):
            entries.append((first[2:], readme.parent.name))
    entries.sort(key=lambda e: e[0].lower())
    return INDEX_HEAD + "".join(f"- [{t}]({s}/README.md)\n" for t, s in entries)


def write_index(dry_run):
    path = REPO / "README.md"
    new = index_text()
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if new == old:
        return "unchanged"
    if not dry_run:
        path.write_text(new, encoding="utf-8")
    return "updated"


def summary(results, index_status, dry_run, site_slugs=None):
    print()
    print("DRY RUN: nothing written" if dry_run else "Written to the working tree (not committed)")
    for status in ("new", "updated", "FAILED", "unchanged"):
        rows = [r for r in results if r[1] == status]
        if not rows:
            continue
        print(f"\n{status} ({len(rows)}):")
        for slug, _, detail in rows:
            print(f"  {slug}" + (f"  [{detail}]" if detail else ""))
    if site_slugs is not None:
        orphans = sorted(p.parent.name for p in REPO.glob("*/README.md")
                         if p.parent.name not in site_slugs)
        if orphans:
            print("\nIn the repo but not on the site (left alone; delete by hand if wanted):")
            for s in orphans:
                print(f"  {s}")
    print(f"\nREADME.md index: {index_status}")
    print("\nNext: review `git status` and `git diff`, then commit and push.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    p = sub.add_parser("post")
    p.add_argument("urls", nargs="+")
    p.add_argument("--dry-run", action="store_true")
    s = sub.add_parser("sync")
    s.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.cmd == "list":
        urls = post_urls()
        on_site = {slug_of(u) for u in urls}
        in_repo = {p.parent.name for p in REPO.glob("*/README.md")}
        print(f"{len(urls)} posts on the site")
        for u in urls:
            print(("  in repo  " if slug_of(u) in in_repo else "  MISSING  ") + u)
        for s in sorted(in_repo - on_site):
            print(f"  not on site: {s}")
        return

    if args.cmd == "post":
        for u in args.urls:
            if not u.startswith(PROJECTS):
                sys.exit(f"not a project post URL: {u}")
        urls = [u if u.endswith("/") else u + "/" for u in args.urls]
        results = mirror(urls, args.dry_run)
        summary(results, write_index(args.dry_run), args.dry_run)
    else:
        urls = post_urls()
        print(f"{len(urls)} posts on the site")
        results = mirror(urls, args.dry_run)
        summary(results, write_index(args.dry_run), args.dry_run, {slug_of(u) for u in urls})

    if any(r[1] == "FAILED" for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
