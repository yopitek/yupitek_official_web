---
title: "2026 最完整实测：9 款 ALFA 无线网卡在 ASUS GX10（ARM64 / Ubuntu 24.04）的 Monitor・Injection・AP 全矩阵"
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
description: "实测 9 款 ALFA Wi-Fi USB 网卡在 Ubuntu 24.04 ARM64（GX10）的 Monitor、Injection、AP 与 WPA3-SAE 表现，含 Kali 常用工具兼容性与选型建议，AWUS036ACH / EACS 注入达 100%。"
faq:
  - question: "AWUS036AXM 在 Ubuntu 能注入（injection）吗？"
    answer: "在 GX10 / kernel 6.17 上未验证。第二轮实测（ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证。若在授权测试／自有网络需要已验证的数据包注入，请选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "哪一款 ALFA 网卡在 Ubuntu 上 injection 成功率最高？"
    answer: "第二轮实测（仅限授权测试／自有网络）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 GHz 与 5 GHz 皆达 30/30（100%）数据包注入；AWUS036ACM 实测 73%（2.4 GHz）／90%（5 GHz）。"
  - question: "9 款 ALFA 网卡在 Ubuntu 24.04 需要另外装驱动吗？"
    answer: "不需要。9 款在 kernel 6.17 上全部走 kernel 内置（in-kernel）驱动（rtw88 / rtw89 / mt76 家族），插上即被辨识，不需编译 DKMS 模块。"
  - question: "ALFA 网卡在 Ubuntu 可以架 WPA3-SAE 的热点吗？"
    answer: "可以。第二轮实测中 9 款皆完成 2.4 GHz 与 5 GHz（含 5G 80 MHz）WPA3-SAE AP 连接，AWUS036AXM 与 AWUS036AXML 另实测通过 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证；AXM 仅在 6 GHz HE20 证实 WPA3 + HE，AXML 则于 2.4G HE20、5G HE80、6G HE20 皆有实测）。AWUS036ACHM 对旧款 iPhone 7 Plus 仍需 sae_pwe=0（第一轮）。"
  - question: "这份 Ubuntu 的测试结果，Kali Linux 用户可以参考吗？"
    answer: "Kali Linux 基于 Debian/Ubuntu 体系，使用同一套 rtw88 / rtw89 / mt76 in-kernel 驱动，因此本文的驱动兼容性与能力矩阵原则上可作为 Kali 用户的参考依据；但本文实测平台为 Ubuntu 24.04，尚未在 Kali 上正式复测，结果请以日后复测为准。"
draft: false
---

## 重点摘要（TL;DR）

Yopitek（ALFA Network 台湾经销）在 ASUS GX10（ARM64 / Ubuntu 24.04 / kernel 6.17）完成第二轮（2026-11-23～2026-12-02）9 款 ALFA USB 无线网卡实测：9 款皆通过 2.4／5 GHz AP 与 WPA3-SAE（AXM／AXML 含 6 GHz HE20），7 款验证监听与数据包注入（其中 6 款两频皆达 30/30＝100%，仅限授权测试／自有网络），MT7921AUN 的 AWUS036AXM／AWUS036AXML 监听与注入在 GX10 / kernel 6.17 上未验证。

- **Monitor 与 Injection 7 款已验证**（仅限授权测试／自有网络）：ACH、EACS、ACS、ACHM、AX、AXER 共 6 款在 2.4 & 5 GHz 皆达 **30/30（100%）**；ACM 实测 **73%（2.4 GHz）／90%（5 GHz）**。
- **MT7921AUN（AXM / AXML）**：监听模式、数据包注入与 handshake 截取在 **GX10 / kernel 6.17 上未验证**。
- **端到端 handshake（截取 → 转出 `.22000`）（第一轮 / round 1）已实证 7 款**：ACM、ACHM、ACH、ACS、EACS、AX、AXER。
- **AP 与 WPA3-SAE 9 款全员过关**：9 款皆完成 2.4 & 5 GHz（5G 80 MHz）WPA3-SAE AP（ACM 2.4G 仅 WPA3，WPA2 客户端未连上；AXM / AXML 另实测 6 GHz HE20 WPA3 AP，6 GHz HE80 为 AP 可启动、客户端未连上／未验证）。
- **ARM64 免编译**：9 款全走 kernel 6.17 内置驱动，插上即用、免 DKMS。

