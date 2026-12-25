# Reddit wiki export

These files are generated from the site pages by `scripts/reddit_export.py`
(do not edit by hand — edit `pages/*.md` and regenerate).

## How to push to the r/GlInet wiki

The subreddit wiki lives at https://www.reddit.com/r/GlInet/wiki/

1. As a moderator with `wiki` permissions open
   **https://www.reddit.com/r/GlInet/wiki/create**.
2. Create a page for each topic file under `index/pages/`, using the file name
   without `.md` as the page name (e.g. `getting-started.md` -> page
   `index/pages/getting-started`), and paste the file content in the
   **Markdown** editor (not the Fancy Pants editor). `index.md` is the landing
   page `index` itself.
3. The index page links to the existing wiki pages (`index/helpful-links`,
   `index/glinet_social_media`, `index/kb/asking_for_help`) as well as to the
   topic pages, so keep those links when editing it.
4. Every page carries fixed `https://www.reddit.com/r/GlInet/wiki/index/pages/<slug>`
   links, so the pages can be created in any order.

## Slug map

- `advanced.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/advanced
- `cellular.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/cellular
- `dns-adguard.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/dns-adguard
- `faq.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/faq
- `firmware.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/firmware
- `getting-started.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/getting-started
- `index.md` -> https://www.reddit.com/r/GlInet/wiki/index
- `internet-wan.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/internet-wan
- `kvm.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/kvm
- `models.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/models
- `security.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/security
- `sources.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/sources
- `storage.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/storage
- `support.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/support
- `troubleshooting.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting
- `vpn.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/vpn
- `wifi.md` -> https://www.reddit.com/r/GlInet/wiki/index/pages/wifi

## Launch post

`launch-post.md` holds a ready-to-paste submission for r/GlInet
(title on the first line, body below).
