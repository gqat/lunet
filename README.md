<p align="center"><img src="docs/img/banner.svg" alt="Lunet, teclado split de 36 teclas" width="100%"></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="firmware"></a>
  <img src="https://img.shields.io/badge/KiCad-10-314cb0" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-e9c46a" alt="QMK e VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P-2a9d8f" alt="CERN-OHL-P">
</p>

**Lunet** é um teclado mecânico split 3x5+3 barato de montar em casa. Ele junta a ergonomia e o hotswap do [Corne v4](https://github.com/foostan/crkbd) com a economia do [Cheapino](https://github.com/tompi/cheapino): um único microcontrolador, um cabo de rede comum e **a mesma placa para as duas mãos**.

> [!WARNING]
> **Rev 1.0 ainda não foi fabricada.** O projeto passou em ERC, DRC e simulação da matriz, mas não existe protótipo físico. Se for o primeiro a montar, confira os componentes contra a placa antes de pedir em quantidade.

| Metade esquerda | Metade direita (a mesma placa, virada) |
|---|---|
| ![PCB esquerda](docs/img/pcb-esquerda.png) | ![PCB direita](docs/img/pcb-direita.png) |

## O que veio de cada um

| | Corne v4 | Cheapino v2 | **Lunet** |
|---|---|---|---|
| Teclas | 42 a 46 | 36 | **36** |
| Passo | 19,05 mm | 19 mm | **19,05 mm** |
| Microcontroladores | 2 (RP2040 na placa) | 1 (RP2040-Zero) | **1 (RP2040-Zero)** |
| Ligação | TRRS | RJ45 | **RJ45** |
| Placa | uma por lado | reversível | **reversível** |
| Hotswap | sim | opcional | **opcional** |
| Matriz remota | não precisa | duplex | **74HC138, um diodo por tecla** |
| Solda | montagem SMD | manual | **manual, tudo THT** (só o hotswap é SMD) |

**Por que um 74HC138?** Um cabo de rede tem 8 fios, e uma matriz comum de 18 teclas pede 9. O Cheapino resolve com matriz duplex, que depende da soma das quedas nos diodos para não criar teclas fantasma. No Lunet, 3 fios escolhem a coluna, 3 trazem as linhas e 2 alimentam o decodificador. São 8 fios, leitura convencional e um CI de poucos reais.

**Ergonomia:** stagger de 12 / 4,75 / 0 / 4,75 / 7 mm (do mindinho à coluna interna) e três teclas de polegar em arco de 12°.

## Quanto custa

Para **um teclado**, comprando tudo no varejo (dezembro de 2026, dólar PTAX a R$ 5,66):

| Item | R$ | |
|---|---:|---|
| 36 switches 5 pinos (kit 35 + kit 10) | 149,86 | pesquisado |
| Keycaps XDA PBT | 61,76 | pesquisado |
| RP2040-Zero | 34,44 | pesquisado |
| 2x RJ45 | 10,00 | pesquisado |
| 74HC138 | 3,60 | pesquisado |
| Diodos, resistores, capacitor, soquetes, cabo, parafusos | 37,00 | estimado |
| Fretes nacionais | 40,00 | estimado |
| **Subtotal no Brasil** | **336,66** | |
| 5 placas importadas, com frete e impostos | 156 a 249 | estimado |
| **Total** | **R$ 493 a R$ 586** | |

Opcionais: soquetes hotswap (~R$ 35) e case em PLA (~R$ 10 de filamento). O lote de 5 placas dá **dois teclados**, então montar com um amigo corta cerca de R$ 80 a R$ 125 de cada um. O maior peso é dos switches. Detalhes e fontes em [`docs/bom.csv`](docs/bom.csv).

## Montagem

Resumo; o passo a passo está em [`docs/montagem.md`](docs/montagem.md).

1. Peça as placas com [`hardware/fabrication/lunet-gerbers.zip`](hardware/fabrication): 2 camadas, 1,6 mm, 125,6 x 97,4 mm.
2. Solde diodos, soquetes e conectores.
3. **Esquerda:** RP2040-Zero e R1 a R3. **Direita:** 74HC138, C1 e os jumpers JP1 a JP3 fechados.
4. Grave o firmware, ligue as metades com um cabo de rede **direto** e digite.

> [!CAUTION]
> O RJ45 do Lunet **não é Ethernet**. Nunca o ligue em roteador, switch ou tomada de rede.

## Firmware

![Mapa de teclas](docs/img/keymap.svg)

QMK, com home row mods e suporte a VIA. O GitHub Actions compila os `.uf2` a cada mudança: baixe o artefato mais recente em [Actions](https://github.com/gqat/lunet/actions/workflows/firmware.yml). Para gravar, segure **BOOT** ao conectar o USB e copie o arquivo para o disco `RPI-RP2`.

Para usar o [VIA](https://usevia.app), grave a variante `via` e carregue [`firmware/lunet-via.json`](firmware/lunet-via.json) na aba *Design*.

Compilar localmente:

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `hardware/` | Projeto KiCad 10, Gerbers e a biblioteca de footprints |
| `firmware/` | Teclado QMK e teste da matriz |
| `case/` | STLs da bandeja e da placa de switches |
| `docs/` | Montagem, lista de materiais e [esquemático](docs/esquematico.pdf) |
| `tools/` | Scripts que geram tudo a partir de [`design.py`](tools/design.py) |

A biblioteca [`lunet.pretty`](hardware/lib/lunet.pretty) serve para outros teclados: switches MX reversíveis com hotswap (1u a 2u), Choc V1, gabaritos de keycap, RP2040-Zero e RJ45 reversível.

## Verificação

- ERC e DRC sem violações, com paridade entre esquemático e placa e nenhuma conexão pendente.
- Trilhas só a 0°, 45° ou 90°, com cantos chanfrados.
- O teste lê o netlist do KiCad, simula as duas metades, o cabo e o decodificador, e roda o `matrix.c` real em 82.252 combinações (todas as de 1 a 4 teclas), sem fantasma.

## Créditos e licença

Inspirado no [Corne](https://github.com/foostan/crkbd), de foostan, e no [Cheapino](https://github.com/tompi/cheapino), de tompi, de onde vem a ideia dos furos de RJ45 compartilhados entre as faces. Modelo 3D do switch: [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware sob [CERN-OHL-P v2](LICENSE). Firmware sob [GPL-2.0-or-later](firmware/LICENSE).
