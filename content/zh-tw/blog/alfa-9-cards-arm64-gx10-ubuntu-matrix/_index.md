---
title: "2026 最完整實測：9 款 ALFA 無線網卡在 ASUS GX10（ARM64 / Ubuntu 24.04）的 Monitor・Injection・AP 全矩陣"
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
description: "實測 9 款 ALFA Wi-Fi USB 網卡在 Ubuntu 24.04 ARM64（GX10）的 Monitor、Injection、AP 與 WPA3-SAE 表現，含 Kali 常用工具相容性與選型建議，AWUS036ACH / EACS 注入達 100%。"
faq:
  - question: "AWUS036AXM 在 Ubuntu 能注入（injection）嗎？"
    answer: "在 GX10 / kernel 6.17 上未驗證。第二輪實測（ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 與 AWUS036AXML（MT7921AUN）的監聽模式、封包注入與 handshake 擷取皆列為未驗證。若在授權測試／自有網路需要已驗證的封包注入，請選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "哪一款 ALFA 網卡在 Ubuntu 上 injection 成功率最高？"
    answer: "第二輪實測（僅限授權測試／自有網路）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 GHz 與 5 GHz 皆達 30/30（100%）封包注入；AWUS036ACM 實測 73%（2.4 GHz）／90%（5 GHz）。"
  - question: "9 款 ALFA 網卡在 Ubuntu 24.04 需要另外裝驅動嗎？"
    answer: "不需要。9 款在 kernel 6.17 上全部走 kernel 內建（in-kernel）驅動（rtw88 / rtw89 / mt76 家族），插上即被辨識，不需編譯 DKMS 模組。"
  - question: "ALFA 網卡在 Ubuntu 可以架 WPA3-SAE 的熱點嗎？"
    answer: "可以。第二輪實測中 9 款皆完成 2.4 GHz 與 5 GHz（含 5G 80 MHz）WPA3-SAE AP 連線，AWUS036AXM 與 AWUS036AXML 另實測通過 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；AXM 僅在 6 GHz HE20 證實 WPA3 + HE，AXML 則於 2.4G HE20、5G HE80、6G HE20 皆有實測）。AWUS036ACHM 對舊款 iPhone 7 Plus 仍需 sae_pwe=0（第一輪）。"
  - question: "這份 Ubuntu 的測試結果，Kali Linux 使用者可以參考嗎？"
    answer: "Kali Linux 基於 Debian/Ubuntu 體系，使用同一套 rtw88 / rtw89 / mt76 in-kernel 驅動，因此本文的驅動相容性與能力矩陣原則上可作為 Kali 使用者的參考依據；但本文實測平台為 Ubuntu 24.04，尚未在 Kali 上正式複測，結果請以日後複測為準。"
draft: false
---

## 重點摘要（TL;DR）

Yopitek（ALFA Network 台灣經銷）在 ASUS GX10（ARM64 / Ubuntu 24.04 / kernel 6.17）完成第二輪（2026-11-23～2026-12-02）9 款 ALFA USB 無線網卡實測：9 款皆通過 2.4／5 GHz AP 與 WPA3-SAE（AXM／AXML 含 6 GHz HE20），7 款驗證監聽與封包注入（其中 6 款兩頻皆達 30/30＝100%，僅限授權測試／自有網路），MT7921AUN 的 AWUS036AXM／AWUS036AXML 監聽與注入在 GX10 / kernel 6.17 上未驗證。

