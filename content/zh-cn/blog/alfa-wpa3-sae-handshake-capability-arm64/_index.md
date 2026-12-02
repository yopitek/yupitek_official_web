---
title: "WPA3-SAE 时代的无线审核：9 款 ALFA 卡 handshake 截取能力实测，与 iPhone 连接的 sae_pwe 兼容性雷区"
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
description: "ALFA 网卡在 Ubuntu（可延伸至 Kali）的 WPA3-SAE handshake 截取能力实测：9 款注入率与端到端 .22000 截取结果，sae_pwe 兼容性雷区与选型建议。"
faq:
  - question: "AWUS036AXM 在 Ubuntu 能截取 WPA handshake 吗？"
    answer: "在 GX10 / kernel 6.17 上未验证。第二轮实测（ASUS GX10 / Ubuntu 24.04 ARM64 / kernel 6.17）中，AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证。授权测试／自有网络请从其余 7 款已验证机型挑选。"
  - question: "哪一款 ALFA 网卡的 WPA handshake 截取最可靠？"
    answer: "第二轮实测（仅限授权测试／自有网络）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 GHz 与 5 GHz 皆达 30/30（100%）数据包注入（ACM 为 73%／90%）。第一轮则有 7 款完成端到端 .22000 截取（如 EACS 收 79 ACK、ACH 转出 47 行 hashline）。"
  - question: "WPA3-SAE 的热点为什么旧 iPhone 连不上？"
    answer: "关键在 hostapd 的 sae_pwe 参数：设为 2（强制 H2E）时 iPhone 7 Plus 会连接失败；改回 sae_pwe=0（Hunting-and-Pecking）后才能正常完成 4-way 交握并连入。"
  - question: "WPA3 环境下还能截取到 4-way handshake 吗？"
    answer: "纯 WPA3-SAE 环境会强制激活 PMF（ieee80211w=2），传统针对管理框的手法会被挡下；实务上仍能截取到 handshake，多半是因为目标跑的是 WPA2/WPA3 过渡模式，而非纯 WPA3。"
  - question: "ALFA 网卡的 5GHz injection 测不出来，是硬件问题吗？"
    answer: "不一定。默认法规网域会限制部分 5GHz 频段的发射功率，导致注入「发不出去」；实测中把法规网域切换为可发射状态后，原本失败的 5GHz 注入即转为可用，建议先确认法规网域设置，再判断是否为硬件限制。"
draft: false
---

> 测试单位：Yopitek（ALFA Network 台湾经销）｜测试平台：ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17｜测试设备：自有 iPhone 7 Plus（WPA3 另测 iPhone 15 Pro）｜测试对象：自有办公室 Wi-Fi（SSID YUPITEK，2.4G ch5 / 5G ch36、157）。
>
> 本文为 ALFA 无线网卡的能力与兼容性总览。所有 Monitor / Injection / handshake 截取，均于 Yopitek 自有设备、自有办公室 Wi-Fi、对自有测试手机进行，属经销商对硬件的正当能力验证；不针对任何第三方网络，亦不提供攻击操作步骤。

## 重点摘要（TL;DR）

在 ASUS GX10（ARM64 / Ubuntu 24.04 / kernel 6.17）上，9 款中有 7 款（ACM、ACHM、ACH、ACS、EACS、AX、AXER）于第一轮完成端到端 WPA handshake 截取并转出 `.22000`，第二轮验证数据包注入（其中 6 款两频 30/30＝100%，ACM 为 73%／90%，仅限授权测试／自有网络）；MT7921AUN 的 AXM / AXML 监听、注入与 handshake 截取在 GX10 / kernel 6.17 上未验证。

- WPA3-SAE 普及后，审核重点从「能不能 monitor」转为「端到端 handshake 截取能力」与「`sae_pwe` 端点兼容性」。
- **端到端 `.22000`（第一轮）已实证 7 款**（仅限授权测试／自有网络）：ACM、ACHM、ACH、ACS、EACS、AX、AXER；第二轮共 6 款（ACH、EACS、ACS、ACHM、AX、AXER）两频注入达 30/30（100%）。
- **AXM / AXML（MT7921AUN）**：监听模式、数据包注入与 handshake 截取在 **GX10 / kernel 6.17 上未验证**，授权审核请选上述 7 款已验证机型。
- `sae_pwe` 雷区：旧款 iPhone 需 `sae_pwe=0` 才连得上；第二轮 SOP 固定在 `TW` 法规网域执行（`sop_pipeline.md:15`），仅 ACH 第一轮 5 GHz 重测曾记录切至 `US` 法规网域（`matrix.yaml:58`）。
- 纯 WPA3 强制 PMF（`ieee80211w=2`），现场仍能截取多半因目标跑 WPA2/WPA3 过渡模式。

