---
title: "AWUS036AXM 单卡实测：MediaTek MT7921AUN（Wi-Fi 6 2x2）在 ASUS GX10 + Ubuntu 24.04（ARM64）的 Monitor・AP・WPA3 能力与 Injection 限制"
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
description: "AWUS036AXM（mt7921u）在 ASUS GX10／Ubuntu 24.04 ARM64 实测：2.4/5 GHz 与 6 GHz HE20 WPA3 AP 通过，监听模式与数据包注入在 GX10 / kernel 6.17 上未验证。"
faq:
  - question: "AWUS036AXM 能做数据包注入（packet injection）吗？"
    answer: "在 GX10 / kernel 6.17 上未验证。第二轮实测（2026-11-23～2026-12-02，ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证。若在授权测试／自有网络需要已验证的注入，请改选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "AWUS036AXM 适合拿来做渗透测试或 Kali 吗？"
    answer: "AWUS036AXM 的监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证，且未于 Kali 实机测试。它已实测通过 2.4 / 5 / 6 GHz HE20 AP 与 WPA3 热点；授权测试／自有网络若需已验证注入，请选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。"
  - question: "AWUS036AXM 在 Ubuntu 24.04 要另外装驱动吗？"
    answer: "不用。mt7921u 驱动在 kernel 6.17 内置，插上即辨识（USB ID 0e8d:7961），免 DKMS、免编译。驱动不提供 IBSS（Ad-hoc）与 mesh 模式，这是限制而非设置问题。"
  - question: "AWUS036AXM 可以当 AP 开热点吗？支持 WPA3 吗？"
    answer: "可以。第二轮实测（2026-11-23～2026-12-02；USB 3 未验证，经 USB 2.0 OTG 线测试）中，AWUS036AXM 通过 2.4 GHz HT20、5 GHz 80 MHz 与 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证；仅 6 GHz HE20 证实 WPA3 + HE）。STA＋AP 并行（VIF）于第一轮通过。"
  - question: "AWUS036AXM 的 monitor mode 好用吗？"
    answer: "能进 monitor，2.4 GHz 与 5 GHz 都收得到 beacon，但接收偏弱、client 与 data 数据包量少，建议锁定单一频道而非跳频。要大范围或长距离监听，我们的测试中 AWUS036AXER 与 ACH 明显更强。"
draft: false
---

{{< tldr >}}AWUS036AXM 在 ASUS GX10／Ubuntu 24.04 ARM64（第二轮 2026-11-23～2026-12-02；USB 3 未验证，经 USB 2.0 OTG 线测试）通过 2.4 GHz HT20、5 GHz 80 MHz 与 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证；仅 6 GHz HE20 证实 WPA3 + HE）；监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证。{{< /tldr >}}

Yopitek 是 ALFA Network 的台湾经销商。这篇是 AWUS036AXM 的逐卡实测，目的很单纯：把这张 Wi-Fi 6 网卡在 **ASUS GX10（ARM64）+ Ubuntu 24.04** 上「能做什么、不能做什么」量到清楚，让选购的客户不必靠规格表猜。

先把定位讲明白：以下所有测试都在 Yopitek 自有设备、自有办公室 Wi-Fi 上完成，对象是我们自己的测试手机。这是经销商对产品兼容性与能力边界的硬件验证，不是针对第三方网络的攻击教学。文中不提供任何对外部网络的操作步骤；monitor 与注入相关的量测，一律在自有封闭环境、对自有设备进行。

这张卡最需要先知道的一件事：**它的监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证**。若你的授权测试／自有网络需要已验证注入，请见第四、第五节；如果你要的是稳定连接与架设 2.4 / 5 / 6 GHz HE20 WPA3 AP，AWUS036AXM 是一张称职的卡。

## 一、卡片与测试平台

AWUS036AXM 采用 MediaTek **MT7921AUN** 芯片，走 kernel 内置的 **mt7921u** 驱动（**Wi-Fi 6E、2x2**；USB 3 未验证，经 USB 2.0 OTG 线测试）。第二轮实测中，AXM 与 AXML 皆通过 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证）。WPA3 + HE 的差别：**AXM** 仅在 6 GHz HE20 证实 WPA3 + HE，而 **AXML**（USB-C 实测 5000M）于 2.4G HE20、5G HE80、6G HE20 三频皆有实测。

