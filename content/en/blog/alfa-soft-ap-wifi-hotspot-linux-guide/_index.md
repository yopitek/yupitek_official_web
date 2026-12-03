---
title: "ALFA Network Soft AP Complete Guide 2026: Building WiFi Hotspots on Kali Linux, Ubuntu, Debian & Raspberry Pi 4/5"
description: "In-depth investigation of ALFA Network USB WiFi adapters' Soft AP (hostapd/WiFi Hotspot) support on Kali Linux, Ubuntu, Debian, and Raspberry Pi 4/5. Covers AWUS036ACM, AWUS036ACH, AWUS036AXML with complete setup guides, community feedback, and real-world troubleshooting."
date: 2026-05-21
author: "benny-lai"
lastmod: 2026-12-02
faq:
  - question: "Can ALFA USB adapters work as WiFi hotspots on Linux?"
    answer: "It depends on the chipset. AWUS036ACM (MT7612U) fully supports it and is plug-and-play. AWUS036ACH (RTL8812AU) has conditional support. AWUS036AXML has partial support requiring tuning."
  - question: "Which ALFA adapter is best for a Soft AP on Raspberry Pi?"
    answer: "AWUS036ACM is the best choice. The in-kernel driver is plug-and-play, power draw is only 400mA (suitable for Pi), and it supports WPA3 and VIF virtual interfaces with cross-platform stability."
  - question: "How do I check if my adapter supports AP mode?"
    answer: "Run iw list | grep -A 10 'Supported interface modes'. If the output includes * AP, the driver supports Soft AP and hostapd will work."
  - question: "What are the limitations of RTL8812AU Soft AP?"
    answer: "No WPA3 support (only WPA2-PSK), no VIF virtual interfaces (needs two adapters for split duties), and power draw around 800mA requires a powered USB hub on Pi."
  - question: "What should I do if WiFi drops when running Soft AP on AWUS036AXML?"
    answer: "The MT7921AUN has built-in Bluetooth 5.2 that interferes with WiFi. Run echo 'install btusb /bin/false' in /etc/modprobe.d/ to permanently disable the Bluetooth driver, then reboot."
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["ALFA-Network", "Soft-AP", "WiFi-Hotspot", "hostapd", "Kali-Linux", "Ubuntu", "Debian", "Raspberry-Pi", "AWUS036ACM", "AWUS036ACH", "AWUS036AXML", "MT7612U", "RTL8812AU", "MT7921AUN", "Linux-WiFi"]
featureimage: "/images/blog/alfa-soft-ap-wifi-hotspot-linux-guide.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
---
> "Can I use ALFA USB WiFi adapters as a WiFi hotspot (Soft AP) on Kali Linux / Ubuntu / Raspberry Pi?"

## Introduction

This is one of the most common questions we receive at Yopitek. The question sounds simple, but the answer varies dramatically depending on the model and chipset — **not every USB WiFi adapter can run in Soft AP mode.**

{{< tldr >}}
ALFA adapter Soft AP compatibility depends on the chipset driver. AWUS036ACM is the stable cross-platform choice. AWUS036ACH works but lacks WPA3. AWUS036AXML needs Bluetooth disabled and firmware updated. RTL8832BU (AX / AXER) works with the in-kernel driver on kernel 6.17+.
{{< /tldr >}}


The ALFA AWUS036ACM (MT7612U) is the top pick for Linux Soft AP, with in-kernel plug-and-play drivers, WPA3 support, and VIF virtual interfaces. RTL8812AU works with conditions, and MT7921AUN requires manual tuning.







This article aggregates over 500 community discussions from GitHub (morrownr/USB-WiFi), Reddit technical forums, Raspberry Pi official documentation, and real-world user feedback to give you an honest, comprehensive report on which ALFA adapters work, which don't, and the complete step-by-step setup process.

---

## 1. What Is Soft AP? How It Works on Linux {#what-is-softap}

**Soft AP (Software Access Point)** is the ability to turn an ordinary USB WiFi adapter into a wireless base station (Access Point) using software — primarily **hostapd**. This lets other devices (phones, laptops, IoT equipment) connect to the network without buying a dedicated router or AP hardware.

This capability is invaluable in several scenarios:

- **Travel / Home Router**: On the road or camping, plug an ALFA adapter into your laptop or Raspberry Pi and instantly create a portable WiFi hotspot
- **Penetration Testing Lab**: Build an isolated Rogue AP for security research
- **IoT Relay**: Create a repeater in signal dead zones so IoT sensors can transmit data back
- **Edge AI Deployment**: Industrial environments without wired networking — turn the device into a hotspot for other equipment to connect
- **Emergency Communications**: Rapidly stand up a temporary network when connectivity is lost

### The Four Core Components of Linux Soft AP

