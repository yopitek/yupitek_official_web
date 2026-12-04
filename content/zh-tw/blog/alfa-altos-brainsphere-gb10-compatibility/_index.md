---
title: "ALFA 無線網路卡是否支援 ALTOS BrainSphere GB10 F1"
date: 2026-09-03
draft: false
slug: "alfa-altos-brainsphere-gb10-compatibility"
tags:
  - "ALFA"
  - "Altos"
  - "BrainSphere-GB10"
  - "NVIDIA-GB10"
  - "AWUS036ACM"
  - "ARM64"
  - "DGX-OS"
categories:
  - "邊緣 AI / GPU 伺服器"
description: "ALFA 9 款 USB 網路卡在 ALTOS BrainSphere GB10 F1（GB10）的相容性：ASUS GX10 實測 kernel 6.17 全部使用內建驅動、插上即用免 DKMS；6 款兩頻注入達 30/30，AXM／AXML 監聽與注入未驗證。"
featureimage: ""
author: "benny-lai"
lastmod: 2026-12-02
---

> 📌 本文已依第二輪（2026-11-23～2026-12-02）GX10 實測更新：在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）上，Yopitek 代理的 9 款 ALFA 網路卡全部使用 kernel 內建驅動，插上即可用，不需 DKMS。完整數據見 [ALFA 9 款網路卡 ARM64 實測總表](/zh-tw/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。僅在 GX10 實測，其他 GB10 機型未逐台測試。

## 1. 問題摘要

客戶詢問：「ALFA 系列 USB 無線網路卡能否在 ALTOS BrainSphere GB10 F1（NVIDIA GB10 Grace Blackwell）AI 工作站上使用？」

簡短結論：ALTOS BrainSphere GB10 F1 與 NVIDIA DGX Spark 使用同一款 GB10 晶片與 NVIDIA kernel 系列。我們在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）實測 Yopitek 代理的 9 款 ALFA USB 網路卡（AWUS036ACM / ACHM / ACH / ACS / EACS / AX / AXER / AXM / AXML），全部使用 kernel 內建驅動，插上即可用，不需編譯或 DKMS。預期行為相同，但僅在 GX10 實測，ALTOS BrainSphere GB10 F1 未逐台測試。功能差異（第二輪 2026-11-23～2026-12-02）：9 款皆通過 2.4 & 5 GHz（5G 80 MHz）AP 與 WPA3-SAE（AXM／AXML 另實測通過 6 GHz HE20 WPA3 AP，6G HE80 為 AP 可啟動、用戶端未連上／未驗證）；7 款已驗證監聽與封包注入（其中 6 款兩頻 30/30＝100%，ACM 為 73%／90%，僅限授權測試／自有網路），MediaTek MT7921AUN 機型（AWUS036AXM / AXML）的監聽與注入在 GX10 / kernel 6.17 上未驗證。各卡驅動進入主線的最低 kernel 版本不同（ACM／ACHM 4.19、AXM／AXML 5.18、EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），低於該版本的舊 kernel 才需要社群 DKMS 驅動。注意：BrainSphere GB10 F1 的 USB 埠為 3 個 Type-C 資料埠 + 1 個 Type-C PD 輸入埠，ALFA 網路卡（AXML 除外）需使用 USB-C to USB-A 轉接器。

## 2. 分析目標硬體規格架構

### 2.1 ALTOS BrainSphere GB10 F1 硬體規格

| 項目 | 規格 |
|---|---|
| 產品名稱 | ALTOS BrainSphere GB10 F1（Acer / Altos Computing） |
| 核心晶片 | NVIDIA GB10 Grace Blackwell Superchip（DGX Spark 平台） |
| CPU | 20-core Arm（10× Cortex-X925 + 10× Cortex-A725），ARMv9.2-A |
| GPU | NVIDIA Blackwell 架構，6144 CUDA 核心，第五代 Tensor Core，第四代 RT Core |
| AI 效能 | 最高 1 PetaFLOP（FP4, Sparse）/ 1000 TOPS，支援最高 2000 億參數模型 |
| 系統記憶體 | 128GB LPDDR5x 統一記憶體（256-bit，273 GB/s） |
| 儲存 | 4TB NVMe M.2 SSD（自加密） |
| USB | 3× USB 3.2 Gen 2×2 Type-C（20Gbps，DP Alt Mode）+ 1× USB 3.2 Gen 2×2 Type-C（PD 輸入，180W EPR PD3.1） |
| 顯示輸出 | 1× HDMI 2.1a |
| 有線網路 | 1× 10GbE RJ45 + NVIDIA ConnectX-7 NIC（200G × 2 QSFP） |
| 無線網路 | Wi-Fi 7 + Bluetooth 5.4 with LE |
| 作業系統 | NVIDIA DGX OS（基於 Ubuntu Linux，kernel 6.x） |
| 架構 | aarch64（ARM64） |
| 尺寸 | 150 × 150 × 50 mm（1.13L） |
| 重量 | < 1.5 kg |
| 最大功耗 | 170W |
| 隨附軟體 | Altos aiGeni（一鍵 AI 開發平台，支援 TensorFlow / PyTorch / Jupyter / Ollama） |

> 規格查核：以上尺寸 / 重量 / 功耗 / USB 配置與 Altos 官方 Product Sheet PDF 一致（見第 10 節參考來源）。

### 2.2 軟體環境：NVIDIA DGX OS + Altos aiGeni

| 項目 | 內容 |
|---|---|
| 基礎 OS | Ubuntu Linux（NVIDIA 客製化，DGX OS） |
| Kernel | Linux 6.x |
| 架構 | aarch64（ARM64） |
| AI 平台 | Altos aiGeni（一鍵環境部署、自動備份、即時監控、智慧工具） |
| 預裝框架 | TensorFlow、PyTorch、Jupyter、Ollama |
| 套件管理 | apt |

### 2.3 與 DGX Spark 的差異

| 差異項 | BrainSphere GB10 F1 | NVIDIA DGX Spark |
|---|---|---|
| 隨附軟體 | Altos aiGeni AI 開發平台 | NVIDIA 參考軟體堆疊 |
| 機構設計 | Altos / Acer 客製化機殼 | NVIDIA 參考機殼 |
| 目標市場 | 企業 AI / 研究機構 / 教育 | 桌面 AI 開發 |
| 最大功耗 | 170W | 約 240W（含電源轉換） |

對 ALFA 相容性的影響：預期無影響（僅在 GX10 實測，其他 GB10 機型未逐台測試）。Altos aiGeni 是應用層軟體，不影響 kernel 驅動框架。USB 控制器、kernel 版本、驅動架構均與 DGX Spark 完全相同。

### 2.4 USB Type-C 轉接需求

BrainSphere GB10 F1 的 4 個 USB 埠均為 Type-C（3 個資料 + 1 個 PD 輸入），ALFA 全系列網路卡（除 AXML 為 USB-C 外）均為 USB Type-A，需使用轉接器。

## 3. 分析目前 ALFA 網路卡規格和晶片組

截至 2026 年 9 月，Yopitek 代理的 ALFA Network USB 無線網路卡產品線如下：

| 機型 | Wi-Fi 等級 | 晶片組 | 介面 | Linux 內建驅動（最低 kernel 版本） |
|---|---|---|---|---|
| AWUS036AXML | Wi-Fi 6E（6GHz HE20 WPA3 實測；2.4/5/6G 皆測 WPA3+HE） | MediaTek MT7921AUN | USB-C / USB 3.2（實測 5000M） | ✅ 內建（mt7921u，5.18+） |
| AWUS036AXM | Wi-Fi 6E（6GHz HE20 WPA3 實測；僅 6G HE20 證實 WPA3+HE） | MediaTek MT7921AUN | USB 3.2（USB 3 未驗證；經 USB 2.0 OTG 線測試） | ✅ 內建（mt7921u，5.18+） |
| AWUS036AX | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2（USB 3 未驗證；經 USB 2.0 OTG 線測試） | ✅ 內建（rtw89_8852bu，6.17+） |
| AWUS036AXER | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2（USB 3 未驗證；經 USB 2.0 OTG 線測試） | ✅ 內建（rtw89_8852bu，6.17+） |
| AWUS036ACH | Wi-Fi 5 (AC1200) | Realtek RTL8812AU | USB-C 3.0（實測 5000M，USB-C 直插） | ✅ 內建（rtw88_8812au，6.14+） |
| AWUS036ACHM | Wi-Fi 5 (AC600) | MediaTek MT7610U | USB 2.0 | ✅ 內建（mt76x0u，4.19+） |
| AWUS036ACM | Wi-Fi 5 (AC1200) | MediaTek MT7612U | USB 3.0（USB 3 未驗證；經 A 轉 C 轉接頭測試） | ✅ 內建（mt76x2u，4.19+） |
| AWUS036ACS | Wi-Fi 5 (AC600) | Realtek RTL8811AU | USB 2.0 | ✅ 內建（rtw88_8821au，6.14+） |
| AWUS036EACS | Wi-Fi 5 (AC600) + 藍牙 | Realtek RTL8821CU | USB 2.0 | ✅ 內建（rtw88_8821cu，6.2+） |

註：GX10 實測的 kernel 6.17 已內建全部 9 款驅動；各卡最低 kernel 版本不同（見上表括號）。kernel 低於該卡最低版本的舊系統，才需要安裝社群維護的 DKMS 驅動。

## 4. 適用機型與晶片組

### 4.1 推薦等級分類

| 推薦等級 | 機型（晶片組） | 說明 |
|---|---|---|
| ✅ 授權安全測試（兩頻 30/30） | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | 內建驅動免安裝；6 款在第二輪兩頻注入皆達 30/30（100%，僅限授權測試／自有網路）；第一輪端到端 WPA handshake `.22000` 已實證 |
| ✅ 推薦 | AWUS036ACM（MT7612U） | 內建驅動免安裝；monitor、第二輪注入（2.4 GHz 73%、5 GHz 90%）、5 GHz 80 MHz AP 與雙頻 WPA3 皆可用（2.4G WPA2 用戶端未連上） |
| ✅ 推薦（Wi-Fi 6） | AWUS036AX / AXER（RTL8832BU） | 內建驅動免安裝；第二輪兩頻注入皆達 30/30（100%），5G 80 MHz 與 WPA3 AP（AX 含 WPA3+HE；AXER 5G HE 用戶端未驗證） |
| ⚠️ Wi-Fi 6E AP／一般連線 | AWUS036AXML / AXM（MT7921AUN） | 內建驅動；實測通過 2.4/5/6 GHz HE20 WPA3 AP（6G HE80：AP 可啟動、用戶端未連上／未驗證；AXML 三頻 WPA3+HE，AXM 僅 6G HE20）；監聽與注入在 **GX10 / kernel 6.17 上未驗證** |

### 4.2 使用場景建議

| 使用場景 | 建議機型 | 說明 |
|---|---|---|
| 企業 AI 實驗室無線上網 | 9 款皆可（例如 AWUS036ACM / ACHM） | 全部為 kernel 內建驅動，插上即可用 |
| 無線滲透測試 / 安全研究 | AWUS036ACH / EACS / ACS / ACHM / AX / AXER | 第二輪兩頻注入皆 30/30（100%）、第一輪端到端 `.22000`（僅限授權測試／自有網路）；AXM / AXML 監聽與注入在 GX10 / kernel 6.17 上未驗證 |
| Wi-Fi 6 + AP 熱點 | AWUS036AX / AXER | 2x2、80MHz AP 實測可用 |
| 6GHz 頻段 | AWUS036AXML / AWUS036AXM | 兩款皆實測通過 6 GHz HE20 WPA3 AP（6G HE80：AP 可啟動、用戶端未連上／未驗證）；AXML 2.4/5/6G WPA3+HE，AXM 僅 6G HE20 |
| 不需要外接 WiFi | — | BrainSphere 已內建 Wi-Fi 7，一般上網不需外接 |

## 5. 環境需求

### 5.1 硬體需求

| 項目 | 需求 |
|---|---|
| USB 轉接器 | USB-C to USB-A 轉接器或傳輸線（AXML 除外），建議支援 USB 3.2 Gen 2×2 |
| 供電 | ALTOS 原廠 USB-C 電源供應器（180W EPR PD3.1） |

### 5.2 軟體需求

| 項目 | 需求 |
|---|---|
| DGX OS 版本 | 任意現役版本（kernel 6.x） |
| Kernel 版本 | kernel 6.17（實測 6.17.0-1014-nvidia）已內建全部 9 款網路卡的驅動，不需編譯工具；各卡最低版本不同（ACM／ACHM 4.19、AXM／AXML 5.18、EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），低於該版本才需安裝社群 DKMS 驅動 |
| 無線管理工具 | iw、network-manager（DGX OS 預設安裝） |
| aiGeni 注意事項 | 若使用 aiGeni 的容器環境，需確保 USB 裝置已正確掛載到容器（一般上網建議在 host OS 層級設定） |

## 6. 相容性判定

### Yopitek 代理的 ALFA 機型 × ALTOS BrainSphere GB10 F1 相容性矩陣

| 機型 | 晶片組 | 驅動（kernel 內建） | USB 偵測 | STA 上網 | AP 模式 | Monitor | 封包注入 | 安裝難度 | 綜合評價 |
|---|---|---|---|---|---|---|---|---|---|
| AWUS036EACS | RTL8821CU | rtw88_8821cu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ⭐ 最佳 |
| AWUS036ACH | RTL8812AU | rtw88_8812au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ⭐ 最佳 |
| AWUS036ACS | RTL8811AU | rtw88_8821au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ⭐ 最佳 |
| AWUS036ACHM | MT7610U | mt76x0u | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ⭐ 最佳 |
| AWUS036AX | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3+HE | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ✅ 良好 |
| AWUS036AXER | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 兩頻 30/30（100%） | 免安裝 | ✅ 良好 |
| AWUS036ACM | MT7612U | mt76x2u | ✅ | ✅ | ✅ 5G 80 MHz（2.4G 僅 WPA3） | ✅ | ✅ 2.4G 73%／5G 90% | 免安裝 | ✅ 良好 |
| AWUS036AXML | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 2.4/5/6G HE20 WPA3+HE | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | 免安裝 | ⚠️ Wi-Fi 6E AP／連線 |
| AWUS036AXM | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 6G HE20 WPA3+HE | ⚠️ GX10 / kernel 6.17 上未驗證 | ⚠️ GX10 / kernel 6.17 上未驗證 | 免安裝 | ⚠️ Wi-Fi 6E AP／連線 |

判定依據：第二輪（2026-11-23～2026-12-02；端到端 `.22000` 沿用第一輪）於 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）實機測試，測試對象為自有 Wi-Fi 與自有手機。ALTOS BrainSphere GB10 F1 使用同一款 GB10 與 NVIDIA kernel 系列，預期行為相同，但僅在 GX10 實測，ALTOS BrainSphere GB10 F1 未逐台測試。完整數據見 [ALFA 9 款網路卡 ARM64 實測總表](/zh-tw/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。

## 7. 超詳細 Step by Step 設定步驟

ALTOS BrainSphere GB10 F1 的安裝步驟與 NVIDIA DGX Spark 預期相同（步驟在 GX10 實測）。以下為精簡版，完整步驟請參考 [ALFA 無線網路卡是否支援 NVIDIA DGX Spark](https://yupitek.com/zh-tw/blog/alfa-nvidia-dgx-spark-compatibility/) 第 7 節。

### 7.1 MediaTek 晶片機型（AWUS036ACM / ACHM / AXM / AXML）

- 使用 USB-C to USB-A 轉接器（AXML 可直插），將 ALFA 網路卡插入 BrainSphere 的 USB-C 資料埠
- 確認偵測：`lsusb`
- 確認介面：`ip link show`（應自動出現 wlx 開頭的介面）
- 連線 WiFi：`nmcli dev wifi connect "SSID" password "密碼"`

### 7.2 Realtek 晶片機型（AWUS036ACH / ACS / EACS / AX / AXER）

kernel 6.17（GX10 實測版本）已內建全部 Realtek 機型的驅動，步驟與 MediaTek 機型相同，不需編譯（最低版本：EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17）：

```bash
# 1. 確認 kernel 版本 (6.17 以上即內建全部 Realtek 機型驅動; GX10 實測為 6.17.0-1014-nvidia)
uname -r

# 2. 插入網路卡後確認驅動已自動載入
lsusb
lsmod | grep -E "rtw88|rtw89"
ip link show

# 3. 連線 WiFi
nmcli dev wifi connect "SSID" password "密碼"
```

各機型自動載入的模組：ACH → `rtw88_8812au`、ACS → `rtw88_8821au`、EACS → `rtw88_8821cu`、AX / AXER → `rtw89_8852bu`。若 `uname -r` 低於該卡的最低版本（舊版系統），才需要安裝社群維護的 DKMS 驅動（例如 RTL8812AU 的 morrownr/8812au-20210820）。

### 7.3 監聽模式（滲透測試）

⚠️ 僅在自有或已取得授權的網路進行監聽與注入測試。

```bash
sudo apt install -y aircrack-ng
IF=wlx00c0caXXXXXX   # 換成 ip link 查到的介面名稱
sudo ip link set $IF down
sudo iw dev $IF set type monitor
sudo ip link set $IF up
sudo aireplay-ng --test $IF
```

- 不要執行 `airmon-ng check kill`：它會關閉 NetworkManager，讓主機對外斷線。
- AWUS036AXM / AXML 的監聽模式、封包注入與 handshake 擷取在 ASUS GX10 / kernel 6.17 上未驗證。
- hcxdumptool 被動掃描（第二輪）：剛重插後於 ACM、ACHM、ACH、AX、AXER（`README.md`）與 ACS（`matrix.yaml` r2）實測通過；經多輪監聽／AP 後重插可恢復。EACS、AXM、AXML 第二輪未驗證；端到端 `.22000`（第一輪）請使用 `airodump-ng` + `aireplay-ng`。

### 7.4 在 aiGeni 容器中使用 WiFi（進階）

若需在 Altos aiGeni 的 Docker 容器中使用 ALFA 網路卡：

1. 先在 host OS（DGX OS）確認驅動已自動載入並完成 WiFi 連線
2. 啟動容器時加入 `--network=host` 或掛載對應網路介面
3. 建議一般上網在 host OS 層級完成，容器透過 `--network=bridge` 共用網路

## 8. 常見錯誤與排解

| 症狀 | 可能原因 | 排解方式 |
|---|---|---|
| lsusb 看不到 ALFA 網路卡 | USB-C 轉接器不良 / 僅充電規格 | 更換支援資料傳輸的 USB 3.2 Gen 2×2 轉接器；嘗試不同 USB-C 埠 |
| MediaTek 晶片無 wlan 介面 | module 未自動載入 / firmware 缺失 | `sudo modprobe mt76x2u`；`sudo apt install linux-firmware`；檢查 `dmesg \| grep mt76` |
| Realtek 卡插上後沒有 wlan 介面 | kernel 低於該卡最低版本（EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），未內建對應驅動 | 以 `uname -r` 確認版本；升級 kernel，或在舊 kernel 安裝社群 DKMS 驅動 |
| 反覆切換 monitor／AP 後掃不到任何訊號 | RX 停滯（RX stall） | 拔插網路卡讓 USB 重新列舉 |
| EACS／AXML 重插後沒有 wlx 介面 | 藍牙＋Wi-Fi 複合裝置 probe 卡住 | 換一個 USB 埠重插 |
| WiFi 速度慢 | 轉接器僅支援 USB 2.0 | 更換 USB 3.2 Gen 2×2 轉接器 |
| 內建 Wi-Fi 7 與外接衝突 | 路由衝突 | `sudo nmcli radio wifi off` 停用內建 WiFi 後再使用外接 |
| aiGeni 容器中看不到 WiFi | 容器網路模式問題 | 使用 `--network=host`；或在 host OS 連線後讓容器共用網路 |
| 6GHz 無法使用 | Regulatory Domain 限制 | `sudo iw reg set US`；確認最新法規 |

## 9. 已知限制

- USB Type-C 轉接需求：除 AXML 外，所有 ALFA 網路卡需 USB-C to USB-A 轉接器
- MT7921AUN 機型（AWUS036AXM / AXML）：監聽模式、封包注入與 handshake 擷取在 GX10 / kernel 6.17 上未驗證；兩款皆實測通過 2.4 / 5 / 6 GHz HE20 WPA3 AP（6G HE80：AP 可啟動，用戶端未連上／未驗證；AXML 三頻 WPA3+HE，AXM 僅 6G HE20）
- 實測範圍：僅在 ASUS GX10（kernel 6.17.0-1014-nvidia）實測；ALTOS BrainSphere GB10 F1 未逐台測試，預期行為相同
- hcxdumptool 被動掃描（第二輪）：剛重插後於 ACM、ACHM、ACH、AX、AXER（`README.md`）與 ACS（`matrix.yaml` r2）通過；EACS、AXM、AXML 第二輪未驗證，多輪監聽／AP 後若停滯請重插。
- 內建 Wi-Fi 7 可能與外接衝突：BrainSphere 已內建 Wi-Fi 7 + BT 5.4
- AP 模式需手動設定：DGX OS 預設為開發環境
- 6GHz 法規限制：Wi-Fi 6E 可用性取決於法規區域
- 舊 kernel：kernel 低於該卡最低版本（EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17）的系統，Realtek 機型才需社群 DKMS 驅動，且每次 kernel 更新後需重新編譯
- aiGeni 容器隔離：若在 aiGeni 容器中使用 WiFi，需注意網路命名空間與裝置掛載；建議在 host OS 層級管理 WiFi
- Altos 軟體差異不影響相容性：aiGeni 為應用層平台，不影響 kernel USB WiFi 驅動相容性

反駁條件：以上判定以 DGX OS（Ubuntu 基底、kernel 6.x）為前提。若 Altos 未來改用非 Ubuntu 基底的自家 OS、或 DGX OS kernel major version 變動，內建驅動判定需重新實測。

## 10. 參考來源 URL

| 來源 | 說明 | URL | 查核狀態 | 查核日期 |
|---|---|---|---|---|
| ALTOS BrainSphere GB10 F1 官方 Product Sheet (PDF) | 硬體規格（170W / 50mm / USB 配置） | https://www.altoscomputing.com/filepic/pdf/Altos_BrainSphere_GB10_F1_Product_Sheet_TW.pdf | ✅ 已查核 | 2026-09-03 |
| Altos Computing 官方網站 | BrainSphere GB10 F1 產品資訊 | https://www.altoscomputing.com/en-Us | ✅ 已查核 | 2026-09-03 |
| NVIDIA DGX Spark 官方頁面 | GB10 平台資訊 | https://www.nvidia.com/en-us/products/workstations/dgx-spark/ | ✅ 已查核 | 2026-09-03 |
| morrownr/8812au GitHub | RTL8812AU Linux 驅動 | https://github.com/morrownr/8812au-20210820 | ✅ 已查核 | 2026-09-03 |
| ALFA 9 款網路卡 ARM64 實測總表（Yopitek） | ASUS GX10 + Ubuntu 24.04 ARM64 實機測試 | https://yupitek.com/zh-tw/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/ | ✅ 實測（第二輪） | 2026-12-02 |
| ALFA Network 產品總覽（Yopitek） | Yopitek 代理的 ALFA 產品規格 | https://yupitek.com/zh-tw/products/alfa/ | ✅ 已查核 | 2026-09-03 |

相關文章：[ALFA 無線網路卡是否支援 NVIDIA DGX Spark](https://yupitek.com/zh-tw/blog/alfa-nvidia-dgx-spark-compatibility/)｜[ALFA 無線網路卡是否支援 ASUS Ascent GX10](https://yupitek.com/zh-tw/blog/alfa-asus-ascent-gx10-compatibility/)｜[ALFA 無線網路卡是否支援 GIGABYTE AI TOP ATOM](https://yupitek.com/zh-tw/blog/alfa-gigabyte-ai-top-atom-compatibility/)｜[ALFA 無線網路卡是否支援 MSI EdgeXpert](https://yupitek.com/zh-tw/blog/alfa-msi-edgexpert-compatibility/)

免責聲明：本文相容性判定以第二輪（2026-11-23～2026-12-02）在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）的實機測試為基準。ALTOS BrainSphere GB10 F1 與 GX10 使用同一款 GB10 與 NVIDIA kernel 系列，預期行為相同，但未逐台測試。Altos aiGeni 為應用層軟體，不影響驅動相容性。GX10 實測的 kernel 6.17 已內建 ALFA 9 款網路卡的驅動（各卡最低版本不同），kernel 低於該卡最低版本時才需社群 DKMS 驅動。BrainSphere 已內建 Wi-Fi 7，外接 ALFA 主要用於滲透測試或特殊晶片組需求。監聽與注入僅限在自有或已取得授權的網路進行。
