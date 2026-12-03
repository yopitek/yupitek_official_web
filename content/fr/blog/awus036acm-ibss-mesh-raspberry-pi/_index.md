---
title: "ALFA AWUS036ACM (MT7612U) : Configuration d'IBSS Ad Hoc et du Réseau Maillé 802.11s sur Raspberry Pi — Étapes et Résultats de Tests"
description: "Comment configurer IBSS Ad Hoc et le réseau maillé 802.11s avec l'ALFA AWUS036ACM (MT7612U, pilote mt76x2u intégré au noyau) sur Raspberry Pi. Résultats de tests sur notre plateforme ASUS GX10 / noyau 6.17 : l'AWUS036ACM et l'AWUS036ACHM ont chacun démarré un réseau maillé 802.11s mono-nœud (liaisons entre deux nœuds non testées) ; en mode IBSS, l'ACM a changé de mode mais n'a rejoint aucun réseau, et l'ACHM n'est pas vérifié."
date: 2026-03-27
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["ALFA", "AWUS036ACM", "MT7612U", "Raspberry Pi", "IBSS", "Ad Hoc", "802.11s", "Réseau maillé", "Linux", "Sans fil"]
featureimage: "/images/blog/awus036acm-ibss-mesh-raspberry-pi.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
author: "benny-lai"
lastmod: 2026-07-02
faq:
  - question: "Quels adaptateurs ALFA peuvent fonctionner en IBSS ou en réseau maillé 802.11s ?"
    answer: "Sur les 9 adaptateurs ALFA que nous avons testés sur ASUS GX10 / noyau 6.17, l'AWUS036ACM et l'AWUS036ACHM ont démarré un réseau maillé 802.11s mono-nœud ; les liaisons entre deux nœuds n'ont été testées sur aucun des deux. En mode IBSS, l'ACM a changé de mode mais n'a rejoint aucun réseau, et l'ACHM n'est pas vérifié. Les 7 autres adaptateurs n'ont réussi ni l'IBSS ni le mesh sur cette plateforme."
  - question: "Quelle est la différence entre IBSS Ad Hoc et 802.11s Mesh ?"
    answer: "IBSS est un réseau peer-to-peer sans AP central, tous les nœuds devant être à portée directe. 802.11s offre le routage multi-saut HWMP et l'auto-cicatrisation."
  - question: "L'AWUS036ACM nécessite-t-il un pilote sur Raspberry Pi ?"
    answer: "Non. Le pilote mt76x2u est intégré au noyau mainline depuis Linux 4.19. Raspberry Pi OS post-2020 est plug-and-play."
  - question: "Le mode IBSS supporte-t-il le chiffrement WPA2 ?"
    answer: "Le mode IBSS du noyau Linux ne supporte pas le WPA2-Personal standard. Utilisez un chiffrement applicatif comme WireGuard ou OpenVPN. Le mode 802.11s supporte SAE."
  - question: "Comment rendre le réseau Mesh persistant après redémarrage ?"
    answer: "Les interfaces créées via iw ne survivent pas au redémarrage. Créez un service systemd pour recréer l'interface et rejoindre le Mesh au démarrage."
---

{{< tldr >}}
L'AWUS036ACM utilise le chipset MT7612U. Son pilote mt76x2u, intégré au noyau, est construit sur mac80211 de Linux et expose les types d'interfaces IBSS Ad Hoc et 802.11s Mesh Point. Lors de nos tests sur ASUS GX10 / noyau 6.17, un réseau maillé mono-nœud a démarré ; en IBSS, l'adaptateur n'a rejoint aucun réseau. Cet article détaille les principes, la configuration étape par étape et les cas d'usage.
{{< /tldr >}}

