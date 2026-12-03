---
title: "ALFA Wireless Card Compatibility with ASUS Ascent GX10 (GB10)"
date: 2026-09-03
draft: false
slug: "alfa-asus-ascent-gx10-compatibility"
tags:
  - "ALFA"
  - "ASUS"
  - "Ascent-GX10"
  - "GB10"
  - "DGX-OS"
  - "AWUS036ACM"
  - "AWUS036AXML"
  - "ARM64"
categories:
  - "Hardware Guide"
description: "9 ALFA USB Wi-Fi adapters on ASUS Ascent GX10 (GB10): tested on kernel 6.17, all use in-kernel drivers with no DKMS; 6 models hit 30/30 dual-band injection, AXM/AXML injection unverified."
featureimage: ""
author: "benny-lai"
lastmod: 2026-12-02
---

> 📌 Updated with round-2 (2026-11-23–2026-12-02) GX10 test results: on the ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia), all 9 ALFA adapters distributed by Yupitek use in-kernel drivers and work as soon as they are plugged in, with no DKMS needed. Full data: [ALFA 9-Card ARM64 Test Matrix](/en/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/). Tested on the GX10 only; other GB10 models have not been tested individually.

## 1. Problem Summary

Customer Inquiry: "Can the ALFA series USB wireless network cards be used on the ASUS Ascent GX10 (NVIDIA GB10 Grace Blackwell) AI supercomputer?"

Short Conclusion: The ASUS Ascent GX10 and the NVIDIA DGX Spark use the same GB10 chip and the same NVIDIA kernel series. We tested the 9 ALFA USB network cards distributed by Yupitek (AWUS036ACM / ACHM / ACH / ACS / EACS / AX / AXER / AXM / AXML) on an ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia): all of them use in-kernel drivers and work as soon as they are plugged in, with no compilation or DKMS required. The model covered in this article is the test machine itself. Functional differences (round 2, 2026-11-23–2026-12-02): all 9 models pass 2.4 & 5 GHz (5G 80 MHz) AP and WPA3-SAE (AXM & AXML also verified 6 GHz HE20 WPA3 AP; 6 GHz HE80 AP starts, client not connected — unverified); monitor mode and packet injection were verified on 7 models (6 at 30/30 = 100% on both bands, ACM at 73% / 90%, for authorized testing / owned networks only), while MediaTek MT7921AUN models (AWUS036AXM / AXML) remain unverified on GX10 / kernel 6.17 for monitor mode and packet injection. The minimum kernel version at which each driver entered mainline differs by card (ACM/ACHM 4.19, AXM/AXML 5.18, EACS 6.2, ACH/ACS 6.14, AX/AXER 6.17); only older kernels below that version need community DKMS drivers. Note: All USB ports on the GX10 are USB Type-C (3 data ports + 1 PD input port), and the ALFA network cards (except for AXML) require a USB-C to USB-A adapter.

## 2. Analysis of Target Hardware Specification Architecture

### 2.1 ASUS Ascent GX10 Hardware Specifications

| Item | Specification |
|---|---|
| Product Name | ASUS Ascent GX10 |
| Core Chip | NVIDIA GB10 Grace Blackwell Superchip (DGX Spark Platform) |
| CPU | 20-core Arm (10× Cortex-X925 + 10× Cortex-A725), ARMv9.2-A |
| GPU | NVIDIA Blackwell Architecture, 6144 CUDA Cores, 5th Generation Tensor Core, 4th Generation RT Core |
| AI Performance | Up to 1 PetaFLOP (FP4, Sparse) / 1000 TOPS |
| System Memory | 128GB LPDDR5x Unified Memory (256-bit, 273 GB/s) |
| Storage | Up to 4TB NVMe M.2 SSD (Self-encrypting) |
| USB | 3× USB 3.2 Gen 2×2 Type-C (20Gbps, DP Alt Mode / DisplayPort 2.1) + 1× USB 3.2 Gen 2×2 Type-C (PD Input, 180W EPR PD3.1) |
| Display Output | 1× HDMI 2.1 (Can be paired with USB-C DP Alt Mode for multi-display output) |
| Wired Network | 1× 10GbE RJ45 + NVIDIA ConnectX-7 SmartNIC (2× 200G QSFP112) |
| Wireless Network | Wi-Fi 7 (MediaTek AW-EM637, 2×2 MIMO) + Bluetooth 5.4 |
| Operating System | NVIDIA DGX OS (Based on Ubuntu Linux, kernel 6.x) |
| Architecture | aarch64 (ARM64) |
| Dimensions | 150 × 150 × 51 mm (5.91 × 5.91 × 2.01 inch) |
| Weight | 1.48 kg |
| Cooling | ASUS Proprietary Cooling System (Silent Fan + Heat Pipe) |
| Other | Kensington Lock Slot |

