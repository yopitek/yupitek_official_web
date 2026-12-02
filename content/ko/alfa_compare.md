---
title: "ALFA Network USB Wi-Fi 어댑터 비교"
description: "ALFA Network USB Wi-Fi 어댑터 9종의 상세 사양 비교: 칩셋, Linux 드라이버, Monitor／Injection／AP／WPA3 AP 지원 여부와 ASUS GX10(Ubuntu 24.04 ARM64, kernel 6.17) 2차 실측 결과."
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

아래 표는 ALFA Network USB Wi-Fi 어댑터 9종의 전체 사양을 정리한 것입니다. Monitor, Injection, AP, WPA3 AP 및 엔드투엔드 handshake 열은 Yopitek이 ASUS GX10(Ubuntu 24.04 LTS / ARM64 / kernel 6.17)에서 자사 장비와 자사 사무실 Wi-Fi로 측정한 실측 결과이며, 데이터시트 수치를 옮긴 것이 아닙니다. 모니터 모드, 패킷 인젝션 및 핸드셰이크 캡처는 인가된 테스트 / 자체 네트워크 전용입니다.

## 전체 사양 비교

모바일에서는 표를 좌우로 스크롤하세요. 모델명을 누르면 제품 페이지로 이동합니다.

| 모델 | Wi-Fi 세대 | 칩셋 | 주파수 대역 | 최대 속도 | USB 인터페이스 | 안테나 | MIMO | 모니터 모드 | 패킷 인젝션 | 엔드투엔드 handshake (GX10 실측) | Linux 드라이버 | 드라이버 유형 | AP 모드 | WPA3 AP | 최대 소비 전력 | 블루투스 | 권장 용도 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/ko/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2 (5000M 실측) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17에서 미검증 | ⚠️ GX10 / kernel 6.17에서 미검증 | ⚠️ GX10 / kernel 6.17에서 미검증 | 커널 내장 ≥5.18 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G HE80, 6G HE20; 6G HE80: AP 시작 가능, 클라이언트 미연결 — 미검증) | ✅ 2.4 / 5 / 6 GHz (2.4G HE20, 5G HE80, 6G HE20 모두 WPA3 + HE 실측) | 2.7 W | BT 5.2 | Wi-Fi 6E + Linux + USB-C |
| [AWUS036AXM](/ko/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L (USB 3 미검증; USB 2.0 OTG 케이블로 테스트) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ GX10 / kernel 6.17에서 미검증 | ⚠️ GX10 / kernel 6.17에서 미검증 | ⚠️ GX10 / kernel 6.17에서 미검증 | 커널 내장 ≥5.18 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz, 6G HE20; 6G HE80: AP 시작 가능, 클라이언트 미연결 — 미검증) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE는 6 GHz HE20에서만 검증) | 2.7 W | BT 5.2 | Wi-Fi 6E + 듀얼 안테나 |
| [AWUS036AX](/ko/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1 (USB 3 미검증; USB 2.0 OTG 케이블로 테스트) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥6.17 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz, HE) | ✅ 2.4 & 5 GHz (WPA3 + HE 포함) | 3.6 W | — | Wi-Fi 6 + AP 핫스팟 |
| [AWUS036AXER](/ko/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 (USB 3 미검증; USB 2.0 OTG 케이블로 테스트) | 내장 안테나 | 2×2 MIMO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥6.17 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20/HE, 5G 80 MHz; 5 GHz HE 클라이언트 미검증) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.8 A @ 5 V | — | 소형 휴대용 어댑터 |
| [AWUS036ACH](/ko/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0 (5000M 실측, USB-C 직결) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥6.14 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.7 A @ 5 V | — | Kali Linux 표준 선택 |
| [AWUS036ACM](/ko/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0 (USB 3 미검증; A-to-C 어댑터로 테스트) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 73% / 90%) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥4.19 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (5G 80 MHz; 2.4G는 WPA3만 지원, WPA2 클라이언트 미연결) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Linux 플러그 앤 플레이 |
| [AWUS036ACHM](/ko/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥4.19 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | 소형 AC600, Linux 플러그 앤 플레이 |
| [AWUS036ACS](/ko/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥6.14 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | 가성비 보안 테스트 |
| [AWUS036EACS](/ko/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | 내장 2dBi | 1×1 SISO | ✅ 지원 | ✅ 지원 (2.4 & 5 GHz 모두 30/30) | ✅ 엔드투엔드 (.22000) (1차 테스트) | 커널 내장 ≥6.2 | 커널 내장 (플러그 앤 플레이) | ✅ 기본 지원 (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | BT 4.2 | Windows 가정용 Wi-Fi + 블루투스 |

## 용도별 빠른 선택 가이드

**🔴 Kali Linux / 침투 테스트** — 추천: AWUS036ACH

RTL8812AU — Kali에서 성숙한 모니터 모드와 패킷 인젝션 지원(인가된 테스트 / 자체 네트워크 전용). GX10(kernel 6.17)에서 2.4 & 5 GHz 모두 30/30(100%) 인젝션, USB-C 직결 5000M 실측. 커널 내장 rtw88_8812au는 6.14부터 제공. 팁: 오래된 커널에서는 안정 commit 63cf0b4에 고정한 aircrack-ng DKMS 드라이버를 사용하세요.

**🔵 WiFi 6E (트라이밴드) 고급 사용자** — 추천: AWUS036AXML or AWUS036AXM

MT7921AUN — Linux 커널 내장 드라이버는 5.18부터 제공. AXML 및 AXM 모두 6 GHz HE20 WPA3 AP 실측(6 GHz HE80: AP 시작 가능, 클라이언트 미연결 — 미검증), Bluetooth 5.2 지원. WPA3 + HE: AXML은 2.4 / 5 / 6 GHz 모두 실측(USB-C 5000M 실측); AXM은 6 GHz HE20에서만 검증(USB 3 미검증; USB 2.0 OTG 케이블로 테스트). 참고: 모니터 모드 및 패킷 인젝션은 GX10 / kernel 6.17에서 미검증입니다.

**🌐 Soft-AP / 핫스팟 에뮬레이션** — 추천: AWUS036ACM

MT7612U — 커널 4.19부터 내장, 기본 hostapd AP 모드 지원(GX10에서 5 GHz 80 MHz 및 2.4 GHz WPA3 실측, 2.4 GHz WPA2 클라이언트 미연결; 인가된 테스트 / 자체 네트워크 전용).

**🟢 Linux 일상 사용 (플러그 앤 플레이)** — 추천: AWUS036ACM

MT7612U — 커널 4.19부터 내장되어 Ubuntu / Debian / Fedora에서 별도 드라이버 설정이 필요 없습니다. 가장 손쉬운 Linux 환경입니다.

**🟣 Raspberry Pi / 임베디드** — 추천: AWUS036ACM

커널 4.19부터 드라이버가 내장되어 수동 컴파일 없이 Raspberry Pi에서 간편하게 사용할 수 있습니다. 참고: 소비 전력이 높은 모델(예: AX 최대 3.6 W, AXER 최대 0.8 A @ 5 V)은 Pi에서 전압 강하와 연결 재설정을 막기 위해 외부 전원 USB 허브가 필요할 수 있습니다.

**🟡 가성비 / 입문용 보안 테스트** — 추천: AWUS036ACS

RTL8811AU — 합리적인 USB 2.0 입문용 모델로 모니터 모드 및 2.4 & 5 GHz 30/30 패킷 인젝션(인가된 테스트 / 자체 네트워크 전용), 5 GHz 80 MHz 및 WPA3 AP를 지원합니다. 커널 내장 rtw88_8821au는 6.14부터 제공.

**⚡ 소형 휴대용 어댑터** — 추천: AWUS036AXER

내장 안테나를 갖춘 소형 본체로 무게는 10.5g에 불과합니다. WiFi 6(1800 Mbps), USB-A. 출장용으로 적합하며 Windows 중심 환경에 맞습니다.

**🏠 Windows 가정 사용자 + 블루투스** — 추천: AWUS036EACS

RTL8821CU — WiFi 5와 블루투스 4.2를 결합한 듀얼 모드 어댑터입니다. 나노 폼팩터. PCIe 슬롯 없이 무선과 블루투스를 간편하게 추가하려는 데스크톱에 적합합니다.

**🍎 macOS 호환성** — 추천: AWUS036ACH or AWUS036AXML

ACH는 서드파티 드라이버로 macOS에서 잘 동작합니다. AXML의 MT7921AUN은 커뮤니티 macOS 지원이 있습니다. 항상 macOS 버전 호환성을 확인하세요. Intel Mac은 M 시리즈보다 기존 드라이버 지원이 더 충실합니다.

## 플랫폼 / OS별 빠른 선택 가이드

| 플랫폼 / OS | 1순위 | 2순위 | 비고 |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = 모니터 모드 및 2.4 & 5 GHz 30/30 인젝션(인가된 테스트 / 자체 네트워크 전용), ACM = 커널 4.19부터 내장 드라이버 지원. 가상 머신 사용 시: 연결 끊김을 방지하려면 VM을 USB 3.0(xHCI) 컨트롤러로 설정하세요. |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U는 4.19부터, MT7921AUN은 5.18부터 커널 내장 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | 커널 내장 드라이버라 수동 컴파일이 필요 없습니다. 고출력 카드는 리셋 방지를 위해 외부 전원 USB 허브를 권장합니다. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | WiFi 6 성능, EACS는 블루투스 콤보 추가 |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | 서드파티 드라이버가 있으니 macOS 버전을 확인하세요. Intel Mac에는 기존 드라이버가 있으며, Apple Silicon(M1/M2/M3)은 제한적인 실험적 지원만 가능합니다. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU와 RTL8811AU는 NetHunter를 지원하며, OTG 어댑터와 커널 직접 컴파일이 필요합니다. |

---

측정 환경: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia (2차 테스트: 2026-11-23–2026-12-02; 엔드투엔드 .22000 handshake는 1차 테스트 결과). 모니터 모드와 패킷 인젝션은 인가된 테스트 / 자체 네트워크 전용입니다. 어댑터별 상세 보고서는 [블로그](/ko/blog/)에서 확인하세요.
