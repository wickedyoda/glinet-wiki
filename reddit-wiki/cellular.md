# Cellular

GL.iNet's cellular range runs from single-SIM travel routers to the 5G dual-SIM Spitz AX (GL-X3000), and many non-cellular routers take a USB modem. This page covers SIM and eSIM setup, SMS, antennas, module firmware and documented carrier issues; for the line-up see [Models](https://www.reddit.com/r/glinet/wiki/index/pages/models).

## Cellular setup is documented per firmware version

| Firmware | Interface guide |
| --- | --- |
| v4.7 and earlier | [Connect to the Internet via cellular (v4.7 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.7/) |
| v4.8 – v4.9 | [Connect to the Internet via cellular (v4.8–v4.9)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular/) |
| v4.10 and later | [Connect to the Internet via cellular (v4.10)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.10/) |

Each guide divides devices into routers with a built-in 4G/5G module and one or two SIM slots, and non-cellular routers that take a USB dongle (not included) — for example the Beryl AX (GL-MT3000). Activate a SIM in a smartphone first, since some cards require activation, then power the router off, insert the SIM and power on; if you insert it after boot, refresh the page or restart.

## Adding a SIM

Open **INTERNET** -> **Cellular**. With no SIM the page reports "Your SIM card has not been detected"; after insertion the router starts connecting and then shows carrier, signal strength, band and data usage.

- **Details & Configuration** opens **Network Information** (SIM Operator, Phone Number, ICCID, APN, Max Bit Rate, IPv4 Address, IPv4 DNS Server) and **Network Settings** (APN and similar). Max Bit Rate (AMBR) is the operator-provisioned aggregate limit for non-GBR bearers.
- If automatic setup fails, edit the SIM profile in **SIM Card Settings** (v4.8 and later) or **Manual Setup** (v4.7 and earlier).
- The v4.10 guide uses the Mudi 7 (GL-E5800), which has a built-in eSIM and dual Nano-SIM slots with Dual SIM Dual Standby.

## eSIM management and the physical eSIM card

The [eSIM Management](https://docs.gl-inet.com/router/en/4/interface_guide/esim_management/) page lists supported models: GL-X2000, GL-X3000, GL-XE3000, GL-E750V2, and — module-dependent — GL-E750, GL-XE300, GL-X750 and GL-X300B. On the latter, EC25-AF, EC25-E and EG25-G require eSIM-supported firmware, EP06-E needs a module firmware upgrade, and EP06-A does not work. GL-E750V2 vSIM does not support it; the Mudi 7, with a built-in eSIM, reads the card as an ordinary SIM.

Under **APPLICATIONS** -> **eSIM Management**, **Current eSIM Status** shows EID, ICCID, IMSI, eSIM OS version, storage and profile count. The [physical eSIM card guide](https://docs.gl-inet.com/router/en/4/tutorials/how_to_use_esim_physical_card_with_glinet_routers/) lists card features: 4G/5G support, adding and removing profiles, and a seed profile with 1 GB free data for the US and Europe plus 100 MB global, valid one year from activation.

If installation fails, the [FAQ](https://docs.gl-inet.com/router/en/4/faq/esim_profile_installation_failed/) suggests confirming the router is online, switching to manual public DNS, disabling AdGuard Home, checking the profile is not already activated, adding an `LPA:` prefix to a raw activation code, entering a confirmation code if required, and exporting the eSIM log for support.

## SMS and SMS forwarding

Both require the original 4G LTE/5G NR module and are not supported on other modules or USB modules. The [SMS](https://docs.gl-inet.com/router/en/4/tutorials/sms/) page lists supported models — Mudi 7, Spitz Plus, Spitz AX, Puli AX, Mudi, Spitz, Puli and Collie — and an unsupported list covering non-cellular routers.

To read or send messages, go to **INTERNET** -> **Cellular** and click the envelope icon. Sending needs an international area code, a choice of SIM, and a message within 160 characters.

[SMS Forwarding](https://docs.gl-inet.com/router/en/4/tutorials/sms_forwarding/) pushes incoming messages to configured recipients, with SMTP server, encryption (none, SSL/TLS, STARTTLS), username, password and subject. Gmail, Outlook, iCloud and Yahoo are presets, but a preset does not guarantee compatibility with the provider's authentication requirements.

- Gmail needs an app password and two-step verification (ports 465 and 587).
- Outlook.com requires OAuth2 over `smtp-mail.outlook.com` port 587 with STARTTLS; confirm your firmware supports it.

## External antennas

The [antenna guide](https://docs.gl-inet.com/router/en/4/tutorials/understanding_external_cellular_antennas/) states an external antenna may improve signal but does not guarantee higher speed. It may help in RVs, basements, concrete or metal buildings and rural areas, and may not help if signal is strong, the tower is congested, the carrier limits speeds, your bands are unsupported, the cable is too long or the antenna sits where the internal ones are. Try a window or higher position first, and check connector type, carrier bands, LTE/5G support and environment.

Many GL.iNet routers have several cellular ports for MIMO: connect all leads, use a compatible MIMO antenna and follow the maker's spacing advice, since one antenna on a multi-antenna router can reduce performance. Gain is in dBi (higher gain is usually more directional) and cable adds loss.

[How to install or change external antennas](https://docs.gl-inet.com/router/en/4/tutorials/how_to_install_or_change_antennas/) gives the ports per model:

| Model | Antennas |
| --- | --- |
| Mudi 7 (GL-E5800) | Two TS-9 female ports, 600 MHz – 6 GHz, needing TS-9 male antennas |
| Spitz AX (GL-X3000) / Puli AX (GL-XE3000) | 2 × Wi-Fi (RP-SMA) on Wi-Fi 1/2; 4 × 5G NR (SMA, 600 MHz – 6 GHz) on MAIN, DIV, MIMO 1, MIMO2 |
| Spitz Plus (GL-X2000) | 2 Wi-Fi (RP-SMA); 2 × 4G (SMA, 600 MHz – 3.8 GHz) |
| Spitz (GL-X750/GL-X750V2) | 2 × 4G (SMA, 700 – 2700 MHz) |
| Collie (GL-X300B) | RS485, BLE and GPS variants: 1 × 4G plus 1–2 × 2.4 GHz Wi-Fi (BLE variant adds BLE) |

## Carrier aggregation

[Carrier aggregation](https://docs.gl-inet.com/router/en/4/tutorials/how_to_check_carrier_aggregation/) cannot be enabled in the admin panel — it depends on carrier support — but it can be checked. Under **INTERNET** -> **Cellular**, open the three-dot menu, choose **Modem AT Command**, send `AT+QCAINFO`, and multiple bands in the result mean aggregation is active.

## Modem firmware and logs

[Upgrade Quectel Module Firmware](https://docs.gl-inet.com/router/en/4/tutorials/upgrade_quectel_module_software/) covers GL-X3000/GL-XE3000 via **SYSTEM** -> **Upgrade** -> **Modem Local Upgrade** with the `.zip` package, or by SSH using `QFirehose`, then checking `gl_modem -B 0001:01:00.0 AT AT+QGMR`. Older models (GL-MiFi, GL-XE300, GL-X750, GL-E750) use a USB drive and `QFirehose-ar9531`. When a connection is unstable, [qlog](https://docs.gl-inet.com/router/en/4/tutorials/get_module_logs/) captures modem logs over SSH, with sequences for GL-E5800 and GL-X2000.

## Troubleshooting a cellular connection

The [Cellular Network Troubleshooting Guide](https://docs.gl-inet.com/router/en/4/faq/cellular_network_troubleshooting_guide/) has two groups of checks.

**Hardware:** use the standard power adapter; confirm Modem name, IMEI and SIM ICCID appear (on v4.8 and later under **View More Information**); check signal and cells info; confirm the bands match your region.

**Software:** ensure the cellular program has started (try **Abort** then **Connect**); test the 3G protocol where required (**Manual Setup** -> **Protocol** on v4.7 and earlier, **SIM Card Settings** -> **Protocol** on v4.8 and later); set the correct APN; enable **Band Masking**; lock or unlock a tower, available on Mudi 7, Spitz AX, Puli AX and Spitz Plus (Spitz Plus on v4.7 and above). The docs caution that a locked tower is still retried after reboots in a new location.

## USB modems

The FAQ [USB modem is not working properly](https://docs.gl-inet.com/router/en/4/faq/usb_modem_is_not_working_properly_on_gl_inet_router/) describes dropouts with modems such as the ZTE F50, attributed to interference between a USB 3.0 port and 2.4 GHz Wi-Fi; switching to USB 2.0 under **SYSTEM** -> **Overview** -> **External Storage** -> **USB Protocol Switch** is the suggested remedy. Adequate power supply matters for USB modems, and the same power-off, insert, power-on sequence applies.

## Known carrier issue: EE SIM cards

A [problem notification](https://docs.gl-inet.com/router/en/4/faq/problem_notification_and_solutions_for_x3000_x2000_failure_to_work_with_ee_sim_cards/) covers GL-X3000, GL-XE3000 and GL-X2000 with EE SIM cards: some EE SIMs are IPv4-only while the routers defaulted to IPv4 and IPv6 together. Updated firmware changes the default to IPv4, and IPv6 can be re-enabled in the admin panel. For other models the documented workaround is running `AT+CGDCONT=1,"IP","User_APN"`, `AT+CFUN=0` and `AT+CFUN=1` from **Modem AT Command** after each restart, with the APN typically "everywhere" for EE.

## Spitz AX in an RV

The [RV guide](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_and_use_spitz_ax_gl-x3000_in_your_recreational_vehicle/) says to prepare SIM cards or a USB cable for tethering, an APN from the operator, optionally a roof antenna, and a Starlink subscription for areas without coverage. Place the router centrally and unobstructed within a metre of power, with the supplied adhesive pad or wall mounts. For a roof antenna it suggests MobileMark's LTMG942; other brands need four cellular antennas covering 600 MHz – 6 GHz plus two Wi-Fi antennas covering 2.4–2.5 GHz and 5.15–5.84 GHz. A 7-in-1 antenna works but only six leads connect, the DIV/GNSS port carries GPS (command line, not a map), and the RF cable should stay short.

## What users on r/glinet report

- A Spitz AX owner on T-Mobile Home Internet in Texas described moving a SIM from a home hotspot and updating the IMEI, reaching about 200 Mbps down and 5–10 Mbps up.
- TTL threads appear, including `iptables` rules on a Mudi E750 (firmware 3.217); these are community workarounds, not GL.iNet features.
- [GL-X3000 Cellular Flapping](https://www.reddit.com/r/glinet/comments/1cwfkri/glx3000_cellular_flapping/) reports a modem repeatedly losing and re-acquiring signal on a Greek carrier, with good signal readings and about 50% ping loss.

Forum threads (titles only): [Constantly Loosing Cellular Connection on Spitz x3000](https://forum.gl-inet.com/t/constantly-loosing-cellular-connection-on-spitz-x3000/40793), [Is eSIM currently supported on Mudi or any other router?](https://forum.gl-inet.com/t/is-esim-currently-supported-on-mudi-or-any-other-router/31197), [GL-MT3000 using ZTE F50 5G USB wingle](https://forum.gl-inet.com/t/gl-mt3000-using-zte-f50-5g-usb-wingle/34161).

## Related pages

- [Models](https://www.reddit.com/r/glinet/wiki/index/pages/models) — router line-up.
- [Internet & WAN](https://www.reddit.com/r/glinet/wiki/index/pages/internet-wan) — Multi-WAN, failover and tethering.
- [VPN & remote access](https://www.reddit.com/r/glinet/wiki/index/pages/vpn) — running VPN over a cellular link.
- [Support & community](https://www.reddit.com/r/glinet/wiki/index/pages/support) and [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [Connect to the Internet via cellular (v4.10)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.10/)
- [Connect to the Internet via cellular (v4.8–v4.9)](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular/)
- [eSIM Management](https://docs.gl-inet.com/router/en/4/interface_guide/esim_management/)
- [SMS](https://docs.gl-inet.com/router/en/4/tutorials/sms/) and [SMS Forwarding](https://docs.gl-inet.com/router/en/4/tutorials/sms_forwarding/)
- [Understanding external cellular antennas](https://docs.gl-inet.com/router/en/4/tutorials/understanding_external_cellular_antennas/)
- [How to check the carrier aggregation status on your cellular router](https://docs.gl-inet.com/router/en/4/tutorials/how_to_check_carrier_aggregation/)
- [Cellular Network Troubleshooting Guide](https://docs.gl-inet.com/router/en/4/faq/cellular_network_troubleshooting_guide/)
- [Upgrade Quectel Module Firmware](https://docs.gl-inet.com/router/en/4/tutorials/upgrade_quectel_module_software/)
- [Problem Notification ... EE SIM Cards](https://docs.gl-inet.com/router/en/4/faq/problem_notification_and_solutions_for_x3000_x2000_failure_to_work_with_ee_sim_cards/)
- [How to set up and use Spitz AX (GL-X3000) in your recreational vehicle](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_and_use_spitz_ax_gl-x3000_in_your_recreational_vehicle/)