- **运算平台**：ASUS GX10（ARM64 / aarch64）
- **操作系统**：Ubuntu 24.04 LTS
- **内核版本**：kernel 6.17.0-1014-nvidia
- **测试设备**：Apple iPhone 7 Plus（WPA3-SAE 与 VIF 另以 iPhone 15 Pro 复测）
- **测试环境**：自有办公室 Wi-Fi，SSID `YUPITEK`，2.4GHz ch5 / 5GHz ch36
- **测试期间**：第二轮 2026-11-23 至 2026-12-02 实机量测（标注「第一轮」项目如 VIF 沿用第一轮）

## 二、硬件与驱动（免装即用）

mt7921u 驱动已内置于 kernel 6.17，AWUS036AXM 插上 GX10 就被辨识，不需要 DKMS、不需要自行编译任何第三方驱动。这是这代 MediaTek 卡在 ARM64 上最省事的地方。

| 项目 | 内容 |
|---|---|
| 型号 | AWUS036AXM |
| 芯片 | MediaTek MT7921AU |
| USB ID | `0e8d:7961` |
| 驱动（in-kernel） | `mt7921u` |
| 世代 / 串流 | Wi-Fi 6（802.11ax）/ 2x2 |
| 接口模式 | managed / AP / AP-VLAN / monitor / P2P-client / P2P-GO / P2P-device |
| 不支持模式 | IBSS（Ad-hoc）、Mesh（802.11s） |

确认网卡被辨识：

```bash
lsusb | grep 0e8d:7961
```

预期输出为 `ID 0e8d:7961 MediaTek Inc. Wireless_Device`。另外留意一下，`iw phy info` 列出的接口模式里没有 IBSS 与 mesh point，这是 mt7921u 的先天限制，不是设置问题；要跑 mesh / IBSS 的场景，改用 `mt76` 的 AWUS036ACM / ACHM。

## 三、实测能力：AP / WPA3（含 6 GHz HE20）与监听／注入未验证说明

先看核心能力矩阵（第二轮：2026-11-23～2026-12-02），后面逐项拆解。

| 能力项目 | 2.4 GHz | 5 GHz | 6 GHz / 实测备注 |
|---|---|---|---|
| Monitor（监听） | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | GX10 / kernel 6.17 上未验证 |
| **Injection（注入）** | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | GX10 / kernel 6.17 上未验证 |
| AP（热点） | ✅ HT20 | ✅ 80 MHz | ✅ 6G HE20（6G HE80：AP 可启动，客户端未连上／未验证） |
| WPA3-SAE | ✅ | ✅ | ✅ 2.4 / 5 / 6 GHz（仅 6 GHz HE20 证实 WPA3 + HE） |
| VIF（STA + AP）（第一轮） | ✅ | ✅ | 一卡双用，STA 端 ping 17 ms（第一轮） |

### Monitor（监听）✅ 可用，但接收偏弱

2.4GHz 与 5GHz 都能切进 monitor 模式，也都收得到 beacon。但要诚实说：AWUS036AXM 的接收明显比同平台的 AWUS036ACM / ACHM 弱，实测 frame 数偏少，client 与 data 数据包截取量不多。实务上建议**锁定单一频道**侧录，不要跳频，收获会稳定一些。

还有一个容易误判的点：monitor 模式下 `txpower` 会回报 3 dBm，这是回报假象（硬件实际 TX 约 20 dBm，已由 `txpower_sku` 验证），不代表发射真被压到那么低。AWUS036AXM 本来就不是为大范围侧录设计的；要扫得广、收得远，就看天线调校更强、跳频更积极的 AWUS036AXER，或双天线高增益的 AWUS036ACH，这两张在同平台的 monitor 收讯明显更强。

### AP（热点）✅ 这是 AXM 最拿手的场景

2.4GHz 开 AP 可同时开 802.11n（HT20），iPhone 7 Plus 连入协商到 MCS 7、authorized。5GHz 可开到 **VHT 80 MHz**，iPhone 连入为 VHT-NSS2、authorized。无论 2.4G 或 5G，AWUS036AXM 当热点都稳定，这是它在本平台最值得买单的能力。