1. [Documentation officielle AWUS036ACM ALFA Network](https://docs.alfa.com.tw/Product/AWUS036ACM/)
2. [Wiki Linux Wireless — Types d'interfaces (VIF)](https://wireless.wiki.kernel.org/en/users/documentation/iw/vif)
3. [Pilote Linux MediaTek mt76](https://wireless.wiki.kernel.org/en/users/drivers/mediatek)
4. [Norme réseau Mesh IEEE 802.11s](https://standards.ieee.org/ieee/802.11s/4469/)
5. [Liste des pilotes intégrés au noyau morrownr USB-WiFi](https://github.com/morrownr/USB-WiFi)


Si vous avez déjà essayé de construire un réseau WiFi entre des nœuds Raspberry Pi **sans routeur** — ou créer un maillage sans fil auto-cicatrisant qui achemine automatiquement le trafic à travers les sauts intermédiaires — vous découvrez rapidement que la plupart des adaptateurs WiFi USB ne peuvent pas le faire. Le pilote du noyau n'expose simplement pas les modes nécessaires.

L'**ALFA AWUS036ACM**, alimenté par la puce **MediaTek MT7612U**, utilise le pilote noyau `mt76`, construit sur l'interface mac80211 de Linux, qui expose les types d'interfaces **IBSS (Ad Hoc)** et **802.11s Mesh Point** sur Raspberry Pi, sans compilation de pilote requise.

Ce guide explique exactement comment fonctionnent les deux modes, fournit des instructions de configuration étape par étape, et vous montre quand choisir un mode plutôt que l'autre.

## Quels adaptateurs ALFA prennent en charge IBSS et Mesh {#7-which-alfa-adapters-support-ibss-and-mesh}

### Résultats des tests du deuxième cycle

Testé sur ASUS GX10 (Ubuntu 24.04 ARM64, noyau 6.17), et non sur Raspberry Pi.

| Modèle | Puce | Pilote | IBSS | Mesh 802.11s |
|---|---|---|---|---|
| **AWUS036ACM** | MT7612U | mt76x2u (noyau ≥ 4.19) | Changement de mode OK ; n'a rejoint aucun réseau | ✅ Démarrage mono-nœud ; deux nœuds non testés |
| **AWUS036ACHM** | MT7610U | mt76x0u (noyau ≥ 4.19) | Non vérifié | ✅ Démarrage mono-nœud (2,4 GHz, canal 1) ; deux nœuds non testés |
| AWUS036ACH | RTL8812AU | rtw88_8812au (noyau ≥ 6.14) | ❌ Déclaré par le pilote, le changement de mode renvoie -95 | ❌ Non déclaré par iw |
| AWUS036ACS | RTL8811AU | rtw88_8821au (noyau ≥ 6.14) | ❌ Déclaré par le pilote, le changement de mode renvoie -95 | ❌ Non déclaré |
| AWUS036EACS | RTL8821CU | rtw88_8821cu (noyau ≥ 6.2) | ❌ Le changement de mode renvoie -95 | ❌ Non déclaré par iw |
| AWUS036AX | RTL8832BU | rtw89_8852bu (noyau ≥ 6.17) | ❌ Non déclaré par iw | ❌ Non déclaré par iw |
| AWUS036AXER | RTL8832BU | rtw89_8852bu (noyau ≥ 6.17) | ❌ Non déclaré par iw | ❌ Non déclaré par iw |
| AWUS036AXM | MT7921AUN | mt7921u (noyau ≥ 5.18) | ❌ Non déclaré par iw | ❌ Non déclaré par iw |
| AWUS036AXML | MT7921AUN | mt7921u (noyau ≥ 5.18) | ❌ Non déclaré par iw | ❌ Non déclaré par iw |

### Ce que cela signifie pour vous

Sur les 9 adaptateurs ALFA que nous avons testés, l'AWUS036ACM et l'AWUS036ACHM ont démarré un maillage 802.11s. Les liaisons maillées entre deux nœuds n'ont été testées sur aucun des deux. En mode IBSS, l'ACM a changé de mode sans rejoindre de réseau, et l'ACHM n'est pas vérifié. Si votre projet dépend d'IBSS, testez-le d'abord sur votre propre matériel.

---

{{< faq >}}

---

## Références
1. [Documentation officielle AWUS036ACM ALFA Network](https://docs.alfa.com.tw/Product/AWUS036ACM/)
2. [Wiki Linux Wireless — Types d'interfaces (VIF)](https://wireless.wiki.kernel.org/en/users/documentation/iw/vif)
3. [Pilote Linux MediaTek mt76](https://wireless.wiki.kernel.org/en/users/drivers/mediatek)
4. [Norme réseau Mesh IEEE 802.11s](https://standards.ieee.org/ieee/802.11s/4469/)
5. [Liste des pilotes intégrés au noyau morrownr USB-WiFi](https://github.com/morrownr/USB-WiFi)
