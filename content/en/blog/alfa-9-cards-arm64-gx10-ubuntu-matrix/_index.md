---
title: "The Most Complete 2026 Test: Monitor / Injection / AP Matrix of 9 ALFA Wi-Fi Adapters on the ASUS GX10 (ARM64 / Ubuntu 24.04)"
slug: alfa-9-cards-arm64-gx10-ubuntu-matrix
date: 2026-11-18
lastmod: 2026-12-02
showBreadcrumbs: true
showTableOfContents: true
featureimage: "/images/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix.webp"
bannerimage: "/images/blog/banner/alfa-9-cards-arm64-gx10-ubuntu-matrix.webp"
author: "benny-lai"
tags:
  - alfa-network
  - wifi-adapter
  - asus-gx10
  - ubuntu-24-04
  - arm64
  - monitor-mode
  - packet-injection
  - wpa3-sae
  - wifi-6
  - kali-linux
description: "A hands-on test of 9 ALFA Wi-Fi USB adapters on Ubuntu 24.04 ARM64 (GX10), covering Monitor, Injection, AP and WPA3-SAE behavior, plus Kali tool compatibility and selection advice. AWUS036ACH / EACS reach 100% injection."
faq:
  - question: "Can the AWUS036AXM do injection on Ubuntu?"
    answer: "Unverified on GX10 / kernel 6.17. In our round-2 testing on ASUS GX10 (Ubuntu 24.04 ARM64 / kernel 6.17), monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks requiring verified packet injection, use AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM."
  - question: "Which ALFA adapter has the highest injection success rate on Ubuntu?"
    answer: "In round-2 testing on GX10 / kernel 6.17 (for authorized testing / owned networks only), six adapters — AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, and AWUS036AXER — all reached 30/30 (100%) packet injection on both 2.4 GHz and 5 GHz, while AWUS036ACM measured 73% (2.4 GHz) and 90% (5 GHz)."
  - question: "Do the 9 ALFA adapters need extra driver installation on Ubuntu 24.04?"
    answer: "No. On kernel 6.17 all 9 run on the kernel's in-tree (in-kernel) drivers (the rtw88 / rtw89 / mt76 families) and are recognized on plug-in; no DKMS module needs to be compiled."
  - question: "Can ALFA adapters run a WPA3-SAE hotspot on Ubuntu?"
    answer: "Yes. In round-2 testing, all 9 cards ran a WPA3-SAE AP on 2.4 GHz and 5 GHz (with 5 GHz 80 MHz measured across all 9), and both AWUS036AXM and AWUS036AXML also verified 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified; AXM WPA3 + HE proven only on 6 GHz HE20, whereas AXML WPA3 + HE was measured on 2.4G HE20, 5G HE80, and 6G HE20). Note that AWUS036ACHM needs sae_pwe=0 for older iPhone 7 Plus clients (round 1)."
  - question: "Can Kali Linux users rely on these Ubuntu test results?"
    answer: "Kali Linux is based on the Debian/Ubuntu lineage and uses the same rtw88 / rtw89 / mt76 in-tree drivers, so the driver compatibility and capability matrix here can in principle serve as a reference for Kali users. That said, our test platform was Ubuntu 24.04 and has not been formally re-tested on Kali, so please treat a future re-test as the authoritative result."
draft: false
---

## Summary (TL;DR)

