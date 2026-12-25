<p align="center"><img src="docs/img/capa.png" alt="Lunet, teclado mecânico split de 44 teclas com encoder" width="100%"></p>

<p align="center"><b>Um teclado split de 44 teclas com encoder e display, com um só microcontrolador e um cabo de rede.</b></p>

<p align="center">O autodiagnóstico diz qual peça conferir. Um fusível rearmável e proteção ESD protegem as linhas do cabo. Há uma variante para ABNT2.</p>

<p align="center"><a href="README.md">English</a> · <b>Português</b> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="Firmware"></a>
  <img src="https://img.shields.io/badge/KiCad-10-1b1d24" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-1b1d24" alt="QMK e VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-1b1d24" alt="CERN-OHL-P 2.0">
</p>

> [!IMPORTANT]
> **A rev 3.3 ainda não foi fabricada.** O projeto passou em ERC, DRC e simulação da matriz, mas não existe protótipo físico. As imagens são renders. Confira os componentes contra a placa antes de pedir em quantidade.

## Por que o Lunet

- **Ele diz o que está errado.** Aperte cada tecla uma vez: o display mostra a peça a conferir, ou o teclado digita.
- **Você solda o quanto quiser.** Peça as peças SMD e todos os diodos já montados, ou faça tudo à mão com diodos comuns.
- **Um controlador, um cabo comum.** Um só firmware para gravar, conector com trava, fusível e proteção ESD no cabo.
- **Experimente antes de comprar.** Imprima o [gabarito em papel](docs/layout-1-1.pdf) e ponha as mãos nele.
- **Nada escondido.** Cada peça tem um [motivo](docs/design-decisions.md) (em inglês), e cada mudança passa por testes que simulam as duas metades.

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

| | Corne v4.1 (Cherry) | Cheapino v2 | **Lunet** |
|---|---|---|---|
| Teclas | 42, até 46 | 36 | **44** |
| Encoder | opcional, até 4 | 1 | **1** |
| Display | OLED opcional em cada metade | nenhum na placa | **OLED 0,49" opcional na direita** |
| Stagger, do mindinho à coluna interna (mm) | 7,2 / 2,4 / 0 / 2,4 / 4,8 | 16,4 / 6,4 / 0 / 6,4 / 8,9 | **15 / 6 / 0 / 6 / 9** |
| Controladores | 2 RP2040, na placa | 1 RP2040-Zero | **1 RP2040-Zero** |
| Ligação | TRRS | RJ45 | **RJ45** |
| Placa | uma por lado | reversível | **reversível** |
| Leitura da metade direita | controlador próprio | matriz duplex | **decodificador 74HC138, um diodo por tecla** |
| Solda | projetado para montagem de fábrica (arquivos JLCPCB publicados); à mão só os encoders e o display opcionais | à mão: diodos (SMD ou de furo), módulo, encoder, RJ45, jumpers e switches ou soquetes | **você escolhe: todas as peças SMD, incluindo os diodos de tecla, na fábrica (arquivos JLCPCB publicados) ou à mão; módulo, encoder, RJ45, jumpers e soquetes ou switches à mão** |
| Proteção das linhas do cabo | nenhuma (o ESD fica no USB) | nenhuma na placa | **fusível rearmável e supressores ESD** |
| Achar erro de montagem | o guia de montagem não trata | apertar cada tecla no Vial | **autodiagnóstico diz a peça a conferir** |
| Remapear sem compilar | VIA e Vial | Vial | **VIA ou Vial** |

