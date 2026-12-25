# Lunet

Um teclado split de 45 teclas, com um botão giratório. Um só RP2040-Zero, na metade esquerda, comanda as duas metades por um cabo de rede.

Sem tela, sem bateria, sem luzinhas. Só digita.

[English](README.md) · **Português** · [简体中文](README.zh-CN.md)

![As duas metades do Lunet sobre um fundo cinza, ligadas por um cabo de rede amarelo](docs/img/hero.jpg)

> [!IMPORTANT]
> Ninguém montou um Lunet ainda. A revisão 4.0 passa nas verificações elétricas, mecânicas e de firmware, e as imagens desta página são renders dos arquivos CAD reais. Se você pedir as placas agora, vai montar as primeiras. [Conte como foi](https://github.com/gqat/lunet/issues/new?template=build-report.yml).

[Guia de montagem](docs/assembly.pt-BR.md) · [Gerbers](hardware/fabrication/lunet-gerbers.zip) · [Lista de peças](docs/bom.csv) · [Firmware](https://github.com/gqat/lunet/releases/latest) · [Case](case/stl) · [Esquemático](docs/schematic.pdf) · [Placa no navegador](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## Layout

![Vista de cima. Cada metade tem 140 mm de largura e 107 mm de profundidade. Da coluna externa à coluna interna do indicador, as teclas ficam 15, 15, 6, 0, 6 e 9 mm abaixo do dedo médio. Passo das teclas de 19,05 mm](docs/img/layout.jpg)

Cada metade mede 140 × 107 mm e tem três fileiras de seis teclas e três teclas de polegar. A esquerda tem mais duas teclas na parte de dentro, e a direita tem ali o Print Screen e o botão giratório. As colunas acompanham o comprimento dos dedos: a do dedo médio fica 15 mm acima da do mindinho.

Para sentir o layout antes de comprar qualquer coisa, imprima o [gabarito em papel](docs/layout-1-1.pdf) em 100% e ponha as mãos nele.

| | |
|---|---|
| Switches | MX, em soquetes hotswap, a 19,05 mm um do outro |
| Botão giratório | encoder EC11 que também aperta: volume e mudo, até você mudar. Até 14 mm de largura |
| Case | impresso em 3D, 7 parafusos M2 por metade. Calços opcionais de 10° inclinam as metades para fora, e um rebaixo recebe um anel tipo MagSafe de 56 mm, para prendê-las num suporte magnético de celular |
| Firmware | QMK, com VIA ou Vial |
| Custo | cerca de R$ 604 a 710 para um, soldado à mão, com switches e keycaps, a preços do varejo brasileiro em dezembro de 2026 ([detalhes](docs/assembly.pt-BR.md#custo-estimado)) |

![O Print Screen, o botão giratório e o cabo na metade direita](docs/img/corner.jpg)

Já houve um display em cima do botão. Depois de umas semanas ninguém olha mais para ele, então o melhor lugar ficou com uma tecla.

## Uma placa para as duas metades

![As duas faces da mesma placa: metade esquerda e metade direita](docs/img/boards.jpg)

A placa é reversível: virada, ela é a outra metade. Cinco placas, o pedido mínimo mais comum, fazem dois teclados e sobra uma.

Todas as peças SMD, incluindo os diodos das teclas, ficam numa face só, então uma fábrica pode montá-las. Também dá para soldar à mão, e os diodos das teclas podem ser os comuns, com terminais. Os [arquivos para a JLCPCB](hardware/fabrication) estão prontos, mas ainda não foram testados num pedido. Cada metade leva peças diferentes, então a montagem na fábrica são dois pedidos.

## Mapa de teclas

![Camada base. A palavra pequena na tecla é o que ela faz enquanto está segurada](docs/img/keymap.svg)

Um toque no `A` escreve A. Segurado, ele vira Win. As teclas de polegar abrem três camadas: setas e mouse, números e símbolos, e teclas F.

| Arquivo | Para um computador configurado em |
|---|---|
| `lunet_abnt2.uf2` | Português (Brasil ABNT2). Mude as teclas com o [VIA](https://usevia.app) |
| `lunet_vial.uf2` | layout US. Mude as teclas com o [Vial](https://get.vial.today) |
| `lunet_default.uf2` | layout US. Mude as teclas com o VIA |

O [manual do firmware](docs/firmware.pt-BR.md) explica as camadas, o botão giratório e o teste das teclas.

## Experimente sem ter um

![O Lunet aberto no Vial: as teclas em cima, as funções embaixo](docs/img/vial.png)

Este é o Lunet no Vial, e dá para abrir igual aí, sem teclado nenhum:

1. Instale o [Vial](https://get.vial.today) e baixe [`vial.json`](firmware/qmk/lunet/keymaps/vial/vial.json) e [`lunet.vil`](firmware/lunet.vil).
2. Em **File → Load dummy JSON...**, abra o `vial.json`. Aparece o desenho do teclado, com o nome genérico *[Dummy Keyboard]*.
3. Em **File → Load saved layout...**, abra o `lunet.vil`. Aparecem as teclas de fábrica.
4. Clique numa tecla e escolha a nova função embaixo. Os números no alto são as camadas.
5. Gostou? **File → Save current layout...** guarda tudo num arquivo, pronto para carregar no teclado de verdade.

Com um Lunet de verdade e o firmware `vial`, os passos 2, 3 e 5 somem: ele aparece sozinho, e cada mudança vale na hora.

## Montar um

![A metade esquerda desmontada: keycaps, switches, placa superior, PCB, controlador e case](docs/img/exploded.jpg)

1. Imprima o gabarito em papel e veja se o layout serve nas suas mãos.
2. Peça as placas e reúna as [peças](docs/bom.csv).
3. Imprima o [case](case/stl).
4. Siga o [guia de montagem](docs/assembly.pt-BR.md). A ordem importa: o controlador fica embaixo das duas teclas internas.
5. Copie o firmware para o controlador e ligue as metades com um cabo de rede direto, o tipo comum: os fios coloridos seguem a mesma ordem nos dois conectores.

> [!CAUTION]
> O conector é o mesmo da Ethernet, mas isto não é Ethernet. Nunca ligue uma metade em roteador, switch ou tomada de rede.

## Por que um cabo de rede

Porque ele resolve sem complicação. As alternativas foram levadas a sério:

| Cabo | A favor | Contra |
|---|---|---|
| **Rede (RJ45)** | 8 fios, trava no lugar, barato, fácil de soldar. Basta um decodificador na metade direita | conector grande, e parece Ethernet sem ser |
| **Fone de ouvido (TRRS)** | pequeno e comum em teclados split | 4 fios, então precisa de mais eletrônica na direita. Os contatos se tocam ao encaixar: plugar com o teclado ligado pode [queimar alguma coisa](https://docs.splitkb.com/hc/en-us/articles/360013290200) |
| **USB-C** | pequeno, bonito, e todo mundo tem um cabo | também precisa de mais eletrônica na direita, tem pinos a 0,5 mm e convida a plugar a metade errada num carregador |

Se a placa saísse só montada de fábrica, USB-C seria uma boa escolha. Para soldar em casa, o cabo de rede ganha. Ligue e desligue o cabo com o USB fora da tomada, por garantia.

## Lunet, Corne ou Cheapino

| | Corne v4.1 | Cheapino v2 | Lunet |
|---|---|---|---|
| Teclas | 42 a 46 | 36 | 45 |
| Dedo médio acima do mindinho | 7,2 mm | 16,4 mm | 15 mm |
| Controladores | 2 | 1 | 1 |
| Cabo | TRRS | RJ45 | RJ45, com fusível e proteção ESD |
| Versão de perfil baixo | sim | não | não |
| Montado e em uso | há anos | sim | ainda não |

Escolha um Corne se você quer algo já provado, de perfil baixo ou quase sem solda. O Lunet não tem versão sem fio. A [comparação completa](docs/comparison.pt-BR.md) traz as fontes, e as [decisões de projeto](docs/design-decisions.md) (em inglês) dizem por que cada peça está ali.

## Neste repositório

| | |
|---|---|
| [`hardware`](hardware) | projeto KiCad 10, Gerbers, arquivos de fábrica e uma [biblioteca de footprints](hardware/lib/lunet.pretty) que você pode reaproveitar |
| [`firmware`](firmware) | teclado QMK e seus testes, que simulam as duas metades, o cabo e mais de 30 defeitos de montagem |
| [`case`](case) | modelo paramétrico e arquivos STL |
| [`tools`](tools) | os scripts que geram a placa, o case e estas imagens a partir do [`design.py`](tools/design.py) |

O que mudou em cada versão está no [changelog](CHANGELOG.md) (em inglês). Para ajudar, leia [como contribuir](CONTRIBUTING.md) (em inglês).

## Créditos

Projeto de Gabriel Pereira. O contorno e as teclas internas vêm do [Corne](https://github.com/foostan/crkbd), de foostan. O controlador único, o cabo de rede e os furos do conector compartilhados pelas duas faces vêm do [Cheapino](https://github.com/tompi/cheapino), de tompi. O modelo do switch nos renders é do [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware: [CERN-OHL-P v2](LICENSE). Firmware: [GPL-2.0-or-later](firmware/LICENSE).