Yopitek (ALFA Network's Taiwan distributor) tested 9 ALFA USB Wi-Fi adapters on the ASUS GX10 (ARM64 / Ubuntu 24.04 / kernel 6.17) in round 2 (2026-11-23–2026-12-02): all 9 work as a 2.4 / 5 GHz AP with WPA3-SAE (plus 6 GHz HE20 on AXM & AXML), 7 cards verified monitor mode and packet injection (6 of them at 30/30 = 100% on both 2.4 & 5 GHz, for authorized testing / owned networks only), and MT7921-based AWUS036AXM / AWUS036AXML monitor mode and packet injection remain unverified on GX10 / kernel 6.17.

- **Monitor & Injection verified on 7 of 9 cards** (for authorized testing / owned networks only): ACH, EACS, ACS, ACHM, AX, and AXER all hit **30/30 (100%)** injection on both 2.4 & 5 GHz; ACM measured **73% (2.4 GHz) / 90% (5 GHz)**.
- **MT7921AUN (AXM / AXML)**: monitor mode, packet injection, and handshake capture are **unverified on GX10 / kernel 6.17**.
- **End-to-end handshake (capture → export `.22000`) (round 1) proven on 7 of 9 cards**: ACM, ACHM, ACH, ACS, EACS, AX, AXER.
- **AP and WPA3-SAE pass on all 9 cards**: all 9 verified 2.4 & 5 GHz (5G 80 MHz) WPA3-SAE AP (ACM 2.4G WPA2 client did not connect; AXM & AXML verified 6 GHz HE20 WPA3 AP, while 6 GHz HE80 AP starts, client not connected — unverified).
- **No compilation on ARM64**: all 9 run on the kernel 6.17 in-tree drivers — plug and play, no DKMS.

Yopitek is the Taiwan distributor for ALFA Network. When customers shop for a USB Wi-Fi adapter, the three questions they ask most are almost always the same: "Can this card enter monitor mode in my Linux setup? Can it do injection? Can it run an AP?" Rather than answering from a spec sheet, we put the 9 ALFA adapters distributed by Yopitek on our own bench and tested each one on an **ASUS GX10 (ARM64)** running **Ubuntu 24.04 LTS**. We pulled all four capability lines — Monitor, Injection, AP, WPA3-SAE — into a single comparison, and we honestly flag which cards "can't do what" on this platform.

A word on framing first: every test here was done on Yopitek's own equipment and our own office Wi-Fi, against our own test phones. This is a distributor's hardware validation of product compatibility and capability boundaries, not an attack tutorial aimed at third-party networks. The article provides no procedures for operating against external networks; all injection and handshake work was measured in a self-owned, closed environment against our own devices.

This is a hub-style overview article. The step-by-step configuration and full evidence for each card are split out into dedicated per-card deep dives (see the further reading at the end).

## Test Platform and Method

- **Compute platform**: ASUS GX10 (ARM64 / aarch64)
- **Operating system**: Ubuntu 24.04 LTS
- **Kernel version**: kernel 6.17.0-1014-nvidia
- **Driver strategy**: all 9 cards use the kernel's in-tree (in-kernel) driver, recognized the moment they are plugged in; no third-party DKMS module is installed
- **Test device**: Apple iPhone 7 Plus (WPA3-SAE compatibility re-tested with an iPhone 15 Pro)
- **Test environment**: our own office Wi-Fi, SSID `YUPITEK`, 2.4GHz ch5 / 5GHz ch36, ch157
- **Test window**: round-2 live measurements from 2026-11-23 to 2026-12-02 (items marked `(round 1)`, including end-to-end `.22000` handshake capture, VIF, active monitor, IBSS, Mesh, and Kali tool matrix, are retained from round 1)

Methodologically, we ran the same flow on every card: first confirm the driver loads and the interface is created (`wlx*`), then verify 2.4GHz / 5GHz monitor, injection, AP and WPA3-SAE connectivity in order, and finally validate the end-to-end handshake capture chain against our own test phone. Every result is recorded as an actually measured number or state, never inferred from a spec sheet.

The tables in this article use the following legend:

> ✅ pass | 🟡 partial or single-node only | ⚠️ limited | ❌ unsupported or test failed | N/A driver lacks this mode | ⬜ not tested (second device missing)

## 1. Hardware and Driver Reference

First, the hardware details of the 9 cards and the driver actually bound on kernel 6.17.

| # | Model | Chipset | USB ID | Driver (in-kernel) | Firmware | Generation / streams | Notes |
|---|---|---|---|---|---|---|---|
| 1 | **AWUS036ACM** | MediaTek MT7612U | — | `mt76x2u` (≥4.19) | — | Wi-Fi 5 / 2T2R | USB 3 unverified (tested via A-to-C adapter) |
| 2 | **AWUS036ACHM** | MediaTek MT7610U | — | `mt76x0u` (≥4.19) | — | Wi-Fi 5 / 1T1R (AC600) | USB 2.0, single antenna |
| 3 | **AWUS036ACH** | Realtek RTL8812AU | `0bda:8812` | `rtw88_8812au` (≥6.14) | — | Wi-Fi 5 / 2T2R (AC1200) | USB-C direct 5000M measured, dual-antenna |
| 4 | **AWUS036ACS** | Realtek RTL8811AU | `0bda:0811` | `rtw88_8821au` (≥6.14) | 42.4.0 | Wi-Fi 5 / 1x1 | USB 2.0, lightweight |
| 5 | **AWUS036EACS** | Realtek RTL8821CU | `0bda:c820` | `rtw88_8821cu` (≥6.2) | 24.11.0 | Wi-Fi 5 / 1x1 | USB 2.0, BT + WiFi combo |
| 6 | **AWUS036AX** | Realtek RTL8832BU | — | `rtw89_8852bu` (≥6.17) | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 unverified (tested via USB 2.0 OTG cable) |
| 7 | **AWUS036AXER** | Realtek RTL8832BU | — | `rtw89_8852bu` (≥6.17) | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 unverified (tested via USB 2.0 OTG cable), Nano antenna |
| 8 | **AWUS036AXM** | MediaTek MT7921AUN | — | `mt7921u` (≥5.18) | — | Wi-Fi 6E / 2x2 | USB 3 unverified (tested via USB 2.0 OTG cable) |
| 9 | **AWUS036AXML** | MediaTek MT7921AUN | — | `mt7921u` (≥5.18) | — | Wi-Fi 6E / 2x2 | USB-C 5000M measured, + BT |

A few key points:

**Two driver camps.** The 9 cards split between MediaTek (`mt76x2u` / `mt76x0u` / `mt7921u`) and Realtek (`rtw88_*` / `rtw89_8852bu`) in-tree drivers. The chip generations span Wi-Fi 5 (6 cards) and Wi-Fi 6 (3 cards: AX and AXER on `rtw89_8852bu`; AXM and AXML on `mt7921u`).

**The most practical advantage on ARM64 is "no compilation."** On kernel 6.17 all 9 run on in-tree drivers and are recognized on plug-in, with no need to deal with out-of-tree DKMS modules on aarch64. This matters a lot on ARM64: many third-party Realtek drivers lack prebuilt aarch64 binaries, so you often have to compile from source and match the kernel version — a high-risk process. These cards skip that entirely.

**Same chip, different models.** The AWUS036AX and AWUS036AXER share the same RTL8832BU and the same `rtw89_8852bu` driver; they differ in antenna design (the AXER uses an embedded Nano antenna with no RP-SMA), which shows up in the reception and injection numbers later.

**Two are BT + WiFi combo devices.** The AWUS036EACS (RTL8821CU) and AWUS036AXML (MT7921AUN) both carry Bluetooth, a trait that has a practical side effect when re-plugging the card — explained later in "Platform notes."

## 2. Core Capability Matrix: Monitor / Injection / AP / WPA3

This is the article's main table, and the first one to look at when choosing a card.

| # | Model | Monitor 2.4G | Monitor 5G | **Injection 2.4G** | **Injection 5G** | AP 2.4G | AP 5G | WPA3-SAE |
|---|---|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ | ✅ | ✅ 73% | ✅ 90% | ⚠️ WPA3 only (WPA2 client did not connect) | ✅ 80 MHz | ✅ 2.4 & 5 GHz (5G 80 MHz) |
| 2 | AWUS036ACHM | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20 | ✅ 80 MHz | ✅* 2.4 & 5 GHz (5G 80 MHz) |
| 3 | AWUS036ACH | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20 | ✅ 80 MHz | ✅ 2.4 & 5 GHz (5G 80 MHz) |
| 4 | AWUS036ACS | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz (5G 80 MHz) |
| 5 | AWUS036EACS | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz (5G 80 MHz) |
| 6 | AWUS036AX | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20/HE | ✅ 80 MHz (HE) | ✅ 2.4 & 5 GHz (incl. WPA3 + HE) |
| 7 | AWUS036AXER | ✅ | ✅ | ✅ **30/30 (100%)** | ✅ **30/30 (100%)** | ✅ HT20/HE | ✅ 80 MHz (5G HE client unverified) | ✅ 2.4 & 5 GHz (5G 80 MHz) |
| 8 | AWUS036AXM | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ✅ HT20 | ✅ 80 MHz / 6G HE20 (6G HE80: AP starts, client not connected — unverified) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE proven only on 6 GHz HE20) |
| 9 | AWUS036AXML | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 | ✅ HT20/HE20 | ✅ HE80 / 6G HE20 (6G HE80: AP starts, client not connected — unverified) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE measured on 2.4G HE20, 5G HE80, 6G HE20) |

