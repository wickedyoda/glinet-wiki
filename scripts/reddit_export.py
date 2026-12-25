#!/usr/bin/env python3
"""Generate Reddit-ready wiki pages from the site pages.

Reddit subreddit wikis are flat markdown pages served at
https://www.reddit.com/r/glinet/wiki/<slug>.  This script converts the
docsify pages in ../pages/*.md (and ../README.md) into
../reddit-wiki/*.md, rewriting relative links to Reddit wiki URLs and
stripping docsify-only markup.

Usage: python3 scripts/reddit_export.py [--check]
  --check   exit 1 if the generated files are out of date (do not write)
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_PAGES = ROOT / "pages"
OUT = ROOT / "reddit-wiki"
WIKI_URL = "https://www.reddit.com/r/glinet/wiki/"
WIKI_INDEX = WIKI_URL + "index"
WIKI_PAGES = WIKI_INDEX + "/pages/"

REL_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)#\s]+\.md)(#[^)\s]*)?\)")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->\n?", re.S)
TIP_RE = re.compile(r'<div class="tip">(.*?)</div>', re.S)


def convert(text: str) -> str:
    # docsify callout div -> blockquote
    text = TIP_RE.sub(lambda m: "> **Note:** " + " ".join(m.group(1).split()), text)
    # html comments (auto-block markers etc.)
    text = HTML_COMMENT_RE.sub("", text)
    # reddit-friendly label for the auto-updated block timestamp
    text = re.sub(
        r"_Updated ([^_\n]+) by `scripts/wiki\.py update` · threads from the last \d+ days matching wiki topics\._",
        r"_Recent community threads · updated \1_",
        text,
    )
    # relative .md links -> Reddit wiki URLs
    def relink(m):
        label, target, anchor = m.group(1), m.group(2), m.group(3) or ""
        if target.startswith("../") and target.endswith("README.md"):
            return f"[{label}]({WIKI_INDEX}{anchor})"
        slug = target.rsplit("/", 1)[-1][:-3]
        return f"[{label}]({WIKI_PAGES}{slug}{anchor})"

    text = REL_LINK_RE.sub(relink, text)
    # collapse stray blank runs
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def build():
    """Return {filename: content} for the generated Reddit pages."""
    files = {}
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    files["index.md"] = convert(readme)
    for p in sorted(SRC_PAGES.glob("*.md")):
        files[p.name] = convert(p.read_text(encoding="utf-8"))
    return files


INSTRUCTIONS = """# Reddit wiki export

These files are generated from the site pages by `scripts/reddit_export.py`
(do not edit by hand — edit `pages/*.md` and regenerate).

## How to push to the r/glinet wiki

The subreddit wiki lives at https://www.reddit.com/r/glinet/wiki/

1. As a moderator with `wiki` permissions open
   **https://www.reddit.com/r/glinet/wiki/create**.
2. Create a page for each topic file under `index/pages/`, using the file name
   without `.md` as the page name (e.g. `getting-started.md` -> page
   `index/pages/getting-started`), and paste the file content in the
   **Markdown** editor (not the Fancy Pants editor). `index.md` is the landing
   page `index` itself.
3. The index page links to the existing wiki pages (`index/helpful-links`,
   `index/glinet_social_media`, `index/kb/asking_for_help`) as well as to the
   topic pages, so keep those links when editing it.
4. Every page carries fixed `https://www.reddit.com/r/glinet/wiki/index/pages/<slug>`
   links, so the pages can be created in any order.

## Slug map

{smap}

## Launch post

`launch-post.md` holds a ready-to-paste submission for r/glinet
(title on the first line, body below).
"""


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    files = build()
    OUT.mkdir(exist_ok=True)
    if args.check:
        stale = []
        for name, content in files.items():
            p = OUT / name
            if not p.exists() or p.read_text(encoding="utf-8") != content:
                stale.append(name)
        if stale:
            print("reddit-wiki out of date:", ", ".join(stale))
            return 1
        print("reddit-wiki export is up to date.")
        return 0
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    smap = "\n".join(
        f"- `{name}` -> {WIKI_INDEX}" if name == "index.md" else f"- `{name}` -> {WIKI_PAGES}{name[:-3]}"
        for name in sorted(files)
    )
    (OUT / "README.md").write_text(
        INSTRUCTIONS.format(smap=smap).replace("{smap}", smap), encoding="utf-8"
    )
    print(f"wrote {len(files)} pages + README.md to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
