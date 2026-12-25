# Troubleshooting

This page maps common symptoms to the official GL.iNet procedure for each. Fixes are listed as short entries so you can scan to the symptom you have; each links to the full article with screenshots and per-model details.

## No internet after replacing the old router

The router may fail to obtain an IP address (via DHCP or PPPoE) when its WAN port is connected to the modem, commonly because the ISP has **MAC binding** enabled and only allows the previous router's MAC address. Try cloning the old router's MAC address to the GL.iNet router, rebooting the modem (power it off for 30 minutes if the problem persists), or asking the ISP to reset the modem. See [No internet after replacing the old router](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/).

General internet checks, from the [Internet Connection Troubleshooting FAQ](https://docs.gl-inet.com/router/en/4/faq/internet_connection_troubleshooting/): confirm the Ethernet cable is secure between the WAN port and the upstream device; power off modem and router, wait 1–2 minutes, then power the modem on first and the router after it is online; check **INTERNET** > **Ethernet** for a stuck "connecting" state, which may indicate DHCP, MAC binding, or a VLAN requirement; ask your ISP whether a PPPoE username/password or **VLAN ID** is needed. To clone a MAC address, go to **NETWORK** > **Ethernet Port** (named **Port Management** in some firmware versions), set MAC Mode to **Clone** or **Manual**, then apply. For VLAN tagging, use **INTERNET** > **Ethernet** > **Modify**. If a PC connected directly to the modem also has no internet, the issue may be with the ISP; if it does have internet, the issue may be router configuration, and GL.iNet support can be reached at `support@gl-inet.com` with your router model, steps tried, and ISP name.

## Cannot access the web Admin Panel

Official causes: the device is not connected; the router IP was changed from `192.168.8.1`; browser cache or an extension; VPN or proxy software handling traffic; or the router is bricked. Power the router on with nothing else attached, connect by Wi-Fi using the key on the bottom label, and browse to `192.168.8.1`; if Wi-Fi fails, connect by Ethernet to a LAN port. The router address appears as the IPv4 Default Gateway in your computer's connection details, and the mobile app can also reach the router. See [Cannot access web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/).

Check the physical wiring too: WAN connects to the internet source (modem or primary router), LAN connects to your laptop. An older v3 article covering the same symptom is [Can't access web Admin Panel](https://docs.gl-inet.com/router/en/3/tutorials/cannot_access_web_admin_panel/).

## Browser warning "Your Connection is not Private"

This is a standard browser warning for a site without a trusted SSL/TLS certificate. GL.iNet routers use self-signed certificates not issued by a third-party certificate authority, and `192.168.8.1` needs no internet access during setup. Click **Advanced**, then **Continue to 192.168.8.1**. A custom SSL certificate can be added. See [Warning from your browser: Your Connection is not Private](https://docs.gl-inet.com/router/en/4/faq/warning_from_your_browser_during_setup/).

## Stuck on "Installing", "Rebooting", or "Reverting"

- **Installing** (firmware update): log in at `192.168.8.1` and check the firmware version in the upper-left corner; if it matches the target, the update succeeded. Otherwise ensure a stable network connection and re-upload the firmware, then try a different browser such as Edge or Safari. See [Stuck on "Installing" during firmware update](https://docs.gl-inet.com/router/en/4/faq/stuck_on_installing_during_firmware_update/).
- **Rebooting**: wait at least 5 minutes. If it does not complete, unplug power, wait 30 seconds, plug back in, then try `192.168.8.1`, a private/incognito window, and a different browser. See [Stuck on "Rebooting" during firmware reboot](https://docs.gl-inet.com/router/en/4/faq/stuck_on_rebooting_during_firmware_reboot/).
- **Reverting** (during firmware reset): wait at least 10 minutes before power cycling; a successful revert lands on the setup guide. Retry with an incognito window and a different browser, then factory reset. See [Stuck on "Reverting" during firmware reset](https://docs.gl-inet.com/router/en/4/faq/stuck_on_reverting_during_firmware_reset/).

## Wi-Fi coverage expectations

Official docs cover this in [What is the wireless coverage of my router?](https://docs.gl-inet.com/router/en/4/faq/what_is_the_wireless_coverage_of_my_router/); model-specific figures are not reproduced here.

## Subnet conflict

When the router's LAN subnet clashes with the upstream network, see [How to resolve a LAN subnet conflict?](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/) (the FAQ lists the topic as "How to resolve a subnet conflict?").

## Phone hotspot scanning and iPhone tethering

- **Cannot scan an iPhone 5G hotspot**: the official fix is to turn off **Maximise Compatibility** in the iPhone's hotspot settings. See [Cannot Scan iPhone 5G Hotspot](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_iphone_5g_hotspot/).
- **iPhone USB tethering fails**: the tethering article says to ensure **Maximise Compatibility** is **Enabled** on iPhone 8 or above, disable and re-enable hotspot after 5 seconds, use iOS 15 or above, replug the cable, use a data-capable cable, use the router's original power supply, and reboot both devices. See [iPhone Tethering failed](https://docs.gl-inet.com/router/en/4/faq/iphone_tethering_fail/). The two articles give opposite guidance on Maximise Compatibility for scanning versus tethering.
- **Cannot scan an Android 5G hotspot**: some Android phones default their 5G hotspot to a US channel. In LuCI (**SYSTEM** > **Advanced Settings** > **Go to LuCI**), open **Network** > **Wireless**, edit the 5G entry, set the country code to US, then **Save & Apply**. See [Cannot Scan Android 5G Hotspot](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_android_5g_hotspot/).

## USB modem not working properly

Some USB modems (the docs cite the ZTE F50 Mobile Wi-Fi Hotspot) drop out repeatedly, which the article attributes to compatibility between the router's USB 3.0 port and 2.4 GHz Wi-Fi. Switch the USB port from USB 3.0 to USB 2.0: go to **SYSTEM** > **Overview** > **External Storage**, find **USB Protocol Switch**, and switch to USB 2.0, then recheck the internet connection. Compatible modems are listed in the cellular setup guide. See [USB modem is not working properly on GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/usb_modem_is_not_working_properly_on_gl_inet_router/).

## WireGuard server not working

When the WireGuard server starts but cannot be connected to, the documented cause is the port forwarding on the primary router in front of the GL.iNet router. Test it by forwarding the primary router's HTTPS port (external and internal port 443, protocol All or UDP/TCP) to the secondary router's WAN IP, then on the GL.iNet router enable **Applications** > **Dynamic DNS** and **System** > **Security** > **Remote Access Control** > **HTTPS Remote Access**. From another network, browse to the saved `*.glddns.com` hostname: seeing the GL.iNet login screen means port forwarding works. The article also covers a server that shows a connected client while the VPN client cannot access the internet. See [What should I do if the WireGuard server is not working properly](https://docs.gl-inet.com/router/en/4/faq/wireguard_server_is_not_working/).

## VPN slower than expected

Official docs address this in [Why is my VPN speed slower than expected?](https://docs.gl-inet.com/router/en/4/faq/why_is_my_vpn_speed_slow/); the explanation is not reproduced here.

## DDNS test message

A DDNS test may return "The IP address from DDNS domain resolution is not the same as the WAN IP of the device." or "You need an Internet Public IP address to use Dynamic DNS." The docs state this is a reminder about network position, not a warning or error: it typically appears when the GL.iNet router sits behind another router, persists after port forwarding on the primary router, and indicates the router is behind NAT, so extra settings are needed to expose services. See [Why do I get a message from DDNS test?](https://docs.gl-inet.com/router/en/4/faq/why_do_I_get_a_message_from_ddns_test/).

## LED indicator status

LED meanings are model-specific; see [LED Indicator Status](https://docs.gl-inet.com/router/en/4/faq/led/) for travel-router and cellular-router tables. LED flash sequences also serve as the U-Boot release cues (for example, a blue LED flashing six or seven times then turning solid white on several models), documented in the [U-Boot debrick guide](https://docs.gl-inet.com/router/en/4/faq/debrick/).

## Factory reset and U-Boot unbrick

- **Network repair** (WAN only): hold Reset for 4 seconds. WAN returns to defaults (DHCP; static IP, PPPoE credentials, custom DNS and MTU cleared); Wi-Fi, VPN and other settings are kept; VPN tunnels using WAN disconnect; AP/Extender/WDS/Bridge mode returns to Router mode.
- **Factory reset**: hold Reset for 10 seconds, or use **SYSTEM** > **Reset Firmware** > **Delete All and Reboot** (about 2 minutes; do not power off). All settings, credentials including the admin password, and logs are erased.
- Do not press reset immediately after power-up; that may trigger U-Boot failsafe.
- **U-Boot unbrick**: removes settings and installed plugins; needs an Ethernet connection to the LAN port, Reset held while powering on and released at the model's cue, computer set to `192.168.1.2`. GL-E5800 (Mudi 7) does not support flashing via U-Boot.

See [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/), [Reset Firmware](https://docs.gl-inet.com/router/en/4/interface_guide/reset_firmware/), and [Using Uboot to unbrick your router](https://docs.gl-inet.com/router/en/4/faq/debrick/).

## Captive portals

Gl.iNet publishes a dedicated guide for connecting to public hotspots with a captive portal: [Connect a GL.iNet router to public hotspots with a Captive Portal](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/). Users on r/GlInet report a hotel portal page that would not load until Block Non-VPN traffic was switched off, and a later firmware update that fixed their captive-portal problem: [New BerylAX update for captive portals](https://www.reddit.com/r/GlInet/comments/1dnxsgm/new_berylax_update_for_captive_portals/).

## Logs and support

The official interface guide includes a [Log](https://docs.gl-inet.com/router/en/4/interface_guide/log/) page and a [Help](https://docs.gl-inet.com/router/en/4/interface_guide/help/) page. For internet problems that persist after local checks, GL.iNet support requests the router model, the troubleshooting steps you tried, your ISP name, and any other helpful information, sent to `support@gl-inet.com`. A [Cellular Network Troubleshooting Guide](https://docs.gl-inet.com/router/en/4/faq/cellular_network_troubleshooting_guide/) covers cellular-specific issues, and the [FAQ](https://docs.gl-inet.com/router/en/4/faq/) indexes the rest.

## Related pages

- [Getting started](https://www.reddit.com/r/GlInet/wiki/index/pages/getting-started)
- [Firmware](https://www.reddit.com/r/GlInet/wiki/index/pages/firmware)
- [Models](https://www.reddit.com/r/GlInet/wiki/index/pages/models)
- [Home](https://www.reddit.com/r/GlInet/wiki/index)

## Sources

- [No internet after replacing the old router with a GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/no_internet_after_replacing_the_old_router_with_glinet/)
- [Internet Connection Troubleshooting FAQ](https://docs.gl-inet.com/router/en/4/faq/internet_connection_troubleshooting/)
- [Cannot access web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/)
- [Warning from your browser: Your Connection is not Private](https://docs.gl-inet.com/router/en/4/faq/warning_from_your_browser_during_setup/)
- [USB modem is not working properly on GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/usb_modem_is_not_working_properly_on_gl_inet_router/)
- [What should I do if the WireGuard server is not working properly](https://docs.gl-inet.com/router/en/4/faq/wireguard_server_is_not_working/)
- [Why do I get a message from DDNS test?](https://docs.gl-inet.com/router/en/4/faq/why_do_I_get_a_message_from_ddns_test/)
- [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/)
- [Using Uboot to unbrick your router](https://docs.gl-inet.com/router/en/4/faq/debrick/)
- [Cannot Scan Android 5G Hotspot](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_android_5g_hotspot/)
- [iPhone Tethering failed](https://docs.gl-inet.com/router/en/4/faq/iphone_tethering_fail/)
- [FAQ](https://docs.gl-inet.com/router/en/4/faq/)
