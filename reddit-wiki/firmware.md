# Firmware

GL.iNet router firmware comes from the GL.iNet download center and is installed either from the web Admin Panel or, when the router will not boot normally, over U-Boot. Below: where to get firmware, how upgrades and downgrades work on v4.x, how settings carry over, what recent feature releases changed, and how to recover from update failures.

## Where to download firmware

1. Open the [GL.iNet firmware download center](https://dl.gl-inet.com/) and select your router model.
2. Pick a tab: **Stable** (official release, recommended for most users), **Beta** (certain models only; pre-release still in development), or **Snapshot** (certain models only; daily build with the latest updates).
3. Click **Download**. For admin-panel upgrades choose **DOWNLOAD FOR COMMON UPGRADE AND U-BOOT**; some models have two variants, so pick the U-Boot-compatible one for U-Boot flashing.

See [How to download the firmware for my GL.iNet router?](https://docs.gl-inet.com/router/en/4/faq/how_to_download_firmware/).

## Update options in the admin panel

Go to **SYSTEM** > **Upgrade**, documented in [Upgrade](https://docs.gl-inet.com/router/en/4/interface_guide/upgrade/).

- **Online Upgrade** checks for the latest official firmware, downloads it, and flashes it on the router. The current version is shown in the Firmware Online Upgrade section.
- **Accept Preview Plan** lets you try features before the final version; the docs note these upgrades may not be stable.
- **Local Upgrade** takes a manually uploaded file, for upgrading, downgrading, or installing beta firmware of a specific version.
- **Modem Upgrade** (cellular routers) updates modem firmware online or from a local file; the docs recommend contacting technical support before doing so.
- **DPI Online Upgrade** updates the DPI engine and signature database; introduced in firmware v4.11.

If an online upgrade shows **Download Failed**, go to **System** > **Time Zone** and fix the time zone error by syncing to the browser. On v4.x, the manual tutorial notes that routers do not offer the auto-update feature; instead an "Upgrade Reminder" prompt appears after sign-in and its **Upgrade** button installs the listed version.

## Manual upgrade or downgrade (v4.x to v4.x)

Steps are the same for both directions; see [How to manually upgrade or downgrade your router firmware (from v4.x to v4.x)?](https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/).

1. Sign in to the admin panel and, for an upgrade, check the current version under **SYSTEM** > **Upgrade**.
2. Download the firmware file for your model from the download center.
3. Optionally back up settings: **SYSTEM** > **Advanced Settings**, log in to LuCI, then **System** > **Backup / Flash Firmware** > **Generate archive**. That file applies only to the firmware version at the time of backup.
4. Go to **SYSTEM** > **Upgrade**, click **Local Upgrade**, and select the file; the system verifies the firmware.
5. Toggle **Keep Settings** on when upgrading, and leave it off when downgrading.
6. Click **Install**. Do not power off during the upgrade; the router login screen appears when it finishes.

## Keeping settings

**Keep Settings** appears in both the tutorial and the upgrade page.

- When enabled, current settings are retained and you are prompted to reinstall any user-installed packages after the upgrade completes.
- The docs say not to enable it when downgrading.
- Upgrading from 3.x to 4.x must not keep settings: 4.x firmware is not compatible with 3.x firmware, and keeping settings may cause instability. Back up critical settings first.

## Release tracks and feature updates

The official feature-update pages summarize each release:

| Release | Headline changes |
| --- | --- |
| [Firmware v4.9](https://docs.gl-inet.com/router/en/4/features_update/firmware_v4.9/) | Flow Control with DPI Engine (Netify signature database), Data Statistics, Content Filter, QoS, SQM, Parental Control (moved from Applications) |
| [Firmware v4.10](https://docs.gl-inet.com/router/en/4/features_update/firmware_v4.10/) | Mesh (Wi-Fi EasyMesh-based), GL.iNet Account, GoodCloud binding changes, Subnet page, Ethernet Port page with WAN/LAN role switching |
| [Firmware v4.11](https://docs.gl-inet.com/router/en/4/features_update/firmware_v4.11/) | Network Quality, Security Scan, UPnP, consolidated DNS page, QoS scheduling options, SQM with cake and fq_codel |

The index is [Features Update](https://docs.gl-inet.com/router/en/4/features_update/). Beta builds are announced in the forum, for example [New firmware version 4.8 being released for beta testing](https://forum.gl-inet.com/t/new-firmware-version-4-8-being-released-for-beta-testing/57450), [Firmware v4.9 Preview: What to Expect](https://forum.gl-inet.com/t/firmware-v4-9-preview-what-to-expect/68088), and [Router SDK v4.11 Beta Test Recruitment](https://forum.gl-inet.com/t/router-sdk-v4-11-beta-test-recruitment-enriching-your-home-router-daily-network-experience/71061); only titles and metadata are available.

## Stuck on "Installing" during a firmware update

Check after each step and stop when resolved; see [Stuck on "Installing" during firmware update](https://docs.gl-inet.com/router/en/4/faq/stuck_on_installing_during_firmware_update/).

1. Verify the update: log in at `192.168.8.1` and check the firmware version in the upper-left corner. If it matches the target, the update succeeded.
2. Ensure a stable network connection and re-upload the firmware.
3. Re-upload using a different browser (for example Edge or Safari).

If the router cannot be reached or does not boot, the page refers to its admin-panel and U-Boot articles.

## Stuck on "Rebooting" after a firmware reboot

See [Stuck on "Rebooting" during firmware reboot](https://docs.gl-inet.com/router/en/4/faq/stuck_on_rebooting_during_firmware_reboot/): wait at least 5 minutes (reboots can run long after an update); if incomplete, unplug power, wait 30 seconds, then power on; retry `192.168.8.1`, then a private/incognito window, then a different browser; if the admin panel is still unreachable, reset to factory defaults.

## Stuck on "Reverting" during a firmware reset

See [Stuck on "Reverting" during firmware reset](https://docs.gl-inet.com/router/en/4/faq/stuck_on_reverting_during_firmware_reset/). The sequence matches the reboot case with a 10-minute wait: wait 10 minutes, power off for 30 seconds, retry `192.168.8.1` (a successful revert leads to the setup guide), then an incognito window, then another browser, then a factory reset.

## Reset firmware

**SYSTEM** > **Reset Firmware** > **Delete All and Reboot** returns the router to a clean state. All settings, applications and data are lost, the process takes about 2 minutes, and the router must not be powered off. On models without a touchscreen the physical method is holding the reset button for 10 seconds, shown in the page's video guides for when the admin panel is unreachable. See [Reset Firmware](https://docs.gl-inet.com/router/en/4/interface_guide/reset_firmware/) and [How to repair network or factory reset?](https://docs.gl-inet.com/router/en/4/faq/repair_network_or_reset_firmware/). A 4-second press is network repair.

## Upgrading from firmware 3.x to 4.x

[How to upgrade to firmware 4.x?](https://docs.gl-inet.com/router/en/4/faq/upgrade_to_4/) is marked outdated and points to the current upgrade guide. It states: do not keep settings when upgrading from v3.x to v4.x, and back up critical settings first; the GL-B1300 and GL-S1300 do not support the mesh function in v4.x. Method 1 is a local upgrade: first move to the latest stable 3.x, download the 4.x firmware marked for common upgrade, then **Upgrade** > **Local Upgrade**. Method 2 downloads the 4.x firmware marked for U-Boot and flashes it via the U-Boot guide.

## U-Boot: debrick and U-Boot upgrade

The [U-Boot debrick guide](https://docs.gl-inet.com/router/en/4/faq/debrick/) re-installs firmware when the router cannot be accessed, for example after flashing the wrong firmware. The operation removes settings and installed plugins, and GL-E5800 (Mudi 7) currently does not support flashing via U-Boot.

You need a computer with an Ethernet port (or a USB-to-Ethernet adapter), an Ethernet cable, and optionally a pin for recessed reset pinholes:

1. Download the U-Boot-compatible firmware for your model from the download center.
2. Disconnect power, connect the computer to the Ethernet LAN port, and leave all other ports unconnected. Do not use a LAN port that can be switched to WAN; on the GL-MT6000 (Flint 2) use LAN 2, LAN 3, or LAN 4 rather than LAN 1.
3. Hold Reset firmly while powering on, and release at the model's cue (on touchscreen models, only when prompted on screen).
4. Set the computer's IP address to `192.168.1.2` and open the U-Boot web interface as prompted (for example `http://192.168.1.1` on touchscreen models).

Identical models from different batches may use different LED colours or sequences; follow the change in LED state.

| Model | Release cue |
| --- | --- |
| GL-MT6000 (Fortify) | Blue LED flashes 6 times, then solid white |
| GL-MG1300 (Mango 2) | Blue LED flashes 7 times, then solid white |
| GL-MT3600BE (Beryl 7) | Blue LED flashes 7 times, then solid white |
| GL-BE14000, GL-BE10000, GL-BE3600 | After about 5 seconds a 5-second countdown appears on the touchscreen; keep pressing until the next prompt |

**Upgrading U-Boot itself** is a separate operation: [Upgrade U-Boot Version](https://docs.gl-inet.com/router/en/4/faq/upgrade_uboot_version/). The warning states that upgrading U-Boot is very dangerous and generally not recommended; if it fails the device is bricked with no way to restore it, so do it only when necessary or instructed by GL.iNet support. Power must not be turned off during the process, the U-Boot file must come from GL.iNet support (`support@gl-inet.com`), and the process uses the same Ethernet-only connection, Reset-while-powering method, and `192.168.1.2` address.

## Community-reported issues

Reports from users on r/glinet, not official documentation:

- Repeater mode failing to see any SSIDs on Beryl AX after updating to v4.5.0, with 2.4 GHz-only scanning working: [Disappointed with Beryl AX](https://www.reddit.com/r/glinet/comments/1axvgdm/disappointed_with_beryl_ax/).
- Firmware later than 4.2.2 breaking repeater Wi-Fi scanning on Beryl AX, with the user downgrading back to 4.2.2: [Firmware later than 4.2.2 does not work for my Beryl AX](https://www.reddit.com/r/glinet/comments/16m4egr/firmware_later_than_422_does_not_work_for_my/).
- Wi-Fi dropping for distant devices on Flint 2 with 4.5.6: [Wifi keeps dropping on Flint2 with latest 4.5.6 firmware](https://www.reddit.com/r/glinet/comments/1b8kdls/wifi_keeps_dropping_on_flint2_with_latest_456/).
- Losing the GL.iNet admin panel at `192.168.8.1` after installing OpenWrt 23.05.3 via sysupgrade, while LuCI remained reachable: [GL-MT3000: Updated firmware to OpenWRT 25.05.3 but can't seem to access the Admin Panel anymore](https://www.reddit.com/r/glinet/comments/1dey8ea/glmt3000_updated_firmware_to_openwrt_25053_but/).

## Related pages

- [Getting started](https://www.reddit.com/r/glinet/wiki/index/pages/getting-started)
- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)
- [Models](https://www.reddit.com/r/glinet/wiki/index/pages/models)
- [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [How to download the firmware for my GL.iNet router?](https://docs.gl-inet.com/router/en/4/faq/how_to_download_firmware/)
- [Upgrade](https://docs.gl-inet.com/router/en/4/interface_guide/upgrade/)
- [How to manually upgrade or downgrade your router firmware (from v4.x to v4.x)?](https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/)
- [Features Update](https://docs.gl-inet.com/router/en/4/features_update/)
- [Stuck on "Installing" during firmware update](https://docs.gl-inet.com/router/en/4/faq/stuck_on_installing_during_firmware_update/)
- [Stuck on "Rebooting" during firmware reboot](https://docs.gl-inet.com/router/en/4/faq/stuck_on_rebooting_during_firmware_reboot/)
- [Stuck on "Reverting" during firmware reset](https://docs.gl-inet.com/router/en/4/faq/stuck_on_reverting_during_firmware_reset/)
- [Reset Firmware](https://docs.gl-inet.com/router/en/4/interface_guide/reset_firmware/)
- [How to upgrade to firmware 4.x?](https://docs.gl-inet.com/router/en/4/faq/upgrade_to_4/)
- [Using Uboot to unbrick your router](https://docs.gl-inet.com/router/en/4/faq/debrick/)
- [Upgrade U-Boot Version](https://docs.gl-inet.com/router/en/4/faq/upgrade_uboot_version/)