- **Monitor 與 Injection 7 款已驗證**（僅限授權測試／自有網路）：ACH、EACS、ACS、ACHM、AX、AXER 共 6 款在 2.4 & 5 GHz 皆達 **30/30（100%）**；ACM 實測 **73%（2.4 GHz）／90%（5 GHz）**。
- **MT7921AUN（AXM / AXML）**：監聽模式、封包注入與 handshake 擷取在 **GX10 / kernel 6.17 上未驗證**。
- **端到端 handshake（擷取 → 轉出 `.22000`）（第一輪 / round 1）已實證 7 款**：ACM、ACHM、ACH、ACS、EACS、AX、AXER。
- **AP 與 WPA3-SAE 9 款全員過關**：9 款皆完成 2.4 & 5 GHz（5G 80 MHz）WPA3-SAE AP（ACM 2.4G 僅 WPA3，WPA2 用戶端未連上；AXM / AXML 另實測 6 GHz HE20 WPA3 AP，6 GHz HE80 為 AP 可啟動、用戶端未連上／未驗證）。
- **ARM64 免編譯**：9 款全走 kernel 6.17 內建驅動，插上即用、免 DKMS。

Yopitek 是 ALFA Network 的台灣經銷商。客戶選購 USB 無線網卡時，最常問的三個問題幾乎都一樣：「這張卡在我的 Linux 環境能不能進 monitor mode？能不能做 injection？能不能架 AP？」與其憑規格表回答，我們直接把 Yopitek 代理的 9 款 ALFA 網卡搬上自家實驗桌，在 **ASUS GX10（ARM64）** 搭配 **Ubuntu 24.04 LTS** 的環境逐張實測，把 Monitor、Injection、AP、WPA3-SAE 四條能力線一次拉出來比較，並且誠實標注哪幾張「在這個平台做不到什麼」。

需要先講清楚定位：本文所有測試都在 Yopitek 自有的設備與自有辦公室 Wi-Fi 上完成，對象是我們自己的測試手機。這是經銷商對產品相容性與能力邊界的硬體驗證，不是針對第三方網路的攻擊教學。文中不提供任何對外部網路的操作步驟；injection 與 handshake 相關能力，一律在自有封閉環境、對自有裝置量測。

這是一篇總表型的 Hub 文章。每一張卡的逐步設定與完整證據，會另外拆成單卡深入文（見文末延伸閱讀）。

## 測試平台與方法

- **運算平台**：ASUS GX10（ARM64 / aarch64）
- **作業系統**：Ubuntu 24.04 LTS
- **核心版本**：kernel 6.17.0-1014-nvidia
- **驅動策略**：9 款全部使用 kernel 內建（in-kernel）驅動，插上即辨識，不安裝任何第三方 DKMS 模組
- **測試裝置**：Apple iPhone 7 Plus（WPA3-SAE 相容性另以 iPhone 15 Pro 複測）
- **測試環境**：自有辦公室 Wi-Fi，SSID `YUPITEK`，2.4GHz ch5 / 5GHz ch36、ch157
- **測試期間**：第二輪 2026-11-23 至 2026-12-02 實機量測（標註「第一輪／round 1」之端到端 `.22000` handshake、VIF、active monitor、IBSS、Mesh 與工具矩陣沿用第一輪結果）

方法上，我們對每張卡都跑同一組流程：先確認驅動載入與介面生成（`wlx*`），再依序驗證 2.4GHz / 5GHz 的 monitor、injection、AP 與 WPA3-SAE 連線，最後對自有測試手機做端到端 handshake 擷取鏈路的驗收。每一項結果都以實際量到的數字或狀態記錄，不以規格書推測。

本文表格採用以下圖例：

> ✅ 通過 ｜ 🟡 部分或單機可成立 ｜ ⚠️ 有限制 ｜ ❌ 不支援或測試失敗 ｜ N/A 驅動不具此模式 ｜ ⬜ 未測（缺第二台設備）

## 一、硬體與驅動對照

先看 9 款的硬體底細與在 kernel 6.17 上實際掛載的驅動。