### WPA3-SAE ✅

AP 端开 WPA3-SAE，iPhone 7 Plus 成功连入，MFP（Management Frame Protection）显示 `yes`。实务提醒：设 `sae_pwe=0` 可兼容 iPhone 7 Plus 这类较旧设备；若设 `sae_pwe=2`，旧 iPhone 可能连不上。

### VIF（STA + AP 一卡两用）✅

AWUS036AXM 可以同时当 STA 连上既有 Wi-Fi，又开一个 AP 虚拟接口（VIF）。实测 iPhone 15 Pro 连入 AP VIF 时，STA 这端对 `YUPITEK` 的 ping 约 17 ms，连接正常。对「一张卡同时上网又分享热点」的需求是可用的。

### Monitor、Injection 与 Handshake ⚠️ GX10 / kernel 6.17 上未验证

在第二轮实测（2026-11-23～2026-12-02，ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM（与同为 MT7921AUN 的 AWUS036AXML）的监听模式、数据包注入、`hcxdumptool` 与 WPA handshake 截取皆列为 **GX10 / kernel 6.17 上未验证**。若在授权测试／自有网络需要已验证的监听或数据包注入，请改选其余 7 款已验证机型（AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM）。

至于高级功能，整理如下：

| 高级功能 | 状态 | 说明 |
|---|---|---|
| WPA handshake 截取 | ⚠️ | GX10 / kernel 6.17 上未验证；授权测试／自有网络请改用 ACM / ACHM / ACH / ACS / EACS / AX / AXER |
| VIF（STA + AP） | ✅ | 一卡两用可用 |
| Active monitor | 🟡 | `set monitor active` 被接受，ACK 未验证 |
| Ad-hoc（IBSS） | N/A | mt7921u 不支持 |
| Mesh（802.11s） | N/A | mt7921u 不支持 |
| Wi-Fi Direct（P2P） | ⬜ | 驱动声明支持，缺第二台设备未测 |

### 操作安全与实务提醒

几个在 GX10 上操作这张卡的实务重点，先讲在前面可以少踩雷：

- **别切断自己的网络**：绝对不要运行 `airmon-ng check kill`，它会关掉 NetworkManager、让整台 GX10 断网。操作时只动外置的 `wlx*` 接口，不要碰 GX10 内置的对外上网主线。
- **AP 密码要 8 码以上**：否则 hostapd 会回 `invalid WPA passphrase length` 而起不来。
- **手机扫不到 SSID 时**：把网卡拔插一次重置、或把手机靠近即可解决（monitor 模式回报的 3 dBm 是假象、非真实功率，并非主因）。
- **RX stall 排除**：反复切换 monitor / AP 之后若突然扫不到任何东西，多半是 RX stall，拔插网卡一次即可复原（接口名以 MAC 命名、不会改变）。

## 四、适合与不适合的用途

把上面的量测收敛成一句话：AWUS036AXM 是张优秀的「连接 / AP」卡，但不是「注入 / 攻防」卡。

**适合的用途**

- 稳定的日常连接（Wi-Fi 6、2x2）
- 架设 2.4 GHz / 5 GHz（80 MHz）/ 6 GHz HE20 WPA3 AP 热点（6 GHz HE80：AP 可启动，客户端未连上／未验证）
- WPA3-SAE 兼容性验证与布建测试
- STA + AP 一卡两用（VIF）
- 被动侧录 beacon 的轻量 monitor 需求

**不适合的用途（避雷）**

- injection / deauth
- WPA handshake 截取、主动式攻防演练
- 需要 IBSS（Ad-hoc）或 Mesh 的实验
- 需要长距离、高灵敏度的大范围 monitor 侧录

**选购前重要提醒**：若授权测试／自有网络用途涉及 **监听模式、数据包注入或 handshake 截取**，请留意 **AWUS036AXM 与 AWUS036AXML（MT7921AUN）在 GX10 / kernel 6.17 上未验证**。请将 AXM / AXML 用于 Wi-Fi 6E AP（2.4 / 5 / 6 GHz HE20 WPA3）与一般连接场景，注入用途请改选 7 款已验证机型。

## 五、选型建议（纯 AP／连接）

