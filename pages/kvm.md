# KVM (Comet and related devices)

GL.iNet's KVM line has its own documentation at [docs.gl-inet.com/kvm](https://docs.gl-inet.com/kvm/en/docs/), separate from the router docs. The devices are called Comet: they capture a computer's HDMI output and pass keyboard, mouse and USB back to it, so you can control a machine with no working OS, no remote-access software, or no network of its own. The documented fleet includes Comet (GL-RM1), Comet PoE (GL-RM1PE), Comet Pro (GL-RM10), Comet 5G (GL-RM10RC), and the Comet X (GL-RM4PE) and Comet Q (GL-RMQ1).

## What the docs describe

- **[Comet (GL-RM1) V1/V2](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1/)** is a remote KVM device for controlling a home computer from elsewhere. The docs highlight remote control of offline devices — handling boot failures and adjusting BIOS settings — remote file transfer to online or offline computers, and audio support.
- **[Comet PoE (GL-RM1PE)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1pe/)** is the Power-over-Ethernet version of the Comet, built for single-cable setups where power and network arrive on one Ethernet cable. Its eMMC capacity is 32 GB.
- **[Comet Pro (GL-RM10)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10/)** is a remote KVM over Wi-Fi with a quad-core A53 CPU, 1 GB DDR3 and 32 GB eMMC, a touchscreen for checking the IP address and basic Wi-Fi setup, dual-band Wi-Fi 6, video passthrough and 4K@30fps video output.
- **[Comet 5G (GL-RM10RC)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10rc/)** adds cellular: a 5G RedCap-enabled remote KVM supporting 5G RedCap, Wi-Fi 6 and Ethernet failover, with a built-in touchscreen. With an ATX Board or a Fingerbot it can power connected equipment on and off remotely.
- **Comet X (GL-RM4PE)** and **Comet Q (GL-RMQ1)** have overview, quick setup, console guide and FAQ pages in the same docs tree; only their titles are covered here.

Accessories with their own guides include the [ATX Board (GL-ATXPC)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-atx-board/) and the [Fingerbot (FGB-01)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-fgb-01/).

## Setup

The quick setup guides share a pattern: power the unit, connect its video input to the controlled computer, connect a USB cable so that computer sees keyboard and mouse, connect the device to a network, then reach the console. The docs call the controlling machine "Device A" and the controlled machine "Device B".

| Model | Connections in the quick setup guide |
| --- | --- |
| [Comet (GL-RM1)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1/quick_setup_guide/) | Power; HD IN to Device B HD OUT; USB-Device port to Device B USB; Ethernet to a network source |
| [Comet PoE (GL-RM1PE)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1pe/quick_setup_guide/) | Ethernet to a PoE switch; HD IN to Device B HD OUT; USB to Device B USB |
| [Comet Pro (GL-RM10)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10/quick_setup_guide/) | Power; HD IN to Device B HD OUT; USB Type-C to Device B USB; Ethernet or Wi-Fi |
| [Comet 5G (GL-RM10RC)](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10rc/quick_setup_guide/) | SIM card; HDMI IN to Device B HDMI (HDMI OUT to a monitor if wanted); Type-C to Device B Type-C; 5G or Wi-Fi |