## 1. WPA3-SAE 普及，把无线审核的门槛整个抬高了

过去十年，授权范围内的无线审核（authorized wireless audit）几乎都围着 WPA2-PSK 的 4-way handshake 打转：截取一次完整握手，后端就能脱机比对。但自从 Wi-Fi 6 认证把 WPA3 纳入强制项目，SAE（Simultaneous Authentication of Equals，俗称 Dragonfly）逐步取代 PSK，把「截取握手、脱机验证」这条老路堵得越来越窄。

对经销商与第一线工程师来说，WPA3-SAE 带来三个实务上的改变：

1. **PMF（Protected Management Frame）变成强制**。WPA3-SAE 规范强制打开 `ieee80211w=2`，management frame 受到保护，传统那种「随手一个 deauth 把设备踢下线」的做法，在纯 WPA3 环境会被直接挡下。
2. **过渡模式（transition mode）仍保留 4-way**。现实中大量 AP 跑的是 WPA2/WPA3 混合过渡模式，为了兼容旧设备仍会保留 WPA2 的 4-way handshake，这也是目前授权审核仍截取得到握手的主因。能不能截取到握手，很大一部分要看现场目标开在哪一种模式。
3. **端点兼容性成为新雷区**。SAE 有不同的 password element 推导方式（由 `sae_pwe` 控制），AP 参数一旦设错，连自家的旧 iPhone 都连不上，更别说要在审核现场重现客户端点的连接行为。

因此，当客户问「哪一张 ALFA 卡能拿来做 WPA3 相关的授权审核」，答案已经不是「能不能 monitor」这么简单，而是要看两件事：**端到端的 handshake 截取能力**，以及**对 WPA3-SAE 参数与实机端点的兼容性**。这份报告就是用 9 款 ALFA 卡、在同一套 ARM64 平台上实测后，整理出的能力对照。

## 2. 什么叫「端到端 handshake 截取能力」（概念层）

这里先把能力拆成三段，纯概念说明，不涉及任何针对第三方网络的操作指令：

- **第一段：Injection（主动注入）**。网卡要能「发得出去」特定的管理框，才能促使一个已连接的 client 重新进行关联。很多卡只能被动 monitor（收数据包），却无法 injection（主动发送）。这是整条链最容易卡关的一段。本批测试以 `aireplay-ng --test` 量化注入成功率，并在 handshake 测试中以 client 回传的 ACKs 数，验证框是否真的送达。
- **第二段：4-way handshake 截取**。当 client 重新关联时，WPA 会交换四个 EAPOL 消息（M1–M4）。网卡在 monitor 模式下，必须把这四框完整收齐，缺一不可。
- **第三段：转出 hashcat `.22000`**。把截取到的 pcap 用 `hcxpcapngtool --all` 转成 hashcat 的 `.22000` 格式，交由后端做脱机验证。

**三段全部在实机跑通，才算「端到端」**：真的对自家 iPhone 7 Plus 送出 deauth（injection）→ 收齐完整 M1–M4 → 转出 `.22000` 落档。只能收不能发、或四框收不齐、或转不出档，都不算端到端。本文不列任何逐步攻击指令；下列对照只回答一个问题：哪一张卡在这条能力链上走得完。

以第一轮完成端到端 `.22000` 的 7 款之一 AWUS036EACS 为例，一次成功的端到端长这样：deauth 送出后 client 回传 **79 个 ACKs**（确认框确实到达那支手机）、`aircrack-ng` 判定 YUPITEK 有 1 个 handshake、EAPOL 的 M1 / M2 / M3 / M4 四框各收到 1 份、截取到的 client MAC 开头为 Apple OUI（确认就是那支 iPhone 7 Plus），最后 `hcxpcapngtool --all` 转出约 784 bytes 的 `.22000`。这四个条件缺一，这场截取就不算数。这也是为什么「能 monitor」和「能端到端截取」是两件完全不同的事。