> ⚠️ Specification Note: The original draft wrote "150 × 150 × 50 mm" and did not include weight. After verification, ASUS official techspec is **150 × 150 × 51 mm / 1.48 kg**, which has been corrected. The HDMI version is 2.1 (the original draft wrote 2.1b and has been corrected). See Section 10 for reference sources.

### 2.2 Software Environment: NVIDIA DGX OS

| Item | Content |
|---|---|
| Basic OS | Ubuntu Linux (NVIDIA Customized) |
| Kernel | Linux 6.x |
| Architecture | aarch64 (ARM64) |
| Pre-installed Software | NVIDIA AI Software Stack (CUDA, cuDNN, TensorRT, PyTorch, Jupyter, etc.) |
| Package Management | apt |

### 2.3 Differences with DGX Spark

| Difference Item | ASUS GX10 | NVIDIA DGX Spark |
|---|---|---|
| Cooling Design | ASUS Proprietary Cooling System | NVIDIA Reference Cooling |
| Chassis Design | ASUS Customized Chassis | NVIDIA Reference Chassis |
| Wireless Module | MediaTek AW-EM637 (Wi-Fi 7) | Equivalent Wi-Fi 7 Module |
| Accessories | ASUS OEM Accessories | NVIDIA OEM Accessories |
| Warranty | ASUS Warranty | NVIDIA Warranty |

Impact on ALFA Compatibility: No impact expected (tested on the GX10 only; other GB10 models have not been tested individually). USB controllers, kernel versions, and driver frameworks are all identical to DGX Spark.

### 2.4 USB Type-C Conversion Requirements

The GX10 has 4 USB ports, all of which are Type-C:

- 3 Data Ports (Support DP Alt Mode, can connect to screens)
- 1 PD Input Port (Used for power supply)

ALFA's full series of network cards (except AXML for USB-C) are USB Type-A and require a converter.

## 3. Analysis of the Specifications and Chipsets of ALFA Network Cards Distributed by Yupitek

As of September 2026, the ALFA Network USB wireless network card product line distributed by Yupitek is as follows:

