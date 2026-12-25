# Network Storage

Network storage turns a USB drive or MicroSD(TF) card attached to a GL.iNet router into a shared drive that Wi-Fi clients can reach. The documented sharing methods are Samba, WebDAV and DLNA, and NTFS, FAT32 and EXT4 are supported formats ([Network Storage](https://docs.gl-inet.com/router/en/4/interface_guide/network_storage/)). Routers with 32 MB of flash or less do not support network storage. This page covers the official sharing and access workflows, the related USB and power settings, and the storage problems users most often report. For fixes beyond what is here, see [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting).

## Before you start

- The power consumption of a USB hard drive is high. Use it with an external power supply, otherwise it may malfunction.
- Some models have a USB port or MicroSD slot but limited storage space, and do not support network storage.
- The web Admin Panel only manages shared folders. To manage files on the device itself, use the [GL.iNet mobile app](https://www.gl-inet.com/pages/app).

## Supported models

Models with USB ports or MicroSD slots usually support network storage. The table follows the [Network Storage](https://docs.gl-inet.com/router/en/4/interface_guide/network_storage/) docs; see that page for the full list. GL-MG1300 (Mango 2) supports Samba only. GL-XE3000 (Puli AX), GL-X3000 (Spitz AX) and GL-AXT1800 (Slate AX) also have MicroSD slots. Models listed with Samba, WebDAV and DLNA include GL-MT6000 (Fortify and Flint 2), GL-BE14000 (Flint 4), GL-BE10000 (Slate 7 Pro), GL-E5800 (Mudi 7), GL-MT3600BE (Beryl 7), GL-MT5000 (Brume 3), GL-BE9300 (Flint 3), GL-BE6500 (Flint 3e), GL-BE3600 (Slate 7), GL-X2000 (Spitz Plus), GL-MT3000 (Beryl AX), GL-MT2500/GL-MT2500A (Brume 2) and GL-AX1800 (Flint).

## Sharing controls and WebDAV access

Sharing is configured on the Network Storage pages of the web Admin Panel. After WebDAV is set up, return to the **Share Folders** page, right-click the "..." icon and copy the HTTPS link; the [WinSCP share-access tutorial](https://docs.gl-inet.com/router/en/4/tutorials/winscp_share_file/) uses that link to connect:

1. Launch WinSCP, select WebDAV and also select TLS/SSL encryption.
2. Paste the link into **Host name**. The port number changes automatically to 6008.
3. Enter your user name and password, save and log in. The shared folder opens.

## Modifying router files with WinSCP

A separate Windows-only tutorial uses WinSCP for the router itself rather than the share, over FTP, SCP, SFTP, WebDAV or S3. The documented SCP login is protocol `SCP`, host `192.168.8.1` (if unchanged), port `22`, username `root` and your admin password. After login you have full control of the router and can view, edit or transfer files. The docs use editing the firewall file in `/etc/config` as an example and warn to be careful not to break settings ([WinSCP on GL.iNet routers](https://docs.gl-inet.com/router/en/4/tutorials/how_to_use_winscp_to_modify_files_on_glinet_routers/)).

## macOS cannot write to a Samba share

Some macOS devices fail when writing to an exFAT-formatted Samba share, reporting errors such as "The operation can't be completed because an unexpected error occurred (error code 100093)" or "error code -50". The [macOS Samba FAQ](https://docs.gl-inet.com/router/en/4/faq/macos_cannot_write_samba/) lists these remedies:

- Check that the shared folder has "Read/Write" permissions for your user account in the web Admin Panel.
- Copy with `cp -X file-name`, or `cp -rX folder-name` for a folder, because Finder adds extended attributes that can conflict with Samba's handling of exFAT.
- Restart the Mac; if it persists, shut down, disconnect external devices, wait 30 seconds and restart.
- Rename the file without special characters or spaces.
- Reconnect the drive: eject it first, wait 10 seconds, plug it back in, and try another USB port.
- Repair disk errors with Disk Utility's First Aid (Applications -> Utilities -> Disk Utility -> select the drive -> First Aid -> Run).
- Change the filesystem: format to FAT32 (MS-DOS FAT) or ext4. Note that ext4 devices may be unrecognised by Windows.
- Update macOS and clear caches (System Settings -> General -> Software Update).

## DLNA media sharing (firmware 3.x documentation)

DLNA sharing appears in the firmware 3.x docs as Multimedia File Sharing: some routers run a DLNA server on the LAN so devices can share photos, music and videos ([Multimedia File Sharing](https://docs.gl-inet.com/router/en/3/tutorials/multimedia_file_sharing/)). Enable it under **APPLICATIONS -> File Sharing -> Multimedia File Sharing**, install the packages if prompted, then enable **Share via DLNA** and click **Apply**. Clients find the **OpenWrt DLNA Server** in Windows Media Player or File Explorer's Network view, or via VLC on iOS and Android. For a MicroSD card, insert it before powering the router; hot-plugging is not supported.

The older [File Sharing](https://docs.gl-inet.com/router/en/3/tutorials/file_sharing/) page notes shares are reachable through `\\192.168.8.1\`, `smb://192.168.8.1/` or a model hostname such as `\\GL-AR750S\`. Permissions are set with Share via LAN, Share via WAN and Writable; NTFS or EXT4 is recommended for writable shares.

## USB-C OTG on Mudi 7

USB OTG (On-The-Go) lets a compatible device switch between Host and Device roles. In Host mode the router supplies power and governs read and write operations; in Device mode it draws power from the host and responds to commands ([USB-C OTG](https://docs.gl-inet.com/router/en/4/tutorials/what_is_usb-c_otg_and_how_to_share_your_network_via_usb-c_otg/)). On the Mudi 7's OTG-capable USB-C port:

- **To a computer:** the router shows a mode selection window after connecting. Once roles are negotiated, the computer sees the router as a USB network adapter, usually without extra drivers.
- **To a smartphone:** in Device mode the router shares its network with the phone; in Host mode the phone's USB tethering can act as an independent WAN interface for Multi-WAN.

The phone must support OTG and the cable must be data-capable; charge-only cables cannot carry network signals. In Device mode the phone may show no connection notification, so check its network settings.

## USB & Power settings (Mudi 7 only)

**SYSTEM -> USB & Power** exists only on GL-E5800 (Mudi 7) ([USB & Power](https://docs.gl-inet.com/router/en/4/interface_guide/usb_power/)). USB options are **USB Protocol Switch** (USB 2.0 or 3.1), **Dual Role USB Mode** (Device or Host), **Power Direction** (Input or Output Priority) and **Power Threshold**, a percentage floor that helps preserve battery life. Power options are **Wi-Fi Idle Timeout** and **Ethernet Idle Timeout** (10 minutes to 2 hours, or never), **Power Off Timeout** (1 hour to 12 hours, or never), **Power On with Charger** and **Auto Standby**.

## Data Statistics

Data Statistics was introduced in firmware v4.9 and lives under **FLOW CONTROL -> Data Statistics**, showing traffic by application and protocol with 1-hour, 1-day and 7-day trends, usage rankings, per-device traffic and one-click blocking ([Data Statistics](https://docs.gl-inet.com/router/en/4/interface_guide/data_statistics/)). Documented limits:

- It does not take effect in Drop-in Gateway mode.
- It cannot work with Network Acceleration; enabling it disables acceleration.
- It only tracks devices on the Client page, so traffic from devices using tunnel interfaces (VPN Client, Tailscale, AstroWarp) is excluded.
- Some models, such as Mango 2 (GL-MG1300), do not support it due to insufficient memory, even on v4.9 or later.
- On firmware v4.11 and above, a switch shows **Application Total Data**: a Top 10 apps chart and an app traffic table.
- Traffic statistics are saved to RAM every 15 seconds and to flash every 1 hour.

## USB modem dropouts and the USB protocol switch

If a USB modem such as a ZTE F50 hotspot drops out repeatedly, the docs attribute it to USB 3.0 / 2.4 GHz Wi-Fi compatibility and recommend switching the port to USB 2.0 under **SYSTEM -> Overview -> External Storage** ([USB modem FAQ](https://docs.gl-inet.com/router/en/4/faq/usb_modem_is_not_working_properly_on_gl_inet_router/)). The same USB path carries phone tethering; see [Connect to the Internet via USB tethering](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/).

## Community reports

Users on r/glinet describe recurring storage problems. These are community reports, not official positions:

- A blank shared-folder panel on a Brume 2 with an external SSD ([Can't Add Shared Folder](https://www.reddit.com/r/glinet/comments/1cg3eqn/cant_add_shared_folder/)).
- exFAT plus SMB plus macOS reported as a bad combination on a Slate AX; reformatting to NTFS and HFS+ made writing work, with slow read and write speeds ([USB storage on GL-AXT1800 Slate](https://www.reddit.com/r/glinet/comments/19arkdw/usb_storage_on_glaxt1800_slate/)).
- Read/write permissions for a Samba user not being enforced on a GL-AXT1800 running firmware 4.2.3 ([Read/Write access for Samba user](https://www.reddit.com/r/glinet/comments/15ijrb9/readwrite_access_for_samba_user_isnt_being/)).
- A GL-AR750S share set to Share via LAN and Writable that could not be reached over SMB from Linux or Android ([SMB is not working on GL-AR750S-Ext](https://www.reddit.com/r/glinet/comments/14qli3g/smb_is_not_working_on_glar750sext/)).
- Copying a file close to 1 GB to an exFAT USB stick causing an MT3000 to reboot mid-copy from Windows and macOS ([MT3000 crashes/reboots](https://www.reddit.com/r/glinet/comments/1df9gr3/mt3000_crashesreboots_when_trying_to_copy_large/)).
- A 64 GB USB stick detected on an AR750S but a 1 TB NVMe-to-USB enclosure not, on exFAT or NTFS ([AR750s max file system size](https://www.reddit.com/r/glinet/comments/1c63f0y/ar750s_max_file_system_size/)).

## Forum threads

Titles only; see the threads for details.

- Forum thread: [Failure to install File Sharing](https://forum.gl-inet.com/t/failure-to-install-file-sharing/18459)
- Forum thread: [Flint 2 ExFat network storage](https://forum.gl-inet.com/t/flint-2-exfat-network-storage/50426)
- Forum thread: [Can't write files in network share (samba) in iOS, ipadOS, GL-AXT1800](https://forum.gl-inet.com/t/cant-write-files-in-network-share-samba-in-ios-ipados-gl-axt1800/24130)
- Forum thread: [Move AdGurard To USB Drive](https://forum.gl-inet.com/t/move-adgurard-to-usb-drive/19532)
- Forum thread: [Turn off/on USB port based on schedule](https://forum.gl-inet.com/t/turn-off-on-usb-port-based-on-schedule/53095)
- Forum thread: [Next UPDATE NEEDS More SPACE: GL-AR300M16 No Space for Luci (After: File Sharing+DLNA)](https://forum.gl-inet.com/t/next-update-needs-more-space-gl-ar300m16-no-space-for-luci-after-file-sharing-dlna/15805)

## Related pages

- [Troubleshooting](https://www.reddit.com/r/glinet/wiki/index/pages/troubleshooting)
- [Advanced](https://www.reddit.com/r/glinet/wiki/index/pages/advanced)
- [Home](https://www.reddit.com/r/glinet/wiki/index)

## Sources

- [Network Storage](https://docs.gl-inet.com/router/en/4/interface_guide/network_storage/)
- [Use WinSCP to access your share files](https://docs.gl-inet.com/router/en/4/tutorials/winscp_share_file/)
- [How to use WinSCP to modify files on GL.iNet routers](https://docs.gl-inet.com/router/en/4/tutorials/how_to_use_winscp_to_modify_files_on_glinet_routers/)
- [macOS cannot write to a Samba share](https://docs.gl-inet.com/router/en/4/faq/macos_cannot_write_samba/)
- [Multimedia File Sharing](https://docs.gl-inet.com/router/en/3/tutorials/multimedia_file_sharing/)
- [File Sharing on GL.iNet Routers](https://docs.gl-inet.com/router/en/3/tutorials/file_sharing/)
- [What is USB-C OTG](https://docs.gl-inet.com/router/en/4/tutorials/what_is_usb-c_otg_and_how_to_share_your_network_via_usb-c_otg/)
- [USB & Power](https://docs.gl-inet.com/router/en/4/interface_guide/usb_power/)
- [Data Statistics](https://docs.gl-inet.com/router/en/4/interface_guide/data_statistics/)
- [USB modem is not working properly on GL.iNet router](https://docs.gl-inet.com/router/en/4/faq/usb_modem_is_not_working_properly_on_gl_inet_router/)
