---
title: "ALFA WiFi 網路卡購買指南 2026：哪款機型最適合你？"
description: "2026 年完整 ALFA Network USB WiFi 網路卡購買指南。比較 AWUS036ACH、ACM、ACS、AX、AXER、AXM、AXML、EACS 的驅動支援、監聽模式、作業系統相容性與價格。"
date: 2026-03-24
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["alfa-network", "wifi-adapter", "buyer-guide", "kali-linux", "penetration-testing", "monitor-mode"]
featureimage: "/images/blog/alfa-wifi-adapter-buyer-guide-2026.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
author: "benny-lai"
lastmod: 2026-12-02
faq:
  - question: "ALFA 網路卡選購標準是什麼？"
    answer: "選購標準包含晶片組驅動成熟度、作業系統相容性、Monitor Mode 支援與發射功率，RTL8812AU 驅動最成熟穩定。"
  - question: "哪些 ALFA 網路卡支援 Monitor Mode？"
    answer: "ACH、ACM、ACHM、ACS、AX、AXER 與 EACS 在 GX10 / kernel 6.17 實測皆支援監聽模式與封包注入（僅限授權測試／自有網路；其中 ACH、ACHM、ACS、AX、AXER、EACS 兩頻皆達 30/30＝100%，ACM 為 73%／90%）。AXM 與 AXML（MT7921AUN）支援 AP 與 WPA3（含 6 GHz HE20；6 GHz HE80：AP 可啟動，用戶端未連上／未驗證），其監聽模式與封包注入在 GX10 / kernel 6.17 上未驗證。"
  - question: "WiFi 6E/6 網路卡有必要嗎？"
    answer: "若審計範圍含 6 GHz 頻段則有必要。AXML 支援三頻 AX3000，需 Linux 核心 ≥ 5.18 與 firmware-misc-nonfree。"
  - question: "RTL8812AU 和 MT7612U 驅動安裝差異？"
    answer: "RTL8812AU 需 DKMS 編譯安裝，核心更新後需重建；MT7612U 自核心 4.19 起內建主線，隨插即用免編譯。"
  - question: "2026 年最推薦的 ALFA 網路卡是哪款？"
    answer: "紅隊首選 AWUS036ACH（500mW 雙天線），平價首選 AWUS036ACM，企業 6E 首選 AWUS036AXML。"
---

2026 年最推薦的 ALFA 無線網路卡是 AWUS036ACH。它具備 500 mW 發射功率、雙天線 MIMO 與 RTL8812AU 驅動，覆蓋紅隊作戰與企業審計多數場景，是安全專業人員部署最廣的單款網路卡。

{{< tldr >}}
AWUS036ACH 是 2026 年紅隊首選：500 mW 雙天線 AC1200，RTL8812AU 驅動最成熟。平價選 AWUS036ACM，企業 6E 選 AWUS036AXML（AX3000 三頻）。
{{< /tldr >}}

本指南專為網路安全工程師、企業 IT 專業人員及紅隊成員而撰寫，協助你在 2026 年選出最適合的 ALFA Network USB WiFi 網路卡。我們完整涵蓋八款現行量產機型——[AWUS036ACS](/zh-tw/products/alfa/awus036acs/)、[AWUS036ACH](/zh-tw/products/alfa/awus036ach/)、[AWUS036ACM](/zh-tw/products/alfa/awus036acm/)、[AWUS036EACS](/zh-tw/products/alfa/awus036eacs/)、[AWUS036AX](/zh-tw/products/alfa/awus036ax/)、[AWUS036AXER](/zh-tw/products/alfa/awus036axer/)、[AWUS036AXM](/zh-tw/products/alfa/awus036axm/) 與 [AWUS036AXML](/zh-tw/products/alfa/awus036axml/)——比較晶片組、驅動成熟度、作業系統支援與實際使用情境，讓你少花時間排除驅動問題，專注於真正重要的工作。

---

## 如何選擇：4 個關鍵問題

在開啟任何產品頁面之前，請先回答以下四個問題。你的答案將立即幫助你排除大多數選項。

### (a) 你使用的是哪個作業系統？

驅動支援是一切的基礎。使用近期核心版本的 Kali Linux 與 Ubuntu 使用者擁有最廣泛的選擇。macOS 對所有機型的支援都相當有限。Windows 10/11 普遍支援良好。若你使用的是 Raspberry Pi 或 ARM 平台，晶片組的選擇至關重要。