Yopitek 是 ALFA Network 的台湾经销商。客户选购 USB 无线网卡时，最常问的三个问题几乎都一样：「这张卡在我的 Linux 环境能不能进 monitor mode？能不能做 injection？能不能架 AP？」与其凭规格表回答，我们直接把 Yupitek 代理的 9 款 ALFA 网卡搬上自家实验桌，在 **ASUS GX10（ARM64）** 搭配 **Ubuntu 24.04 LTS** 的环境逐张实测，把 Monitor、Injection、AP、WPA3-SAE 四条能力线一次拉出来比较，并且诚实标注哪几张「在这个平台做不到什么」。

需要先讲清楚定位：本文所有测试都在 Yopitek 自有的设备与自有办公室 Wi-Fi 上完成，对象是我们自己的测试手机。这是经销商对产品兼容性与能力边界的硬件验证，不是针对第三方网络的攻击教学。文中不提供任何对外部网络的操作步骤；injection 与 handshake 相关能力，一律在自有封闭环境、对自有设备量测。

这是一篇总表型的 Hub 文章。每一张卡的逐步设置与完整证据，会另外拆成单卡深入文（见文末延伸阅读）。

## 测试平台与方法

- **运算平台**：ASUS GX10（ARM64 / aarch64）
- **操作系统**：Ubuntu 24.04 LTS
- **内核版本**：kernel 6.17.0-1014-nvidia
- **驱动策略**：9 款全部使用 kernel 内置（in-kernel）驱动，插上即辨识，不安装任何第三方 DKMS 模块
- **测试设备**：Apple iPhone 7 Plus（WPA3-SAE 兼容性另以 iPhone 15 Pro 复测）
- **测试环境**：自有办公室 Wi-Fi，SSID `YUPITEK`，2.4GHz ch5 / 5GHz ch36、ch157
- **测试期间**：第二轮 2026-11-23 至 2026-12-02 实机量测（标注「第一轮／round 1」之端到端 `.22000` handshake、VIF、active monitor、IBSS、Mesh 与工具矩阵沿用第一轮结果）

方法上，我们对每张卡都跑同一组流程：先确认驱动加载与接口生成（`wlx*`），再依序验证 2.4GHz / 5GHz 的 monitor、injection、AP 与 WPA3-SAE 连接，最后对自有测试手机做端到端 handshake 截取链路的验收。每一项结果都以实际量到的数字或状态记录，不以规格书推测。

本文表格采用以下图例：

> ✅ 通过 ｜ 🟡 部分或单机可成立 ｜ ⚠️ 有限制 ｜ ❌ 不支持或测试失败 ｜ N/A 驱动不具此模式 ｜ ⬜ 未测（缺第二台设备）

## 一、硬件与驱动对照

先看 9 款的硬件底细与在 kernel 6.17 上实际挂载的驱动。

| # | 型号 | 芯片 | USB ID | 驱动（in-kernel） | 固件 | 世代 / 串流 | 备注 |
|---|---|---|---|---|---|---|---|
| 1 | **AWUS036ACM** | MediaTek MT7612U | — | `mt76x2u`（≥4.19） | — | Wi-Fi 5 / 2T2R | USB 3 未验证（经 A 转 C 转接头测试） |
| 2 | **AWUS036ACHM** | MediaTek MT7610U | — | `mt76x0u`（≥4.19） | — | Wi-Fi 5 / 1T1R（AC600） | USB 2.0，单天线 |
| 3 | **AWUS036ACH** | Realtek RTL8812AU | `0bda:8812` | `rtw88_8812au`（≥6.14） | — | Wi-Fi 5 / 2T2R（AC1200） | USB-C 直插实测 5000M，双天线高增益 |
| 4 | **AWUS036ACS** | Realtek RTL8811AU | `0bda:0811` | `rtw88_8821au`（≥6.14） | 42.4.0 | Wi-Fi 5 / 1x1 | USB 2.0，轻量随身 |
| 5 | **AWUS036EACS** | Realtek RTL8821CU | `0bda:c820` | `rtw88_8821cu`（≥6.2） | 24.11.0 | Wi-Fi 5 / 1x1 | USB 2.0，BT + WiFi 复合 |
| 6 | **AWUS036AX** | Realtek RTL8832BU | — | `rtw89_8852bu`（≥6.17） | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 未验证（经 USB 2.0 OTG 线测试） |
| 7 | **AWUS036AXER** | Realtek RTL8832BU | — | `rtw89_8852bu`（≥6.17） | rtw8852b | Wi-Fi 6 / 2x2 | USB 3 未验证（经 USB 2.0 OTG 线测试），内嵌天线（Nano） |
| 8 | **AWUS036AXM** | MediaTek MT7921AUN | — | `mt7921u`（≥5.18） | — | Wi-Fi 6E / 2x2 | USB 3 未验证（经 USB 2.0 OTG 线测试） |
| 9 | **AWUS036AXML** | MediaTek MT7921AUN | — | `mt7921u`（≥5.18） | — | Wi-Fi 6E / 2x2 | USB-C 实测 5000M，+ BT |

