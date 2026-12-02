---
title: "AWUS036AXM Single-Adapter Hands-On: MediaTek MT7921AUN (Wi-Fi 6 2x2) Monitor / AP / WPA3 Capabilities and Injection Limitations on ASUS GX10 + Ubuntu 24.04 (ARM64)"
slug: awus036axm-asus-gx10-ubuntu-test-report
date: 2026-11-18
lastmod: 2026-12-02
showBreadcrumbs: true
showTableOfContents: true
featureimage: "/images/blog/awus036axm-asus-gx10-ubuntu-test-report.webp"
bannerimage: "/images/blog/banner/awus036axm-asus-gx10-ubuntu-test-report.webp"
author: "benny-lai"
tags:
  - alfa-network
  - awus036axm
  - mt7921
  - mt7921u
  - wifi-6
  - asus-gx10
  - ubuntu-24-04
  - arm64
  - ap-mode
  - wpa3-sae
  - monitor-mode
description: "AWUS036AXM (mt7921u) tested on ASUS GX10 / Ubuntu 24.04 ARM64: monitor, AP, and WPA3 work, but packet injection fails — not suited to penetration testing; positioned for pure AP and connectivity."
faq:
  - question: "Can AWUS036AXM do packet injection?"
    answer: "Unverified on GX10 / kernel 6.17. In our round-2 testing (2026-11-23–2026-12-02) on ASUS GX10 (Ubuntu 24.04 ARM64 / kernel 6.17), monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks requiring verified injection, choose AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM."
  - question: "Is AWUS036AXM suitable for penetration testing or Kali?"
    answer: "Monitor mode, packet injection, and handshake capture for AWUS036AXM remain unverified on GX10 / kernel 6.17, and we did not test Kali Linux directly. It is verified for 2.4 / 5 / 6 GHz HE20 AP and WPA3 hotspots; for authorized testing / owned networks needing verified injection, choose AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM."
  - question: "Does AWUS036AXM need a separate driver on Ubuntu 24.04?"
    answer: "No. The mt7921u driver is in-kernel on kernel 6.17 and the adapter is recognized on plug-in (USB ID 0e8d:7961), with no DKMS and no compilation. The driver does not provide IBSS (Ad-hoc) or mesh modes; this is a limitation, not a config issue."
  - question: "Can AWUS036AXM run as an AP hotspot? Does it support WPA3?"
    answer: "Yes. In round-2 testing (2026-11-23–2026-12-02; USB 3 unverified, tested via USB 2.0 OTG cable), AWUS036AXM verified 2.4 GHz HT20, 5 GHz 80 MHz, and 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified; WPA3 + HE proven only on 6 GHz HE20). Concurrent STA + AP (VIF) passed in round 1."
  - question: "How good is AWUS036AXM's monitor mode?"
    answer: "It enters monitor and receives beacons on both 2.4 GHz and 5 GHz, but reception is weak and client/data frame counts are low, so lock to a single channel rather than hopping. For wide-area or long-range monitoring, AWUS036AXER and ACH were clearly stronger in our testing."
draft: false
---

{{< tldr >}}On ASUS GX10 / Ubuntu 24.04 ARM64 (round 2: 2026-11-23–2026-12-02; USB 3 unverified, tested via USB 2.0 OTG cable), AWUS036AXM verified 2.4 GHz HT20, 5 GHz 80 MHz, and 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified; WPA3 + HE proven only on 6 GHz HE20), while monitor mode, packet injection, and handshake capture remain unverified on GX10 / kernel 6.17.{{< /tldr >}}

Yopitek is ALFA Network's Taiwan distributor. This is a per-adapter hands-on of the AWUS036AXM with a simple goal: to measure clearly what this Wi-Fi 6 adapter can and can't do on **ASUS GX10 (ARM64) + Ubuntu 24.04**, so buyers don't have to guess from the spec sheet.

Let's be clear on positioning up front: all of the tests below were done on Yopitek's own equipment and own office Wi-Fi, against our own test phones. This is a distributor's hardware validation of product compatibility and capability boundaries, not an attack tutorial against third-party networks. The article provides no steps for operating against external networks; all monitor- and injection-related measurements are done in our own closed environment, against our own devices.

