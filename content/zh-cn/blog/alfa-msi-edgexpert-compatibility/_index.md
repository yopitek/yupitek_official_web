---
title: "ALFA 无线网卡是否支持 MSI EdgeXpert（GB10）"
date: 2026-09-03
draft: false
slug: "alfa-msi-edgexpert-compatibility"
tags:
  - "ALFA"
  - "MSI"
  - "EdgeXpert"
  - "GB10"
  - "DGX-OS"
  - "AWUS036ACM"
  - "AWUS036AXML"
  - "ARM64"
categories:
  - "边缘 AI / GPU 伺服器"
description: "ALFA 9 款 USB 网卡在 MSI EdgeXpert（GB10）的兼容性：ASUS GX10 实测 kernel 6.17 全部使用内置驱动、插上即用免 DKMS；6 款两频注入达 30/30，AXM／AXML 监听与注入未验证。"
featureimage: ""
author: "benny-lai"
lastmod: 2026-12-02
---

> 📌 本文已依第二轮（2026-11-23～2026-12-02）GX10 实测更新：在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）上，Yupitek 代理的 9 款 ALFA 网卡全部使用 kernel 内置驱动，插上即可用，不需 DKMS。完整数据见 [ALFA 9 款网卡 ARM64 实测总表](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。仅在 GX10 实测，其他 GB10 机型未逐台测试。

## 1. 问题摘要

客户询问：「ALFA 系列 USB 无线网卡能否在 MSI EdgeXpert（NVIDIA GB10 Grace Blackwell）AI 超级电脑上使用？」

简短结论：MSI EdgeXpert 与 NVIDIA DGX Spark 使用同一款 GB10 芯片与 NVIDIA kernel 系列。我们在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）实测 Yupitek 代理的 9 款 ALFA USB 网卡（AWUS036ACM / ACHM / ACH / ACS / EACS / AX / AXER / AXM / AXML），全部使用 kernel 内置驱动，插上即可用，不需编译或 DKMS。预期行为相同，但仅在 GX10 实测，MSI EdgeXpert 未逐台测试。功能差异（第二轮 2026-11-23～2026-12-02）：9 款皆通过 2.4 & 5 GHz（5G 80 MHz）AP 与 WPA3-SAE（AXM／AXML 另实测通过 6 GHz HE20 WPA3 AP，6G HE80 为 AP 可启动、客户端未连上／未验证）；7 款已验证监听与数据包注入（其中 6 款两频 30/30＝100%，ACM 为 73%／90%，仅限授权测试／自有网络），MediaTek MT7921AUN 机型（AWUS036AXM / AXML）的监听与注入在 GX10 / kernel 6.17 上未验证。各卡驱动进入主线的最低 kernel 版本不同（ACM／ACHM 4.19、AXM／AXML 5.18、EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），低于该版本的旧 kernel 才需要社区 DKMS 驱动。注意：EdgeXpert 的 4 个 USB 端口均为 USB Type-C（20Gbps），ALFA 网卡（AXML 除外）需使用 USB-C to USB-A 转接器。

判定母体：Yupitek 代理的 9 款 ALFA USB 网卡（AWUS036ACM / ACHM / ACS / EACS / ACH / AX / AXER / AXML / AXM）。

## 2. 分析目标硬件规格架构

### 2.1 MSI EdgeXpert 硬件规格

| 项目 | 规格 |
|---|---|
| 产品名称 | MSI EdgeXpert（型号：EdgeXpert-MS-C931 / 59STW 等） |
| 核心芯片 | NVIDIA GB10 Grace Blackwell Superchip（DGX Spark 平台） |
| CPU | 20-core Arm（10× Cortex-X925 + 10× Cortex-A725），ARMv9.2-A |
| GPU | NVIDIA Blackwell 架构，6144 CUDA 核心，第五代 Tensor Core，第四代 RT Core |
| AI 性能 | 最高 1 PetaFLOP（FP4, Sparse）/ 1000 TOPS |
| 系统内存 | 128GB LPDDR5x 统一内存（256-bit，273 GB/s） |
| 存储 | 1TB 或 4TB NVMe M.2 SSD（自加密，PCIe Gen5） |
| USB | 4× USB 3.2 Gen 2×2 Type-C（最高 20Gbps） |
| 显示输出 | 1× HDMI 2.1a（4× DP1.4a 可经由 USB-C Alt Mode） |
| 有线网络 | 1× 10GbE RJ45 + NVIDIA ConnectX-7 SmartNIC（QSFP 200GbE，系统间互连） |
| 无线网络 | Wi-Fi 7 + Bluetooth 5.4 |
| 操作系统 | NVIDIA DGX OS（基于 Ubuntu Linux，kernel 6.x） |
| 架构 | aarch64（ARM64） |
| 尺寸 | 151 × 151 × 52 mm（约 5.95" × 5.95" × 2.05"） |
| 重量 | 约 1.2 kg（2.65 lbs） |
| 供电 | 240W USB-C 电源供应器 |
| 版本 | 消费版 / 工业版（EdgeXpert-MS-C931，宽温 / 工业级应用） |

### 2.2 软件环境：NVIDIA DGX OS

MSI EdgeXpert 出厂预装 NVIDIA DGX OS，与 DGX Spark / ASUS GX10 完全相同：

| 项目 | 说明 |
|---|---|
| 基础 | Ubuntu Linux（NVIDIA 定制） |
| Kernel | Linux 6.x |
| 架构 | aarch64（ARM64） |
| 预装软件 | NVIDIA AI 软件堆栈（CUDA、cuDNN、TensorRT、PyTorch、Jupyter 等） |
| 软件包管理 | apt |

### 2.3 与 DGX Spark 的差异

MSI EdgeXpert 是 DGX Spark 平台的 OEM 版本，核心硬件与软件完全相同：

| 项目 | MSI EdgeXpert | NVIDIA DGX Spark |
|---|---|---|
| 结构设计 | MSI 定制机壳，工业版选项 | NVIDIA 参考机壳 |
| 存储选项 | 1TB / 4TB | 最高 4TB |
| 目标市场 | 边缘 AI / 工业 AI / 桌面开发 | 桌面 AI 开发 |
| 配件 | MSI 原厂配件 | NVIDIA 原厂配件 |

对 ALFA 兼容性的影响：预期无影响（仅在 GX10 实测，其他 GB10 机型未逐台测试）。USB 控制器、kernel 版本、驱动框架均与 DGX Spark 完全相同。

### 2.4 USB Type-C 转接需求

EdgeXpert 的 4 个 USB 端口均为 Type-C，ALFA 全系列网卡（除 AXML 为 USB-C 外）均为 USB Type-A，需使用转接器。建议选择支持 USB 3.2 Gen 2×2（20Gbps）的转接器。

## 3. 分析目前 ALFA 网卡规格和芯片组

截至 2026 年 9 月，Yupitek 代理的 ALFA Network USB 无线网卡产品线如下（判定母体：9 款）：

| 机型 | Wi-Fi 等级 | 芯片组 | 接口 | Linux 内置驱动（最低 kernel 版本） |
|---|---|---|---|---|
| AWUS036AXML | Wi-Fi 6E（6GHz HE20 WPA3 实测；2.4/5/6G 皆测 WPA3+HE） | MediaTek MT7921AUN | USB-C / USB 3.2（实测 5000M） | ✅ 内置（mt7921u，5.18+） |
| AWUS036AXM | Wi-Fi 6E（6GHz HE20 WPA3 实测；仅 6G HE20 证实 WPA3+HE） | MediaTek MT7921AUN | USB 3.2（USB 3 未验证；经 USB 2.0 OTG 线测试） | ✅ 内置（mt7921u，5.18+） |
| AWUS036AX | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2（USB 3 未验证；经 USB 2.0 OTG 线测试） | ✅ 内置（rtw89_8852bu，6.17+） |
| AWUS036AXER | Wi-Fi 6 | Realtek RTL8832BU | USB 3.2（USB 3 未验证；经 USB 2.0 OTG 线测试） | ✅ 内置（rtw89_8852bu，6.17+） |
| AWUS036ACH | Wi-Fi 5 (AC1200) | Realtek RTL8812AU | USB-C 3.0（实测 5000M，USB-C 直插） | ✅ 内置（rtw88_8812au，6.14+） |
| AWUS036ACHM | Wi-Fi 5 (AC600) | MediaTek MT7610U | USB 2.0 | ✅ 内置（mt76x0u，4.19+） |
| AWUS036ACM | Wi-Fi 5 (AC1200) | MediaTek MT7612U | USB 3.0（USB 3 未验证；经 A 转 C 转接头测试） | ✅ 内置（mt76x2u，4.19+） |
| AWUS036ACS | Wi-Fi 5 (AC600) | Realtek RTL8811AU | USB 2.0 | ✅ 内置（rtw88_8821au，6.14+） |
| AWUS036EACS | Wi-Fi 5 (AC600) + 蓝牙 | Realtek RTL8821CU | USB 2.0 | ✅ 内置（rtw88_8821cu，6.2+） |

注：GX10 实测的 kernel 6.17 已内置全部 9 款驱动；各卡最低 kernel 版本不同（见上表括号）。kernel 低于该卡最低版本的旧系统，才需要安装社区维护的 DKMS 驱动。

## 4. 适用机型与芯片组

### 4.1 推荐等级分类

| 推荐等级 | 机型（芯片组） | 说明 |
|---|---|---|
| ✅ 授权安全测试（两频 30/30） | AWUS036ACH / AWUS036EACS / AWUS036ACS / AWUS036ACHM / AWUS036AX / AWUS036AXER | 内置驱动免安装；6 款在第二轮两频注入皆达 30/30（100%，仅限授权测试／自有网络）；第一轮端到端 WPA handshake `.22000` 已实证 |
| ✅ 推荐 | AWUS036ACM（MT7612U） | 内置驱动免安装；monitor、第二轮注入（2.4 GHz 73%、5 GHz 90%）、5 GHz 80 MHz AP 与双频 WPA3 皆可用（2.4G WPA2 客户端未连上） |
| ✅ 推荐（Wi-Fi 6） | AWUS036AX / AXER（RTL8832BU） | 内置驱动免安装；第二轮两频注入皆达 30/30（100%），5G 80 MHz 与 WPA3 AP（AX 含 WPA3+HE；AXER 5G HE 客户端未验证） |
| ⚠️ Wi-Fi 6E AP／一般连接 | AWUS036AXML / AXM（MT7921AUN） | 内置驱动；实测通过 2.4/5/6 GHz HE20 WPA3 AP（6G HE80：AP 可启动、客户端未连上／未验证；AXML 三频 WPA3+HE，AXM 仅 6G HE20）；监听与注入在 **GX10 / kernel 6.17 上未验证** |

### 4.2 使用场景建议

| 使用场景 | 建议机型 | 说明 |
|---|---|---|
| 边缘 AI 网关无线上网 | 9 款皆可（例如 AWUS036ACM / ACHM） | 全部为 kernel 内置驱动，插上即可用 |
| 工业环境无线渗透测试 | AWUS036ACH / EACS / ACS / ACHM / AX / AXER | 第二轮两频注入皆 30/30（100%）、第一轮端到端 `.22000`（仅限授权测试／自有网络）；AXM / AXML 监听与注入在 GX10 / kernel 6.17 上未验证 |
| Wi-Fi 6 + AP 热点 | AWUS036AX / AXER | 2x2、80MHz AP 实测可用 |
| 6GHz 频段 | AWUS036AXML / AWUS036AXM | 两款皆实测通过 6 GHz HE20 WPA3 AP（6G HE80：AP 可启动、客户端未连上／未验证）；AXML 2.4/5/6G WPA3+HE，AXM 仅 6G HE20 |
| 不需要外置 WiFi | — | EdgeXpert 已内置 Wi-Fi 7，一般上网不需外置 |

## 5. 环境需求

### 5.1 硬件需求

| 项目 | 需求 |
|---|---|
| USB 转接器 | USB-C to USB-A 转接器或传输线（AXML 除外），建议支持 USB 3.2 Gen 2×2 |
| 供电 | MSI EdgeXpert 原厂 240W USB-C 电源供应器 |

### 5.2 软件需求

| 项目 | 需求 |
|---|---|
| DGX OS 版本 | 任意现役版本（kernel 6.x） |
| Kernel 版本 | kernel 6.17（实测 6.17.0-1014-nvidia）已内置全部 9 款网卡的驱动，不需编译工具；各卡最低版本不同（ACM／ACHM 4.19、AXM／AXML 5.18、EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），低于该版本才需安装社区 DKMS 驱动 |
| 无线管理工具 | iw、network-manager（DGX OS 默认安装） |

## 6. 兼容性判定

### Yupitek 代理的 ALFA 机型 × MSI EdgeXpert（GB10）兼容性矩阵

| 机型 | 芯片组 | 驱动（kernel 内置） | USB 检测 | STA 上网 | AP 模式 | Monitor | 数据包注入 | 安装难度 | 综合评价 |
|---|---|---|---|---|---|---|---|---|---|
| AWUS036EACS | RTL8821CU | rtw88_8821cu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 双频 30/30（100%） | 免安装 | ⭐ 最佳 |
| AWUS036ACH | RTL8812AU | rtw88_8812au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 双频 30/30（100%） | 免安装 | ⭐ 最佳 |
| AWUS036ACS | RTL8811AU | rtw88_8821au | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 双频 30/30（100%） | 免安装 | ⭐ 最佳 |
| AWUS036ACHM | MT7610U | mt76x0u | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 双频 30/30（100%） | 免安装 | ⭐ 最佳 |
| AWUS036AX | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3+HE | ✅ | ✅ 双频 30/30（100%） | 免安装 | ✅ 良好 |
| AWUS036AXER | RTL8832BU | rtw89_8852bu | ✅ | ✅ | ✅ 5G 80 MHz + WPA3 | ✅ | ✅ 双频 30/30（100%） | 免安装 | ✅ 良好 |
| AWUS036ACM | MT7612U | mt76x2u | ✅ | ✅ | ✅ 5G 80 MHz（2.4G 仅 WPA3） | ✅ | ✅ 2.4G 73%／5G 90% | 免安装 | ✅ 良好 |
| AWUS036AXML | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 2.4/5/6G HE20 WPA3+HE | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | 免安装 | ⚠️ Wi-Fi 6E AP／连接 |
| AWUS036AXM | MT7921AUN | mt7921u | ✅ | ✅ | ✅ 6G HE20 WPA3+HE | ⚠️ GX10 / kernel 6.17 上未验证 | ⚠️ GX10 / kernel 6.17 上未验证 | 免安装 | ⚠️ Wi-Fi 6E AP／连接 |

判定依据：第二轮（2026-11-23～2026-12-02；端到端 `.22000` 沿用第一轮）于 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）实机测试，测试对象为自有 Wi-Fi 与自有手机。MSI EdgeXpert 使用同一款 GB10 与 NVIDIA kernel 系列，预期行为相同，但仅在 GX10 实测，MSI EdgeXpert 未逐台测试。完整数据见 [ALFA 9 款网卡 ARM64 实测总表](/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/)。

## 7. 超详细 Step by Step 设置步骤

MSI EdgeXpert 的安装步骤与 NVIDIA DGX Spark 预期相同（步骤在 GX10 实测）。以下为精简版，完整步骤请参考 [ALFA 无线网卡是否支持 NVIDIA DGX Spark](/zh-cn/blog/alfa-nvidia-dgx-spark-compatibility/) 第 7 节。

### 7.1 MediaTek 芯片机型（AWUS036ACM / ACHM / AXM / AXML）

**步骤 1：插入网卡**

使用 USB-C to USB-A 转接器（AXML 可直插），将 ALFA 网卡插入 EdgeXpert 的 USB-C 端口。

**步骤 2：确认 USB 检测**

```bash
lsusb
# 预期输出范例 (AWUS036ACM / MT7612U):
# Bus 001 Device 003: ID 0e8d:7612 MediaTek Inc. MT7612U 802.11a/b/g/n/ac Wireless Adapter
```

**步骤 3：确认网络接口**

```bash
ip link show
# 应自动出现 wlx 开头的接口 (in-kernel 驱动自动加载)
```

**步骤 4：连接 WiFi**

```bash
nmcli dev wifi connect "SSID" password "密码"
```

### 7.2 Realtek 芯片机型（AWUS036ACH / ACS / EACS / AX / AXER）

kernel 6.17（GX10 实测版本）已内置全部 Realtek 机型的驱动，步骤与 MediaTek 机型相同，不需编译（最低版本：EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17）：

```bash
# 1. 确认 kernel 版本 (6.17 以上即内置全部 Realtek 机型驱动; GX10 实测为 6.17.0-1014-nvidia)
uname -r

# 2. 插入网卡后确认驱动已自动加载
lsusb
lsmod | grep -E "rtw88|rtw89"
ip link show

# 3. 连接 WiFi
nmcli dev wifi connect "SSID" password "密码"
```

各机型自动加载的模块：ACH → `rtw88_8812au`、ACS → `rtw88_8821au`、EACS → `rtw88_8821cu`、AX / AXER → `rtw89_8852bu`。若 `uname -r` 低于该卡的最低版本（旧版系统），才需要安装社区维护的 DKMS 驱动（例如 RTL8812AU 的 morrownr/8812au-20210820）。

### 7.3 监听模式（渗透测试）

⚠️ 仅在自有或已取得授权的网络进行监听与注入测试。

```bash
sudo apt install -y aircrack-ng
IF=wlx00c0caXXXXXX   # 换成 ip link 查到的接口名称
sudo ip link set $IF down
sudo iw dev $IF set type monitor
sudo ip link set $IF up
sudo aireplay-ng --test $IF
```

- 不要运行 `airmon-ng check kill`：它会关闭 NetworkManager，让主机对外断线。
- AWUS036AXM / AXML 的监听模式、数据包注入与 handshake 截取在 ASUS GX10 / kernel 6.17 上未验证。
- hcxdumptool 被动扫描（第二轮）：刚重插后于 ACM、ACHM、ACH、AX、AXER（`README.md`）与 ACS（`matrix.yaml` r2）实测通过；经多轮监听／AP 后重插可恢复。EACS、AXM、AXML 第二轮未验证；端到端 `.22000`（第一轮）请使用 `airodump-ng` + `aireplay-ng`。

## 8. 常见错误与排解

| 症状 | 可能原因 | 排解方式 |
|---|---|---|
| lsusb 看不到 ALFA 网卡 | USB-C 转接器不良 / 仅充电规格 | 更换支持数据传输的 USB 3.2 Gen 2×2 转接器；尝试不同 USB-C 端口 |
| MediaTek 芯片无 wlan 接口 | module 未自动加载 / firmware 缺失 | `sudo modprobe mt76x2u`；`sudo apt install linux-firmware`；检查 `dmesg \| grep mt76` |
| Realtek 卡插上后没有 wlan 接口 | kernel 低于该卡最低版本（EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17），未内置对应驱动 | 以 `uname -r` 确认版本；升级 kernel，或在旧 kernel 安装社区 DKMS 驱动 |
| 反复切换 monitor／AP 后扫不到任何信号 | RX 停滞（RX stall） | 拔插网卡让 USB 重新枚举 |
| EACS／AXML 重插后没有 wlx 接口 | 蓝牙＋Wi-Fi 复合设备 probe 卡住 | 换一个 USB 端口重插 |
| WiFi 速度慢 | 转接器仅支持 USB 2.0 | 更换 USB 3.2 Gen 2×2 转接器 |
| 内置 Wi-Fi 7 与外置冲突 | 路由冲突 | `sudo nmcli radio wifi off` 禁用内置 WiFi 后再使用外置 |
| 工业环境高温下不稳定 | 散热 / 工业版差异 | 确认使用工业版 EdgeXpert（MS-C931）；确保环境温度在规格范围内 |

## 9. 已知限制

- USB Type-C 转接需求：除 AXML 外，所有 ALFA 网卡需 USB-C to USB-A 转接器
- MT7921AUN 机型（AWUS036AXM / AXML）：监听模式、数据包注入与 handshake 截取在 GX10 / kernel 6.17 上未验证；两款皆实测通过 2.4 / 5 / 6 GHz HE20 WPA3 AP（6G HE80：AP 可启动，客户端未连上／未验证；AXML 三频 WPA3+HE，AXM 仅 6G HE20）
- 实测范围：仅在 ASUS GX10（kernel 6.17.0-1014-nvidia）实测；MSI EdgeXpert 未逐台测试，预期行为相同
- hcxdumptool 被动扫描（第二轮）：刚重插后于 ACM、ACHM、ACH、AX、AXER（`README.md`）与 ACS（`matrix.yaml` r2）通过；EACS、AXM、AXML 第二轮未验证，多轮监听／AP 后若停滞请重插。
- 内置 Wi-Fi 7 可能与外置冲突：EdgeXpert 已内置 Wi-Fi 7 + BT 5.4
- AP 模式需手动设置：DGX OS 默认为开发环境
- 6GHz 法规限制：Wi-Fi 6E 可用性取决于法规区域
- 旧 kernel：kernel 低于该卡最低版本（EACS 6.2、ACH／ACS 6.14、AX／AXER 6.17）的系统，Realtek 机型才需社区 DKMS 驱动，且每次 kernel 更新后需重新编译
- 工业版差异不影响兼容性：MSI 工业版（MS-C931）的硬件规格与消费版相同，USB WiFi 兼容性一致

反驳条件：若 MSI 官方规格页变更（USB 端口规格调整、kernel 版本低于 6.x），或实机测试发现 mt76x2u / mt7921u 在 DGX OS 上无法自动加载，本文第 6 节兼容性矩阵需重新查看；若 NVIDIA kernel 更新后内置驱动行为改变，需重新实测。

## 10. 参考来源 URL

| 来源 | 说明 | URL | 查核状态 | 查核日期 |
|---|---|---|---|---|
| MSI EdgeXpert 官方商城（US） | EdgeXpert 消费版规格 | https://us-store.msi.com/MSI-EdgeXpert-Blackwell-AI-Supercomputer | ✅ 已查核 | 2026-09-03 |
| MSI EdgeXpert 商城（TW） | EdgeXpert 消费版规格（23STW） | https://tw-store.msi.com/products/edgexpert-23stw-bgb104tg4 | ✅ 已查核 | 2026-09-03 |
| MSI 工业电脑官方公告 | EdgeXpert 产品发布信息 | https://ipc.msi.com/en/news/146241 | ✅ 已查核 | 2026-09-03 |
| NVIDIA DGX Spark 官方页面 | GB10 平台信息 | https://www.nvidia.com/en-us/products/workstations/dgx-spark/ | ✅ 已查核 | 2026-09-03 |
| morrownr/8812au GitHub | RTL8812AU Linux 驱动 | https://github.com/morrownr/8812au-20210820 | ✅ 已查核 | 2026-09-03 |
| ALFA 9 款网卡 ARM64 实测总表（Yopitek） | ASUS GX10 + Ubuntu 24.04 ARM64 实机测试 | https://yupitek.com/zh-cn/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/ | ✅ 实测（第二轮） | 2026-12-02 |
| ALFA Network 产品总览（Yopitek） | Yupitek 代理的 ALFA 产品规格 | /zh-cn/products/alfa/ | ✅ 已查核 | 2026-09-03 |

相关文章：[ALFA 无线网卡是否支持 NVIDIA DGX Spark](/zh-cn/blog/alfa-nvidia-dgx-spark-compatibility/)｜[ALFA 无线网卡是否支持 ASUS Ascent GX10](/zh-cn/blog/alfa-asus-ascent-gx10-compatibility/)｜[ALFA 无线网卡是否支持 ALTOS BrainSphere GB10 F1](/zh-cn/blog/alfa-altos-brainsphere-gb10-compatibility/)｜[ALFA 无线网卡是否支持 GIGABYTE AI TOP ATOM](/zh-cn/blog/alfa-gigabyte-ai-top-atom-compatibility/)｜[ALFA 无线网卡是否支持 NVIDIA Jetson Nano](/zh-cn/blog/alfa-nvidia-jetson-nano-compatibility/)

免责声明：本文兼容性判定以第二轮（2026-11-23～2026-12-02）在 ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17.0-1014-nvidia）的实机测试为基准。MSI EdgeXpert 与 GX10 使用同一款 GB10 与 NVIDIA kernel 系列，预期行为相同，但未逐台测试。GX10 实测的 kernel 6.17 已内置 ALFA 9 款网卡的驱动（各卡最低版本不同），kernel 低于该卡最低版本时才需社区 DKMS 驱动。EdgeXpert 已内置 Wi-Fi 7，外置 ALFA 主要用于渗透测试或特殊芯片组需求。监听与注入仅限在自有或已取得授权的网络进行。
