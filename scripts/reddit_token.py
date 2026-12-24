#!/usr/bin/env python3
"""Mint a Reddit OAuth refresh token for scripts/reddit_sync.py.

Create a Reddit app first (https://www.reddit.com/prefs/apps):
    type: script
    redirect uri: http://localhost:8080
    name: glinet-wiki-sync

Then run this as the moderator account that owns the app:

    python3 scripts/reddit_token.py --client-id <id> --client-secret <secret> --username <mod>

The password is read with getpass (never pass it on the command line).
Prints the refresh token to store as the REDDIT_REFRESH_TOKEN secret.

Notes:
- The script app's password grant works only for the account that created
  the app; that account must be a moderator with wiki permissions on the
  subreddit.
- If the account has two-factor authentication enabled, the password grant
  is refused; use Reddit's authorization-code flow in a browser instead
  (scope `wiki read`) and exchange the code at
  https://www.reddit.com/api/v1/access_token with grant_type=authorization_code.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--client-id", required=True)
    ap.add_argument("--client-secret", required=True)
    ap.add_argument("--username", required=True)
    ap.add_argument("--scope", default="wiki,read")
    ap.add_argument("--user-agent", default="linux:glinet-wiki-token:1.0 (by /u/wickedyoda)")
    args = ap.parse_args(argv)

    password = getpass.getpass("Reddit password for u/%s: " % args.username)
    basic = base64.b64encode(f"{args.client_id}:{args.client_secret}".encode()).decode()
    data = urllib.parse.urlencode({
        "grant_type": "password",
        "username": args.username,
        "password": password,
        "scope": args.scope,
    }).encode()
    req = urllib.request.Request(
        "https://www.reddit.com/api/v1/access_token",
        data=data,
        headers={"Authorization": "Basic " + basic, "User-Agent": args.user_agent},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            payload = json.load(r)
    except urllib.error.HTTPError as exc:
        print("HTTP", exc.code, exc.read().decode(errors="replace")[:400], file=sys.stderr)
        return 1

    if "refresh_token" not in payload:
        print("No refresh_token in response:", payload, file=sys.stderr)
        print("If this says invalid_grant, the account likely has 2FA on — use the authorization-code flow.", file=sys.stderr)
        return 1

    print("REDDIT_REFRESH_TOKEN=" + payload["refresh_token"])
    print("scope:", payload.get("scope"))
    print("\nStore these as GitHub repo secrets (Settings -> Secrets and variables -> Actions):")
    print("  REDDIT_CLIENT_ID      =", args.client_id)
    print("  REDDIT_CLIENT_SECRET  = <your secret>")
    print("  REDDIT_REFRESH_TOKEN  = the value above")
    return 0


if __name__ == "__main__":
    sys.exit(main())