| Component | Function |
|-----------|----------|
| **hostapd** | The core daemon that creates the Access Point — manages SSID, authentication, encryption |
| **nl80211** | The standard Linux wireless subsystem interface — the driver must support this framework to work with hostapd |
| **dnsmasq** | DHCP server that automatically assigns IP addresses to connected clients |
| **iptables / nftables** | Network Address Translation (NAT) — allows connected clients to share the upstream network |

### Key Concept: Master Mode

**Master Mode** (also called AP Mode or Infrastructure Mode) is a driver-level capability. If the driver doesn't support Master Mode, hostapd simply cannot start — no matter how perfect your configuration.

Verify AP mode support with:

```bash
iw list | grep -A 10 "Supported interface modes"
```

If the output includes `* AP`, the adapter's driver supports Soft AP. If not, that adapter is unusable for this purpose.

### 💡 In-kernel vs Out-of-kernel Drivers

This is the **single most important** concept when choosing a Soft AP adapter:

| Type | Description | Impact on Soft AP |
|------|-------------|-------------------|
| **In-kernel driver** | Merged into the official Linux source tree; loads automatically at boot — no manual installation needed | ✅ Stable long-term; survives kernel upgrades |
| **Out-of-kernel driver** | Must be downloaded from GitHub and compiled manually; may need recompilation after every kernel update | ⚠️ Can break after any kernel upgrade |

**For long-term Soft AP stability, in-kernel drivers are vastly superior to out-of-kernel.**

---

## 2. ALFA Product Line & Chipset Overview {#product-lineup}

Here is the current ALFA product line sold by Yopitek, with chipsets and preliminary Soft AP assessments:

| Model | Chipset | Driver Type | WiFi Standard | Soft AP Rating |
|-------|---------|-------------|---------------|----------------|
| **AWUS036ACM** | MediaTek MT7612U | In-kernel (kernel 4.19+) | WiFi 5 AC1200 Dual-band | ✅ Full Support |
| AWUS036ACH | Realtek RTL8812AU | Out-of-kernel (in-kernel from 6.14+) | WiFi 5 AC1200 Dual-band | ⚠️ Conditional (in-kernel rtw88 on 6.17 passed 2.4/5 GHz WPA3) |
| AWUS036AXML | MediaTek MT7921AUN | In-kernel (5.18+, AP mode 5.19+) | WiFi 6E AX3000 Tri-band | ⚠️ Partial |
| AWUS036AXM | MediaTek MT7921AUN | In-kernel (same as above) | WiFi 6E AX3000 Tri-band | ⚠️ Partial |
| AWUS036AX | Realtek RTL8832BU | In-kernel rtw89_8852bu (kernel 6.17+); community DKMS driver on older kernels | WiFi 6 AX1800 Dual-band | ✅ Works (kernel 6.17+) |
| AWUS036AXER | Realtek RTL8832BU | In-kernel rtw89_8852bu (kernel 6.17+; same as AX) | WiFi 6 AX1800 Dual-band | ✅ Works (kernel 6.17+) |

> **Note**: AWUS036ACHM (MT7610U) has been discontinued and is no longer listed on the Yopitek product page. This article covers currently available products only.

---

## 3. AWUS036ACM (MT7612U) — ⭐ Top Recommendation {#acm}

### Soft AP Status: ✅ Full Support

The MT7612U is the most stable Soft AP chipset among ALFA's current product line. Its driver `mt76x2u` has been part of the official Linux kernel since 2018 (kernel 4.19), meaning it works out of the box on any reasonably current system — **no `git clone`, no `dkms`, no recompiling after kernel upgrades.**

### Key Advantages

- **WPA2 + WPA3 Dual Support**: MediaTek's in-kernel driver natively supports WPA3 SAE — an advantage Realtek drivers cannot match
- **VIF Virtual Interface Support**: Run AP + Managed + Monitor modes simultaneously on a single adapter — no need to buy a second card. Share your network while monitoring the wireless spectrum at the same time
- **Ultra-Low Power**: Maximum ~400mA draw, perfect for Raspberry Pi (Pi 4 USB subsystem provides only 1200mA total)
- **Cross-Platform**: Extensively verified on Kali Linux 2022.x–2025.x, Ubuntu 22.04/24.04, Debian 11/12, and Raspberry Pi OS (Pi 3B+, 4, 5)

### Correct hostapd Configuration (MT7612U)

The following capability flags have been verified through years of community testing (morrownr/USB-WiFi). **They must exactly match MT7612U's actual hardware capabilities:**