| Model | Wi-Fi Level | Chipset | Interface | Linux In-kernel Driver (minimum kernel version) |
|---|---|---|---|---|
| AWUS036AXML | Wi-Fi 6E (6GHz HE20 WPA3 verified; WPA3+HE on 2.4/5/6G) | MediaTek MT7921AUN | USB-C / USB 3.2 (5000M measured) | ✅ In-kernel (mt7921u, 5.18+) |
| AWUS036AXM | Wi-Fi 6E (6GHz HE20 WPA3 verified; WPA3+HE proven only on 6G HE20) | MediaTek MT7921AUN | USB 3.2 (USB 3 unverified; tested via USB 2.0 OTG cable) | ✅ In-kernel (mt7921u, 5.18+) |
| AWUS036AX | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2 (USB 3 unverified; tested via USB 2.0 OTG cable) | ✅ In-kernel (rtw89_8852bu, 6.17+) |
| AWUS036AXER | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2 (USB 3 unverified; tested via USB 2.0 OTG cable) | ✅ In-kernel (rtw89_8852bu, 6.17+) |
| AWUS036ACH | Wi-Fi 5 (AC1200) | Realtek RTL8812AU | USB-C 3.0 (5000M measured, USB-C direct) | ✅ In-kernel (rtw88_8812au, 6.14+) |
| AWUS036ACHM | Wi-Fi 5 (AC600) | MediaTek MT7610U | USB 2.0 | ✅ In-kernel (mt76x0u, 4.19+) |
| AWUS036ACM | Wi-Fi 5 (AC1200) | MediaTek MT7612U | USB 3.0 (USB 3 unverified; tested via A-to-C adapter) | ✅ In-kernel (mt76x2u, 4.19+) |
| AWUS036ACS | Wi-Fi 5 (AC600) | Realtek RTL8811AU | USB 2.0 | ✅ In-kernel (rtw88_8821au, 6.14+) |
| AWUS036EACS | Wi-Fi 5 (AC600) + Bluetooth | Realtek RTL8821CU | USB 2.0 | ✅ In-kernel (rtw88_8821cu, 6.2+) |

Note: The kernel 6.17 tested on the GX10 already includes drivers for all 9 cards; the minimum kernel version differs by card (see the parentheses in the table above). Only older systems running a kernel below a card's minimum version need community-maintained DKMS drivers.

## 4. Applicable Models and Chipsets

### 4.1 Recommended Grade Classification

| Recommended Grade | Model (Chipset) | Description |
|---|---|---|
| ✅ 30/30 Dual-Band Injection (Authorized Testing) | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | In-kernel driver, nothing to install; all six reached 30/30 (100%) injection on both 2.4 & 5 GHz in round 2 (for authorized testing / owned networks only); end-to-end WPA handshake `.22000` proven `(round 1)` |
| ✅ Recommended | AWUS036ACM (MT7612U) | In-kernel driver, nothing to install; monitor, round-2 injection (2.4 GHz 73%, 5 GHz 90%), 5 GHz 80 MHz AP and 2.4/5 GHz WPA3 work (2.4G WPA2 client did not connect) |
| ✅ Recommended (Wi-Fi 6) | AWUS036AX / AXER (RTL8832BU) | In-kernel driver, nothing to install; round-2 injection 30/30 (100%) on both 2.4 & 5 GHz, 5G 80 MHz & WPA3 AP (AX incl. WPA3+HE; AXER 5G HE client unverified) |
| ⚠️ Wi-Fi 6E AP / Connectivity | AWUS036AXML / AXM (MT7921AUN) | In-kernel driver; 2.4/5/6 GHz HE20 WPA3 AP verified (6G HE80: AP starts, client not connected — unverified; AXML WPA3+HE on 2.4/5/6G, AXM proven only on 6G HE20); monitor & injection **unverified on GX10 / kernel 6.17** |

### 4.2 Usage Scenario Recommendations

| Usage Scenario | Recommended Model | Description |
|---|---|---|
| General Wireless Internet (simplest) | Any of the 9 models (e.g. AWUS036ACM / ACHM) | All use in-kernel drivers and work as soon as they are plugged in |
| Wireless Penetration Testing / Monitoring / Injection | AWUS036ACH / EACS / ACS / ACHM / AX / AXER | Round-2 injection 30/30 (100%) on 2.4 & 5 GHz, end-to-end `.22000` `(round 1)` (for authorized testing / owned networks only); AXM / AXML monitor & injection unverified on GX10 / kernel 6.17 |
| Wi-Fi 6 + AP Hotspot | AWUS036AX / AXER | 2x2, 80MHz AP verified working |
| 6GHz Band | AWUS036AXML / AWUS036AXM | Both verified 6 GHz HE20 WPA3 AP (6G HE80: AP starts, client not connected — unverified); AXML WPA3+HE on 2.4/5/6G, AXM proven only on 6G HE20 |
| No External WiFi Required | — | GX10 is built-in with Wi-Fi 7, general internet access does not require external WiFi |