## 3. 9 款卡 handshake 能力对照表

| # | 型号 | 芯片 / 世代 | Injection 2.4G | Injection 5G | WPA handshake 截取能力 |
|---|---|---|---|---|---|
| 1 | AWUS036ACM | MT7612U / Wi-Fi 5・2T2R | 73% | 90% | **端到端 `.22000` 已实证（第一轮）** |
| 2 | AWUS036ACHM | MT7610U / Wi-Fi 5・1T1R | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（于 5 GHz ch36，第一轮）** |
| 3 | **AWUS036ACH** | RTL8812AU / Wi-Fi 5・2T2R | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（第一轮）** |
| 4 | **AWUS036ACS** | RTL8811AU / Wi-Fi 5・1x1 | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（第一轮）** |
| 5 | **AWUS036EACS** | RTL8821CU / Wi-Fi 5・1x1 | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（79 ACKs，第一轮）** |
| 6 | **AWUS036AX** | RTL8832BU / Wi-Fi 6・2x2 | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（第一轮）** |
| 7 | **AWUS036AXER** | RTL8832BU / Wi-Fi 6・2x2 | **30/30（100%）** | **30/30（100%）** | **端到端 `.22000` 已实证（第一轮）** |
| 8 | AWUS036AXM | MT7921AUN / Wi-Fi 6E・2x2 | GX10 / kernel 6.17 上未验证 | GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 |
| 9 | AWUS036AXML | MT7921AUN / Wi-Fi 6E・2x2 | GX10 / kernel 6.17 上未验证 | GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 |

**两个梯队，一眼看懂：**

- **端到端已实证（第一轮，截取 → `.22000` 落档，7 款，仅限授权测试／自有网络）**：AWUS036ACM、AWUS036ACHM、AWUS036ACH、AWUS036ACS、AWUS036EACS、AWUS036AX 与 AWUS036AXER。第二轮实测中，ACH、EACS、ACS、ACHM、AX、AXER 共 6 款两频注入皆达 **30/30（100%）**，ACM 为 **73%（2.4 GHz）／90%（5 GHz）**；第一轮 EACS 收到 79 个 ACK，ACH 转出 47 行 hashline。
- **GX10 / kernel 6.17 上未验证（2 款）**：AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证。

关于 **AXM / AXML**：第二轮皆通过 2.4 / 5 / 6 GHz HE20 WPA3 AP（6 GHz HE80：AP 可启动、客户端未连上／未验证；AXM 仅 6 GHz HE20 证实 WPA3 + HE，AXML 实测 2.4G HE20 / 5G HE80 / 6G HE20），但监听模式、数据包注入与 handshake 截取在 **GX10 / kernel 6.17 上未验证**。需要已验证注入或 handshake 截取的授权审核用途，请从上述 7 款已验证机型挑选。

## 4. WPA3-SAE 兼容雷区：参数设错，自家 iPhone 都连不上

能力之外，WPA3-SAE 的参数兼容性，是最容易在现场翻车的地方。本批实测踩到两个关键雷：

### 4-1. ACHM 必须 `sae_pwe=0`，否则 iPhone 7 Plus 连不上

SAE 的 password element 推导有不同方式，hostapd 以 `sae_pwe` 控制。本批把 AWUS036ACHM 架成纯 WPA3-SAE（`wpa_key_mgmt=SAE` + 强制 PMF `ieee80211w=2`）时，一旦 `sae_pwe` 设成 `2`，**iPhone 7 Plus 直接连不上**；改回 `sae_pwe=0`（Hunting-and-Pecking，兼容旧端点）之后，iPhone 7 Plus（iOS 15）才顺利连入并完成 4-way。

这条雷的意义在于：当你要在审核现场「重现」一个以旧 iOS 端点为主的 WPA3 环境，AP 端的 `sae_pwe` 必须配合端点能力，否则得到的会是「连不上」的假阴性，而不是真正的兼容性结论。EACS、ACS 的 WPA3-SAE AP 测试同样采 `sae_pwe=0` + `ieee80211w=2`，iPhone 7 Plus 均能连入；`sae_pwe=0` 就是本批对旧 iPhone 端点验证过的安全值。

