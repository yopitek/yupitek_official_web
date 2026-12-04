---
title: "DGX Spark Wi-Fi 连不上？只要十分钟，这张 ALFA USB 无线网卡帮你终结噩梦"
description: "NVIDIA DGX Spark 内置 Wi-Fi 连接问题有解！免驱动 USB 无线网卡十分钟搞定。ASUS ASCENT GX10、MSI EdgeXpert、HP ZGX Nano、ALTOS BrainSphere GB10 F1、GIGABYTE AI TOP ATOM 全适用。"
date: 2026-05-20
author: "benny-lai"
lastmod: 2026-12-02
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["dgx-spark", "gb10", "ai-server", "wifi", "alfa-network", "tutorial", "asus-ascent-gx10", "msi-edgexpert", "hp-zgx-nano", "altos-brainsphere", "gigabyte-ai-top-atom"]
featureimage: "/images/blog/dgx-spark-gb10-wifi-alfa-usb-fix.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
faq:
  - question: "DGX Spark 的 Wi-Fi 为什么连不上？"
    answer: "DGX Spark 内置 MediaTek MT7925 Wi-Fi 7 芯片，但 OOBE 阶段的 wpa_supplicant 过度精简，与特定品牌 AP（特别是 UniFi）不兼容，WPA2-Enterprise 几乎确定无法连接。"
  - question: "ALFA USB 网卡解法适用所有 GB10 AI Server 吗？"
    answer: "适用。所有搭载 NVIDIA GB10 Grace Blackwell Superchip 的 AI Edge Server（ASUS、MSI、HP、ALTOS、GIGABYTE）均使用同一颗 MT7925 Wi-Fi 芯片，ALFA AWUS036ACM 解法预期全部通用（仅在 ASUS GX10 实测，其他机型未逐台测试）。"
  - question: "AWUS036ACM 在 DGX Spark 上需要安装驱动吗？"
    answer: "不需要。MT7612U 的 mt76 驱动自 Linux Kernel 4.19 起内置核心主线，DGX OS 的 Kernel 6.17+ 自然完整支持，插入 USB 即自动加载。"
  - question: "ALFA USB 网卡修复 Wi-Fi 问题需要多久？"
    answer: "十分钟以内。通过 USB-C 转 USB-A 转接器接上 GX10 的 USB-C 端口后，系统自动加载驱动，通过 nmcli 指令扫描并连接 WiFi 即可完成，不需编译驱动或重开机。"
  - question: "可以在 DGX Spark 上用其他 ALFA 网卡吗？"
    answer: "可以。我们在 ASUS GX10（GB10、Ubuntu 24.04 ARM64、kernel 6.17）实测 Yopitek 代理的 9 款 ALFA 网卡，全部使用 kernel 内置驱动，插上即可用，不需 DKMS；AWUS036ACH 使用内置 rtw88_8812au。但 AWUS036AXM / AXML 的监听模式与数据包注入在 GX10 / kernel 6.17 上未验证（两款皆实测通过 6 GHz HE20 WPA3 AP）。其他 GB10 机型未逐台测试。"
---