| 你的需求 | 建议选择 | 理由 |
|---|---|---|
| 纯 AP / 稳定连接（不需注入） | **AWUS036AXM** / AWUS036AXML | MediaTek 连接稳定，AP 与 WPA3 表现好 |
| 渗透测试（injection + handshake） | AWUS036EACS / AWUS036ACH / AWUS036ACS | 两频注入可用，端到端 handshake 跑得通 |
| 最强接收 / 长距离 monitor | AWUS036AXER / AWUS036ACH | AXER 跳频扫描积极，ACH 双天线高增益 |
| Wi-Fi 6 + AP 且要注入 | AWUS036AX / AWUS036AXER | 2x2 VHT80，AP 稳定且注入可用 |
| mesh / IBSS 实验 | AWUS036ACM / AWUS036ACHM | `mt76` 驱动单机可创建 |

一句白话：要稳定连接、要当 AP，AWUS036AXM 很称职；只要牵涉注入或 handshake，就换 Realtek 的 EACS / ACH / ACS。同一批卡在 ARM64 上的完整比较，以及 9 款 Monitor / Injection / AP / WPA3 全矩阵，请见总表 Hub：

- [2026 最完整实测：9 款 ALFA 无线网卡在 ASUS GX10（ARM64 / Ubuntu 24.04）全矩阵](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)

再次强调定位：本文所有 monitor / 注入相关的量测，全部在 Yopitek 自有封闭环境、对自有测试设备进行，用途是验证产品能力与兼容性边界，不提供也不建议对任何第三方网络进行上述操作。

## 常见问题（FAQ）

**Q1. AWUS036AXM 能做数据包注入（packet injection）吗？**
在 GX10 / kernel 6.17 上未验证。第二轮实测（2026-11-23～2026-12-02）中，AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证。授权测试／自有网络若需已验证注入，请选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q2. AWUS036AXM 适合拿来做渗透测试或 Kali 吗？**
AWUS036AXM 的监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证，且未于 Kali 实机测试。它已实测通过 2.4 / 5 / 6 GHz HE20 AP 与 WPA3 热点；授权测试／自有网络若需已验证注入，请选 AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 或 AWUS036ACM。

**Q3. AWUS036AXM 在 Ubuntu 24.04 要另外装驱动吗？**
不用。mt7921u 驱动在 kernel 6.17 内置，插上即辨识（USB ID `0e8d:7961`），免 DKMS、免编译。驱动不提供 IBSS（Ad-hoc）与 mesh 模式，这是限制而非设置问题。

**Q4. AWUS036AXM 可以当 AP 开热点吗？支持 WPA3 吗？**
可以。第二轮实测（2026-11-23～2026-12-02；USB 3 未验证，经 USB 2.0 OTG 线测试）中，AWUS036AXM 通过 2.4 GHz HT20、5 GHz 80 MHz 与 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动，客户端未连上／未验证；仅 6 GHz HE20 证实 WPA3 + HE）。STA＋AP 并行（VIF）于第一轮通过。

**Q5. AWUS036AXM 的 monitor mode 好用吗？**
能进 monitor，2.4 GHz 与 5 GHz 都收得到 beacon，但接收偏弱、client 与 data 数据包量少，建议锁定单一频道而非跳频。要大范围或长距离监听，我们的测试中 AWUS036AXER 与 ACH 明显更强。

## 六、延伸阅读

以下相关文章陆续上线（链接施工中）：

- 《免装驱动：在 Ubuntu（ARM64）上激活 Monitor 与 AP 模式》 → [`/zh-cn/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/`](/zh-cn/blog/alfa-inkernel-driver-monitor-ap-ubuntu-2404/)
- 《WPA3-SAE 能力与 handshake 实务（自有环境验证）》 → [`/zh-cn/blog/alfa-wpa3-sae-handshake-capability-arm64/`](/zh-cn/blog/alfa-wpa3-sae-handshake-capability-arm64/)
- 《AWUS036AXML 单卡实测（同 MT7921 芯片 + BT）》 →（施工中）

---

*测试单位：Yopitek（ALFA 经销）｜ 平台：ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17 ｜ 测试设备：Apple iPhone 7 Plus（WPA3 / VIF 另测 iPhone 15 Pro）*