```ini
# /etc/hostapd/hostapd.conf — AWUS036ACM (MT7612U)
interface=wlan1
driver=nl80211
ssid=YourNetworkName
hw_mode=a                     # 5GHz; use g for 2.4GHz
channel=36                    # UNII-1, non-DFS, safest choice
ieee80211n=1
ieee80211ac=1
wmm_enabled=1
country_code=TW

# MT7612U correct HT / VHT capabilities
ht_capab=[LDPC][HT40+][HT40-][GF][SHORT-GI-20][SHORT-GI-40][TX-STBC][RX-STBC1]
vht_capab=[RXLDPC][TX-STBC-2BY1][SHORT-GI-80][RX-ANTENNA-PATTERN][TX-ANTENNA-PATTERN]
vht_oper_chwidth=1
vht_oper_centr_freq_seg0_idx=42    # Center frequency index for channel 36

# Security: WPA2 + WPA3 mixed mode
auth_algs=1
wpa=2
wpa_key_mgmt=WPA-PSK SAE       # WPA2 + WPA3 dual support
wpa_pairwise=CCMP
rsn_pairwise=CCMP
wpa_passphrase=YourPassword
```

### ⚠️ Most Common Mistake

If `ht_capab` includes capability flags that MT7612U doesn't actually support (especially when forcing certain HT40 configurations over USB 2.0), hostapd will crash silently with very unhelpful error messages. **Only use the verified flag combination above — do not copy settings from other chipsets like RTL8812AU.** (Source: [GitHub morrownr/USB-WiFi issue #2](https://github.com/morrownr/USB-WiFi/issues/2))

### Community Reviews

> "Alfa AWUS036ACM works very well with the Raspberry Pi hardware. I have tested the Alfa AWUS036ACM with many different computer systems and Linux distros. In my opinion, it is an outstanding USB WiFi adapter."
> — **morrownr**, maintainer of the most authoritative Linux USB WiFi community knowledge base on GitHub

> "This adapter can do monitor mode and packet injection perfectly. Very stable on Linux using native kernels, no need for compiling external drivers."
> — eBay user review

> "The ACM is a little bit more versatile and easier to set up for AP mode."
> — GitHub issue #2 discussion thread

---

## 4. AWUS036ACH (RTL8812AU) — Works, but With Trade-offs {#ach}

### Soft AP Status: ⚠️ Conditional Support

The RTL8812AU is ALFA's most iconic penetration testing chipset and a long-time favorite of the Kali Linux community. Its Soft AP functionality does work — basic hotspot creation is fine — but Realtek's out-of-kernel driver architecture imposes several persistent limitations:

### Known Limitations

1. **No WPA3 Support**: Although the RTL8812AU driver claims to support WPA3, multiple users have confirmed it doesn't actually work. **WPA2-PSK only.**
2. **No VIF Support**: Cannot run AP + Monitor mode on the same card simultaneously. If you need AP plus monitoring, you must use two separate adapters.
3. **Kali Linux 2025.x Driver Issues**: The latest aircrack-ng/rtl8812au driver on the newest Kali has compatibility problems — you need to roll back to a specific old commit (`63cf0b4`). On kernel 6.14+ with the in-kernel `rtw88_8812au` driver, round-2 GX10 testing passed both 2.4 GHz HT20 and 5 GHz 80 MHz AP & WPA3-SAE.
4. **High Power Draw**: Maximum ~800mA — on Raspberry Pi with multiple USB devices connected, this can cause system instability. Use a powered USB hub.

### hostapd Configuration (RTL8812AU)

```ini
# /etc/hostapd/hostapd.conf — AWUS036ACH (RTL8812AU)
# NOTE: Completely different capabilities from MT7612U!
ht_capab=[HT40+][HT40-][GF][SHORT-GI-20][SHORT-GI-40][TX-STBC][RX-STBC1]
vht_capab=[RXLDPC][SHORT-GI-80][TX-STBC-2BY1][RX-STBC-1][MAX-A-MPDU-LEN-EXP3][RX-ANTENNA-PATTERN][TX-ANTENNA-PATTERN]

# Security: WPA2 only, do NOT add WPA3
wpa=2
wpa_key_mgmt=WPA-PSK
wpa_pairwise=CCMP
```

### Installing the Driver (Kali Linux / Ubuntu / Debian)

```bash
sudo apt update && sudo apt install -y dkms git build-essential linux-headers-$(uname -r)
git clone https://github.com/aircrack-ng/rtl8812au
cd rtl8812au
# Kali 2025.x requires the older commit
git checkout 63cf0b4
make && sudo make install
sudo modprobe 88XXau
```

### Community Reviews

> "I can put an RTL8812AU (AWUS036AC) instead and use 'sudo service hostapd restart && sudo service dnsmasq restart' and worked just fine."
> — GitHub issue #2 user

> "RTL8812AU-based adapters—AP mode works, but you lose WPA3 and VIF support compared to MediaTek."
> — morrownr technical notes

### Verdict for ACH

If you already own an AWUS036ACH, it can serve as a Soft AP (basic hotspot function works). But if you haven't purchased yet and your primary goal is Soft AP, **get the ACM instead.**

---

## 5. AWUS036AXML / AWUS036AXM (MT7921AUN) — Proceed with Caution {#axml}

