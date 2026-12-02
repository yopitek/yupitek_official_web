---
title: "ALFA Network USB Wi-Fi アダプター 比較表"
description: "ALFA Network の USB Wi-Fi アダプター 9 製品の仕様比較：チップセット、Linux ドライバー、Monitor／Injection／AP／WPA3 AP 対応状況、ASUS GX10（Ubuntu 24.04 ARM64、kernel 6.17）第2ラウンド実測結果を掲載。"
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

下表は ALFA Network の USB Wi-Fi アダプター 9 製品の仕様一覧です。Monitor、Injection、AP、WPA3 AP、エンドツーエンド handshake の各列は、Yopitek が ASUS GX10（Ubuntu 24.04 LTS / ARM64 / kernel 6.17）上で自社の機材と自社オフィスの Wi-Fi を使って測定した実測結果であり、データシートの転記ではありません。モニターモード・パケットインジェクション・ハンドシェイク取得は認可されたテスト／自社ネットワーク限定です。

## 仕様の詳細比較

モバイルでは表を横にスクロールしてください。型番をタップすると製品ページへ移動します。

| 型番 | Wi-Fi 世代 | チップセット | 対応バンド | 最大速度 | USB インターフェース | アンテナ | MIMO | モニターモード | パケットインジェクション | エンドツーエンド handshake（GX10 実測） | Linux ドライバー | ドライバー種別 | AP モード | WPA3 AP | 最大消費電力 | Bluetooth | 主な用途 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/ja/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2（5000M 実測） | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17 では未検証 | ⚠️ GX10 / kernel 6.17 では未検証 | ⚠️ GX10 / kernel 6.17 では未検証 | カーネル内蔵 ≥5.18 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G HE80、6G HE20；6G HE80：AP 起動可、クライアント未接続・未検証） | ✅ 2.4 / 5 / 6 GHz（2.4G HE20・5G HE80・6G HE20 で WPA3 + HE 実測） | 2.7 W | BT 5.2 | Wi-Fi 6E＋Linux＋USB-C |
| [AWUS036AXM](/ja/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L（USB 3 未検証、USB 2.0 OTG ケーブルで測定） | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17 では未検証 | ⚠️ GX10 / kernel 6.17 では未検証 | ⚠️ GX10 / kernel 6.17 では未検証 | カーネル内蔵 ≥5.18 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz、6G HE20；6G HE80：AP 起動可、クライアント未接続・未検証） | ✅ 2.4 / 5 / 6 GHz（WPA3 + HE の実証は 6 GHz HE20 のみ） | 2.7 W | BT 5.2 | Wi-Fi 6E＋デュアルアンテナ |
| [AWUS036AX](/ja/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1（USB 3 未検証、USB 2.0 OTG ケーブルで測定） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥6.17 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz、HE） | ✅ 2.4 & 5 GHz（WPA3 + HE 対応） | 3.6 W | — | Wi-Fi 6＋AP ホットスポット |
| [AWUS036AXER](/ja/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2（USB 3 未検証、USB 2.0 OTG ケーブルで測定） | 内蔵アンテナ | 2×2 MIMO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥6.17 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20/HE、5G 80 MHz；5 GHz HE クライアント未検証） | ✅ 2.4 & 5 GHz（5G 80 MHz） | 0.8 A @ 5 V | — | コンパクトな携帯用アダプター |
| [AWUS036ACH](/ja/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0（5000M 実測、USB-C 直結） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥6.14 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | 0.7 A @ 5 V | — | Kali Linux の定番 |
| [AWUS036ACM](/ja/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0（USB 3 未検証、A-to-C 変換経由で測定） | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz で 73% / 90%） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥4.19 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（5G 80 MHz；2.4G は WPA3 のみ、WPA2 クライアント未接続） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | Linux プラグアンドプレイ |
| [AWUS036ACHM](/ja/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥4.19 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | 小型 AC600、Linux プラグアンドプレイ |
| [AWUS036ACS](/ja/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥6.14 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | — | 低価格セキュリティテスト |
| [AWUS036EACS](/ja/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | 内蔵 2dBi | 1×1 SISO | ✅ 対応 | ✅ 対応（2.4 & 5 GHz とも 30/30） | ✅ エンドツーエンド（.22000）（第1ラウンド） | カーネル内蔵 ≥6.2 | カーネル内蔵（プラグアンドプレイ） | ✅ ネイティブ対応（2.4G HT20、5G 80 MHz） | ✅ 2.4 & 5 GHz（5G 80 MHz） | — | BT 4.2 | Windows 家庭用 Wi-Fi＋Bluetooth |

## 用途別クイック購入ガイド

**🔴 Kali Linux / ペネトレーションテスト** — おすすめ: AWUS036ACH

RTL8812AU — Kali 上で実績のあるモニターモードとパケットインジェクション（認可されたテスト／自社ネットワーク限定）。GX10（kernel 6.17）で 2.4 & 5 GHz とも 30/30（100%）のインジェクション、USB-C 直結で 5000M 実測。カーネル内蔵 rtw88_8812au は 6.14 以降で利用可能。ヒント：古いカーネルでは安定版 commit 63cf0b4 に固定した aircrack-ng DKMS ドライバーを使用してください。

**🔵 WiFi 6E（トライバンド）ヘビーユーザー** — おすすめ: AWUS036AXML or AWUS036AXM

MT7921AUN — Linux カーネル内蔵ドライバーは 5.18 以降で利用可能。AXML・AXM ともに 6 GHz HE20 WPA3 AP を実測（6 GHz HE80：AP 起動可、クライアント未接続・未検証）、Bluetooth 5.2 対応。WPA3 + HE：AXML は 2.4 / 5 / 6 GHz 全帯域で実測（USB-C 5000M 実測）、AXM は 6 GHz HE20 のみ実証（USB 3 未検証、USB 2.0 OTG ケーブルで測定）。注意：モニターモードとパケットインジェクションは GX10 / kernel 6.17 では未検証です。

**🌐 Soft-AP / ホットスポットエミュレーション** — おすすめ: AWUS036ACM

MT7612U — カーネル 4.19 以降で内蔵、標準 hostapd の AP モードに対応（GX10 で 5 GHz 80 MHz および 2.4 GHz WPA3 を実測、2.4 GHz WPA2 クライアントは未接続。認可されたテスト／自社ネットワーク限定）。

**🟢 Linux 日常利用（プラグアンドプレイ）** — おすすめ: AWUS036ACM

MT7612U — カーネル 4.19 以降で内蔵。Ubuntu / Debian / Fedora ではドライバーの設定は不要で、最も手間のかからない Linux 環境です。

**🟣 Raspberry Pi / 組み込み** — おすすめ: AWUS036ACM

カーネル 4.19 以降でドライバーが内蔵されており手動ビルド不要なため、Raspberry Pi で手軽に使えます。注意：消費電力が高いモデル（AX は最大 3.6 W、AXER は最大 0.8 A @ 5 V など）は、Pi での電圧低下や接続リセットを防ぐためセルフパワーの USB ハブが必要になる場合があります。

**🟡 低価格 / セキュリティ入門** — おすすめ: AWUS036ACS

RTL8811AU — 手頃な USB 2.0 入門モデル。モニターモードと 2.4 & 5 GHz の 30/30 パケットインジェクション（認可されたテスト／自社ネットワーク限定）、さらに 5 GHz 80 MHz および WPA3 AP に対応。カーネル内蔵 rtw88_8821au は 6.14 以降。

**⚡ コンパクトな携帯用アダプター** — おすすめ: AWUS036AXER

内蔵アンテナを備えたコンパクト筐体で重量はわずか 10.5g。WiFi 6（1800 Mbps）、USB-A。出張に適しており、Windows 利用向けです。

**🏠 Windows 家庭向け＋Bluetooth** — おすすめ: AWUS036EACS

RTL8821CU — WiFi 5 と Bluetooth 4.2 のデュアルモード一体型。ナノサイズ。PCIe スロットがなく、手軽に無線と Bluetooth を追加したいデスクトップ PC に適しています。

**🍎 macOS 互換性** — おすすめ: AWUS036ACH or AWUS036AXML

ACH はサードパーティ製ドライバーにより macOS で良好に動作します。AXML の MT7921AUN にはコミュニティ版の macOS 対応があります。必ず macOS バージョンとの互換性をご確認ください。Intel Mac は M シリーズよりも過去のドライバー資産が充実しています。

## プラットフォーム／OS 別クイック購入ガイド

| プラットフォーム／OS | 第一候補 | 第二候補 | 備考 |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = モニターモードおよび 2.4 & 5 GHz で 30/30 インジェクション（認可されたテスト／自社ネットワーク限定）、ACM = カーネル 4.19 以降で内蔵ドライバー対応。仮想マシンで使う場合：接続断を防ぐため、VM の USB コントローラーを USB 3.0（xHCI）に設定してください。 |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U はカーネル 4.19 以降、MT7921AUN は 5.18 以降で内蔵 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | カーネル内蔵ドライバーのため手動ビルドは不要です。高出力カードにはリセット防止のためセルフパワーの USB ハブを推奨します。 |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | WiFi 6 の性能。EACS は Bluetooth 一体型 |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | サードパーティ製ドライバーがありますが、macOS バージョンをご確認ください。Intel Mac には従来のドライバーがあり、Apple Silicon（M1/M2/M3）は限定的な実験的対応にとどまります。 |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU と RTL8811AU は NetHunter に対応。OTG アダプターとカスタムカーネルのビルドが必要です。 |

---

測定環境：ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia（第2ラウンド：2026-11-23–2026-12-02、エンドツーエンド .22000 handshake は第1ラウンド実測）。モニターモードおよびパケットインジェクションは認可されたテスト／自社ネットワーク限定です。各アダプターの詳細レポートは[ブログ](/ja/blog/)をご覧ください。
