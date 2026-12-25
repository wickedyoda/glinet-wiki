# FAQ

This page collects the questions that recur on r/GlInet and on the GL.iNet forum, with short answers, a link to the official documentation page covering the topic, and a pointer to the wiki page that goes deeper. Where the evidence is a subreddit discussion rather than documentation, the entry says so and links the thread; those threads record what users report, not what GL.iNet states.

## Buying and choosing a model

**Which travel router should I get — Slate AX or Beryl AX?**
This is one of the most repeated comparisons in the subreddit archive. The [Models](https://www.reddit.com/r/GlInet/wiki/index/pages/models) page lists both with links to their official user guides. Threads asking the question include [Slate AX or Beryl AX?](https://www.reddit.com/r/GlInet/comments/1agodo7/feedback_requested_did_my_research_still_cant/) and [Recommend me a Portable Router](https://www.reddit.com/r/GlInet/comments/12ueot5/recommend_me_a_portable_router/); the forum thread [Differences GL-MT3000 and GL-AXT1800](https://forum.gl-inet.com/t/differences-gl-mt3000-and-gl-axt1800/25503) carries the same subject.

**What is the difference between Opal and Beryl?**
Both are portable routers; the [Models](https://www.reddit.com/r/GlInet/wiki/index/pages/models) page lists them with links to their official user guides. The question appears in the subreddit as [Opal VS Beryl](https://www.reddit.com/r/GlInet/comments/qmjzs3/opal_vs_beryl/) and in [Recommend me a Portable Router](https://www.reddit.com/r/GlInet/comments/12ueot5/recommend_me_a_portable_router/), which compares Slate Plus, Opal and Beryl.

**Is a travel router better than installing the VPN app on each device?**
The subreddit archive has this question in [What's the difference between running a VPN through a gl.inet router vs software?](https://www.reddit.com/r/GlInet/comments/1dm17yp/whats_the_difference_between_running_a_vpn/) and in [BERYL AX / BRUNE2 vs. ASUS Wireguard - H2H Testing](https://www.reddit.com/r/GlInet/comments/194hokz/beryl_ax_brune2_vs_asus_wireguard_h2h_testing/). The documented VPN guides are [Set Up WireGuard Client on GL.iNet Routers](https://docs.gl-inet.com/router/en/4/interface_guide/wireguard_client_v4.6/) and [Set Up OpenVPN Client on GL.iNet Routers](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/); see [VPN & remote access](https://www.reddit.com/r/GlInet/wiki/index/pages/vpn).

## Power, travel and connectivity

**Which models support mesh?**
The documentation includes a [Mesh](https://docs.gl-inet.com/router/en/4/interface_guide/mesh/) page and mesh models are listed under [Models](https://www.reddit.com/r/GlInet/wiki/index/pages/models). The forum thread [What gl-inet routers can be configured in a mesh](https://forum.gl-inet.com/t/what-gl-inet-routers-can-be-configured-in-a-mesh/46546) exists on the same subject (title only).

**How do I log in through a hotel, airport or ship captive portal?**
The documentation has a dedicated page: [Connect a GL.iNet router to public hotspots with a Captive Portal](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/). Community threads on the same problem include [How and when does the captive portal support work?](https://www.reddit.com/r/GlInet/comments/w12piq/how_and_when_does_the_captive_portal_support_work/), [How to connect to internet of password less wifi that has login portal?](https://www.reddit.com/r/GlInet/comments/zkequq/how_to_connect_to_internet_of_password_less_wifi/), [Way to avoid captive portals (hotel, airplane, cruise ships)](https://www.reddit.com/r/GlInet/comments/1e0ps9a/way_to_avoid_captive_portals_hotel_airplane/) and [PSA for GL.iNet Regarding Cruise Ships](https://www.reddit.com/r/GlInet/comments/1cr14hc/psa_for_glinet_regarding_cruise_ships/). See [Internet & WAN](https://www.reddit.com/r/GlInet/wiki/index/pages/internet-wan).

**Can I tether a phone over USB and output Ethernet?**
USB tethering is a documented connection type: [Connect to the Internet via USB tethering](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/). The question is asked in [Adding GL-inet Mango to existing set-up](https://www.reddit.com/r/GlInet/comments/ltcjtk/adding_glinet_mango_to_existing_setup/). See [Internet & WAN](https://www.reddit.com/r/GlInet/wiki/index/pages/internet-wan).

**Does the router work on 5G modems and dongles?**
The subreddit asks this in [Anyone using Beryl / AX + 5G modem? What's your experience like?](https://www.reddit.com/r/GlInet/comments/17fhenc/anyone_using_beryl_ax_5g_modem_whats_your/) and [New GL-X3000 Spitz AX owner (T-Mobile Home Internet)](https://www.reddit.com/r/GlInet/comments/15ukqvv/new_glx3000_spitz_ax_owner_tmobile_home_internet/). For built-in cellular models see [Cellular](https://www.reddit.com/r/GlInet/wiki/index/pages/cellular).

## VPN and DNS

**Does the WireGuard client use the DNS server configured on the VPN?**
Users report the opposite in [WireGuard DNS not being used?](https://www.reddit.com/r/GlInet/comments/171z7ux/wireguard_dns_not_being_used/) and the forum thread [How to ensure Wireguard DNS always works?](https://forum.gl-inet.com/t/how-to-ensure-wireguard-dns-always-works/34569) (titles only). The eSIM troubleshooting page describes switching **NETWORK** > **DNS** to **Manual DNS** and setting public resolvers for testing. See [DNS & AdGuard](https://www.reddit.com/r/GlInet/wiki/index/pages/dns-adguard).

**The WireGuard server starts but nobody can connect.**
The page [What should I do if the WireGuard server is not working properly](https://docs.gl-inet.com/router/en/4/faq/wireguard_server_is_not_working/) starts by checking port forwarding on the primary router: forward its HTTPS port (443) to the GL.iNet router's WAN IP, enable **Dynamic DNS** under **Applications**, enable **HTTPS Remote Access** under **System** > **Security** > **Remote Access Control**, then open the saved hostname from another network. If the GL.iNet login screen appears, port forwarding works. The page also covers a connected client that cannot reach the Internet. Setup is documented at [Set Up WireGuard Server on GL.iNet Routers](https://docs.gl-inet.com/router/en/4/interface_guide/wireguard_server/); see [VPN & remote access](https://www.reddit.com/r/GlInet/wiki/index/pages/vpn).

**Why is my VPN speed slower than expected?**
The documentation has a page with this exact title: [Why is my VPN speed slower than expected?](https://docs.gl-inet.com/router/en/4/faq/why_is_my_vpn_speed_slow/). A subreddit example is [Why is my Slate AX so slow?](https://www.reddit.com/r/GlInet/comments/1d4co0k/why_is_my_slate_ax_so_slow/), which compares throughput through a WireGuard client with a direct Ethernet connection. See [VPN & remote access](https://www.reddit.com/r/GlInet/wiki/index/pages/vpn).

**How do I force all traffic through the VPN?**
The docs FAQ includes [How to let all data go through VPN?](https://docs.gl-inet.com/router/en/4/faq/block_non_vpn_traffic/). Related questions in the archive include [Can I use 2x Beryl AX for travel routers?](https://www.reddit.com/r/GlInet/comments/13dy36c/can_i_use_2x_beryl_ax_for_travel_routers_or_do_i/) and [Has anyone gotten Tailscale exit nodes to work on their Beryl AX?](https://www.reddit.com/r/GlInet/comments/17abw21/has_anyone_gotten_tailscale_exit_nodes_to_work_on/). See [VPN & remote access](https://www.reddit.com/r/GlInet/wiki/index/pages/vpn).

**Do I have to configure Ethernet WAN when using a VPN?**
The docs page [Do I have to configure Ethernet WAN when using VPN?](https://docs.gl-inet.com/router/en/4/faq/do_i_have_to_configure_ethernet_wan_when_using_vpn/) covers this.

## Installing, replacing and reconnecting

**I replaced my old router with a GL.iNet router and have no Internet.**
The official page [What should I do if I have no Internet after replacing the old router with a GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/) explains that the new router may fail to get an address by DHCP or PPPoE because the ISP has **MAC binding** enabled for the previous router's MAC. It suggests cloning the old router's MAC address, rebooting the modem (powering it off for 30 minutes if a reboot does not help), or asking the ISP to reset the modem. General connection checks are on [Internet Connection Troubleshooting FAQ](https://docs.gl-inet.com/router/en/4/faq/internet_connection_troubleshooting/).

**Where do I find my MAC address for a hotel or campus whitelist?**
The page [How can I find all MAC addresses of my device?](https://docs.gl-inet.com/router/en/4/faq/how_can_i_know_the_lan_wifi_mac/) explains that each interface has its own MAC: the WAN MAC is on the bottom label, and `ifconfig` over SSH lists the rest (`eth0` WAN, `eth1`/`eth2` LAN, `wlan0-1` 2.4 GHz, `wlan1` 5 GHz). Device ID and serial number are covered by [Where to find the Device ID, MAC address and Serial Number?](https://docs.gl-inet.com/router/en/4/faq/where_to_find_the_device_id_mac_sn/).

**LAN and WAN subnet conflict.**
There is a docs page titled [How to resolve a LAN subnet conflict?](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/).

**Repeater mode cannot see any Wi-Fi networks.**
Users on r/GlInet report this on Beryl AX after firmware updates: one report notes scanning worked only when set to 2.4 GHz in [Disappointed with Beryl AX](https://www.reddit.com/r/GlInet/comments/1axvgdm/disappointed_with_beryl_ax/), and another describes clients dropping when the router roams between host access points in [Beryl AX woes](https://www.reddit.com/r/GlInet/comments/1cqcln1/beryl_ax_woes/). A separate report on Beryl (GL-MT1300) with 4.3.7 says a later firmware snapshot fixed connectivity in [No idea how or why this fixed my Beryl](https://www.reddit.com/r/GlInet/comments/17hm2y9/no_idea_how_or_why_this_fixed_my_beryl/). See [Wi-Fi](https://www.reddit.com/r/GlInet/wiki/index/pages/wifi) and [Troubleshooting](https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting).

## Accounts, SIM and firmware

**An eSIM profile will not install.**
The page [What should I do if eSIM profile installation fails?](https://docs.gl-inet.com/router/en/4/faq/esim_profile_installation_failed/) lists checks in order: confirm the router has Internet; set **NETWORK** > **DNS** to **Manual DNS** with a public resolver; disable AdGuard Home; confirm the profile or QR code is unused and unexpired; check the activation code starts with `LPA:`; check whether a confirmation code is required; then export the eSIM log and send it to support. See [Cellular](https://www.reddit.com/r/GlInet/wiki/index/pages/cellular).

**After a factory reset, what is the default admin password?**
This appears as a forum topic title, [GL-AXT1800 After Factory Reset What is my default Admin password](https://forum.gl-inet.com/t/gl-axt1800-after-factory-reset-what-is-my-default-admin-password/32087) (title only). Admin-panel access and password rules are covered on [Security](https://www.reddit.com/r/GlInet/wiki/index/pages/security) and [Getting started](https://www.reddit.com/r/GlInet/wiki/index/pages/getting-started).

**How do I get firmware, upgrade, or recover a router that will not boot?**
Documentation pages exist for each step: [How to download the firmware for my GL.iNet router?](https://docs.gl-inet.com/router/en/4/faq/how_to_download_firmware/), [How to upgrade to firmware 4.x?](https://docs.gl-inet.com/router/en/4/faq/upgrade_to_4/), [Using Uboot to unbrick your router](https://docs.gl-inet.com/router/en/4/faq/debrick/), [Upgrade U-Boot Version](https://docs.gl-inet.com/router/en/4/faq/upgrade_uboot_version/), [Stuck on "Installing" during firmware update](https://docs.gl-inet.com/router/en/4/faq/stuck_on_installing_during_firmware_update/), [Stuck on "Reverting" during firmware reset](https://docs.gl-inet.com/router/en/4/faq/stuck_on_reverting_during_firmware_reset/) and [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/). The wiki's [Firmware updates & recovery](https://www.reddit.com/r/GlInet/wiki/index/pages/firmware) page collects the workflows. Model-specific notices also exist, for example the docs page [Problem Notification for GL-MT2500/GL-X3000/GL-XE3000](https://docs.gl-inet.com/router/en/4/faq/problem_notification_for_mt2500_x3000_xe3000/).

**Can I install vanilla OpenWrt?**
Forum threads exist on the subject for individual models: [How-To: Installing Vanilla OpenWRT on GL X3000](https://forum.gl-inet.com/t/how-to-installing-vanilla-openwrt-on-gl-x3000/45404) and [How to install OpenWrt on Flint2?](https://forum.gl-inet.com/t/how-to-install-openwrt-on-flint2/39374) (titles only). See [Advanced & LuCI](https://www.reddit.com/r/GlInet/wiki/index/pages/advanced).

**The router will not reach the admin panel.**
The docs page [Cannot access web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/) covers this. See [Troubleshooting](https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting).

## KVM devices

Most KVM documentation pages are troubleshooting entries, collected under the KVM [FAQ](https://docs.gl-inet.com/kvm/en/faq/). Examples by title: [remote screen goes blank or shows no HDMI signal](https://docs.gl-inet.com/kvm/en/faq/remote_screen_goes_blank_no_hdmi_signal/), [remote screen does not show the BIOS interface](https://docs.gl-inet.com/kvm/en/faq/remote_screen_does_not_show_bios_interface/), [no audio from the controlled device](https://docs.gl-inet.com/kvm/en/faq/no_audio_from_the_controlled_device/) and [difference between Absolute mouse and Relative mouse](https://docs.gl-inet.com/kvm/en/faq/difference_between_absolute_and_relative_mouse/). See [KVM](https://www.reddit.com/r/GlInet/wiki/index/pages/kvm).

## Where to ask

- The official documentation pages end with "Still have questions? Visit our Community Forum or Contact us", pointing to [forum.gl-inet.com](https://forum.gl-inet.com) and the [contact page](https://www.gl-inet.com/pages/contact-us).
- Forum thread on the same subject: [How to get support quickly](https://forum.gl-inet.com/t/how-to-get-support-quickly/35768) (title only).
- The wiki's [Support & community](https://www.reddit.com/r/GlInet/wiki/index/pages/support) page covers log collection and how official support works.
- The docs [FAQ index](https://docs.gl-inet.com/router/en/4/faq/) lists every official FAQ page; [How to remotely access the web Admin Panel of a GL.iNet Router?](https://docs.gl-inet.com/router/en/4/faq/remote_access_web_admin_panel/) covers remote support access.

## Related pages

- [Models](https://www.reddit.com/r/GlInet/wiki/index/pages/models)
- [Getting started](https://www.reddit.com/r/GlInet/wiki/index/pages/getting-started)
- [Troubleshooting](https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting)
- [Firmware updates & recovery](https://www.reddit.com/r/GlInet/wiki/index/pages/firmware)
- [Security](https://www.reddit.com/r/GlInet/wiki/index/pages/security)
- [Home](https://www.reddit.com/r/GlInet/wiki/index)

## Sources

- [FAQ index, Router Docs 4](https://docs.gl-inet.com/router/en/4/faq/)
- [What should I do if the WireGuard server is not working properly](https://docs.gl-inet.com/router/en/4/faq/wireguard_server_is_not_working/)
- [What should I do if eSIM profile installation fails?](https://docs.gl-inet.com/router/en/4/faq/esim_profile_installation_failed/)
- [What should I do if I have no Internet after replacing the old router with a GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/)
- [How can I find all MAC addresses of my device?](https://docs.gl-inet.com/router/en/4/faq/how_can_i_know_the_lan_wifi_mac/)
- [Connect a GL.iNet router to public hotspots with a Captive Portal](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/)
- [Why is my VPN speed slower than expected?](https://docs.gl-inet.com/router/en/4/faq/why_is_my_vpn_speed_slow/)
- [FAQ, KVM](https://docs.gl-inet.com/kvm/en/faq/)
- [Slate AX or Beryl AX?](https://www.reddit.com/r/GlInet/comments/1agodo7/feedback_requested_did_my_research_still_cant/)
- [WireGuard DNS not being used?](https://www.reddit.com/r/GlInet/comments/171z7ux/wireguard_dns_not_being_used/)
- [Disappointed with Beryl AX](https://www.reddit.com/r/GlInet/comments/1axvgdm/disappointed_with_beryl_ax/)
- [Why is my Slate AX so slow?](https://www.reddit.com/r/GlInet/comments/1d4co0k/why_is_my_slate_ax_so_slow/)