## 5. Environmental Requirements

### 5.1 Hardware Requirements

| Item | Requirement |
|---|---|
| USB Adapter | USB-C to USB-A adapter or cable (except AXML), recommended to support USB 3.2 Gen 2×2 |
| Power Supply | ASUS GX10 OEM USB-C power supply (180W EPR PD3.1) |

### 5.2 Software Requirements

| Item | Requirement |
|---|---|
| DGX OS Version | Any active version (kernel 6.x) |
| Kernel Version | Kernel 6.17 (tested on 6.17.0-1014-nvidia) includes drivers for all 9 cards, so no compilation tools are needed; the minimum version differs by card (ACM/ACHM 4.19, AXM/AXML 5.18, EACS 6.2, ACH/ACS 6.14, AX/AXER 6.17), and only kernels below that version need community DKMS drivers |
| Wireless Management Tools | iw, network-manager (pre-installed in DGX OS) |

## 6. Compatibility Determination

### ALFA Models Distributed by Yupitek × ASUS Ascent GX10 (GB10) Compatibility Matrix

| Model | Chipset | Driver (in-kernel) | USB Detection | STA Internet | AP Mode | Monitor | Packet Injection | Installation Difficulty | Overall Rating |
|---|---|---|---|---|---|---|---|---|---|
| AWUS036EACS | RTL8821CU | rtw88_8821cu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ⭐ Best |
| AWUS036ACH | RTL8812AU | rtw88_8812au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ⭐ Best |
| AWUS036ACS | RTL8811AU | rtw88_8821au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ⭐ Best |
| AWUS036ACHM | MT7610U | mt76x0u | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ⭐ Best |
| AWUS036AX | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3+HE | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ✅ Good |
| AWUS036AXER | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 30/30 (100%) on both bands | No installation required | ✅ Good |
| AWUS036ACM | MT7612U | mt76x2u | ✅ | ✅ | ✅ 5G 80 MHz (2.4G WPA3 only) | ✅ | ✅ 2.4G 73% / 5G 90% | No installation required | ✅ Good |
| AWUS036AXML | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 2.4/5/6G HE20 WPA3+HE | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | No installation required | ⚠️ Wi-Fi 6E AP / Connectivity |
| AWUS036AXM | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 6G HE20 WPA3+HE | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | No installation required | ⚠️ Wi-Fi 6E AP / Connectivity |

Determination Criteria: Hands-on tests on an ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia) in round 2 (2026-11-23–2026-12-02; end-to-end `.22000` handshake retained from round 1), using our own Wi-Fi network and our own phone as test targets. The model covered in this article is the test machine itself. Full data: [ALFA 9-Card ARM64 Test Matrix](/en/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/).

## 7. Detailed Step by Step Setup Steps

The installation steps for the ASUS GX10 are identical to those for NVIDIA DGX Spark. The following is a simplified version; for the complete steps, please refer to Section 7 of [Does ALFA Wireless Network Card Support NVIDIA DGX Spark](/en/blog/alfa-nvidia-dgx-spark-compatibility/).

### 7.1 MediaTek Chip Models (AWUS036ACM / ACHM / AXM / AXML)

- Use a USB-C to USB-A adapter (AXML can be directly inserted) to insert the ALFA network card into the USB-C port of the GX10
- Confirm detection: `lsusb`
- Confirm interface: `ip link show` (an interface whose name starts with wlx should appear automatically)
- Connect to WiFi: `nmcli dev wifi connect "SSID" password "password"`

### 7.2 Realtek Chip Models (AWUS036ACH / ACS / EACS / AX / AXER)

Kernel 6.17 (the version tested on the GX10) already includes drivers for all Realtek models, so the steps are the same as for the MediaTek models and no compilation is needed (minimum versions: EACS 6.2, ACH/ACS 6.14, AX/AXER 6.17):