| # | 型號 | 晶片 | USB ID | 驅動（in-kernel） | 韌體 | 世代 / 串流 | 備註 |
|---|---|---|---|---|---|---|---|
| 1 | **AWUS036ACM** | MediaTek MT7612U | — | `mt76x2u`（≥4.19） | — | Wi-Fi 5 / 2T2R | USB 3 未驗證（經 A 轉 C 轉接頭測試） |
| 2 | **AWUS036ACHM** | MediaTek MT7610U | — | `mt76x0u`（≥4.19） | — | Wi-Fi 5 / 1T1R（AC600） | USB 2.0，單天線 |
| 3 | **AWUS036ACH** | Realtek RTL8812AU | `0bda:8812` | `rtw88_8812au`（≥6.14） | — | Wi-Fi 5 / 2T2R（AC1200） | USB-C 直插實測 5000M，雙天線高增益 |
| 4 | **AWUS036ACS** | Realtek RTL8811AU | `0bda:0811` | `rtw88_8821au`（≥6.14） | 42.4.0 | Wi-Fi 5 / 1x1 | USB 2.0，輕量隨身 |
| 5 | **AWUS036EACS** | Realtek RTL8821CU | `0bda:c820` | `rtw88_8821cu`（≥6.2） | 24.11.0 | Wi-Fi 5 / 1x1 | USB 2.0，BT + WiFi 複合 |
| 6 | **AWUS036AX** | Realtek RTL8832BU | — | `rtw89_8852bu`（≥6.17） | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 未驗證（經 USB 2.0 OTG 線測試） |
| 7 | **AWUS036AXER** | Realtek RTL8832BU | — | `rtw89_8852bu`（≥6.17） | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 未驗證（經 USB 2.0 OTG 線測試），內嵌天線（Nano） |
| 8 | **AWUS036AXM** | MediaTek MT7921AUN | — | `mt7921u`（≥5.18） | — | Wi-Fi 6E / 2x2 | USB 3 未驗證（經 USB 2.0 OTG 線測試） |
| 9 | **AWUS036AXML** | MediaTek MT7921AUN | — | `mt7921u`（≥5.18） | — | Wi-Fi 6E / 2x2 | USB-C 實測 5000M，+ BT |

幾個重點：

**兩大驅動陣營。** 9 款分屬 MediaTek（`mt76x2u` / `mt76x0u` / `mt7921u`）與 Realtek（`rtw88_*` / `rtw89_8852bu`）兩套 in-kernel 驅動。晶片世代涵蓋 Wi-Fi 5（6 款）與 Wi-Fi 6（3 款：AX、AXER 走 `rtw89_8852bu`；AXM、AXML 走 `mt7921u`）。

**ARM64 上最實際的優勢是「免編譯」。** 這 9 款在 kernel 6.17 全走 in-kernel 驅動，插上即被辨識，不需要在 aarch64 上處理 out-of-tree DKMS 模組。這點在 ARM64 上特別有感：許多第三方 Realtek 驅動缺 aarch64 的 prebuilt，往往得自原始碼編譯、對核版，踩雷機率高。這批卡直接免除這段流程。

**同晶片不同型號。** AWUS036AX 與 AWUS036AXER 是同一顆 RTL8832BU、同一支 `rtw89_8852bu` 驅動，差別在天線設計（AXER 採內嵌天線 Nano 設計，無 RP-SMA），這會反映在後面的收訊與注入數字上。

**兩款是 BT + WiFi 複合裝置。** AWUS036EACS（RTL8821CU）與 AWUS036AXML（MT7921AUN）同時帶藍牙，這個特性在重插卡時有個實務副作用，後面「平台注意事項」會說明。

## 二、核心能力矩陣：Monitor / Injection / AP / WPA3

這是本文的主表，也是選型時最該先看的一張。