- **Kali Linux / Debian：** RTL8812AU（`dkms-rtl8812au`）與 MT7921AUN（核心原生支援 ≥ 5.18）是兩大主要晶片家族。
- **Ubuntu 22.04 / 24.04：** 驅動環境相同，但你可能需要安裝 HWE 核心或 `firmware-misc-nonfree` 以支援 MT7921AUN。
- **Windows 10/11：** ALFA 提供所有現行機型的已簽署驅動，安裝流程簡單。
- **macOS Sonoma：** 僅有少數機型擁有社群維護的 kext 支援，預期會遇到阻力；請規劃使用 VM 工作流程。
- **Raspberry Pi（Kali NetHunter、ARM）：** RTL8812AU 機型是最安全的選擇。MT7921AUN 可以運作，但需要 `firmware-misc-nonfree` 套件與足夠新的核心。

### (b) 你需要監聽模式與封包注入嗎？

若答案為是（僅限授權測試／自有網路）——請確認你的 Linux kernel 版本。[AWUS036EACS](/zh-tw/products/alfa/awus036eacs/) 的 RTL8821CU（USB 2.0）在 kernel 6.2 以上已內建 rtw88_8821cu 驅動，於 GX10（kernel 6.17）實測 monitor 兩頻可用、注入兩頻 30/30（100%）、端到端 WPA handshake 擷取可行（第一輪）。例外：AXM 與 AXML（MT7921AUN）的監聽模式與封包注入在 GX10 / kernel 6.17 上未驗證，詳見下方 AXML 說明。

### (c) 虛擬機還是裸機？

VirtualBox 與 VMware 的 USB 直通會增加一層複雜性。此清單上的任何機型在正確設定直通後均可運作，但 RTL8812AU 網路卡（ACH）與 MT7612U 網路卡（ACM）在 VM 環境中擁有最長的驗證紀錄。如果你只使用直通至 VM，應避免使用依賴執行時期載入韌體的網路卡——USB 連線中斷意味著韌體遺失。

詳細設定說明請參閱 [ALFA 網路卡在 VirtualBox 與 VMware 中的設定](/zh-tw/blog/alfa-adapter-virtualbox-vmware-usb/)。

### (d) 預算為何？

Wi-Fi 5 世代（ACH、ACM、ACS）價格較低、驅動更穩定，若預算有限或驅動穩定性是首要考量，這是正確的選擇。Wi-Fi 6/6E 世代（AX、AXER、AXM、AXML）是硬體發展方向，但你需要支付更高費用，並在非主線核心上接受一些驅動邊際情況。

---

## 完整 ALFA 網路卡比較表

<div style="overflow-x: auto;">

| 型號 | WiFi 世代 | 晶片 | 最高速度 | 監聽模式 | Kali 驅動 | Windows | macOS | 天線 | 最適用途 |
|---|---|---|---|---|---|---|---|---|---|
| [AWUS036ACS](/zh-tw/products/alfa/awus036acs/) | Wi-Fi 5 | RTL8811AU | AC600 | ✅ | rtl8812au-dkms | ✅ | ⚠️ | 1× RP-SMA | 輕量旅行裝備 |
| [AWUS036ACH](/zh-tw/products/alfa/awus036ach/) | Wi-Fi 5 | RTL8812AU | AC1200 | ✅ | rtl8812au-dkms | ✅ | ⚠️ | 2× RP-SMA | 紅隊作戰 |
| [AWUS036ACM](/zh-tw/products/alfa/awus036acm/) | Wi-Fi 5 | MT7612U | AC1200 | ✅ | mt76x2u (≥4.19) | ✅ | ⚠️ | 2× RP-SMA | 平價雙頻 |
| [AWUS036EACS](/zh-tw/products/alfa/awus036eacs/) | Wi-Fi 5 | RTL8821CU | AC1200 | ✅ | rtw88_8821cu（kernel ≥6.2）| ✅ | ✅ | 1× RP-SMA | 注入／滲透測試、藍牙複合、一般使用 |
| [AWUS036AX](/zh-tw/products/alfa/awus036ax/) | Wi-Fi 6 | RTL8832BU | AX1800 | ✅ | OOK (<6.17) | ✅ | ❌ | 2× RP-SMA | Wi-Fi 6 審計 |
| [AWUS036AXER](/zh-tw/products/alfa/awus036axer/) | Wi-Fi 6 | RTL8832BU | AX1800 | ✅ | OOK (<6.17) | ✅ | ❌ | Integrated nano | 延伸範圍 Wi-Fi 6 |
| [AWUS036AXM](/zh-tw/products/alfa/awus036axm/) | Wi-Fi 6E | MT7921AUN | AX1800 | ⚠️ GX10 / kernel 6.17 上未驗證 | mt7921u (≥5.18) | ✅ | ❌ | 2× RP-SMA | Wi-Fi 6E 入門 |
| [AWUS036AXML](/zh-tw/products/alfa/awus036axml/) | Wi-Fi 6E | MT7921AUN | AX3000 | ⚠️ GX10 / kernel 6.17 上未驗證 | mt7921u (≥5.18) | ✅ | ❌ | 2× RP-SMA | 旗艦 6E |