> \* The AWUS036ACHM's WPA3 needs `sae_pwe=0` for older iPhone 7 Plus clients (round 1); with `sae_pwe=2` the iPhone 7 Plus cannot connect.
>
> Round-2 results (2026-11-23–2026-12-02): all 9 cards passed WPA3-SAE AP on 2.4 GHz and 5 GHz (5G 80 MHz), and AXM / AXML also passed 6 GHz HE20 WPA3 AP. Monitor mode and packet injection are for authorized testing / owned networks only.

Line-by-line reading:

**Monitor: verified on 7 of 9 cards (for authorized testing / owned networks only).** On both 2.4 GHz and 5 GHz, ACM, ACHM, ACH, ACS, EACS, AX, and AXER all verified monitor mode. For MT7921AUN (AXM / AXML), monitor mode remains **unverified on GX10 / kernel 6.17**.

**Injection: 6 cards hit 30/30 (100%) on both bands in round 2.** Realtek `rtw88` (ACH, ACS, EACS), Realtek `rtw89` (AX, AXER), and MediaTek `mt76x0u` (ACHM) all reached **30/30 (100%)** on both 2.4 GHz and 5 GHz. MediaTek `mt76x2u` (ACM) measured **73% (2.4 GHz) and 90% (5 GHz)**.