### Soft AP Status: ⚠️ Partial Support — Known Firmware/Driver Issues

The AWUS036AXML and AWUS036AXM are ALFA's WiFi 6E tri-band flagships, covering 2.4 GHz, 5 GHz, and the 6 GHz band (both AXML and AXM passed 6 GHz HE20 WPA3 AP in round-2 GX10 testing; 6 GHz HE80 AP starts, client not connected — unverified). Their in-kernel driver `mt7921u` has been in the kernel since version 5.18, with AP mode support officially added in 5.19. However, the MT7921AUN chip also integrates Bluetooth 5.2 — which became the #1 community headache in 2024–2025.

### AP Mode Kernel Version Milestones

| Mode | Minimum Kernel |
|------|---------------|
| Managed (normal WiFi) | 5.18+ |
| **AP Mode (Soft AP)** | **5.19+** |
| AP/VLAN | 5.19+ |
| P2P-GO (Wi-Fi Direct AP) | 6.4+ |

### Known Issues and Solutions

#### Issue 1: Bluetooth Interference Causing WiFi Crashes

On kernels 6.6+, changes to the BT subsystem cause sporadic WiFi crashes with mt7921u. Reproducibility varies by system environment. **The most effective workaround is to disable the btusb driver:**

```bash
echo "install btusb /bin/false" | sudo tee -a /etc/modprobe.d/local-dontload.conf
sudo reboot
```

#### Issue 2: Outdated Firmware

If the system's MediaTek firmware is too old, the adapter may not be recognized correctly. Install firmware from November 2024 or later:

```bash
# Check current firmware version
dmesg | grep "WM Firmware"
# Should show: Build Time: 20241106151045 or newer

# If outdated, download from kernel.org
sudo cp WIFI_MT7961_patch_mcu_1a_2_hdr.bin /lib/firmware/mediatek/
sudo cp WIFI_RAM_CODE_MT7961_1a.bin /lib/firmware/mediatek/
sudo reboot
```

#### Issue 3: hostapd Version Requirements

Some users report needing to compile hostapd from git for full WiFi 6 AP mode support. System package manager versions may be incomplete.

#### Issue 4: Tx Power Display Anomaly in AP Mode

`iw` shows only 3 dBm with no adjustment possible, but the chip actually has an internal amplifier — this is a kernel driver display issue, not a hardware limitation.

#### Issue 5: Monitor Mode Issues on Certain Kernel Versions

As of December 2025, kernel 6.18 and some earlier mt7921u driver versions have monitor mode problems.

### Community Review

> "I have Alfa AXML running as AP on a RPi3B ArchLinux ARM aarch64 host. It's the most stable mt7921 in my collection. I am running hostapd compiled from git though."
> — **fhteagle**, [GitHub issue #476](https://github.com/morrownr/USB-WiFi/issues/476)

### Verdict for AXML/AXM

Choose these if you need WiFi 6E's 6 GHz band and are willing to occasionally tweak settings. **For production environments requiring rock-solid Soft AP stability, choose ACM instead.**

---

## 6. AWUS036AX / AWUS036AXER (RTL8832BU) — Works for Soft AP on Kernel 6.17+ {#ax}

### Soft AP Status: ✅ Works on kernel 6.17+ (older kernels need the community DKMS driver)

In our tests on an ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17) with the in-kernel `rtw89_8852bu` driver, the AWUS036AX and AWUS036AXER (same chip, same driver) behave identically, and Soft AP works on both 2.4 GHz and 5 GHz.

**Test results (kernel 6.17):**

1. **AP mode**: 2.4 GHz (802.11n) and 5 GHz (VHT 80 MHz) both work
2. **VIF (STA + AP)**: works — a client connection and an AP interface run in parallel on the same channel
3. **WPA3-SAE AP**: round 2 verified both **2.4 GHz and 5 GHz (80 MHz)** WPA3-SAE AP
4. **Monitor / injection** (for authorized testing / owned networks only): strong monitor reception on 2.4 and 5 GHz; round-2 injection reached **30/30 (100%) on both 2.4 & 5 GHz** for both AX and AXER; end-to-end WPA `.22000` capture verified `(round 1)`
5. **Not supported**: IBSS, Mesh, active monitor

**Caveats:**

- **Kernel version is a prerequisite**: `rtw89_8852bu` is in the kernel from 6.17. Older kernels need the community DKMS driver (rtl8852bu), where monitor mode may be limited and VIF is not supported.
- **USB mode**: some units may enumerate in CD-ROM mode (`0bda:1a2b`) and need `usb_modeswitch -v 0bda -p 1a2b -K`; our test unit enumerated directly as a WLAN adapter.
- **Community cases**: Soft AP reports for this chipset are still fewer than for MT7612U and RTL8812AU.