The one thing to know about this adapter first: **its monitor mode, packet injection, and handshake capture remain unverified on GX10 / kernel 6.17**. If your use case is authorized testing / owned networks needing verified injection, see Sections Four and Five; if what you want is stable Wi-Fi 6E AP (2.4 / 5 / 6 GHz HE20 WPA3) and general connectivity, the AWUS036AXM is a capable adapter.

## 1. The Adapter and the Test Platform

AWUS036AXM uses the MediaTek **MT7921AUN** chip via the kernel's built-in **mt7921u** driver (**Wi-Fi 6E, 2x2**; USB 3 unverified, tested via USB 2.0 OTG cable). In round-2 testing, both AXM and AXML verified 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified). Key distinction on WPA3 + HE: **AXM** proved WPA3 + HE only on 6 GHz HE20, whereas **AXML** (USB-C 5000M measured) measured WPA3 + HE on 2.4G HE20, 5G HE80, and 6G HE20.

- **Compute platform**: ASUS GX10 (ARM64 / aarch64)
- **OS**: Ubuntu 24.04 LTS
- **Kernel version**: kernel 6.17.0-1014-nvidia
- **Test device**: Apple iPhone 7 Plus (WPA3-SAE and VIF re-tested with an iPhone 15 Pro)
- **Test environment**: own office Wi-Fi, SSID `YUPITEK`, 2.4GHz ch5 / 5GHz ch36
- **Test period**: round-2 measurements from 2026-11-23 to 2026-12-02 (items marked `(round 1)`, such as VIF, are retained from round 1)

## 2. Hardware and Driver (Works Out of the Box)

The mt7921u driver is already built into kernel 6.17, so the AWUS036AXM is recognized the moment it's plugged into the GX10 — no DKMS, no compiling any third-party driver yourself. This is where this generation of MediaTek adapters is least hassle on ARM64.

| Item | Detail |
|---|---|
| Model | AWUS036AXM |
| Chip | MediaTek MT7921AU |
| USB ID | `0e8d:7961` |
| Driver (in-kernel) | `mt7921u` |
| Generation / streams | Wi-Fi 6 (802.11ax) / 2x2 |
| Interface modes | managed / AP / AP-VLAN / monitor / P2P-client / P2P-GO / P2P-device |
| Unsupported modes | IBSS (Ad-hoc), Mesh (802.11s) |

Confirm the adapter is recognized:

```bash
lsusb | grep 0e8d:7961
```

Expected output is `ID 0e8d:7961 MediaTek Inc. Wireless_Device`. Also note that the interface modes listed by `iw phy info` include no IBSS and no mesh point; this is an inherent limitation of mt7921u, not a config issue — for mesh / IBSS scenarios, use the `mt76`-based AWUS036ACM / ACHM instead.

## 3. Measured Capabilities: AP / WPA3 (incl. 6 GHz HE20) and Unverified Monitor / Injection

Here's a core capability matrix first (round 2: 2026-11-23–2026-12-02), followed by item-by-item detail.

| Capability | 2.4 GHz | 5 GHz | 6 GHz / Measurement note |
|---|---|---|---|
| Monitor | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | Unverified on GX10 / kernel 6.17 |
| **Injection** | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | Unverified on GX10 / kernel 6.17 |
| AP | ✅ HT20 | ✅ 80 MHz | ✅ 6G HE20 (6G HE80: AP starts, client not connected — unverified) |
| WPA3-SAE | ✅ | ✅ | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE proven only on 6 GHz HE20) |
| VIF (STA + AP) (round 1) | ✅ | ✅ | One adapter, dual use, STA-side ping 17 ms (round 1) |

### Monitor ✅ Works, but Reception Is Weak

Both 2.4GHz and 5GHz can switch into monitor mode, and both receive beacons. But to be honest: the AWUS036AXM's reception is noticeably weaker than the same-platform AWUS036ACM / ACHM, with low measured frame counts and not many client or data packets captured. In practice, we recommend **locking to a single channel** for capture rather than hopping, which yields steadier results.

There's also a point that's easy to misread: in monitor mode `txpower` reports 3 dBm, which is a reporting artifact (actual hardware TX is about 20 dBm, verified via `txpower_sku`) and does not mean transmission is really pinned that low. The AWUS036AXM was never designed for wide-area capture; to scan wide and receive far, look to the AWUS036AXER with stronger antenna tuning and more aggressive hopping, or the dual-antenna high-gain AWUS036ACH — both have clearly stronger monitor reception on the same platform.

