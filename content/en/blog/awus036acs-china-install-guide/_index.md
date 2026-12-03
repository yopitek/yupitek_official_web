---
title: "ALFA AWUS036ACS Driver Install Guide for China: Kali Linux, Ubuntu, Debian & Raspberry Pi"
description: "Step-by-step guide to install ALFA AWUS036ACS drivers in China using domestic mirrors. RTL8811AU DKMS driver, full monitor mode and packet injection. Covers Kali Linux, Ubuntu 22/24, Debian, and Raspberry Pi."
date: 2026-04-24
author: "benny-lai"
lastmod: 2026-12-02
faq:
  - question: "What chipset does AWUS036ACS use? Is it the same as AWUS036ACH?"
    answer: "It uses the Realtek RTL8811AU chipset. Driver support depends on your kernel: Linux kernel 6.14+ (e.g. Ubuntu 24.04 HWE / kernel 6.17) ships the built-in rtw88_8821au driver, so it works plug-and-play with no DKMS. Only on older kernels (below 6.14) do you need the community 8821au driver (morrownr/8821au-20210708, module name `8821au`). It does not share the RTL8812AU driver. Check your kernel with uname -r."
  - question: "Does AWUS036ACS support monitor mode?"
    answer: "Yes. RTL8811AU fully supports monitor mode and packet injection, making it a budget-friendly choice for security research (round-2 testing measured 30/30 = 100% injection on both 2.4 GHz and 5 GHz under the built-in rtw88_8821au driver on kernel 6.17, with an end-to-end WPA .22000 capture in round 1). Only on networks you own or are authorized to test."
  - question: "Do I need a VPN to install AWUS036ACS in China?"
    answer: "Not necessarily. Clone the driver from the verified GitHub repository (morrownr/8821au-20210708); if GitHub is slow, use a proxy or mirror you trust. Build tools can still be installed from domestic mirrors."
  - question: "What is the USB ID of AWUS036ACS?"
    answer: "The Realtek RTL8811AU USB ID is 0bda:0811. Confirm with lsusb."
  - question: "What is the Kali Linux command to install AWUS036ACS drivers?"
    answer: "Check your kernel first with uname -r. Kernel 6.14+ already ships the built-in rtw88_8821au driver, so it works plug-and-play with no install needed. Only on older kernels do you install build tools, clone the 8821au driver (morrownr/8821au-20210708 on GitHub), and run sudo sh install-driver.sh. The apt package realtek-rtl88xxau-dkms is the RTL8812AU driver, not for this adapter."
draft: false
showBreadcrumbs: true
showTableOfContents: true
slug: "awus036acs-china-install-guide"
tags: ["alfa", "awus036acs", "kali-linux", "ubuntu", "driver", "china", "monitor-mode", "rtl8811au"]
categories: ["Driver Guides"]
series: ["alfa-china-install-guide"]
series_order: 3
related_product: "/en/products/alfa/awus036acs/"
featureimage: "/images/blog/awus036acs-china-install-guide.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
---

The AWUS036ACS is ALFA's compact dual-band security research adapter. Its RTL8811AU chip supports full monitor mode and packet injection on Kali Linux. On **Linux kernel 6.14+** (e.g. Ubuntu 24.04 HWE / kernel 6.17) the kernel already ships the built-in rtw88_8821au driver, so it works plug-and-play with no DKMS. Only on **older kernels** (below 6.14) do you need to compile the community 8821au driver from source. In China GitHub can be slow, so for that case this guide installs build tools from domestic mirrors and clones the driver from the verified GitHub repository; if GitHub is slow, use a proxy or mirror you trust.

> **Check your kernel first:** Run `uname -r`. Kernel 6.14+ (e.g. Ubuntu 24.04 HWE / kernel 6.17) ships the built-in rtw88_8821au driver — plug-and-play, no DKMS, with monitor mode and round-2 injection at 30/30 (100%) on both 2.4 & 5 GHz (plus end-to-end WPA .22000 in round 1). The compile-and-install steps below are only needed on older kernels (below 6.14). Only on networks you own or are authorized to test.

{{< tldr >}}
AWUS036ACS uses the RTL8811AU chipset. Kernel 6.14+ (including Ubuntu 24.04 HWE / kernel 6.17) ships the built-in rtw88_8821au driver — no DKMS, plug-and-play, with monitor mode and round-2 injection at 30/30 (100%) on both 2.4 & 5 GHz (plus end-to-end WPA .22000 in round 1). Only on older kernels do you build the community 8821au DKMS driver with install-driver.sh from the GitHub repository morrownr/8821au-20210708.
{{< /tldr >}}

Make sure you have these ready:






## Before You Start

Make sure you have these ready:

1. **ALFA AWUS036ACS** adapter
2. USB cable (USB-A 2.0, the one in the box works fine)
3. Active internet connection to reach domestic mirrors

Plug in the adapter, then confirm your system sees it:

```bash
lsusb
```

Look for this in the output:

```
Bus 001 Device 003: ID 0bda:0811 Realtek Semiconductor Corp.
```

