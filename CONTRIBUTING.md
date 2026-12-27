# Contributing

Thanks for wanting to improve the GL.iNet & r/glinet wiki.

## How to contribute

1. Open an issue describing a correction, an outdated page, or a new page you want to add.
2. Or fork the repository, make the change on a branch, and open a pull request.

## House rules

- **Cite your source.** Every factual claim should link to an official GL.iNet docs page or a specific community thread (Reddit permalink or forum.gl-inet.com topic). If the docs do not cover something, say so rather than filling the gap.
- **Keep the source classes distinct.** Official documentation is authoritative. Community posts are labelled as community reports ("users on r/glinet report…") and linked to the post.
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

## CI checks and container image

Every pull request and push to `main` runs:

- `Validate wiki` — `scripts/wiki.py verify` + `reddit_export.py --check` + Python compile check
- `gitleaks` — secret scan of the full history
- `CodeQL` — python, security-extended, `build-mode: none` (the scripts are standard-library
  only, so there is nothing to build) — PR + main + weekly
- `Scorecard` — OpenSSF Scorecard, with `attestations: write` so the results are signed and
  published to the badge attestation store (main + weekly)

Report vulnerabilities privately — see [SECURITY.md](SECURITY.md).

### Keeping the base image clean

The Dockerfile pins `nginx:alpine` by digest **and** runs `apk upgrade` before copying the
site. The pinned nginx layer lags the Alpine 3.24 repository, so without the upgrade the
published image carries busybox/`ssl_client`/zlib CVEs that Trivy reports on every build.
When `dependabot/docker` proposes a base refresh, keep the `apk upgrade` line — it is what
makes `trivy image` return zero findings.

```bash
docker build -t glinet-wiki:scan . && trivy image --severity HIGH,CRITICAL --ignore-unfixed glinet-wiki:scan
```

On `main`, once **every** check on the commit passes, the `build-image` job builds
the docsify site image (`Dockerfile`, nginx), scans it with Trivy (HIGH/CRITICAL
to code scanning, fails on unfixed CRITICAL) and pushes it to GHCR:

- `ghcr.io/wickedyoda/glinet-wiki:latest`
- `ghcr.io/wickedyoda/glinet-wiki:sha-<full commit sha>`

```bash
docker run --rm -p 8080:80 ghcr.io/wickedyoda/glinet-wiki:latest
# http://localhost:8080
```

## Updating the Reddit wiki

The r/glinet subreddit wiki (`index`, `index/pages/<slug>`) is updated from
`reddit-wiki/` in this repo — either by the Devvit app (`glinet-tracking`, runs
hourly plus a moderator menu action) or by the `Sync wiki to Reddit` workflow
when the Reddit OAuth secrets are configured (see below).

## Reddit wiki export

`reddit-wiki/` holds Reddit-ready copies of every page (flat markdown, links
rewritten to `https://www.reddit.com/r/glinet/wiki/<slug>`, docsify markup
stripped) plus `launch-post.md`. Regenerate after editing pages:

```bash
python3 scripts/reddit_export.py
```

`verify` fails if the export is out of date. See `reddit-wiki/README.md` for the
slug map and how to create the pages in the subreddit wiki.

### Auto-syncing the wiki pages to Reddit

`.github/workflows/reddit-sync.yml` pushes the export to the subreddit wiki
through Reddit's OAuth API on every push to `main` that touches `README.md`,
`pages/`, or `reddit-wiki/` (and on manual dispatch with an optional dry run).

One-time setup (must be done by the moderator account that owns the app):

1. Create an app at https://www.reddit.com/prefs/apps — type **script**,
   redirect URI `http://localhost:8080`, name `glinet-wiki-sync`.
2. Mint a refresh token as that account:

   ```bash
   python3 scripts/reddit_token.py --client-id <id> --client-secret <secret> --username <mod>
   ```

3. Add the repo secrets `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`,
   `REDDIT_REFRESH_TOKEN` (Settings → Secrets and variables → Actions).
   Optional variable `REDDIT_USER_AGENT` overrides the default user agent.

Pages map to Reddit wiki names `index` and `index/pages/<slug>`; unchanged pages are
skipped and the edit reason reads "Sync from github.com/wickedyoda/glinet-wiki".

## Local preview

The wiki is plain Markdown rendered by [docsify](https://docsify.js.org/) on GitHub Pages. Open `index.html` through any static file server, or just read the Markdown files directly in the repository.
