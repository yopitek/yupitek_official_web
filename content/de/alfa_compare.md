---
title: "ALFA Network USB-WLAN-Adapter im Vergleich"
description: "Vollständiger Spezifikationsvergleich von 9 ALFA Network USB-WLAN-Adaptern: Chipsatz, Linux-Treiber, Monitor-/Injection-/AP-/WPA3-AP-Fähigkeit, mit Runde-2-Messergebnissen am ASUS GX10 (Ubuntu 24.04 ARM64, Kernel 6.17)."
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

Die folgende Tabelle vergleicht alle 9 ALFA Network USB-WLAN-Adapter. Die Spalten Monitor, Injection, AP, WPA3-AP und durchgängiger Handshake sind Messergebnisse aus Yopitek-Tests an einem ASUS GX10 (Ubuntu 24.04 LTS / ARM64 / Kernel 6.17) mit eigener Ausrüstung und dem WLAN unseres eigenen Büros — keine aus Datenblättern übernommenen Werte. Monitor Mode, Packet Injection und Handshake-Erfassung sind nur für autorisierte Tests / eigene Netzwerke bestimmt.

## Vollständiger Spezifikationsvergleich

Auf Mobilgeräten die Tabelle seitlich scrollen; auf einen Modellnamen tippen, um die Produktseite zu öffnen.

