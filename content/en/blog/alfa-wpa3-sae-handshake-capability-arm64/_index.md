---
title: "Wireless Auditing in the WPA3-SAE Era: Handshake Capture Capability of 9 ALFA Cards, and the sae_pwe iPhone Compatibility Pitfall"
slug: alfa-wpa3-sae-handshake-capability-arm64
date: 2026-11-18
lastmod: 2026-12-02
showBreadcrumbs: true
showTableOfContents: true
featureimage: "/images/blog/alfa-wpa3-sae-handshake-capability-arm64.webp"
bannerimage: "/images/blog/banner/alfa-wpa3-sae-handshake-capability-arm64.webp"
author: "benny-lai"
tags:
  - wpa3-sae
  - wpa-handshake
  - sae-pwe
  - wireless-security
  - alfa-network
  - rtl8821cu
  - hcxpcapngtool
  - wifi-6
description: "A hands-on test of ALFA adapters' WPA3-SAE handshake capture capability on Ubuntu (extendable to Kali): injection rates and end-to-end .22000 capture results for 9 cards, the sae_pwe compatibility pitfall, and selection advice."
faq:
  - question: "Can the AWUS036AXM capture a WPA handshake on Ubuntu?"
    answer: "Unverified on GX10 / kernel 6.17. In our round-2 testing on ASUS GX10 (Ubuntu 24.04 ARM64 / kernel 6.17), monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks requiring verified injection or handshake capture, choose one of the 7 verified models (ACM, ACHM, ACH, ACS, EACS, AX, AXER)."
  - question: "Which ALFA adapter captures a WPA handshake most reliably?"
    answer: "In round-2 testing (for authorized testing / owned networks only), six adapters — AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, and AWUS036AXER — all achieved 30/30 (100%) packet injection on both 2.4 GHz and 5 GHz (ACM measured 73% / 90%). In round 1, seven adapters completed end-to-end .22000 capture (e.g., EACS received 79 ACKs and ACH exported 47 hashlines)."
  - question: "Why can't an old iPhone connect to a WPA3-SAE hotspot?"
    answer: "The key is hostapd's sae_pwe parameter: set to 2 (forced H2E), the iPhone 7 Plus fails to connect; switching back to sae_pwe=0 (Hunting-and-Pecking) lets it complete the 4-way handshake and connect normally."
  - question: "Can you still capture a 4-way handshake in a WPA3 environment?"
    answer: "A pure WPA3-SAE environment forces PMF on (ieee80211w=2), and classic techniques aimed at management frames are blocked; in practice you can still capture a handshake, usually because the target runs a WPA2/WPA3 transition mode rather than pure WPA3."
  - question: "An ALFA adapter's 5GHz injection doesn't test out — is it a hardware problem?"
    answer: "Not necessarily. The default regulatory domain restricts transmit power on some 5GHz bands, causing injection to \"not get sent out\"; in testing, after switching the regulatory domain to a transmit-capable state, the previously failing 5GHz injection became usable. We suggest confirming the regulatory domain setting first before judging whether it's a hardware limitation."
draft: false
---

> Testing unit: Yopitek (ALFA Network Taiwan distributor) | Test platform: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17 | Test device: our own iPhone 7 Plus (WPA3 also tested with iPhone 15 Pro) | Test target: our own office Wi-Fi (SSID YUPITEK, 2.4G ch5 / 5G ch36, 157).
>
> This article is a capability and compatibility overview of ALFA Wi-Fi adapters. All Monitor / Injection / handshake capture was performed on Yopitek's own equipment, our own office Wi-Fi, against our own test phone — a distributor's legitimate hardware capability validation; it targets no third-party network and provides no attack procedures.

## Summary (TL;DR)

On the ASUS GX10 (ARM64 / Ubuntu 24.04 / kernel 6.17), 7 of the 9 ALFA cards (ACM, ACHM, ACH, ACS, EACS, AX, AXER) completed end-to-end WPA handshake capture to `.22000` (round 1) and verified packet injection in round 2 (six cards at 30/30 = 100% on both 2.4 & 5 GHz, ACM at 73% / 90%, for authorized testing / owned networks only); monitor mode, packet injection, and handshake capture on MT7921AUN-based AXM / AXML remain unverified on GX10 / kernel 6.17.

