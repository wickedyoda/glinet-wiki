# GL.iNet &amp; r/glinet Wiki

A community reference for GL.iNet routers, written for readers of [r/glinet](https://www.reddit.com/r/glinet/). Each page is assembled from three kinds of sources: the official GL.iNet documentation, posts from the subreddit, and threads from the [GL.iNet forum](https://forum.gl-inet.com/). Every page ends with the links it was built from.

> **Note:** Unofficial community project — not affiliated with or endorsed by GL.iNet. Product names and firmware details are those of their respective owners and change over time; always confirm the current behaviour in the official docs linked on each page.

## Subreddit wiki pages

Existing pages on this wiki:

- [Helpful links](https://www.reddit.com/r/glinet/wiki/index/helpful-links)
- [GL.iNet social media](https://www.reddit.com/r/glinet/wiki/index/glinet_social_media)
- [Asking for help](https://www.reddit.com/r/glinet/wiki/index/kb/asking_for_help)

The topic pages below live alongside them under `index/pages/<page>` on the wiki.

## Start here

- **[Getting started](https://www.reddit.com/r/glinet/wiki/index/pages/getting-started)** — first-time setup, the admin panel, the GL.iNet app, and the interface tour.
- **[Models](https://www.reddit.com/r/glinet/wiki/index/pages/models)** — the GL.iNet line-up by role: home, travel, cellular, mesh, KVM, and IoT.
- **[FAQ](https://www.reddit.com/r/glinet/wiki/index/pages/faq)** — the questions that come up on r/glinet again and again, answered with links.
- **[Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)** — symptom-to-fix guide for the most common failures.

## Browse by topic

**Setup and firmware**

- [Firmware updates & recovery](https://www.reddit.com/r/glinet/wiki/index/pages/firmware) — downloading, upgrading, downgrading, beta firmware, U-Boot debrick and factory reset.
- [Advanced & LuCI](https://www.reddit.com/r/glinet/wiki/index/pages/advanced) — SSH, LuCI, plugins, firewall, QoS/SQM, scheduled tasks and other power-user features.

**Networking**

- [Internet & WAN](https://www.reddit.com/r/glinet/wiki/index/pages/internet-wan) — Ethernet WAN, repeater, tethering, Multi-WAN, IPv6, DDNS and port forwarding.
- [Wi-Fi](https://www.reddit.com/r/glinet/wiki/index/pages/wifi) — wireless settings, guest and IoT networks, mesh, coverage and band behaviour.
- [DNS & AdGuard](https://www.reddit.com/r/glinet/wiki/index/pages/dns-adguard) — DNS modes, encrypted DNS, AdGuard Home and DNS over VPN.

**Connectivity**

- [VPN & remote access](https://www.reddit.com/r/glinet/wiki/index/pages/vpn) — WireGuard, OpenVPN, Tailscale, ZeroTier, obfuscation, cascading and kill switch.
- [Cellular](https://www.reddit.com/r/glinet/wiki/index/pages/cellular) — SIM/eSIM, APN, SMS, antennas and 4G/5G routers.
- [KVM](https://www.reddit.com/r/glinet/wiki/index/pages/kvm) — GL.iNet's KVM-over-IP devices (Comet and related models).

**System**

- [Storage & shares](https://www.reddit.com/r/glinet/wiki/index/pages/storage) — Network Storage, Samba/SMB, WebDAV, DLNA and USB drives.
- [Security](https://www.reddit.com/r/glinet/wiki/index/pages/security) — admin access, security scan, firewall, remote access, privacy settings.
- [Support & community](https://www.reddit.com/r/glinet/wiki/index/pages/support) — where to ask, how to collect logs, and how official support works.

**Meta**

- [Sources & methodology](https://www.reddit.com/r/glinet/wiki/index/pages/sources) — what was scanned, how pages were built, and the limits of the dataset.

## Sources at a glance

- **Official docs** — the `gl-inet` documentation repositories and [docs.gl-inet.com](https://docs.gl-inet.com/router/en/4/): 627 English pages across Router Docs 4 (current firmware), Router Docs 3 (legacy), and the KVM docs.
- **r/glinet** — posts collected through the Arctic Shift Reddit archive: 2,200 posts from September 2020 to July 2024, with titles, body text, scores and comment counts.
- **forum.gl-inet.com** — 20,910 topic titles with dates, views and reply counts, from October 2019 to December 2026.

Exact counts, date ranges, and method notes are on the [Sources & methodology](https://www.reddit.com/r/glinet/wiki/index/pages/sources) page.

## Contributing

Corrections, updates and new pages are welcome. Open an issue or a pull request on [GitHub](https://github.com/wickedyoda/glinet-wiki). Keep the citation rule: link the official docs page or the community thread a statement comes from.

## Licence

Wiki text is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Quoted or paraphrased passages from GL.iNet documentation remain the property of GL.iNet.

## Checked + containerised

Pushes to `main` run `Validate wiki`, `gitleaks`, `CodeQL` and `Scorecard`; when
every check on the commit has passed, CI builds the Docker image (docsify over
nginx), scans it with Trivy and publishes it:

```bash
docker run --rm -p 8080:80 ghcr.io/wickedyoda/glinet-wiki:latest
# http://localhost:8080
```

The image pins `nginx:alpine` by digest and runs `apk upgrade` before copying the site, so
the published layer carries the current busybox/`ssl_client`/zlib releases and the Trivy
gate stays at zero findings. Dependabot keeps both the base digest and the SHA-pinned
actions current. Vulnerabilities are reported privately — see [SECURITY.md](https://www.reddit.com/r/glinet/wiki/index/pages/SECURITY).