| # | 型號 | Monitor 2.4G | Monitor 5G | **Injection 2.4G** | **Injection 5G** | AP 2.4G | AP 5G | WPA3-SAE |
|---|---|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ | ✅ | ✅ 73% | ✅ 90% | ⚠️ 僅 WPA3（WPA2 用戶端未連上） | ✅ 80 MHz | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 2 | AWUS036ACHM | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ 80 MHz | ✅* 2.4 & 5 GHz（5G 80 MHz） |
| 3 | AWUS036ACH | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ 80 MHz | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 4 | AWUS036ACS | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 5 | AWUS036EACS | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 6 | AWUS036AX | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20/HE | ✅ 80 MHz（HE） | ✅ 2.4 & 5 GHz（含 WPA3 + HE） |
| 7 | AWUS036AXER | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20/HE | ✅ 80 MHz（5G HE 用戶端未驗證） | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 8 | AWUS036AXM | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ✅ HT20 | ✅ 80 MHz / 6G HE20（6G HE80：AP 可啟動，用戶端未連上／未驗證） | ✅ 2.4 / 5 / 6 GHz（僅 6 GHz HE20 證實 WPA3 + HE） |
| 9 | AWUS036AXML | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | ✅ HT20/HE20 | ✅ HE80 / 6G HE20（6G HE80：AP 可啟動，用戶端未連上／未驗證） | ✅ 2.4 / 5 / 6 GHz（2.4G HE20、5G HE80、6G HE20 皆實測 WPA3 + HE） |

> \* AWUS036ACHM 的 WPA3 對舊款 iPhone 7 Plus 需設 `sae_pwe=0`（第一輪）；`sae_pwe=2` 時 iPhone 7 Plus 連不上。
>
> 第二輪實測（2026-11-23～2026-12-02）：9 款皆通過 2.4 & 5 GHz（5G 80 MHz）WPA3-SAE AP，AXM／AXML 另通過 6 GHz HE20 WPA3 AP。監聽與封包注入僅限授權測試／自有網路。

逐項解讀：

**Monitor：7 款已驗證（僅限授權測試／自有網路）。** 在 2.4 GHz 與 5 GHz，ACM、ACHM、ACH、ACS、EACS、AX、AXER 共 7 款皆通過監聽模式驗證；MT7921AUN 的 AXM / AXML 在 **GX10 / kernel 6.17 上未驗證**。

**Injection：第二輪共 6 款兩頻皆達 30/30（100%）。** Realtek `rtw88`（ACH、ACS、EACS）、Realtek `rtw89`（AX、AXER）以及 MediaTek `mt76x0u`（ACHM）在 2.4 GHz 與 5 GHz 皆實測達 **30/30（100%）**；MediaTek `mt76x2u`（ACM）則為 **73%（2.4 GHz）／90%（5 GHz）**。

**MT7921AUN（AXM / AXML）實測邊界：GX10 / kernel 6.17 上未驗證。** 第二輪實測中，AWUS036AXM 與 AWUS036AXML 的監聽模式、封包注入與 handshake 擷取皆標記為 **GX10 / kernel 6.17 上未驗證**。若在授權測試／自有網路需要已驗證的封包注入或 handshake 擷取，請從上述 7 款已驗證機型挑選。

**AP 與 WPA3：9 款全數過關（含 5G 80 MHz 與 AXM／AXML 的 6 GHz HE20）。** 9 款皆完成 5 GHz 80 MHz AP 與 2.4 & 5 GHz WPA3-SAE AP（ACM 2.4G 僅 WPA3，WPA2 用戶端未連上；AXER 5G HE 用戶端未驗證）。6 GHz 方面，AXM 與 AXML 皆通過 6 GHz HE20 WPA3 AP，而 **6 GHz HE80** 皆為 **AP 可啟動，用戶端未連上（未驗證）**。WPA3 + HE 亦須區分：**AXM** 僅在 6 GHz HE20 證實 WPA3 + HE，**AXML** 則於 2.4G HE20、5G HE80、6G HE20 三頻皆有實測。AWUS036ACHM 對舊款 iPhone 7 Plus 仍需 `sae_pwe=0`（第一輪）。

## 三、進階功能與 handshake 能力摘要