**Honest boundary on MT7921AUN (AXM / AXML): unverified on GX10 / kernel 6.17.** In round 2, monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML remain **unverified on GX10 / kernel 6.17**. For authorized testing / owned networks requiring verified packet injection or handshake capture, choose one of the 7 verified cards above instead.

**AP and WPA3: all 9 pass on 2.4 & 5 GHz (plus 6 GHz HE20 on AXM & AXML).** Every card verified 5 GHz 80 MHz AP and 2.4 & 5 GHz WPA3-SAE AP (on ACM 2.4 GHz, WPA3 connected while a WPA2 client did not connect; on AXER, 5 GHz HE client remains unverified). On 6 GHz, both AXM and AXML verified 6 GHz HE20 WPA3 AP, while **6 GHz HE80** is **AP starts, client not connected — unverified**. Note the WPA3 + HE distinction: **AXM** proved WPA3 + HE only on 6 GHz HE20, whereas **AXML** measured WPA3 + HE on 2.4G HE20, 5G HE80, and 6G HE20. For AWUS036ACHM, older iPhone 7 Plus clients still need `sae_pwe=0` (round 1).

## 3. Advanced Features and Handshake Capability Summary

Going one layer deeper: end-to-end handshake, virtual interfaces (VIF), active monitor, and mesh / IBSS — **all items in this section were measured in round 1 (`(round 1)`) and were not re-run in round 2**.

| # | Model | WPA handshake capture (round 1) | VIF (round 1) | Active monitor (round 1) | Ad-hoc (IBSS) (round 1) | Mesh (802.11s) (round 1) |
|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ **end-to-end** (.22000) (round 1) | ✅ STA+AP / AP+mon | 🟡 configurable, ACK unverified | 🟡 single-node | 🟡 single-node |
| 2 | AWUS036ACHM | ✅ **end-to-end** (.22000, on 5 GHz ch36) (round 1) | ✅ | 🟡 | 🟡 single-node | 🟡 single-node |
| 3 | AWUS036ACH | ✅ **end-to-end** (.22000) (round 1) | ✅ STA+mon | ❌ -95 | 🟡 single-node | ❌ -95 |
| 4 | AWUS036ACS | ✅ **end-to-end** (.22000) (round 1) | ✅ | ❌ -95 | ❌ | ❌ -95 |
| 5 | AWUS036EACS | ✅ **end-to-end** (.22000, 79 ACKs) (round 1) | 🟡 passive monitor + managed on the same channel (software monitor); no independent dual VIF | ❌ -95 | ❌ | ❌ -95 |
| 6 | AWUS036AX | ✅ **end-to-end** (.22000) (round 1) | ✅ STA+AP | N/A | N/A | N/A |
| 7 | AWUS036AXER | ✅ **end-to-end** (.22000) (round 1) | ✅ STA+AP | N/A | N/A | N/A |
| 8 | AWUS036AXM | ⚠️ Unverified on GX10 / kernel 6.17 | ✅ | 🟡 | N/A | N/A |
| 9 | AWUS036AXML | ⚠️ Unverified on GX10 / kernel 6.17 | ✅ | 🟡 | N/A | N/A |