- Once WPA3-SAE is widespread, the audit focus shifts from "can it monitor" to "end-to-end handshake capture capability" and "`sae_pwe` endpoint compatibility."
- **End-to-end `.22000` (round 1) proven on 7 of 9 cards** (for authorized testing / owned networks only): ACM, ACHM, ACH, ACS, EACS, AX, AXER; in round 2, six cards (ACH, EACS, ACS, ACHM, AX, AXER) all reached 30/30 (100%) dual-band injection.
- **AXM / AXML (MT7921AUN)**: monitor mode, packet injection, and handshake capture are **unverified on GX10 / kernel 6.17** — choose one of the 7 verified cards for authorized audit use.
- `sae_pwe` pitfall: older iPhones need `sae_pwe=0` to connect; round-2 SOP ran under fixed `TW` regdomain (`sop_pipeline.md:15`), while only ACH's round-1 5 GHz retest noted switching to `US` regdomain (`matrix.yaml:58`).
- Pure WPA3 enforces PMF (`ieee80211w=2`); if capture still succeeds in the field, it's usually because the target runs a WPA2/WPA3 transition mode.

## 1. WPA3-SAE Adoption Has Raised the Bar for Wireless Auditing Across the Board

For the past decade, authorized wireless audits almost always revolved around the WPA2-PSK 4-way handshake: capture one complete handshake and the back end can compare it offline. But ever since Wi-Fi 6 certification made WPA3 mandatory, SAE (Simultaneous Authentication of Equals, commonly called Dragonfly) has gradually replaced PSK, narrowing the old road of "capture the handshake, verify offline" more and more.

For distributors and front-line engineers, WPA3-SAE brings three practical changes:

1. **PMF (Protected Management Frame) becomes mandatory.** The WPA3-SAE spec forces `ieee80211w=2` on, so management frames are protected and the classic "toss out a deauth to knock a device offline" approach is blocked outright in a pure WPA3 environment.
2. **Transition mode still keeps the 4-way.** In reality, large numbers of APs run a WPA2/WPA3 mixed transition mode, retaining the WPA2 4-way handshake for backward compatibility with older devices — which is the main reason authorized audits can still capture a handshake today. Whether you can capture one depends heavily on which mode the field target is running.
3. **Endpoint compatibility becomes a new pitfall.** SAE has different password-element derivation methods (controlled by `sae_pwe`), and once an AP parameter is set wrong, even your own old iPhone can't connect — let alone reproduce a client endpoint's connection behavior in an audit setting.

So when a customer asks "which ALFA card can be used for WPA3-related authorized audits," the answer is no longer as simple as "can it monitor." It comes down to two things: **end-to-end handshake capture capability**, and **compatibility with WPA3-SAE parameters and real-device endpoints**. This report is the capability comparison compiled after testing 9 ALFA cards on the same ARM64 platform.

## 2. What "End-to-End Handshake Capture Capability" Means (Conceptual Layer)

Here we first break the capability into three stages, explained purely conceptually, involving no operating commands against any third-party network:

- **Stage 1: Injection (active injection).** The adapter must be able to "send out" specific management frames to prompt an already-connected client to re-associate. Many cards can only passively monitor (receive packets) but cannot inject (actively transmit). This is the stage of the whole chain where you get stuck most easily. This batch quantified the injection success rate with `aireplay-ng --test`, and in the handshake test used the number of ACKs returned by the client to verify the frames actually arrived.
- **Stage 2: 4-way handshake capture.** When the client re-associates, WPA exchanges four EAPOL messages (M1–M4). In monitor mode, the adapter must capture all four frames completely — none can be missing.
- **Stage 3: Export hashcat `.22000`.** Convert the captured pcap to hashcat's `.22000` format with `hcxpcapngtool --all`, handing it to the back end for offline verification.

**Only when all three stages run through on real hardware does it count as "end-to-end"**: actually sending a deauth to our own iPhone 7 Plus (injection) → capturing the complete M1–M4 → exporting a `.22000` on file. Receive-only with no transmit, or an incomplete set of four frames, or a conversion that won't produce a file — none of these count as end-to-end. This article lists no step-by-step attack commands; the comparison below answers just one question: which card makes it all the way through this capability chain.

