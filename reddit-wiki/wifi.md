# Wi-Fi and Wireless

The **WIRELESS** page in the web Admin Panel configures the router's Wi-Fi networks: a main network for each supported band, plus MLO Wi-Fi (on selected models), a guest network and an IoT network.

## Wireless settings page

- **Firmware v4.9 and later** — the [Wireless](https://docs.gl-inet.com/router/en/4/interface_guide/wireless/) guide covers MLO Wi-Fi (selected models), Main Network, Guest Network and IoT Network. Supported Wi-Fi bands vary by model.
- **Firmware v4.8 and earlier** — the [Wireless (v4.8 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/wireless_v4.8/) guide documents separate 2.4 GHz, 5 GHz, 6 GHz and MLO Wi-Fi networks, each band being either Main Wi-Fi or Guest Wi-Fi. It notes that some models do not support 5 GHz Wi-Fi (GL-MT300N-V2 Mango, GL-X300B Collie, GL-XE300 Puli) and some have no Wi-Fi function at all (GL-MT5000 Brume 3, GL-MT2500/GL-MT2500A Brume 2).

## Main Network

The Main Network is your primary Wi-Fi network and broadcasts on different radio bands simultaneously, all enabled by default. Click the gear icon to the right of a band to view or modify its settings: SSID, security mode, password, randomized BSSID, TX power, bandwidth and channel. The docs note that the available bands vary by model.

## MLO and Wi-Fi 7

MLO (Multi-Link Operation) is a core feature of Wi-Fi 7 (802.11be): it uses multiple frequency bands at once, such as 2.4 GHz, 5 GHz and 6 GHz, to improve performance, reduce latency and stabilise connections.

Supported models listed in the docs are GL-BE14000 (Flint 4), GL-BE10000 (Slate 7 Pro), GL-MT3600BE (Beryl 7), GL-BE6500 (Flint 3e), GL-BE9300 (Flint 3) and GL-BE3600 (Slate 7).

- Click **Add** to create an MLO network, then **Apply**.
- Select at least two radio bands.
- If the 6 GHz band is selected, WPA3-SAE is the only available security option and is recommended.
- With 6 GHz selected, the 6 GHz BSSID of the MLO network synchronises with the Main Wi-Fi when randomized BSSID is enabled.

The 6 GHz band offers faster, more stable connectivity with less congestion than 2.4 GHz and 5 GHz. The v4.8 guide lists 6 GHz support on Flint 4, Slate 7 Pro, Mudi 7 and Flint 3 only.

## Guest Network

The Guest Network is a dedicated Wi-Fi network for visitors, isolated from the primary network. Its location in the admin panel has moved across firmware versions:

- **Firmware v4.5–v4.9:** **NETWORK** -> **Guest Network**, as documented in the [Guest Network](https://docs.gl-inet.com/router/en/4/interface_guide/guest_network/) guide.
- **Firmware v4.10:** on the Subnet page.
- **Firmware v4.11 and later:** on the LAN page.

Settings include a subnet within the IPv4 private ranges (`192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8`), a default gateway of **192.168.9.1**, and a netmask defaulting to **255.255.255.0** (or 255.255.0.0 for a larger subnet). **AP Isolation** (since firmware v4.5) stops client devices from communicating with other devices on the same network and applies to Wi-Fi clients only, not wired devices. **Block WAN Subnets** (since firmware v4.8) prevents the guest network from reaching the upstream network and its subnet. The DHCP server for the guest network is enabled when the network is enabled; lease time, gateway, DNS servers and LPR server are under **Advanced**.

The [guest network tutorial](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_a_guest_network/) shows the older layout: under **Wireless**, open the **Guest Wi-Fi** tab for the band, enable Wi-Fi, then use **Modify** to set a name and password.

## IoT Network

Introduced in firmware v4.9, the IoT Network is a dedicated Wi-Fi network for IoT devices, isolated from the primary network. Go to **NETWORK** -> **IoT Network**. The default gateway is **192.168.10.1** (change it if it conflicts with your local network) and the netmask defaults to 255.255.255.0. AP Isolation (since v4.5) and Block WAN Subnets (since v4.8) work as on the guest network, and the DHCP server is enabled whenever the IoT Network is enabled. See [IoT Network](https://docs.gl-inet.com/router/en/4/interface_guide/iot_network/).

## Mesh

Mesh, based on the Wi-Fi EasyMesh standard, extends whole-home coverage and enables seamless roaming between a main router and mesh nodes. It was introduced in firmware v4.10, and the docs state that Mango 2 (GL-MG1300) and Mudi 7 (GL-E5800) do not support Mesh even on v4.10 or later. Supported models include Flint 3 (GL-BE9300), Slate 7 (GL-BE3600), Flint 2 (GL-MT6000) and Beryl AX (GL-MT3000); models marked with ※ (Flint 4, Slate 7 Pro, Beryl 7, Flint 3e, Puli AX, Spitz AX) support Mesh in beta firmware. See [Mesh](https://docs.gl-inet.com/router/en/4/interface_guide/mesh/) for the full lists and mode comparison.

To build a mesh, following the guide's Flint 3 and Slate 7 example:

1. Power on the mesh node near the main router, open its admin panel, go to **MESH** and click **Mesh Node**. It becomes discoverable with no network connection.
2. On the main router, connect the internet via Ethernet, Repeater, Tethering or Cellular, then go to **MESH** and click **Main Router**.
3. Add nodes by **Wi-Fi Scan** (click **Start Scanning**, select devices, click **Add**) or by **Ethernet Backhaul**.

## Extender, Access Point and other network modes

**NETWORK** -> **Network Mode** changes the router's operating role. Most wireless models support Router, Access Point, Extender and WDS modes (some do not support WDS). In Access Point mode the router disables NAT and DHCP and acts as a wireless transmitter and switch. In Access Point, WDS or Bridge mode you cannot reach the admin panel at the original LAN IP — use the address assigned by the upstream router, or press and hold reset for 4 seconds to return to Router mode. Non-router modes disable features including Guest Network, DNS, IPv6, AdGuard Home, VPN, Multi-WAN, DHCP Server and Network Acceleration. See [Network Mode](https://docs.gl-inet.com/router/en/4/interface_guide/network_mode/).

## Coverage, transmit power and access points

The [coverage tutorial](https://docs.gl-inet.com/router/en/4/tutorials/understanding_wifi_coverage_access_points_and_transmit_power/) explains the trade-offs:

- **Single router:** higher transmit power generally increases coverage and keeps a usable connection farther away; leaving transmit power at its default or automatic setting is recommended. Lowering it does not reduce RF energy from neighbours.
- **Multiple APs:** the goal is several smaller, well-defined coverage cells that overlap only enough for continuous coverage and reliable roaming. Maximum power on every AP causes excessive overlap and can produce **sticky clients** — a device stays on a distant AP with lower SNR, lower modulation rates, more retransmissions, lower throughput and higher latency.
- **Roaming** is normally decided by the client device using its own thresholds; routers and APs only assist. Reducing overlap helps clients roam sooner.
- **Spatial reuse:** APs on the same channel that hear each other wait longer for airtime, reducing throughput.

The [wireless coverage FAQ](https://docs.gl-inet.com/router/en/4/faq/what_is_the_wireless_coverage_of_my_router/) lists additional factors: wireless chipset (Wi-Fi 6/6E or later improves efficiency and anti-interference ability), band (2.4 GHz penetrates better with longer range but lower bandwidth; 5 GHz is faster but reaches less far), TX power (adjustable on the **WIRELESS** page; lowering it reduces interference but shortens coverage), router location (central and elevated), physical obstacles such as concrete, brick or metal walls and floors, and interference from neighbouring routers, smart home devices, cameras and appliances such as microwaves.

## Channels, bands and bandwidth

Per-band settings in the Wireless page include channel and bandwidth alongside security, TX power and randomized BSSID. The older v3 [MESH / WIRELESS](https://docs.gl-inet.com/router/en/3/setup/gl-b2200/wireless/) guide describes the fields: bandwidth as channel width, TX power (dBm) as signal strength, Wi-Fi Mode as the IEEE standard, and **Channel Optimization** to select a channel automatically.

## Hotspot scan failures

When the router is used as a repeater, two hotspot scanning problems have official answers:

- **iPhone 5G hotspot not visible:** check the iPhone Hotspot settings and turn off **Maximise Compatibility**. Keeping the iPhone screen unlocked also helps, per the Repeater guide.
- **Android 5G hotspot not visible:** some Android phones set their 5G hotspot to a US channel by default, which a router purchased outside the US may not support. The [FAQ](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_android_5g_hotspot/) directs you to **SYSTEM** -> **Advanced Settings** -> **Go to LuCI**, then **Network** -> **Wireless**, edit the 5 GHz radio, and set the country code to US under Advanced Settings, then **Save & Apply**.

## Wi-Fi calling on Opal

For Wi-Fi Calling on the Opal (GL-SFT1200), the [FAQ](https://docs.gl-inet.com/router/en/4/faq/how_to_make_wifi_calling_work_on_opal/) advises upgrading to the latest firmware and then disabling Network Acceleration under **NETWORK** -> **Network Acceleration**, noting that Wi-Fi Calling works properly for many users after that change.

## Hardware and network acceleration

Acceleration moves packet forwarding from the CPU to dedicated hardware, raising throughput and lowering CPU load, with trade-offs. The [Hardware Acceleration](https://docs.gl-inet.com/router/en/4/interface_guide/hardware_acceleration/) guide applies to firmware v4.2 and earlier (later firmware uses a Network Acceleration page). When enabled, Client Speed and Traffic Statistics and Client Speed Limit do not work properly. The docs recommend hardware NAT when throughput is the priority, and software NAT (acceleration off) when you rely on SQM, QoS, per-client limits or low latency, because offloaded packets bypass the kernel queueing disciplines.

## Community reports

Users on r/GlInet report:

- Repeater scanning that found SSIDs only after selecting 2.4 GHz on Beryl AX (GL-MT3000). [Post](https://www.reddit.com/r/GlInet/comments/1axvgdm/disappointed_with_beryl_ax/)
- Wi-Fi dropping on 5 GHz for distant devices with Flint 2 firmware 4.5.6. [Post](https://www.reddit.com/r/GlInet/comments/1b8kdls/wifi_keeps_dropping_on_flint2_with_latest_456/)
- iOS devices failing to join the 2.4 GHz radio on Beryl AX while 5 GHz worked. [Post](https://www.reddit.com/r/GlInet/comments/1dveq1q/beryl_ax_issues_with_ios_devices_and_24g_spectrum/)

Forum threads on Wi-Fi topics include:

- Forum thread: [Flint 2: worse Wi-Fi coverage on 4.8.4 compared to 4.8.3](https://forum.gl-inet.com/t/flint-2-worse-wi-fi-coverage-on-4-8-4-compared-to-4-8-3/67859)
- Forum thread: [GL-MT6000 poor wifi coverage](https://forum.gl-inet.com/t/gl-mt6000-poor-wifi-coverage/35915)

## Related pages

- [Internet and WAN](https://www.reddit.com/r/GlInet/wiki/index/pages/internet-wan)
- [DNS and AdGuard Home](https://www.reddit.com/r/GlInet/wiki/index/pages/dns-adguard)
- [Troubleshooting](https://www.reddit.com/r/GlInet/wiki/index/pages/troubleshooting)
- [Home](https://www.reddit.com/r/GlInet/wiki/index)

## Sources

- [Wireless (v4.9 and later)](https://docs.gl-inet.com/router/en/4/interface_guide/wireless/)
- [Wireless (v4.8 and earlier)](https://docs.gl-inet.com/router/en/4/interface_guide/wireless_v4.8/)
- [Guest Network](https://docs.gl-inet.com/router/en/4/interface_guide/guest_network/)
- [IoT Network](https://docs.gl-inet.com/router/en/4/interface_guide/iot_network/)
- [Mesh](https://docs.gl-inet.com/router/en/4/interface_guide/mesh/)
- [Network Mode](https://docs.gl-inet.com/router/en/4/interface_guide/network_mode/)
- [Understanding Wi-Fi Coverage, Access Points, and Transmit Power](https://docs.gl-inet.com/router/en/4/tutorials/understanding_wifi_coverage_access_points_and_transmit_power/)
- [What is the wireless coverage of my router?](https://docs.gl-inet.com/router/en/4/faq/what_is_the_wireless_coverage_of_my_router/)
- [Cannot Scan iPhone 5G Hotspot](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_iphone_5g_hotspot/)
- [Cannot Scan Android 5G Hotspot](https://docs.gl-inet.com/router/en/4/faq/cannot_scan_android_5g_hotspot/)
- [How to make Wi-Fi Calling work on Opal (GL-SFT1200)?](https://docs.gl-inet.com/router/en/4/faq/how_to_make_wifi_calling_work_on_opal/)
- [Hardware Acceleration](https://docs.gl-inet.com/router/en/4/interface_guide/hardware_acceleration/)