"End-to-end" here has a precise definition: use the card to perform injection against **Yopitek's own iPhone 7 Plus** (connected to our own `YUPITEK` SSID), capture the complete 4-way handshake (M1–M4), then convert it to hashcat's `.22000` format with `hcxpcapngtool --all`. Whether the whole chain runs through is the real "penetration-testing capability" checkpoint — not merely "can enter monitor."

- **End-to-end passed (round 1, 7 of 9 cards)**: ACM, ACHM, ACH, ACS, EACS, AX, AXER all produced a `.22000` in round-1 testing (for authorized testing / owned networks only). Among them EACS received 79 ACKs, ACH exported a `.22000` with 47 hashlines (round 1), ACHM completed it on 5 GHz (ch36), and ACM also completed end-to-end.
- **Unverified on GX10 / kernel 6.17**: monitor mode, packet injection, and handshake capture for AXM / AXML remain unverified on GX10 / kernel 6.17.
- **VIF (coexisting virtual interfaces)**: all 9 support some form of concurrent interfaces; Realtek rtw89 can run STA + AP simultaneously, while the EACS only supports a passive monitor alongside a managed interface on the same channel (software monitor), not independent dual VIFs.
- **Active monitor (with ACK reporting)**: `rtw88`'s ACH / ACS / EACS report -95 (unsupported); `rtw89`'s AX / AXER drivers lack this mode (N/A); `mt76` / `mt7921u` are partially capable (🟡).
- **Mesh (802.11s)**: only the `mt76` ACM / ACHM can establish it single-node (🟡, a second card is needed to fully verify interconnection); Realtek `rtw88` returns -95 unsupported, and the `rtw89` and `mt7921u` drivers lack this mode. For mesh experiments, MediaTek `mt76` is the only option in this batch.
- **IBSS (Ad-hoc)**: the `mt76` ACM / ACHM and the `rtw88` ACH can all join single-node (🟡); EACS lists the iftype but its join is ineffective in testing, and the `rtw89` AX / AXER have no IBSS iftype (N/A).

### Kali / aircrack Tool Compatibility (common across the platform)

The following tools behave at the platform level across all 9 cards, independent of any individual card:

| Tool | Status | Notes |
|---|---|---|
| airmon-ng | ✅ | Detects / manages all cards; **never run `check kill`** (it shuts down NetworkManager and disconnects the GX10) |
| kismet | ✅ | Each card can start as a data source and produce a `.kismet` log |
| bettercap | ✅ | `wifi.recon` and the channel hopper work normally |
| wifite (git 3.0.0) | ✅ | Can scan and build target lists (use the git version; the apt version conflicts with the self-built aircrack-ng) |
| Wireshark / tshark | ✅ | Monitor capture and parsing work normally |
| **hcxdumptool** (round 2) | ✅ Passive scan (6 cards) | **Round 2: passive scan works right after re-plugging on ACM, ACHM, ACH, AX, AXER (`README.md`) and ACS (`matrix.yaml` r2)**; re-plug restores capture after multiple monitor/AP rounds. EACS, AXM, AXML unverified in round 2. Use `airodump-ng` + `aireplay-ng` for `.22000` (round 1). |

ARM64 note: `aircrack-ng` must be built from source, and `wifite` is best run from the git 3.0.0 version to avoid dependency conflicts between the apt package and the self-built version.

## 4. Selection Advice by Use Case

Condensing the three tables above into "pick directly by use case."

