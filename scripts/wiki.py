#!/usr/bin/env python3
"""GL.iNet & r/glinet wiki maintenance tool.

Subcommands
-----------
verify   Structure and link validation of the wiki markdown (offline, CI-safe).
         Add --live to HTTP-check every external URL (404/410 fail, blocked/5xx warn).
query    Search the three source collections live: official docs, r/glinet, forum.gl-inet.com.
update   Refresh what can be refreshed mechanically:
           - flag docs URLs that are no longer in the live docs search indexes
           - rewrite same-host 301 redirects found by a live link check (with --write)
           - regenerate the "Recent community threads" block in pages/support.md (with --write)

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "pages"
UA = "Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0 glinet-wiki-tool"

DOC_SITES = {
    "router-4": ("https://docs.gl-inet.com/router/en/4/",
                 "https://docs.gl-inet.com/router/en/4/search/search_index.json"),
    "router-3": ("https://docs.gl-inet.com/router/en/3/",
                 "https://docs.gl-inet.com/router/en/3/search/search_index.json"),
    "kvm": ("https://docs.gl-inet.com/kvm/en/",
            "https://docs.gl-inet.com/kvm/en/search/search_index.json"),
}

ALLOWED_HOSTS = {
    "docs.gl-inet.com", "dl.gl-inet.com",
    "reddit.com", "www.reddit.com", "old.reddit.com",
    "forum.gl-inet.com",
    "github.com", "www.github.com",
    "gl-inet.com", "www.gl-inet.com",
    "goodcloud.xyz", "www.goodcloud.xyz",
    "creativecommons.org",
    "docsify.js.org",
    "arctic-shift.photon-reddit.com",
    "wickedyoda.github.io",
    "tailscale.com", "www.tailscale.com",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME)\b|lorem ipsum|\[(link|insert|url|todo)\]", re.I)

RECENT_START = "<!-- auto:recent-threads:start -->"
RECENT_END = "<!-- auto:recent-threads:end -->"
RECENT_FILE = PAGES_DIR / "support.md"

RELEVANCE_TERMS = [
    "flint", "beryl", "slate", "mudi", "opal", "spitz", "puli", "brume", "comet",
    "gl-mt", "gl-be", "gl-ax", "gl-axt", "gl-x", "gl-e", "gl-sft", "velica",
    "kvm", "firmware", "vpn", "wireguard", "openvpn", "tailscale", "zerotier",
    "adguard", "dns", "wi-fi", "wifi", "repeater", "tethering", "cellular",
    "sim", "esim", "sms", "samba", "smb", "smb", "ddns", "ipv6", "goodcloud",
    "luci", "ssh", "reset", "uboot", "u-boot", "firmware 4.", "4.11", "4.12",
]

MODELS_PATTERN = re.compile(r"GL-[A-Z0-9-]+|Flint \d|Beryl|Slate \w*|Mudi|Opal|Spitz|Puli|Brume|Comet", re.I)


# --------------------------------------------------------------------------- helpers

def md_files():
    files = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "_sidebar.md"]
    files += sorted(PAGES_DIR.glob("*.md"))
    return [f for f in files if f.exists()]


def fetch(url: str, timeout: int = 30, method: str = "GET"):
    retryable = (422, 429, 500, 502, 503, 504)
    last_exc = None
    for attempt in range(4):
        req = urllib.request.Request(url, headers={"User-Agent": UA}, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read() if method == "GET" else b""
                return r.status, r.geturl(), body
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code not in retryable:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:  # noqa: PERF203
            last_exc = exc
        time.sleep(8 * (attempt + 1))
    raise last_exc  # type: ignore[misc]


def fetch_json(url: str, timeout: int = 30):
    _, _, body = fetch(url, timeout=timeout)
    return json.loads(body)


def strip_html(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"&[a-z]+;", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def load_doc_indexes():
    """Return {site: {normalized_url: {'title':..., 'text':...}}}."""
    out = {}
    for key, (base, index_url) in DOC_SITES.items():
        try:
            data = fetch_json(index_url, timeout=60)
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] could not fetch {index_url}: {exc}", file=sys.stderr)
            continue
        pages = {}
        for d in data.get("docs", []):
            loc = (d.get("location") or "").split("#", 1)[0]
            url = base + loc
            if not url.endswith("/") and not Path(url).suffix:
                url += "/"
            if url not in pages:
                pages[url] = {"title": d.get("title", ""), "text": strip_html(d.get("text", ""))}
        for url in (base,):
            pages.setdefault(url, {"title": "index", "text": ""})
        out[key] = pages
    return out


def norm_docs_url(u: str) -> str:
    return u if u.endswith("/") else u + "/"


# --------------------------------------------------------------------------- verify

def verify_links(path: Path):
    """Return (problems, allowed_links)."""
    text = path.read_text(encoding="utf-8")
    problems, links = [], []
    for m in LINK_RE.finditer(text):
        target = m.group(1)
        if target.startswith("#") or target.startswith("mailto:"):
            continue
        if "://" not in target:
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                problems.append(f"{path.relative_to(ROOT)}: relative link does not resolve: {target}")
            continue
        if not re.match(r"^https?://", target):
            problems.append(f"{path.relative_to(ROOT)}: link is not http(s): {target}")
            continue
        links.append(target)
        host = urllib.parse.urlparse(target).netloc.lower()
        if host not in ALLOWED_HOSTS:
            problems.append(f"{path.relative_to(ROOT)}: host not allowed: {target}")
            continue
        if host in ("reddit.com", "www.reddit.com", "old.reddit.com") and "/r/glinet" not in target.lower():
            problems.append(f"{path.relative_to(ROOT)}: reddit link outside r/glinet: {target}")
        if host == "forum.gl-inet.com":
            p = urllib.parse.urlparse(target).path
            if p not in ("", "/") and not re.match(r"^/t/[^/]+/\d+/?(?:\d+)?$", p) and not re.match(r"^/t/\d+/?(?:\d+)?$", p):
                problems.append(f"{path.relative_to(ROOT)}: unexpected forum URL shape: {target}")
    return problems, links


def headings_1(text: str):
    """Level-1 markdown headings, ignoring lines inside fenced code blocks."""
    out = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^# .+$", line):
            out.append(line)
    return out


def cmd_verify(args) -> int:
    problems, all_links = [], set()
    page_files = sorted(PAGES_DIR.glob("*.md"))

    for f in md_files():
        rel = f.relative_to(ROOT).as_posix()
        text = f.read_text(encoding="utf-8")

        if rel == "_sidebar.md":
            # sidebar: every listed target must exist and every page must be listed
            targets = set(re.findall(r"\]\(([^)]+\.md)\)", text))
            for t in targets:
                if not (ROOT / t).exists():
                    problems.append(f"_sidebar.md: missing target {t}")
            for pf in page_files:
                t = pf.relative_to(ROOT).as_posix()
                if t not in targets:
                    problems.append(f"_sidebar.md: page not linked: {t}")
            continue

        h1 = headings_1(text)
        if len(h1) != 1:
            problems.append(f"{rel}: expected exactly one H1, found {len(h1)}")
        if rel.startswith("pages/") and rel != "pages/sources.md":
            if "## Sources" not in text:
                problems.append(f"{rel}: missing '## Sources' section")
        if re.search(r"\bin this evidence set\b|\bevidence pack\b", text, re.I):
            problems.append(f"{rel}: leaked drafting language ('evidence set'/'evidence pack')")
        if PLACEHOLDER_RE.search(text):
            problems.append(f"{rel}: placeholder text found")

        p, links = verify_links(f)
        problems += p
        all_links.update(links)

    # reddit-wiki export must be up to date and link-clean
    export_dir = ROOT / "reddit-wiki"
    if export_dir.exists():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import reddit_export  # noqa: PLC0415
        expected = reddit_export.build()
        for name, content in expected.items():
            p = export_dir / name
            if not p.exists():
                problems.append(f"reddit-wiki: missing generated page {name}")
            elif p.read_text(encoding="utf-8") != content:
                problems.append(f"reddit-wiki/{name}: out of date (run scripts/reddit_export.py)")
        for p in sorted(export_dir.glob("*.md")):
            text = p.read_text(encoding="utf-8")
            for mm in LINK_RE.finditer(text):
                t = mm.group(1)
                if t.endswith(".md") and "://" not in t:
                    problems.append(f"reddit-wiki/{p.name}: relative .md link left: {t}")
            for pp in verify_links(p)[0]:
                problems.append(f"reddit-wiki/{p.name}: {pp}")
        idx_text = (export_dir / "index.md").read_text(encoding="utf-8") if (export_dir / "index.md").exists() else ""
        for name in expected:
            if name == "index.md":
                continue
            if f"/wiki/index/pages/{name[:-3]}" not in idx_text and f"/wiki/index/{name[:-3]}" not in idx_text and f"/wiki/{name[:-3]}" not in idx_text:
                problems.append(f"reddit-wiki/index.md: does not link {name[:-3]}")

    # README must link every topic page
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for pf in page_files:
        if pf.name == "sources.md":
            continue
        rel_to_readme = f"pages/{pf.name}"
        if rel_to_readme not in readme:
            problems.append(f"README.md: does not link {rel_to_readme}")

    live_report = []
    if args.live:
        urls = sorted(all_links)
        print(f"Checking {len(urls)} external URLs (live) ...", flush=True)
        live_report = check_live(urls)
        for u, status, final in live_report:
            if status is None:
                problems.append(f"live check failed (network/timeout): {u}")
            elif status in (404, 410):
                problems.append(f"live check {status}: {u}")
            elif status >= 400 or status == 0:
                print(f"[warn] live check {status}: {u} (blocked/unknown — not a failure)", file=sys.stderr)

    print(f"Checked {len(md_files())} markdown files, {len(all_links)} external links.")
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print("All wiki checks passed.")
    return 0


def check_live(urls, workers: int = 8, timeout: int = 25):
    def one(u):
        try:
            status, final, _ = fetch(u, timeout=timeout)
            return (u, status, final)
        except urllib.error.HTTPError as e:
            return (u, e.code, u)
        except Exception:  # noqa: BLE001
            return (u, None, u)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, urls):
            results.append(r)
    return results


# --------------------------------------------------------------------------- query

def cmd_query(args) -> int:
    terms = [t.lower() for t in args.terms]
    sources = {args.source} if args.source != "all" else {"docs", "reddit", "forum"}
    hits = []

    if "docs" in sources:
        indexes = load_doc_indexes()
        scored = {}
        for key, pages in indexes.items():
            for url, d in pages.items():
                hay_title = d["title"].lower()
                hay = (d["title"] + " " + d["text"]).lower()
                if not all(t in hay for t in terms):
                    continue
                score = sum(3 * hay_title.count(t) + hay.count(t) for t in terms)
                scored[url] = (score, key, d["title"], d["text"])
        for url, (score, key, title, text) in sorted(scored.items(), key=lambda kv: -kv[1][0])[: args.limit]:
            snippet = ""
            t0 = terms[0]
            pos = text.lower().find(t0)
            if pos >= 0:
                snippet = text[max(0, pos - 60): pos + 140]
            hits.append((score, "docs", key, title, url, snippet))

    if "reddit" in sources:
        limit = args.limit
        params = {"subreddit": "glinet", "limit": 100, "sort": "desc"}
        if args.days:
            params["after"] = int(time.time() - args.days * 86400)
        url = "https://arctic-shift.photon-reddit.com/api/posts/search?" + urllib.parse.urlencode(params)
        try:
            data = fetch_json(url, timeout=60).get("data", [])
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] reddit query failed: {exc}", file=sys.stderr)
            data = []
        matched = []
        for p in data:
            hay = ((p.get("title") or "") + " " + (p.get("selftext") or "")).lower()
            if all(t in hay for t in terms):
                matched.append(p)
        matched.sort(key=lambda p: -((p.get("score") or 0) + (p.get("num_comments") or 0)))
        for p in matched[:limit]:
            date = datetime.datetime.fromtimestamp(p["created_utc"], datetime.UTC).strftime("%Y-%m-%d")
            title = (p.get("title") or "").strip()
            link = "https://www.reddit.com" + ("/r/glinet" if not (p.get("permalink") or "").startswith("/r/glinet") else "") + (p.get("permalink") or "")
            hits.append((p.get("score", 0), "reddit", f"{date} · {p.get('num_comments', 0)} comments", title, link, ""))

    if "forum" in sources:
        q = " ".join(args.terms)
        url = "https://forum.gl-inet.com/search.json?" + urllib.parse.urlencode({"q": q})
        try:
            data = fetch_json(url, timeout=60)
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] forum query failed: {exc}", file=sys.stderr)
            data = {}
        cutoff = time.time() - args.days * 86400 if args.days else 0
        topics = data.get("topics", [])
        for t in topics[: args.limit * 2]:
            created = (t.get("created_at") or "")[:10]
            if cutoff:
                try:
                    ts = datetime.datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).timestamp()
                    if ts < cutoff:
                        continue
                except Exception:  # noqa: BLE001
                    pass
            link = f"https://forum.gl-inet.com/t/{t.get('slug')}/{t.get('id')}"
            hits.append((t.get("posts_count") or 0, "forum", f"{created} · {t.get('posts_count', 0)} posts", t.get("title", ""), link, ""))

    hits.sort(key=lambda h: -h[0])
    if args.json:
        print(json.dumps([
            {"source": h[1], "meta": h[2], "title": h[3], "url": h[4], "snippet": h[5]} for h in hits
        ], indent=2))
        return 0
    if not hits:
        print("No matches.")
        return 0
    for _, src, meta, title, link, snippet in hits[: args.limit * (3 if args.source == "all" else 1)]:
        print(f"[{src}] {title}\n    {meta}\n    {link}")
        if snippet:
            print(f"    ...{snippet}...")
    return 0


# --------------------------------------------------------------------------- update

def collect_wiki_urls():
    urls = set()
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        for m in LINK_RE.finditer(text):
            if m.group(1).startswith("http"):
                urls.add(m.group(1))
    return sorted(urls)


def recent_threads(days: int, limit: int):
    items = []
    params = {"subreddit": "glinet", "limit": 100, "sort": "desc",
              "after": int(time.time() - days * 86400)}
    try:
        data = fetch_json("https://arctic-shift.photon-reddit.com/api/posts/search?" + urllib.parse.urlencode(params), timeout=60).get("data", [])
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] reddit recent query failed: {exc}", file=sys.stderr)
        data = []
    for p in data:
        title = (p.get("title") or "").strip()
        if not title or not any(w in title.lower() for w in RELEVANCE_TERMS):
            continue
        date = datetime.datetime.fromtimestamp(p["created_utc"], datetime.UTC).strftime("%Y-%m-%d")
        perm = p.get("permalink") or ""
        link = "https://www.reddit.com" + perm
        items.append({"date": date, "source": "r/glinet", "title": title, "url": link,
                      "meta": f"{p.get('num_comments', 0)} comment" + ("" if p.get("num_comments") == 1 else "s"),
                      "rank": (p.get("num_comments") or 0) + (p.get("score") or 0)})
    try:
        data = fetch_json("https://forum.gl-inet.com/latest.json", timeout=60)
        for t in data.get("topic_list", {}).get("topics", []):
            title = (t.get("title") or "").strip()
            if not any(w in title.lower() for w in RELEVANCE_TERMS):
                continue
            date = (t.get("created_at") or "")[:10]
            if not date:
                continue
            try:
                ts = datetime.datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).timestamp()
                if ts < time.time() - days * 86400:
                    continue
            except Exception:  # noqa: BLE001
                pass
            items.append({"date": date, "source": "forum", "title": title,
                          "url": f"https://forum.gl-inet.com/t/{t.get('slug')}/{t.get('id')}",
                          "meta": f"{t.get('posts_count', 0)} post" + ("" if t.get("posts_count") == 1 else "s"),
                          "rank": (t.get("posts_count") or 0) * 2 + (t.get("like_count") or 0)})
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] forum latest query failed: {exc}", file=sys.stderr)
    # de-duplicate, newest first with engagement tiebreak
    seen, out = set(), []
    for it in sorted(items, key=lambda x: (x["date"], x["rank"]), reverse=True):
        if it["url"] in seen:
            continue
        seen.add(it["url"])
        out.append(it)
    return out[:limit]


def render_recent_block(items, days):
    now = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M UTC")
    lines = [RECENT_START,
             f"_Updated {now} by `scripts/wiki.py update` · threads from the last {days} days matching wiki topics._", ""]
    if not items:
        lines.append("_No matching threads found in the window._")
    for it in items:
        title = it["title"].replace("|", "/").replace("[", "(").replace("]", ")")
        lines.append(f"- {it['date']} — [{title}]({it['url']}) — {it['source']}, {it['meta']}")
    lines.append(RECENT_END)
    return "\n".join(lines)


def cmd_update(args) -> int:
    write = args.write
    changed = []

    # 1. docs URL freshness against the live docs search indexes
    indexes = load_doc_indexes()
    valid_docs = set()
    for pages in indexes.values():
        valid_docs.update(norm_docs_url(u) for u in pages)
    wiki_urls = collect_wiki_urls()
    wiki_docs = [u for u in wiki_urls if u.startswith("https://docs.gl-inet.com/")]
    stale = [u for u in wiki_docs if norm_docs_url(u) not in valid_docs] if valid_docs else []
    print(f"docs URLs in wiki: {len(wiki_docs)}; live docs pages indexed: {len(valid_docs)}")
    if not valid_docs:
        print("[warn] docs indexes unreachable — skipped freshness check", file=sys.stderr)
    elif stale:
        print(f"[stale] docs URLs not found in live search indexes ({len(stale)}):")
        for u in stale:
            print("   ", u)
    else:
        print("All docs URLs are present in the live docs indexes.")

    # 2. live check for redirects and dead links
    print(f"Live-checking {len(wiki_urls)} external URLs ...", flush=True)
    report = check_live(wiki_urls)
    replacements, dead = {}, []
    for u, status, final in report:
        if status in (404, 410):
            dead.append((u, status))
        elif status and final and final.rstrip("/") != u.rstrip("/") and urllib.parse.urlparse(final).netloc == urllib.parse.urlparse(u).netloc:
            replacements[u] = final
    if dead:
        print("[dead] links returning 404/410 (fix by hand):")
        for u, s in dead:
            print(f"   {s} {u}")
    if replacements:
        print(f"[redirect] same-host redirects ({len(replacements)}):")
        for old, new in replacements.items():
            print(f"   {old} -> {new}")
        if write:
            for f in md_files():
                text = f.read_text(encoding="utf-8")
                new_text = text
                for old, new in replacements.items():
                    new_text = new_text.replace(old, new)
                if new_text != text:
                    f.write_text(new_text, encoding="utf-8")
                    changed.append(f"rewrote redirects in {f.relative_to(ROOT)}")

    # 3. recent community threads block in pages/support.md
    block = render_recent_block(recent_threads(args.days, args.limit), args.days)
    if RECENT_FILE.exists():
        text = RECENT_FILE.read_text(encoding="utf-8")
        if RECENT_START in text and RECENT_END in text:
            pre = text.split(RECENT_START)[0]
            post = text.split(RECENT_END, 1)[1]
            new_text = pre + block + post
            if new_text != text:
                if write:
                    RECENT_FILE.write_text(new_text, encoding="utf-8")
                    changed.append("regenerated recent-threads block in pages/support.md")
                else:
                    print("[dry-run] would regenerate the recent-threads block in pages/support.md")
        else:
            print("[warn] markers for the auto block are missing in pages/support.md", file=sys.stderr)
    else:
        print("[warn] pages/support.md not found", file=sys.stderr)

    if changed:
        print("\nWritten:")
        for c in changed:
            print(" -", c)
        print("Review with `git diff`, then run `python3 scripts/wiki.py verify`.")
    elif not write:
        print("\nDry run only — re-run with --write to apply.")
    return 0


# --------------------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="GL.iNet & r/glinet wiki maintenance tool")
    sub = ap.add_subparsers(dest="cmd", required=True)

    v = sub.add_parser("verify", help="validate structure and links")
    v.add_argument("--live", action="store_true", help="HTTP-check every external URL (404/410 fail, others warn)")
    v.set_defaults(func=cmd_verify)

    q = sub.add_parser("query", help="search docs, r/glinet and forum.gl-inet.com")
    q.add_argument("terms", nargs="+")
    q.add_argument("--source", choices=["all", "docs", "reddit", "forum"], default="all")
    q.add_argument("--limit", type=int, default=8)
    q.add_argument("--days", type=int, default=365, help="look-back window for reddit/forum (0 = any age)")
    q.add_argument("--json", action="store_true")
    q.set_defaults(func=cmd_query)

    u = sub.add_parser("update", help="check docs freshness, fix redirects, refresh recent threads")
    u.add_argument("--write", action="store_true", help="apply changes (default: dry run)")
    u.add_argument("--days", type=int, default=30)
    u.add_argument("--limit", type=int, default=10)
    u.set_defaults(func=cmd_update)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