```bash
# 1. Check the kernel version (6.17 or later has drivers for all Realtek models built in; the GX10 test ran 6.17.0-1014-nvidia)
uname -r

# 2. After inserting the network card, confirm the driver loaded automatically
lsusb
lsmod | grep -E "rtw88|rtw89"
ip link show

# 3. Connect to WiFi
nmcli dev wifi connect "SSID" password "password"
```

Modules loaded automatically for each model: ACH → `rtw88_8812au`, ACS → `rtw88_8821au`, EACS → `rtw88_8821cu`, AX / AXER → `rtw89_8852bu`. Only if `uname -r` reports a version below that card's minimum version (older systems) do you need a community-maintained DKMS driver (for example morrownr/8812au-20210820 for RTL8812AU).

### 7.3 Monitor Mode (Penetration Testing)

⚠️ Only perform monitoring and injection tests on networks you own or are authorized to test.

```bash
sudo apt install -y aircrack-ng
IF=wlx00c0caXXXXXX   # replace with the interface name shown by ip link
sudo ip link set $IF down
sudo iw dev $IF set type monitor
sudo ip link set $IF up
sudo aireplay-ng --test $IF
```

- Do not run `airmon-ng check kill`: it stops NetworkManager and cuts the host off the network.
- On ASUS GX10 / kernel 6.17, monitor mode, packet injection, and handshake capture for AWUS036AXM / AXML remain unverified.
- hcxdumptool passive scan (round 2): works right after re-plugging on ACM, ACHM, ACH, AX, AXER (`README.md`) and ACS (`matrix.yaml` r2); re-plugging restores capture after several monitor/AP rounds. EACS, AXM, and AXML are unverified in round 2; for `.22000` capture `(round 1)`, use `airodump-ng` + `aireplay-ng`.

## 8. Common Errors and Troubleshooting

| Symptom | Possible Cause | Resolution |
|---|---|---|
| lsusb does not see ALFA network card | Poor USB-C adapter / Only charging specification | Replace with a USB 3.2 Gen 2×2 adapter that supports data transfer; try a different USB-C port |
| MediaTek chip has no wlan interface | Module not automatically loaded / Firmware missing | `sudo modprobe mt76x2u`; `sudo apt install linux-firmware`; check `dmesg | grep mt76` |
| Realtek card shows no wlan interface after plugging in | Kernel below that card's minimum version (EACS 6.2, ACH/ACS 6.14, AX/AXER 6.17), so the matching driver is not built in | Check the version with `uname -r`; upgrade the kernel, or install a community DKMS driver on the older kernel |
| No networks visible after repeatedly switching between monitor and AP | RX stall | Unplug and replug the card so USB re-enumerates it |
| EACS / AXML shows no wlx interface after replugging | Bluetooth + Wi-Fi composite device probe hangs | Replug into a different USB port |
| WiFi speed is slow | Adapter only supports USB 2.0 | Replace with a USB 3.2 Gen 2×2 adapter |
| Built-in Wi-Fi 7 and external interference | Routing conflict | Use `sudo nmcli radio wifi off` to disable built-in WiFi before using the external one |
| 6GHz cannot be used | Regulatory Domain restriction | `sudo iw reg set US`; confirm the latest regulations |

## 9. Known Limitations

