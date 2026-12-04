---
title: "DGX Spark Wi-Fi não conecta? Resolva em 10 minutos com este adaptador USB ALFA"
description: "O Wi-Fi do NVIDIA DGX Spark falha, mas um adaptador USB ALFA sem driver resolve em 10 minutos, também no ASUS GX10, MSI EdgeXpert, HP ZGX Nano, ALTOS e GIGABYTE."
date: 2026-05-20
draft: false
showBreadcrumbs: true
showTableOfContents: true
tags: ["dgx-spark", "gb10", "ai-server", "wifi", "alfa-network", "tutorial", "asus-ascent-gx10", "msi-edgexpert", "hp-zgx-nano", "altos-brainsphere", "gigabyte-ai-top-atom"]
featureimage: "/images/blog/dgx-spark-gb10-wifi-alfa-usb-fix.webp"
hideFeatureImage: true  # 1024x1024／16:9 原圖在 975x280 框內會裁掉過半，暫不顯示頁面封面；featureimage 保留供社群分享預覽
author: "benny-lai"
lastmod: 2026-11-20

faq:
  - question: "Por que o Wi-Fi do DGX Spark não conecta?"
    answer: "O DGX Spark tem o chip Wi-Fi 7 MediaTek MT7925 integrado, mas o wpa_supplicant da fase OOBE é muito simplificado, incompatível com APs de certas marcas (especialmente UniFi). WPA2-Enterprise quase certamente não conecta."
  - question: "A solução com adaptador USB ALFA se aplica a todos os AI Servers GB10?"
    answer: "Sim. Todos os AI Edge Servers com NVIDIA GB10 Grace Blackwell Superchip (ASUS, MSI, HP, ALTOS, GIGABYTE) usam o mesmo chip Wi-Fi MT7925. A solução com ALFA AWUS036ACM deve funcionar em todos eles (testada apenas no ASUS GX10; os demais modelos não foram testados um a um)."
  - question: "O AWUS036ACM precisa de instalação de driver no DGX Spark?"
    answer: "Não. O driver mt76 do MT7612U está integrado ao kernel mainline desde o Linux Kernel 4.19. O Kernel 6.17+ do DGX OS suporta nativamente, carregando automaticamente ao conectar o USB."
  - question: "Quanto tempo leva para corrigir o problema de Wi-Fi com adaptador ALFA?"
    answer: "Menos de dez minutos. Após conectar à porta USB-C do GX10 com um adaptador USB-C para USB-A, o sistema carrega o driver automaticamente. Use o comando nmcli para escanear e conectar ao WiFi, sem compilação de driver ou reinicialização."
  - question: "Posso usar outros adaptadores ALFA no DGX Spark?"
    answer: "Sim. Testamos no ASUS GX10 (GB10, Ubuntu 24.04 ARM64, kernel 6.17) as 9 placas de rede ALFA distribuídas pela Yopitek: todas usam drivers nativos do kernel, funcionam ao conectar e não precisam de DKMS; o AWUS036ACH usa o rtw88_8812au nativo. Porém, os AWUS036AXM / AXML falham na injeção de pacotes no kernel stock 6.17 e servem apenas para conexão e AP. Os demais modelos GB10 não foram testados um a um."
---

> 📌 Este artigo foi atualizado com os testes no GX10 de novembro de 2026: no ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia), as 9 placas de rede ALFA distribuídas pela Yopitek usam todas drivers nativos do kernel, funcionam ao conectar e não precisam de DKMS. Dados completos em [Tabela de testes ARM64 das 9 placas de rede ALFA](/pt/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/). Testado apenas no GX10; os demais modelos GB10 não foram testados um a um.

Seu tão esperado **NVIDIA DGX Spark** (codinome Project DIGITS) finalmente chegou.

Você desembala, conecta a energia e a tela OOBE (configuração inicial) aparece — tudo parece tranquilo. Você seleciona sua rede Wi-Fi, digita a senha e a tela gira por trinta segundos...

**"Não foi possível conectar a esta rede."**

Tente novamente. Reinicie. Redefina. Ainda falha.

