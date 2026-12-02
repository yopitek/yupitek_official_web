---
title: "AWUS036AXM 單卡實測：MediaTek MT7921AUN（Wi-Fi 6 2x2）在 ASUS GX10 + Ubuntu 24.04（ARM64）的 Monitor・AP・WPA3 能力與 Injection 限制"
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
description: "AWUS036AXM（mt7921u）在 ASUS GX10／Ubuntu 24.04 ARM64 實測：2.4/5 GHz 與 6 GHz HE20 WPA3 AP 通過，監聽模式與封包注入在 GX10 / kernel 6.17 上未驗證。"
faq:
  - question: "AWUS036AXM 能做封包注入（packet injection）嗎？"
    answer: "在 GX10 / kernel 6.17 上未驗證。第二輪實測（2026-11-23～2026-12-02，ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 與 AWUS036AXML（MT7921AUN）的監聽模式、封包注入與 handshake 擷取皆列為未驗證。若在授權測試／自有網路需要已驗證的注入，請改選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "AWUS036AXM 適合拿來做滲透測試或 Kali 嗎？"
    answer: "AWUS036AXM 的監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證，且未於 Kali 實機測試。它已實測通過 2.4 / 5 / 6 GHz HE20 AP 與 WPA3 熱點；授權測試／自有網路若需已驗證注入，請選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "AWUS036AXM 在 Ubuntu 24.04 要另外裝驅動嗎？"
    answer: "不用。mt7921u 驅動在 kernel 6.17 內建，插上即辨識（USB ID 0e8d:7961），免 DKMS、免編譯。驅動不提供 IBSS（Ad-hoc）與 mesh 模式，這是限制而非設定問題。"
  - question: "AWUS036AXM 可以當 AP 開熱點嗎？支援 WPA3 嗎？"
    answer: "可以。第二輪實測（2026-11-23～2026-12-02；USB 3 未驗證，經 USB 2.0 OTG 線測試）中，AWUS036AXM 通過 2.4 GHz HT20、5 GHz 80 MHz 與 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；僅 6 GHz HE20 證實 WPA3 + HE）。STA＋AP 並行（VIF）於第一輪通過。"
  - question: "AWUS036AXM 的 monitor mode 好用嗎？"
    answer: "能進 monitor，2.4 GHz 與 5 GHz 都收得到 beacon，但接收偏弱、client 與 data 封包量少，建議鎖定單一頻道而非跳頻。要大範圍或長距離監聽，我們的測試中 AWUS036AXER 與 ACH 明顯更強。"
draft: false
---

{{< tldr >}}AWUS036AXM 在 ASUS GX10／Ubuntu 24.04 ARM64（第二輪 2026-11-23～2026-12-02；USB 3 未驗證，經 USB 2.0 OTG 線測試）通過 2.4 GHz HT20、5 GHz 80 MHz 與 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；僅 6 GHz HE20 證實 WPA3 + HE）；監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證。{{< /tldr >}}

Yopitek 是 ALFA Network 的台灣經銷商。這篇是 AWUS036AXM 的逐卡實測，目的很單純：把這張 Wi-Fi 6 網卡在 **ASUS GX10（ARM64）+ Ubuntu 24.04** 上「能做什麼、不能做什麼」量到清楚，讓選購的客戶不必靠規格表猜。

先把定位講明白：以下所有測試都在 Yopitek 自有設備、自有辦公室 Wi-Fi 上完成，對象是我們自己的測試手機。這是經銷商對產品相容性與能力邊界的硬體驗證，不是針對第三方網路的攻擊教學。文中不提供任何對外部網路的操作步驟；monitor 與注入相關的量測，一律在自有封閉環境、對自有裝置進行。

這張卡最需要先知道的一件事：**它的監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證**。若你的授權測試／自有網路需要已驗證注入，請見第四、第五節；如果你要的是穩定連線與架設 2.4 / 5 / 6 GHz HE20 WPA3 AP，AWUS036AXM 是一張稱職的卡。

## 一、卡片與測試平台

AWUS036AXM 採用 MediaTek **MT7921AUN** 晶片，走 kernel 內建的 **mt7921u** 驅動（**Wi-Fi 6E、2x2**；USB 3 未驗證，經 USB 2.0 OTG 線測試）。第二輪實測中，AXM 與 AXML 皆通過 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證）。WPA3 + HE 的差別：**AXM** 僅在 6 GHz HE20 證實 WPA3 + HE，而 **AXML**（USB-C 實測 5000M）於 2.4G HE20、5G HE80、6G HE20 三頻皆有實測。