> Yopitek test result (ASUS GX10, kernel 6.17): with the in-kernel driver, AWUS036AX / AWUS036AXER have strong monitor reception and working packet injection, so they are also usable for penetration testing. Limited monitor support applies only to older kernels using the community DKMS driver.
>
> Update: on GX10 / kernel 6.17 (round 2), AWUS036AXML AP and WPA3 (2.4G HE20, 5G HE80, 6G HE20) are verified, while monitor mode and packet injection remain **unverified on GX10 / kernel 6.17**. If you need verified injection (for authorized testing / owned networks only), use AWUS036ACH, EACS, ACS, ACHM, AX, or AXER (all 30/30 = 100% on both bands).

---

## 7. Platform Compatibility Matrix {#compat-matrix}

### AWUS036ACM (MT7612U)

| Platform | Soft AP | Notes |
|----------|---------|-------|
| Kali Linux 2022.x – 2025.x | ✅ | In-kernel, plug-and-play, kernel 5.x / 6.x |
| Ubuntu 22.04 / 24.04 | ✅ | In-kernel, zero config, use LTS |
| Debian 11 / 12 | ✅ | In-kernel, stable |
| Raspberry Pi 4 (RPi OS) | ✅ | Lowest power (400mA), long-term morrownr verification. Pi 4 USB 3.0 port preferred |
| Raspberry Pi 5 (RPi OS) | ✅ | Same driver as Pi 4, stable |

### AWUS036ACH (RTL8812AU)

| Platform | Soft AP | Notes |
|----------|---------|-------|
| Kali Linux 2022.x – 2025.x | ⚠️ | Needs external driver; 2025.x requires commit `63cf0b4`. Kernel 6.14+ in-kernel `rtw88_8812au` improves AP/WPA3 |
| Ubuntu 22.04 / 24.04 | ⚠️ | May need manual rtw88 or aircrack-ng driver installation |
| Debian 11 / 12 | ⚠️ | Same as above |
| Raspberry Pi 4 | ⚠️ | Works but high power (800mA); use powered USB hub |
| Raspberry Pi 5 | ⚠️ | Same; Pi 5 USB controller differences may affect behavior |

### AWUS036AXML / AWUS036AXM (MT7921AUN)

| Platform | Soft AP | Notes |
|----------|---------|-------|
| Kali Linux 2022.x (kernel 5.18+) | ✅ | Disable btusb, update firmware |
| Kali Linux 2024.x / 2025.x | ⚠️ | Kernel 6.11+ BT/WiFi conflict, unstable |
| Ubuntu 24.04 (kernel 6.8+) | ⚠️ | Issues reported late 2024 |
| Ubuntu 25.04 / CachyOS (kernel 6.14+) | ✅ | Plug-and-play, significant new-kernel improvement |
| Debian 12 | ⚠️ | Depends on kernel version |
| Raspberry Pi 4 / 5 | ⚠️ | Success cases exist but verify firmware + disable BT |

### AWUS036AX / AWUS036AXER (RTL8832BU)

| Platform | Soft AP | Notes |
|----------|---------|-------|
| Kali Linux | ✅ | In-kernel rtw89_8852bu on kernel 6.17+; older kernels need the community DKMS driver |
| Ubuntu / Debian | ✅ | Ubuntu 24.04 needs HWE kernel 6.17+ (GA 6.8 / HWE 6.14 need the community DKMS driver); Debian needs kernel 6.17+ |
| Raspberry Pi 4 / 5 | ⚠️ | Not tested on a Pi; kernels below 6.17 need the community DKMS driver |

---

## 8. Complete Soft AP Setup Guide (AWUS036ACM) {#setup-guide}

The following is a complete, step-by-step guide for setting up a 5GHz Soft AP with AWUS036ACM on Raspberry Pi 4.

### Step 1: Verify Adapter Detection and Driver

```bash
# Confirm the adapter is detected
lsusb | grep MediaTek
# Expected: Bus 001 Device 003: ID 0e8d:7612 MediaTek Inc. MT7612U

# Check driver loaded
dmesg | grep mt76
# Expected: mt76x2u 1-1.4:1.0 wlx00c0caXXXXXX: renamed from wlan0

# Confirm AP mode support
iw list | grep -A 10 "Supported interface modes"
# Check that output includes "* AP"
```

### Step 2: Install Required Packages

```bash
sudo apt update
sudo apt install -y hostapd dnsmasq iptables
```

### Step 3: Configure hostapd

Create `/etc/hostapd/hostapd.conf`:

