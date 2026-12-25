# Security

Security settings on a GL.iNet router sit in **SYSTEM** > **Security**, **SECURITY** > **Admin Access** and **SECURITY** > **Security Scan**, and which page exists depends on the firmware version. This page covers those pages, remote access to the admin panel, HTTPS for the router and AdGuard Home, the privacy-related settings the docs describe, and the security subjects that appear in the community.

## Admin password

The admin password is the login password for the web Admin Panel. Where it is set depends on firmware: [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/) notes the page was merged into [Security](https://docs.gl-inet.com/router/en/4/interface_guide/security/) starting with firmware v4.3 and restored as a standalone page since firmware v4.9, at **SYSTEM** > **Admin Password**. The Security page (introduced in firmware v4.5, at **SYSTEM** > **Security**) carries the same section.

Both pages state the same rules: 10 to 63 characters; letters (case sensitive), numbers and symbols allowed; at least two of uppercase, lowercase, numbers and symbols required; the current password required to make changes.

## Admin access controls

[Admin Access](https://docs.gl-inet.com/router/en/4/interface_guide/admin_access/) (introduced in firmware v4.9) is at **SECURITY** > **Admin Access**. The docs call this section Access Control, also called Local Access Control in firmware v4.7 and earlier, and say it manages access for the router's management interfaces and can prevent scanning and intrusion attempts on the default port.

| Interface | Default port | Options |
| --- | --- | --- |
| Admin Panel HTTP / HTTPS | 80 / 443 | Port numbers, plus **Force HTTPS** for the admin panel |
| LuCI HTTP / HTTPS | 8080 / 8443 | Port numbers, plus **Force HTTPS**; LuCI must be installed in **Advanced Settings** first |
| SSH | 22 | **Enable SSH**, which is enabled by default |

**Auto-Logout Time** defaults to 5 minutes and can be set from 1 minute to 3 hours. The docs warn that a changed port must be used to reach the panel, that a forgotten port means resetting to the default port, and that ports reserved for other services are rejected as forbidden by the browser.

## Security Scan

[Security Scan](https://docs.gl-inet.com/router/en/4/interface_guide/security_scan/) is available from firmware v4.11 at **SECURITY** > **Security Scan**. A scan starts when the page opens and checks items including Wi-Fi Security, WAN Ping, Remote SSH, Port Forwarding and DPI Content Protection. Results show a **Score**, **Risks** (critical issues requiring remediation), **Suggestions** (recommended practice, not mandatory) and **Safe** (passed items), with a **Go to Settings** shortcut beside each item. Clicking the score icon resets and reruns the scan.

## Firewall, port forwarding and DMZ

The [Firewall](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/) page documented here applies to firmware v4.5 and earlier, under **NETWORK** > **Firewall**. From firmware v4.6 the docs say it was split: Port Forwarding and DMZ moved to a Port Forwarding page and Open Ports moved to the Security page.

- **Port Forwards** — redirects inbound connections to a device on the LAN; a rule takes a name, protocol, external and internal zones, external port, internal IP, internal port and an enable toggle.
- **Open Ports on Router** — opens a port for a service on the router itself; name, protocol, port and enable toggle.
- **DMZ** — exposes one computer to the Internet so all inbound packets go to it; a toggle plus the host's internal IP.

Related pages: [ACL](https://docs.gl-inet.com/router/en/4/interface_guide/acl/), [UPnP](https://docs.gl-inet.com/router/en/4/interface_guide/upnp/).

## Remote access to the web Admin Panel

[How to remotely access the web Admin Panel of a GL.iNet Router?](https://docs.gl-inet.com/router/en/4/faq/remote_access_web_admin_panel/) documents two methods and warns that both require pre-configuration while you are physically beside the router.

1. **GoodCloud** — bind the router to a GoodCloud account and reach the admin panel through the platform.
2. **VPN** — requires a public IP. The router is configured as a WireGuard server, a configuration file is exported, **Allow Remote Access to the LAN Subnet** is enabled under **VPN** > **WireGuard Server** > **Options**, and the connecting device is set up as a WireGuard client. The docs describe this as advanced and slower to set up.

[How to access the LuCI interface via GoodCloud](https://docs.gl-inet.com/router/en/4/tutorials/how_to_access_the_luci_interface_via_goodcloud/) states that from firmware v4.7 LuCI opens directly from GoodCloud by changing the remote web access port from 80 to 8080. [Technical Support via GoodCloud](https://docs.gl-inet.com/router/en/4/tutorials/technical_support_via_goodcloud/) documents sharing a device with support and notes that on firmware v4.10 and above **Remote Web Access** and **Remote SSH** are enabled by default once bound, while firmware 4.7.x–4.9.x and 4.6.x or earlier require enabling them (the older version also requires accepting the Terms of Service & Privacy Policy).

## HTTPS for the router and AdGuard Home

[Access GL.iNet router and Adguard Home via HTTPS](https://docs.gl-inet.com/router/en/4/faq/use_https_for_adh/) gives three steps:

1. Obtain an SSL certificate or create a self-signed one, then upload the certificate and key over SSH or WinSCP to `/etc/nginx/nginx.cer` and `/etc/nginx/nginx.key`.
2. Enable AdGuard Home under **APPLICATIONS** > **AdGuard Home** and open its **Settings Page**.
3. In AdGuard Home go to **Settings** > **Encryption settings**, tick **Enable Encryption**, enter 3001 as the HTTPS port, add the certificate and key paths, and save. HTTPS is then available at `192.168.8.1` or `192.168.8.1:3001`.

## GoodCloud, the GL.iNet Account and Data Statistics

[GL.iNet GoodCloud](https://docs.gl-inet.com/router/en/4/interface_guide/cloud/) is described as a platform for remote deployment and management, offering status and RAM/load monitoring, email alerts, remote configuration, remote SSH, remote WebUI access, client monitoring and blocking, batch operations and Site-to-Site links. Binding starts on the router: on firmware v4.10 and above, **CLOUD SERVICE** > **GoodCloud** > **Get Started**, then **Bind GL.iNet Account via URL**. [GoodCloud Site to Site](https://docs.gl-inet.com/router/en/4/tutorials/goodcloud_site_to_site/) requires at least two routers, at least one with a public IP as the main node, allows up to 10 devices per network, uses port 51830 by default, and advises against combining it with a VPN client, Tailscale, ZeroTier or AstroWarp on sub nodes.

The [GL.iNet Account](https://docs.gl-inet.com/router/en/4/interface_guide/glinet_account/) page (introduced in firmware v4.10) explains that one account connects the device to GoodCloud, the GL.iNet App and GoodPAS. After binding it shows service toggles: **GoodCloud** and the **GL.iNet App** are enabled by default while **GoodPAS** is disabled. **Unbind** removes the device, or it can be deleted from **Devices** > **Bound Devices** in GoodCloud. [How to delete my Cloud account](https://docs.gl-inet.com/kvm/en/faq/delete_cloud_account/) states that routers and KVM devices share a unified cloud service, that deletion affects both, and that it permanently erases all associated services, data and personal information with no recovery option.

[Data Statistics](https://docs.gl-inet.com/router/en/4/interface_guide/data_statistics/) (firmware v4.9, **FLOW CONTROL** > **Data Statistics**) is a traffic dashboard by application and protocol with 1-hour, 1-day and 7-day trends, usage rankings, per-device traffic and one-click blocking. The docs give three limitations: it does not take effect in Drop-in Gateway mode; it cannot work with Network Acceleration, which enabling it automatically disables; and it only tracks devices on the Client page, excluding devices on a tunnel interface such as VPN Client, Tailscale or AstroWarp. Some models, such as Mango 2 (GL-MG1300), do not support it because of insufficient memory. Statistics are saved to RAM every 15 seconds and to flash every hour.

## Community-discussed security topics

The subreddit archive holds security threads that are community discussion rather than documentation:

- A post linking a GL.iNet blog entry on temporary preventive measures relating to BSSID-based location tracking: [Preventive Actions to Safeguard GL.iNet Users from BSSID-Based Location Tracking](https://www.reddit.com/r/GlInet/comments/1d6y7qz/preventive_actions_to_safeguard_glinet_users_from/).
- A question about [CVE-2024-3661](https://www.reddit.com/r/GlInet/comments/1cm9fd5/affected_by_cve20243661/), quoting a description of DHCP-based route manipulation of VPN traffic.
- Traveller-focused threads: [GL.iNet GL-A1300 for security and privacy when travelling?](https://www.reddit.com/r/GlInet/comments/18l29jt/glinet_gla1300_for_security_and_privacy_when/) and [Which travel router for at home](https://www.reddit.com/r/GlInet/comments/1ebw5a7/which_travel_router_for_at_home/), the latter about security over shared landlord Wi-Fi.
- [Is the Flint still a worthy router?](https://www.reddit.com/r/GlInet/comments/1d0gjm7/is_the_flint_still_a_worthy_router/), which cites GoodCloud remote administration as a reason to choose it.

The forum contributes threads whose titles are recorded here; this page does not summarise their contents and lists them only as pointers:

- [Security Notice: GoodCloud Remote Management Incident](https://forum.gl-inet.com/t/security-notice-goodcloud-remote-management-incident/73056) — 2026-11-21, 20665 views, 346 posts.
- [A Message from GL.iNet COO about the security incident](https://forum.gl-inet.com/t/a-message-from-gl-inet-coo-about-the-security-incident/73365) — 2026-11-27.
- [GoodCloud Security Incident: Timeline and Update](https://forum.gl-inet.com/t/goodcloud-security-incident-timeline-and-update/73605) — 2026-12-04.
- [Are Glinet mobile router protected against CVE-2024-3661 (tunnelvision)?](https://forum.gl-inet.com/t/are-glinet-mobile-router-protected-against-cve-2024-3661-tunnelvision/41994).
- [Security Advisories (Vulnerabilities and CVEs) Dec 1 2022](https://forum.gl-inet.com/t/security-advisories-vulnerabilities-and-cves-dec-1-2022/25518).
- [Slate AX Kill Switch [ Security Problems ]](https://forum.gl-inet.com/t/slate-ax-kill-switch-security-problems/22612).

## Hardening checklist

Each item corresponds to a documented setting or page linked above.

1. Use an admin password of 10–63 characters with at least two character types — [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/).
2. Enable **Force HTTPS** for the Admin Panel and LuCI, change the default ports, and shorten **Auto-Logout Time** from its 5-minute default — [Admin Access](https://docs.gl-inet.com/router/en/4/interface_guide/admin_access/).
3. Turn **Enable SSH** off if you do not use it, or change the SSH port; it is enabled by default.
4. Run **Security Scan** (firmware v4.11+) after changing settings and follow its **Go to Settings** links for any risk raised — [Security Scan](https://docs.gl-inet.com/router/en/4/interface_guide/security_scan/).
5. Keep port forwarding to what you need, avoid DMZ, and close unused ports under **Open Ports on Router** — [Firewall](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/).
6. Prefer GoodCloud or a VPN tunnel over opening WAN ports for admin access — [How to remotely access the web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/remote_access_web_admin_panel/).
7. Review which devices are bound to a GL.iNet Account and which services are enabled — [GL.iNet Account](https://docs.gl-inet.com/router/en/4/interface_guide/glinet_account/).
8. If AdGuard Home is exposed, enable encryption on port 3001 with an uploaded certificate — [Access GL.iNet router and Adguard Home via HTTPS](https://docs.gl-inet.com/router/en/4/faq/use_https_for_adh/).

## Related pages

- [Getting started](https://www.reddit.com/r/GlInet/wiki/index/pages/getting-started)
- [VPN & remote access](https://www.reddit.com/r/GlInet/wiki/index/pages/vpn)
- [DNS & AdGuard](https://www.reddit.com/r/GlInet/wiki/index/pages/dns-adguard)
- [Advanced & LuCI](https://www.reddit.com/r/GlInet/wiki/index/pages/advanced)
- [Firmware updates & recovery](https://www.reddit.com/r/GlInet/wiki/index/pages/firmware)
- [Home](https://www.reddit.com/r/GlInet/wiki/index)

## Sources

- [Security](https://docs.gl-inet.com/router/en/4/interface_guide/security/)
- [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/)
- [Admin Access](https://docs.gl-inet.com/router/en/4/interface_guide/admin_access/)
- [Security Scan](https://docs.gl-inet.com/router/en/4/interface_guide/security_scan/)
- [Firewall](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/)
- [How to remotely access the web Admin Panel of a GL.iNet Router?](https://docs.gl-inet.com/router/en/4/faq/remote_access_web_admin_panel/)
- [Access GL.iNet router and Adguard Home via HTTPS](https://docs.gl-inet.com/router/en/4/faq/use_https_for_adh/)
- [GL.iNet GoodCloud](https://docs.gl-inet.com/router/en/4/interface_guide/cloud/)
- [GL.iNet Account](https://docs.gl-inet.com/router/en/4/interface_guide/glinet_account/)
- [Data Statistics](https://docs.gl-inet.com/router/en/4/interface_guide/data_statistics/)
- [Technical Support via GoodCloud](https://docs.gl-inet.com/router/en/4/tutorials/technical_support_via_goodcloud/)
- [Security Notice: GoodCloud Remote Management Incident](https://forum.gl-inet.com/t/security-notice-goodcloud-remote-management-incident/73056)