把範圍再拉深一層，看 handshake 端到端、虛擬介面（VIF）、active monitor 與 mesh / IBSS——**本節項目皆為第一輪（round 1）實測結果，第二輪未重測**。

| # | 型號 | WPA handshake 擷取（第一輪） | VIF（第一輪） | Active monitor（第一輪） | Ad-hoc（IBSS）（第一輪） | Mesh（802.11s）（第一輪） |
|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ **端到端**（.22000）（第一輪） | ✅ STA+AP / AP+mon | 🟡 可設定，ACK 未驗 | 🟡 單機 | 🟡 單機 |
| 2 | AWUS036ACHM | ✅ **端到端**（.22000，5 GHz ch36）（第一輪） | ✅ | 🟡 | 🟡 單機 | 🟡 單機 |
| 3 | AWUS036ACH | ✅ **端到端**（.22000）（第一輪） | ✅ STA+mon | ❌ -95 | 🟡 單機 | ❌ -95 |
| 4 | AWUS036ACS | ✅ **端到端**（.22000）（第一輪） | ✅ | ❌ -95 | ❌ | ❌ -95 |
| 5 | AWUS036EACS | ✅ **端到端**（.22000，79 ACKs）（第一輪） | 🟡 被動 monitor 與 managed 同頻道並存（software monitor）；不支援獨立雙 VIF | ❌ -95 | ❌ | ❌ -95 |
| 6 | AWUS036AX | ✅ **端到端**（.22000）（第一輪） | ✅ STA+AP | N/A | N/A | N/A |
| 7 | AWUS036AXER | ✅ **端到端**（.22000）（第一輪） | ✅ STA+AP | N/A | N/A | N/A |
| 8 | AWUS036AXM | ⚠️ GX10 / kernel 6.17 上未驗證 | ✅ | 🟡 | N/A | N/A |
| 9 | AWUS036AXML | ⚠️ GX10 / kernel 6.17 上未驗證 | ✅ | 🟡 | N/A | N/A |

這裡的「端到端」有明確定義：用該卡對 **Yopitek 自有的 iPhone 7 Plus**（連在自家 `YUPITEK` SSID 上）執行 injection，擷取完整的 4-way handshake（M1–M4），再用 `hcxpcapngtool --all` 轉成 hashcat 的 `.22000` 格式。整條鏈路能不能跑通，才是「滲透測試能力」的驗收點，不是「能進 monitor」就算。

- **端到端通過（第一輪，9 款中共 7 款，僅限授權測試／自有網路）**：ACM、ACHM、ACH、ACS、EACS、AX、AXER 在第一輪實測皆成功產出 `.22000`，其中 EACS 收到 79 個 ACK，ACH 轉出 47 行 hashline（第一輪），ACHM 在 5 GHz（ch36）完成，ACM 亦完成端到端。
- **GX10 / kernel 6.17 上未驗證**：AXM / AXML 的監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證。
- **VIF（虛擬介面並存）**：9 款都支援某種形式的多介面並存；Realtek rtw89 可同時跑 STA + AP，EACS 則只支援被動 monitor 與 managed 同頻道並存（software monitor），不支援獨立雙 VIF。
- **Active monitor（帶 ACK 回報）**：`rtw88` 的 ACH / ACS / EACS 回報 -95（不支援）；`rtw89` 的 AX / AXER 驅動不具此模式（N/A）；`mt76` / `mt7921u` 為部分可（🟡）。
- **Mesh（802.11s）**：只有 `mt76` 的 ACM / ACHM 能在單機建立（🟡，需第二台卡才能完整互連驗證）；Realtek `rtw88` 回 -95 不支援、`rtw89` 與 `mt7921u` 的驅動不具此模式。做 mesh 實驗，MediaTek `mt76` 是這批裡唯一的選項。
- **IBSS（Ad-hoc）**：`mt76` 的 ACM / ACHM 與 `rtw88` 的 ACH 均可單機 join（🟡）；EACS 雖列出 iftype 但實測 join 無效，`rtw89` 的 AX / AXER 則無 IBSS iftype（N/A）。