Os dados dos outros vêm do [repositório](https://github.com/foostan/crkbd), do [guia do v4](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md) e da [página de firmware](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md) do Corne, e do [repositório](https://github.com/tompi/cheapino) e do [guia do v2](https://tompi.github.io/cheapino/doc/buildguide_v2.html) do Cheapino, lidos em dezembro de 2026. Display, proteção e stagger foram lidos nos arquivos de placa do KiCad de cada um.

Escolha outro teclado se você não quer soldar SMD, quer um projeto já provado em uso (o Lunet ainda não tem protótipo), quer perfil baixo (o Corne tem uma [versão Choc](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)) ou precisa de teclado sem fio (o Lunet é só com fio).

**Por que um 74HC138?** Um cabo de rede tem 8 fios, e a metade direita precisa de 7 colunas de teclas, 3 linhas e o encoder. No Lunet, 3 fios escolhem a coluna, 3 trazem as linhas e 2 alimentam o decodificador. O encoder ocupa a oitava coluna, sem fio adicional. O display usa como SDA e SCL dois dos fios de seleção, nos intervalos entre as leituras: a ordem da varredura muda um fio por vez e nunca forma um comando I2C.

<p align="center"><img src="docs/img/render-explode.gif" alt="Vista explodida: teclas, switches, placa superior, PCB e base" width="80%"></p>

## Firmware

![Mapa de teclas](docs/img/keymap.svg)

A coluna externa traz Tab, Ctrl e Shift na esquerda e `[`, `'` e Shift na direita. Com o sistema em ABNT2, `[`, `'` e `;` viram `´`, `~` e `ç`: a acentuação fica toda na camada base.

**Home row mods.** Um toque em `A S D F` ou `J K L ;` digita a letra. Segurar vira modificador:

| Teclas | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| Segurando | Win | Alt | Ctrl | Shift |

Segure por 200 ms, ou segure e toque uma tecla da outra mão. Para uma tecla da mesma mão, espere os 200 ms antes. No meio da digitação rápida, Win, Alt e Ctrl saem como letra: faça uma pausa curta (120 ms) antes de segurar. O Shift não precisa de pausa.

**Camadas.** Segure uma tecla do polegar:

| Segurando | Camada | O que tem |
|---|---|---|
| Space | NAV | setas, Home/End, página acima e abaixo, mídia, mouse, copiar e colar |
| Enter | NUM | números na direita, símbolos na esquerda |
| Win | FUN | F1 a F12, display, autodiagnóstico, tipo de encoder e modo de gravação |

Baixe o arquivo `.uf2` na [versão mais recente](https://github.com/gqat/lunet/releases/latest). Para gravar, segure **BOOT** ao conectar o USB e copie o arquivo para o disco `RPI-RP2`.

| Variante | Para quem |
|---|---|
| `default` | computador em layout americano, editável no [VIA](https://usevia.app) |
| `vial` | a mesma, editável no [Vial](https://get.vial.today), que não pede arquivo extra |
| `abnt2` | computador em Português (Brasil ABNT2): os símbolos da camada NUM e a `/` saem certos, e `"`, `'` e `;` ficam na coluna externa da NUM. Editável no VIA |

Para entrar no modo de gravação pelo teclado, segure **Win + Q** por 2 segundos. Um toque rápido não faz nada.

**Encoder por camada**

| Camada | Girar | Pressionar |
|---|---|---|
| Base | volume | mudo |
| NAV | rolagem da página | botão do meio do mouse |
| NUM | troca de aba | mudo |
| FUN | brilho da tela | mudo |

Existem dois tipos de EC11. Se o volume só mudar a cada dois cliques, escolha *30 (15 pulses)* no menu *Encoder* do VIA, segure **Win** e aperte **T**, ou mude `LUNET_ENCODER_30` para `1` no `config.h`.

Para mudar qualquer tecla ou o encoder sem recompilar, use a variante `vial` com o Vial. Nas outras duas, abra o [VIA](https://usevia.app) e carregue [`lunet-via.json`](firmware/lunet-via.json) na aba *Design*.

<p align="center"><img src="docs/img/vial.png" alt="Como o teclado aparece no Vial (desenho feito a partir da definição que vai no firmware)" width="90%"><br><sub>Como o teclado aparece no Vial (desenho feito a partir da definição que vai no firmware)</sub></p>

**Display**

<p align="center"><img src="docs/img/display.gif" alt="Animações do display: gatinho dormindo, Caps Lock, camada NAV e F5" width="100%"></p>

Um gatinho dorme no display enquanto você digita. Ele acorda quando você:

- **ativa o Caps Lock:** ele mia e a seta do Caps Lock pula;
- **segura uma tecla de camada** (Space, Enter ou Win): cada camada tem a sua animação;
- **aperta de F1 a F12:** a tecla apertada aparece na tela.

Para mudar o que aparece em repouso, segure **Win** e aperte **G**: gatinho, lua ou display desligado. O menu *Display* do VIA também ajusta o brilho. A escolha fica salva no teclado. O display apaga depois de 5 minutos sem digitar (`LUNET_DISPLAY_TIMEOUT`, no `config.h`).

**Autodiagnóstico**

<p align="center"><img src="docs/img/selftest.png" alt="Autodiagnóstico no display: mapa dos contatos durante o teste e a peça a conferir" width="70%"></p>

Na primeira vez que o teclado liga com o display, aparece um mapa de todos os contatos. Aperte cada tecla uma vez e gire o encoder: cada contato se preenche. Quando você para, o display mostra o que falta e a peça a conferir, como `SW5 L / CHECK D5`, `RIGHT ROW2 / JP2` ou `SHORT LEFT / SW2 SW3`. É uma boa pista, não uma certeza: uma solda fria em qualquer ponto daquele caminho dá o mesmo sintoma.

O teste termina sozinho quando tudo funciona. Para sair antes, segure qualquer tecla por 2 segundos. Para repetir, segure **Win** e aperte **B**. Sem display, abra antes um editor de texto: o teclado digita o resultado.

Os desenhos são texto puro em [`art.h`](firmware/qmk/lunet/art.h), um caractere por pixel: dá para trocar pelo seu próprio bichinho.

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

## Placa

| Face superior da metade esquerda | Face superior da metade direita |
|---|---|
| ![PCB, face F](docs/img/pcb-left.png) | ![PCB, face B](docs/img/pcb-right.png) |

- [Gerbers](hardware/fabrication/lunet-gerbers.zip): 2 camadas, 1,6 mm, máscara preta fosca
- [Lista e posição das peças SMD](hardware/fabrication) de cada metade, para montagem de fábrica: peças já escolhidas, todas em uma face (ainda não testadas num pedido)
- Veja a placa no navegador, sem instalar nada: [kicanvas.org](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)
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

Preços do varejo brasileiro em dezembro de 2026, convertidos com o dólar a R$ 5,66. Um teclado:

| Item | R$ | US$ |
|---|---:|---:|
| Switches, 2 kits | 149,86 | 26,48 |
| Keycaps XDA PBT | 61,76 | 10,91 |
| Soquetes hotswap | 41,00 | 7,24 |
| RP2040-Zero | 34,44 | 6,08 |
| Encoder e knob | 20,00 | 3,53 |
| Display OLED 0,49" | 30,00 | 5,30 |
| Conectores, semicondutores, proteção, cabo e parafusos | 66,00 | 11,66 |
| Filamento do case (~122 g) | 13,00 | 2,30 |
| Fretes nacionais | 40,00 | 7,07 |
| 5 placas, com frete e impostos | 177 a 283 | 31 a 50 |
| **Total, um teclado** | **633 a 739** | **112 a 131** |
| **Por teclado, montando dois com o mesmo lote de placas** | **545 a 598** | **96 a 106** |

Cada teclado usa 2 das 5 placas: o lote atende a dois e sobra uma. O valor para dois divide as placas ao meio e conta todo o resto, fretes incluídos, uma vez por teclado. Tudo isso é para montagem à mão: a montagem na fábrica é um pedido para cada metade, com placas e taxas próprias. A [lista de materiais](docs/bom.csv) separa o que foi pesquisado do que é estimativa.

</details>

## Verificação

- ERC, DRC e paridade entre esquemático e placa sem violações e sem conexões pendentes.
- O teste lê o netlist do KiCad, simula as duas metades, o cabo e o decodificador e executa o `matrix.c` real: 195.630 leituras, com todas as combinações de 1 a 4 contatos, sem tecla fantasma e sem interferência entre a varredura e o display.
- O autodiagnóstico é conferido contra 33 defeitos de montagem simulados: cada um precisa apontar a peça certa.
- `tools/check_fit.py` procura, em cada metade, pads nus sob corpos metálicos, solda sob os switches e postes do case encostando em solda, o que o DRC não enxerga numa placa compartilhada.
- O GitHub repete essas verificações a cada mudança no hardware, e compila e testa o firmware a cada mudança nele.

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| [`hardware/`](hardware) | projeto KiCad 10, Gerbers e biblioteca de footprints |
| [`firmware/`](firmware) | teclado QMK, definição VIA e teste da matriz |
| [`case/`](case) | modelo paramétrico e STLs |
| [`docs/`](docs) | montagem, lista de materiais, esquemático e gabarito |
| [`CHANGELOG.md`](CHANGELOG.md) | o que mudou em cada versão (em inglês) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | como relatar uma montagem ou mudar o projeto (em inglês) |
| [`tools/`](tools) | scripts que geram tudo a partir de [`design.py`](tools/design.py) |

A biblioteca [`lunet.pretty`](hardware/lib/lunet.pretty) pode ser usada em outros teclados: switches MX reversíveis com hotswap, Choc V1, gabaritos de keycap, encoder, display, RP2040-Zero e RJ45 reversível.

## Créditos e licença

Projeto de Gabriel Pereira. Inspirado no [Corne](https://github.com/foostan/crkbd), de foostan, e no [Cheapino](https://github.com/tompi/cheapino), de tompi, de onde vem a ideia dos furos de RJ45 compartilhados entre as faces. Modelo 3D do switch: [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware sob [CERN-OHL-P v2](LICENSE). Firmware sob [GPL-2.0-or-later](firmware/LICENSE).