| Use case | Verified options | Notes |
|---|---|---|
| **Authorized security testing (injection + handshake)** | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | All six reached 30/30 (100%) dual-band injection in round 2 (ACM measured 73% / 90%); end-to-end `.22000` corroborated on 7 cards `(round 1)`; for authorized testing / owned networks only |
| **Strongest reception / long-range monitor** | **AWUS036AXER** / AWUS036ACH | AXER scanned 63 APs + 12 clients in a single hop (round 1); ACH is dual-antenna high gain |
| **Wi-Fi 6 + AP hotspot** | AWUS036AX / AWUS036AXER | 2x2 80 MHz, stable AP (WPA3 + HE on AX) and 30/30 dual-band injection |
| **Wi-Fi 6E AP / general connectivity (no injection needed)** | AWUS036AXM / AWUS036AXML | 6 GHz HE20 WPA3 AP verified (6G HE80 AP starts, client not connected — unverified); monitor & injection **unverified on GX10 / kernel 6.17** |
| **mesh / IBSS experiments** | AWUS036ACM / AWUS036ACHM | The `mt76` driver can establish mesh and IBSS single-node (`rtw88`'s ACH can only join IBSS single-node and does not support mesh; `rtw89` declares neither) |

A few plain-language takeaways:

- **For authorized security testing and handshake capture (owned networks only)**: 7 of 9 cards have an on-file, proven end-to-end `.22000` (round 1) — **AWUS036ACH** (30/30 dual-band injection, 47 hashlines in round 1), **AWUS036EACS** (30/30, 79 ACKs in round 1), **AWUS036ACS** (30/30), **AWUS036ACHM** (30/30), the Wi-Fi 6 **AWUS036AX / AWUS036AXER** (30/30), and **AWUS036ACM** (73% / 90%).
- **For the longest reception range and widest side-capture**: the AWUS036AXER (Wi-Fi 6, embedded Nano antenna design plus chip tuning, most aggressive hopping scan) or the dual-antenna high-gain AWUS036ACH.
- **For running a Wi-Fi 6 hotspot**: the AWUS036AX / AWUS036AXER, 2x2 VHT80 with injection support too.
- **For stable connectivity / plain AP only**: the MediaTek-based AWUS036AXM / AWUS036AXML connect stably and are fine for everyday use.
- **For playing with mesh**: in this batch only the `mt76` AWUS036ACM / AWUS036ACHM can do it (for IBSS single-node, the `rtw88` AWUS036ACH can also join).

**Important note before picking**: if your use case is **monitor mode, packet injection, or handshake capture (for authorized testing / owned networks only)**, note that **AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on GX10 / kernel 6.17**. Pick one of the 7 verified cards above (ACH, EACS, ACS, ACHM, AX, AXER, or ACM), and reserve AXM / AXML for Wi-Fi 6E AP and general connectivity scenarios.

## 5. Platform Notes (GX10 ARM64 Practice)

These are the practical points common to all 9 cards when operating this batch on an ASUS GX10 + Ubuntu 24.04 (ARM64):

1. **Don't cut off your own network**: absolutely never run `airmon-ng check kill` — it shuts down NetworkManager and disconnects the whole GX10. When operating, touch only the external `wlx*` interface; don't touch the built-in uplink that carries your Internet connection.
2. **Clearing an RX stall**: after repeatedly switching between monitor / AP, if you suddenly can't scan anything, it's usually an RX stall — just unplug and replug the card once to recover (USB re-enumerates, and the interface name is derived from the MAC and won't change).
3. **BT + WiFi combo devices**: EACS and AXML both carry Bluetooth, and on re-plug they occasionally get stuck during WiFi probe and fail to create the `wlx` interface; switching to a different USB port usually fixes it.
4. **Unlocking 5GHz TX**: before doing 5GHz injection in your own environment, set the correct regulatory domain first to unlock TX power, then set it back to the local domain after testing. This is the prerequisite for whether 5GHz transmits normally.
5. **A handshake-capture tip**: the office often has multiple APs with the same name, so in practice it's more reliable not to lock onto a single BSSID but to capture the whole channel, using `hcxpcapngtool --all` for conversion.
6. **hcxdumptool (round 2)**: passive scan works right after re-plugging on **ACM, ACHM, ACH, AX, AXER** (`README.md`) and **ACS** (`matrix.yaml` r2); re-plugging restores capture after several monitor/AP rounds. **EACS, AXM, and AXML** are unverified in round 2. For `.22000` capture `(round 1)`, use `airodump-ng` + `aireplay-ng`.
7. **ARM64 build details**: `aircrack-ng` must be built from source, and `wifite` uses the git version to bypass apt dependency conflicts.

To reiterate the framing: all of the injection / deauth / handshake capabilities above were measured in Yopitek's own closed environment against our own test devices, for the purpose of validating product capability and compatibility boundaries. This article does not provide, nor recommend, performing any of the above against any third-party network.

## Conclusion

On the ASUS GX10 (ARM64 / Ubuntu 24.04 / kernel 6.17) platform, the round-2 (2026-11-23–2026-12-02) verdict on the 9 ALFA cards is clear: **AP and WPA3-SAE pass on all 9 cards (including 5 GHz 80 MHz across all 9 and 6 GHz HE20 on AXM & AXML), and 7 cards verified monitor mode and packet injection** (6 at 30/30 = 100% on both bands, for authorized testing / owned networks only). Monitor mode and packet injection on MT7921AUN (AXM / AXML) remain unverified on GX10 / kernel 6.17. No compilation, plug and play — that's this batch's biggest shared advantage on ARM64.

## Frequently Asked Questions (FAQ)

**Q: Can the AWUS036AXM do injection on Ubuntu?**
A: Unverified on GX10 / kernel 6.17. In our round-2 testing on ASUS GX10 (Ubuntu 24.04 ARM64 / kernel 6.17), monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks requiring verified packet injection, pick AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, AWUS036AXER, or AWUS036ACM.

**Q: Which ALFA adapter has the highest injection success rate on Ubuntu?**
A: In round-2 testing (for authorized testing / owned networks only), six cards — AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, and AWUS036AXER — all reached 30/30 (100%) on both 2.4 GHz and 5 GHz, while AWUS036ACM measured 73% (2.4 GHz) and 90% (5 GHz).

**Q: Do the 9 ALFA adapters need extra driver installation on Ubuntu 24.04?**
A: No. On kernel 6.17 all 9 run on the kernel's in-tree (in-kernel) drivers (the rtw88 / rtw89 / mt76 families) and are recognized on plug-in; no DKMS module needs to be compiled.

**Q: Can ALFA adapters run a WPA3-SAE hotspot on Ubuntu?**
A: Yes. In round-2 testing, all 9 cards ran a WPA3-SAE AP on 2.4 GHz and 5 GHz (5 GHz 80 MHz measured across all 9), and both AWUS036AXM and AWUS036AXML also verified 6 GHz HE20 WPA3 AP (6 GHz HE80: AP starts, client not connected — unverified; AXM WPA3 + HE proven only on 6 GHz HE20, whereas AXML WPA3 + HE was measured on 2.4G HE20, 5G HE80, and 6G HE20). AWUS036ACHM still needs `sae_pwe=0` for older iPhone 7 Plus clients (round 1).

**Q: Can Kali Linux users rely on these Ubuntu test results?**
A: Kali Linux is based on the Debian/Ubuntu lineage and uses the same rtw88 / rtw89 / mt76 in-tree drivers, so the driver compatibility and capability matrix here can in principle serve as a reference for Kali users. That said, our test platform was Ubuntu 24.04 and has not been formally re-tested on Kali, so please treat a future re-test as the authoritative result.

## Further Reading

This is the overview hub. The following deep dives and per-card tests are coming online (links under construction):

- "No Driver Install: Enabling Monitor and AP Mode on Ubuntu (ARM64)" → [`/en/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/en/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- "WPA3-SAE Handshake Capture in Practice (validated in a self-owned environment)" → [`/en/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/en/blog/alfa-wpa3-sae-handshake-capability-arm64/)

9 per-card deep-dive tests:

- [AWUS036ACM single-card test](/en/blog/awus036acm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACHM single-card test](/en/blog/awus036achm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACH single-card test](/en/blog/awus036ach-asus-gx10-ubuntu-test-report/)
- [AWUS036ACS single-card test](/en/blog/awus036acs-asus-gx10-ubuntu-test-report/)
- [AWUS036EACS single-card test](/en/blog/awus036eacs-asus-gx10-ubuntu-test-report/)
- [AWUS036AX single-card test](/en/blog/awus036ax-asus-gx10-ubuntu-test-report/)
- [AWUS036AXER single-card test](/en/blog/awus036axer-asus-gx10-ubuntu-test-report/)
- [AWUS036AXM single-card test](/en/blog/awus036axm-asus-gx10-ubuntu-test-report/)
- [AWUS036AXML single-card test](/en/blog/awus036axml-asus-gx10-ubuntu-test-report/)

---

*Testing unit: Yopitek (ALFA Network Taiwan distributor) | Test platform: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia | Test device: Apple iPhone 7 Plus (WPA3 also tested with iPhone 15 Pro) | Test environment: our own office Wi-Fi. This article is product compatibility and capability validation, not an operating tutorial aimed at third-party networks.*