### AP ✅ This Is Where the AXM Shines

On 2.4GHz the AP can run 802.11n (HT20) simultaneously, with the iPhone 7 Plus connecting and negotiating MCS 7, authorized. On 5GHz it goes up to **VHT 80 MHz**, with the iPhone connecting as VHT-NSS2, authorized. On both 2.4G and 5G, the AWUS036AXM is stable as a hotspot — this is its most worthwhile capability on this platform.

### WPA3-SAE ✅

With WPA3-SAE enabled on the AP side, the iPhone 7 Plus connected successfully, with MFP (Management Frame Protection) showing `yes`. Practical reminder: setting `sae_pwe=0` provides compatibility with older devices like the iPhone 7 Plus; with `sae_pwe=2`, older iPhones may fail to connect.

### VIF (STA + AP, One Adapter, Dual Use) ✅

The AWUS036AXM can act as a STA connected to an existing Wi-Fi while also running an AP virtual interface (VIF). In testing, when an iPhone 15 Pro connected to the AP VIF, the STA side's ping to `YUPITEK` was about 17 ms, with connectivity normal. For the "one adapter online while sharing a hotspot" need, it's usable.

### Monitor, Injection, and Handshake ⚠️ Unverified on GX10 / kernel 6.17

In round-2 testing (2026-11-23–2026-12-02) on ASUS GX10 (Ubuntu 24.04 ARM64 / kernel 6.17), monitor mode, packet injection, `hcxdumptool`, and WPA handshake capture for AWUS036AXM (and AWUS036AXML, both MT7921AUN) remain **unverified on GX10 / kernel 6.17**. For authorized testing / owned networks requiring verified monitor mode or packet injection, choose one of the 7 verified models (AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM).

As for advanced features, here's the summary:

| Advanced feature | Status | Notes |
|---|---|---|
| WPA handshake capture | ⚠️ | Unverified on GX10 / kernel 6.17; for authorized testing / owned networks use ACM / ACHM / ACH / ACS / EACS / AX / AXER |
| VIF (STA + AP) | ✅ | One adapter, dual use, usable |
| Active monitor | 🟡 | `set monitor active` is accepted, ACK not verified |
| Ad-hoc (IBSS) | N/A | mt7921u does not support it |
| Mesh (802.11s) | N/A | mt7921u does not support it |
| Wi-Fi Direct (P2P) | ⬜ | Driver advertises support, not tested for lack of a second device |

### Operational Safety and Practical Reminders

A few practical points for operating this adapter on the GX10, stated up front so you hit fewer pitfalls:

- **Don't cut your own network**: never run `airmon-ng check kill`; it shuts down NetworkManager and cuts the entire GX10 offline. Operate only on the external `wlx*` interface, and don't touch the GX10's built-in uplink.
- **AP password must be 8+ characters**: otherwise hostapd returns `invalid WPA passphrase length` and won't come up.
- **When the phone can't see the SSID**: unplug and re-plug the adapter once to reset it, or move the phone closer (the 3 dBm reported in monitor mode is an artifact, not real power, and not the cause).
- **Clearing RX stall**: if after repeatedly switching monitor / AP it suddenly scans nothing, it's usually an RX stall; unplug and re-plug the adapter once to recover (the interface name is MAC-based and won't change).

## 4. Suitable and Unsuitable Uses

Boiling the measurements above down to one sentence: the AWUS036AXM is an excellent "connectivity / AP" adapter, but not an "injection / offense-defense" adapter.

**Suitable uses**

- Stable everyday connectivity (Wi-Fi 6, 2x2)
- Running 2.4 GHz / 5 GHz (80 MHz) / 6 GHz HE20 WPA3 AP hotspots (6 GHz HE80 AP starts, client not connected — unverified)
- WPA3-SAE compatibility validation and deployment testing
- STA + AP, one adapter, dual use (VIF)
- Lightweight monitor needs for passive beacon capture

**Unsuitable uses (avoid)**

- injection / deauth
- WPA handshake capture, active offense-defense exercises
- Experiments requiring IBSS (Ad-hoc) or Mesh
- Long-range, high-sensitivity, wide-area monitor capture