### Kali / aircrack 工具層級相容性（平台共通）

以下工具在 9 款上屬平台層級表現，與個別卡無關：

| 工具 | 狀態 | 說明 |
|---|---|---|
| airmon-ng | ✅ | 全卡可偵測 / 管理；**嚴禁 `check kill`**（會關掉 NetworkManager 使 GX10 斷網） |
| kismet | ✅ | 各卡可當 data source 啟動並產出 `.kismet` log |
| bettercap | ✅ | `wifi.recon` 與 channel hopper 正常 |
| wifite（git 3.0.0） | ✅ | 可掃描建目標清單（須用 git 版，apt 版與自編 aircrack-ng 衝突） |
| Wireshark / tshark | ✅ | monitor 擷取與解析正常 |
| **hcxdumptool**（第二輪） | ✅ 被動掃描（6 款） | **第二輪：剛重插後於 ACM、ACHM、ACH、AX、AXER（`README.md`）及 ACS（`matrix.yaml` r2）被動掃描通過**；多輪監聽／AP 後重插可恢復。EACS、AXM、AXML 第二輪未驗證。端到端 `.22000`（第一輪）使用 `airodump-ng` + `aireplay-ng`。 |

ARM64 補充：`aircrack-ng` 需自原始碼編譯，`wifite` 建議用 git 3.0.0 版，以繞開 apt 套件與自編版本之間的依賴衝突。

## 四、依用途選型建議

把上面三張表收斂成「照用途直接選」。

| 用途 | 已驗證機型 | 說明 |
|---|---|---|
| **授權安全測試（injection + handshake）** | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | 6 款於第二輪兩頻注入皆達 30/30（100%）（ACM 為 73%／90%）；7 款具端到端 `.22000`（第一輪）；僅限授權測試／自有網路 |
| **最強接收 / 長距離 monitor** | **AWUS036AXER** / AWUS036ACH | AXER 跳頻一次掃到 63 個 AP + 12 個 client（第一輪）；ACH 雙天線高增益 |
| **Wi-Fi 6 + AP 熱點** | AWUS036AX / AWUS036AXER | 2x2 80 MHz，AP 穩定（AX 含 WPA3 + HE）且兩頻注入 30/30 |
| **Wi-Fi 6E AP / 一般連線（不需注入）** | AWUS036AXM / AWUS036AXML | 實測 6 GHz HE20 WPA3 AP（6G HE80：AP 可啟動、用戶端未連上／未驗證）；監聽與注入在 **GX10 / kernel 6.17 上未驗證** |
| **mesh / IBSS 實驗** | AWUS036ACM / AWUS036ACHM | `mt76` 驅動單機可建立 mesh 與 IBSS（`rtw88` 的 ACH 僅 IBSS 單機可 join、不支援 mesh；`rtw89` 兩者皆未宣告） |

幾句白話總結：

- **授權安全測試與 handshake 擷取（僅限授權測試／自有網路）**：7 款於第一輪已有端到端 `.22000` 落檔實證——**AWUS036ACH**（兩頻 30/30 注入，第一輪 47 行 hashline）、**AWUS036EACS**（30/30，第一輪 79 ACKs）、**AWUS036ACS**（30/30）、**AWUS036ACHM**（30/30）、Wi-Fi 6 的 **AWUS036AX / AWUS036AXER**（30/30）與 **AWUS036ACM**（73% / 90%）。
- **要最遠的接收距離、最廣的側錄**：AWUS036AXER（Wi-Fi 6，內嵌天線 Nano 設計＋晶片調校，跳頻掃描最積極）或雙天線高增益的 AWUS036ACH。
- **要架 Wi-Fi 6 熱點**：AWUS036AX / AWUS036AXER，2x2 VHT80 且同時支援注入。
- **只要穩定連線 / 單純當 AP**：AWUS036AXM / AWUS036AXML 的 MediaTek 方案連線穩定，日常使用沒問題。
- **要玩 mesh**：這批裡只有 `mt76` 的 AWUS036ACM / AWUS036ACHM 做得到（IBSS 單機另有 `rtw88` 的 AWUS036ACH 可 join）。