```ini
interface=wlan0
driver=nl80211
ssid=Yupitek_AP
hw_mode=a                       # a=5GHz, g=2.4GHz
channel=36                      # UNII-1, non-DFS, safest choice
ieee80211n=1
ieee80211ac=1
wmm_enabled=1
country_code=TW

# HT/VHT settings (MT7612U specific)
ht_capab=[LDPC][HT40+][HT40-][GF][SHORT-GI-20][SHORT-GI-40][TX-STBC][RX-STBC1]
vht_capab=[RXLDPC][TX-STBC-2BY1][SHORT-GI-80][RX-ANTENNA-PATTERN][TX-ANTENNA-PATTERN]
vht_oper_chwidth=1
vht_oper_centr_freq_seg0_idx=42

# WPA2 + WPA3 mixed mode
wpa=2
wpa_passphrase=MySecurePassword123
wpa_key_mgmt=WPA-PSK SAE
wpa_pairwise=CCMP
rsn_pairwise=CCMP

auth_algs=1
macaddr_acl=0
ignore_broadcast_ssid=0
```

### Step 4: Configure dnsmasq (DHCP)

Create `/etc/dnsmasq.conf`:

```ini
interface=wlan0
dhcp-range=192.168.10.2,192.168.10.100,255.255.255.0,12h
dhcp-option=3,192.168.10.1
dhcp-option=6,8.8.8.8,8.8.4.4
```

### Step 5: Set Static IP and NAT

```bash
# Assign static IP to wlan0
sudo ip addr add 192.168.10.1/24 dev wlan0

# Enable IP forwarding
sudo sysctl net.ipv4.ip_forward=1

# Configure NAT (assuming eth0 is the upstream interface)
sudo iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
sudo iptables -A FORWARD -i wlan0 -o eth0 -j ACCEPT
sudo iptables -A FORWARD -i eth0 -o wlan0 -m state --state RELATED,ESTABLISHED -j ACCEPT

# Persist iptables rules
sudo apt install -y iptables-persistent
sudo netfilter-persistent save
```

### Step 6: Start Services

```bash
sudo systemctl unmask hostapd
sudo systemctl start hostapd
sudo systemctl start dnsmasq

# Check service status
sudo systemctl status hostapd
sudo systemctl status dnsmasq

# Enable auto-start on boot
sudo systemctl enable hostapd
sudo systemctl enable dnsmasq
```

Once complete, search for WiFi on your phone or laptop — you should see the `Yupitek_AP` SSID.

---

## 9. Common Troubleshooting {#troubleshooting}

### Q1: hostapd Crashes Immediately on Startup

**Symptom**: `sudo systemctl status hostapd` shows `exited` or `failed`

**Likely Cause**: `hostapd.conf` contains capability flags the chipset doesn't support

**Solution**: Remove excess flags. For MT7612U (ACM), the safest approach is to use the verified configuration from Section 3. **Do not copy ht_capab from other chipsets.**

---

### Q2: Clients Connect but Can't Reach the Internet

**Symptom**: WiFi connected, IP obtained, but `ping 8.8.8.8` gets no response

**Checklist**:

```bash
# 1. Check IP forwarding enabled
cat /proc/sys/net/ipv4/ip_forward
# Should output: 1

# 2. Check NAT rules exist
sudo iptables -t nat -L POSTROUTING -v
# Should see MASQUERADE rule

# 3. Confirm upstream interface is working
ping -I eth0 8.8.8.8
```

---

### Q3: 5GHz AP Not Visible or Unstable

**Possible Causes**:

1. **Using DFS channels (100–144)**: MT7612U / MT7610U lack DFS support — use UNII-1 channels (36–48)
2. **Insufficient transmit power**: Ensure antennas are properly tightened on RP-SMA connectors
3. **USB power insufficient** (Raspberry Pi): Use official 5A power supply or powered USB hub

---

### Q4: hostapd Keeps Restarting on Raspberry Pi

**Symptom**: `dmesg` shows frequent USB reset messages

**Likely Cause**: USB port power insufficient (especially with AWUS036ACH high-power chipset, max 800mA)

**Solution**:
- Use official Pi 5A power supply
- Use a powered USB hub
- Plug adapter into USB 3.0 port (Pi 4 only)

---

### Q5: AWUS036AXML/AXM WiFi Suddenly Drops or Won't Start

**Likely Cause**: Bluetooth subsystem interfering with WiFi (MT7921AUN has built-in BT 5.2)

**Solution**: Permanently disable Bluetooth driver

```bash
echo "install btusb /bin/false" | sudo tee -a /etc/modprobe.d/local-dontload.conf
sudo reboot
```

---

## 10. Technical Deep Dive: VIF, WPA3, DFS Channels {#technical}

### VIF (Virtual Interface): One Card, Multiple Roles

VIF (Virtual Interface) allows a single physical adapter to operate with multiple logical interfaces simultaneously. For example: one interface connects to the upstream router (managed mode) while another serves as an AP (master mode) for other devices.

Three common scenarios:

| Scenario | VIF Required? | Best Adapter |
|----------|--------------|--------------|
| Basic NAT routing (eth0 upstream + wlan AP) | ❌ No | Any AP-capable adapter |
| Wireless bridging (WiFi receive + WiFi AP simultaneously) | ✅ Yes | ACM (MT7612U) |
| Monitor + AP simultaneously (security research / Rogue AP) | ✅ Yes | ACM (MT7612U) |

