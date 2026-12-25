#!/usr/bin/env python3
"""Sync the reddit-wiki/ export to the r/glinet subreddit wiki.

Uses Reddit's OAuth API with a script app belonging to a moderator who has
wiki permissions. Reads credentials from the environment:

    REDDIT_CLIENT_ID
    REDDIT_CLIENT_SECRET
    REDDIT_REFRESH_TOKEN
    REDDIT_USER_AGENT   (optional; default names this tool)
    REDDIT_SUBREDDIT    (optional; default glinet)

The page mapping matches the existing wiki layout:
    index.md        -> page "index"
    <slug>.md       -> page "index/<slug>"

Only changed pages are edited. Flags:
    --dry-run       report what would change, edit nothing
    --page NAME     sync a single page (e.g. index or index/vpn)
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPORT = ROOT / "reddit-wiki"
SKIP = {"README.md", "launch-post.md"}

DEFAULT_UA = "linux:glinet-wiki-sync:1.0 (by /u/wickedyoda)"
EDIT_REASON = "Sync from github.com/wickedyoda/glinet-wiki"


def page_name(filename: str) -> str:
    return "index" if filename == "index.md" else f"index/{filename[:-3]}"


def get_token() -> tuple[str, str]:
    cid = os.environ.get("REDDIT_CLIENT_ID", "")
    secret = os.environ.get("REDDIT_CLIENT_SECRET", "")
    refresh = os.environ.get("REDDIT_REFRESH_TOKEN", "")
    ua = os.environ.get("REDDIT_USER_AGENT") or DEFAULT_UA
    if not (cid and secret and refresh):
        raise SystemExit("missing REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET / REDDIT_REFRESH_TOKEN")
    basic = base64.b64encode(f"{cid}:{secret}".encode()).decode()
    data = urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": refresh}).encode()
    req = urllib.request.Request(
        "https://www.reddit.com/api/v1/access_token",
        data=data,
        headers={"Authorization": "Basic " + basic, "User-Agent": ua},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            payload = json.load(r)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"token request failed: HTTP {exc.code} {exc.read().decode(errors='replace')[:300]}")
    if "access_token" not in payload:
        raise SystemExit(f"token response had no access_token: {payload}")
    return payload["access_token"], ua


def api(token: str, ua: str, method: str, path: str, form: dict | None = None):
    url = "https://oauth.reddit.com" + path
    body = urllib.parse.urlencode(form).encode() if form is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": "bearer " + token,
            "User-Agent": ua,
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode(errors="replace")
            status = r.status
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode(errors="replace")
        status = exc.code
    try:
        parsed = json.loads(raw)
    except Exception:  # noqa: BLE001
        parsed = {"raw": raw[:300]}
    return status, parsed


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Sync reddit-wiki/ to the r/glinet wiki")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--page", help="sync only this wiki page name (e.g. index or index/vpn)")
    args = ap.parse_args(argv)

    sub = os.environ.get("REDDIT_SUBREDDIT", "glinet")
    files = sorted(p for p in EXPORT.glob("*.md") if p.name not in SKIP)
    if not files:
        raise SystemExit(f"no export files found in {EXPORT}")

    token, ua = get_token()
    changed = skipped = failed = 0

    for f in files:
        name = page_name(f.name)
        if args.page and name != args.page:
            continue
        content = f.read_text(encoding="utf-8")

        status, cur = api(token, ua, "GET", f"/r/{sub}/wiki/{urllib.parse.quote(name, safe='/')}")
        existing = None
        revision = None
        if status == 200 and isinstance(cur, dict):
            data = cur.get("data", {})
            existing = data.get("content_md")
            revision = data.get("revision_id")
        elif status == 404:
            existing = None
        elif status in (403, 401):
            print(f"[denied] {name}: HTTP {status} {cur}")
            failed += 1
            continue
        else:
            print(f"[warn] {name}: GET HTTP {status} {str(cur)[:160]}")

        if existing is not None and existing.strip() == content.strip():
            skipped += 1
            continue

        action = "create" if existing is None else "update"
        if args.dry_run:
            print(f"[dry-run] would {action} {name} ({len(content)} chars)")
            changed += 1
            continue

        form = {
            "page": name,
            "content": content,
            "reason": EDIT_REASON,
            "api_type": "json",
        }
        if revision:
            form["previous"] = revision
        st, res = api(token, ua, "POST", f"/r/{sub}/api/wiki/edit", form)
        ok = st == 200 and not (isinstance(res, dict) and res.get("json", {}).get("errors"))
        if ok:
            print(f"[{action}] {name} ({len(content)} chars)")
            changed += 1
        else:
            print(f"[fail] {name}: HTTP {st} {str(res)[:300]}")
            failed += 1

    print(f"done: {changed} changed, {skipped} unchanged, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