| Modell | WiFi-Generation | Chipsatz | Frequenzbänder | Max. Geschwindigkeit | USB | Antennen | MIMO | Monitor Mode | Packet Injection | Handshake (GX10-Test) | Linux-Treiber | Treibertyp | AP-Modus | WPA3-AP | Max. Leistung | Bluetooth | Am besten für |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/de/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2 (5000M gemessen) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | Im Kernel ≥5.18 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G HE80, 6G HE20; 6G HE80: AP startet, Client nicht verbunden — nicht verifiziert) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE auf 2.4G HE20, 5G HE80, 6G HE20 gemessen) | 2.7 W | BT 5.2 | WiFi 6E + Linux + USB-C |
| [AWUS036AXM](/de/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L (USB 3 nicht verifiziert; über USB 2.0 OTG-Kabel getestet) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | ⚠️ Auf GX10 / Kernel 6.17 nicht verifiziert | Im Kernel ≥5.18 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz, 6G HE20; 6G HE80: AP startet, Client nicht verbunden — nicht verifiziert) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE nur auf 6 GHz HE20 nachgewiesen) | 2.7 W | BT 5.2 | WiFi 6E + Dualantenne |
| [AWUS036AX](/de/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1 (USB 3 nicht verifiziert; über USB 2.0 OTG-Kabel getestet) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥6.17 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz, HE) | ✅ 2.4 & 5 GHz (inkl. WPA3 + HE) | 3.6 W | — | WiFi 6 + AP-Hotspot |
| [AWUS036AXER](/de/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 (USB 3 nicht verifiziert; über USB 2.0 OTG-Kabel getestet) | Interne Antenne | 2×2 MIMO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥6.17 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20/HE, 5G 80 MHz; 5 GHz HE-Client nicht verifiziert) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.8 A @ 5 V | — | Kompakter Reiseadapter |
| [AWUS036ACH](/de/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0 (5000M gemessen, USB-C direkt) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥6.14 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.7 A @ 5 V | — | Goldstandard unter Kali Linux |
| [AWUS036ACM](/de/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0 (USB 3 nicht verifiziert; über A-auf-C-Adapter getestet) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Ja | ✅ Ja (73% / 90% auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥4.19 | Im Kernel (Plug & Play) | ✅ Nativ (5G 80 MHz; 2.4G nur WPA3, WPA2-Client verband sich nicht) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Linux Plug & Play |
| [AWUS036ACHM](/de/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥4.19 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Kompaktes AC600, Linux Plug & Play |
| [AWUS036ACS](/de/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥6.14 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Sicherheitstests mit kleinem Budget |
| [AWUS036EACS](/de/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | Integriert 2dBi | 1×1 SISO | ✅ Ja | ✅ Ja (30/30 auf 2.4 & 5 GHz) | ✅ Durchgängig (.22000) (Runde 1) | Im Kernel ≥6.2 | Im Kernel (Plug & Play) | ✅ Nativ (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | BT 4.2 | WLAN für Windows-Heimnutzer + BT |

## Kurzer Kaufratgeber — nach Anwendungsfall

**🔴 Kali Linux / Pentesting** — Am besten: AWUS036ACH

RTL8812AU — ausgereifter Monitor Mode & Packet Injection unter Kali (nur für autorisierte Tests / eigene Netzwerke); 30/30 (100%) Injection auf 2.4 & 5 GHz am GX10 (Kernel 6.17), USB-C direkt 5000M gemessen. Treiber rtw88_8812au im Kernel seit 6.14. Tipp: Bei älteren Kernels den aircrack-ng-DKMS-Treiber auf dem stabilen Commit 63cf0b4 verwenden.

**🔵 WiFi 6E (Tri-Band) für Power-User** — Am besten: AWUS036AXML or AWUS036AXM

MT7921AUN — Linux-Treiber im Kernel seit 5.18, 6 GHz HE20 WPA3-AP auf AXML und AXM verifiziert (6 GHz HE80: AP startet, Client nicht verbunden — nicht verifiziert), Bluetooth 5.2. WPA3 + HE: AXML auf 2.4 / 5 / 6 GHz gemessen (USB-C 5000M gemessen); AXM nur auf 6 GHz HE20 nachgewiesen (USB 3 nicht verifiziert; über USB 2.0 OTG-Kabel getestet). Hinweis: Monitor Mode und Packet Injection sind auf GX10 / Kernel 6.17 nicht verifiziert.

**🌐 Soft-AP / Hotspot-Emulation** — Am besten: AWUS036ACM

MT7612U — Treiber im Kernel seit 4.19 mit nativem hostapd-AP-Modus (5 GHz 80 MHz und 2.4 GHz WPA3 am GX10 gemessen; 2.4 GHz WPA2-Client verband sich nicht; nur für autorisierte Tests / eigene Netzwerke).

**🟢 Linux im Alltag (Plug & Play)** — Am besten: AWUS036ACM

MT7612U — im Kernel seit Kernel 4.19, keine Treiberinstallation unter Ubuntu / Debian / Fedora. Die unkomplizierteste Linux-Erfahrung.

**🟣 Raspberry Pi / Embedded** — Am besten: AWUS036ACM

Treiber im Kernel (seit 4.19) ohne manuelles Kompilieren machen ihn praktisch für den Raspberry Pi. Hinweis: Modelle mit höherer Leistungsaufnahme (z. B. AX bis 3.6 W, AXER bis 0.8 A @ 5 V) benötigen ggf. einen aktiven USB-Hub, um Spannungseinbrüche und Verbindungsabbrüche am Pi zu vermeiden.

**🟡 Einstieg / Sicherheitstests mit kleinem Budget** — Am besten: AWUS036ACS

RTL8811AU — günstiger USB 2.0-Einstieg mit Monitor Mode und 30/30 Packet Injection auf 2.4 & 5 GHz (nur für autorisierte Tests / eigene Netzwerke) sowie 5 GHz 80 MHz & WPA3-AP. Treiber rtw88_8821au im Kernel seit 6.14.

**⚡ Kompakter Reiseadapter** — Am besten: AWUS036AXER

Kompaktes Gehäuse mit interner Antenne und nur 10.5g Gewicht. WiFi 6 (1800 Mbps), USB-A. Gut für Geschäftsreisen, ausgerichtet auf Windows.

**🏠 Windows-Heimnutzer + Bluetooth** — Am besten: AWUS036EACS

RTL8821CU — Dual-Mode-Kombination aus WiFi 5 + Bluetooth 4.2. Nano-Bauform. Am besten für Desktop-PCs, die schnell WLAN + BT ohne PCIe-Steckplatz benötigen.

**🍎 macOS-Kompatibilität** — Am besten: AWUS036ACH or AWUS036AXML

ACH hat über einen Drittanbieter-Treiber gute macOS-Unterstützung. Der MT7921AUN des AXML hat Community-Unterstützung unter macOS. Die Kompatibilität mit der macOS-Version stets prüfen. Intel-Macs haben die bessere Treiberhistorie als M-Serie.

## Kurzer Kaufratgeber — nach Plattform / Betriebssystem

| Plattform / Betriebssystem | Erste Wahl | Alternative | Hinweise |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = Monitor Mode & 30/30 Injection auf 2.4 & 5 GHz (nur für autorisierte Tests / eigene Netzwerke); ACM = Treiber im Kernel seit 4.19. Für VMs: VM auf einen USB 3.0-Controller (xHCI) konfigurieren, um Verbindungsabbrüche zu vermeiden. |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U im Kernel seit 4.19; MT7921AUN seit 5.18 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | Treiber im Kernel; kein manuelles Kompilieren nötig. Für Karten mit hoher Leistung wird ein aktiver USB-Hub empfohlen, um Abbrüche zu vermeiden. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | WiFi-6-Leistung; EACS ergänzt eine Bluetooth-Kombination |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | Treiber von Drittanbietern verfügbar; macOS-Version prüfen. Intel-Macs haben ältere Treiber; Apple Silicon (M1/M2/M3) hat nur eingeschränkte experimentelle Unterstützung. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU & RTL8811AU werden von NetHunter unterstützt; OTG-Adapter und eigene Kernel-Kompilierung erforderlich. |

---

Testplattform: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / Kernel 6.17.0-1014-nvidia (Runde 2: 2026-11-23–2026-12-02; durchgängige .22000-Handshake-Ergebnisse stammen aus Runde 1). Monitor Mode und Packet Injection nur für autorisierte Tests / eigene Netzwerke. Berichte zu den einzelnen Adaptern finden Sie im [Blog](/de/blog/).
