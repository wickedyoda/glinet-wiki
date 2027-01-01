# VPN and remote access

GL.iNet routers can run WireGuard and OpenVPN as client, server or both, and also document Tailscale, ZeroTier and Tor. Menu names changed between firmware v4.7, v4.8 and v4.9, so the guides are versioned pages; check your firmware first.

## Which firmware version you have

| Firmware | VPN client lives under | Dashboard guide |
| --- | --- | --- |
| v4.7 and earlier | **VPN** -> **OpenVPN Client** / **WireGuard Client** | [VPN Dashboard (v4.7 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.7/) |
| v4.8 | **VPN** -> **OpenVPN Client** / **WireGuard Client** | [VPN Dashboard (v4.8)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/) |
| v4.9 and later | **VPN** -> **VPN Client Profile** | [VPN Dashboard (v4.9 and later)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard/) |

The [VPN Client Profile](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_client_profile/) page arrived in firmware v4.9, merging the separate OpenVPN Client and WireGuard Client pages.

## VPN Dashboard

All three pages show connection details (server address, traffic statistics, client virtual IP, connection log) plus advanced settings that differ by version.

- **v4.7 and earlier**: split into **VPN Client** and **VPN Server** sections; exposes VPN Kill Switch, VPN policy, IP Masquerading, MTU and VPN Cascading. The client gear icon offers **Remote Access LAN** (requiring the server to advertise a route to this LAN subnet), **IP Masquerading** and **MTU**.
- **v4.8**: adds a **Global Mode** / **Policy Mode** switch. Global Mode routes all traffic through the tunnel and allows one VPN client instance; Policy Mode routes by policy. Multiple tunnels are supported, and a Setup Wizard covers integrated providers only (AzireVPN, Hide.me, IPVanish, Mullvad, NordVPN, PIA, Surfshark).
- **v4.9 and later**: multiple profiles can be selected inside a tunnel group and ordered by priority, tried in turn until one connects. Groups are independent and do not fail over to each other. If every profile in a group fails, fallback to local WAN depends on the Tunnel Kill Switch and the All Other Traffic tunnel.

## VPN Client Profile

Under **VPN** -> **VPN Client Profile** you log in to an integrated service or click **Add Manually** to upload a configuration file; the protocol tab sits in the upper right.

The integrated WireGuard list is AzireVPN, Hide.me, IPVanish, Mullvad, NordVPN, PIA, PureVPN, Surfshark, Windscribe and X-VPN (X-VPN added in firmware v4.11). The AzireVPN walkthrough is typical: click the provider, enter credentials, **Save and Continue**, and the router generates configurations for the available servers; connect from the three-dot icon, optionally enabling **Kill Switch** on the VPN Dashboard.

## OpenVPN, client and server

**Client.** Open the OpenVPN tab of **VPN Client Profile** (v4.8 and earlier: **VPN** -> **OpenVPN Client**), use a quick-setup provider such as **NordVPN** or click **Add Manually**. NordVPN setup needs the **service credentials** from the account's "Set up NordVPN manually" page — the docs stress these are not your login email and password.

**Server.** The [OpenVPN server guide](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/) lists the prerequisites: a public IP address (without one the router cannot run an OpenVPN server), and port forwarding on the primary router if the GL.iNet device is behind one. With a dynamic IP, enable **DDNS** under **APPLICATIONS** -> **Dynamic DNS**.

On **VPN** -> **OpenVPN Server**, generate and apply a configuration, export the client configuration, then click **Start**. Settings include **Device Mode** (TAP-S2S or Tun), **Protocol** (UDP or TCP) and authentication mode; TAP-S2S has a [dedicated tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_enable_openvpn_tap_s2s_mode_on_glinet_routers/) and the transport choice is covered in [OpenVPN, TCP vs UDP](https://docs.gl-inet.com/router/en/4/faq/openvpn_tcp_udp/). LAN access from the client is enabled via the VPN Dashboard options on v4.7, or **OpenVPN Server** -> **Options** -> **Allow Remote Access to the LAN Subnet** on v4.8 and higher.

[OpenVPN DCO](https://docs.gl-inet.com/router/en/4/faq/openvpn_dco/) (Data Channel Offload) moves the data channel into the kernel and is a firmware-level feature rather than an installable package. It needs OpenVPN 2.6.0 or later, uses AEAD ciphers only, and falls back to the user-space data channel if the configuration has an incompatible option such as compression.

[How to update OpenVPN server certificates](https://docs.gl-inet.com/router/en/4/tutorials/how_to_update_openvpn_server_certificates/): clearing the Server Root Certificate box and applying regenerates the certificate and key, which invalidates all previously exported client configurations.

## WireGuard, client and server

WireGuard has its own [client](https://docs.gl-inet.com/router/en/4/interface_guide/wireguard_client/) and [server](https://docs.gl-inet.com/router/en/4/interface_guide/wireguard_server/) guides (a v4.6 client guide is also published); both are reached from the VPN pages on v4.9 and later. Providers outside the integrated list need a manual configuration file ([guide](https://docs.gl-inet.com/router/en/4/tutorials/how_to_get_configuration_files_from_wireguard_service_providers/)).

## VPN cascading

[VPN cascading](https://docs.gl-inet.com/router/en/4/tutorials/how_to_use_vpn_cascading_on_glinet_routers/) means serving VPN 1 (VPN server) while connected as VPN 2 (VPN client) to a third-party service, so VPN 1 clients exit through VPN 2 instead of the ISP connection.

- **v4.7 and earlier**: configure server and client, open **VPN Dashboard**, go to the VPN Server section, click **Global Options**, enable **VPN Cascading**, apply.
- **v4.8**: with **Global Mode**, cascading is enabled automatically once the VPN client connects; separate instructions cover **Policy Mode**.

## Kill switch and non-VPN traffic

The **VPN Kill Switch** is set in the VPN Dashboard's tunnel options, alongside IP Masquerading and MTU, and cuts off internet access for your local network if the VPN drops. See also the FAQ [How to let all data go through VPN?](https://docs.gl-inet.com/router/en/4/faq/block_non_vpn_traffic/).

## VPN obfuscation and AmneziaWG

AmneziaWG is a WireGuard-based protocol with built-in obfuscation. The obfuscation tutorial requires firmware **v4.9 or later**; the [AmneziaWG FAQ](https://docs.gl-inet.com/router/en/4/faq/amneziawg_obfuscation/) says AmneziaWG 2.0 needs **v4.9.0 or later**.

- Enable on the server under **VPN** -> **WireGuard Server** -> **Configurations** -> **Enable Obfuscation**; **Set Obfuscation Parameters** exposes individual values, and defaults are recommended unless you know them.
- From firmware **v4.11.1** the obfuscation version can be selected and regenerated.
- v1.0 lacks S3–S4 and uses fixed H1–H4 integers; v2.0 adds S3–S4 prefixes, H1–H4 ranges and optional I1–I5 packets, which are not auto-generated and must be added to the config file manually.
- [Cannot connect to an obfuscated WireGuard server](https://docs.gl-inet.com/router/en/4/faq/cannot_connect_to_obfuscated_wireguard_server/) is the troubleshooting FAQ.

## Tailscale, ZeroTier and Tor

Each has an interface guide: [Tailscale](https://docs.gl-inet.com/router/en/4/interface_guide/tailscale/), [ZeroTier](https://docs.gl-inet.com/router/en/4/interface_guide/zerotier/) and [Tor](https://docs.gl-inet.com/router/en/4/interface_guide/tor/).

Tailscale has been on the routers since firmware v4.2, under **APPLICATIONS** -> **Tailscale**. The docs flag four things up front: it is in **beta**; it is WireGuard-based, so it is not recommended alongside OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp or GoodPAS (routing conflicts); some models on v4.2 or later still lack the memory for it (the unsupported list includes the Opal GL-SFT1200, Beryl GL-MT1300 and Mudi GL-E750); and joining uses the **Device Bind Link** the page shows once Tailscale is enabled and applied.

### Subnets and exit nodes in the web UI

- **Advertise WAN Subnets** and **Advertise LAN Subnets** (named **Allow Remote Access WAN** / **Allow Remote Access LAN** on firmware v4.8 and earlier) publish the router's upstream and LAN subnets. A route only works after you approve it in the Tailscale Admin Console: three-dot menu on the router -> **Edit route settings** -> tick the subnet -> **Save**.
- **Custom Exit Nodes** sends a connected LAN's traffic out through a tailnet exit node. To make the router itself the exit node, enable **Run exit node** on the Tailscale page, then approve it in the Admin Console under **Edit exit node** -> **Allow exit node routing for <router>**.
- Enable **Disable Key Expiry** on an exit node so an expiring key does not cut remote access.

### Tailscale from the command line (SSH)

The binary lives at `/usr/sbin/tailscale` and is not always on `$PATH` in a non-interactive SSH session, so use the full path. The GUI drives it through `/usr/bin/gl_tailscale`; read that script before changing preferences from the shell.

Check state and address:

```bash
/usr/sbin/tailscale status
/usr/sbin/tailscale ip -4
```

Bring the tunnel up with settings, or flip one preference with `set`:

```bash
/usr/sbin/tailscale up --accept-routes --advertise-routes=192.168.8.0/24
/usr/sbin/tailscale set --advertise-exit-node
/usr/sbin/tailscale set --exit-node=<exit-node-100.x.y.z> --exit-node-allow-lan-access
```

- `tailscale up` expects the full set of desired settings — flags you omit fall back to defaults, and `--reset` clears every preference the GUI set. `tailscale set` changes only the flags you pass, so prefer it for a single toggle.
- Common flags: `--accept-routes` (accept subnet routes other nodes advertise; the GL script passes it), `--advertise-routes=` (comma-separated subnets), `--advertise-exit-node`, `--exit-node=<ip|name>`, `--exit-node-allow-lan-access`, `--accept-dns=false` (the GL script also passes this), `--ssh` (Tailscale SSH), `--shields-up` (block incoming tailnet connections).

Diagnose with:

```bash
/usr/sbin/tailscale ping <host-or-100.x.y.z>
/usr/sbin/tailscale netcheck
/usr/sbin/tailscale exit-node list
/usr/sbin/tailscale whois <100.x.y.z>
```

`tailscale serve` publishes a local port to your tailnet only; `tailscale funnel` publishes it to the public internet. Both need HTTPS certificates (MagicDNS and HTTPS enabled in the admin console), Funnel also needs enabling there, and serving files or directories requires root.

#### Making CLI flags persist

A flag set from the shell does not survive the GUI re-applying Tailscale or a reboot: the startup script runs `timeout 10 /usr/sbin/tailscale up --reset --accept-routes $param --timeout 3s --accept-dns=false`, and `--reset` drops anything not built into `$param`. Community threads work around it by editing `/usr/bin/gl_tailscale` (the `tailscale up` line, around line 73) and adding the wanted flag, e.g. `--advertise-exit-node` or extra `--advertise-routes=` subnets. The edit persists until a firmware upgrade or factory reset. (Community reports, forum.gl-inet.com.)

## Provider-specific guides

- [NordVPN with a dedicated IP](https://docs.gl-inet.com/router/en/4/tutorials/how_to_connect_to_nordvpn_with_dedicated_ip_on_glinet_routers/): download the `.ovpn` for the assigned server, get service credentials from Manual Setup, upload both under the OpenVPN tab, verify the exit IP.
- [Surfshark with a dedicated IP](https://docs.gl-inet.com/router/en/4/tutorials/how_to_connect_to_surfshark_with_dedicated_ip_on_glinet_routers/)
- [Urban Shield VPN](https://docs.gl-inet.com/router/en/4/interface_guide/how_to_set_up_urban_shield_vpn_on_glinet_router/)

## DNS through the tunnel

Three guides cover DNS: [route client DNS to the server's upstream DNS](https://docs.gl-inet.com/router/en/4/tutorials/route_vpn_client_dns_to_server_upstream_dns/), [reach server LAN devices by domain name](https://docs.gl-inet.com/router/en/4/tutorials/how_to_access_ovpnserver_lan_via_domain_name/) and [make AdGuard Home DNS bypass the VPN tunnel](https://docs.gl-inet.com/router/en/4/tutorials/how_to_make_adguard_home_dns_bypass_vpn/). The domain-name tutorial requires adding `dns server 1 address 10.8.0.1` to the exported client file on v4.7 and earlier only.

## VPN speed troubleshooting

The FAQ [Why is my VPN speed slower than expected?](https://docs.gl-inet.com/router/en/4/faq/why_is_my_vpn_speed_slow/) says 30–50% of advertised maximum is normal, and lists these factors:

| Factor | What the docs say |
| --- | --- |
| Router CPU | Encryption adds load; faster CPUs sustain more throughput. Published figures are local-network tests; server mode is slower than client. |
| Distance and load | Longer paths add latency; congested servers slow everyone down. |
| Server upload | For a self-hosted tunnel, the server ISP's upload rate caps the client's download. |
| Protocol | OpenVPN and WireGuard differ in security and speed. |
| ISP throttling | Some ISPs throttle VPN traffic. |
| DNS | Some ISPs fail to resolve VPN domains; the FAQ suggests encrypted DNS in Network settings. |
| MTU | Some carriers limit packet size; the FAQ suggests changing the default MTU from 1420 to 1380 or 1280 in the VPN Client Options. |

## LAN-side access between sites

- [Access an OpenVPN client's LAN from the server](https://docs.gl-inet.com/router/en/4/tutorials/openvpn_server_access_client_lan_side/): add a route rule on the server (**VPN** -> **OpenVPN Server** -> **Route Rules** on v4.8 and higher, or the route icon in **VPN Dashboard** -> **VPN Server** on v4.7 and earlier) with the client's LAN subnet and tunnel IP, then enable remote LAN access on the client.
- [Access a WireGuard client's LAN from the server](https://docs.gl-inet.com/router/en/4/tutorials/wireguard_server_access_to_client_lan_side/): same pattern, with the tunnel IP read from the **Profiles** tab.
- [Securing RDP with WireGuard](https://docs.gl-inet.com/router/en/4/tutorials/secure_rdp_with_wireguard/) avoids exposing RDP by port forwarding, and [Build your own WireGuard home server with two GL.iNet routers](https://docs.gl-inet.com/router/en/4/tutorials/build_your_own_wireguard_home_server_with_two_glinet_routers/) covers the two-router setup.

## What users on r/glinet report

- A Beryl AX traveller reported quick setup and easy NordVPN configuration; Slate AX was the usual alternative in travel-VPN threads.
- A Flint 2 review reported WireGuard speeds of about 920 Mbps down and 940 Mbps up on a client.
- [WireGuard DNS not being used?](https://www.reddit.com/r/glinet/comments/171z7ux/wireguard_dns_not_being_used/) and [Wireguard does not use specified DNS](https://www.reddit.com/r/glinet/comments/1ang9cg/wireguard_does_not_use_specified_dns_weird/) report clients using local DNS even when the server's DNS is advertised.
- [Has anyone gotten Tailscale exit nodes to work on their Beryl AX?](https://www.reddit.com/r/glinet/comments/17abw21/has_anyone_gotten_tailscale_exit_nodes_to_work_on/) describes the router using the exit node while its clients do not.
Forum threads (titles only): [\[Feature request\] Replace Wireguard with AmneziaWG](https://forum.gl-inet.com/t/feature-request-replace-wireguard-with-amneziawg/44783), [VPN from Iran - blocked access](https://forum.gl-inet.com/t/vpn-from-iran-blocked-access/37769), [Tailscale cannot reach subnets on other devices](https://forum.gl-inet.com/t/tailscale-cannot-reach-subnets-on-other-devices/27063).

## Related pages

- [Internet & WAN](https://www.reddit.com/r/glinet/wiki/index/pages/internet-wan) — WAN, DDNS and port forwarding for VPN servers.
- [DNS & AdGuard](https://www.reddit.com/r/glinet/wiki/index/pages/dns-adguard) — DNS modes and AdGuard Home.
- [Models](https://www.reddit.com/r/glinet/wiki/index/pages/models) — router table.
- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting) and [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [VPN Dashboard (Firmware v4.7 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.7/)
- [VPN Dashboard (Firmware v4.8)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/)
- [VPN Dashboard (Firmware v4.9 and later)](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard/)
- [VPN Client Profile](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_client_profile/)
- [Set Up OpenVPN Server on GL.iNet Routers](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
- [How to use VPN Cascading on GL.iNet routers?](https://docs.gl-inet.com/router/en/4/tutorials/how_to_use_vpn_cascading_on_glinet_routers/)
- [How to set up VPN Obfuscation on GL.iNet routers](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_vpn_obfuscation_on_glinet_routers/)
- [AmneziaWG Obfuscation on GL.iNet routers](https://docs.gl-inet.com/router/en/4/faq/amneziawg_obfuscation/)
- [OpenVPN DCO](https://docs.gl-inet.com/router/en/4/faq/openvpn_dco/)
- [Why is my VPN speed slower than expected?](https://docs.gl-inet.com/router/en/4/faq/why_is_my_vpn_speed_slow/)
- [How to access OpenVPN client LAN side from Server](https://docs.gl-inet.com/router/en/4/tutorials/openvpn_server_access_client_lan_side/)
- [WireGuard DNS not being used? (r/glinet)](https://www.reddit.com/r/glinet/comments/171z7ux/wireguard_dns_not_being_used/)
- [Tailscale (GL.iNet router docs)](https://docs.gl-inet.com/router/en/4/interface_guide/tailscale/)
- [Tailscale CLI reference (Tailscale docs)](https://tailscale.com/docs/reference/tailscale-cli)
- [How to advertise custom subnets in Tailscale? (forum.gl-inet.com)](https://forum.gl-inet.com/t/how-to-advertise-custom-subnets-in-tailscale/65853)
- [Tailscale 'Exit Node' on GL.iNet Routers? (forum.gl-inet.com)](https://forum.gl-inet.com/t/tailscale-exit-node-on-gl-inet-routers/49088)
- [Tailscale Exit Node - MT6000 (forum.gl-inet.com)](https://forum.gl-inet.com/t/tailscale-exit-node-mt6000/64788)
