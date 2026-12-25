# DNS and AdGuard Home

DNS settings on a GL.iNet router control how domain names resolve to IP addresses, and can be set to use upstream-provided servers or custom ones. AdGuard Home adds network-wide ad and tracker blocking. The DNS page differs between firmware v4.10 and earlier and firmware v4.11 and later, so both layouts are described.

## DNS settings (firmware v4.10 and earlier)

Go to **NETWORK** -> **DNS**, per the [DNS](https://docs.gl-inet.com/router/en/4/interface_guide/dns/) guide. If you set custom DNS servers, all queries resolve through them instead of the DNS servers obtained through individual interfaces; otherwise the DNS settings configured for each interface apply.

The page includes these options:

- **DNS Rebinding Attack Protection:** turning it on may cause private DNS lookup failure. If your network has a captive portal, disable it.
- **Override DNS Settings for All Clients:** when enabled, the router overrides unencrypted DNS settings for all clients.
- **Allow Custom DNS to Override VPN DNS:** once custom DNS is set, packets through the VPN tunnel resolve using the custom override instead of the DNS server settings from the VPN connection.

Four DNS server modes are listed: Automatic, Encrypted DNS, Manual DNS and DNS Proxy.

- **Automatic:** the router uses the DNS server provided by the upstream device (ISP modem, primary router), or the DNS settings corresponding to each network interface.
- **Encrypted DNS** by firmware version:
  - **v4.8 and earlier:** four encryption types are available — DNS over TLS, DNSCrypt-Proxy, DNS over HTTPS and Oblivious DNS over HTTPS. Select the encryption type first; the remaining options change accordingly. For DNS over TLS, choose a provider from **Control D**, **NextDNS** or **Cloudflare**. For the other three types, select at least one DNS server from the repository.
  - **v4.9 to v4.10:** providers expand to include **Quad9**, **CleanBrowsing**, **AdGuard DNS**, **Google DNS** and **OpenDNS** alongside Control D, NextDNS and Cloudflare, and an encrypted DNS server can also be specified manually. Select the DNS provider first, then choose an encryption type such as DNS over TLS or DNS over HTTPS.

## DNS settings (firmware v4.11 and later)

On v4.11 and later, DNS is a top-level item in the sidebar: go to **DNS**, per the [DNS (v4.11 and later)](https://docs.gl-inet.com/router/en/4/interface_guide/dns_v4.11/) guide. By default, queries for traffic matching the VPN policy use the DNS servers provided by the VPN tunnel, while non-VPN queries use the DNS servers obtained from the active WAN interface. Custom DNS servers can be applied to VPN tunnels, the router itself, or both.

- **WAN DNS** displays DNS servers retrieved from each WAN uplink, including Ethernet, Repeater, Tethering and Cellular.
- **VPN DNS** shows DNS servers obtained from each active VPN tunnel.
- **Manual DNS** supports **Static DNS** (up to four IPv4 or IPv6 server addresses, entered directly or picked from a list of preset public servers) and **Encrypted DNS** (providers include Control D, NextDNS, Quad9, CleanBrowsing, Cloudflare, AdGuard DNS, Google DNS and OpenDNS, plus a manually specified encrypted server).
- **Apply Manual DNS to VPN tunnels** uses the custom Manual DNS for packets through the VPN tunnel instead of the VPN's DNS settings.
- **Apply Manual DNS to Router Itself** is enabled by default; when on, the router's built-in services (such as GoodCloud) use the custom manual DNS.

## Override DNS Settings does not take effect

The [troubleshooting note](https://docs.gl-inet.com/router/en/3/troubleshooting/override_dns_settings_for_all_clients_not_take_effect/) explains that **Override DNS Settings for All Clients** can fail when DNS is set manually on the device, possibly because the device already uses DNS encryption. Newer Windows 10 versions and some browsers support **DoH** (DNS-over-HTTPS) and detect DoH support automatically, so the router's DNS settings may not overwrite the device. Examples of DoH-capable providers listed in the docs:

| Provider | IPv4 addresses | IPv6 addresses |
| --- | --- | --- |
| Cloudflare | 1.1.1.1, 1.0.0.1 | 2606:4700:4700::1111, 2606:4700:4700::1001 |
| Google | 8.8.8.8, 8.8.4.4 | 2001:4860:4860::8888, 2001:4860:4860::8844 |
| Quad9 | 9.9.9.9, 149.112.112.112 | 2620:fe::fe, 2620:fe::fe:9 |

The same page links instructions for checking or disabling DoH in Windows 10 and in Chrome, Edge and Firefox.

## AdGuard Home

AdGuard Home is network-wide software for blocking ads and tracking that covers all devices on the network without client-side software. Go to **APPLICATIONS** -> **AdGuard Home**, toggle the switch to enable it and click **Apply**. Supported models include GL-MT6000 (Fortify and Flint 2), GL-BE14000, GL-BE10000, GL-E5800, GL-MT5000, GL-MT3600BE, GL-BE6500, GL-BE9300, GL-BE3600, GL-X2000, GL-B3000, GL-AX1800, GL-X3000, GL-XE3000, GL-MT3000, GL-AXT1800, GL-A1300, GL-MT2500/GL-MT2500A, GL-AP1300 and GL-S1300; unsupported models include GL-MG1300 (Mango 2), GL-SFT1200 (Opal), GL-MT1300 (Beryl), GL-E750/E750V2, GL-AR750S, GL-XE300, GL-X750, GL-MT300N-V2, GL-AR300M series, GL-B1300 and GL-X300B. See [AdGuard Home](https://docs.gl-inet.com/router/en/4/interface_guide/adguardhome/).

- **AdGuard Home Handle Client Requests:** when enabled, firewall rules redirect client DNS queries directly to AdGuard Home, bypassing the router's DNS service (dnsmasq). This makes domain-based VPN policies and parental control rules ineffective, and local hostnames normally resolved by dnsmasq may need additional configuration in AdGuard Home.
- Once enabled, the page shows statistics for DNS queries and blocked domains. Click **Settings Page** to open the AdGuard Home dashboard and configure filter rules.

## HTTPS access to the router and AdGuard Home

Per [Access GL.iNet router and Adguard Home via HTTPS](https://docs.gl-inet.com/router/en/4/faq/use_https_for_adh/), apply for an SSL certificate or use a self-signed one, then upload the certificate and key to `/etc/nginx/nginx.cer` and `/etc/nginx/nginx.key` via SSH or WinSCP. Enable AdGuard Home, open its **Settings Page**, go to **Settings** -> **Encryption settings**, check **Enable Encryption**, enter `3001` as the HTTPS port, add the certificate and key paths and save. HTTPS access then works at `192.168.8.1` or `192.168.8.1:3001`.

## AdGuard Home DNS and the VPN tunnel

VPN and AdGuard Home can normally run together. However, the [bypass tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_make_adguard_home_dns_bypass_vpn/) notes that if AdGuard Home handles all DNS traffic and forwards to public upstream DNS servers, those queries may be routed through the VPN tunnel; if the servers are unreachable through the tunnel, LAN clients may fail to resolve names.

To keep AdGuard Home working while a VPN is active, add a static route in LuCI:

1. Go to **SYSTEM** -> **Advanced Settings** -> **Go to LuCI** and log in with the admin password.
2. Navigate to **Network** -> **Routing** and click **Add**.
3. Set **Interface** to the physical WAN interface `wan`, **Target** to `[Your Public Upstream DNS Server]/32` (verify the address with `nslookup`), and **Gateway** to your WAN upstream gateway IP, such as `192.168.0.1`.
4. Save and apply.
5. Verify in the AdGuard Home dashboard under **Settings** -> **DNS settings** -> **Upstream DNS servers** using **Test upstreams**.

The tutorial also offers an SSH alternative that forces AdGuard Home queries through WAN only, using `sed` on `/etc/init.d/adguardhome` followed by restarting the service, with a restore step.

## DNS and VPN

- The [VPN client DNS tutorial](https://docs.gl-inet.com/router/en/4/tutorials/route_vpn_client_dns_to_server_upstream_dns/) describes routing VPN client DNS queries to a self-hosted DNS server on the LAN side of the primary router: set the DNS server mode to **Manual DNS** on the VPN server router, note the WireGuard server IPv4 address, set it as the DNS in the client profile (removing `64.6.64.6` if present), start the server, upload the profile to the client and start the connection.
- The v3 guide on [VPN and DNS encryption](https://docs.gl-inet.com/router/en/3/tutorials/how_to_use_vpn_and_dns_encryption_to_protect_your_privacy_with_glinet_router/) describes using dnsleaktest.com to check for DNS leaks and setting up Cloudflare DNS over TLS should a leak appear.

## Community reports

Users on r/glinet report DNS-related VPN problems:

- A Slate connected as a WireGuard client where all devices used local DNS instead of the DNS provided by the WireGuard server. [Post](https://www.reddit.com/r/glinet/comments/171z7ux/wireguard_dns_not_being_used/)
- An MT3000 on v4.6.0-op24 not resolving internal names through a custom AdGuard DNS server over OpenVPN. [Post](https://www.reddit.com/r/glinet/comments/1e4rr5d/mt3000_not_using_dns_servers_from_openvpn/)
- A Slate in access point mode continuously contacting 1.1.1.1 even though DNS was set elsewhere. [Post](https://www.reddit.com/r/glinet/comments/1bfbw2l/slate_hammering_cloudflare_which_is_not_my_dns/)
- An AX1800 becoming unreachable after enabling WireGuard and AdGuard at the same time. [Post](https://www.reddit.com/r/glinet/comments/xina88/ax1800_wireguard_adguard_undiscoverable_wifi/)

Forum threads on DNS and AdGuard Home include:

- Forum thread: [AdGuardHome on GL routers](https://forum.gl-inet.com/t/adguardhome-on-gl-routers/10664)
- Forum thread: [Difference between "Override DNS Settings for All Clients" and Custom DNS Server](https://forum.gl-inet.com/t/difference-between-override-dns-settings-for-all-clients-and-custom-dns-server/31065)
- Forum thread: [All clients showing as localhost in AdGuard Home](https://forum.gl-inet.com/t/all-clients-showing-as-localhost-in-adguard-home/45629)

## Troubleshooting DNS

- If **Override DNS Settings for All Clients** has no effect, check for client-side DoH or manual DNS settings.
- If a captive portal page cannot be resolved, disable **DNS Rebinding Attack Protection**.
- For AdGuard Home resolution problems while a VPN is active, test upstream servers on the AdGuard dashboard and add the static route described above.
- On firmware v4.11 and later, check the **WAN DNS** and **VPN DNS** panels to see which servers each uplink and tunnel provides.

## Related pages

- [Internet and WAN](https://www.reddit.com/r/glinet/wiki/index/pages/internet-wan)
- [Wi-Fi and Wireless](https://www.reddit.com/r/glinet/wiki/index/pages/wifi)
- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)
- [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [DNS (v4.10 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/dns/)
- [DNS (v4.11 and later)](https://docs.gl-inet.com/router/en/4/interface_guide/dns_v4.11/)
- [AdGuard Home](https://docs.gl-inet.com/router/en/4/interface_guide/adguardhome/)
- [Access GL.iNet router and Adguard Home via HTTPS](https://docs.gl-inet.com/router/en/4/faq/use_https_for_adh/)
- [How to make AdGuard Home DNS bypass the VPN tunnel](https://docs.gl-inet.com/router/en/4/tutorials/how_to_make_adguard_home_dns_bypass_vpn/)
- [Override DNS Settings for All Clients does not take effect](https://docs.gl-inet.com/router/en/3/troubleshooting/override_dns_settings_for_all_clients_not_take_effect/)
- [How to route VPN Client DNS queries to the VPN Server's Upstream DNS?](https://docs.gl-inet.com/router/en/4/tutorials/route_vpn_client_dns_to_server_upstream_dns/)
- [How to use VPN and DNS encryption to protect your privacy with GL.iNet router?](https://docs.gl-inet.com/router/en/3/tutorials/how_to_use_vpn_and_dns_encryption_to_protect_your_privacy_with_glinet_router/)
- [How to use Cloudflare DNS over TLS on GL.iNet router?](https://docs.gl-inet.com/router/en/3/tutorials/how_to_use_cloudflare_dns_over_tls_on_glinet_router/)
