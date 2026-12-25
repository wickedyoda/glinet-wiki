# Getting started with a GL.iNet router

GL.iNet routers are configured through a local web Admin Panel reached at `192.168.8.1`. Setup runs entirely on the local network, so a working internet connection is not required to create an admin password and set Wi-Fi details. The steps below follow the official first-time setup flow, which is documented for models with a Wi-Fi module and separately for models without one; the same router is typically used as an example throughout.

## What you get in the box

- A router, a power adapter, and an Ethernet cable.
- Models with a Wi-Fi module ship with a Wi-Fi SSID and key printed on the bottom label. The label may also carry a QR code containing the default Wi-Fi details, which can be scanned with a QR code scanner.
- For some older models, if no Wi-Fi key appears on the label, try `goodlife`.
- Some models (such as Slate AX) have a TF card slot. Insert a TF card before powering the router on; hot-swapping TF cards is not supported.

The device ID, MAC address, and serial number are also on the bottom label, and are repeated in the web Admin Panel under **SYSTEM** > **Overview**. On older models the label may omit the device ID; the first seven characters of the printed DDNS name are the device ID. See [Where to find the Device ID, MAC address and Serial Number?](https://docs.gl-inet.com/router/en/4/faq/where_to_find_the_device_id_mac_sn/).

## First-time setup

1. Power on the router by plugging the power adapter into the router and an outlet. It powers on automatically.
2. Connect a phone, laptop, or computer to the router, either through the LAN port with an Ethernet cable or through Wi-Fi using the SSID and key on the bottom label. Internet access will not be available until the rest of the setup is done.
3. Open a browser (Chrome, Edge, and Safari are recommended for better compatibility) and visit `http://192.168.8.1`. The login page appears.
4. Set an admin password and select **Next**. The web Admin Panel then becomes available.
5. Set the Wi-Fi network details. If you change them, reconnect to the updated network, then select **Next** and wait for the router to finish initializing.
6. Configure the internet connection: via Ethernet cable, via an existing Wi-Fi network (repeater), via USB tethering, or via cellular.

Steps and screenshots are in [First time setup](https://docs.gl-inet.com/router/en/4/faq/first_time_setup/).

Admin password rules, per the [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/) page: minimum 10 and maximum 63 characters; letters, numbers and symbols are allowed; at least two of uppercase letters, lowercase letters, numbers, and symbols are required. The page was merged into the Security page starting with firmware v4.3 and restored as a standalone page since firmware v4.9. To change it later, go to **SYSTEM** > **Admin Password**.

## The GL.iNet app

A mobile app is available for iOS (App Store) and Android (Google Play); see [GL.iNet app](https://docs.gl-inet.com/router/en/4/faq/mobile_app/). Firmware can also be uploaded through the app, as noted in the manual upgrade tutorial.

## LED indicator status

On the travel router models documented (GL-MT3000, GL-AXT1800, GL-SFT1200, GL-MT1300, GL-A1300, GL-MG1300, GL-MT3600BE), the single status LED behaves as follows:

| LED state | Meaning |
| --- | --- |
| Solid blue | System boot up |
| Flashing blue slowly | Searching network |
| Flashing blue rapidly | Upgrading firmware |
| Solid white | Working normally |

Cellular models such as GL-XE3000, GL-X3000 and GL-X2000 use separate Power, Internet, 2.4G Wi-Fi, 5G Wi-Fi and Cellular LEDs: Internet LED on means the internet is connected, off means disconnected; Wi-Fi LEDs light when the band is ready and flash while communicating. The GL-XE3000 also has a battery LED with colour ranges for charge level. Per-model detail is in [LED Indicator Status](https://docs.gl-inet.com/router/en/4/faq/led/).

## Interface tour

The web Admin Panel is the primary management interface. Its sidebar groups pages by area; the official pages below cover the main areas documented in this wiki.

| Sidebar area | What it covers | Documentation |
| --- | --- | --- |
| **SYSTEM** > **Overview** | Device details including device ID, MAC address, serial number | [Device ID, MAC and SN](https://docs.gl-inet.com/router/en/4/faq/where_to_find_the_device_id_mac_sn/) |
| **SYSTEM** > **Admin Password** | Login password for the web Admin Panel | [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/) |
| **SYSTEM** > **Advanced Settings** | Entry point to LuCI | [What is LuCI?](https://docs.gl-inet.com/router/en/4/faq/what_is_luci/) |
| **SECURITY** > **Admin Access** | HTTP/HTTPS ports, Force HTTPS, auto-logout, LuCI ports, SSH toggle and port | [Admin Access](https://docs.gl-inet.com/router/en/4/interface_guide/admin_access/) |

The Admin Access page was introduced in firmware v4.9; its Access Control section was called Local Access Control in firmware v4.7 and earlier. It manages HTTP Port (default 80) and HTTPS Port (default 443) for the admin panel, LuCI ports (default 8080 HTTP, 8443 HTTPS), the SSH toggle (enabled by default, port 22), and auto-logout (default 5 minutes, configurable from 1 minute to 3 hours). LuCI must be installed under **Advanced Settings** before access control is configured for it. If you change the admin panel port and forget it, the docs state the router must be reset to the default port number.

Official docs in this set do not describe the contents of the Internet, Wireless, Clients, VPN, and Applications pages in detail; the [FAQ](https://docs.gl-inet.com/router/en/4/faq/) indexes the connection and troubleshooting articles that reference them, and a v3 overview of the panel is available in [What is web Admin Panel?](https://docs.gl-inet.com/router/en/3/tutorials/web_admin_panel/).

## LuCI and SSH

**LuCI** is the web user interface of OpenWrt and is used for advanced settings. It is an open, independent project maintained by OpenWrt, and GL.iNet states it is not responsible for LuCI maintenance. To reach it, go to **SYSTEM** > **Advanced Settings** and click **Go To LuCI**; log in with the same password as the web Admin Panel. See [What is LuCI?](https://docs.gl-inet.com/router/en/4/faq/what_is_luci/).

**SSH** is enabled by default on port 22. From Windows Command Prompt or PowerShell:

```bash
ssh root@192.168.8.1
```

`192.168.8.1` is the default router IP; use your custom IP if you changed it. The admin password is requested and does not echo on screen. If you forget the password, the docs direct you to reset the router by holding the RESET button for 10 seconds. If a host key warning appears after a factory reset or firmware update, the docs point to removing the stale entry from `known_hosts` under `C:\Users\[user]\.ssh`. Full steps for Command Prompt, PowerShell, and host-key errors are in [SSH Log in to the Router](https://docs.gl-inet.com/router/en/4/tutorials/ssh_log_in_to_the_router/).

## Firmware updates

Firmware is updated from **SYSTEM** > **Upgrade**, using either online upgrade or a file downloaded from the GL.iNet download center. The details, including when to keep settings, are on the [Firmware](https://www.reddit.com/r/glinet/wiki/index/pages/firmware) page.

## Factory reset and network repair

All GL.iNet routers have a physical reset mechanism: a button or a pinhole, which have the same effect. Ensure the router has fully booted before using it; pressing reset immediately after power-up may trigger U-Boot failsafe mode.

- **Network repair**: hold Reset for 4 seconds. The WAN interface restarts and returns to defaults (for Ethernet WAN, DHCP; static IP, PPPoE credentials, custom DNS and MTU values are cleared). Wi-Fi, VPN and other system settings are kept. VPN tunnels using WAN will disconnect, and this also switches the device from AP/Extender/WDS/Bridge mode back to Router mode.
- **Factory reset**: hold Reset for 10 seconds, or use **SYSTEM** > **Reset Firmware** in the admin panel. All user configuration, credentials including the admin password, and logs are erased; from the panel the process takes about 2 minutes and the router must not be powered off during it.

If a factory reset does not work, the docs point to the U-Boot tutorial. See [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/).

## When you cannot reach the admin panel

The official causes are: the computer or phone is not connected to the router; the IP was changed from `192.168.8.1`; browser cache or an extension; VPN or proxy software handling traffic; or the router is bricked. General steps: power up the router without other devices attached, connect to its Wi-Fi with the key on the label (or to a LAN port with Ethernet if Wi-Fi fails), then browse to `192.168.8.1`. If the IP was changed, the router's address appears as the IPv4 Default Gateway in the computer's network connection details. The mobile app can also be used to access the router. Full steps, including per-OS IP lookup, are in [Cannot access web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/).

A browser warning reading "Your Connection is not Private" during setup is expected: the router uses a self-signed SSL/TLS certificate, and the local `192.168.8.1` session needs no internet access. Click **Advanced** and **Continue to 192.168.8.1**. See [Warning from your browser](https://docs.gl-inet.com/router/en/4/faq/warning_from_your_browser_during_setup/).

## Related pages

- [Firmware](https://www.reddit.com/r/glinet/wiki/index/pages/firmware)
- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)
- [Models](https://www.reddit.com/r/glinet/wiki/index/pages/models)
- [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [First time setup](https://docs.gl-inet.com/router/en/4/faq/first_time_setup/)
- [Where to find the Device ID, MAC address and Serial Number?](https://docs.gl-inet.com/router/en/4/faq/where_to_find_the_device_id_mac_sn/)
- [Admin Password](https://docs.gl-inet.com/router/en/4/interface_guide/admin_password/)
- [LED Indicator Status](https://docs.gl-inet.com/router/en/4/faq/led/)
- [Admin Access](https://docs.gl-inet.com/router/en/4/interface_guide/admin_access/)
- [What is LuCI?](https://docs.gl-inet.com/router/en/4/faq/what_is_luci/)
- [SSH Log in to the Router](https://docs.gl-inet.com/router/en/4/tutorials/ssh_log_in_to_the_router/)
- [GL.iNet app](https://docs.gl-inet.com/router/en/4/faq/mobile_app/)
- [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/)
- [Cannot access web Admin Panel](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/)
- [What is web Admin Panel?](https://docs.gl-inet.com/router/en/3/tutorials/web_admin_panel/)
- [Warning from your browser: Your Connection is not Private](https://docs.gl-inet.com/router/en/4/faq/warning_from_your_browser_during_setup/)