</div>

**圖例：** ✅ 支援 · ⚠️ 有限/部分支援 · ❌ 不支援

{{< alert "circle-info" >}}
**macOS 注意事項：** 所有 ALFA 網路卡在 macOS Ventura 與 Sonoma 上都面臨驅動挑戰。最常見的社群方案是在 VM 中使用 Kali Linux 搭配 USB 直通。AWUS036EACS 是例外——可能透過原生 macOS Realtek 驅動運作，但 macOS 原生驅動不支援監聽模式（Linux 下實測可用）。
{{< /alert >}}

---

## Wi-Fi 5 網路卡（最成熟的驅動支援）

Wi-Fi 5 世代背後擁有多年的社群開發積累。若你的優先考量是穩如磐石的驅動穩定性——尤其用於 CTF 競賽、專業審計，或核心更新後不容有驅動故障的環境——從這裡開始選擇。

### AWUS036ACH — 紅隊作戰首選

[AWUS036ACH](/zh-tw/products/alfa/awus036ach/) 在安全社群中依然是部署最廣泛的 ALFA 網路卡，原因充分。其 RTL8812AU 晶片組由 `aircrack-ng/rtl8812au` 驅動支援，該專案由 aircrack-ng 社群維護超過 8 年（[aircrack-ng/rtl8812au](https://github.com/aircrack-ng/rtl8812au)），針對每個主要 Kali Linux 版本進行測試。

**硬體規格：**
- 晶片組：RTL8812AU（Realtek）
- 兩個可拆卸 RP-SMA 天線接頭——相容完整 ALFA 天線產品線
- 500 mW 發射功率——Wi-Fi 5 產品線中最高
- 雙頻：2.4 GHz 與 5 GHz

**為何領先紅隊場景：** 500 mW 發射功率搭配雙外部天線與成熟的注入支援，讓你在遠距離作業時仍能可靠地傳送封包。將備附的全向天線換成 [APA-M25](/zh-tw/products/alfa/apa-m25/) 定向板狀天線，即可打造一套嚴肅的長距離平台。雙天線設計在連接目標網路時也能實現正確的 2T2R MIMO。

**在 Kali 上安裝驅動：**
```bash
sudo apt update && sudo apt install -y dkms-rtl8812au
```

{{< alert "triangle-exclamation" >}}
在核心 ≥ 6.2 上，舊版 Kali 映像所含的原廠 `rtl8812au` 模組可能無法載入。請務必從 Kali 儲存庫安裝 `dkms-rtl8812au`——它會追蹤核心變更，並透過 DKMS 在核心更新時自動重建。
{{< /alert >}}

### AWUS036ACM — 平價雙頻首選

[AWUS036ACM](/zh-tw/products/alfa/awus036acm/) 採用 MediaTek MT7612U 晶片組——與 ACH 的 RTL8812AU 屬於不同家族。其最大優勢是自核心 4.19 起以 `mt76x2u` 驅動整合至 Linux 主線核心，這意味著在任何現代 Kali Linux 或 Ubuntu 系統上都無需編譯驅動。出廠配備兩個 RP-SMA 接頭，支援雙天線操作。

功能上，監聽模式與注入支援對安全工作完全適用。

若你只需要一個天線埠，且不需要 ACH 的擴充發射功率，ACM 以更低的成本涵蓋相同的使用場景。對於需要大量購買供審計團隊使用的情況，這是常見選擇。

**何時選 ACM 而非 ACH：** 零麻煩的 Linux 驅動設定、在 Ubuntu/Kali 上無需編譯即插即用、以比 ACH 更低的價格實現雙天線覆蓋。

### AWUS036ACS — 輕巧便攜

[AWUS036ACS](/zh-tw/products/alfa/awus036acs/) 使用 RTL8811AU 晶片組——發射功率略低於 RTL8812AU，但仍完全支援監聽模式與封包注入。其緊湊的外形與單天線設計，使其成為頻繁出差顧問的首選——無需帶著多根 RP-SMA 天線通過機場安檢。

RTL8811AU 驅動在 Kali 上使用相同的 `rtl8812au-dkms` 套件，安裝流程完全一致。

**與 ACH/ACM 的取捨：** 較低發射功率（遠距離範圍較小）、單天線（無 MIMO）、AC600 對 AC1200 最高吞吐量。對於大多數擷取與注入工作流程，這些差異無關緊要。對於長距離作業，則有所影響。

### AWUS036EACS — kernel 6.2+ 內建驅動，可監聽與注入

[AWUS036EACS](/zh-tw/products/alfa/awus036eacs/) 採用 Realtek RTL8821CU 晶片組（USB 2.0）。RTL8821CU 的 rtw88_8821cu 驅動自 kernel 6.2 起進入主線；在 ASUS GX10（Ubuntu 24.04、kernel 6.17）實測，monitor 在 2.4G／5G 皆可用，注入 2.4G 與 5G 皆 30/30（100%，僅限授權測試／自有網路），第一輪成功端到端擷取 WPA handshake（.22000），並實測通過 2.4 & 5 GHz（5G 80 MHz）AP 與 WPA3。此網路卡同時包含藍牙 4.2，藍牙與 Wi-Fi 可同時使用。

{{< alert "triangle-exclamation" >}}
**kernel 6.2 以前的舊系統需改用社群驅動（如 morrownr/8821cu），穩定度因版本而異。** kernel 6.2 以上則免安裝即可用於監聽與注入。它同樣適合一般無線連線、DJI 無人機控制器距離延伸（常見配對用途），以及 Windows 優先部署環境。
{{< /alert >}}

---

## Wi-Fi 6 網路卡（Windows 優先）

Wi-Fi 6（802.11ax）在密集環境效能、目標豐富的 MU-MIMO 情境與用於網路識別的 BSS 著色方面帶來了顯著改進。AWUS036AX 與 AWUS036AXER 是 ALFA 的 Wi-Fi 6 網路卡，主要針對 Windows 連線設計。

兩款 Wi-Fi 6 ALFA 網路卡均使用 Realtek RTL8832BU 晶片組。在 Linux 上，RTL8832BU 自核心 6.17 起由核心內建的 rtw89_8852bu 驅動支援；在 ASUS GX10（Ubuntu 24.04 / kernel 6.17，USB 3 未驗證，經 USB 2.0 OTG 線測試）第二輪實測中，監聽模式在 2.4 與 5 GHz 皆可用，AX 與 AXER 兩頻封包注入皆達 30/30（100%，僅限授權測試／自有網路）。核心 6.17 以下需使用核心外（OOK）的社群 DKMS 驅動，該驅動下的監聽模式可能受限。（注意：AXM／AXML 的監聽與注入在 GX10 / kernel 6.17 上未驗證，詳見下方 AXML 說明。）

### AWUS036AX — Wi-Fi 6 Windows 網路卡

[AWUS036AX](/zh-tw/products/alfa/awus036ax/) 是 ALFA 的 Wi-Fi 6 網路卡，配備 2 支可拆卸 RP-SMA 天線。在 2.4 和 5 GHz 雙頻上提供 AX1200 速度，非常適合 Windows 10/11 連線使用。

**驅動狀態：**
- Windows：透過 ALFA 提供的驅動完整支援
- Linux 核心 ≥ 6.17：核心內建 RTL8832BU 驅動
- Linux 核心 < 6.17：需要核心外驅動
- 監聽模式：✅ 核心 6.17 以上可用（舊核心的社群 DKMS 驅動可能受限）
- 封包注入：✅ 核心 6.17 以上可用（第二輪實測：AX 與 AXER 兩頻皆 30/30＝100%，僅限授權測試／自有網路）

{{< alert "triangle-exclamation" >}}
**Linux 安全測試注意事項（僅限授權測試／自有網路）：** AWUS036AX 使用 RTL8832BU 晶片組，在 Linux 核心 6.17 以上（核心內建 rtw89_8852bu，Ubuntu 24.04 / kernel 6.17 第二輪實測）監聽模式與 30/30 兩頻封包注入皆可用；僅在舊核心改用社群 DKMS 驅動時，監聽模式可能受限，請先以 `uname -r` 確認核心版本。（注意：AXM／AXML 的監聽與注入在 GX10 / kernel 6.17 上未驗證，詳見下方 AXML 說明。）
{{< /alert >}}

### AWUS036AXER — 輕巧旅行 Wi-Fi 6 網路卡

[AWUS036AXER](/zh-tw/products/alfa/awus036axer/) 採用與 AWUS036AX 相同的 RTL8832BU 晶片組，但採用超緊湊奈米外形（10.5g）。驅動情況完全相同——同樣的 RTL8832BU、同樣的 Linux 支援情況與實測結果、同樣的 Windows 相容性。

當攜帶便利性是決定性因素時，請選擇 AXER 而非 AX：商務出行、最小化部署，或偏好緊湊加密狗而非全尺寸網路卡的情況。

---

## Wi-Fi 6E 網路卡（面向未來）

Wi-Fi 6E 將 802.11ax 擴展至 6 GHz 頻段，提供對新 5.925–7.125 GHz 頻譜的存取，共 1200 MHz 額外頻寬（Wi-Fi Alliance, 2024）。實際上，這意味著更少的干擾、更寬的頻道寬度（最高 160 MHz），以及舊設備無法看到或到達的頻段。隨著企業網路部署 Wi-Fi 6E 基礎架構，審計人員需要 6E 能力的網路卡來評估完整的攻擊面。

兩款 Wi-Fi 6E ALFA 網路卡都需要核心 ≥ 5.18 才能支援 6 GHz。6 GHz 頻段要求正確設定無線電監管域——大多數司法管轄區對 6 GHz 的監管執行比 2.4/5 GHz 更嚴格。

### AWUS036AXM — Wi-Fi 6E 入門款

[AWUS036AXM](/zh-tw/products/alfa/awus036axm/) 使用 MT7921AUN 晶片組，第二輪已實測通過 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；僅 6 GHz HE20 證實 WPA3 + HE；USB 3 未驗證，經 USB 2.0 OTG 線測試）。出廠配備兩個 RP-SMA 接頭，支援 2T2R 雙天線操作。

對於主要在 2.4 和 5 GHz 環境工作，同時需要 6 GHz 能力的應用情境，AXM 是合乎邏輯的入門點。

**頻段覆蓋：** 2.4 GHz、5 GHz、6 GHz（三頻，第二輪已實測 6 GHz HE20 WPA3 AP）
**天線：** 2× RP-SMA——可更換為任何相容的 ALFA 天線

### AWUS036AXML — 旗艦 6E 網路卡

[AWUS036AXML](/zh-tw/products/alfa/awus036axml/) 是 ALFA 目前的旗艦網路卡。具備 MT7921AUN 晶片組、USB-C 3.2 連接、藍牙 5.2，以及單一高增益 RP-SMA 接頭。

**關鍵規格：**
- 晶片組：MT7921AUN（MediaTek）
- 1× RP-SMA 接頭——相容完整 ALFA 天線產品線
- 三頻：2.4 GHz + 5 GHz + 6 GHz
- AX3000 等級（跨頻段理論最高 3000 Mbps）
- USB-C 3.2——比 USB-A 更快的主機匯流排頻寬

{{< alert "triangle-exclamation" >}}
**AWUS036AXML 注意事項：** 在核心 6.1 以下，部分使用者在 AXML 的監聽模式與管理模式之間重複切換時會遇到韌體崩潰；請使用核心 ≥ 6.1 並安裝最新的 `firmware-misc-nonfree` 套件。**GX10 第二輪實測狀態：** 在 ASUS GX10（Ubuntu 24.04 ARM64 / kernel 6.17）上，AXML 已實測 2.4G HE20、5G HE80、6G HE20 之 AP 與 WPA3 + HE（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；USB-C 實測 5000M）。AXM／AXML 的監聽模式與封包注入在 **GX10 / kernel 6.17 上未驗證**。若在授權測試／自有網路需要已驗證的封包注入，請改用 ACH、ACM、ACHM、ACS、AX、AXER 或 EACS。
{{< /alert >}}

---

## 驅動相容性深入分析

<div style="overflow-x: auto;">

| 型號 | 晶片 | Kali 套件 | Ubuntu HWE | RPi ARM | Windows 10/11 |
|---|---|---|---|---|---|
| [AWUS036ACS](/zh-tw/products/alfa/awus036acs/) | RTL8811AU | `dkms-rtl8812au` | 手動編譯 | ✅ rtl8812au-dkms | ✅ ALFA 驅動 |
| [AWUS036ACH](/zh-tw/products/alfa/awus036ach/) | RTL8812AU | `dkms-rtl8812au` | 手動編譯 | ✅ rtl8812au-dkms | ✅ ALFA 驅動 |
| [AWUS036ACM](/zh-tw/products/alfa/awus036acm/) | MT7612U | `mt76x2u` (in-kernel) | 核心 ≥ 4.19 | ✅ mt76x2u (≥4.19) | ✅ ALFA 驅動 |
| [AWUS036EACS](/zh-tw/products/alfa/awus036eacs/) | RTL8821CU | `rtw88_8821cu`（kernel ≥6.2）| 核心內建 | ⚠️ 需 kernel ≥6.2，未於 Pi 實測 | ✅ 內建 |
| [AWUS036AX](/zh-tw/products/alfa/awus036ax/) | RTL8832BU | `firmware-misc-nonfree` | 核心 ≥ 5.18 | ⚠️ 需要韌體 | ✅ ALFA 驅動 |
| [AWUS036AXER](/zh-tw/products/alfa/awus036axer/) | RTL8832BU | `firmware-misc-nonfree` | 核心 ≥ 5.18 | ⚠️ 需要韌體 | ✅ ALFA 驅動 |
| [AWUS036AXM](/zh-tw/products/alfa/awus036axm/) | MT7921AUN | `firmware-misc-nonfree` | 核心 ≥ 5.18 | ⚠️ 需要韌體 | ✅ ALFA 驅動 |
| [AWUS036AXML](/zh-tw/products/alfa/awus036axml/) | MT7921AUN | `firmware-misc-nonfree` | 核心 ≥ 5.18 | ⚠️ 需要韌體 | ✅ ALFA 驅動 |

</div>

**RTL8812AU 核心歷史：** RTL8812AU 驅動在 Linux 5.2 中部分整合至主線核心，但有顯著限制——無監聽模式、無注入。完整的滲透測試能力需要樹外 `rtl8812au` 驅動，在 Kali 上封裝為 `dkms-rtl8812au`。DKMS 套件在核心更新時自動重建，在 Kali Linux 系統上幾乎免維護。

**MT7921AUN 核心歷史：** 原生整合於 Linux 5.18，透過 `mt7921u` USB 驅動實現（[torvalds/linux — drivers/net/wireless/mediatek/mt76](https://github.com/torvalds/linux/tree/master/drivers/net/wireless/mediatek/mt76)）。韌體檔案 `WIFI_MT7961_patch_mcu_1_2_hdr.bin`（及相關韌體）必須存在於 `/lib/firmware/mediatek/`。在 Kali 上由 `firmware-misc-nonfree` 提供。在 Ubuntu 22.04 LTS 預設核心上，可能需要安裝 HWE 堆疊（`linux-generic-hwe-22.04`）才能達到 ≥ 5.18。

**Raspberry Pi 特別說明：** RTL8812AU 驅動在 Raspberry Pi OS（32 位元與 64 位元）上使用 `dkms-rtl8812au` 可以順利編譯，是 NetHunter 部署的最安全選擇。MT7921AUN 網路卡在 Pi 4/5 上可以運作，但需要 `firmware-misc-nonfree` 與足夠新的 Raspberry Pi OS 核心（2023 年以後的映像應可正常使用）。

---

## 依使用情境推薦最佳 ALFA 網路卡

### 紅隊作戰

**推薦：[AWUS036ACH](/zh-tw/products/alfa/awus036ach/)**

ACH 的 500 mW 發射功率、雙天線與久經驗證的 RTL8812AU 驅動，使其成為紅隊任務的預設選擇。核心更新後可靠運作、VM 直通穩定，接受你攜帶的任何 RP-SMA 天線。若預算允許且 6E 覆蓋在範圍內，可加入 [AWUS036AXML](/zh-tw/products/alfa/awus036axml/) 作為 6 GHz 網路探索的輔助網路卡。

### CTF 競賽

**推薦：[AWUS036ACM](/zh-tw/products/alfa/awus036acm/)**

CTF 無線挑戰通常在受控環境中進行，發射功率並非關鍵變數。ACM 以更低的價格提供完整的監聽模式與注入能力。其緊湊的單天線外形易於攜帶和部署。若 CTF 涉及 Wi-Fi 6 挑戰（仍然罕見但在增加），請改用 [AWUS036AX](/zh-tw/products/alfa/awus036ax/)。

### Raspberry Pi / Kali NetHunter

**推薦：[AWUS036ACH](/zh-tw/products/alfa/awus036ach/) 或 [AWUS036ACM](/zh-tw/products/alfa/awus036acm/)**

兩款 RTL8812AU 網路卡在 Raspberry Pi 硬體上都有久經驗證的紀錄。除非你已確認在特定映像上的核心與韌體相容性，否則請避免在 Pi 部署中使用 MT7921AUN 機型。若你正在構建需要在外勤中可靠運作的專用 NetHunter Pi，ACH 是更安全的選擇。

### 企業無線審計

**推薦：[AWUS036AXML](/zh-tw/products/alfa/awus036axml/) + [AWUS036ACH](/zh-tw/products/alfa/awus036ach/)**

現代企業無線審計應涵蓋 2.4、5 與 6 GHz 頻段。AXML 覆蓋包含 6E 的完整三頻段，而 ACH 為 5 GHz 工作提供穩定、高功率的備援。使用獨立擷取介面同時執行兩者，可在不妥協驅動的情況下提供完整的頻段覆蓋。使用 ACH 執行主動注入任務，AXML 進行被動 6 GHz 監聽。

### DJI 無人機距離延伸

**推薦：[AWUS036EACS](/zh-tw/products/alfa/awus036eacs/)**

透過 Litchi 或 DJI GO 進行 DJI 距離延伸是常見的合法使用情境。此處特別推薦 EACS 搭配 RTL8821CU，因為它在 Windows（DJI 軟體執行平台）上無需額外驅動即可原生運作，且其一般用途連線特性適合此使用情境。無需監聽模式；用戶端連線能力與發射功率才是重點。搭配 [APA-M25](/zh-tw/products/alfa/apa-m25/) 板狀天線以獲得最大有效範圍。

---

## 作業系統專屬建議

### Kali Linux

Kali Linux 是所有用於安全工作的 ALFA 網路卡的主要支援平台。Kali 儲存庫包含 RTL8812AU/RTL8811AU 網路卡的 `dkms-rtl8812au`，以及 MT7921AUN/MT7921AUN 網路卡的 `firmware-misc-nonfree`。保持 Kali 安裝更新——DKMS 套件會自動追蹤核心變更。

**快速設定（RTL8812AU 家族）：**
```bash
sudo apt update && sudo apt install -y dkms-rtl8812au
sudo modprobe 88XXau
```

**快速設定（MT7921AUN 家族）：**
```bash
sudo apt update && sudo apt install -y firmware-misc-nonfree
# 重新開機或重新載入模組:
sudo modprobe mt7921u
```

**啟用監聽模式：**
```bash
sudo ip link set wlan1 down
sudo iw dev wlan1 set type monitor
sudo ip link set wlan1 up
```

### Ubuntu 24.04 LTS

Ubuntu 24.04 搭載核心 6.8。安裝 `firmware-misc-nonfree` 後，MT7921AUN 網路卡可直接使用：
```bash
sudo apt update && sudo apt install -y firmware-misc-nonfree
```

Ubuntu 上的 RTL8812AU 支援需要編譯 DKMS 模組：
```bash
sudo apt install -y git dkms
git clone https://github.com/aircrack-ng/rtl8812au.git
cd rtl8812au && sudo make dkms_install
```

### Windows 11

所有 ALFA 網路卡均附帶 Windows 10/11 相容驅動。可從 ALFA Network 官網下載驅動套件，或透過 Windows Update 安裝 MT7921AUN（Microsoft 提供 WHQL 簽署的收件匣驅動）。RTL8812AU 網路卡需要 ALFA 提供的 Realtek 驅動套件；Windows Update 對 RTL8812AU 的驅動支援不一致。

### macOS Sonoma

2026 年沒有官方支援的 ALFA macOS Sonoma 網路卡。RTL8812AU 的社群 kext 專案存在，但未簽署且需要停用系統完整性保護（SIP）。實際建議是在 VM（Parallels、VMware Fusion 或 UTM）中執行 Kali Linux，並對 ALFA 網路卡進行 USB 直通。

### Raspberry Pi / Kali NetHunter

在執行 Kali NetHunter 的 Raspberry Pi 4 和 Pi 5 上：

```bash
# 用於 RTL8812AU 網路卡:
sudo apt update && sudo apt install -y dkms-rtl8812au

# 用於 MT7921AUN 網路卡 (建議使用配備近期核心的 Pi 5):
sudo apt update && sudo apt install -y firmware-misc-nonfree
```

{{< alert "circle-info" >}}
若你正在構建專用的 NetHunter 投放盒，請使用 [AWUS036ACH](/zh-tw/products/alfa/awus036ach/) 或 [AWUS036ACM](/zh-tw/products/alfa/awus036acm/)。ACH 的 RTL8812AU 驅動與 ACM 的 MT7612U（mt76x2u）驅動在 ARM 上均可靠編譯，且無韌體檔案依賴。MT7921AUN 機型在 Pi 上可以運作，但在離線部署中增加了韌體依賴的麻煩。
{{< /alert >}}

---

{{< faq >}}

---

## 最終推薦

評估所有八款網路卡的驅動成熟度、硬體能力與實際使用情境後，以下三款選擇涵蓋了大多數專業人員的需求：

**平價首選：[AWUS036ACM](/zh-tw/products/alfa/awus036acm/)**
單天線 RTL8812AU 網路卡以雙頻產品線中最低的價格提供完整的監聽模式與封包注入支援。非常適合希望在不超支的情況下獲得可靠工具的顧問，或大量購買的團隊。

**萬能首選：[AWUS036ACH](/zh-tw/products/alfa/awus036ach/)**
雙天線、500 mW RTL8812AU 網路卡是安全專業人員中推薦最廣的單款網路卡。覆蓋 2.4 和 5 GHz，接受外部天線，擁有此清單中任何網路卡中最成熟的驅動堆疊，且價格僅比 ACM 略高。若你只買一款網路卡且尚未確定需求，就買這款。

**企業/面向未來首選：[AWUS036AXML](/zh-tw/products/alfa/awus036axml/)**
若你的審計範圍包含 Wi-Fi 6E 基礎架構——2026 年開始的任何任務都應該如此——AXML 是唯一能提供雙天線 6 GHz 能力的網路卡。與 ACH 搭配組成雙網路卡套件，可無妥協地覆蓋從 2.4 GHz 到 6 GHz 的每個頻段。

更多詳細設定與設定說明，請參閱：
- [在 Kali Linux 和 Ubuntu 上安裝 ALFA 驅動](/zh-tw/blog/install-alfa-driver-kali-ubuntu/)
- [核心更新後修復 ALFA 驅動](/zh-tw/blog/fix-alfa-driver-kernel-update/)
- [在 Kali Linux 上啟用監聽模式](/zh-tw/blog/enable-monitor-mode-kali-linux/)
- [AWUS036AXML Wi-Fi 6E 評測與驅動測試](/zh-tw/blog/awus036axml-wifi-6e-review/)

---

## 參考來源

1. aircrack-ng — RTL8812AU 驅動原始碼儲存庫：[https://github.com/aircrack-ng/rtl8812au](https://github.com/aircrack-ng/rtl8812au)
2. Wi-Fi Alliance — Wi-Fi 6E 官方技術文件：[https://www.wi-fi.org/](https://www.wi-fi.org/)
3. ALFA Network 官方網站：[https://www.alfa.com.tw](https://www.alfa.com.tw)
4. torvalds/linux — MT7921AUN 核心驅動原始碼：[https://github.com/torvalds/linux/tree/master/drivers/net/wireless/mediatek/mt76](https://github.com/torvalds/linux/tree/master/drivers/net/wireless/mediatek/mt76)
