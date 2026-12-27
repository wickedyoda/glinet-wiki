# Vulnerability reporting policy for the r/GlInet community wiki.

## Reporting a security issue

Please report vulnerabilities **privately** — not in a public issue:

- GitHub private vulnerability reporting:
  <https://github.com/wickedyoda/glinet-wiki/security/advisories/new>
- or email `security@wickedyoda.com`.

Include the affected file or page, the version or commit, and how to reproduce. Expect a
reply within 72 hours and a fix or written plan within 30 days.

## What this repository is

A static, citation-first documentation site (docsify pages served by nginx in a container)
plus the scripts that publish it:

- `scripts/wiki.py` — validates pages, links and citations.
- `scripts/reddit_export.py` — renders the Reddit-wiki export checked into `reddit-wiki/`.
- `scripts/reddit_sync.py` / `scripts/reddit_token.py` — push the export to the r/glinet
  wiki through the Reddit API using OAuth.
- `.github/workflows/` — validation, publishing and the Reddit sync.

No user-supplied content is executed here: the site is built from files in the repository,
and the wiki text itself is documentation, not code.

## Security-relevant trust boundaries

- **Reddit credentials** live in repository *secrets* (`REDDIT_CLIENT_ID`,
  `REDDIT_CLIENT_SECRET`, `REDDIT_REFRESH_TOKEN`) and are only ever read by the
  `Sync wiki to Reddit` workflow. They are never written into a page, a log line or a
  committed file. `.gitignore` keeps local token caches out of git, and the `gitleaks` job
  scans the whole history on every pull request.
- **What the sync writes**: only the r/glinet wiki pages under `index/pages/` that this
  repo owns, from the committed `reddit-wiki/` export. Nothing else on Reddit is touched.
- **The published container** is `ghcr.io/wickedyoda/glinet-wiki:latest` (and
  `:sha-<commit>`), built only on `main`, non-privileged, and scanned with Trivy before it
  is pushed.

## Automated checks on every pull request (required before merge)

- `Validate wiki` — Python compiles, pages/links/citations verified, `reddit-wiki/` in sync.
- `gitleaks` — full-history secret scan.
- `CodeQL` — `security-extended` queries for Python.
- `build-image` (on `main`) — Trivy image scan uploaded to code scanning; the build fails on
  any unfixed CRITICAL finding.
- `Scorecard` — OpenSSF supply-chain posture, published on pushes to `main` and weekly.

## Content policy

Wiki prose links to sources rather than embedding them. If you find a page that leaks a
credential, personal data or a private URL, report it the same way as above and it will be
removed and the history rewritten if needed.