**選購前重要提醒**：若用途涉及 **監聽模式、封包注入或 handshake 擷取（僅限授權測試／自有網路）**，請留意 **AWUS036AXM 與 AWUS036AXML（MT7921AUN）在 GX10 / kernel 6.17 上未驗證**。請從上述 7 款已驗證機型（ACH、EACS、ACS、ACHM、AX、AXER、ACM）挑選，AXM / AXML 建議用於 Wi-Fi 6E AP 與一般連線場景。

## 五、平台注意事項（GX10 ARM64 實務）

這些是在 ASUS GX10 + Ubuntu 24.04（ARM64）上操作這批卡時，9 款共通的實務要點：

1. **別切斷自己的網路**：絕對不要執行 `airmon-ng check kill`，它會關掉 NetworkManager 導致整台 GX10 斷網。操作時只動外接的 `wlx*` 介面，不要碰內建的對外上網主線。
2. **RX stall 排除**：反覆切換 monitor / AP 之後，若突然掃不到任何東西，通常是 RX stall，把卡拔插一次即可復原（USB 重新列舉，介面名以 MAC 命名、不會改變）。
3. **BT + WiFi 複合裝置**：EACS 與 AXML 同時帶藍牙，重插時偶爾會卡在 WiFi probe、生不出 `wlx` 介面；換一個 USB 孔通常就能解決。
4. **5GHz 的 TX 解鎖**：在自有環境做 5GHz injection 前，需先設定正確的法規網域（regulatory domain）以解鎖 TX 功率，測試結束後再設回在地網域。這是 5GHz 能否正常發射的前提。
5. **handshake 擷取的小技巧**：辦公室內常有多台同名 AP，實務上不鎖定單一 BSSID、改擷取整個頻道較穩，轉檔時用 `hcxpcapngtool --all`。
6. **hcxdumptool（第二輪）**：剛重插後於 **ACM、ACHM、ACH、AX、AXER**（`README.md`）與 **ACS**（`matrix.yaml` r2）被動掃描實測通過；同一插拔週期經多輪監聽／AP 後重插可恢復。**EACS、AXM、AXML** 第二輪未驗證。端到端 `.22000`（第一輪）請使用 `airodump-ng` + `aireplay-ng`。
7. **ARM64 的編譯細節**：`aircrack-ng` 需自原始碼編譯，`wifite` 用 git 版繞過 apt 依賴衝突。

再次強調定位：上述 injection / deauth / handshake 的能力，全部在 Yopitek 自有封閉環境、對自有測試裝置量測，用途是驗證產品能力與相容性邊界。本文不提供、也不建議對任何第三方網路進行上述操作。

## 小結

在 ASUS GX10（ARM64 / Ubuntu 24.04 / kernel 6.17）第二輪實測（2026-11-23～2026-12-02）中，9 款 ALFA 卡的總評為：**AP 與 WPA3-SAE 9 款全員過關（含全系列 5G 80 MHz 與 AXM／AXML 的 6 GHz HE20），7 款完成監聽與封包注入驗證**（其中 6 款兩頻皆達 30/30＝100%，僅限授權測試／自有網路）；MT7921AUN 的 AXM / AXML 監聽與注入則在 GX10 / kernel 6.17 上未驗證。全數免編譯、插上即用，是這批卡在 ARM64 上最大的共同優點。

## 常見問題（FAQ）

