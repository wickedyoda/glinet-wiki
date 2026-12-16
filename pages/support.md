# Support and Bug Reports

There are two routes to help with a GL.iNet router: the community, on r/GlInet and forum.gl-inet.com, and the official GL.iNet support channels documented on the docs site. This page describes both, what the official remote-support processes involve, which logs to collect, and how to report a problem so someone can act on it.

## Community places to ask

### r/GlInet

The subreddit is a community forum with volunteer moderators. A moderator welcome post from 2023 states that the official GL.iNet account was offered moderator rights on the subreddit but declined, saying the company had its own forum and would not be active on Reddit; the same post mentions a Discord server and a GitHub organisation with firmware forks and image builders ([Welcome everyone](https://www.reddit.com/r/GlInet/comments/16gvs5y/welcome_everyone/)). Posts are tagged with flairs such as "Questions/Support" and "Discussion", and questions range from configuration problems to purchasing advice. Users on r/GlInet also raise support-experience complaints there; one post reports having emailed support ten times without an answer about a Slate Plus that would not connect ([Please help](https://www.reddit.com/r/GlInet/comments/16f4jhz/please_help/)), and another raises a delivery problem with a pre-ordered Flint 2 ([Can anyone help with infuriating situation?](https://www.reddit.com/r/GlInet/comments/18tqgzx/can_anyone_help_with_infuriating_situation/)). These are community accounts, not official statements.

### forum.gl-inet.com

The GL.iNet community forum is linked from the footer of the official docs pages ("Visit our Community Forum"). It holds product-specific threads, long-running firmware discussions and a bug-report thread for at least one model (see the pointers below). The forum index is at [forum.gl-inet.com](https://forum.gl-inet.com).

Forum thread: [How to get support quickly](https://forum.gl-inet.com/t/how-to-get-support-quickly/35768)

## Official technical support channels

- **Help in the web Admin Panel.** Click the question-mark icon on the right side of the title bar to reach the Router Support Docs. Since firmware v4.8, **Contact Tech Support** takes you to the Log page and opens a pop-up; Upload System Log and Upload Debug Info are checked by default, and you fill in the required information and click **Send** ([Help](https://docs.gl-inet.com/router/en/4/interface_guide/help/)).
- **Email.** The docs direct users to `support@gl-inet.com` when troubleshooting ends with a suspected router-configuration fault, and for problems such as not receiving a GoodCloud binding email. The docs ask for router model, the troubleshooting steps you tried, your ISP name and any other helpful information ([Internet Connection Troubleshooting FAQ](https://docs.gl-inet.com/router/en/4/faq/internet_connection_troubleshooting/)).
- **Contact page.** Every tutorial ends with a link to the GL.iNet contact page, [gl-inet.com/contacts](https://www.gl-inet.com/pages/contact-us).
- **Documented firmware and reset paths**, if support asks you to start there: the [firmware download centre](https://docs.gl-inet.com/router/en/4/faq/how_to_download_firmware/) offers Stable, Beta and, on some models, Snapshot builds, and [Reset Firmware](https://docs.gl-inet.com/router/en/4/interface_guide/reset_firmware/) erases all settings, applications and data (about two minutes).

## Remote support via AnyDesk

Technicians can check network settings directly over AnyDesk. Before accepting remote assistance, the [AnyDesk support tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_obtain_technical_support_via_anydesk/) asks you to:

1. Close applications you do not need, to reduce distractions and protect privacy.
2. Ensure stable connectivity, ideally both Wi-Fi and wired on the computer.
3. Install AnyDesk from its official site and launch it.
4. Read out the numeric AnyDesk address (usually in the form "123 456 789") and send it to support.
5. Accept the incoming connection request when the technician connects.
6. Communicate during the session through the speaker, the chat window, or another method.
7. End the session with the red "End Session" button, then disable Unattended Access if you enabled it, close AnyDesk completely, restart the computer if concerned about residual processes, and check AnyDesk's security settings for any remaining permissions.

The [Remote Support Disclaimer](https://docs.gl-inet.com/router/en/4/remote_support_disclaimer/) sets out the terms. GL.iNet's support team uses AnyDesk; before any connection it asks you to reply by email whether you accept, and if you disagree, remote access is not initiated. The stated purpose is diagnosing and troubleshooting, and checking or modifying configurations, and GL.iNet commits not to view, collect, store or disseminate unrelated personal data and not to install software without consent. By accepting, you authorise it to obtain your AnyDesk remote ID with your consent, to remotely control the screen and view or modify relevant information (including router configuration, which may be changed if the problem is a misconfiguration), and to let AnyDesk handle information; AnyDesk may retain operation logs under its own privacy policy. You keep the right to monitor operations and terminate the connection at any time, and you are responsible for a secure, stable network environment and for closing applications or files with private information. The disclaimer also notes possible risks such as network delays, interruptions and data loss.

## Remote support via GoodCloud

Sharing a device through GoodCloud is the other documented support path. The [GoodCloud support tutorial](https://docs.gl-inet.com/router/en/4/tutorials/technical_support_via_goodcloud/) advises first ensuring the router has an additional Internet connection, such as an Ethernet or Repeater connection, configured as a failover backup. Then enable GoodCloud and remote access, using the steps for your firmware:

- **Firmware v4.10 and above:** **CLOUD SERVICES -> GoodCloud -> Get Started**, then follow the displayed link to log in or register; the device is bound automatically and Remote Web Access and Remote SSH are enabled by default.
- **Firmware v4.7.x–4.9.x:** **CLOUD SERVICES -> GoodCloud -> Get Started**, log in, then enable **Remote SSH** and **Remote Web Access** and click **Apply**.
- **Firmware v4.6.x or earlier:** **APPLICATIONS -> GoodCloud**, enable GoodCloud, Remote SSH and Remote Web Access, accept the Terms of Service and Privacy Policy, then **Apply**.

To share the device, log in at [GoodCloud](https://www.goodcloud.xyz), go to **Devices -> Bound Devices**, select the device and use **Settings -> Share Device**. GoodCloud itself is described in the [GoodCloud guide](https://docs.gl-inet.com/router/en/4/interface_guide/cloud/).

## Logs and diagnostics to have ready

### System log

**SYSTEM -> Log** shows System, Kernel, Crash, Cloud and Nginx logs, and some cellular models that support eSIM also show an eSIM log. Filtering on the System Log page is available from firmware v4.8, by level, module or keyword. **Refresh** fetches the latest entries; **Export Log** exports System, Kernel, Crash and Cloud logs, and the docs say the exported file can be sent to GL.iNet technical support for faster analysis ([Log](https://docs.gl-inet.com/router/en/4/interface_guide/log/)).

### Mobile app log

For malfunctions in the GL.iNet mobile app, open the app's main page, tap the wheel icon at the bottom left, tap **Enable** under APP LOG (BETA), then **Show Log-Window**. A blue **L** icon appears on the left; tapping it shows the log of the function you just used ([Mobile App Log](https://docs.gl-inet.com/router/en/4/tutorials/how_to_retrieve_the_mobile_app_log/)).

### Modem logs

Routers with built-in 3G/4G/5G modems can export modem logs with qlog when the connection is unstable. The procedure in [How to use qlog to capture modem logs](https://docs.gl-inet.com/router/en/4/tutorials/get_module_logs/) is: connect a laptop to the router, SSH in, then follow the model-specific steps (separate ones are documented for GL-E5800 and GL-X2000) which write capture files to a USB flash disk. The files require the Quectel tool for decoding and should be sent to GL.iNet or Quectel technical support.

### KVM device, app and cellular logs

For GL.iNet KVM devices, device logs come from the console under **Help -> Export Log Files**; app logs are exported from the desktop app's question icon or the mobile app under **Settings**. Cellular logs are captured through the console Terminal with QLog and land in `/userdata/media/` as `.qmdl` files, downloaded via **Virtual Media** ([KVM device and app logs](https://docs.gl-inet.com/kvm/en/tutorials/how_to_export_device_and_app_logs/), [KVM cellular logs](https://docs.gl-inet.com/kvm/en/tutorials/how_to_export_cellular_logs/)).

### System overview details

**SYSTEM -> Overview** lists CPU, memory, flash and external storage status, fan and battery status where present, and device information. Device ID, device MAC and S/N were added in firmware v4.7 and above, which is useful when you need to quote identifiers ([System Overview](https://docs.gl-inet.com/router/en/4/interface_guide/system_overview/)).

## Reporting a problem effectively

- State the router model and the firmware version you are running.
- List the troubleshooting steps you already tried.
- For connection problems, include your ISP's name and any other detail you think helps.
- Attach the exported system log and, where relevant, the modem log; the Help page's contact form includes Upload System Log and Upload Debug Info by default.
- Check the [FAQ](https://docs.gl-inet.com/router/en/4/faq/) first; it indexes known problems and troubleshooting articles, some of which are model- or firmware-specific.

## Forum threads that collect reports and feedback

These are pointers by title only; consult the threads for their contents.

- Forum thread: [Flint 2 (GL-MT6000 ) - bug reports - collective thread](https://forum.gl-inet.com/t/flint-2-gl-mt6000-bug-reports-collective-thread/35608)
- Forum thread: [Improving GL support process - Discussion](https://forum.gl-inet.com/t/improving-gl-support-process-discussion/49157)
- Forum thread: [Formal statement on Gl.iNet software going closed source?](https://forum.gl-inet.com/t/formal-statement-on-gl-inet-software-going-closed-source/33288)
- Forum thread: [OpenVPN and WireGuard Compatibility Report](https://forum.gl-inet.com/t/openvpn-and-wireguard-compatibility-report/15621)
- Forum thread: [Beta Release Beryl AX (GL-MT3000) v4.8.2 with New WireGuard Obfuscation Support](https://forum.gl-inet.com/t/beta-release-beryl-ax-gl-mt3000-v4-8-2-with-new-wireguard-obfuscation-support/64284)
- Forum thread: [Security Notice: GoodCloud Remote Management Incident](https://forum.gl-inet.com/t/security-notice-goodcloud-remote-management-incident/73056)
- Forum thread: [Cannot Access Router Login](https://forum.gl-inet.com/t/cannot-access-router-login/9781)

## Warranty and returns

Official GL.iNet documentation on warranty or returns is not covered in this wiki; use the official support channels above.

## Recent community threads

Threads from the last 30 days on r/GlInet and forum.gl-inet.com whose titles match wiki topics. Regenerate with `python3 scripts/wiki.py update --write`.

<!-- auto:recent-threads:start -->
_Updated 2026-12-16 20:47 UTC by `scripts/wiki.py update` · threads from the last 30 days matching wiki topics._

- 2026-12-16 — [Cell Guard: fake cell tower alerts on the Mudi 7 (GL-E5800) screen, powered by EFF's rayhunter](https://www.reddit.com/r/GlInet/comments/1ylz6c9/cell_guard_fake_cell_tower_alerts_on_the_mudi_7/) — r/GlInet, 5 comments
- 2026-12-16 — [luci country changed option removed](https://www.reddit.com/r/GlInet/comments/1ymcavn/luci_country_changed_option_removed/) — r/GlInet, 2 comments
- 2026-12-16 — [Comet PoE: Any impact on high refresh rate displays when permanently connected? Can HDMI detection be remotely disabled?](https://www.reddit.com/r/GlInet/comments/1ymf8mf/comet_poe_any_impact_on_high_refresh_rate/) — r/GlInet, 1 comments
- 2026-12-16 — [(Bug) GL-MT3000 repeater mode: routed traffic received on apcli0 is silently dropped](https://forum.gl-inet.com/t/bug-gl-mt3000-repeater-mode-routed-traffic-received-on-apcli0-is-silently-dropped/73981) — forum, 1 posts
- 2026-12-16 — [Slate 7 (3600 model) Multiple Issues (even before Firmware Update)](https://forum.gl-inet.com/t/slate-7-3600-model-multiple-issues-even-before-firmware-update/73978) — forum, 1 posts
- 2026-12-16 — [Early GL-X3000 (Spitz AX) with March 2023 U-Boot and rootfs panic — how to verify the hardware revision?](https://forum.gl-inet.com/t/early-gl-x3000-spitz-ax-with-march-2023-u-boot-and-rootfs-panic-how-to-verify-the-hardware-revision/73974) — forum, 1 posts
- 2026-12-16 — [Flint 3, IPv6 issue with Android phone](https://forum.gl-inet.com/t/flint-3-ipv6-issue-with-android-phone/73973) — forum, 1 posts
- 2026-12-16 — [AX1300 ON MSC with firmware ver 4.5.25](https://forum.gl-inet.com/t/ax1300-on-msc-with-firmware-ver-4-5-25/73970) — forum, 1 posts
- 2026-12-15 — [Doom on the Mudi 7](https://www.reddit.com/r/GlInet/comments/1ylmlzw/doom_on_the_mudi_7/) — r/GlInet, 5 comments
- 2026-12-15 — [Unifi Remote KVM vs Comet PoE KVM. Thoughts on platforms? Security?](https://www.reddit.com/r/GlInet/comments/1ylkmql/unifi_remote_kvm_vs_comet_poe_kvm_thoughts_on/) — r/GlInet, 20 comments
<!-- auto:recent-threads:end -->

## Related pages

- [Troubleshooting](troubleshooting.md)
- [Advanced](advanced.md)
- [Home](../README.md)

## Sources

- [Help](https://docs.gl-inet.com/router/en/4/interface_guide/help/)
- [Log](https://docs.gl-inet.com/router/en/4/interface_guide/log/)
- [How to retrieve the Mobile App Log](https://docs.gl-inet.com/router/en/4/tutorials/how_to_retrieve_the_mobile_app_log/)
- [How to use qlog to capture modem logs](https://docs.gl-inet.com/router/en/4/tutorials/get_module_logs/)
- [How to Obtain Technical Support via AnyDesk](https://docs.gl-inet.com/router/en/4/tutorials/how_to_obtain_technical_support_via_anydesk/)
- [REMOTE SUPPORT DISCLAIMER](https://docs.gl-inet.com/router/en/4/remote_support_disclaimer/)
- [Technical Support via GoodCloud](https://docs.gl-inet.com/router/en/4/tutorials/technical_support_via_goodcloud/)
- [Internet Connection Troubleshooting FAQ](https://docs.gl-inet.com/router/en/4/faq/internet_connection_troubleshooting/)
- [How to export device logs and app logs](https://docs.gl-inet.com/kvm/en/tutorials/how_to_export_device_and_app_logs/)
- [System Overview](https://docs.gl-inet.com/router/en/4/interface_guide/system_overview/)