Taking AWUS036EACS (one of the seven round-1 end-to-end `.22000` cards) as an example, one successful end-to-end run looks like this: after the deauth is sent the client returns **79 ACKs** (confirming the frames actually reached that phone), `aircrack-ng` determines YUPITEK has 1 handshake, each of the EAPOL M1 / M2 / M3 / M4 four frames is received once, the captured client MAC begins with an Apple OUI (confirming it's that iPhone 7 Plus), and finally `hcxpcapngtool --all` exports a roughly 784-byte `.22000`. Miss any one of these four conditions and the capture doesn't count. This is exactly why "can monitor" and "can capture end-to-end" are two completely different things.

## 3. Handshake Capability Comparison for the 9 Cards

| # | Model | Chip / generation | Injection 2.4G | Injection 5G | WPA handshake capture capability |
|---|---|---|---|---|---|
| 1 | AWUS036ACM | MT7612U / Wi-Fi 5 · 2T2R | 73% | 90% | **End-to-end `.22000` proven (round 1)** |
| 2 | AWUS036ACHM | MT7610U / Wi-Fi 5 · 1T1R | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (on 5 GHz ch36, round 1)** |
| 3 | **AWUS036ACH** | RTL8812AU / Wi-Fi 5 · 2T2R | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (round 1)** |
| 4 | **AWUS036ACS** | RTL8811AU / Wi-Fi 5 · 1x1 | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (round 1)** |
| 5 | **AWUS036EACS** | RTL8821CU / Wi-Fi 5 · 1x1 | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (79 ACKs, round 1)** |
| 6 | **AWUS036AX** | RTL8832BU / Wi-Fi 6 · 2x2 | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (round 1)** |
| 7 | **AWUS036AXER** | RTL8832BU / Wi-Fi 6 · 2x2 | **30/30 (100%)** | **30/30 (100%)** | **End-to-end `.22000` proven (round 1)** |
| 8 | AWUS036AXM | MT7921AUN / Wi-Fi 6E · 2x2 | Unverified on GX10 / kernel 6.17 | Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 |
| 9 | AWUS036AXML | MT7921AUN / Wi-Fi 6E · 2x2 | Unverified on GX10 / kernel 6.17 | Unverified on GX10 / kernel 6.17 | ⚠️ Unverified on GX10 / kernel 6.17 |

**Two tiers, at a glance:**

- **End-to-end proven (round 1, capture → `.22000` on file, 7 of 9 cards, for authorized testing / owned networks only)**: AWUS036ACM, AWUS036ACHM, AWUS036ACH, AWUS036ACS, AWUS036EACS, AWUS036AX, and AWUS036AXER. In round 2, six of these (ACH, EACS, ACS, ACHM, AX, AXER) all achieved **30/30 (100%)** injection on both 2.4 & 5 GHz, and ACM achieved **73% (2.4 GHz) / 90% (5 GHz)**. EACS received 79 ACKs (round 1) and ACH exported a `.22000` with 47 hashlines (round 1).
- **Unverified on GX10 / kernel 6.17 (2 cards)**: monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on GX10 / kernel 6.17.

A note on **AXM / AXML**: both verified 2.4 / 5 / 6 GHz HE20 WPA3 AP in round 2 (6 GHz HE80: AP starts, client not connected — unverified; AXM WPA3 + HE proven only on 6 GHz HE20, AXML measured on 2.4G HE20 / 5G HE80 / 6G HE20), while monitor mode, packet injection, and handshake capture remain **unverified on GX10 / kernel 6.17**. For authorized audits requiring verified injection or handshake capture, choose one of the 7 verified cards.

## 4. The WPA3-SAE Compatibility Pitfall: Set a Parameter Wrong and Your Own iPhone Won't Connect

Beyond capability, WPA3-SAE's parameter compatibility is the place most likely to trip you up in the field. This batch hit two key pitfalls:

### 4-1. The ACHM Must Use `sae_pwe=0`, Otherwise the iPhone 7 Plus Won't Connect

SAE derives its password element in different ways, and hostapd controls this via `sae_pwe`. When this batch set up the AWUS036ACHM as pure WPA3-SAE (`wpa_key_mgmt=SAE` + forced PMF `ieee80211w=2`), once `sae_pwe` was set to `2` the **iPhone 7 Plus simply couldn't connect**; after switching back to `sae_pwe=0` (Hunting-and-Pecking, compatible with older endpoints), the iPhone 7 Plus (iOS 15) connected smoothly and completed the 4-way.

The point of this pitfall: when you want to "reproduce" in the field a WPA3 environment dominated by older iOS endpoints, the AP-side `sae_pwe` must match the endpoint's capability, otherwise you get a "can't connect" false negative rather than a genuine compatibility conclusion. The EACS and ACS WPA3-SAE AP tests likewise used `sae_pwe=0` + `ieee80211w=2`, and the iPhone 7 Plus connected on both; `sae_pwe=0` is this batch's safe value validated against older iPhone endpoints.

### 4-2. Before 5G Injection, `iw reg set US` to Unlock TX

The second pitfall concerns the regulatory domain. In round 1, AWUS036ACH's 5 GHz retest (`matrix.yaml:58`) noted setting `iw reg set US` before 5 GHz injection and restoring `iw reg set TW` afterward when local UNII channels restrict TX. In round 2, the scripted SOP pipeline ran under a fixed `TW` regulatory domain (`sop_pipeline.md:15`), and six adapters — ACS, EACS, ACH, ACHM, AX, and AXER — all measured **30/30 (100%)** on both 2.4 GHz and 5 GHz (while ACM measured 73% / 90%; for authorized testing / owned networks only). Always verify your local regulatory domain and channel restrictions before concluding a card cannot inject on 5 GHz.

### 4-3. A Side Note: PMF Is Mandatory in WPA3

The WPA3-SAE spec forces `ieee80211w=2` (Management Frame Protection). This means in a pure WPA3 environment, classic techniques aimed at management frames are blocked by PMF; the reason real audits can still capture a 4-way is usually that the target still runs a WPA2/WPA3 transition mode. Factor this in when choosing a card, so you don't carry the wrong expectations for a pure-WPA3 target.

## 5. Toolchain Overview: What Actually Runs on the ARM64 Platform

Beyond hardware capability, the platform toolchain affects audit efficiency just as much. Here are a few test takeaways this batch compiled on the GX10 (ARM64):

- **Always convert with `hcxpcapngtool --all`.** The default parameters are stricter and often return "not enough M1" and won't produce a file; adding `--all` lets a complete M1–M4 export a `.22000` reliably.
- **When the office has multiple same-named APs, don't lock `--bssid`.** The Yopitek office has multiple same-named YUPITEK APs on the same channel, and the iPhone connects to whichever has the strongest signal. If you lock a single BSSID with `--bssid` during capture, you may filter out the very AP the iPhone is actually on and come up empty. The tested conclusion is to **not lock the BSSID and capture the whole channel directly**, then pick the complete handshake out of the on-file capture.
- **`hcxdumptool` passive scan (round 2):** works right after re-plugging on **ACM, ACHM, ACH, AX, and AXER** (`README.md`) as well as **ACS** (`data/matrix.yaml` r2, 2026-12-02); after several monitor/AP rounds in one plug-in, monitor capture can stop and re-plugging restores it. **EACS, AXM, and AXML** are unverified in round 2. End-to-end `.22000` handshake captures (round 1) used `airodump-ng` + `aireplay-ng`.
- **If you can't scan anything after repeated mode switches, unplug/replug the card first.** rtw88 / rtw89 can hit an RX stall (scanning 0 packets) after repeatedly switching monitor / AP; USB re-enumeration recovers it, and the interface name is derived from the MAC and unchanged after a replug. Before capturing a handshake, the first thing to do is reseat the card once.
- **BT+WiFi combo devices (EACS / AXML) have a re-plug race.** Bluetooth-bearing combo cards, when re-plugged or placed in certain USB ports, can hang during WiFi probe and fail to create the `wlx` interface; the fix is to re-plug into a different USB port — `modprobe` or manual bind is mostly ineffective.
- **ARM64 tool-install quirks.** aircrack-ng often lacks a prebuilt package on aarch64 and must be built from source; wifite uses the git version (the apt version has a dependency conflict with the self-built aircrack-ng).
- **Safety rule: never `airmon-ng check kill`.** The GX10's Internet uplink relies on the built-in NIC, and `check kill` shuts down NetworkManager too, taking the host offline. This batch only operated the ALFA cards' `wlx*` interfaces throughout, never touching the built-in uplink.

## 6. Selection Summary: Which Cards to Pick for WPA3-Related Audits

Looking at capability, compatibility and the platform toolchain together, for "WPA3-related authorized audit" use, this batch's recommendations are:

| Need scenario | Recommended model | Reason |
|---|---|---|
| 30/30 dual-band injection (round 2) + `.22000` (round 1) | **AWUS036ACH / EACS / ACS / ACHM / AX / AXER** | All six reached 30/30 (100%) on both 2.4 & 5 GHz in round 2 and completed `.22000` in round 1 (e.g., EACS 79 ACKs, ACH 47 hashlines; EACS is a BT+WiFi combo that may occasionally need re-plugging) |
| High gain / long range + strong injection | **AWUS036ACH** | RTL8812AU dual antenna, 30/30 (100%) dual-band injection, USB-C direct 5000M measured, end-to-end `.22000` (round 1) |
| Lightweight and portable | **AWUS036ACS** | Single stream, USB 2.0, 30/30 (100%) dual-band injection, end-to-end `.22000` (round 1) |
| Wi-Fi 6 needs | **AWUS036AX / AWUS036AXER** | 2x2 80 MHz, 30/30 (100%) dual-band injection, end-to-end `.22000` (round 1) |
| **Unverified for injection** | AWUS036AXM / AWUS036AXML | MT7921AUN monitor mode, packet injection, and handshake capture are **unverified on GX10 / kernel 6.17** |

In one line: **for authorized WPA3-related audits (owned networks only), favor ACH / EACS / ACS / ACHM, or AX / AXER for Wi-Fi 6; monitor mode and injection on AXM / AXML remain unverified on GX10 / kernel 6.17.**

## Frequently Asked Questions (FAQ)

**Q: Can the AWUS036AXM capture a WPA handshake on Ubuntu?**
A: Unverified on GX10 / kernel 6.17. In our round-2 testing, monitor mode, packet injection, and handshake capture for AWUS036AXM and AWUS036AXML (MT7921AUN) remain unverified on this platform. For authorized testing / owned networks, pick one of the 7 verified models.

**Q: Which ALFA adapter captures a WPA handshake most reliably?**
A: In round-2 testing (for authorized testing / owned networks only), six adapters — AWUS036ACH, AWUS036EACS, AWUS036ACS, AWUS036ACHM, AWUS036AX, and AWUS036AXER — all reached 30/30 (100%) injection on both 2.4 & 5 GHz (ACM measured 73% / 90%). In round 1, seven adapters completed end-to-end `.22000` validation (including EACS with 79 ACKs and ACH with 47 hashlines).

**Q: Why can't an old iPhone connect to a WPA3-SAE hotspot?**
A: The key is hostapd's `sae_pwe` parameter: set to 2 (forced H2E), the iPhone 7 Plus fails to connect; switching back to `sae_pwe=0` (Hunting-and-Pecking) lets it complete the 4-way handshake and connect normally.

**Q: Can you still capture a 4-way handshake in a WPA3 environment?**
A: A pure WPA3-SAE environment forces PMF on (`ieee80211w=2`), and classic techniques aimed at management frames are blocked; in practice you can still capture a handshake, usually because the target runs a WPA2/WPA3 transition mode rather than pure WPA3.

**Q: An ALFA adapter's 5GHz injection doesn't test out — is it a hardware problem?**
A: Not necessarily. The default regulatory domain restricts transmit power on some 5GHz bands, causing injection to "not get sent out"; in testing, after switching the regulatory domain to a transmit-capable state, the previously failing 5GHz injection became usable. We suggest confirming the regulatory domain setting first before judging whether it's a hardware limitation.

## 7. Further Reading

- [Master table and selection verdict for the 9 ALFA adapters on ARM64](/en/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)
- Per-card tests by model: [AWUS036EACS single-card test](/en/blog/awus036eacs-asus-gx10-ubuntu-test-report/), [AWUS036ACS single-card test](/en/blog/awus036acs-asus-gx10-ubuntu-test-report/)

---

*All tests in this article were performed on Yopitek's own office Wi-Fi (SSID YUPITEK), against our own iPhone 7 Plus — a distributor's legitimate capability validation of ALFA Wi-Fi adapters. Injection and AP/WPA3 data cited from round 2 (2026-11-23–2026-12-02); end-to-end `.22000` handshake results marked `(round 1)` are retained from round 1. It targets no third-party network and provides no attack procedures. Testing unit: Yopitek (ALFA Network Taiwan distributor) — https://www.yupitek.com*
