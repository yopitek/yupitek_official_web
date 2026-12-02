---
title: "Comparação de adaptadores USB Wi-Fi ALFA Network"
description: "Comparação completa de especificações de 9 adaptadores USB Wi-Fi ALFA Network: chipset, driver Linux, capacidades de monitor / injeção / AP / WPA3 AP, com resultados medidos (rodada 2) em um ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17)."
date: 2026-03-12
draft: false
showBreadcrumbs: true
showTableOfContents: true
---

A tabela abaixo compara os 9 adaptadores USB Wi-Fi ALFA Network. As colunas Monitor, Injeção, AP, AP WPA3 e handshake de ponta a ponta são resultados medidos nos testes da Yopitek em um ASUS GX10 (Ubuntu 24.04 LTS / ARM64 / kernel 6.17), com equipamentos e a rede Wi-Fi do próprio escritório — não valores copiados de fichas técnicas. O modo monitor, a injeção de pacotes e a captura de handshakes destinam-se somente a testes autorizados / redes próprias.

## Comparação completa de especificações

Role a tabela horizontalmente no celular; toque no nome do modelo para ver a página do produto.

| Modelo | Wi-Fi | Chipset | Bandas | Velocidade máx. | USB | Antenas | MIMO | Modo Monitor | Injeção de pacotes | Handshake (teste GX10) | Driver Linux | Tipo de driver | Modo AP | AP WPA3 | Potência máx. | Bluetooth | Ideal para |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AWUS036AXML](/pt/products/alfa/awus036axml/) | Wi-Fi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-C 3.2 (5000M medido) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Não verificado no GX10 / kernel 6.17 | ⚠️ Não verificado no GX10 / kernel 6.17 | ⚠️ Não verificado no GX10 / kernel 6.17 | No kernel ≥5.18 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G HE80, 6G HE20; 6G HE80: AP inicia, cliente não conectou — não verificado) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE medido em 2.4G HE20, 5G HE80, 6G HE20) | 2.7 W | BT 5.2 | Wi-Fi 6E + Linux + USB-C |
| [AWUS036AXM](/pt/products/alfa/awus036axm/) | Wi-Fi 6E | MT7921AUN | 2.4 + 5 + 6 GHz | 600 / 1200 / 1200 Mbps | USB-A 3.2 L (USB 3 não verificado; testado via cabo OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ⚠️ Não verificado no GX10 / kernel 6.17 | ⚠️ Não verificado no GX10 / kernel 6.17 | ⚠️ Não verificado no GX10 / kernel 6.17 | No kernel ≥5.18 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz, 6G HE20; 6G HE80: AP inicia, cliente não conectou — não verificado) | ✅ 2.4 / 5 / 6 GHz (WPA3 + HE comprovado apenas em 6 GHz HE20) | 2.7 W | BT 5.2 | Wi-Fi 6E + antena dupla |
| [AWUS036AX](/pt/products/alfa/awus036ax/) | Wi-Fi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 Gen 1 (USB 3 não verificado; testado via cabo OTG USB 2.0) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥6.17 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz, HE) | ✅ 2.4 & 5 GHz (incl. WPA3 + HE) | 3.6 W | — | Wi-Fi 6 + hotspot AP |
| [AWUS036AXER](/pt/products/alfa/awus036axer/) | Wi-Fi 6 | RTL8832BU | 2.4 + 5 GHz | 573.5 / 1201 Mbps | USB-A 3.2 (USB 3 não verificado; testado via cabo OTG USB 2.0) | Antena interna | 2×2 MIMO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥6.17 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20/HE, 5G 80 MHz; cliente 5 GHz HE não verificado) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.8 A @ 5 V | — | Adaptador compacto para viagem |
| [AWUS036ACH](/pt/products/alfa/awus036ach/) | Wi-Fi 5 | RTL8812AU | 2.4 + 5 GHz | 300 / 867 Mbps | USB-C 3.0 (5000M medido, USB-C direto) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥6.14 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | 0.7 A @ 5 V | — | Padrão de referência no Kali Linux |
| [AWUS036ACM](/pt/products/alfa/awus036acm/) | Wi-Fi 5 | MT7612U | 2.4 + 5 GHz | 300 / 867 Mbps | USB-A 3.0 (USB 3 não verificado; testado via adaptador A-para-C) | 2× RP-SMA 5dBi | 2×2 MIMO | ✅ Sim | ✅ Sim (73% / 90% em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥4.19 | No kernel (Plug & Play) | ✅ Nativo (5G 80 MHz; 2.4G apenas WPA3, cliente WPA2 não conectou) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Plug and play no Linux |
| [AWUS036ACHM](/pt/products/alfa/awus036achm/) | Wi-Fi 5 | MT7610U | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 | 1× RP-SMA 5dBi | 1×1 SISO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥4.19 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | AC600 compacto, plug and play no Linux |
| [AWUS036ACS](/pt/products/alfa/awus036acs/) | Wi-Fi 5 | RTL8811AU | 2.4 + 5 GHz | 150 / 433 Mbps | USB-A 2.0 | 1× RP-SMA 2dBi | 1×1 SISO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥6.14 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | — | Testes de segurança com orçamento reduzido |
| [AWUS036EACS](/pt/products/alfa/awus036eacs/) | Wi-Fi 5 | RTL8821CU | 2.4 + 5 GHz | 150 / 433 Mbps | USB 2.0 nano | Integrada 2 dBi | 1×1 SISO | ✅ Sim | ✅ Sim (30/30 em 2.4 & 5 GHz) | ✅ Completo (.22000) (rodada 1) | No kernel ≥6.2 | No kernel (Plug & Play) | ✅ Nativo (2.4G HT20, 5G 80 MHz) | ✅ 2.4 & 5 GHz (5G 80 MHz) | — | BT 4.2 | Wi-Fi doméstico no Windows + BT |

## Guia rápido de compra — por caso de uso

**🔴 Kali Linux / Pentest** — Melhor: AWUS036ACH

RTL8812AU — modo monitor e injeção de pacotes maduros no Kali (somente para testes autorizados / redes próprias); injeção 30/30 (100%) em 2.4 & 5 GHz no GX10 (kernel 6.17), 5000M medido via USB-C direto. O rtw88_8812au está no kernel desde 6.14. Dica: em kernels mais antigos, use o driver DKMS do aircrack-ng fixado no commit estável 63cf0b4.

**🔵 Usuário avançado Wi-Fi 6E (tri-banda)** — Melhor: AWUS036AXML or AWUS036AXM

MT7921AUN — driver Linux no kernel desde 5.18, AP 6 GHz HE20 WPA3 verificado em AXML e AXM (6 GHz HE80: AP inicia, cliente não conectou — não verificado), Bluetooth 5.2. WPA3 + HE: AXML medido em 2.4 / 5 / 6 GHz (USB-C 5000M medido); AXM comprovado apenas em 6 GHz HE20 (USB 3 não verificado; testado via cabo OTG USB 2.0). Observação: modo monitor e injeção de pacotes não verificados no GX10 / kernel 6.17.

**🌐 Soft-AP / Emulação de hotspot** — Melhor: AWUS036ACM

MT7612U — driver no kernel desde 4.19 com modo AP nativo via hostapd (5 GHz 80 MHz e 2.4 GHz WPA3 medidos no GX10; cliente 2.4 GHz WPA2 não conectou; somente para testes autorizados / redes próprias).

**🟢 Uso diário no Linux (Plug & Play)** — Melhor: AWUS036ACM

MT7612U — no kernel desde a versão 4.19, sem instalação de driver no Ubuntu / Debian / Fedora. A experiência mais simples no Linux.

**🟣 Raspberry Pi / Embarcados** — Melhor: AWUS036ACM

Driver no kernel (desde 4.19) sem compilação manual, prático para o Raspberry Pi. Observação: modelos de maior consumo (ex.: AX até 3.6 W, AXER até 0.8 A @ 5 V) podem exigir um hub USB alimentado para evitar quedas de tensão e reinicializações da conexão no Pi.

**🟡 Segurança econômica / Iniciantes** — Melhor: AWUS036ACS

RTL8811AU — porta de entrada USB 2.0 acessível com modo monitor e injeção 30/30 em 2.4 & 5 GHz (somente para testes autorizados / redes próprias), além de AP 5 GHz 80 MHz e WPA3. Driver rtw88_8821au no kernel desde 6.14.

**⚡ Adaptador compacto para viagem** — Melhor: AWUS036AXER

Corpo compacto com antena interna de apenas 10.5g. Wi-Fi 6 (1800 Mbps), USB-A. Ótimo para viagens de negócios e uso focado em Windows.

**🏠 Usuário doméstico Windows + Bluetooth** — Melhor: AWUS036EACS

RTL8821CU — combo de modo duplo Wi-Fi 5 + Bluetooth 4.2. Formato nano. Ideal para desktops que precisam de rede sem fio e BT rapidamente, sem slot PCIe.

**🍎 Compatibilidade com macOS** — Melhor: AWUS036ACH or AWUS036AXML

O ACH tem bom suporte no macOS por meio de driver de terceiros. O MT7921AUN do AXML tem suporte da comunidade no macOS. Verifique sempre a compatibilidade com a versão do macOS. Macs Intel têm melhor legado de drivers do que os da série M.

## Guia rápido de compra — por plataforma / SO

| Plataforma / SO | Primeira escolha | Alternativa | Observações |
|---|---|---|---|
| 🐧 Kali Linux | AWUS036ACH | AWUS036ACM | ACH = modo monitor e injeção 30/30 em 2.4 & 5 GHz (somente para testes autorizados / redes próprias); ACM = driver no kernel desde 4.19. Para VMs: configure a VM para usar um controlador USB 3.0 (xHCI) para evitar desconexões. |
| 🐧 Ubuntu / Debian | AWUS036ACM | AWUS036AXML | MT7612U no kernel desde o 4.19; MT7921AUN desde o 5.18 |
| 🐧 Raspberry Pi OS | AWUS036ACM | AWUS036ACH | Driver no kernel; não é necessário compilar manualmente. Recomenda-se um hub USB alimentado para placas de alta potência, evitando reinicializações. |
| 🪟 Windows 10 / 11 | AWUS036AX | AWUS036EACS | Desempenho Wi-Fi 6; o EACS adiciona combo com Bluetooth |
| 🍎 macOS | AWUS036ACH | AWUS036AXML | Há drivers de terceiros; verifique a versão do macOS. Macs Intel têm drivers legados; o Apple Silicon (M1/M2/M3) tem suporte experimental restrito. |
| 📱 Android / NetHunter | AWUS036ACH | AWUS036ACS | RTL8812AU e RTL8811AU têm suporte ao NetHunter; são necessários adaptador OTG e compilação de kernel personalizado. |

---

Plataforma de teste: ASUS GX10 / Ubuntu 24.04 LTS / ARM64 / kernel 6.17.0-1014-nvidia (Rodada 2: 2026-11-23–2026-12-02; resultados de handshake .22000 completo são da rodada 1). Modo monitor e injeção de pacotes somente para testes autorizados / redes próprias. Os relatórios por adaptador estão no [blog](/pt/blog/).
