---
title: "ALFA AWUS036ACM (MT7612U): IBSS Ad Hoc und 802.11s Mesh auf dem Raspberry Pi einrichten — Schritte und Testergebnisse"
description: "So richten Sie IBSS Ad Hoc und 802.11s Mesh mit dem ALFA AWUS036ACM (MT7612U, In-Kernel-Treiber mt76x2u) auf dem Raspberry Pi ein. Testergebnisse auf unserer Plattform ASUS GX10 / Kernel 6.17: AWUS036ACM und AWUS036ACHM starteten jeweils ein 802.11s-Mesh mit einem Knoten (Verbindungen zwischen zwei Knoten nicht getestet); im IBSS-Modus wechselte der ACM den Modus, trat aber keinem Netzwerk bei, der ACHM ist nicht verifiziert."
date: 2026-03-27
author: "benny-lai"
lastmod: 2026-07-02
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["ALFA", "AWUS036ACM", "MT7612U", "Raspberry Pi", "IBSS", "Ad Hoc", "802.11s", "Mesh-Netzwerk", "Linux", "Drahtlos"]
featureimage: "/images/blog/awus036acm-ibss-mesh-raspberry-pi.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
faq:
  - question: "Welche ALFA-Adapter können IBSS oder 802.11s Mesh betreiben?"
    answer: "Von den 9 ALFA-Adaptern, die wir auf ASUS GX10 / Kernel 6.17 getestet haben, starteten der AWUS036ACM und der AWUS036ACHM ein 802.11s-Mesh mit einem Knoten; Verbindungen zwischen zwei Knoten wurden bei keinem der beiden getestet. Im IBSS-Modus wechselte der ACM den Modus, trat aber keinem Netzwerk bei; der ACHM ist nicht verifiziert. Die übrigen 7 Adapter bestanden auf dieser Plattform weder den IBSS- noch den Mesh-Test."
  - question: "Was ist der Unterschied zwischen IBSS Ad Hoc und 802.11s Mesh?"
    answer: "IBSS ist ein Peer-to-Peer-Netzwerk ohne zentralen AP, bei dem alle Knoten im direkten Kommunikationsbereich liegen müssen; 802.11s verfügt über HWMP-automatisches Multi-Hop-Routing und Selbstheilungsfähigkeiten, die über den Single-Hop-Bereich hinausgehen."
  - question: "Muss der AWUS036ACM auf einem Raspberry Pi getrieben werden?"
    answer: "Nein. Der mt76x2u-Treiber ist seit Linux Kernel 4.19 im Mainline enthalten, und Versionen von Raspberry Pi OS ab 2020 sind Plug-and-Play, ohne dass Installationsschritte erforderlich sind."
  - question: "Unterstützt der IBSS-Modus WPA2-Verschlüsselung?"
    answer: "Der IBSS-Modus im Linux-Kernel unterstützt kein Standard-WPA2-Personal. Für eine sichere Verbindung können Anwendungsschicht-Verschlüsselungen wie WireGuard oder OpenVPN verwendet werden, während 802.11s SAE unterstützt."
  - question: "Wie stellt man sicher, dass das Mesh-Netzwerk nach einem Neustart weiterhin funktioniert?"
    answer: "Über iw erstellte virtuelle Schnittstellen werden nach einem Neustart nicht beibehalten. Es muss ein systemd-Dienst (z. B. mesh-point.service) erstellt werden, der die Schnittstelle beim Systemstart automatisch neu erstellt und dem Mesh-Netzwerk hinzufügt."
