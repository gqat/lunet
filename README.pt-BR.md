# Lunet

Um teclado split de 44 teclas, com um botão giratório e um display pequeno. Um só RP2040-Zero, na metade esquerda, comanda as duas metades por um cabo de rede.

[English](README.md) · **Português** · [简体中文](README.zh-CN.md)

![As duas metades do Lunet sobre um fundo cinza, ligadas por um cabo de rede amarelo](docs/img/hero.jpg)

> [!IMPORTANT]
> Ninguém montou um Lunet ainda. A revisão 3.3 passa nas verificações elétricas, mecânicas e de firmware, e as imagens desta página são renders dos arquivos CAD reais. Se você pedir as placas agora, vai montar as primeiras. [Conte como foi](https://github.com/gqat/lunet/issues/new?template=build-report.yml).

[Guia de montagem](docs/assembly.pt-BR.md) · [Gerbers](hardware/fabrication/lunet-gerbers.zip) · [Lista de peças](docs/bom.csv) · [Firmware](https://github.com/gqat/lunet/releases/latest) · [Case](case/stl) · [Esquemático](docs/schematic.pdf) · [Placa no navegador](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## Layout

![Vista de cima. Cada metade tem 140 mm de largura e 107 mm de profundidade. Da coluna externa à coluna interna do indicador, as teclas ficam 15, 15, 6, 0, 6 e 9 mm abaixo do dedo médio. Passo das teclas de 19,05 mm](docs/img/layout.jpg)

Cada metade mede 140 × 107 mm e tem três fileiras de seis teclas e três teclas de polegar. A esquerda tem mais duas teclas na parte de dentro, e a direita tem ali o botão giratório e o display. As colunas acompanham o comprimento dos dedos: a do dedo médio fica 15 mm acima da do mindinho.

Para sentir o layout antes de comprar qualquer coisa, imprima o [gabarito em papel](docs/layout-1-1.pdf) em 100% e ponha as mãos nele.

| | |
|---|---|
| Switches | MX, em soquetes hotswap, a 19,05 mm um do outro |
| Display | OLED de 0,49", 64 × 32. Opcional |
| Botão giratório | encoder EC11 que também aperta |
| Case | impresso em 3D, 7 parafusos M2 por metade. Calços opcionais de 10° inclinam as metades para fora, e um rebaixo recebe um anel tipo MagSafe de 56 mm, para prendê-las num suporte magnético de celular |
| Firmware | QMK, com VIA ou Vial |
| Custo | cerca de R$ 633 a 739 para um, soldado à mão, com switches e keycaps, a preços do varejo brasileiro em dezembro de 2026 ([detalhes](docs/assembly.pt-BR.md#custo-estimado)) |

![O display, o botão giratório e o cabo na metade direita](docs/img/corner.jpg)

O display mostra um gato que dorme enquanto você digita. Ele acorda com o Caps Lock e com as teclas de camada.

## Achar uma solda ruim

![O display mostra RIGHT ROW3, JP3, e uma linha leva ao jumper JP3 na placa](docs/img/selftest.svg)

O teste começa na primeira vez que você conecta um teclado com display. Aperte cada tecla uma vez e gire o botão. Se faltar algo, o display diz qual peça conferir. Sem display, o teclado digita a resposta num editor de texto: abra um, segure Win e toque em B. Uma solda fria em outro ponto do mesmo caminho dá o mesmo sintoma, então trate como uma pista forte.

O JP3 é um jumper de solda: dois contatos que você une com um pingo de solda. Os três jumpers ligam as fileiras de teclas ao cabo. Una-os na metade direita, em que eles ficam na face de baixo, e deixe-os abertos na esquerda.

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

O [manual do firmware](docs/firmware.pt-BR.md) explica as camadas, o botão giratório, o display e o autodiagnóstico.

## Montar um

![A metade esquerda desmontada: keycaps, switches, placa superior, PCB, controlador e case](docs/img/exploded.jpg)

1. Imprima o gabarito em papel e veja se o layout serve nas suas mãos.
2. Peça as placas e reúna as [peças](docs/bom.csv).
3. Imprima o [case](case/stl).
4. Siga o [guia de montagem](docs/assembly.pt-BR.md). A ordem importa: o controlador fica embaixo das duas teclas internas.
5. Copie o firmware para o controlador e ligue as metades com um cabo de rede direto, o tipo comum: os fios coloridos seguem a mesma ordem nos dois conectores.

> [!CAUTION]
> O conector é o mesmo da Ethernet, mas isto não é Ethernet. Nunca ligue uma metade em roteador, switch ou tomada de rede.

## Lunet, Corne ou Cheapino

| | Corne v4.1 | Cheapino v2 | Lunet |
|---|---|---|---|
| Teclas | 42 a 46 | 36 | 44 |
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
| [`firmware`](firmware) | teclado QMK e seus testes, que simulam as duas metades, o cabo e 33 defeitos de montagem |
| [`case`](case) | modelo paramétrico e arquivos STL |
| [`tools`](tools) | os scripts que geram a placa, o case e estas imagens a partir do [`design.py`](tools/design.py) |

O que mudou em cada versão está no [changelog](CHANGELOG.md) (em inglês). Para ajudar, leia [como contribuir](CONTRIBUTING.md) (em inglês).

## Créditos

Projeto de Gabriel Pereira. O contorno e as teclas internas vêm do [Corne](https://github.com/foostan/crkbd), de foostan. O controlador único, o cabo de rede e os furos do conector compartilhados pelas duas faces vêm do [Cheapino](https://github.com/tompi/cheapino), de tompi. O modelo do switch nos renders é do [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware: [CERN-OHL-P v2](LICENSE). Firmware: [GPL-2.0-or-later](firmware/LICENSE).