几个重点：

**两大驱动阵营。** 9 款分属 MediaTek（`mt76x2u` / `mt76x0u` / `mt7921u`）与 Realtek（`rtw88_*` / `rtw89_8852bu`）两套 in-kernel 驱动。芯片世代涵盖 Wi-Fi 5（6 款）与 Wi-Fi 6（3 款：AX、AXER 走 `rtw89_8852bu`；AXM、AXML 走 `mt7921u`）。

**ARM64 上最实际的优势是「免编译」。** 这 9 款在 kernel 6.17 全走 in-kernel 驱动，插上即被辨识，不需要在 aarch64 上处理 out-of-tree DKMS 模块。这点在 ARM64 上特别有感：许多第三方 Realtek 驱动缺 aarch64 的 prebuilt，往往得自源代码编译、对核版，踩雷概率高。这批卡直接免除这段流程。

**同芯片不同型号。** AWUS036AX 与 AWUS036AXER 是同一颗 RTL8832BU、同一支 `rtw89_8852bu` 驱动，差别在天线设计（AXER 采内嵌天线 Nano 设计，无 RP-SMA），这会反映在后面的收讯与注入数字上。

**两款是 BT + WiFi 复合设备。** AWUS036EACS（RTL8821CU）与 AWUS036AXML（MT7921AUN）同时带蓝牙，这个特性在重插卡时有个实务副作用，后面「平台注意事项」会说明。

## 二、内核能力矩阵：Monitor / Injection / AP / WPA3

这是本文的主表，也是选型时最该先看的一张。

| # | 型号 | Monitor 2.4G | Monitor 5G | **Injection 2.4G** | **Injection 5G** | AP 2.4G | AP 5G | WPA3-SAE |
|---|---|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ | ✅ | ✅ 73% | ✅ 90% | ⚠️ 仅 WPA3（WPA2 客户端未连上） | ✅ 80 MHz | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 2 | AWUS036ACHM | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ 80 MHz | ✅* 2.4 & 5 GHz（5G 80 MHz） |
| 3 | AWUS036ACH | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ 80 MHz | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 4 | AWUS036ACS | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 5 | AWUS036EACS | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20 | ✅ **80 MHz** | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 6 | AWUS036AX | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20/HE | ✅ 80 MHz（HE） | ✅ 2.4 & 5 GHz（含 WPA3 + HE） |
| 7 | AWUS036AXER | ✅ | ✅ | ✅ **30/30（100%）** | ✅ **30/30（100%）** | ✅ HT20/HE | ✅ 80 MHz（5G HE 客户端未验证） | ✅ 2.4 & 5 GHz（5G 80 MHz） |
| 8 | AWUS036AXM | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ✅ HT20 | ✅ 80 MHz / 6G HE20（6G HE80：AP 可启动，客户端未连上／未验证） | ✅ 2.4 / 5 / 6 GHz（仅 6 GHz HE20 证实 WPA3 + HE） |
| 9 | AWUS036AXML | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | ✅ HT20/HE20 | ✅ HE80 / 6G HE20（6G HE80：AP 可启动，客户端未连上／未验证） | ✅ 2.4 / 5 / 6 GHz（2.4G HE20、5G HE80、6G HE20 皆实测 WPA3 + HE） |

> \* AWUS036ACHM 的 WPA3 对旧款 iPhone 7 Plus 需设 `sae_pwe=0`（第一轮）；`sae_pwe=2` 时 iPhone 7 Plus 连不上。
>
> 第二轮实测（2026-11-23～2026-12-02）：9 款皆通过 2.4 & 5 GHz（5G 80 MHz）WPA3-SAE AP，AXM／AXML 另通过 6 GHz HE20 WPA3 AP。监听与数据包注入仅限授权测试／自有网络。