---
1. [Alfa Network AWUS036ACM Offizielle Dokumentation](https://docs.alfa.com.tw/Product/AWUS036ACM/) 2. [Linux Wireless Wiki — Schnittstellentypen (VIF)](https://wireless.wiki.kernel.org/en/users/documentation/iw/vif) 3. [MediaTek mt76 Linux Treiber](https://wireless.wiki.kernel.org/en/users/drivers/mediatek) 4. [IEEE 802.11s Mesh NetzwerkStandard](https://standards.ieee.org/ieee/802.11s/4469/) 5. [morrownr USB-WiFi Liste der In-Kernel-Treiber](https://github.com/morrownr/USB-WiFi)

{{< tldr >}}
Der AWUS036ACM verwendet den MT7612U-Chipsatz. Sein In-Kernel-Treiber mt76x2u baut auf Linux mac80211 auf und stellt die Schnittstellentypen IBSS Ad Hoc und 802.11s Mesh Point bereit. In unseren Tests auf ASUS GX10 / Kernel 6.17 startete ein Mesh mit einem Knoten; im IBSS-Modus kam kein Netzwerkbeitritt zustande. Dieser Artikel erläutert detailliert die Funktionsweise beider Modi, die schrittweise Konfiguration und die praktischen Anwendungsszenarien.
{{< /tldr >}}

Der ALFA AWUS036ACM mit MediaTek MT7612U-Chipsatz nutzt einen In-Kernel-Treiber, der auf dem Raspberry Pi die Modi IBSS Ad Hoc und 802.11s Mesh Point bereitstellt, ohne Treiberinstallation. Unsere Testergebnisse für diesen und die übrigen ALFA-Adapter finden Sie [weiter unten](#7-which-alfa-adapters-support-ibss-and-mesh).

Wenn Sie je versucht haben, ein WiFi-Netzwerk zwischen Raspberry-Pi-Knoten **ohne Router** aufzubauen — oder ein selbstheilendes drahtloses Mesh zu erstellen, das Traffic automatisch durch Zwischenknoten routet — entdecken Sie schnell, dass die meisten USB-WiFi-Adapter dies nicht können. Der Kernel-Treiber exponiert die notwendigen Modi einfach nicht.

Der **ALFA AWUS036ACM**, angetrieben vom **MediaTek MT7612U-Chipsatz**, nutzt den in-Kernel `mt76`-Treiber, der auf der Linux mac80211-Schnittstelle aufbaut und auf dem Raspberry Pi sowohl den **IBSS (Ad Hoc)**- als auch den **802.11s Mesh Point**-Schnittstellentyp bereitstellt, ohne Treiberkompilierung.

Dieser Leitfaden erklärt genau, wie beide Modi funktionieren, bietet schrittweise Einrichtungsanleitungen und zeigt Ihnen, wann Sie den einen oder anderen Modus wählen sollen.

---

## Welche ALFA-Adapter IBSS und Mesh unterstützen {#7-which-alfa-adapters-support-ibss-and-mesh}

### Testergebnisse der zweiten Runde

Getestet auf ASUS GX10 (Ubuntu 24.04 ARM64, Kernel 6.17), nicht auf dem Raspberry Pi.

| Modell | Chipsatz | Treiber | IBSS | 802.11s Mesh |
|---|---|---|---|---|
| **AWUS036ACM** | MT7612U | mt76x2u (In-Kernel ≥ 4.19) | Moduswechsel OK; keinem Netzwerk beigetreten | ✅ Start mit einem Knoten; zwei Knoten nicht getestet |
| **AWUS036ACHM** | MT7610U | mt76x0u (In-Kernel ≥ 4.19) | Nicht verifiziert | ✅ Start mit einem Knoten (2,4 GHz, Kanal 1); zwei Knoten nicht getestet |
| AWUS036ACH | RTL8812AU | rtw88_8812au (In-Kernel ≥ 6.14) | ❌ Vom Treiber deklariert, Moduswechsel liefert -95 | ❌ Von iw nicht deklariert |
| AWUS036ACS | RTL8811AU | rtw88_8821au (In-Kernel ≥ 6.14) | ❌ Vom Treiber deklariert, Moduswechsel liefert -95 | ❌ Nicht deklariert |
| AWUS036EACS | RTL8821CU | rtw88_8821cu (In-Kernel ≥ 6.2) | ❌ Moduswechsel liefert -95 | ❌ Von iw nicht deklariert |
| AWUS036AX | RTL8832BU | rtw89_8852bu (In-Kernel ≥ 6.17) | ❌ Von iw nicht deklariert | ❌ Von iw nicht deklariert |
| AWUS036AXER | RTL8832BU | rtw89_8852bu (In-Kernel ≥ 6.17) | ❌ Von iw nicht deklariert | ❌ Von iw nicht deklariert |
| AWUS036AXM | MT7921AUN | mt7921u (In-Kernel ≥ 5.18) | ❌ Von iw nicht deklariert | ❌ Von iw nicht deklariert |
| AWUS036AXML | MT7921AUN | mt7921u (In-Kernel ≥ 5.18) | ❌ Von iw nicht deklariert | ❌ Von iw nicht deklariert |

### Was das für Sie bedeutet

Von den 9 getesteten ALFA-Adaptern starteten der AWUS036ACM und der AWUS036ACHM ein 802.11s-Mesh. Mesh-Verbindungen zwischen zwei Knoten wurden bei keinem der beiden getestet. Im IBSS-Modus wechselte der ACM den Modus, trat aber keinem Netzwerk bei; der ACHM ist nicht verifiziert. Wenn Ihr Projekt auf IBSS angewiesen ist, testen Sie es zuerst mit Ihrer eigenen Hardware.

---

{{< faq >}}

## Referenzen
