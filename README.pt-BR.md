<p align="center"><img src="docs/img/capa.png" alt="Lunet, teclado mecânico split de 44 teclas com encoder" width="100%"></p>

<p align="center">Teclado mecânico split de 44 teclas com encoder. Um microcontrolador, um cabo de rede e a mesma placa para as duas mãos.</p>

<p align="center"><a href="README.md">English</a> · <b>Português</b> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="Firmware"></a>
  <img src="https://img.shields.io/badge/KiCad-10-1b1d24" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-1b1d24" alt="QMK e VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-1b1d24" alt="CERN-OHL-P 2.0">
</p>

> [!IMPORTANT]
> **A rev 3.1 ainda não foi fabricada.** O projeto passou em ERC, DRC e simulação da matriz, mas não existe protótipo físico. As imagens são renders. Confira os componentes contra a placa antes de pedir em quantidade.

## Visão geral

| | |
|---|---|
| **Teclas** | 44: 3×6 mais 3 de polegar por mão, e 2 teclas internas na esquerda |
| **Encoder** | EC11 com botão na direita: volume e mudo de fábrica, configurável por camada |
| **Display** | OLED de 0,49" (64×32) acima do encoder: um gatinho que dorme enquanto você digita e acorda com o Caps Lock e as teclas de camada. Configurável e opcional |
| **Switches** | MX, passo de 19,05 mm, hotswap |
| **Controlador** | 1 RP2040-Zero, só na metade esquerda |
| **Ligação** | cabo de rede direto de 8 fios (RJ45) |
| **Placa** | reversível, 2 camadas, 134,1 × 100,2 mm |
| **Autodiagnóstico** | aperte cada tecla uma vez e o display diz qual peça conferir |
| **Firmware** | QMK, com suporte a VIA e uma variante para ABNT2 |
| **Case** | impresso em 3D, preso com 7 parafusos M2 por metade; 4 deles também prendem a placa superior |

<p align="center"><img src="docs/img/render-hero.jpg" alt="Lunet, teclado mecânico split de 44 teclas com encoder" width="100%"></p>

<p align="center"><img src="docs/img/render-use.gif" alt="Teclas sendo pressionadas e encoder girando" width="80%"></p>

## Projeto