逐项解读：

**Monitor：7 款已验证（仅限授权测试／自有网络）。** 在 2.4 GHz 与 5 GHz，ACM、ACHM、ACH、ACS、EACS、AX、AXER 共 7 款皆通过监听模式验证；MT7921AUN 的 AXM / AXML 在 **GX10 / kernel 6.17 上未验证**。

**Injection：第二轮共 6 款两频皆达 30/30（100%）。** Realtek `rtw88`（ACH、ACS、EACS）、Realtek `rtw89`（AX、AXER）以及 MediaTek `mt76x0u`（ACHM）在 2.4 GHz 与 5 GHz 皆实测达 **30/30（100%）**；MediaTek `mt76x2u`（ACM）则为 **73%（2.4 GHz）／90%（5 GHz）**。

**MT7921AUN（AXM / AXML）实测边界：GX10 / kernel 6.17 上未验证。** 第二轮实测中，AWUS036AXM 与 AWUS036AXML 的监听模式、数据包注入与 handshake 截取皆标记为 **GX10 / kernel 6.17 上未验证**。若在授权测试／自有网络需要已验证的数据包注入或 handshake 截取，请从上述 7 款已验证机型挑选。

**AP 与 WPA3：9 款全数过关（含 5G 80 MHz 与 AXM／AXML 的 6 GHz HE20）。** 9 款皆完成 5 GHz 80 MHz AP 与 2.4 & 5 GHz WPA3-SAE AP（ACM 2.4G 仅 WPA3，WPA2 客户端未连上；AXER 5G HE 客户端未验证）。6 GHz 方面，AXM 与 AXML 皆通过 6 GHz HE20 WPA3 AP，而 **6 GHz HE80** 皆为 **AP 可启动，客户端未连上（未验证）**。WPA3 + HE 亦须区分：**AXM** 仅在 6 GHz HE20 证实 WPA3 + HE，**AXML** 则于 2.4G HE20、5G HE80、6G HE20 三频皆有实测。AWUS036ACHM 对旧款 iPhone 7 Plus 仍需 `sae_pwe=0`（第一轮）。

## 三、高级功能与 handshake 能力摘要

把范围再拉深一层，看 handshake 端到端、虚拟接口（VIF）、active monitor 与 mesh / IBSS——**本节项目皆为第一轮（round 1）实测结果，第二轮未重测**。

| # | 型号 | WPA handshake 截取（第一轮） | VIF（第一轮） | Active monitor（第一轮） | Ad-hoc（IBSS）（第一轮） | Mesh（802.11s）（第一轮） |
|---|---|---|---|---|---|---|
| 1 | AWUS036ACM | ✅ **端到端**（.22000）（第一轮） | ✅ STA+AP / AP+mon | 🟡 可设置，ACK 未验 | 🟡 单机 | 🟡 单机 |
| 2 | AWUS036ACHM | ✅ **端到端**（.22000，于 5 GHz ch36）（第一轮） | ✅ | 🟡 | 🟡 单机 | 🟡 单机 |
| 3 | AWUS036ACH | ✅ **端到端**（.22000）（第一轮） | ✅ STA+mon | ❌ -95 | 🟡 单机 | ❌ -95 |
| 4 | AWUS036ACS | ✅ **端到端**（.22000）（第一轮） | ✅ | ❌ -95 | ❌ | ❌ -95 |
| 5 | AWUS036EACS | ✅ **端到端**（.22000，79 ACKs）（第一轮） | 🟡 被动 monitor + managed 同频道并存（software monitor）；不支持独立双 VIF | ❌ -95 | ❌ | ❌ -95 |
| 6 | AWUS036AX | ✅ **端到端**（.22000）（第一轮） | ✅ STA+AP | N/A | N/A | N/A |
| 7 | AWUS036AXER | ✅ **端到端**（.22000）（第一轮） | ✅ STA+AP | N/A | N/A | N/A |
| 8 | AWUS036AXM | ⚠️ GX10 / kernel 6.17 上未验证 | ✅ | 🟡 | N/A | N/A |
| 9 | AWUS036AXML | ⚠️ GX10 / kernel 6.17 上未验证 | ✅ | 🟡 | N/A | N/A |

