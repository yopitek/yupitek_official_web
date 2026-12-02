---
title: "Comparativa de adaptadores WiFi USB ALFA Network"
description: "Comparativa completa de especificaciones de 9 adaptadores WiFi USB ALFA Network: chipset, controlador Linux, capacidad de monitor / injection / AP / WPA3 AP, con resultados medidos (ronda 2) en un ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17)."
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

La tabla siguiente compara los 9 adaptadores WiFi USB ALFA Network. Las columnas Monitor, Injection, AP, AP WPA3 y handshake de extremo a extremo son resultados medidos en las pruebas de Yopitek en un ASUS GX10 (Ubuntu 24.04 LTS / ARM64 / kernel 6.17), con nuestro propio equipo y el WiFi de nuestra propia oficina — no cifras copiadas de las hojas de datos. El modo monitor, la inyección de paquetes y la captura de handshakes son solo para pruebas autorizadas / redes propias.

## Comparativa completa de especificaciones

En el móvil, desplace la tabla horizontalmente; toque el nombre de un modelo para ir a su página de producto.

| Modelo | Generación WiFi | Chipset | Bandas | Velocidad máx. | USB | Antenas | MIMO | Monitor Mode | Packet Injection | Handshake (prueba GX10) | Controlador Linux | Tipo de controlador | Modo AP | AP WPA3 | Potencia máx. | Bluetooth | Ideal para |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/es/products/alfa/awus036axml/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2 (5000M medido) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Sin verificar en GX10 / kernel 6.17 | ⚠️ Sin verificar en GX10 / kernel 6.17 | ⚠️ Sin verificar en GX10 / kernel 6.17 | En el kernel ≥5.18 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G HE80, 6G HE20; 6G HE80: el AP arranca, cliente sin conectar — sin verificar) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE medido en 2.4G HE20, 5G HE80, 6G HE20) | 2.7 W | BT 5.2 | WiFi 6E + Linux + USB-C |
| [AWUS036AXM](/es/products/alfa/awus036axm/) | WiFi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L (USB 3 sin verificar; probado con cable OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Sin verificar en GX10 / kernel 6.17 | ⚠️ Sin verificar en GX10 / kernel 6.17 | ⚠️ Sin verificar en GX10 / kernel 6.17 | En el kernel ≥5.18 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz, 6G HE20; 6G HE80: el AP arranca, cliente sin conectar — sin verificar) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE comprobado solo en 6 GHz HE20) | 2.7 W | BT 5.2 | WiFi 6E + doble antena |
| [AWUS036AX](/es/products/alfa/awus036ax/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1 (USB 3 sin verificar; probado con cable OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥6.17 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz, HE) | ✅ 2.4 & 5 GHz (incl. WPA3 + HE) | 3.6 W | — | WiFi 6 + hotspot AP |
| [AWUS036AXER](/es/products/alfa/awus036axer/) | WiFi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 (USB 3 sin verificar; probado con cable OTG USB 2.0) | Antena interna | 2×2 MIMO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥6.17 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20/HE, 5G 80 MHz; cliente 5 GHz HE sin verificar) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.8 A @ 5 V | — | Adaptador de viaje compacto |
| [AWUS036ACH](/es/products/alfa/awus036ach/) | WiFi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0 (5000M medido, USB-C directo) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥6.14 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.7 A @ 5 V | — | Referencia en Kali Linux |
| [AWUS036ACM](/es/products/alfa/awus036acm/) | WiFi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0 (USB 3 sin verificar; probado con adaptador A-a-C) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sí | ✅ Sí (73% / 90% en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥4.19 | En el kernel (Plug & Play) | ✅ Nativo (5G 80 MHz; 2.4G solo WPA3, cliente WPA2 no conectó) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Linux plug & play |
| [AWUS036ACHM](/es/products/alfa/awus036achm/) | WiFi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥4.19 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | AC600 compacto, Linux plug & play |
| [AWUS036ACS](/es/products/alfa/awus036acs/) | WiFi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥6.14 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Pruebas de seguridad con presupuesto reducido |
| [AWUS036EACS](/es/products/alfa/awus036eacs/) | WiFi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | Integrada 2 dBi | 1×1 SISO | ✅ Sí | ✅ Sí (30/30 en 2.4 & 5 GHz) | ✅ De extremo a extremo (.22000) (ronda 1) | En el kernel ≥6.2 | En el kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | BT 4.2 | WiFi doméstico en Windows + BT |

## Guía de compra rápida — por caso de uso

**🔴 Kali Linux / Pentesting** — El mejor: AWUS036ACH

RTL8812AU — monitor mode y packet injection maduros en Kali (solo para pruebas autorizadas / redes propias); inyección 30/30 (100%) en 2.4 & 5 GHz en GX10 (kernel 6.17), 5000M medido por USB-C directo. Controlador rtw88_8812au en el kernel desde 6.14. Consejo: en kernels más antiguos, use el controlador DKMS de aircrack-ng fijado al commit estable 63cf0b4.

**🔵 WiFi 6E (Tri-Band) para usuarios avanzados** — El mejor: AWUS036AXML or AWUS036AXM

MT7921AUN — controlador Linux en el kernel desde 5.18, AP 6 GHz HE20 WPA3 verificado en AXML y AXM (6 GHz HE80: el AP arranca, cliente sin conectar — sin verificar), Bluetooth 5.2. WPA3 + HE: AXML medido en 2.4 / 5 / 6 GHz (USB-C 5000M medido); AXM comprobado solo en 6 GHz HE20 (USB 3 sin verificar; probado con cable OTG USB 2.0). Nota: monitor mode y packet injection sin verificar en GX10 / kernel 6.17.

**🌐 Emulación de Soft-AP / Hotspot** — El mejor: AWUS036ACM

MT7612U — controlador en el kernel desde 4.19 con modo AP nativo mediante hostapd (5 GHz 80 MHz y 2.4 GHz WPA3 medidos en GX10; cliente 2.4 GHz WPA2 no conectó; solo para pruebas autorizadas / redes propias).

**🟢 Linux de uso diario (Plug & Play)** — El mejor: AWUS036ACM

MT7612U — en el kernel desde la versión 4.19, sin instalar controladores en Ubuntu / Debian / Fedora. La experiencia más sencilla en Linux.

**🟣 Raspberry Pi / Embebido** — El mejor: AWUS036ACM

Controlador en el kernel (desde 4.19) sin compilación manual, práctico para Raspberry Pi. Nota: los modelos de mayor consumo (p. ej., AX hasta 3.6 W, AXER hasta 0.8 A @ 5 V) pueden requerir un hub USB alimentado para evitar caídas de tensión y reinicios de conexión en la Pi.

**🟡 Seguridad con presupuesto reducido / Principiantes** — El mejor: AWUS036ACS

RTL8811AU — opción USB 2.0 asequible con monitor mode e inyección 30/30 en 2.4 & 5 GHz (solo para pruebas autorizadas / redes propias), además de AP 5 GHz 80 MHz y WPA3. Controlador rtw88_8821au en el kernel desde 6.14.

**⚡ Adaptador de viaje compacto** — El mejor: AWUS036AXER

Cuerpo compacto con antena interna de solo 10.5g. WiFi 6 (1800 Mbps), USB-A. Adecuado para viajes de negocios, orientado a Windows.

**🏠 Usuario doméstico de Windows + Bluetooth** — El mejor: AWUS036EACS

RTL8821CU — combo de modo dual WiFi 5 + Bluetooth 4.2. Formato nano. Ideal para equipos de escritorio que necesitan WiFi + BT rápidamente sin ranura PCIe.

**🍎 Compatibilidad con macOS** — El mejor: AWUS036ACH or AWUS036AXML

El ACH tiene buena compatibilidad con macOS mediante un controlador de terceros. El MT7921AUN del AXML cuenta con soporte de la comunidad en macOS. Verifique siempre la compatibilidad con su versión de macOS. Los Mac con Intel tienen mejor legado de controladores que la serie M.

## Guía de compra rápida — por plataforma / sistema operativo

| Plataforma / Sistema operativo | Primera opción | Alternativa | Notas |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = monitor mode e inyección 30/30 en 2.4 & 5 GHz (solo para pruebas autorizadas / redes propias); ACM = controlador en el kernel desde 4.19. En máquinas virtuales: configure la VM con un controlador USB 3.0 (xHCI) para evitar desconexiones. |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U en el kernel desde la 4.19; MT7921AUN desde la 5.18 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | Controlador en el kernel; no requiere compilación manual. Se recomienda un hub USB alimentado para tarjetas de alta potencia, a fin de evitar reinicios. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | Rendimiento WiFi 6; el EACS añade un combo con Bluetooth |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | Hay controladores de terceros disponibles; verifique la versión de macOS. Los Mac con Intel tienen controladores heredados; Apple Silicon (M1/M2/M3) solo tiene compatibilidad experimental restringida. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU y RTL8811AU son compatibles con NetHunter; se requiere un adaptador OTG y compilar un kernel personalizado. |

---

Plataforma de pruebas: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia (Ronda 2: 2026-11-23–2026-12-02; los resultados de handshake .22000 de extremo a extremo son de la ronda 1). El modo monitor y la inyección de paquetes son solo para pruebas autorizadas / redes propias. Los informes por adaptador están en el [blog](/es/blog/).