### 4-2. 5G injection 前，先 `iw reg set US` 解锁 TX

第二个雷与法规域（regulatory domain）有关。第一轮中仅 AWUS036ACH 的 5 GHz 重测（`matrix.yaml:58`）曾记录以 `iw reg set US` 处理当地 UNII 频道 TX 限制，测后切回 `TW`。第二轮 SOP 则固定在 `TW` 法规网域下执行（`sop_pipeline.md:15`），ACS、EACS、ACH、ACHM、AX、AXER 共 6 款在 2.4 GHz 与 5 GHz 皆实测达 **30/30（100%）**（ACM 为 73%／90%，仅限授权测试／自有网络）。若 5 GHz 无法发送，务必先确认当地法规网域与频道限制，避免误判网卡能力。

### 4-3. 顺带一提：PMF 在 WPA3 是强制的

WPA3-SAE 规范强制 `ieee80211w=2`（Management Frame Protection）。这代表纯 WPA3 环境下，传统针对 management frame 的手法会被 PMF 挡住；现实审核之所以还能截取到 4-way，多半是因为目标仍跑 WPA2/WPA3 过渡模式。选卡时把这点一并纳入考量，才不会对纯 WPA3 目标抱错期待。

## 5. 工具链概述：ARM64 平台上实际能跑的那一套

硬件能力之外，平台工具链同样影响审核效率。以下是本批在 GX10（ARM64）上整理出的几个实测心得：

- **转档一律 `hcxpcapngtool --all`**。默认参数较严格，常回「not enough M1」而转不出档；加上 `--all`，才能由完整的 M1–M4 稳定转出 `.22000`。
- **办公室多台同名 AP 时，不要锁 `--bssid`**。Yopitek 办公室同一个频道上有多台同名 YUPITEK AP，iPhone 会连上信号最强的那一台。截取时若用 `--bssid` 锁单一 BSSID，很可能把 iPhone 实际连上的那台滤掉、整场截取落空。实测结论是**不锁 BSSID、直接截取整个频道**，再从落档里挑出完整握手。
- **`hcxdumptool` 被动扫描（第二轮）**：刚重插后于 **ACM、ACHM、ACH、AX、AXER**（`README.md`）及 **ACS**（`data/matrix.yaml` r2，2026-12-02）实测通过；同一插拔周期经过多轮监听／AP 测试后监听截取可能停止，重插可恢复。**EACS、AXM、AXML** 在第二轮未验证。端到端 `.22000` 截取（第一轮）则使用 `airodump-ng` + `aireplay-ng`。
- **反复切换模式后扫不到东西，先拔插卡**。rtw88 / rtw89 在反复切 monitor / AP 之后可能发生 RX stall（扫描 0 数据包）；USB 重新枚举即可复原，且接口名由 MAC 决定、拔插后不变。截取 handshake 前，建议第一件事就是重插一次卡。
- **BT+WiFi 复合设备（EACS / AXML）重插有竞态**。含蓝牙的复合卡在重插、或插在某些 USB 孔时，会发生 WiFi 功能 probe 卡死、生不出 `wlx` 接口；解法是换一个 USB 孔重插，`modprobe` 或手动 bind 多半无效。
- **ARM64 的工具安装眉角**。aircrack-ng 在 aarch64 常缺 prebuilt 套件，需自源代码编译；wifite 则用 git 版（apt 版与自编 aircrack-ng 相依冲突）。
- **安全守则：绝不 `airmon-ng check kill`**。GX10 对外上网靠内置网卡，`check kill` 会连 NetworkManager 一起关掉、使主机断网。本批全程只操作 ALFA 卡的 `wlx*` 接口，不碰内置对外主线。

## 6. 选型小结：要做 WPA3 相关审核，该选哪几款

把能力、兼容性与平台工具链合在一起看，对「WPA3 相关的授权审核」用途，本批的建议是：