这里的「端到端」有明确定义：用该卡对 **Yopitek 自有的 iPhone 7 Plus**（连在自家 `YUPITEK` SSID 上）运行 injection，截取完整的 4-way handshake（M1–M4），再用 `hcxpcapngtool --all` 转成 hashcat 的 `.22000` 格式。整条链路能不能跑通，才是「渗透测试能力」的验收点，不是「能进 monitor」就算。

- **端到端通过（第一轮，9 款中的 7 款，仅限授权测试／自有网络）**：ACM、ACHM、ACH、ACS、EACS、AX、AXER 在第一轮实测皆成功产出 `.22000`，其中 EACS 收到 79 个 ACK，ACH 转出 47 行 hashline（第一轮），ACHM 在 5 GHz（ch36）完成，ACM 亦完成端到端。
- **GX10 / kernel 6.17 上未验证**：AXM / AXML 的监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证。
- **VIF（虚拟接口并存）**：9 款都支持某种形式的多接口并存；Realtek rtw89 可同时跑 STA + AP，而 EACS 仅支持被动 monitor 与 managed 同频道并存（software monitor），不支持独立双 VIF。
- **Active monitor（带 ACK 回报）**：`rtw88` 的 ACH / ACS / EACS 回报 -95（不支持）；`rtw89` 的 AX / AXER 驱动不具此模式（N/A）；`mt76` / `mt7921u` 为部分可（🟡）。
- **Mesh（802.11s）**：只有 `mt76` 的 ACM / ACHM 能在单机创建（🟡，需第二台卡才能完整互连验证）；Realtek `rtw88` 回 -95 不支持、`rtw89` 与 `mt7921u` 的驱动不具此模式。做 mesh 实验，MediaTek `mt76` 是这批里唯一的选项。
- **IBSS（Ad-hoc）**：`mt76` 的 ACM / ACHM 与 `rtw88` 的 ACH 均可单机 join（🟡）；EACS 虽列出 iftype 但实测 join 无效，`rtw89` 的 AX / AXER 则无 IBSS iftype（N/A）。

### Kali / aircrack 工具层级兼容性（平台共通）

以下工具在 9 款上属平台层级表现，与个别卡无关：

| 工具 | 状态 | 说明 |
|---|---|---|
| airmon-ng | ✅ | 全卡可侦测 / 管理；**严禁 `check kill`**（会关掉 NetworkManager 使 GX10 断网） |
| kismet | ✅ | 各卡可当 data source 启动并产出 `.kismet` log |
| bettercap | ✅ | `wifi.recon` 与 channel hopper 正常 |
| wifite（git 3.0.0） | ✅ | 可扫描建目标清单（须用 git 版，apt 版与自编 aircrack-ng 冲突） |
| Wireshark / tshark | ✅ | monitor 截取与解析正常 |
| **hcxdumptool**（第二轮） | ✅ 被动扫描（6 款） | **第二轮：刚重插后于 ACM、ACHM、ACH、AX、AXER（`README.md`）及 ACS（`matrix.yaml` r2）被动扫描通过**；多轮监听／AP 后重插可恢复。EACS、AXM、AXML 第二轮未验证。端到端 `.22000`（第一轮）使用 `airodump-ng` + `aireplay-ng`。 |

ARM64 补充：`aircrack-ng` 需自源代码编译，`wifite` 建议用 git 3.0.0 版，以绕开 apt 套件与自编版本之间的依赖冲突。

## 四、依用途选型建议

把上面三张表收敛成「照用途直接选」。

| 用途 | 已验证机型 | 说明 |
|---|---|---|
| **授权安全测试（injection + handshake）** | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | 6 款于第二轮两频注入皆达 30/30（100%）（ACM 为 73%／90%）；7 款具端到端 `.22000`（第一轮）；仅限授权测试／自有网络 |
| **最强接收 / 长距离 monitor** | **AWUS036AXER** / AWUS036ACH | AXER 跳频一次扫到 63 个 AP + 12 个 client（第一轮）；ACH 双天线高增益 |
| **Wi-Fi 6 + AP 热点** | AWUS036AX / AWUS036AXER | 2x2 80 MHz，AP 稳定（AX 含 WPA3 + HE）且两频注入 30/30 |
| **Wi-Fi 6E AP / 一般连接（不需注入）** | AWUS036AXM / AWUS036AXML | 实测 6 GHz HE20 WPA3 AP（6G HE80：AP 可启动、客户端未连上／未验证）；监听与注入在 **GX10 / kernel 6.17 上未验证** |
| **mesh / IBSS 实验** | AWUS036ACM / AWUS036ACHM | `mt76` 驱动单机可创建 mesh 与 IBSS（`rtw88` 的 ACH 仅 IBSS 单机可 join、不支持 mesh；`rtw89` 两者皆未声明） |