- **運算平台**：ASUS GX10（ARM64 / aarch64）
- **作業系統**：Ubuntu 24.04 LTS
- **核心版本**：kernel 6.17.0-1014-nvidia
- **測試裝置**：Apple iPhone 7 Plus（WPA3-SAE 與 VIF 另以 iPhone 15 Pro 複測）
- **測試環境**：自有辦公室 Wi-Fi，SSID `YUPITEK`，2.4GHz ch5 / 5GHz ch36
- **測試期間**：第二輪 2026-11-23 至 2026-12-02 實機量測（標註「第一輪」項目如 VIF 沿用第一輪）

## 二、硬體與驅動（免裝即用）

mt7921u 驅動已內建於 kernel 6.17，AWUS036AXM 插上 GX10 就被辨識，不需要 DKMS、不需要自行編譯任何第三方驅動。這是這代 MediaTek 卡在 ARM64 上最省事的地方。

| 項目 | 內容 |
|---|---|
| 型號 | AWUS036AXM |
| 晶片 | MediaTek MT7921AU |
| USB ID | `0e8d:7961` |
| 驅動（in-kernel） | `mt7921u` |
| 世代 / 串流 | Wi-Fi 6（802.11ax）/ 2x2 |
| 介面模式 | managed / AP / AP-VLAN / monitor / P2P-client / P2P-GO / P2P-device |
| 不支援模式 | IBSS（Ad-hoc）、Mesh（802.11s） |

確認網卡被辨識：

```bash
lsusb | grep 0e8d:7961
```

預期輸出為 `ID 0e8d:7961 MediaTek Inc. Wireless_Device`。另外留意一下，`iw phy info` 列出的介面模式裡沒有 IBSS 與 mesh point，這是 mt7921u 的先天限制，不是設定問題；要跑 mesh / IBSS 的場景，改用 `mt76` 的 AWUS036ACM / ACHM。

## 三、實測能力：AP / WPA3（含 6 GHz HE20）與監聽／注入未驗證說明

先看核心能力矩陣（第二輪：2026-11-23～2026-12-02），後面逐項拆解。

| 能力項目 | 2.4 GHz | 5 GHz | 6 GHz / 實測備註 |
|---|---|---|---|
| Monitor（監聽） | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | GX10 / kernel 6.17 上未驗證 |
| **Injection（注入）** | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | GX10 / kernel 6.17 上未驗證 |
| AP（熱點） | ✅ HT20 | ✅ 80 MHz | ✅ 6G HE20（6G HE80：AP 可啟動，用戶端未連上／未驗證） |
| WPA3-SAE | ✅ | ✅ | ✅ 2.4 / 5 / 6 GHz（僅 6 GHz HE20 證實 WPA3 + HE） |
| VIF（STA + AP）（第一輪） | ✅ | ✅ | 一卡雙用，STA 端 ping 17 ms（第一輪） |

### Monitor（監聽）✅ 可用，但接收偏弱

2.4GHz 與 5GHz 都能切進 monitor 模式，也都收得到 beacon。但要誠實說：AWUS036AXM 的接收明顯比同平台的 AWUS036ACM / ACHM 弱，實測 frame 數偏少，client 與 data 封包擷取量不多。實務上建議**鎖定單一頻道**側錄，不要跳頻，收穫會穩定一些。

還有一個容易誤判的點：monitor 模式下 `txpower` 會回報 3 dBm，這是回報假象（硬體實際 TX 約 20 dBm，已由 `txpower_sku` 驗證），不代表發射真被壓到那麼低。AWUS036AXM 本來就不是為大範圍側錄設計的；要掃得廣、收得遠，就看天線調校更強、跳頻更積極的 AWUS036AXER，或雙天線高增益的 AWUS036ACH，這兩張在同平台的 monitor 收訊明顯更強。

### AP（熱點）✅ 這是 AXM 最拿手的場景

2.4GHz 開 AP 可同時開 802.11n（HT20），iPhone 7 Plus 連入協商到 MCS 7、authorized。5GHz 可開到 **VHT 80 MHz**，iPhone 連入為 VHT-NSS2、authorized。無論 2.4G 或 5G，AWUS036AXM 當熱點都穩定，這是它在本平台最值得買單的能力。