| 需求情境 | 建议型号 | 理由 |
|---|---|---|
| 第二轮两频 30/30 注入 + 第一轮 `.22000` | **AWUS036ACH / EACS / ACS / ACHM / AX / AXER** | 6 款在第二轮两频皆达 30/30（100%），并于第一轮完成 `.22000`（例：EACS 收 79 ACKs、ACH 47 行 hashline；EACS 为 BT+WiFi 复合卡，重插偶尔需换孔） |
| 高增益 / 长距离 + 强注入 | **AWUS036ACH** | RTL8812AU 双天线、两频注入 30/30（100%）、USB-C 直插实测 5000M、第一轮端到端 `.22000` |
| 轻量随身 | **AWUS036ACS** | 单串流、USB 2.0、两频注入 30/30（100%）、第一轮端到端 `.22000` |
| Wi-Fi 6 需求 | **AWUS036AX / AWUS036AXER** | 2x2 80 MHz、两频注入 30/30（100%）、第一轮端到端 `.22000` |
| **注入未验证** | AWUS036AXM / AWUS036AXML | MT7921AUN 监听模式、数据包注入与 handshake 截取在 **GX10 / kernel 6.17 上未验证** |

一句话总结：**授权 WPA3 相关审核（仅限授权测试／自有网络）优先选 ACH / EACS / ACS / ACHM，Wi-Fi 6 选 AX / AXER；AXM / AXML 监听与注入在 GX10 / kernel 6.17 上未验证。**

## 常见问题（FAQ）

**Q：AWUS036AXM 在 Ubuntu 能截取 WPA handshake 吗？**
A：在 GX10 / kernel 6.17 上未验证。第二轮实测中 AWUS036AXM 与 AWUS036AXML（MT7921AUN）的监听模式、数据包注入与 handshake 截取皆列为未验证；授权测试／自有网络请从其余 7 款已验证机型挑选。

**Q：哪一款 ALFA 网卡的 WPA handshake 截取最可靠？**
A：第二轮实测（仅限授权测试／自有网络）中，AWUS036ACH、AWUS036EACS、AWUS036ACS、AWUS036ACHM、AWUS036AX、AWUS036AXER 共 6 款在 2.4 与 5 GHz 皆达 30/30（100%）注入（ACM 为 73%／90%）。第一轮则有 7 款完成端到端 `.22000` 验证（含 EACS 收到 79 个 ACK、ACH 转出 47 行 hashline）。

**Q：WPA3-SAE 的热点为什么旧 iPhone 连不上？**
A：关键在 hostapd 的 `sae_pwe` 参数：设为 2（强制 H2E）时 iPhone 7 Plus 会连接失败；改回 `sae_pwe=0`（Hunting-and-Pecking）后才能正常完成 4-way 交握并连入。

**Q：WPA3 环境下还能截取到 4-way handshake 吗？**
A：纯 WPA3-SAE 环境会强制激活 PMF（`ieee80211w=2`），传统针对管理框的手法会被挡下；实务上仍能截取到 handshake，多半是因为目标跑的是 WPA2/WPA3 过渡模式，而非纯 WPA3。

**Q：ALFA 网卡的 5GHz injection 测不出来，是硬件问题吗？**
A：不一定。默认法规网域会限制部分 5GHz 频段的发射功率，导致注入「发不出去」；实测中把法规网域切换为可发射状态后，原本失败的 5GHz 注入即转为可用，建议先确认法规网域设置，再判断是否为硬件限制。

## 7. 延伸阅读

- [9 款 ALFA 无线网卡 ARM64 实测总表与选型总评](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)
- 各型号逐卡实测：[AWUS036EACS 单卡实测](/zh-cn/blog/awus036eacs-asus-gx10-ubuntu-test-report/)、[AWUS036ACS 单卡实测](/zh-cn/blog/awus036acs-asus-gx10-ubuntu-test-report/)

---

*本文所有测试均于 Yopitek 自有办公室 Wi-Fi（SSID YUPITEK）、对自有 iPhone 7 Plus 进行，属经销商对 ALFA 无线网卡的正当能力验证。注入与 AP／WPA3 数据引用自第二轮（2026-11-23～2026-12-02）实测；标注「第一轮」之端到端 `.22000` 结果沿用第一轮。本文仅限授权测试／自有网络，不针对任何第三方网络，亦不提供攻击操作步骤。测试单位：Yopitek（ALFA Network 台湾经销）— https://www.yupitek.com*