几句白话总结：

- **授权安全测试与 handshake 截取（仅限授权测试／自有网络）**：7 款于第一轮已有端到端 `.22000` 落档实证——**AWUS036ACH**（两频 30/30 注入，第一轮 47 行 hashline）、**AWUS036EACS**（30/30，第一轮 79 ACKs）、**AWUS036ACS**（30/30）、**AWUS036ACHM**（30/30）、Wi-Fi 6 的 **AWUS036AX / AWUS036AXER**（30/30）与 **AWUS036ACM**（73% / 90%）。
- **要最远的接收距离、最广的侧录**：AWUS036AXER（Wi-Fi 6，内嵌天线 Nano 设计＋芯片调校，跳频扫描最积极）或双天线高增益的 AWUS036ACH。
- **要架 Wi-Fi 6 热点**：AWUS036AX / AWUS036AXER，2x2 VHT80 且同时支持注入。
- **只要稳定连接 / 单纯当 AP**：AWUS036AXM / AWUS036AXML 的 MediaTek 方案连接稳定，日常使用没问题。
- **要玩 mesh**：这批里只有 `mt76` 的 AWUS036ACM / AWUS036ACHM 做得到（IBSS 单机另有 `rtw88` 的 AWUS036ACH 可 join）。

**选购前重要提醒**：若用途涉及 **监听模式、数据包注入或 handshake 截取（仅限授权测试／自有网络）**，请留意 **AWUS036AXM 与 AWUS036AXML（MT7921AUN）在 GX10 / kernel 6.17 上未验证**。请从上述 7 款已验证机型（ACH、EACS、ACS、ACHM、AX、AXER、ACM）挑选，AXM / AXML 建议用于 Wi-Fi 6E AP 与一般连接场景。

## 五、平台注意事项（GX10 ARM64 实务）

这些是在 ASUS GX10 + Ubuntu 24.04（ARM64）上操作这批卡时，9 款共通的实务要点：

1. **别切断自己的网络**：绝对不要运行 `airmon-ng check kill`，它会关掉 NetworkManager 导致整台 GX10 断网。操作时只动外置的 `wlx*` 接口，不要碰内置的对外上网主线。
2. **RX stall 排除**：反复切换 monitor / AP 之后，若突然扫不到任何东西，通常是 RX stall，把卡拔插一次即可复原（USB 重新枚举，接口名以 MAC 命名、不会改变）。
3. **BT + WiFi 复合设备**：EACS 与 AXML 同时带蓝牙，重插时偶尔会卡在 WiFi probe、生不出 `wlx` 接口；换一个 USB 孔通常就能解决。
4. **5GHz 的 TX 解锁**：在自有环境做 5GHz injection 前，需先设置正确的法规网域（regulatory domain）以解锁 TX 功率，测试结束后再设回在地网域。这是 5GHz 能否正常发射的前提。
5. **handshake 截取的小技巧**：办公室内常有多台同名 AP，实务上不锁定单一 BSSID、改截取整个频道较稳，转档时用 `hcxpcapngtool --all`。
6. **hcxdumptool（第二轮）**：刚重插后于 **ACM、ACHM、ACH、AX、AXER**（`README.md`）与 **ACS**（`matrix.yaml` r2）被动扫描实测通过；同一插拔周期经多轮监听／AP 后重插可恢复。**EACS、AXM、AXML** 第二轮未验证。端到端 `.22000`（第一轮）请使用 `airodump-ng` + `aireplay-ng`。
7. **ARM64 的编译细节**：`aircrack-ng` 需自源代码编译，`wifite` 用 git 版绕过 apt 依赖冲突。

再次强调定位：上述 injection / deauth / handshake 的能力，全部在 Yopitek 自有封闭环境、对自有测试设备量测，用途是验证产品能力与兼容性边界。本文不提供、也不建议对任何第三方网络进行上述操作。

## 小结