**Important note before picking**: for authorized testing / owned networks needing **monitor mode, packet injection, or handshake capture**, note that **AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on GX10 / kernel 6.17**. Reserve AXM / AXML for Wi-Fi 6E AP (2.4 / 5 / 6 GHz HE20 WPA3) and general connectivity scenarios, and pick one of the 7 verified adapters for injection.

## 5. Selection Advice (Pure AP / Connectivity)

| Your need | Recommended choice | Reason |
|---|---|---|
| Pure AP / stable connectivity (no injection) | **AWUS036AXM** / AWUS036AXML | MediaTek is stable for connectivity, with good AP and WPA3 performance |
| Penetration testing (injection + handshake) | AWUS036EACS / AWUS036ACH / AWUS036ACS | Injection works on both bands, end-to-end handshake runs through |
| Strongest reception / long-range monitor | AWUS036AXER / AWUS036ACH | AXER hops aggressively, ACH is dual-antenna high-gain |
| Wi-Fi 6 + AP and needs injection | AWUS036AX / AWUS036AXER | 2x2 VHT80, stable AP and working injection |
| mesh / IBSS experiments | AWUS036ACM / AWUS036ACHM | The `mt76` driver can build them on a single machine |

In plain terms: for stable connectivity and running an AP, the AWUS036AXM is very capable; the moment injection or handshake is involved, switch to Realtek's EACS / ACH / ACS. For the full comparison of this batch on ARM64, plus the complete 9-adapter Monitor / Injection / AP / WPA3 matrix, see the overview hub:

- [The most complete 2026 hands-on: full matrix of 9 ALFA wireless adapters on ASUS GX10 (ARM64 / Ubuntu 24.04)](/en/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)

To reiterate the positioning: all monitor/injection-related measurements in this article were done entirely in Yopitek's own closed environment, against our own test devices, to validate product capabilities and compatibility boundaries; we neither provide nor recommend performing the above operations against any third-party network.

## FAQ

**Q1. Can AWUS036AXM do packet injection?**
Unverified on GX10 / kernel 6.17. In round-2 testing (2026-11-23–2026-12-02), monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks requiring verified injection, choose AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM.

**Q2. Is AWUS036AXM suitable for penetration testing or Kali?**
Monitor mode, packet injection, and handshake capture for AWUS036AXM remain unverified on GX10 / kernel 6.17, and we did not test Kali Linux directly. It is verified for 2.4 / 5 / 6 GHz HE20 AP and WPA3 hotspots; for authorized testing / owned networks needing verified injection, choose AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM.

**Q3. Does AWUS036AXM need a separate driver on Ubuntu 24.04?**
No. The mt7921u driver is in-kernel on kernel 6.17 and the adapter is recognized on plug-in (USB ID `0e8d:7961`), with no DKMS and no compilation. The driver does not provide IBSS (Ad-hoc) or mesh modes; this is a limitation, not a config issue.

**Q4. Can AWUS036AXM run as an AP hotspot? Does it support WPA3?**
Yes. In round-2 testing (2026-11-23–2026-12-02; USB 3 unverified, tested via USB 2.0 OTG cable), AWUS036AXM verified 2.4 GHz HT20, 5 GHz 80 MHz, and 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified; WPA3 + HE proven only on 6 GHz HE20). Concurrent STA + AP (VIF) passed `(round 1)`.

**Q5. How good is AWUS036AXM's monitor mode?**
It enters monitor and receives beacons on both 2.4 GHz and 5 GHz, but reception is weak and client/data frame counts are low, so lock to a single channel rather than hopping. For wide-area or long-range monitoring, AWUS036AXER and ACH were clearly stronger in our testing.

## 6. Further Reading

The following related articles are coming online (links under construction):

- "Driver-free: Enabling Monitor and AP Modes on Ubuntu (ARM64)" → [`/en/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/en/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- "WPA3-SAE Capability and Handshake Practice (Validated in an Owned Environment)" → [`/en/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/en/blog/alfa-wpa3-sae-handshake-capability-arm64/)
- "AWUS036AXML Single-Adapter Hands-On (Same MT7921 Chip + BT)" → (under construction)

---

*Tested by: Yopitek (ALFA distributor) | Platform: ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17 | Test device: Apple iPhone 7 Plus (WPA3 / VIF separately tested with iPhone 15 Pro)*
