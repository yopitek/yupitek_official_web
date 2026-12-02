---
title: "ALFA Network 無線網卡完整比較"
description: "ALFA Network 9 款 USB 無線網卡完整規格比較：晶片、Linux 驅動、Monitor／Injection／AP／WPA3 AP 能力，含 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17）第二輪實測結果。"
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

下表彙整 ALFA Network 9 款 USB 無線網卡的完整規格，Monitor、Injection、AP、WPA3 AP 與端到端 handshake 欄位均為 Yopitek 於 ASUS GX10（Ubuntu 24.04 LTS / ARM64 / kernel 6.17）自有設備與自有辦公室 Wi-Fi 的實測結果，非規格書推測。監聽模式、封包注入與交握擷取僅限授權測試／自有網路使用。

## 完整規格比較

手機請左右滑動表格；點型號可前往產品頁。

| 型號 | Wi-Fi 世代 | 晶片 | 頻段 | 最高速率 | USB 介面 | 天線 | MIMO | Monitor 模式 | 封包注入 | 端到端 handshake（GX10 實測） | Linux 驅動 | 驅動類型 | AP 模式 | WPA3 AP | 最大功耗 | 藍牙 | 適合用途 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/zh-tw/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2（實測 5000M） | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | 核心內建 ≥5.18 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G HE80、6G HE20；6G HE80：AP 可啟動，用戶端未連上（未驗證）） | ✅ 2.4 / 5 / 6 GHz（2.4G HE20、5G HE80、6G HE20 皆實測 WPA3 + HE） | 2.7 W | BT 5.2 | Wi-Fi 6E＋Linux＋USB-C |
| [AWUS036AXM](/zh-tw/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L（USB 3 未驗證；經 USB 2.0 OTG 線測試） | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | 核心內建 ≥5.18 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz、6G HE20；6G HE80：AP 可啟動，用戶端未連上（未驗證）） | ✅ 2.4 / 5 / 6 GHz（僅 6 GHz HE20 證實 WPA3 + HE） | 2.7 W | BT 5.2 | Wi-Fi 6E＋雙天線 |
| [AWUS036AX](/zh-tw/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1（USB 3 未驗證；經 USB 2.0 OTG 線測試） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥6.17 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz、HE） | ✅ 2.4 & 5 GHz（含 WPA3 + HE） | 3.6 W | — | Wi-Fi 6＋AP 熱點 |
| [AWUS036AXER](/zh-tw/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2（USB 3 未驗證；經 USB 2.0 OTG 線測試） | 內建天線 | 2×2 MIMO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥6.17 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20/HE、5G 80 MHz；5 GHz HE 用戶端未驗證） | ✅ 2.4 & 5 GHz（5G 80 MHz） | 0.8 A @ 5 V | — | 輕巧隨身型 |
| [AWUS036ACH](/zh-tw/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0（實測 5000M，USB-C 直插） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥6.14 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | Kali Linux 首選 |
| [AWUS036ACM](/zh-tw/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0（USB 3 未驗證；經 A 轉 C 轉接線測試） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 為 73% / 90%） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥4.19 | 核心內建（免安裝） | ✅ 原生支援（5G 80 MHz；2.4G 僅 WPA3，WPA2 用戶端未連上） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | Linux 免驅動 |
| [AWUS036ACHM](/zh-tw/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥4.19 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | 輕巧 AC600，Linux 免驅動 |
| [AWUS036ACS](/zh-tw/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥6.14 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | 平價資安測試 |
| [AWUS036EACS](/zh-tw/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | — | USB 2.0 nano | 內建 2dBi | 1×1 SISO | ✅ 支援 | ✅ 支援（2.4 & 5 GHz 均 30/30） | ✅ 端到端（.22000）（第一輪） | 核心內建 ≥6.2 | 核心內建（免安裝） | ✅ 原生支援（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | BT 4.2 | Windows 家用 Wi-Fi＋藍牙 |

## 依用途快速選型

**🔴 Kali Linux / Pentesting** — 推薦: AWUS036ACH

RTL8812AU — Kali 上成熟的監聽模式與封包注入（僅限授權測試／自有網路）；GX10（kernel 6.17）2.4 & 5 GHz 注入皆為 30/30（100%），USB-C 直插實測 5000M。核心內建 rtw88_8812au 自 6.14 起支援。提示：較舊核心請使用固定於穩定 commit 63cf0b4 的 aircrack-ng DKMS 驅動。

**🔵 WiFi 6E (Tri-Band) Power User** — 推薦: AWUS036AXML or AWUS036AXM

MT7921AUN — Linux 核心自 5.18 起內建驅動，AXML 與 AXM 皆實測 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上（未驗證）），支援 Bluetooth 5.2。WPA3 + HE：AXML 在 2.4 / 5 / 6 GHz 三頻皆有實測（USB-C 實測 5000M）；AXM 僅 6 GHz HE20 證實 WPA3 + HE（USB 3 未驗證；經 USB 2.0 OTG 線測試）。注意：監聽與封包注入在 GX10 / kernel 6.17 上未驗證。

**🌐 Soft-AP / Hotspot Emulation** — 推薦: AWUS036ACM

MT7612U — 自 4.19 起核心內建驅動，支援原生 hostapd AP 模式（GX10 實測 5 GHz 80 MHz 與 2.4 GHz WPA3；2.4 GHz WPA2 用戶端未連上；僅限授權測試／自有網路）。

**🟢 Linux Daily Driver (Plug & Play)** — 推薦: AWUS036ACM

MT7612U — in-kernel since kernel 4.19, zero driver setup on Ubuntu / Debian / Fedora. Most hassle-free Linux experience.

**🟣 Raspberry Pi / Embedded** — 推薦: AWUS036ACM

低功耗搭配核心內建驅動，適合 Raspberry Pi 使用。注意：較高功耗機型（如 AX 最高 3.6 W、AXER 最高 0.8 A @ 5 V）可能需要外接供電的 USB 集線器，以避免 Pi 電壓下降與連線重置。

**🟡 Budget / Beginner Security** — 推薦: AWUS036ACS

RTL8811AU — 平價 USB 2.0 入門款，支援監聽模式與 2.4 & 5 GHz 30/30 封包注入（僅限授權測試／自有網路），以及 5 GHz 80 MHz 與 WPA3 AP。核心內建 rtw88_8821au 自 6.14 起支援。

**⚡ Compact Travel Adapter** — 推薦: AWUS036AXER

輕巧機身搭配內建天線，僅重 10.5g。Wi-Fi 6（1800 Mbps）、USB-A。適合商務差旅，以 Windows 使用為主。

**🏠 Windows Home User + Bluetooth** — 推薦: AWUS036EACS

RTL8821CU — dual-mode WiFi 5 + Bluetooth 4.2 combo. Nano form factor. Best for desktops needing quick wireless + BT without PCIe slot.

**🍎 macOS Compatibility** — 推薦: AWUS036ACH or AWUS036AXML

ACH has good macOS support via third-party driver. AXML's MT7921AUN has community macOS support. Always verify macOS version compatibility. Intel Macs have better driver legacy support than M-series.

## 依平台／作業系統快速選型

| 平台／作業系統 | 首選 | 次選 | 說明 |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = 監聽模式與 2.4 & 5 GHz 30/30 封包注入（僅限授權測試／自有網路）；ACM = 核心自 4.19 起內建驅動。虛擬機使用時請設定為 USB 3.0（xHCI）控制器以避免斷線。 |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U in-kernel since 4.19; MT7921AUN since 5.18 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | Low power + in-kernel driver; no manual compile needed. Recommends powered USB hub for high-power cards to avoid resets. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | WiFi 6 performance; EACS adds Bluetooth combo |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | Third-party drivers available; verify macOS version. Intel Macs have legacy drivers; Apple Silicon (M1/M2/M3) has restricted experimental support. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU & RTL8811AU have NetHunter support; OTG adapter & custom kernel compilation required. |

---

實測平台：ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia（第二輪：2026-11-23–2026-12-02；端到端 .22000 handshake 為第一輪實測）。監聽與封包注入僅限授權測試／自有網路。完整逐卡報告請見[部落格](/zh-tw/blog/)。