O Lunet nasceu da comparação de 14 teclados split, com medidas tiradas dos arquivos publicados de cada um ou, quando não havia, do [Split Keyboard Compare](https://github.com/jhelvy/splitKbCompare). Cada decisão tem origem:

| Decisão | Referência |
|---|---|
| Contorno em degraus, cantos vivos e teclas internas extras | [Corne](https://github.com/foostan/crkbd) |
| Um controlador, RJ45 e placa reversível | [Cheapino](https://github.com/tompi/cheapino) |
| Stagger acentuado e placa justa às teclas | [Temper](https://github.com/raeedcho/temper), Cheapino |
| Encoder com botão | [Sofle](https://github.com/josefadamcik/SofleKeyboard) |
| Gabarito em papel para testar antes de montar | [Kyria](https://github.com/splitkb/kyria) |

| | Corne v4.1 | Cheapino v2 | **Lunet** |
|---|---|---|---|
| Teclas | 42 a 46 | 36 | **44 + encoder** |
| Stagger, do mindinho à coluna interna (mm) | 7,2 / 2,4 / 0 / 2,4 / 4,8 | 16,4 / 6,4 / 0 / 6,4 / 8,9 | **15 / 6 / 0 / 6 / 9** |
| Controladores | 2, soldados na placa | 1 | **1** |
| Ligação | TRRS | RJ45 | **RJ45** |
| Placa | uma por lado | reversível | **reversível** |
| Leitura da metade direita | controlador próprio | matriz duplex | **decodificador 74HC138, um diodo por tecla** |

**Por que um 74HC138?** Um cabo de rede tem 8 fios, e a metade direita precisa de 7 colunas de teclas, 3 linhas e o encoder. No Lunet, 3 fios escolhem a coluna, 3 trazem as linhas e 2 alimentam o decodificador. O encoder ocupa a oitava coluna, sem fio adicional. O display usa como SDA e SCL dois dos fios de seleção, nos intervalos entre as leituras: a ordem da varredura muda um fio por vez e nunca forma um comando I2C.

<p align="center"><img src="docs/img/render-explode.gif" alt="Vista explodida: teclas, switches, placa superior, PCB e base" width="80%"></p>

## Placa

| Face superior da metade esquerda | Face superior da metade direita |
|---|---|
| ![PCB, face F](docs/img/pcb-left.png) | ![PCB, face B](docs/img/pcb-right.png) |

- [Gerbers](hardware/fabrication/lunet-gerbers.zip): 2 camadas, 1,6 mm, máscara preta fosca
- [Esquemático em PDF](docs/schematic.pdf)
- [Gabarito 1:1 para imprimir](docs/layout-1-1.pdf)
- [Arquivos do case (STL)](case/stl)

## Montagem

1. Imprima o gabarito em tamanho real e teste a posição das mãos.
2. Peça as placas e reúna os componentes da [lista de materiais](docs/bom.csv).
3. Siga o [guia de montagem](docs/assembly.pt-BR.md). A ordem importa: o RP2040-Zero fica embaixo das teclas internas.
4. Grave o firmware e ligue as metades com um cabo **direto**.

> [!CAUTION]
> O RJ45 do Lunet **não é Ethernet**. Nunca o ligue em roteador, switch ou tomada de rede.

<details>
<summary><b>Custo estimado</b></summary>

Um teclado, no varejo brasileiro, em dezembro de 2026 (dólar a R$ 5,66):

| Item | R$ |
|---|---:|
| Switches, 2 kits | 149,86 |
| Keycaps XDA PBT | 61,76 |
| Soquetes hotswap | 41,00 |
| RP2040-Zero | 34,44 |
| Encoder e knob | 20,00 |
| Display OLED 0,49" | 30,00 |
| Conectores, semicondutores, proteção, cabo e parafusos | 66,00 |
| Filamento do case (~122 g) | 13,00 |
| Fretes nacionais | 40,00 |
| 5 placas, com frete e impostos | 177 a 283 |
| **Total** | **633 a 739** |

Cada teclado usa 2 placas: o lote de 5 atende a dois e sobra uma. A [lista de materiais](docs/bom.csv) separa o que foi pesquisado do que é estimativa.

</details>

## Firmware

![Mapa de teclas](docs/img/keymap.svg)

A coluna externa traz Tab, Ctrl e Shift na esquerda e `[`, `'` e Shift na direita. Com o sistema em ABNT2, `[`, `'` e `;` viram `´`, `~` e `ç`: a acentuação fica toda na camada base.

Cada compilação do [GitHub Actions](https://github.com/gqat/lunet/actions/workflows/firmware.yml) publica os arquivos `.uf2`. Para gravar, segure **BOOT** ao conectar o USB e copie o arquivo para o disco `RPI-RP2`.

| Variante | Para quem |
|---|---|
| `default` | computador em layout americano |
| `via` | a mesma, editável no [VIA](https://usevia.app) |
| `abnt2` | computador em Português (Brasil ABNT2): os símbolos da camada NUM e a `/` saem certos, e `"`, `'` e `;` ficam na coluna externa da NUM. Também editável no VIA |

Para entrar no modo de gravação pelo teclado, segure **Win + Q** por 2 segundos. Um toque rápido não faz nada.

**Encoder por camada**

| Camada | Girar | Pressionar |
|---|---|---|
| Base | volume | mudo |
| NAV | rolagem da página | botão do meio do mouse |
| NUM | troca de aba | mudo |
| FUN | brilho da tela | mudo |

Existem dois tipos de EC11. Se o volume só mudar a cada dois cliques, escolha *30 (15 pulses)* no menu *Encoder* do VIA, ou mude `LUNET_ENCODER_30` para `1` no `config.h`.

Para mudar qualquer tecla ou o encoder sem recompilar, grave a variante `via` ou `abnt2`, abra o [VIA](https://usevia.app) e carregue [`lunet-via.json`](firmware/lunet-via.json) na aba *Design*.

**Display**

<p align="center"><img src="docs/img/display.gif" alt="Animações do display: gatinho dormindo, Caps Lock, camada NAV e F5" width="100%"></p>

Um gatinho dorme no display enquanto você digita. Ele acorda quando você:

- **ativa o Caps Lock:** ele mia e a seta do Caps Lock pula;
- **segura uma tecla de camada** (Space, Enter ou Win): cada camada tem a sua animação;
- **aperta de F1 a F12:** a tecla apertada aparece na tela.

Para mudar o que aparece em repouso, segure **Win** e aperte **G**: gatinho, lua ou display desligado. Na variante `via`, o menu *Display* do VIA também ajusta o brilho. A escolha fica salva no teclado. O display apaga depois de 5 minutos sem digitar (`LUNET_DISPLAY_TIMEOUT`, no `config.h`).

**Autodiagnóstico**

<p align="center"><img src="docs/img/selftest.png" alt="Autodiagnóstico no display: mapa dos contatos durante o teste e a peça a conferir" width="70%"></p>

Na primeira vez que o teclado liga com o display, aparece um mapa de todos os contatos. Aperte cada tecla uma vez e gire o encoder: cada contato se preenche. Quando você para, o display mostra o que falta e a peça a conferir, como `SW5 L / CHECK D5`, `RIGHT ROW2 / JP2` ou `SHORT LEFT / SW2 SW3`. É uma boa pista, não uma certeza: uma solda fria em qualquer ponto daquele caminho dá o mesmo sintoma.

O teste termina sozinho quando tudo funciona. Para sair antes, segure qualquer tecla por 2 segundos. Para repetir, segure **Win** e aperte **B**. Sem display, abra antes um editor de texto: o teclado digita o resultado.

Os desenhos são texto puro em [`art.h`](firmware/qmk/lunet/art.h), um caractere por pixel: dá para trocar pelo seu próprio bichinho.

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

## Verificação

- ERC, DRC e paridade entre esquemático e placa sem violações e sem conexões pendentes.
- O teste lê o netlist do KiCad, simula as duas metades, o cabo e o decodificador e executa o `matrix.c` real: 195.626 leituras, com todas as combinações de 1 a 4 contatos, sem tecla fantasma e sem interferência entre a varredura e o display.
- O autodiagnóstico é conferido contra 32 defeitos de montagem simulados: cada um precisa apontar a peça certa.
- `tools/check_fit.py` procura, em cada metade, pads nus sob corpos metálicos e solda sob os switches, o que o DRC não enxerga numa placa compartilhada.
- O firmware é compilado a cada mudança.

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| [`hardware/`](hardware) | projeto KiCad 10, Gerbers e biblioteca de footprints |
| [`firmware/`](firmware) | teclado QMK, definição VIA e teste da matriz |
| [`case/`](case) | modelo paramétrico e STLs |
| [`docs/`](docs) | montagem, lista de materiais, esquemático e gabarito |
| [`tools/`](tools) | scripts que geram tudo a partir de [`design.py`](tools/design.py) |

A biblioteca [`lunet.pretty`](hardware/lib/lunet.pretty) pode ser usada em outros teclados: switches MX reversíveis com hotswap, Choc V1, gabaritos de keycap, encoder, display, RP2040-Zero e RJ45 reversível.

## Créditos e licença

Projeto de Gabriel Pereira. Inspirado no [Corne](https://github.com/foostan/crkbd), de foostan, e no [Cheapino](https://github.com/tompi/cheapino), de tompi, de onde vem a ideia dos furos de RJ45 compartilhados entre as faces. Modelo 3D do switch: [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware sob [CERN-OHL-P v2](LICENSE). Firmware sob [GPL-2.0-or-later](firmware/LICENSE).