If you see `0bda:0811`, the adapter is detected. Move to your OS section below.

## Choose Your Operating System

- [Kali Linux](#kali-linux)
- [Ubuntu 22.04 / 24.04](#ubuntu-2204--2404)
- [Debian](#debian)
- [Raspberry Pi 4B / 5](#raspberry-pi-4b--5)

Already installed? Skip to:

- [Enable Monitor Mode](#enable-monitor-mode)
- [Test Packet Injection](#test-packet-injection)
- [VM USB Passthrough](#virtual-machine-usb-passthrough)

---

## Kali Linux

### Step 1: Switch to China Mirror

```bash
sudo nano /etc/apt/sources.list
```

Delete whatever is there, then paste:

```
deb http://mirrors.ustc.edu.cn/kali kali-rolling main contrib non-free non-free-firmware
```

Save with **Ctrl+O**, Enter, then Ctrl+X. Refresh:

```bash
sudo apt update
```

> **Backup mirror:** `deb https://mirrors.tuna.tsinghua.edu.cn/kali kali-rolling main contrib non-free non-free-firmware`

---

### Step 2: Install Build Dependencies

```bash
sudo apt install -y build-essential dkms bc iw git linux-headers-$(uname -r)
```

---

### Step 3: Clone Driver from GitHub

```bash
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
```

> **NOTE:** The maintained upstream driver is [morrownr/8821au-20210708](https://github.com/morrownr/8821au-20210708). If GitHub is slow, use a proxy or mirror you trust. You can also download archives from [files.alfa.com.tw](https://files.alfa.com.tw).

---

### Step 4: Compile and Install

```bash
sudo ./install-driver.sh
sudo reboot
```

After reboot, verify the driver loaded.

```bash
lsmod | grep 8821au
```

You should see an `8821au` module listed. Then confirm the interface appeared.

```bash
iwconfig
```

Look for `wlan0` or `wlan1`.

---

### Step 5: Enable Monitor Mode {#enable-monitor-mode}

```bash
sudo airmon-ng check kill
sudo airmon-ng start wlan1
```

Confirm with `iwconfig` — look for `wlan1mon` with `Mode:Monitor`.

---

### Step 6: Test Packet Injection {#test-packet-injection}

```bash
sudo aireplay-ng --test wlan1mon
```

```
Trying broadcast probe requests...
Injection is working!
Found 1 AP
```

---

## Ubuntu 22.04 / 24.04

### Step 1: Switch to China Mirror

#### Ubuntu 24.04 (Noble)

```bash
sudo nano /etc/apt/sources.list.d/ubuntu.sources
```

Delete everything and paste:

```
Types: deb
URIs: http://mirrors.aliyun.com/ubuntu/
Suites: noble noble-updates noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

#### Ubuntu 22.04 (Jammy)

```bash
sudo nano /etc/apt/sources.list
```

Replace all lines with:

```
deb http://mirrors.aliyun.com/ubuntu/ jammy main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ jammy-updates main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ jammy-security main restricted universe multiverse
```

```bash
sudo apt update
```

---

### Step 2: Install Build Dependencies

```bash
sudo apt install -y build-essential dkms git linux-headers-$(uname -r)
```

---

### Step 3: Clone and Install Driver from GitHub

```bash
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
sudo ./install-driver.sh
sudo reboot
```

---

### Step 4: Enable Monitor Mode

```bash
sudo airmon-ng check kill
sudo airmon-ng start wlan1
```

---

### Step 5: Test Packet Injection

```bash
sudo aireplay-ng --test wlan1mon
```

---

## Debian

### Step 1: Switch to China Mirror

```bash
sudo nano /etc/apt/sources.list
```

Paste (Debian 12 Bookworm):

```
deb https://mirrors.tuna.tsinghua.edu.cn/debian/ bookworm main contrib non-free non-free-firmware
deb https://mirrors.tuna.tsinghua.edu.cn/debian/ bookworm-updates main contrib non-free non-free-firmware
deb https://mirrors.tuna.tsinghua.edu.cn/debian-security bookworm-security main contrib non-free non-free-firmware
```

```bash
sudo apt update
```

### Step 2: Install Build Dependencies

```bash
sudo apt install -y git build-essential dkms linux-headers-$(uname -r)
```

### Step 3: Clone and Install

```bash
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
sudo ./install-driver.sh
sudo reboot
```

### Step 4: Enable Monitor Mode

```bash
sudo airmon-ng check kill
sudo airmon-ng start wlan1
```

Confirm: `iwconfig` → look for `wlan1mon` with `Mode:Monitor`.

### Step 5: Test Packet Injection

```bash
sudo aireplay-ng --test wlan1mon
```

---

## Raspberry Pi 4B / 5

### Step 1: Download and Flash Kali ARM64

Official: https://www.kali.org/get-kali/#kali-arm — pick Raspberry Pi 4/5 64-bit.

China mirror: https://repo.huaweicloud.com/kali-images/

```bash
lsblk
sudo dd if=kali-linux-2025.1-raspberry-pi-arm64.img of=/dev/sdX bs=4M status=progress conv=fsync
sync
```

Default credentials: **kali / kali**.

### Step 2: Switch to China Mirror

```bash
sudo nano /etc/apt/sources.list
```

```
deb http://mirrors.ustc.edu.cn/kali kali-rolling main contrib non-free non-free-firmware
```

```bash
sudo apt update && sudo apt full-upgrade -y
sudo reboot
```

### Step 3: Install Build Dependencies

```bash
sudo apt install -y git bc dkms build-essential raspberrypi-kernel-headers
```

### Step 4: Clone and Install Driver

```bash
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
sudo ./install-driver.sh
sudo reboot
```

### Step 5: Enable Monitor Mode

On a Pi with built-in Wi-Fi, AWUS036ACS appears as `wlan1`.

```bash
sudo airmon-ng check kill
sudo airmon-ng start wlan1
```

### Step 6: Test Packet Injection

```bash
sudo aireplay-ng --test wlan1mon
```

---

## Virtual Machine USB Passthrough {#virtual-machine-usb-passthrough}

### VirtualBox

1. Power off the VM → **Settings → USB** → Enable **USB 2.0 Controller**.
2. Click **+** → Select: **Realtek** (ID: 0bda:0811).
3. Start the VM. Run `lsusb` to confirm `0bda:0811`, then follow Kali steps above.

### VMware Fusion / Workstation

1. **Virtual Machine → USB & Bluetooth** → Find **Realtek 8811AU** → **Connect**.
2. Run `lsusb` to confirm, then follow Kali steps above.

---

{{< faq >}}

## Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| `lsusb` doesn't show 0bda:0811 | Adapter not powered or bad cable | Try different USB port |
| `install-driver.sh` fails | Missing headers | Run `sudo apt install linux-headers-$(uname -r)` |
| GitHub clone fails or is slow | Network issue | Use a proxy or mirror you trust |
| `airmon-ng start` fails | NetworkManager running | Run `sudo airmon-ng check kill` first |
| No traffic in monitor mode | Wrong channel | Set channel: `iwconfig wlan1mon channel 6` |
| Injection "No Answer" | AP too far | Move closer. Use `wlan1mon`, not `wlan1`. |

> **Note on VIF:** The RTL8811AU driver does not support Virtual Interfaces (VIF). Concurrent monitor + managed mode is not available on this adapter.

## China Mirror Reference

| Resource | URL | Use for |
|----------|-----|---------|
| Alfa official drivers | [files.alfa.com.tw](https://files.alfa.com.tw) | Driver packages |
| Alfa documentation | [wiki.alfa.com.tw](https://wiki.alfa.com.tw) | Product manuals |
| 8821au driver (GitHub) | [github.com/morrownr/8821au-20210708](https://github.com/morrownr/8821au-20210708) | RTL8811AU driver |
| 清华大学镜像 (Tsinghua University mirror) | [mirrors.tuna.tsinghua.edu.cn](https://mirrors.tuna.tsinghua.edu.cn) | Kali / Debian / Ubuntu |
| 阿里云镜像 (Aliyun mirror) | [mirrors.aliyun.com](https://mirrors.aliyun.com) | Ubuntu (recommended) |
| 中科大镜像 (USTC mirror) | [mirrors.ustc.edu.cn](https://mirrors.ustc.edu.cn) | Kali (recommended) |
| 华为云镜像 (Huawei Cloud mirror) | [repo.huaweicloud.com](https://repo.huaweicloud.com) | Kali ARM images |

## More Alfa Adapter Guides for China

- [AWUS036ACH China Install Guide](/en/blog/awus036ach-china-install-guide/) — RTL8812AU, high power
- [AWUS036ACM China Install Guide](/en/blog/awus036acm-china-install-guide/) — MT7612U, full VIF
- AWUS036ACS ← you are here
- [AWUS036AX China Install Guide](/en/blog/awus036ax-china-install-guide/) — RTL8832BU, WiFi 6
- [AWUS036AXER China Install Guide](/en/blog/awus036axer-china-install-guide/) — RTL8832BU, nano
- [AWUS036AXM China Install Guide](/en/blog/awus036axm-china-install-guide/) — MT7921AUN, L-shape
- [AWUS036AXML China Install Guide](/en/blog/awus036axml-china-install-guide/) — MT7921AUN, WiFi 6E
- [AWUS036EACS China Install Guide](/en/blog/awus036eacs-china-install-guide/) — RTL8821CU, Windows

Questions? Leave a comment below or contact us at [yupitek.com](https://yupitek.com/en/contact/).

## References

1. [aircrack-ng Official Documentation](https://www.aircrack-ng.org/)
2. [ALFA Network Official Website](https://www.alfa.com.tw/)
3. [Kali Linux Official Documentation](https://www.kali.org/docs/)
4. [GitHub: morrownr/8821au-20210708](https://github.com/morrownr/8821au-20210708)