在 ASUS GX10（ARM64 / Ubuntu 24.04 / kernel 6.17）第二轮实测（2026-11-23～2026-12-02）中，9 款 ALFA 卡的总评为：**AP 与 WPA3-SAE 9 款全员过关（含全系列 5G 80 MHz 与 AXM／AXML 的 6 GHz HE20），7 款完成监听与数据包注入验证**（其中 6 款两频皆达 30/30＝100%，仅限授权测试／自有网络）；MT7921AUN 的 AXM / AXML 监听与注入则在 GX10 / kernel 6.17 上未验证。全数免编译、插上即用，是这批卡在 ARM64 上最大的共同优点。

## 常见问题（FAQ）

**Q：AWUS036AXM 在 Ubuntu 能注入（injection）吗？**
A：在 GX10 / kernel 6.17 上未验证。第二轮实测（ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证。若在授权测试／自有网络需要已验证的数据包注入，请选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q：哪一款 ALFA 网卡在 Ubuntu 上 injection 成功率最高？**
A：第二轮实测（仅限授权测试／自有网络）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 GHz 与 5 GHz 皆达 30/30（100%）；AWUS036ACM 实测 73%（2.4 GHz）／90%（5 GHz）。

**Q：9 款 ALFA 网卡在 Ubuntu 24.04 需要另外装驱动吗？**
A：不需要。9 款在 kernel 6.17 上全部走 kernel 内置（in-kernel）驱动（rtw88 / rtw89 / mt76 家族），插上即被辨识，不需编译 DKMS 模块。

**Q：ALFA 网卡在 Ubuntu 可以架 WPA3-SAE 的热点吗？**
A：可以。第二轮实测中 9 款皆完成 2.4 GHz 与 5 GHz（5G 80 MHz）WPA3-SAE AP 连接，AWUS036AXM 与 AWUS036AXML 另通过 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证；AXM 仅在 6 GHz HE20 证实 WPA3 + HE，AXML 则于 2.4G HE20、5G HE80、6G HE20 皆有实测）。AWUS036ACHM 对旧款 iPhone 7 Plus 仍需 `sae_pwe=0`（第一轮）。

**Q：这份 Ubuntu 的测试结果，Kali Linux 用户可以参考吗？**
A：Kali Linux 基于 Debian/Ubuntu 体系，使用同一套 rtw88 / rtw89 / mt76 in-kernel 驱动，因此本文的驱动兼容性与能力矩阵原则上可作为 Kali 用户的参考依据；但本文实测平台为 Ubuntu 24.04，尚未在 Kali 上正式复测，结果请以日后复测为准。

## 延伸阅读

本文为总表 Hub。以下深入文与逐卡实测陆续上线（链接施工中）：

- 《免装驱动：在 Ubuntu（ARM64）上激活 Monitor 与 AP 模式》 → [`/zh-cn/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/zh-cn/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- 《WPA3-SAE handshake 截取实务（自有环境验证）》 → [`/zh-cn/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/zh-cn/blog/alfa-wpa3-sae-handshake-capability-arm64/)

9 篇逐卡深入实测：

- [AWUS036ACM 单卡实测](/zh-cn/blog/awus036acm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACHM 单卡实测](/zh-cn/blog/awus036achm-asus-gx10-ubuntu-test-report/)
- [AWUS036ACH 单卡实测](/zh-cn/blog/awus036ach-asus-gx10-ubuntu-test-report/)
- [AWUS036ACS 单卡实测](/zh-cn/blog/awus036acs-asus-gx10-ubuntu-test-report/)
- [AWUS036EACS 单卡实测](/zh-cn/blog/awus036eacs-asus-gx10-ubuntu-test-report/)
- [AWUS036AX 单卡实测](/zh-cn/blog/awus036ax-asus-gx10-ubuntu-test-report/)
- [AWUS036AXER 单卡实测](/zh-cn/blog/awus036axer-asus-gx10-ubuntu-test-report/)
- [AWUS036AXM 单卡实测](/zh-cn/blog/awus036axm-asus-gx10-ubuntu-test-report/)
- [AWUS036AXML 单卡实测](/zh-cn/blog/awus036axml-asus-gx10-ubuntu-test-report/)

---

*测试单位：Yopitek（ALFA Network 台湾经销）｜ 测试平台：ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia ｜ 测试设备：Apple iPhone 7 Plus（WPA3 另测 iPhone 15 Pro）｜ 测试环境：自有办公室 Wi-Fi。本文为产品兼容性与能力验证，非针对第三方网络之操作教学。*