Você não está sozinho. Nos [fóruns de desenvolvedores da NVIDIA](https://forums.developer.nvidia.com), **dezenas de tópicos** reclamam exatamente da mesma coisa: o Wi-Fi do DGX Spark está quebrado.

Isso não é um erro de configuração. É uma falha de design conhecida do DGX Spark.

{{< tldr >}}
O NVIDIA DGX Spark e todos os AI Servers GB10 têm um defeito de conexão conhecido com o chip MT7925 Wi-Fi 7 integrado. A solução é conectar um adaptador USB ALFA AWUS036ACM, cujo driver mt76 está integrado ao kernel desde a versão 4.19, plug-and-play com o Kernel 6.17+ do DGX OS, completando a conexão em dez minutos.
{{< /tldr >}}


---

## Causa raiz: Por que o Wi-Fi do DGX Spark é tão pouco confiável?

O DGX Spark — e todos os outros servidores de IA baseados no **NVIDIA GB10 Grace Blackwell Superchip** — usa o chip **MediaTek MT7925 Wi-Fi 7**. No papel, é hardware de primeira linha.

O problema está na camada de software.

### Três falhas fatais

**① O supplicant Wi-Fi do OOBE é muito simplificado**

A configuração inicial do DGX Spark usa um `wpa_supplicant` mínimo que remove a maioria dos recursos de autenticação empresarial. Isso torna a associação com certos pontos de acesso — particularmente Ubiquiti UniFi — completamente impossível.

A NVIDIA documentou explicitamente este problema nas **Notas de versão do DGX Spark (atualização de abril de 2026)**, e ainda não foi corrigido.

**② WPA2-Enterprise é incompatível**

Se seu escritório ou laboratório usa WPA2-Enterprise (comum em ambientes corporativos), o Wi-Fi integrado do DGX Spark quase certamente falhará. Isso não pode ser corrigido com um arquivo de configuração — é uma limitação dupla no nível do driver e do supplicant.

**③ Erros aleatórios de "No Wi-Fi Adapter Found"**

Vários usuários nos fóruns da NVIDIA (tópico #356183) relatam que o DGX Spark exibe aleatoriamente "Adaptador Wi-Fi não encontrado" durante o uso normal, exigindo uma reinicialização completa. Pior ainda, **o sistema não se reconecta automaticamente após uma queda** — você precisa executar manualmente comandos `nmcli`.

| Problema | Impacto |
|------|------|
| OOBE não conecta a APs empresariais | UniFi / WPA2-Enterprise — completamente quebrado |
| "No Wi-Fi Adapter Found" aleatório | Requer reinicialização, interrompe o fluxo de trabalho |
| Sem reconexão automática | Gerenciamento remoto se torna inútil |
| Notas de versão reconhecem o problema | Oficial da NVIDIA, não é um caso isolado |

> 💡 **A boa notícia: Embora esses problemas de software não sejam totalmente corrigidos a curto prazo, existe uma solução de hardware simples, estável e totalmente compatível.**

---

## Não é só o DGX Spark — Todos os servidores GB10 AI Edge compartilham o mesmo chip Wi-Fi

O DGX Spark recebe toda a atenção simplesmente porque é a marca própria da NVIDIA e foi enviado primeiro. Mas, na realidade, **cada servidor AI Edge com o NVIDIA GB10 Grace Blackwell Superchip** usa exatamente o mesmo chip **MediaTek MT7925 Wi-Fi 7** — mesma pilha de drivers, mesmas limitações do `wpa_supplicant`, mesmos problemas de compatibilidade.

Atualmente, existem seis servidores GB10 AI Edge disponíveis no mercado:

### Comparação completa de especificações dos servidores GB10 AI Edge

Todos os modelos compartilham estas especificações principais:

| Componente | Especificação |
|----------|------|
| Superchip | **NVIDIA GB10 Grace Blackwell** |
| CPU | **20 núcleos Arm** (10× Cortex-X925 + 10× Cortex-A725) |
| GPU | **NVIDIA Blackwell GPU**, 5ª geração Tensor Cores / 4ª geração RT Cores |
| Desempenho IA | **1 PFLOP FP4** (1000 TOPS IA) |
| Memória do sistema | **128 GB LPDDR5x** unificada, 256 bits, 273 GB/s de largura de banda |
| Interconexão de memória | **NVLink-C2C** (5× largura de banda PCIe 5.0) |
| NIC | **NVIDIA ConnectX-7** SmartNIC (200G × 2 QSFP) |
| Ethernet | **1× 10GbE RJ-45** |
| Chip Wi-Fi | **MediaTek MT7925** Wi-Fi 7 (2×2) |
| Saída de vídeo | **1× HDMI 2.1a** |
| Sistema operacional | **NVIDIA DGX OS** (baseado em Ubuntu Linux) |
| Fonte de alimentação | **240W** adaptador externo USB-C |
| Empilhamento duplo | Suportado (até 405 bilhões de parâmetros) |

Aqui estão as diferenças entre as marcas:

| Característica | **ASUS ASCENT GX10** | **MSI EdgeXpert** | **NVIDIA DGX Spark** | **HP ZGX Nano G1n** | **ALTOS BrainSphere GB10 F1** | **GIGABYTE AI TOP ATOM** |
|------|----------------------|-------------------|----------------------|---------------------|------------------------------|--------------------------|
| Armazenamento | 1 TB / 2 TB / 4 TB NVMe | 1 TB / 4 TB NVMe | 1 TB / 4 TB NVMe | 1 TB / 2 TB / 4 TB NVMe | 4 TB NVMe | 1 TB / 4 TB NVMe (máx. Gen5) |
| Módulo Wi-Fi | AW-EM637 (Wi-Fi 7) | Wi-Fi 7 | Wi-Fi 7 | MT7925 (Wi-Fi 7) | Wi-Fi 7 | Wi-Fi 7 |
| Bluetooth | BT 5.4 | BT 5.3 | BT 5.4 | BT 5.4 | BT 5.4 LE | BT 5.4 |
| USB | 4× USB 3.2 Gen 2×2 Type-C | 4× USB 3.2 Type-C | 4× USB Type-C | 4× USB Type-C | 4× USB 3.2 Gen 2×2 Type-C | 4× USB 3.2 Gen 2×2 Type-C |
| Dimensões | 150×150×51mm | 151×151×52mm | 150×150×50,5mm | 150×150×51mm | 150×150×50mm | 150×150×50,5mm |
| Peso | 1,48 kg | 1,2 kg | 1,2 kg | 1,25 kg | < 1,5 kg | 1,2 kg |
| Software incluído | — | — | — | HP ZGX Toolkit | Plataforma Altos aiGeni | — |

> ⚠️ **Conclusão**: Não importa qual servidor GB10 AI Edge você comprou, o Wi-Fi integrado é o mesmo chip MediaTek MT7925, e todos podem encontrar os mesmos problemas de conexão. A solução de adaptador USB ALFA abaixo **deve funcionar em todos os seis modelos** (testada apenas no ASUS GX10; os demais modelos não foram testados um a um).

---

## A solução: Um adaptador Wi-Fi USB, dez minutos

A NVIDIA testa oficialmente apenas o DGX OS (baseado no Ubuntu 24.04). **Todas as plataformas GB10 usam a arquitetura ARM64 (aarch64)** com Kernel **versão 6.17 ou superior**.

Isso significa que seu adaptador Wi-Fi USB deve atender a três requisitos:

1. ✅ **Driver Linux integrado ao kernel** — sem compilação, sem DKMS
2. ✅ **Suporte completo ARM64 (aarch64)** — plug-and-play no GB10
3. ✅ **Estabilidade comprovada** — amplamente validado pela comunidade

As 9 placas USB ALFA distribuídas pela Yopitek atendem aos três requisitos no kernel 6.17 testado no GX10 (veja "Outras placas de rede ALFA" no final do artigo). Este artigo usa como exemplo o AWUS036ACM, o mais adequado como rede de gerenciamento.

### 🥇 Recomendação: ALFA AWUS036ACM

| Item | Detalhe |
|------|------|
| Chipset | **MediaTek MT7612U** |
| Driver | **mt76 integrado ao kernel Linux** (desde o Kernel 4.19) |
| Bandas | Banda dupla 2,4 GHz + 5 GHz (AC1200) |
| Antena | 2× RP-SMA removíveis 5 dBi (atualizáveis) |
| Interface | USB 3.0 Type-A |
| Modo monitor | ✅ Suporte completo |
| Modo AP | ✅ Suportado |
| Conformidade TAA | ✅ Atende aos padrões de aquisição do governo dos EUA |

#### Por que este? Seis razões

**1. Plug-and-play sem driver**

O driver mt76 faz parte do kernel Linux principal desde a versão 4.19. O Kernel 6.17 do DGX Spark o suporta nativamente. Conecte-o a uma porta USB e o sistema **carrega o driver automaticamente** — você não instala nada.

**2. Validado em testes no ARM64**

O MT7612U foi testado em plataformas ARM por anos — Raspberry Pi OS (aarch64), Ubuntu Server (ARM64) e mais. Também o testamos no ASUS GX10 da plataforma GB10 (kernel 6.17): ao conectar, o `mt76x2u` é carregado automaticamente, sem necessidade de patches.

**3. Zero compilação, zero configuração**

O driver mt76 está no mainline há anos; depois que o DGX OS atualiza o kernel, o ACM continua plug-and-play. (Os modelos Realtek também dispensam compilação no kernel 6.17; a versão mínima varia por placa, e apenas kernels abaixo dela precisam de DKMS.)

**4. Suporte a modo monitor e injeção de pacotes**

Se você planeja executar VMs Kali Linux no seu DGX Spark para pesquisa de segurança, o ACM suporta modo monitor (Monitor Mode), injeção de pacotes (Packet Injection) e interfaces virtuais (VIF). No teste no GX10, a taxa de sucesso de injeção foi de 63–83% em 2.4GHz e 76% em 5GHz; se a injeção for o uso principal, o AWUS036EACS e o ACH (100% nas duas bandas) têm desempenho melhor.

**5. Antenas intercambiáveis**

Duas antenas RP-SMA removíveis. Fornecido com 5 dBi, e você pode trocar por antenas de alto ganho de 7 dBi ou 9 dBi conforme necessário — perfeito para implantações em salas de servidores ou fábricas com sinais Wi-Fi fracos.

**6. Conformidade TAA**

Se sua organização tem requisitos de aquisição governamental, o ALFA AWUS036ACM é um dos poucos adaptadores Wi-Fi USB externos com **conformidade TAA**.

---

## Prática: De "Sem rede sem fio" para rede dupla em 10 minutos

Aqui está o fluxo de trabalho completo para usar o ALFA AWUS036ACM no seu DGX Spark:

### Passo 1: Conectar o adaptador USB

As portas USB do DGX Spark são todas USB-C; conecte o AWUS036ACM por meio de um adaptador USB-C para USB-A (com suporte a transferência de dados).

Abra um terminal e execute:

```bash
dmesg | tail -20
```

Você deve ver uma saída semelhante a:

A seguir está a saída real de dmesg de uma AWUS036ACM em um ASUS GX10 (kernel 6.17.0-1014-nvidia), com o endereço MAC mascarado:

```
usb 5-1: new high-speed USB device number 2 using xhci-hcd
usb 5-1: New USB device found, idVendor=0e8d, idProduct=7612, bcdDevice= 1.00
mt76x2u 5-1:1.0: ASIC revision: 76120044
mt76x2u 5-1:1.0: ROM patch build: 20141115060606a
mt76x2u 5-1:1.0: Firmware Version: 0.0.00
usbcore: registered new interface driver mt76x2u
mt76x2u 5-1:1.0 wlxXXXXXXXXXXXX: renamed from wlan0
```

**Este é o sinal de que o driver foi carregado automaticamente.** Você não instalou nada.

### Passo 2: Confirmar que o adaptador é reconhecido

```bash
nmcli device status
```

Você deve ver `wlan1` (ou `wlx...`) listado com o status `disconnected`.

### Passo 3: Conectar-se ao Wi-Fi

```bash
# Escanear redes disponíveis
nmcli device wifi list

# Conectar-se ao seu SSID (substitua "MyLabWiFi")
sudo nmcli device wifi connect "MyLabWiFi" password "your-password"

# Verificar status da conexão
nmcli connection show --active
```

### Passo 4: Habilitar conexão automática na inicialização

Se o passo anterior foi bem-sucedido, o `nmcli` salva automaticamente o perfil de conexão. Ele se conectará automaticamente em cada inicialização subsequente.

Verifique se o perfil está salvo:

```bash
nmcli connection show
```

Veja seu SSID na lista — pronto. Desde conectar o USB até uma conexão Wi-Fi estável, **leva menos de dez minutos no total**.

---

## Isto sim é uma verdadeira arquitetura de rede para servidor IA

Com o AWUS036ACM, a configuração de rede do seu DGX Spark se torna uma **arquitetura de rede dupla** profissional:

{{< mermaid >}}
%%{init:{"theme":"dark","themeVariables":{"primaryColor":"#2d1f4e","primaryTextColor":"#e2d9f3","primaryBorderColor":"#7c3aed","lineColor":"#9d6dff","secondaryColor":"#1a1030","tertiaryColor":"#0e0818","background":"#0e0818","mainBkg":"#1e1040","nodeBorder":"#7c3aed","clusterBkg":"#150d2a","titleColor":"#c4b5fd","edgeLabelBackground":"#1a1030","attributeBackgroundColorEven":"#1e1040","attributeBackgroundColorOdd":"#150d2a"}}}%%
flowchart TD
    subgraph sub1["🌐 Camada de Rede"]
        direction LR
        A["⚡ 10GbE / ConnectX-7<br/>Treinamento de modelos · Transferência de dados"]
        B["📡 ALFA AWUS036ACM<br/>Gerenciamento SSH · Jupyter · Atualizações"]
    end

    C["🖥️ DGX Spark / GB10<br/>ARM64 | 128 GB | CPU 20 núcleos"]

    subgraph sub2["🎯 Casos de Uso"]
        D["🤖 Desenvolvedor IA<br/>Inferência + SSH em paralelo"]
        E["🔐 Laboratório de segurança<br/>Treinamento LLM + Testes de penetração"]
        F["🚀 Implantação na borda<br/>Rede de produção + Gerenciamento isolado"]
    end

    A -->|Dados de alta velocidade| C
    B -->|Link de gerenciamento| C
    C --> D
    C --> E
    C --> F
{{< /mermaid >}}

**Por que separar o tráfego?**

O treinamento de modelos de IA gera tráfego de rede massivo — download de pesos pré-treinados, sincronização de conjuntos de dados, comunicação de treinamento distribuído. Se você misturar isso com o gerenciamento SSH na mesma linha:

- As sessões SSH ficam lentas ou expiram
- A largura de banda de 10GbE é desperdiçada com tráfego de gerenciamento
- Se a conexão principal cair (ex.: durante um travamento de download de modelo), você nem consegue acessar remotamente para corrigir

Com a separação, **sua conexão de gerenciamento permanece estável independentemente da carga de trabalho do modelo**.

---

## Três cenários, um adaptador

### Cenário A: Desenvolvedor de IA
```
10GbE → Inferência de modelos, transferência de dados
ALFA ACM → SSH, Jupyter Notebook, atualizações do sistema
```

### Cenário B: Laboratório de pesquisa de segurança (apenas em redes próprias ou com autorização)
```
GB10 → Fine-tuning LLM em execução
Kali Linux VM → Passthrough USB ALFA ACM → Teste de penetração sem fio
```

### Cenário C: Implantação na borda (Fábrica / Armazém)
```
10GbE → Rede de produção
ALFA ACM + antenas de alto ganho → Wi-Fi de gerenciamento do escritório
```

---

## Perguntas frequentes

**P: O MT7612U do AWUS036ACM e o MT7925 integrado do GB10 não são ambos da MediaTek?**

R: Mesmo fabricante, arquitetura de driver completamente diferente. O MT7925 usa o driver `mt7925e`, um driver de interface PCIe mais recente que ainda está sendo refinado. O MT7612U usa o driver USB `mt76`, que amadureceu desde o Kernel 4.19 e é extremamente estável.

**P: Este adaptador funciona fora do DGX OS?**

R: Absolutamente. O driver MT7612U faz parte do kernel Linux principal — Ubuntu, Debian, Raspberry Pi OS, Kali Linux, Fedora, Arch Linux — qualquer coisa com Kernel 4.19 ou mais recente. Plug-and-play em todos.

---

## Outras placas de rede ALFA: resultados dos testes no GX10

Testamos no ASUS GX10 (Ubuntu 24.04 ARM64, kernel 6.17.0-1014-nvidia) as 9 placas de rede ALFA distribuídas pela Yopitek: todas usam drivers nativos do kernel, funcionam ao conectar e não precisam de DKMS. Os demais modelos GB10 (DGX Spark, MSI EdgeXpert, GIGABYTE AI TOP ATOM, ALTOS BrainSphere, HP ZGX Nano) usam o mesmo GB10 e a mesma família de kernel da NVIDIA, portanto espera-se o mesmo comportamento, mas não foram testados um a um.

| Modelo | Chip | Driver nativo | Injeção de pacotes (teste no GX10) | Uso indicado |
|------|------|----------|----------------------|----------|
| AWUS036ACM | MediaTek MT7612U | mt76x2u | ✅ 2.4G 63–83% / 5G 76% | Rede de gerenciamento, AP, testes de penetração |
| AWUS036ACHM | MediaTek MT7610U | mt76x0u | ⚠️ 2.4G 96–100% / 5G apenas broadcast | Rede de gerenciamento, AP |
| AWUS036ACH | Realtek RTL8812AU | rtw88_8812au | ✅ 100% nas duas bandas | Testes de penetração, recepção de longa distância |
| AWUS036ACS | Realtek RTL8811AU | rtw88_8821au | ✅ 2.4G 100% / 5G 96% | Testes de penetração, uso portátil |
| AWUS036EACS | Realtek RTL8821CU (com Bluetooth) | rtw88_8821cu | ✅ 100% nas duas bandas | Testes de penetração |
| AWUS036AX | Realtek RTL8832BU | rtw89_8852bu | ✅ 2.4G 96% | Conexão Wi-Fi 6, AP |
| AWUS036AXER | Realtek RTL8832BU | rtw89_8852bu | ✅ 2.4G 73% | Conexão Wi-Fi 6, AP, recepção em monitor |
| AWUS036AXM | MediaTek MT7921AUN | mt7921u | ❌ Falha | Apenas conexão, AP |
| AWUS036AXML | MediaTek MT7921AUN | mt7921u | ❌ Falha | Apenas conexão, AP (6GHz testado e funcional) |

Os AWUS036AXM / AXML falham na injeção de pacotes no kernel stock 6.17 (monitor, AP e WPA3 funcionam) e não são adequados para testes de penetração. A versão mínima do kernel em que cada driver entrou no mainline varia (ACM/ACHM 4.19, AXM/AXML 5.18, EACS 6.2, ACH/ACS 6.13, AX/AXER 6.17); apenas abaixo dessa versão são necessários drivers DKMS da comunidade. Dados completos em [Tabela de testes ARM64 das 9 placas de rede ALFA](/pt/blog/alfa-9-cards-arm64-gx10-ubuntu-matrix/).

---

## Resumo: Não importa qual GB10 você tenha, coloque-o online em 10 minutos

Quer você tenha comprado um NVIDIA DGX Spark, ASUS ASCENT GX10, MSI EdgeXpert, HP ZGX Nano, ALTOS BrainSphere GB10 F1 ou GIGABYTE AI TOP ATOM — estes servidores GB10 AI Edge são máquinas de desenvolvimento de IA fenomenais: 128 GB de memória unificada, CPU ARM de 20 núcleos, rede ConnectX-7 200GbE. Mas todos compartilham o mesmo chip Wi-Fi MediaTek MT7925, e todos podem tropeçar no mesmo primeiro passo.

A solução ALFA AWUS036ACM é quase absurdamente simples: **conecte, pronto.**

Mas essa simplicidade é exatamente como se parece a verdadeira produtividade de engenharia — você não deveria estar depurando drivers Wi-Fi. Você deveria estar treinando modelos.

Comparado a outras abordagens, a vantagem é clara:

| Abordagem | Tempo | Confiabilidade | Manutenção |
|------|------|--------|---------|
| Esperar a NVIDIA consertar o driver Wi-Fi | Desconhecido (meses?) | Incerto | Baixa |
| Comprar uma ponte Wi-Fi | 30 min de configuração | Média | Média |
| **ALFA AWUS036ACM** | **< 10 min** | **Máxima** | **Zero** |

Dez minutos, um adaptador USB, e seu servidor IA está realmente online.

---

> 📌 **ALFA AWUS036ACM: para compra ou orçamento, fale com a Yopitek** → [Página do produto Yopitek](/pt/products/alfa/awus036acm/)
>
> Yopitek Ltd é distribuidora autorizada ALFA Network em Taiwan
> Para pedidos ou dúvidas técnicas: sales@yupitek.com

---

{{< faq >}}


*Fontes: Notas de versão do NVIDIA DGX Spark, Fóruns de desenvolvedores NVIDIA, morrownr/USB-WiFi GitHub, Documentação ALFA Network, Documentação Linux Kernel Wireless*

## Referências

1. [Documentação oficial do NVIDIA DGX Spark](https://developer.nvidia.com/dgx-spark)
2. [NVIDIA Developer Forums](https://forums.developer.nvidia.com/)
3. [Projeto GitHub morrownr/USB-WiFi](https://github.com/morrownr/USB-WiFi)
4. [Linux Kernel Wireless Documentation](https://wireless.wiki.kernel.org/)
5. [Site oficial da ALFA Network](https://www.alfa.com.tw/)