### WPA3-SAE ✅

AP 端開 WPA3-SAE，iPhone 7 Plus 成功連入，MFP（Management Frame Protection）顯示 `yes`。實務提醒：設 `sae_pwe=0` 可相容 iPhone 7 Plus 這類較舊裝置；若設 `sae_pwe=2`，舊 iPhone 可能連不上。

### VIF（STA + AP 一卡兩用）✅

AWUS036AXM 可以同時當 STA 連上既有 Wi-Fi，又開一個 AP 虛擬介面（VIF）。實測 iPhone 15 Pro 連入 AP VIF 時，STA 這端對 `YUPITEK` 的 ping 約 17 ms，連線正常。對「一張卡同時上網又分享熱點」的需求是可用的。

### Monitor、Injection 與 Handshake ⚠️ GX10 / kernel 6.17 上未驗證

在第二輪實測（2026-11-23～2026-12-02，ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM（與同為 MT7921AUN 的 AWUS036AXML）的監聽模式、封包注入、`hcxdumptool` 與 WPA handshake 擷取皆列為 **GX10 / kernel 6.17 上未驗證**。若在授權測試／自有網路需要已驗證的監聽或封包注入，請改選其餘 7 款已驗證機型（AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM）。

至於進階功能，整理如下：

| 進階功能 | 狀態 | 說明 |
|---|---|---|
| WPA handshake 擷取 | ⚠️ | GX10 / kernel 6.17 上未驗證；授權測試／自有網路請改用 ACM / ACHM / ACH / ACS / EACS / AX / AXER |
| VIF（STA + AP） | ✅ | 一卡兩用可用 |
| Active monitor | 🟡 | `set monitor active` 被接受，ACK 未驗證 |
| Ad-hoc（IBSS） | N/A | mt7921u 不支援 |
| Mesh（802.11s） | N/A | mt7921u 不支援 |
| Wi-Fi Direct（P2P） | ⬜ | 驅動宣告支援，缺第二台設備未測 |

### 操作安全與實務提醒

幾個在 GX10 上操作這張卡的實務重點，先講在前面可以少踩雷：

- **別切斷自己的網路**：絕對不要執行 `airmon-ng check kill`，它會關掉 NetworkManager、讓整台 GX10 斷網。操作時只動外接的 `wlx*` 介面，不要碰 GX10 內建的對外上網主線。
- **AP 密碼要 8 碼以上**：否則 hostapd 會回 `invalid WPA passphrase length` 而起不來。
- **手機掃不到 SSID 時**：把網卡拔插一次重置、或把手機靠近即可解決（monitor 模式回報的 3 dBm 是假象、非真實功率，並非主因）。
- **RX stall 排除**：反覆切換 monitor / AP 之後若突然掃不到任何東西，多半是 RX stall，拔插網卡一次即可復原（介面名以 MAC 命名、不會改變）。

## 四、適合與不適合的用途

把上面的量測收斂成一句話：AWUS036AXM 是張優秀的「連線 / AP」卡，但不是「注入 / 攻防」卡。

**適合的用途**

- 穩定的日常連線（Wi-Fi 6、2x2）
- 架設 2.4 GHz / 5 GHz（80 MHz）/ 6 GHz HE20 WPA3 AP 熱點（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證）
- WPA3-SAE 相容性驗證與佈建測試
- STA + AP 一卡兩用（VIF）
- 被動側錄 beacon 的輕量 monitor 需求

**不適合的用途（避雷）**

- injection / deauth
- WPA handshake 擷取、主動式攻防演練
- 需要 IBSS（Ad-hoc）或 Mesh 的實驗
- 需要長距離、高靈敏度的大範圍 monitor 側錄

**選購前重要提醒**：若授權測試／自有網路用途涉及 **監聽模式、封包注入或 handshake 擷取**，請留意 **AWUS036AXM 與 AWUS036AXML（MT7921AUN）在 GX10 / kernel 6.17 上未驗證**。請將 AXM / AXML 用於 Wi-Fi 6E AP（2.4 / 5 / 6 GHz HE20 WPA3）與一般連線場景，注入用途請改選 7 款已驗證機型。