The Comet and Comet PoE also offer an HD OUT port for a local monitor, and local access by domain name or IP address; separate pages cover [local access via browser](https://docs.gl-inet.com/kvm/en/docs/faq/local_access_via_browser/) and [setting a static IP](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_set_static_ip_for_comet/).

The Comet's top LED is documented as solid blue for starting up, flashing white for started without internet, solid white for connected, and flashing blue and white while upgrading firmware (the same table is given for the Comet PoE). Its side button enters U-Boot flashing mode when held during power-on until the blue LED flashes five times, and is also used for reset.

The Comet Pro and Comet 5G have touchscreens: the home screen shows the IP address plus keyboard/mouse, HDMI and USB signal indicators, and swiping left from the right opens basic settings. On the Comet Pro those cover screen display, Wi-Fi and cloud service; on the Comet 5G they also include cellular. Both connect to 2.4 GHz or 5 GHz Wi-Fi.

## Console features

The console guides for the Comet, Comet PoE, Comet Pro, Comet 5G and Comet Q share a **Session** page with four sections: video, audio and camera, keyboard, and mouse. Video settings include display mode, video quality, screen orientation and EDID; EDID also has its own [tutorial](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_set_edid_for_glkvm/).

- **Transfer** switches video transport between WebRTC, WebRTC (FEC), WebRTC (Native) and Direct. Direct carries no sound. WebRTC balances smooth video with stable audio; WebRTC (FEC) adds forward error correction for unstable networks; WebRTC (Native) uses Google's WebRTC library.

Remote access methods have separate pages: the [GLKVM app](https://docs.gl-inet.com/kvm/en/docs/faq/glkvm_app/), and access [via GLKVM app](https://docs.gl-inet.com/kvm/en/docs/faq/remote_access_via_glkvm_app/), [via Cloud](https://docs.gl-inet.com/kvm/en/docs/faq/remote_access_via_cloud/), [via Tailscale](https://docs.gl-inet.com/kvm/en/docs/faq/remote_access_via_tailscale/), [via ZeroTier](https://docs.gl-inet.com/kvm/en/docs/faq/remote_access_via_zerotier/) and [via NetBird](https://docs.gl-inet.com/kvm/en/docs/faq/remote_access_via_netbird/). Cloud service can be disabled, devices can be unbound from it, and a page explains [which KVM Cloud service plan](https://docs.gl-inet.com/kvm/en/docs/faq/which_kvm_cloud_service_plan_is_right_for_you/) fits.

Other documented tasks include [installing an OS remotely with Virtual Media](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_install_os_remotely/), [sharing files between controlling and controlled devices](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_share_files_between_controlling_device_and_controlled_device/), [sharing KVM devices with others](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_share_kvm_devices_with_others/), the [cloud-based screen wall](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_use_screen_wall/) and [serial console via USB TTL](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_access_serial_console_via_usb_ttl/).

## Recovery and firmware

Firmware, recovery and reset each have pages: [upgrade your KVM's firmware](https://docs.gl-inet.com/kvm/en/docs/faq/firmware_upgrade/), [factory reset](https://docs.gl-inet.com/kvm/en/docs/faq/factory_reset/), [unbrick via USB OTG](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_unbrick_kvm_via_usb_otg/), [unbrick via U-Boot](https://docs.gl-inet.com/kvm/en/docs/faq/how_to_unbrick_kvm_via_u-boot/) and [unbrick via RKDevTool](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_unbrick_kvm_via_rkdevtool/). Release notes sit under [Features Update](https://docs.gl-inet.com/kvm/en/docs/features_update/), including firmware v1.9 and v1.10.

Common-failure FAQs cover no HDMI signal, a blank remote screen, no audio, cursor misalignment, mouse and keyboard not responding, absolute versus relative mouse mode, no BIOS display, and the Windows GLKVM app error "The code execution cannot proceed".

## Community threads

The r/GlInet evidence for KVM is thin — three posts, mostly about reaching PiKVM devices over WireGuard rather than Comet units — while the forum has many more Comet threads (titles only below).

- [Organizations Detecting GLKVM Devices](https://forum.gl-inet.com/t/organizations-detecting-glkvm-devices/61596)
- [Comet - SSL Certificate](https://forum.gl-inet.com/t/comet-ssl-certificate/61671)
- [Comet KVM - No HDMI Signal Detected](https://forum.gl-inet.com/t/comet-kvm-no-hdmi-signal-detected/63677)
- [Comet Pro, Camera pass through](https://forum.gl-inet.com/t/comet-pro-camera-pass-through/67678)
- [GL-RM1 Comet - change mouse settings](https://forum.gl-inet.com/t/gl-rm1-comet-change-mouse-settings/57963)
- [KVM ATX Board Non-Functional](https://forum.gl-inet.com/t/kvm-atx-board-non-functional/64342)
- [GLKVM-Cloud: A Lightweight Self-Hosted KVM Remote Cloud Platform](https://forum.gl-inet.com/t/release-glkvm-cloud-a-lightweight-self-hosted-kvm-remote-cloud-platform/63796)

## Related pages

- [Models](models.md) — where KVM fits in the product line-up.
- [VPN & remote access](vpn.md) — WireGuard and Tailscale, also offered for KVM remote access.
- [Advanced & LuCI](advanced.md) — SSH and power-user access.
- [Support & community](support.md) and [Home](../README.md)

## Sources

- [Comet (GL-RM1) V1/V2 User Guide](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1/)
- [Comet (GL-RM1) V1/V2 Quick Setup](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1/quick_setup_guide/)
- [Comet (GL-RM1) V1/V2 Overview](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1/product_overview/)
- [Comet PoE (GL-RM1PE) User Guide](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm1pe/)
- [Comet Pro (GL-RM10) User Guide](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10/)
- [Comet 5G (GL-RM10RC) User Guide](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10rc/)
- [Comet Pro (GL-RM10) Console Guide](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10/console_guide/)
- [Comet 5G (GL-RM10RC) Overview](https://docs.gl-inet.com/kvm/en/docs/user_guide/gl-rm10rc/product_overview/)
- [Quick FAQs about GL.iNet KVM](https://docs.gl-inet.com/kvm/en/docs/faq/quick_faqs_about_glinet_kvm/)
- [How to install an OS on the controlled computer remotely using Virtual Media](https://docs.gl-inet.com/kvm/en/docs/tutorials/how_to_install_os_remotely/)
- [Firmware v1.10](https://docs.gl-inet.com/kvm/en/docs/features_update/firmware_v1.10/)
- [How to access Tinypilot/PiKVM on the WireGuard VPN (r/GlInet)](https://www.reddit.com/r/GlInet/comments/16gpzhk/how_fo_i_access_my_tinypilot_or_pikvm_on_the/)