> 📌 本文已依第二轮（2026-11-23～2026-12-02）GX10 实测更新：在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）上，Yopitek 代理的 9 款 ALFA 网卡全部使用 kernel 内置驱动，插上即可用，不需 DKMS。完整数据见 [ALFA 9 款网卡 ARM64 实测总表](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。仅在 GX10 实测，其他 GB10 机型未逐台测试。

你期待已久的 **NVIDIA DGX Spark**（代号 Project DIGITS）终于到货了。

{{< tldr >}}
NVIDIA DGX Spark 及所有 GB10 AI Server 的内置 MT7925 Wi-Fi 7 芯片存在已知连接缺陷。解法是插入 ALFA AWUS036ACM USB 网卡，mt76 驱动自 Kernel 4.19 内置核心，DGX OS Kernel 6.17+ 即插即用，十分钟完成连接。
{{< /tldr >}}


开箱、接上电源、屏幕显示 OOBE（首次开机引导画面）——一切都很顺利。然后你选了 Wi-Fi 网络，输入密码，画面转了三十秒……

**「无法连接到此网络。」**

再试一次。重启。Reset。依然失败。

你不是唯一遇到这个问题的人。在 [NVIDIA Developer Forums](https://forums.developer.nvidia.com) 上，**数十篇讨论帖**在抱怨同一件事：DGX Spark 的 Wi-Fi 故障。

这不是你的设置有问题。这是 DGX Spark 已知的设计缺陷。

---

## 问题根源：为什么 DGX Spark 的 Wi-Fi 这么难搞？

DGX Spark（以及所有基于 **NVIDIA GB10 Grace Blackwell Superchip** 的 AI Server）内置的是 **MediaTek MT7925 Wi-Fi 7 芯片**——规格上确实是顶级的硬件。

问题出在软件层。

### 三大致命伤

**① OOBE 阶段的 Wi-Fi supplicant 过度精简**

DGX Spark 的首次开机引导（OOBE）阶段使用了一个精简版的 `wpa_supplicant`。这个版本去掉了许多企业级验证功能，导致与特定品牌 AP（特别是 Ubiquiti UniFi）完全无法完成 association。

NVIDIA 官方在 **DGX Spark Release Notes（2026 年 4 月更新）** 中已明确记载此问题，但截至目前尚未完全修复。

**② WPA2-Enterprise 不兼容**

如果你的办公室或实验室使用 WPA2-Enterprise（常见于企业环境），DGX Spark 的内置 Wi-Fi 几乎确定无法连接。这不是配置文件能解决的问题——是驱动层与 supplicant 的双重限制。

**③ 随机出现的「No Wi-Fi Adapter Found」**

多名用户在 NVIDIA 论坛回报（讨论帖 #356183），DGX Spark 会在正常使用中突然显示「找不到无线网卡」，必须完整重启才能恢复。更糟的是，**断线后系统不会自动重连**——你必须手动执行 `nmcli` 指令。

| 问题 | 影响 |
|------|------|
| OOBE 无法连企业级 AP | UniFi / WPA2-Enterprise 全军覆没 |
| 随机「No Wi-Fi Adapter Found」 | 需重启，开发流程中断 |
| 断线不自动重连 | 远程管理等于废了 |
| Release Notes 承认问题 | 官方确认，非个案 |

> 💡 **好消息是：这些问题在软件层短期内难以完全修复，但硬件层有一个简单、稳定、完全兼容的解法。**

---

## 不是只有 DGX Spark——所有 GB10 AI Edge Server 都共用同一颗 Wi-Fi 芯片

DGX Spark 的 Wi-Fi 问题之所以受到大量讨论，纯粹因为它是 NVIDIA 自家品牌、最早出货。但实际上，**所有搭载 NVIDIA GB10 Grace Blackwell Superchip 的 AI Edge Server**，内部用的是同一颗 **MediaTek MT7925 Wi-Fi 7 芯片**——同样的 driver stack、同样的 `wpa_supplicant` 限制、同样的兼容性问题。

目前市场上可以买到的 GB10 AI Edge Server 共有六款：

### GB10 AI Edge Server 全线规格比较

所有机型共享以下核心规格：

| 核心元件 | 规格 |
|----------|------|
| Superchip | **NVIDIA GB10 Grace Blackwell** |
| CPU | **20-core Arm**（10× Cortex-X925 + 10× Cortex-A725） |
| GPU | **NVIDIA Blackwell GPU**，5th Gen Tensor Cores／4th Gen RT Cores |
| AI 性能 | **1 PFLOP FP4**（1000 TOPS AI） |
| 系统内存 | **128 GB LPDDR5x** unified，256-bit，273 GB/s 带宽 |
| 内存互连 | **NVLink-C2C**（5× PCIe 5.0 带宽） |
| NIC | **NVIDIA ConnectX-7** SmartNIC（200G × 2 QSFP） |
| 以太网 | **1× 10GbE RJ-45** |
| Wi-Fi 芯片 | **MediaTek MT7925** Wi-Fi 7（2×2） |
| 显示输出 | **1× HDMI 2.1a** |
| 操作系统 | **NVIDIA DGX OS**（基于 Ubuntu Linux） |
| 电源 | **240W** USB-C 外接变压器 |
| 双机堆叠 | 支持（最高 405B 参数模型） |

以下为各品牌差异项目：

| 项目 | **ASUS ASCENT GX10** | **MSI EdgeXpert** | **NVIDIA DGX Spark** | **HP ZGX Nano G1n** | **ALTOS BrainSphere GB10 F1** | **GIGABYTE AI TOP ATOM** |
|------|----------------------|-------------------|----------------------|---------------------|------------------------------|--------------------------|
| 存储选项 | 1TB / 2TB / 4TB NVMe | 1TB / 4TB NVMe | 1TB / 4TB NVMe | 1TB / 2TB / 4TB NVMe | 4TB NVMe | 1TB / 4TB NVMe（最高 Gen5） |
| Wi-Fi 模块 | AW-EM637（Wi-Fi 7） | Wi-Fi 7 | Wi-Fi 7 | MT7925（Wi-Fi 7） | Wi-Fi 7 | Wi-Fi 7 |
| 蓝牙 | BT 5.4 | BT 5.3 | BT 5.4 | BT 5.4 | BT 5.4 LE | BT 5.4 |
| USB | 4× USB 3.2 Gen 2×2 Type-C | 4× USB 3.2 Type-C | 4× USB Type-C | 4× USB Type-C | 4× USB 3.2 Gen 2×2 Type-C | 4× USB 3.2 Gen 2×2 Type-C |
| 体积 | 150×150×51mm | 151×151×52mm | 150×150×50.5mm | 150×150×51mm | 150×150×50mm | 150×150×50.5mm |
| 重量 | 1.48 kg | 1.2 kg | 1.2 kg | 1.25 kg | < 1.5 kg | 1.2 kg |
| 独家软件 | — | — | — | HP ZGX Toolkit | Altos aiGeni 平台 | — |

> ⚠️ **关键结论**：无论你买哪一家的 GB10 AI Edge Server，内置 Wi-Fi 都是同一颗 MediaTek MT7925，也都可能遇到同样的连接问题。下面的 ALFA USB 无线网卡解法，**六款预期全部适用**（仅在 ASUS GX10 实测，其他机型未逐台测试）。

---

## 解法：一张 USB 无线网卡，十分钟搞定

NVIDIA 官方仅测试 DGX OS（基于 Ubuntu 24.04），**所有 GB10 平台皆为 ARM64（aarch64）架构**，Kernel 版本 **6.17 以上**。

这意味着你需要的 USB 无线网卡必须满足三个条件：

1. ✅ **Linux Kernel 内置驱动**——不需编译、不需 DKMS
2. ✅ **ARM64 (aarch64) 完整支持**——能在 GB10 上即插即用
3. ✅ **成熟稳定**——经过社区广泛验证

Yopitek 代理的 9 款 ALFA USB 网卡在 GX10 实测的 kernel 6.17 上都符合这三点（GX10 实测，见文末「其他 ALFA 网卡」）。本文以最适合用作管理网络的 AWUS036ACM 为例。

### 🥇 推荐：ALFA AWUS036ACM

| 项目 | 内容 |
|------|------|
| 芯片 | **MediaTek MT7612U** |
| 驱动 | **Linux Kernel 内置 mt76**（自 Kernel 4.19 起） |
| 频段 | 双频 2.4GHz + 5GHz（AC1200） |
| 天线 | 2× RP-SMA 可拆卸 5dBi 天线（可更换更高增益） |
| 接口 | USB 3.0 Type-A |
| 监听模式 | ✅ 完整支持 |
| AP 模式 | ✅ 支持 |
| TAA 认证 | ✅ 符合美国政府采购规范 |

#### 为什么是它？六个理由

**1. 免驱即插即用**

mt76 驱动自 Linux Kernel 4.19 起内建于核心主线。DGX Spark 的 Kernel 6.17 自然完整支持。插入 USB 后，系统**自动加载驱动**——你什么都不需要安装。

**2. ARM64 实测验证**

MT7612U 已在 Raspberry Pi OS（aarch64）、Ubuntu Server（ARM64）等多个 ARM 平台上经过多年验证。我们也在 GB10 平台的 ASUS GX10（kernel 6.17）实测：插上即自动加载 `mt76x2u`，不需任何 patch。

**3. 零编译、零设置**

mt76 驱动已在主线多年，DGX OS 更新 Kernel 后，ACM 依然即插即用。（Realtek 机型在 kernel 6.17 上同样免编译；各卡最低版本不同，低于该版本才需要 DKMS。）

**4. 支持监听模式与数据包注入**

如果你打算在 DGX Spark 上跑 Kali Linux VM 进行安全研究，ACM 支持监听模式（Monitor Mode）、数据包注入（Packet Injection）和虚拟接口（VIF）。GX10 第二轮实测（仅限授权测试／自有网络）注入成功率为 2.4 GHz 73%、5 GHz 90%；ACH、EACS、ACS、ACHM、AX、AXER 则在两频皆达 30/30（100%）。

**5. 可换天线**

2 支 RP-SMA 可拆卸天线。出厂附 5dBi，你可以视需求更换为 7dBi 或 9dBi 高增益天线——非常适合机房、工厂等 Wi-Fi 信号较弱的边缘部署场景。

**6. TAA 认证**

如果你的单位有政府采购规范要求，ALFA AWUS036ACM 是少数具备 **TAA 认证**的外接 USB 无线网卡。

---

## 实战：十分钟从「无线网络」到「双网并行」

以下是你在 DGX Spark 上使用 ALFA AWUS036ACM 的完整流程：

### 第一步：插入 USB 网卡

DGX Spark 的 USB 端口都是 USB-C，请通过 USB-C 转 USB-A 转接器（支持数据传输）将 AWUS036ACM 插入。

打开终端机，执行：

```bash
dmesg | tail -20
```

你应该会看到类似这样的输出：

以下为 AWUS036ACM 在 ASUS GX10（kernel 6.17.0-1014-nvidia）上的实测 dmesg 输出（MAC 地址已遮蔽）：

```
usb 5-1: new high-speed USB device number 2 using xhci-hcd
usb 5-1: New USB device found, idVendor=0e8d, idProduct=7612, bcdDevice= 1.00
mt76x2u 5-1:1.0: ASIC revision: 76120044
mt76x2u 5-1:1.0: ROM patch build: 20141115060606a
mt76x2u 5-1:1.0: Firmware Version: 0.0.00
usbcore: registered new interface driver mt76x2u
mt76x2u 5-1:1.0 wlxXXXXXXXXXXXX: renamed from wlan0
```

**这就是「驱动已自动加载」的信号。** 整个过程你没有安装任何东西。

### 第二步：确认网卡被系统识别

```bash
nmcli device status
```

你应该看到 `wlan1`（或 `wlx...`）出现在列表中，状态为 `disconnected`。

### 第三步：连接到 Wi-Fi

```bash
# 扫描可用网络
nmcli device wifi list

# 连接到你的 SSID (以 "MyLabWiFi" 为例)
sudo nmcli device wifi connect "MyLabWiFi" password "your-password"

# 确认连接状态
nmcli connection show --active
```

### 第四步：设置开机自动连接

如果上一步成功，`nmcli` 会自动建立连接配置文件。之后每次开机都会自动连接。

你可以用以下指令确认配置文件已保存：

```bash
nmcli connection show
```

看到你的 SSID 出现在列表中——完成。从插入 USB 到 Wi-Fi 稳定连接，**总计不超过十分钟**。

---

## 这才叫真正的 AI Server 网络架构

有了 AWUS036ACM 之后，你的 DGX Spark 网络配置可以升级为专业的**双网络架构**：

{{< mermaid >}}
%%{init:{"theme":"dark","themeVariables":{"primaryColor":"#2d1f4e","primaryTextColor":"#e2d9f3","primaryBorderColor":"#7c3aed","lineColor":"#9d6dff","secondaryColor":"#1a1030","tertiaryColor":"#0e0818","background":"#0e0818","mainBkg":"#1e1040","nodeBorder":"#7c3aed","clusterBkg":"#150d2a","titleColor":"#c4b5fd","edgeLabelBackground":"#1a1030","attributeBackgroundColorEven":"#1e1040","attributeBackgroundColorOdd":"#150d2a"}}}%%
flowchart TD
    subgraph sub1["🌐 网络层"]
        direction LR
        A["⚡ 10GbE / ConnectX-7<br/>模型训练 · 大量数据传输"]
        B["📡 ALFA AWUS036ACM<br/>SSH 管理 · Jupyter · 系统更新"]
    end

    C["🖥️ DGX Spark / GB10<br/>ARM64 ｜ 128GB ｜ 20 核 CPU"]

    subgraph sub2["🎯 应用场景"]
        D["🤖 AI 开发者<br/>推理 + SSH 双线并行"]
        E["🔐 安全实验室<br/>LLM 训练 + 渗透测试"]
        F["🚀 边缘部署<br/>生产网络 + 管理隔离"]
    end

    A -->|高速数据| C
    B -->|管理连接| C
    C --> D
    C --> E
    C --> F
{{< /mermaid >}}

**为什么要分两条路？**

AI 模型训练时的网络流量非常可观——下载预训练权重、同步数据集、分布式训练通讯。如果把这些流量跟 SSH 管理混在同一条线路上：

- SSH 操作会变得迟缓甚至 timeout
- 10GbE 的高带宽被管理流量浪费
- 一旦主要连接中断（例如模型下载卡住），你连远程修复的机会都没有

分开之后，**管理连接永远稳定、不受模型工作负载影响**。

---

## 三种场景，一张网卡

### 场景 A：AI 开发者
```
10GbE → 模型推理, 数据传输
ALFA ACM → SSH, Jupyter Notebook, 系统更新
```

### 场景 B：安全研究实验室（仅限自有或已获授权的网络）
```
GB10 → 跑 LLM fine-tuning
Kali Linux VM → USB 直通 ALFA ACM → 无线网络渗透测试
```

### 场景 C：边缘部署（工厂／仓库）
```
10GbE → 接生产网络
ALFA ACM + 高增益天线 → 连至办公室管理 WiFi
```

---

## 常见疑问

**Q：AWUS036ACM 的 MT7612U 跟 GB10 内置的 MT7925 不是同家芯片吗？**

A：同为 MediaTek，但驱动架构完全不同。MT7925 使用 `mt7925e` 驱动，属于较新的 PCIe 接口，驱动仍在打磨。MT7612U 使用 `mt76` USB 驱动，从 Kernel 4.19 发展至今已极度成熟。

**Q：这张网卡在 DGX OS 以外还能用吗？**

A：当然。MT7612U 的驱动是 Linux Kernel 主线的一部分，Ubuntu、Debian、Raspberry Pi OS、Kali Linux、Fedora、Arch Linux——只要是 Kernel 4.19+，全部即插即用。

---

## 其他 ALFA 网卡：GX10 实测结果

我们在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）实测 Yopitek 代理的 9 款 ALFA 网卡，全部使用 kernel 内置驱动，插上即可用，不需 DKMS。其他 GB10 机型（DGX Spark、MSI EdgeXpert、GIGABYTE AI TOP ATOM、ALTOS BrainSphere、HP ZGX Nano）使用同一款 GB10 与 NVIDIA kernel 系列，预期行为相同，但未逐台测试。

| 型号 | 芯片 | 内置驱动 | 数据包注入（GX10 实测） | 适合用途 |
|------|------|----------|----------------------|----------|
| AWUS036ACM | MediaTek MT7612U | mt76x2u | ✅ 2.4G 73%／5G 90% | 管理网络、AP、授权测试 |
| AWUS036ACHM | MediaTek MT7610U | mt76x0u | ✅ 双频 30/30（100%） | 管理网络、AP、授权测试 |
| AWUS036ACH | Realtek RTL8812AU | rtw88_8812au | ✅ 双频 30/30（100%） | 授权测试、远距离接收 |
| AWUS036ACS | Realtek RTL8811AU | rtw88_8821au | ✅ 双频 30/30（100%） | 授权测试、随身携带 |
| AWUS036EACS | Realtek RTL8821CU（含蓝牙） | rtw88_8821cu | ✅ 双频 30/30（100%） | 授权测试 |
| AWUS036AX | Realtek RTL8832BU | rtw89_8852bu | ✅ 双频 30/30（100%） | Wi-Fi 6 连接、AP、授权测试 |
| AWUS036AXER | Realtek RTL8832BU | rtw89_8852bu | ✅ 双频 30/30（100%） | Wi-Fi 6 连接、AP、授权测试 |
| AWUS036AXM | MediaTek MT7921AUN | mt7921u | ⚠️ GX10 / kernel 6.17 上未验证 | Wi-Fi 6E AP（6G HE20 WPA3 实测） |
| AWUS036AXML | MediaTek MT7921AUN | mt7921u | ⚠️ GX10 / kernel 6.17 上未验证 | Wi-Fi 6E AP（2.4/5/6G HE20 WPA3+HE 实测） |

AWUS036AXM / AXML 的监听模式与数据包注入在 GX10 / kernel 6.17 上未验证（两款皆实测通过 2.4 / 5 / 6 GHz HE20 WPA3 AP，6G HE80 为 AP 可启动、客户端未连上／未验证）。监听与注入仅限授权测试／自有网络。各卡驱动进入主线的最低 kernel 版本：ACM／ACHM 4.19、AXM／AXML 5.18、EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17，低于该版本才需要社区 DKMS 驱动。完整数据见 [ALFA 9 款网卡 ARM64 实测总表](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。

---


{{< faq >}}

## 总结：不管你是哪一台 GB10，十分钟让它真正上线

无论你买的是 NVIDIA DGX Spark、ASUS ASCENT GX10、MSI EdgeXpert、HP ZGX Nano、ALTOS BrainSphere GB10 F1 还是 GIGABYTE AI TOP ATOM——这些 GB10 AI Edge Server 都是性能惊人的 AI 开发设备：128GB 统一内存、20 核 ARM CPU、ConnectX-7 200GbE 网络。但所有机型都共用同一颗 MediaTek MT7925 Wi-Fi 芯片，也都有可能被同一个连接问题卡住第一步。

ALFA AWUS036ACM 的解决方案简单到近乎荒谬：**插入 USB，搞定。**

但正是这种「简单」，才是工程师真正的生产力——你不该花时间 debug Wi-Fi 驱动，你应该把时间花在训练模型。

与其他解决方案相比，ALFA AWUS036ACM 的优势一目了然：

| 方案 | 时间 | 稳定度 | 维护成本 |
|------|------|--------|---------|
| 等 NVIDIA 修好 Wi-Fi 驱动 | 未知（数月？） | 不确定 | 低 |
| 买一台 Wi-Fi 桥接器 | 30 分钟设置 | 中等 | 中 |
| **ALFA AWUS036ACM** | **< 10 分钟** | **最高** | **零** |

十分钟，一张 USB 网卡，让你的 AI Server 真正上线。

---

> 📌 **ALFA AWUS036ACM：购买或询价请联系 Yopitek** → [Yopitek 产品页](/zh-cn/products/alfa/awus036acm/)
>
> 榆閤科技 (Yopitek) 为 ALFA Network 台湾授权代理商
> 产品订购或技术问题欢迎来信洽询：sales@yupitek.com

---

*参考来源：NVIDIA DGX Spark Release Notes、NVIDIA Developer Forums、morrownr/USB-WiFi GitHub、ALFA Network Docs、Linux Kernel Wireless Documentation*

## 参考文献

1. [NVIDIA DGX Spark 官方文档](https://developer.nvidia.com/dgx-spark)
2. [NVIDIA Developer Forums](https://forums.developer.nvidia.com/)
3. [morrownr/USB-WiFi GitHub 项目](https://github.com/morrownr/USB-WiFi)
4. [Linux Kernel Wireless Documentation](https://wireless.wiki.kernel.org/)
5. [ALFA Network 官方网站](https://www.alfa.com.tw/)
