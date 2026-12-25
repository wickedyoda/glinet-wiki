# Internet and WAN

GL.iNet routers reach the internet through Ethernet WAN, Wi-Fi repeater, USB tethering or cellular, and can combine methods with Multi-WAN. Each method has a section under **INTERNET** in the web Admin Panel. Where a procedure differs by firmware version, the split is noted below.

## The Internet page

The [Internet](https://docs.gl-inet.com/router/en/4/interface_guide/internet/) page shows a status diagram above a list of up to four access methods (availability varies by model). The left side shows the current status: solid green for active, dashed gray for no connection, and solid white with a yellow exclamation mark for connected without internet access. The middle shows the router model and feature status (green enabled, gray disabled, white for VPN or Tor connecting); hovering over a Wi-Fi icon shows its QR code. The right side lists connected clients, wireless above and wired below. A setup wizard has been available since firmware v4.7 via the book icon in the top-right corner.

## Ethernet WAN

Connect the WAN port to an upstream device (ISP modem, router, switch or Ethernet jack). **INTERNET** -> **Ethernet** displays Protocol, IP Address, Gateway and DNS Server when the connection succeeds.

| Protocol | When it applies |
| --- | --- |
| DHCP | Default and most common; assigns addresses automatically |
| Static | Your ISP provides a fixed IP, or you set IP address, Gateway and Netmask manually |
| PPPoE | Used by most ISPs that supply a modem plus a username and password |

Optional advanced settings:

- **VLAN ID:** required only when the provider's server requires a specific tagged VLAN ID.
- **TTL:** valid only for IPv4. The router decrements client TTL by 1 by default; to override or spoof it, set a fixed value — enter the desired effective TTL plus 1 for most models, while the Mudi 7 (GL-E5800) applies the entered value unchanged.
- **HL:** the IPv6 Hop Limit, equivalent to TTL in IPv4.
- **MTU:** default 1500 bytes.

Ethernet WAN is not required when using the router as a VPN client: any WAN source works and the tunnel covers the LAN and WLAN ([FAQ](https://docs.gl-inet.com/router/en/4/faq/do_i_have_to_configure_ethernet_wan_when_using_vpn/)).

## Repeater

Repeater connects the router to an existing wireless network such as hotel or cafe Wi-Fi. It runs in WISP mode by default, creating its own subnet and acting as a firewall between you and the public network. Go to **INTERNET** -> **Repeater**, click **Connect**, choose the network and enter the password.

- The list shows the Wi-Fi channels your router supports; a network using other channels may not appear, so use **Join Other Network** instead.
- When scanning for an iPhone Personal Hotspot, keep the iPhone screen unlocked so its beacon keeps transmitting.

See the [Repeater guide](https://docs.gl-inet.com/router/en/4/interface_guide/internet_repeater/).

## USB tethering

Sharing a phone's connection over USB is called tethering; host-less modems also work in tethering mode. Connect the phone, then go to **INTERNET** -> **Tethering** and click **Connect**; **Advanced** exposes TTL, HL and MTU. On iPhone, trust the device and enable **Allow Others to Join** under Settings -> Personal Hotspot; on Android, enable USB Tethering under Settings -> Network & Internet -> Personal Hotspot (location varies by brand).

The [tethering guide](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/) warns that some carriers limit or charge extra for tethering, and that the router must use an adapter matching its voltage and current rating or tethering may fail or disconnect. For a USB dongle, use **INTERNET** -> **Tethering** for a host-less dongle or **INTERNET** -> **Cellular** for a dongle in standard USB modem mode.

## Cellular

Most GL.iNet routers support cellular through a built-in 4G/5G module with SIM slot(s), or through a USB dongle on non-cellular models. Some SIM cards must be activated in a smartphone before first use. Setup guides are versioned: [v4.10 and later](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.10/), [v4.8–v4.9](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular/) and [v4.7 and earlier](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.7/).

## Multi-WAN

Under **NETWORK** -> **Multi-WAN** you can configure several access methods so the router switches to another when one is unavailable, or uses several simultaneously in a set ratio. Models without Wi-Fi (for example GL-MT2500/GL-MT2500A) support only Ethernet, Tethering and Cellular; models without a USB port (for example GL-B3000) support only Ethernet and Repeater. See [Multi-WAN](https://docs.gl-inet.com/router/en/4/interface_guide/multi-wan/).

Routers support up to 5 virtual interfaces (the GL-MT6000 exposes Ethernet 1, Ethernet 2, Repeater, Tethering and Cellular). Status is tracked with **ping** (or **httping** on v4.3 and earlier) or by physical link if **Enable Interface Status Track** is disabled. **Detection Mode** (renamed from Low Data Mode in v4.7) offers Normal, Low Data and Strict; Low Data traces only after an interface error and suits limited data plans, while Strict judges status only from a detection command to a public IP.

## Ethernet port role and WAN-to-LAN

The Ethernet Port page shows link status, negotiated speed, MAC address and port role. See [Ethernet Port (v4.10+)](https://docs.gl-inet.com/router/en/4/interface_guide/ethernet_port_v4.10/) and [Ethernet Port (v4.7–v4.9)](https://docs.gl-inet.com/router/en/4/interface_guide/ethernet_port/).

To turn the WAN port into a LAN port — useful in repeater mode, where it is idle — follow [Change WAN to LAN](https://docs.gl-inet.com/router/en/4/faq/change_wan_to_lan/):

- **Firmware 4.10:** leave WAN unconnected, open **INTERNET** -> **Ethernet 1** gear icon, then the gear under the WAN port, choose **LAN** and **Apply**.
- **Firmware 4.7–4.9:** open **INTERNET** -> **Ethernet** gear icon to reach **Port Management**, set the port to **LAN** and **Apply**. Wi-Fi may disconnect temporarily.
- **Firmware 4.6 and earlier:** under **INTERNET** -> **Ethernet**, click **Change to LAN** and **Apply**.

Switch back in the Ethernet Port page, or press RESET for 4 seconds to restart the WAN interface.

## Subnet conflict

Connecting a home router to the WAN port can show: "LAN subnet is in conflict with the WAN subnet. Please Change LAN Subnet to a different address." This occurs when the home router uses the same LAN IP as the GL.iNet router. Per [How to resolve a LAN subnet conflict](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/), click **Change LAN Subnet**, change the number after the second dot (default 8) to another value such as 192.168.10.1, click **Apply**, then log in at the new address if the page does not redirect.

## No internet after replacing an old router

If the router fails to obtain an IP address by DHCP or PPPoE from the modem, the ISP may have **MAC binding** enabled, allowing only the previous router's MAC. The [FAQ](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/) suggests cloning the old router's MAC to the GL.iNet router, rebooting the modem (power off for 30 minutes if needed), or asking the ISP to reset the modem.

## Captive portal hotspots

A captive portal is a web page public hotspots require you to interact with before granting internet access. Per [Connect a GL.iNet router to public hotspots with a Captive Portal](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/), using the router behind the hotspot keeps traffic behind the router's VPN instead of configuring a VPN on every device, and lets multiple devices share a hotspot that sees the router as one device.

Connect a phone or computer to the router at `192.168.8.1`, then join the hotspot via Repeater. If the portal does not open, enable **Public Hotspot Login Mode** and **Camouflage** on the Join Network page (available only in firmware v4.6 and above).

- **Auto-Enable Login Mode for Public Hotspots** (since v4.6) makes the router enter login mode when it joins a hotspot without internet; some services are suspended and DNS mode switches to automatic, which may leak activity to the hotspot provider.
- **Enable Camouflage** makes the router emulate the MAC address of the client device you used to reach the admin panel.
- **MAC Mode** selects which MAC the router joins the hotspot with.

## IPv6

Go to **NETWORK** -> **IPv6** to enable and configure IPv6. WAN interfaces obtain addresses via DHCPv6. Modes are **Native**, **Passthrough**, **NAT6** and **Static IPv6**; DNS acquisition is **Automatic** or **Manual**. The docs warn that manual IPv6 DNS may cause lookup failures and that some features (Port Forwarding, GoodCloud, GoodPAS) do not yet support IPv6. See [IPv6](https://docs.gl-inet.com/router/en/4/interface_guide/ipv6/).

## Dynamic DNS

DDNS maps a domain name to a dynamic IP address and requires a public IP address. Under **APPLICATIONS** -> **Dynamic DNS**, enable DDNS, accept the terms and **Apply**; check in **Security Settings** that your remote access protocol is enabled. Record synchronisation between DNS servers can take up to 10 minutes. If DDNS and a VPN client are both enabled, ensure **Services From GL.iNet Use VPN** is disabled. See [Dynamic DNS](https://docs.gl-inet.com/router/en/4/interface_guide/ddns/).

## Checking for a public IP address

A public IP address is needed to host a website, run a VPN server or expose online services. The [tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address/) gives two methods: ask your ISP, or compare the WAN IP in the router admin panel (log in at `192.168.8.1`) with the result of searching `what is my ip`. If they match, you have a public IP. Without one, the docs suggest an intranet penetration tool.

## Community questions

Users on r/GlInet report recurring issues around these settings:

- Repeater mode finding SSIDs only when 2.4 GHz was selected on Beryl AX (GL-MT3000). [Post](https://www.reddit.com/r/GlInet/comments/1axvgdm/disappointed_with_beryl_ax/)
- Multi-WAN failover switching to a SIM when the home connection dropped but not switching back to the repeater (GL-X3000). [Post](https://www.reddit.com/r/GlInet/comments/19ayqnn/autoswitching_networks_in_glx3000_switches_from/)

Forum threads on these subjects include:

- Forum thread: [GL-X3000 - Bridge Mode WAN IP Passthrough](https://forum.gl-inet.com/t/gl-x3000-bridge-mode-wan-ip-passthrough/32715)

## Related pages

- [Wi-Fi and Wireless](https://www.reddit.com/r/GlInet/wiki/index/pages/wifi)
- [DNS and AdGuard Home](https://www.reddit.com/r/GlInet/wiki/index/pages/dns-adguard)
- [Troubleshooting](https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting)
- [Home](https://www.reddit.com/r/GlInet/wiki/index)

## Sources

- [Internet](https://docs.gl-inet.com/router/en/4/interface_guide/internet/)
- [Connect to the Internet via an Ethernet cable](https://docs.gl-inet.com/router/en/4/interface_guide/internet_ethernet/)
- [Connect to the Internet via Repeater](https://docs.gl-inet.com/router/en/4/interface_guide/internet_repeater/)
- [Connect to the Internet via USB tethering](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/)
- [Connect to the Internet via cellular (v4.10)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.10/)
- [Multi-WAN](https://docs.gl-inet.com/router/en/4/interface_guide/multi-wan/)
- [Change WAN to LAN](https://docs.gl-inet.com/router/en/4/faq/change_wan_to_lan/)
- [How to resolve a LAN subnet conflict?](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/)
- [No Internet after replacing the old router](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/)
- [Connect a GL.iNet router to public hotspots with a Captive Portal](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/)
- [IPv6](https://docs.gl-inet.com/router/en/4/interface_guide/ipv6/)
- [Dynamic DNS](https://docs.gl-inet.com/router/en/4/interface_guide/ddns/)