## 五、選型建議（純 AP／連線）

| 你的需求 | 建議選擇 | 理由 |
|---|---|---|
| 純 AP / 穩定連線（不需注入） | **AWUS036AXM** / AWUS036AXML | MediaTek 連線穩定，AP 與 WPA3 表現好 |
| 滲透測試（injection + handshake） | AWUS036EACS / AWUS036ACH / AWUS036ACS | 兩頻注入可用，端到端 handshake 跑得通 |
| 最強接收 / 長距離 monitor | AWUS036AXER / AWUS036ACH | AXER 跳頻掃描積極，ACH 雙天線高增益 |
| Wi-Fi 6 + AP 且要注入 | AWUS036AX / AWUS036AXER | 2x2 VHT80，AP 穩定且注入可用 |
| mesh / IBSS 實驗 | AWUS036ACM / AWUS036ACHM | `mt76` 驅動單機可建立 |

一句白話：要穩定連線、要當 AP，AWUS036AXM 很稱職；只要牽涉注入或 handshake，就換 Realtek 的 EACS / ACH / ACS。同一批卡在 ARM64 上的完整比較，以及 9 款 Monitor / Injection / AP / WPA3 全矩陣，請見總表 Hub：

- [2026 最完整實測：9 款 ALFA 無線網卡在 ASUS GX10（ARM64 / Ubuntu 24.04）全矩陣](/zh-tw/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)

再次強調定位：本文所有 monitor / 注入相關的量測，全部在 Yopitek 自有封閉環境、對自有測試裝置進行，用途是驗證產品能力與相容性邊界，不提供也不建議對任何第三方網路進行上述操作。

## 常見問題（FAQ）

**Q1. AWUS036AXM 能做封包注入（packet injection）嗎？**
在 GX10 / kernel 6.17 上未驗證。第二輪實測（2026-11-23～2026-12-02）中，AWUS036AXM 與 AWUS036AXML（MT7921AUN）的監聽模式、封包注入與 handshake 擷取皆列為未驗證。授權測試／自有網路若需已驗證注入，請選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q2. AWUS036AXM 適合拿來做滲透測試或 Kali 嗎？**
AWUS036AXM 的監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證，且未於 Kali 實機測試。它已實測通過 2.4 / 5 / 6 GHz HE20 AP 與 WPA3 熱點；授權測試／自有網路若需已驗證注入，請選 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q3. AWUS036AXM 在 Ubuntu 24.04 要另外裝驅動嗎？**
不用。mt7921u 驅動在 kernel 6.17 內建，插上即辨識（USB ID `0e8d:7961`），免 DKMS、免編譯。驅動不提供 IBSS（Ad-hoc）與 mesh 模式，這是限制而非設定問題。

**Q4. AWUS036AXM 可以當 AP 開熱點嗎？支援 WPA3 嗎？**
可以。第二輪實測（2026-11-23～2026-12-02；USB 3 未驗證，經 USB 2.0 OTG 線測試）中，AWUS036AXM 通過 2.4 GHz HT20、5 GHz 80 MHz 與 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可啟動，用戶端未連上／未驗證；僅 6 GHz HE20 證實 WPA3 + HE）。STA＋AP 並行（VIF）於第一輪通過。

**Q5. AWUS036AXM 的 monitor mode 好用嗎？**
能進 monitor，2.4 GHz 與 5 GHz 都收得到 beacon，但接收偏弱、client 與 data 封包量少，建議鎖定單一頻道而非跳頻。要大範圍或長距離監聽，我們的測試中 AWUS036AXER 與 ACH 明顯更強。

## 六、延伸閱讀

以下相關文章陸續上線（連結施工中）：

- 《免裝驅動：在 Ubuntu（ARM64）上啟用 Monitor 與 AP 模式》 → [`/zh-tw/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/zh-tw/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- 《WPA3-SAE 能力與 handshake 實務（自有環境驗證）》 → [`/zh-tw/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/zh-tw/blog/alfa-wpa3-sae-handshake-capability-arm64/)
- 《AWUS036AXML 單卡實測（同 MT7921 晶片 + BT）》 →（施工中）

---

*測試單位：Yopitek（ALFA 經銷）｜ 平台：ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17 ｜ 測試裝置：Apple iPhone 7 Plus（WPA3 / VIF 另測 iPhone 15 Pro）*
