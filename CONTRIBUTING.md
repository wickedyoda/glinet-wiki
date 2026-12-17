# Contributing

Thanks for wanting to improve the GL.iNet & r/GlInet wiki.

## How to contribute

1. Open an issue describing a correction, an outdated page, or a new page you want to add.
2. Or fork the repository, make the change on a branch, and open a pull request.

## House rules

- **Cite your source.** Every factual claim should link to an official GL.iNet docs page or a specific community thread (Reddit permalink or forum.gl-inet.com topic). If the docs do not cover something, say so rather than filling the gap.
- **Keep the source classes distinct.** Official documentation is authoritative. Community posts are labelled as community reports ("users on r/GlInet report…") and linked to the post.
- **Match the page structure.** One H1 title, a short intro paragraph, `##` thematic sections, and a `## Sources` list at the end.
- **Respect version qualifiers.** Firmware UI text changes between releases; if a docs page applies to a firmware range, keep that qualifier in the text.
- **No secrets.** Do not publish device serial numbers, e-mail addresses, VPN keys, Wi-Fi credentials or other personal data.
- **No marketing tone.** Neutral, practical, second person for instructions.

## Maintenance tooling

`scripts/wiki.py` is the maintenance tool (Python 3 standard library only):

```bash
python3 scripts/wiki.py verify            # structure + link checks (what CI runs)
python3 scripts/wiki.py verify --live     # also HTTP-checks every external URL
python3 scripts/wiki.py query "flint 3 wireguard" --source all
python3 scripts/wiki.py update            # dry run: docs freshness, dead links, recent threads
python3 scripts/wiki.py update --write    # apply redirect fixes and refresh recent threads
```

`verify` runs in CI on every pull request and on pushes to `main`, and is a required check for merging.

## Reddit wiki export

`reddit-wiki/` holds Reddit-ready copies of every page (flat markdown, links
rewritten to `https://www.reddit.com/r/GlInet/wiki/<slug>`, docsify markup
stripped) plus `launch-post.md`. Regenerate after editing pages:

```bash
python3 scripts/reddit_export.py
```

`verify` fails if the export is out of date. See `reddit-wiki/README.md` for the
slug map and how to create the pages in the subreddit wiki.

## Local preview

The wiki is plain Markdown rendered by [docsify](https://docsify.js.org/) on GitHub Pages. Open `index.html` through any static file server, or just read the Markdown files directly in the repository.