- USB Type-C Conversion Requirement: All ALFA network cards, except for AXML, require a USB-C to USB-A converter.
- MT7921AUN Models (AWUS036AXM / AXML): Monitor mode, packet injection, and handshake capture remain unverified on GX10 / kernel 6.17. Both verified 2.4 / 5 / 6 GHz HE20 WPA3 AP (6G HE80: AP starts, client not connected — unverified; AXML WPA3+HE on 2.4/5/6G, AXM proven only on 6G HE20).
- Test Scope: Tested only on the ASUS GX10 (kernel 6.17.0-1014-nvidia); other GB10 models have not been tested individually.
- hcxdumptool Passive Scan (Round 2): Works right after re-plugging on ACM, ACHM, ACH, AX, AXER (`README.md`) and ACS (`matrix.yaml` r2); EACS, AXM, and AXML are unverified in round 2. Re-plug if capture stalls after multiple monitor/AP rounds.
- Built-in Wi-Fi 7 May Conflict with External Devices: GX10 is built-in with Wi-Fi 7 (MediaTek AW-EM637).
- AP Mode Requires Manual Configuration: DGX OS is set as a development environment by default.
- 6GHz Regulatory Limitations: Wi-Fi 6E availability depends on the regulatory region.
- Older Kernels: On systems with a kernel below a card's minimum version (EACS 6.2, ACH/ACS 6.14, AX/AXER 6.17), the Realtek models need community DKMS drivers, which must be recompiled after every kernel update.
- ASUS Hardware Differences Do Not Affect Compatibility: Differences in cooling and mechanical design do not affect USB WiFi driver compatibility.

Countercondition: The above judgments are based on the DGX OS (Ubuntu-based, kernel 6.x). If ASUS releases non-DGX OS firmware (such as its own Android or customized system versions) in the future, the judgments need to be revalidated.

## 10. Reference URLs

| Source | Description | URL | Verification Status | Verification Date |
|---|---|---|---|---|
| ASUS Ascent GX10 Official Techspec | GX10 Hardware Specifications (**150×150×51mm / 1.48kg** / USB Configuration / HDMI 2.1) | https://www.asus.com/ph/networking-iot-servers/desktop-ai-supercomputer/ultra-small-ai-supercomputers/asus-ascent-gx10/techspec/ | ✅ Verified | 2026-09-03 |
| ASUS Ascent GX10 Official Store (UK) | GX10 Product Page (150 × 150 × 51mm) | https://uk.store.asus.com/asus-ascent-gx105004-33389.html | ✅ Verified | 2026-09-03 |
| NVIDIA DGX Spark Official Page | GB10 Platform Information | https://www.nvidia.com/en-us/products/workstations/dgx-spark/ | ✅ Verified | 2026-09-03 |
| morrownr/8812au GitHub | RTL8812AU Linux Driver | https://github.com/morrownr/8812au-20210820 | ✅ Verified | 2026-09-03 |
| ALFA Soft AP WiFi Hotspot Linux Guide (Yopitek) | ALFA Linux AP Mode Guide | /en/blog/alfa-soft-ap-wifi-hotspot-linux-guide/ | ✅ Verified | 2026-09-03 |
| ALFA Network Product Overview (Yopitek) | Specifications of ALFA Products Distributed by Yupitek | /en/products/alfa/ | ✅ Verified | 2026-09-03 |
| ALFA 9-Card ARM64 Test Matrix (Yopitek) | Hands-on tests on ASUS GX10 + Ubuntu 24.04 ARM64 | https://yupitek.com/en/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/ | ✅ Tested (Round 2) | 2026-12-02 |

Related Articles: [Is ALFA Wireless Card Compatible with NVIDIA DGX Spark](/en/blog/alfa-nvidia-dgx-spark-compatibility/) | [Is ALFA Wireless Card Compatible with ALTOS BrainSphere GB10 F1](/en/blog/alfa-altos-brainsphere-gb10-compatibility/) | [Is ALFA Wireless Card Compatible with GIGABYTE AI TOP ATOM](/en/blog/alfa-gigabyte-ai-top-atom-compatibility/) | [Is ALFA Wireless Card Compatible with MSI EdgeXpert](/en/blog/alfa-msi-edgexpert-compatibility/)

Disclaimer: The compatibility determination in this article is based on hands-on tests performed in round 2 (2026-11-23–2026-12-02) on an ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia). The kernel 6.17 tested on the GX10 already includes drivers for all 9 ALFA network cards (the minimum version differs by card); community DKMS drivers are needed only when the kernel is below a card's minimum version. The GX10 is built-in with Wi-Fi 7, and ALFA is mainly used for penetration testing or special chipset requirements. Monitoring and injection must only be performed on networks you own or are authorized to test.
