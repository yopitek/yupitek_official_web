---
title: "Comparatif des adaptateurs WiFi USB ALFA Network"
description: "Comparatif complet des spécifications de 9 adaptateurs WiFi USB ALFA Network : chipset, pilote Linux, capacités monitor / injection / AP / WPA3 AP, avec résultats mesurés (série 2) sur ASUS GX10 (Ubuntu 24.04 ARM64, noyau 6.17)."
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

Le tableau ci-dessous compare les 9 adaptateurs WiFi USB ALFA Network. Les colonnes Monitor, Injection, AP, AP WPA3 et handshake de bout en bout sont des résultats mesurés lors des tests Yopitek sur un ASUS GX10 (Ubuntu 24.04 LTS / ARM64 / noyau 6.17), avec notre propre matériel et le WiFi de nos propres bureaux — et non des valeurs recopiées des fiches techniques. Le mode monitor, l'injection de paquets et la capture de handshakes sont réservés aux tests autorisés / réseaux propres.

## Comparatif complet des spécifications

Sur mobile, faites défiler le tableau horizontalement ; touchez le nom d'un modèle pour accéder à sa page produit.

| Modèle | Génération WiFi | Chipset | Bandes | Débit max. | USB | Antennes | MIMO | Monitor Mode | Packet Injection | Handshake (test GX10) | Pilote Linux | Type de pilote | Mode AP | AP WPA3 | Puissance max. | Bluetooth | Idéal pour |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/fr/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2 (5000M mesuré) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Non vérifié sur GX10 / noyau 6.17 | ⚠️ Non vérifié sur GX10 / noyau 6.17 | ⚠️ Non vérifié sur GX10 / noyau 6.17 | Dans le noyau ≥5.18 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G HE80, 6G HE20 ; 6G HE80 : AP démarre, client non connecté — non vérifié) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE mesuré sur 2.4G HE20, 5G HE80, 6G HE20) | 2.7 W | BT 5.2 | WiFi 6E + Linux + USB-C |
| [AWUS036AXM](/fr/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L (USB 3 non vérifié ; testé via câble OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Non vérifié sur GX10 / noyau 6.17 | ⚠️ Non vérifié sur GX10 / noyau 6.17 | ⚠️ Non vérifié sur GX10 / noyau 6.17 | Dans le noyau ≥5.18 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz, 6G HE20 ; 6G HE80 : AP démarre, client non connecté — non vérifié) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE prouvé uniquement sur 6 GHz HE20) | 2.7 W | BT 5.2 | WiFi 6E + double antenne |
| [AWUS036AX](/fr/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1 (USB 3 non vérifié ; testé via câble OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥6.17 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz, HE) | ✅ 2.4 & 5 GHz (incl. WPA3 + HE) | 3.6 W | — | WiFi 6 + hotspot AP |
| [AWUS036AXER](/fr/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 (USB 3 non vérifié ; testé via câble OTG USB 2.0) | Antenne interne | 2×2 MIMO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥6.17 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20/HE, 5G 80 MHz ; client 5 GHz HE non vérifié) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.8 A @ 5 V | — | Adaptateur de voyage compact |
| [AWUS036ACH](/fr/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0 (5000M mesuré, USB-C direct) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥6.14 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.7 A @ 5 V | — | Référence sous Kali Linux |
| [AWUS036ACM](/fr/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0 (USB 3 non vérifié ; testé via adaptateur A-vers-C) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Oui | ✅ Oui (73% / 90% sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥4.19 | Dans le noyau (Plug & Play) | ✅ Natif (5G 80 MHz ; 2.4G WPA3 uniquement, client WPA2 non connecté) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Linux plug & play |
| [AWUS036ACHM](/fr/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥4.19 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | AC600 compact, Linux plug & play |
| [AWUS036ACS](/fr/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥6.14 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Tests de sécurité à petit budget |
| [AWUS036EACS](/fr/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | Intégrée 2 dBi | 1×1 SISO | ✅ Oui | ✅ Oui (30/30 sur 2.4 & 5 GHz) | ✅ De bout en bout (.22000) (série 1) | Dans le noyau ≥6.2 | Dans le noyau (Plug & Play) | ✅ Natif (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | BT 4.2 | WiFi domestique Windows + BT |

## Guide d'achat rapide — par cas d'usage

**🔴 Kali Linux / Pentest** — Le meilleur: AWUS036ACH

RTL8812AU — monitor mode et packet injection éprouvés sous Kali (uniquement pour tests autorisés / réseaux propres) ; injection 30/30 (100%) sur 2.4 & 5 GHz sur GX10 (noyau 6.17), 5000M mesuré en USB-C direct. Pilote rtw88_8812au dans le noyau depuis 6.14. Astuce : sur les noyaux plus anciens, utilisez le pilote DKMS d'aircrack-ng figé sur le commit stable 63cf0b4.

**🔵 WiFi 6E (Tri-Band) pour utilisateurs avancés** — Le meilleur: AWUS036AXML or AWUS036AXM

MT7921AUN — pilote Linux dans le noyau depuis 5.18, AP 6 GHz HE20 WPA3 vérifié sur AXML et AXM (6 GHz HE80 : AP démarre, client non connecté — non vérifié), Bluetooth 5.2. WPA3 + HE : AXML mesuré sur 2.4 / 5 / 6 GHz (USB-C 5000M mesuré) ; AXM prouvé uniquement sur 6 GHz HE20 (USB 3 non vérifié ; testé via câble OTG USB 2.0). Remarque : monitor mode et packet injection non vérifiés sur GX10 / noyau 6.17.

**🌐 Émulation Soft-AP / Hotspot** — Le meilleur: AWUS036ACM

MT7612U — pilote dans le noyau depuis 4.19 avec mode AP natif hostapd (5 GHz 80 MHz et 2.4 GHz WPA3 mesurés sur GX10 ; client 2.4 GHz WPA2 non connecté ; uniquement pour tests autorisés / réseaux propres).

**🟢 Linux au quotidien (Plug & Play)** — Le meilleur: AWUS036ACM

MT7612U — dans le noyau depuis la version 4.19, aucune installation de pilote sous Ubuntu / Debian / Fedora. L'expérience Linux la plus simple.

**🟣 Raspberry Pi / Embarqué** — Le meilleur: AWUS036ACM

Pilote dans le noyau (depuis 4.19) sans compilation manuelle : pratique pour le Raspberry Pi. Remarque : les modèles à consommation plus élevée (p. ex. AX jusqu'à 3.6 W, AXER jusqu'à 0.8 A @ 5 V) peuvent nécessiter un hub USB alimenté pour éviter les chutes de tension et les coupures de connexion sur le Pi.

**🟡 Sécurité à petit budget / Débutant** — Le meilleur: AWUS036ACS

RTL8811AU — entrée de gamme USB 2.0 abordable avec monitor mode et packet injection 30/30 sur 2.4 & 5 GHz (uniquement pour tests autorisés / réseaux propres), plus AP 5 GHz 80 MHz & WPA3. Pilote rtw88_8821au dans le noyau depuis 6.14.

**⚡ Adaptateur de voyage compact** — Le meilleur: AWUS036AXER

Boîtier compact avec antenne interne de seulement 10.5g. WiFi 6 (1800 Mbps), USB-A. Idéal pour les déplacements professionnels, orienté Windows.

**🏠 Utilisateur Windows à domicile + Bluetooth** — Le meilleur: AWUS036EACS

RTL8821CU — combo bi-mode WiFi 5 + Bluetooth 4.2. Format nano. Idéal pour les PC de bureau nécessitant rapidement WiFi + BT sans emplacement PCIe.

**🍎 Compatibilité macOS** — Le meilleur: AWUS036ACH or AWUS036AXML

L'ACH bénéficie d'une bonne prise en charge de macOS via un pilote tiers. Le MT7921AUN de l'AXML bénéficie d'un support communautaire sous macOS. Vérifiez toujours la compatibilité avec votre version de macOS. Les Mac Intel disposent d'un meilleur héritage de pilotes que la série M.

## Guide d'achat rapide — par plateforme / système d'exploitation

| Plateforme / Système d'exploitation | Premier choix | Alternative | Remarques |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = monitor mode & injection 30/30 sur 2.4 & 5 GHz (uniquement pour tests autorisés / réseaux propres) ; ACM = pilote dans le noyau depuis 4.19. Pour les VM : configurez la VM avec un contrôleur USB 3.0 (xHCI) afin d'éviter les déconnexions. |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U dans le noyau depuis la 4.19 ; MT7921AUN depuis la 5.18 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | Pilote dans le noyau ; aucune compilation manuelle nécessaire. Un hub USB alimenté est recommandé pour les cartes à forte puissance afin d'éviter les coupures. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | Performances WiFi 6 ; l'EACS ajoute un combo Bluetooth |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | Pilotes tiers disponibles ; vérifiez la version de macOS. Les Mac Intel disposent de pilotes hérités ; Apple Silicon (M1/M2/M3) ne bénéficie que d'une prise en charge expérimentale restreinte. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | Le RTL8812AU et le RTL8811AU sont pris en charge par NetHunter ; adaptateur OTG et compilation d'un noyau personnalisé requis. |

---

Plateforme de test : ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / noyau 6.17.0-1014-nvidia (Série 2 : 2026-11-23–2026-12-02 ; les résultats de handshake .22000 de bout en bout proviennent de la série 1). Le mode monitor et l'injection de paquets sont réservés aux tests autorisés / réseaux propres. Les rapports par adaptateur sont disponibles sur le [blog](/fr/blog/).