**VIF Practical Example (MT7612U):**

```bash
# Create an additional AP virtual interface alongside existing wlan1
sudo iw phy phy1 interface add ap0 type __ap
sudo ip link set ap0 up
# Now wlan1 can connect upstream while ap0 runs hostapd
```

Only MediaTek in-kernel drivers (mt76x2u, mt7921u) fully support VIF. Realtek out-of-kernel drivers essentially lack this capability — if you need AP + Monitor simultaneously, you must use two separate adapters.

---

### WPA3 Support Comparison

| Chipset | Corresponding Model | WPA2 | WPA3 |
|---------|-------------------|------|------|
| MT7612U | AWUS036ACM | ✅ | ✅ Native SAE support |
| MT7921AUN | AWUS036AXML / AXM | ✅ | ✅ Native SAE support |
| RTL8812AU | AWUS036ACH | ✅ | ❌ Claims support but doesn't work |
| RTL8832BU | AWUS036AX / AXER | ✅ | ✅ Tested on kernel 6.17 (`sae_pwe=0`, MFP on) |

---

### 5GHz Soft AP Channel Selection: Avoid DFS

DFS (Dynamic Frequency Selection) channels (ch100–ch140) require kernel-level radar detection. MT7612U and similar chipsets lack DFS support. For 5GHz AP mode, choose:

| Band | Recommended Channels | Reason |
|------|---------------------|--------|
| **UNII-1** | **36, 40, 44, 48** | All chipsets supported; safest choice |
| UNII-2 (DFS) | 52–144 | Most unsupported; not recommended |
| UNII-3 | 149–165 | Partial support (region-dependent) |

---

## 11. Real-World Community Cases {#real-cases}

### Case 1: RPi4B + AWUS036ACM = Long-Term Stable Home 5GHz AP

**Source**: morrownr/7612u GitHub knowledge base
**Scenario**: morrownr long-term uses RPi4B + AWUS036ACM as a home 5GHz AP, paired with Pi's built-in 2.4GHz for dual-band service
**Result**: Long-term stable operation, no restarts needed, rated "outstanding"
**Configuration**: hostapd + dnsmasq + iptables NAT

### Case 2: RPi3B+ + ACM — Initial Crash, Fixed