**Q：AWUS036AXM 在 Ubuntu 能注入（injection）嗎？**
A：在 GX10 / kernel 6.17 上未驗證。第二輪實測（ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 與 AWUS036AXML（MT7921AUN）的監聽模式、封包注入與 handshake 擷取皆列為未驗證。若在授權測試／自有網路需要已驗證的封包注入，請選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q：哪一款 ALFA 網卡在 Ubuntu 上 injection 成功率最高？**
A：第二輪實測（僅限授權測試／自有網路）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 GHz 與 5 GHz 皆達 30/30（100%）；AWUS036ACM 實測 73%（2.4 GHz）／90%（5 GHz）。

**Q：9 款 ALFA 網卡在 Ubuntu 24.04 需要另外裝驅動嗎？**
A：不需要。9 款在 kernel 6.17 上全部走 kernel 內建（in-kernel）驅動（rtw88 / rtw89 / mt76 家族），插上即被辨識，不需編譯 DKMS 模組。

**Q：ALFA 網卡在 Ubuntu 可以架 WPA3-SAE 的熱點嗎？**
A：可以。第二輪實測中 9 款皆完成 2.4 GHz 與 5 GHz（5G 80 MHz）WPA3-SAE AP 連線，AWUS036AXM 與 AWUS036AXML 另通過 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；AXM 僅在 6 GHz HE20 證實 WPA3 + HE，AXML 則於 2.4G HE20、5G HE80、6G HE20 皆有實測）。AWUS036ACHM 對舊款 iPhone 7 Plus 仍需 `sae_pwe=0`（第一輪）。

**Q：這份 Ubuntu 的測試結果，Kali Linux 使用者可以參考嗎？**
A：Kali Linux 基於 Debian/Ubuntu 體系，使用同一套 rtw88 / rtw89 / mt76 in-kernel 驅動，因此本文的驅動相容性與能力矩陣原則上可作為 Kali 使用者的參考依據；但本文實測平台為 Ubuntu 24.04，尚未在 Kali 上正式複測，結果請以日後複測為準。

## 延伸閱讀

本文為總表 Hub。以下深入文與逐卡實測陸續上線（連結施工中）：

- 《免裝驅動：在 Ubuntu（ARM64）上啟用 Monitor 與 AP 模式》 → [`/zh-tw/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/zh-tw/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- 《WPA3-SAE handshake 擷取實務（自有環境驗證）》 → [`/zh-tw/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/zh-tw/blog/alfa-wpa3-sae-handshake-capability-arm64/)

9 篇逐卡深入實測：

- [AWUS036ACM 單卡實測](/zh-tw/blog/awus036acm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACHM 單卡實測](/zh-tw/blog/awus036achm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACH 單卡實測](/zh-tw/blog/awus036ach-asus-gx10-ubuntu-test-report/)
- [AWUS036ACS 單卡實測](/zh-tw/blog/awus036acs-asus-gx10-ubuntu-test-report/)
- [AWUS036EACS 單卡實測](/zh-tw/blog/awus036eacs-asus-gx10-ubuntu-test-report/)
- [AWUS036AX 單卡實測](/zh-tw/blog/awus036ax-asus-gx10-ubuntu-test-report/)
- [AWUS036AXER 單卡實測](/zh-tw/blog/awus036axer-asus-gx10-ubuntu-test-report/)
- [AWUS036AXM 單卡實測](/zh-tw/blog/awus036axm-asus-gx10-ubuntu-test-report/)
- [AWUS036AXML 單卡實測](/zh-tw/blog/awus036axml-asus-gx10-ubuntu-test-report/)

---

*測試單位：Yopitek（ALFA Network 台灣經銷）｜ 測試平台：ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia ｜ 測試裝置：Apple iPhone 7 Plus（WPA3 另測 iPhone 15 Pro）｜ 測試環境：自有辦公室 Wi-Fi。本文為產品相容性與能力驗證，非針對第三方網路之操作教學。*
