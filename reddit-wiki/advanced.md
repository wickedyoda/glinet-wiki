# Advanced Settings

Beyond basic setup, the web Admin Panel exposes SSH, LuCI, scheduled tasks, plug-ins, firewall and ACL rules, acceleration and queuing controls, and options such as subnet, NAT mode and Drop-in Gateway.

## SSH login

SSH is the router's command-line interface; the [SSH login guide](https://docs.gl-inet.com/router/en/4/tutorials/ssh_log_in_to_the_router/) covers Windows via Command Prompt, PowerShell, Bitvise or PuTTY. Connect to the router's network, open Command Prompt (Win + R, type `cmd`), enter `ssh root@192.168.8.1` (the default IP; use your own if changed), then the admin password, which does not display. In PowerShell, run as administrator, enter the same command, type `yes` at the host-key prompt, then the password.

Documented errors: **Connection timed out** — reconnect to Wi-Fi or the LAN port and retry. **Permission denied** — check the password; if forgotten, hold RESET for 10 seconds. **Host key verification failed / REMOTE HOST IDENTIFICATION HAS CHANGED** — the router's key changed after a reset or firmware update, or you previously connected to another router; the guide points to the `known_hosts` file in your `.ssh` folder.

## LuCI and Advanced Settings

LuCI is the OpenWrt web interface for advanced settings, maintained by OpenWrt; GL.iNet states it is not responsible for LuCI maintenance ([What is LuCI?](https://docs.gl-inet.com/router/en/4/faq/what_is_luci/)). Go to **SYSTEM -> Advanced Settings**, click **Go To LuCI**, and log in with the admin panel password. Through GoodCloud, firmware v4.7 and later lets you open LuCI directly: under **Devices -> Bound Devices**, open Remote Web Access, change port 80 to **8080** and log in. For firmware v4.6 or below, remote access opens the GL.iNet Admin Panel first, and **SYSTEM -> Advanced Settings** leads on to LuCI ([LuCI via GoodCloud](https://docs.gl-inet.com/router/en/4/tutorials/how_to_access_the_luci_interface_via_goodcloud/)). 

## Scheduled Tasks

**SYSTEM -> Scheduled Tasks** schedules daily LED on/off, router restarts, Wi-Fi enable/disable and TX power switching ([Scheduled Tasks](https://docs.gl-inet.com/router/en/4/interface_guide/scheduled_tasks/)). Synchronise the Time Zone first; a task does not run while the device is off. Touchscreen models (e.g. GL-BE3600 Slate 7) can schedule the LCD display. Wi-Fi bands support **Turn On/Off** and **Switch TX Power**, except MLO Wi-Fi (on/off only).

## Plug-ins

**APPLICATIONS -> Plug-ins** manages OpenWrt packages; install or remove packages as needed. Click **Update** before using third-party plug-ins, but do not update pre-installed plug-ins from official GL.iNet firmware (examples: `nginx`, `adguard home`, `tailscale`). User-installed third-party plug-ins can be updated, but GL.iNet is not liable for their security issues ([Plug-ins](https://docs.gl-inet.com/router/en/4/interface_guide/plugins/)).

## Firewall

The [Firewall](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/) page applies to firmware v4.5 and earlier: **NETWORK -> Firewall** holds Port Forwarding, Open Ports on Router and DMZ. From v4.6 these are split, with Port Forwarding and DMZ on the Port Forwarding page and Open Ports on the Security page. Port forward rules take a name, protocol, external zone and port, internal zone, IP and port, and an enable toggle; VPN zones appear only once a VPN is configured. DMZ exposes one computer to the Internet, redirecting all inbound packets to the selected internal IP.

## ACL

ACL was introduced in firmware v4.9 under **SECURITY -> ACL**. Rules match protocol (`Any`, `TCP`, `UDP`, `TCP+UDP`, `ICMP`), IP type (`IPv4 & IPv6`, `IPv4`, `IPv6`), source and destination zones with optional addresses, and an action of Accept or Block ([ACL](https://docs.gl-inet.com/router/en/4/interface_guide/acl/)). Conflicting rules resolve by priority. ACL allows or blocks access for security, whereas port forwarding redirects external traffic to a device inside the LAN.

## MAC address

The [MAC Address](https://docs.gl-inet.com/router/en/4/interface_guide/mac_address/) page covers firmware v4.5 and earlier; it was named MAC Clone until v4.2, and from v4.6 Ethernet and Repeater MAC settings moved to the Ethernet Port and Repeater pages. You can view the factory MAC, clone a client's MAC, enter one manually or generate a random one. Each port's MAC can be set separately where multiple Ethernet ports can serve as WAN, and is valid only while that port is WAN. One documented use is a random MAC on a public hotspot.

## Network and hardware acceleration

Network acceleration reduces CPU load and speeds up forwarding, but while it is enabled, **Client Speed and Traffic Statistics** and **Client Speed Limit** do not work properly ([Network Acceleration](https://docs.gl-inet.com/router/en/4/interface_guide/network_acceleration/)). **NETWORK -> Network Acceleration** offers three modes: Auto, which switches between the other two by usage; Hardware Acceleration, for Ethernet and Repeater, offloading NAT, forwarding and checksums to NPU/HWNAT hardware; and Software Acceleration, for Cellular, using the CPU with optimised kernels or drivers. The older [Hardware Acceleration](https://docs.gl-inet.com/router/en/4/interface_guide/hardware_acceleration/) guide applies to firmware v4.2 and earlier and states the trade-off: with hardware NAT, packets bypass the kernel queuing discipline SQM uses, so SQM and per-client shaping are not applied.

## SQM and QoS

Both were introduced in firmware v4.9 under **FLOW CONTROL** ([SQM](https://docs.gl-inet.com/router/en/4/interface_guide/sqm/), [QoS](https://docs.gl-inet.com/router/en/4/interface_guide/qos/)). SQM minimises latency and bufferbloat; QoS prioritises critical activities such as video calls and gaming during congestion. Constraints: neither applies in Drop-in Gateway mode; SQM and QoS cannot run simultaneously; neither works with Network Acceleration, which is disabled automatically; they affect traffic passing through the router as a gateway, not inbound traffic when the router is a VPN server; SQM is resource-intensive and may reduce peak throughput on high-speed connections; and some models such as Mango 2 (GL-MG1300) do not support them due to insufficient memory. From firmware v4.11, SQM takes WAN bandwidth in Mbps (or **Run Speedtest**) and a queue discipline, with **cake** recommended and Cake Autorate available; QoS offers a scheduling policy including Device Priority. Supported models are newer models only (Flint 2, Flint 3, Flint 3e, Flint 4, Slate 7, Slate 7 Pro, Brume 3, Beryl 7, Mudi 7, Beryl AX); older models such as Flint, Slate AX, Opal, Beryl, Brume 2 and AXT1800 are not.

## DPI Engine

DPI analyses packet payloads against a signature library to classify applications and websites, running locally on the router and integrated with Netify's online-updated database ([DPI Engine](https://docs.gl-inet.com/router/en/4/interface_guide/dpi_engine/)). Enabling it under **FLOW CONTROL -> DPI Engine** disables Network Acceleration and enables Data Statistics and Content Filter. The page applies to firmware v4.9 to v4.10; from v4.11 it is removed and the DPI database version appears on the Upgrade page. In Drop-in Gateway mode, DPI features and SQM do not take effect.

## Drop-in Gateway

Drop-in Gateway extends an existing primary router without replacing it: the primary router's LAN port connects to the GL.iNet router's WAN port, and client traffic is forwarded through the GL.iNet router for processing before returning ([Drop-in Gateway](https://docs.gl-inet.com/router/en/4/interface_guide/drop-in_gateway/)). Documented uses include filtering ads with AdGuard Home, running a VPN client and encrypted DNS. Existing settings such as SSID and password are preserved, and all or only selected clients can be routed through it. Higher-memory models such as GL-MT2500 and GL-MT5000 are recommended.

## NAT settings and NAT type for gaming

NAT Settings has been available since firmware v4.5 and was renamed NAT Mode in v4.9; it is under **NETWORK -> NAT Settings** or **SECURITY -> NAT Mode** ([NAT Settings](https://docs.gl-inet.com/router/en/4/interface_guide/nat_settings/)). **Full Cone NAT** improves peer-to-peer stability for gaming and streaming and reduces latency, at the cost of lower security because device ports are exposed publicly. **SIP ALG** adjusts VoIP/SIP call data for NAT traversal across multiple NAT layers; poor implementations may cause one-way audio, dropped calls or calls going to voicemail. For gaming, the [NAT type tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_change_the_nat_type_on_gaming/) notes that game developers often recommend UPnP for a better NAT type but that UPnP carries security risks, and offers DMZ or port forwarding instead: check the Client list for the console's IP, then enable DMZ with that IP or forward ports under **Network -> Port Forwarding** (examples: UDP 3074 and 3478-3479 plus TCP 1935 and 3478-3480 for PS5; UDP 88 and 3074 plus TCP 3074 for Xbox).

## LAN and subnet

Configuration has moved across releases: the [Subnet](https://docs.gl-inet.com/router/en/4/interface_guide/subnet/) page appeared on Flint 4 (GL-BE14000) with firmware v4.9 and rolled out to more models in v4.10; [LAN for v4.11 and later](https://docs.gl-inet.com/router/en/4/interface_guide/lan_4.11/) and [LAN for v4.9 and earlier](https://docs.gl-inet.com/router/en/4/interface_guide/lan/) cover the rest. The page centralises the Main Network, Guest Network, IoT Network and custom VLAN Networks. Main Network options: subnet within `192.168.0.0/16`, `172.16.0.0/12` or `10.0.0.0/8`; router IP `192.168.8.1` by default; netmask `255.255.255.0` or `255.255.0.0`; VLAN ID 1, which cannot be modified; AP Isolation, for Wi-Fi clients only; DHCP server enabled by default with adjustable range, lease time, gateway and DNS servers; and Address Reservation. Related pages: [Ethernet Port](https://docs.gl-inet.com/router/en/4/interface_guide/ethernet_port/), [Ethernet Port (v4.10)](https://docs.gl-inet.com/router/en/4/interface_guide/ethernet_port_v4.10/), [UPnP](https://docs.gl-inet.com/router/en/4/interface_guide/upnp/), [Clients](https://docs.gl-inet.com/router/en/4/interface_guide/clients/) and [System Overview](https://docs.gl-inet.com/router/en/4/interface_guide/system_overview/).

## Community uses

Users on r/glinet describe practical tweaks built on these pages. These are community reports, not official guidance:

- One Flint 2 owner switched off Network Acceleration, installed SQM QoS (Piece of Cake) in LuCI, moved from an A to an A+ on bufferbloat tests and enabled IRQbalance ([Flint 2 UK thread](https://www.reddit.com/r/glinet/comments/18hjmvh/flint_2_finally_arrived_in_the_uk/)).
- A Beryl GL-MT3000 owner in repeater mode with a commercial VPN got the best latency with SQM applied to the `wgclient` interface after disabling network acceleration ([SQM for Beryl](https://www.reddit.com/r/glinet/comments/1851adq/sqm_for_beryl_glmt3000_read/)).
- An MT3000 owner could not find QoS settings in LuCI under the Network tab after firmware 4.5.0 ([They killed QoS?](https://www.reddit.com/r/glinet/comments/1apf1o9/they_killed_qos/)).
- A Wake-on-LAN attempt combined port forwarding and DDNS (no-ip), with the service not starting in LuCI and ports reported unreachable ([Wake on Lan setup](https://www.reddit.com/r/glinet/comments/16n29hx/wake_on_lan_wol_setup/)).

## Forum threads

Titles only.

- Forum thread: [Configuring SQM to reduce Bufferbloat](https://forum.gl-inet.com/t/configuring-sqm-to-reduce-bufferbloat/14125)
- Forum thread: [GL-MT6000 Flint 2 - SQM not shaping upload speed after a reboot](https://forum.gl-inet.com/t/gl-mt6000-flint-2-sqm-not-shaping-upload-speed-after-a-reboot/42980)
- Forum thread: [Setup VLANs on GL-MT6000](https://forum.gl-inet.com/t/setup-vlans-on-gl-mt6000/39989)
- Forum thread: [Can no longer ssh into router "no matching host key type found. Their offer: ssh-rsa"](https://forum.gl-inet.com/t/can-no-longer-ssh-into-router-no-matching-host-key-type-found-their-offer-ssh-rsa/20915)
- Forum thread: [Wireguard Server on router behind NAT](https://forum.gl-inet.com/t/wireguard-server-on-router-behind-nat/22915)

## Related pages

- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)
- [Security](https://www.reddit.com/r/glinet/wiki/index/pages/security)
- [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [SSH Log in to the Router](https://docs.gl-inet.com/router/en/4/tutorials/ssh_log_in_to_the_router/)
- [What is LuCI?](https://docs.gl-inet.com/router/en/4/faq/what_is_luci/)
- [Scheduled Tasks](https://docs.gl-inet.com/router/en/4/interface_guide/scheduled_tasks/)
- [Plug-ins](https://docs.gl-inet.com/router/en/4/interface_guide/plugins/)
- [Firewall](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/)
- [ACL](https://docs.gl-inet.com/router/en/4/interface_guide/acl/)
- [Network Acceleration](https://docs.gl-inet.com/router/en/4/interface_guide/network_acceleration/)
- [SQM (Smart Queue Management)](https://docs.gl-inet.com/router/en/4/interface_guide/sqm/)
- [QoS (Quality of Service)](https://docs.gl-inet.com/router/en/4/interface_guide/qos/)
- [DPI Engine](https://docs.gl-inet.com/router/en/4/interface_guide/dpi_engine/)
- [Drop-in Gateway](https://docs.gl-inet.com/router/en/4/interface_guide/drop-in_gateway/)