**Source**: [GitHub morrownr/USB-WiFi issue #2](https://github.com/morrownr/USB-WiFi/issues/2)
**Problem**: hostapd crashed when run over USB 2.0 on RPi3B+
**Root Cause**: `ht_capab` contained HT40 flags unsupported under USB 2.0 bandwidth limits
**Solution**: Removed excess flags; successfully launched on Kali Linux

### Case 3: Pi PwnBox + AWUS036ACH = Red Team Rogue AP

**Source**: GitHub koutto/pi-pwnbox-rogueap
**Scenario**: RPi3B+ Rogue AP platform: one RTL8812AU (AWUS036ACH) for AP, another RT3070 (AWUS036NEH) for packet injection attacks
**Key Finding**: Because RTL8812AU lacks VIF, two separate adapters were required (unlike ACM which handles both on a single card)

### Case 4: AWUS036AXML Stable AP on RPi3B ArchLinux ARM

**Source**: [GitHub issue #476](https://github.com/morrownr/USB-WiFi/issues/476)
**Scenario**: User successfully ran AWUS036AXML in AP mode on RPi3B ArchLinux aarch64
**Quote**: "It's the most stable mt7921 in my collection."
**Key Requirements**: hostapd compiled from git + btusb disabled

### Case 5: AWUS036ACHM (MT7610U, Discontinued) Full-Speed AP on Pi4

**Source**: [GitHub Discussion #31](https://github.com/morrownr/USB-WiFi/discussions/31)
**Problem**: Initial config only achieved 65 Mbps link speed, far below AC 5GHz full speed
**Solution**: Added correct `vht_oper_chwidth=1` and `vht_oper_centr_freq_seg0_idx`; achieved 433 Mbps link rate
**Relevance for ACM**: The same VHT parameter configuration is critical for MT7612U (ACM) as well

---

## 12. Purchase Recommendations & Final Verdict {#recommendations}

### Quick Decision Matrix

| Rating | Model | Best For | One-Liner |
|--------|-------|----------|-----------|
| 🥇 **Top Pick** | **AWUS036ACM** | Everyone, especially first-time Soft AP builders | All-platform stable, zero hassle |
| 🥈 Usable | AWUS036ACH | Users who already own this model | Needs driver, no WPA3 |
| 🥉 Advanced | AWUS036AXML | Users needing WiFi 6E willing to tinker | 6GHz advantage, manual fixes needed |
| ✅ Works on kernel 6.17+ | AWUS036AX / AXER | Wi-Fi 6 AP; monitor and injection also work | In-kernel driver; round 2 verified 2.4 & 5 GHz (80 MHz) AP & WPA3, plus VIF `(round 1)` |

### 🎯 Decision Guide

- **Need a stable Soft AP on Kali / Ubuntu / Debian / Raspberry Pi 4 or 5?**
  → Get the **AWUS036ACM**, no contest.

- **Already own an AWUS036ACH and want to try Soft AP?**
  → It works, but only WPA2, and you'll need to install the driver. If you accept those limits, go ahead.

- **Need WiFi 6E (6 GHz band) and willing to configure things?**
  → AWUS036AXML — remember to disable the BT driver and verify kernel ≥ 6.6 LTS.

- **Primary purpose is Soft AP, not penetration testing?**
  → AWUS036ACM is the only choice with extensive community verification across all platforms.

---

### Conclusion

The core factor in building a Soft AP isn't WiFi speed or antenna count — **it's the chipset driver's AP mode support.**

Among all ALFA products we investigated, **AWUS036ACM (MT7612U)** is the only adapter that simultaneously satisfies: in-kernel driver, native WPA3, VIF virtual interfaces, low power draw, and cross-platform stability. It is the gold standard for Soft AP.

AWUS036ACH (RTL8812AU) works if you accept the limitations. AWUS036AXML/AXM (MT7921AUN) has great potential but the driver maturity is still a work in progress. AWUS036AX/AXER (RTL8832BU) work well on kernel 6.17+ with the in-kernel driver (AP, VIF and WPA3 tested); older kernels need the community DKMS driver.

**If this is your first time setting up a Soft AP on Raspberry Pi or Kali Linux — choose ACM. You won't regret it.**

---

### Purchase Links

- [AWUS036ACM — Soft AP Top Pick](/en/products/alfa/awus036acm/)
- [AWUS036ACH — Classic Pentesting Adapter](/en/products/alfa/awus036ach/)
- [AWUS036AXML — WiFi 6E Tri-Band Flagship](/en/products/alfa/awus036axml/)
- [ALFA Network Full Product Line](/en/products/alfa/)

### Further Reading

- [AWUS036ACH vs AWUS036ACM: Full Chipset Driver Comparison](/en/blog/awus036ach-vs-awus036acm/)
- [AWUS036ACM IBSS & Mesh on Raspberry Pi](/en/blog/)
- [morrownr/USB-WiFi — The Authoritative Linux USB WiFi Knowledge Base](https://github.com/morrownr/USB-WiFi) (4,100+ stars)
- [morrownr/7612u — MT7612U Reference (incl. RPi4B Bridged AP Tutorial)](https://github.com/morrownr/7612u)
- [DeepWiki — morrownr/USB-WiFi Auto-Curated Knowledge Base](https://deepwiki.com/morrownr/USB-WiFi)

---

### 📚 Data Sources

This article aggregates information from:
- **morrownr/USB-WiFi** GitHub knowledge base (4,100+ stars) with complete iw_list records
- **morrownr/7612u** — MT7612U Bridged AP on RPi4B tutorial
- **GitHub issue tracker** — issue #2 (ACM AP config), #476 (AXML AP testing), Discussion #31 (ACHM full-speed AP)
- **koutto/pi-pwnbox-rogueap** — Alfa adapter RogueAP implementation case
- **Rokland** authorized retailer Linux support pages
- **Lab401** technical reviews and 2025 pentesting best-pick reports
- **Raspberry Pi Official Forum** — Pi 4/5 USB WiFi compatibility discussions
- **Yopitek existing blog** — ACM China Install Guide, AXML WiFi 6E Review, Kali Linux 2026 best adapters

---

{{< faq >}}

> **Tags**: #ALFANetwork #SoftAP #WiFiHotspot #hostapd #KaliLinux #Ubuntu #Debian #RaspberryPi #AWUS036ACM #AWUS036ACH #AWUS036AXML #MT7612U #RTL8812AU #MT7921AUN #Yopitek
>
> **Author**: Yopitek Ltd — ALFA Network Authorized Distributor Taiwan
>
> **Disclaimer**: Research data current as of May 2026. Linux kernels and distributions continue to evolve; driver support may change with new versions. Verify target platform kernel version and driver compatibility before deployment.
>
> **Technical Support**: For Soft AP setup issues, contact Yopitek Taiwan technical support. Product inquiries: [yupitek.com](https://yupitek.com/en/).

## References

1. [morrownr/USB-WiFi GitHub Knowledge Base](https://github.com/morrownr/USB-WiFi)
2. [hostapd Official Documentation](https://w1.fi/cgit/hostap/)
3. [Linux Wireless mt76 Driver](https://wireless.wiki.kernel.org/en/users/Drivers/mt76)
4. [Raspberry Pi Official Documentation](https://www.raspberrypi.com/documentation/)
5. [Kali Linux Official Documentation](https://www.kali.org/docs/)
