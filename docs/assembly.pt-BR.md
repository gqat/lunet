# Montagem

As duas metades usam a **mesma placa**. Na esquerda, a face de cima é a `F` (jumpers com o texto *RIGHT ONLY*). Na direita, vire a placa: a face de cima é a `B` (74HC138 e contorno do RP2040-Zero).

![As duas faces da mesma placa: metade esquerda e metade direita](img/boards.jpg)

![A metade esquerda desmontada: keycaps, switches, placa de switches, PCB, controlador e case](img/exploded.jpg)

## O que vai em cada metade

| Peça | Esquerda | Direita |
|---|:---:|:---:|
| D1 a D21, SW1 a SW21, J1 | sim | sim |
| D22, D23, R1 a R3 (10k), C1 (100 nF) | sim | sim |
| D24 (botão do encoder) | **não** | sim |
| F1 (fusível rearmável de 200 mA), D25 e D26 (SRV05-4) | sim | sim |
| SW22 e SW23 (duas teclas internas; podem ficar vazias) | sim | **não** |
| U1 (RP2040-Zero) | sim | **não** |
| ENC1 (encoder EC11) | **não** | sim |
| DS1 (display OLED, opcional) | **não** | sim |
| U2 (74HC138D), C2 (10 µF) | **não** | sim |
| JP1 a JP3 | **abertos** | **fechados com solda** |

O F1 é obrigatório: a alimentação do cabo passa por ele. D25 e D26 protegem as linhas do cabo contra descarga estática; o teclado funciona sem eles.

## Antes de pedir as peças

- **Ferramentas:** ferro de solda de ponta fina, solda, fluxo, pinça, alicate de corte rente, lima chata pequena, multímetro, fita Kapton e chave PH0 com haste de até 3 mm de largura.
- **Encaixe do USB:** imprima `lunet_test_usb.stl` (2 g) e teste o seu cabo antes de imprimir o case inteiro.
- **Teste o tamanho no papel:** imprima [`layout-1-1.pdf`](layout-1-1.pdf) em 100% e confira a régua de 100 mm.
- **RJ45:** 8P8C, 90°, THT, padrão Amphenol 54602 / Ninigi GE: duas fileiras de 4 pinos a 2,54 mm e dois pinos-guia de 3,2 mm de diâmetro, com 11,43 mm entre centros. Modelos com LED não servem. Prefira o de plástico, sem blindagem.
- **Switches:** 5 pinos.
- **RP2040-Zero:** versão sem pinos soldados.
- **Encoder:** EC11 com botão, 5 pinos, eixo de 15 mm. Servem os de 20 cliques/20 pulsos e os de 30 cliques/15 pulsos; o segundo precisa de um ajuste (veja o README).
- **Display (opcional):** OLED de 0,49", 64x32, I2C, SSD1306 ou SSD1315, com 4 pinos a 2,54 mm e placa de até 14,9 x 16,6 mm. **Confira a ordem dos pinos: GND, VCC, SCL, SDA.** Há módulos com GND e VCC trocados, e ligá-los direto queima o display.

## Passo a passo

1. **SMD.** Tudo na face `B`. Nas duas metades: D22, D23, R1 a R3, C1, F1, D25 e D26. Só na direita: D24, U2 e C2. Toda peça tem o nome na placa. **Confira o lado:** a faixa (catodo) de D22 a D24 fica na ponta fechada do contorno branco, e o pino 1 de U2, D25 e D26 fica na marca. D25 ou D26 ao contrário põe o 3V3 em curto com o GND.
   **Para receber essas peças já soldadas de fábrica:** a pasta [`hardware/fabrication/`](../hardware/fabrication) tem, para cada metade, a lista de peças (`lunet-bom-*.csv`) e o arquivo de posição (`lunet-cpl-*.csv`), nas colunas que a JLCPCB usa. As peças já estão escolhidas (códigos LCSC) e ficam todas em uma face, a `B` (*Bottom*), incluindo os diodos de tecla D1 a D21: pule o passo 4. Cada metade é um pedido separado. Os arquivos ainda não foram usados num pedido, então confira na prévia a posição e a rotação de cada peça, principalmente U2, D25 e D26.
2. **Direita:** feche JP1, JP2 e JP3 com uma gota de solda.
3. **Soquetes hotswap** na face de baixo, dentro do contorno branco. SW22 e SW23 não têm contorno: ali o soquete cobre os dois furos de 3 mm e deixa livre o furo central de 4 mm. SW22 e SW23 só aceitam soquete; nas outras teclas ele é opcional e o switch pode ser soldado direto.
4. **Diodos D1 a D21.** Cada posição leva um diodo, de um dos dois tipos: 1N4148 de terminais, na face de cima, ou 1N4148W (SMD), na face `B`. A faixa do diodo (catodo) fica junto à barra branca, do lado do pad **quadrado**.
5. **Solde o J1 (RJ45)** em cima, nas duas metades, com a abertura para fora, e faça o [teste com multímetro](#teste-com-multímetro). Faça agora: depois o controlador esconde os contatos.
6. **Esquerda, RP2040-Zero:** fica **embaixo** da placa, sob SW22 e SW23, com o USB virado para a borda de cima e a **face dos componentes (conector USB, botões BOOT e RESET) virada para fora da placa**, para o fundo do case. O lado liso do módulo fica voltado para a placa. Olhando a placa por baixo, com a borda de cima longe de você, o pino 5V do módulo fica em cima à esquerda e o GP0 em cima à direita.
   1. Solde antes os soquetes de SW22 e SW23 e teste: com um switch encaixado, o multímetro apita entre os dois contatos só enquanto você aperta. Depois o módulo cobre os dois.
   2. Solde no módulo duas barras de pinos 1x9 (laterais) e uma 1x2 (GP9 e GP10, na borda oposta ao USB). **O lado curto do pino (3 mm) vai no módulo.** O lado longo atravessa a placa e é aparado. Se inverter, os pinos sobram abaixo do módulo e passam dos 7,6 mm livres do case. O plástico da barra fica entre o módulo e a placa e serve de espaçador. **Nunca monte o módulo rente à placa:** mesmo com o espaçador, sobra só cerca de 0,7 mm entre ele e os soquetes. **Lixe 0,6 mm do plástico junto aos pinos GP2 a GP6, no lado voltado para o meio do módulo:** o soquete da SW22 precisa desse espaço (0,55 mm pelos desenhos). Antes de soldar, a barra precisa assentar plana na placa. Não é preciso se a SW22 ficar vazia e sem soquete.
   3. **Confira antes de soldar na placa:** o pino 5V do módulo está sobre o pad **quadrado**, o GP0 está sobre o pad marcado **GP0**, e você enxerga os botões BOOT e RESET. A placa traz as marcas `5V`, `GND`, `3V3`, `GP0`, `USB` e `PARTS FACE OUT` (componentes para fora).
   4. Solde e corte rente os pinos que passarem para a face de cima, onde ficam as teclas.
7. **Direita, encoder:** ponha um pedaço de fita isolante (Kapton) sob o corpo e solde em cima, incluindo as duas abas laterais.
   **Display:** solde um soquete fêmea 1x4 de 8,5 mm na fileira de quatro furos perto da borda de cima, e uma barra de pinos 1x4 atrás do módulo. O GND vai no pad quadrado: encaixar o módulo ao contrário queima o display. Encaixe o módulo depois da placa superior. A altura é proposital: rente à placa, o knob taparia a tela. O teclado funciona sem ele.
8. **Switches e três parafusos, antes do case.** Três parafusos M2 x 8 passam pelos furos da placa superior perto das colunas do médio e do indicador, e as cabeças apoiam na PCB, por baixo da placa superior. Com os switches vizinhos no lugar, uma cabeça de 3,8 a 4 mm não passa mais: dois corpos de switch (15,6 mm) deixam só 3,45 mm entre si. Siga esta ordem:
   1. Ponha a placa superior sobre a PCB e encaixe SW1, SW6, SW13 e SW18, nos cantos. Isso segura a placa na posição.
   2. Coloque os três parafusos M2 x 8 nos furos deles.
   3. Encaixe os outros switches. Segure cada soquete por baixo com o dedo: apertar sem apoio pode arrancar o soquete. Sem soquetes, solde os switches agora. Não apoie o conjunto nas pontas dos parafusos.
9. **Case:** desça o conjunto na base, guiando as três pontas para dentro dos postes. Aperte os M2 x 8 com uma chave de ponta e haste de até 3 mm de largura (uma PH0, por exemplo). Nos outros quatro furos (dois no mindinho, um entre as duas primeiras teclas do polegar e um ao lado do RJ45), ponha uma `lunet_clamp` com a aba para cima e um parafuso M2 x 12: ela impede a placa superior de subir.
10. **Keycaps e knob.** Na esquerda, SW1 a SW21 entram girados 180° em relação à direita. Isso é normal.

## Case impresso em 3D

| Arquivo | O que é | Quantidade |
|---|---|:---:|
| `lunet_base_left.stl`, `lunet_base_right.stl` | base com sete postes para M2 | 1 de cada |
| `lunet_plate_left.stl`, `lunet_plate_right.stl` | placa superior dos switches, 1,5 mm; a direita tem a moldura do display | 1 de cada |
| `lunet_clamp.stl` | bucha que segura a placa superior; imprima com a aba na mesa | 8 |
| `lunet_test_usb.stl` | canto do USB do case esquerdo, para testar o cabo antes | 1 |
| `lunet_wedge10_left.stl`, `lunet_wedge10_right.stl` | cunha de 10°, opcional | 1 de cada |

Camada de 0,2 mm, 4 perímetros. Os furos dos postes têm 1,7 mm e o parafuso abre a própria rosca. A base tem rebaixo para quatro pés de 8 mm e para um anel MagSafe de 56 mm.

## Teste com multímetro

Em continuidade, antes de soldar o RP2040-Zero:

- 3V3 e GND **não** podem apitar entre si, em nenhuma das metades.
- Com o cabo ligado, GND e 3V3 de uma metade apitam com os da outra.

Use cabo **direto** (as duas pontas com a mesma ordem de cores). Cabo crossover não funciona.

## Primeira vez que liga

1. Grave o firmware: segure **BOOT** ao conectar o USB e copie o `.uf2` para o disco `RPI-RP2`. O botão BOOT fica acessível pela fenda embaixo do case esquerdo.
2. Tire o USB, ligue as duas metades e conecte o USB de novo. Conecte o cabo de rede sempre com o USB desligado.
3. O autodiagnóstico aparece no display. Aperte cada tecla uma vez e gire o encoder para os dois lados. Se faltar algo, o display diz a peça. Sem display, abra um editor de texto, aperte **Win + B**, faça o mesmo e segure qualquer tecla por 2 segundos: o teclado digita o resultado.

## Problemas comuns

| Sintoma | Causa provável |
|---|---|
| **Qualquer tecla ou metade que não responde** | **Rode o autodiagnóstico (Win + B): ele aponta a peça** |
| Uma tecla não responde | Diodo invertido ou solda fria no switch |
| Uma linha inteira da direita não responde | JP1, JP2 ou JP3 aberto |
| Metade direita morta | Cabo crossover, 74HC138 invertido ou solda fria no F1 |
| Metade direita com a ordem das colunas trocada | Solda fria nos pinos 1 a 3 do 74HC138 |
| O encoder só responde a cada dois cliques | É do tipo de 30 cliques: mude `LUNET_ENCODER_30` para `1`, ou troque no VIA |
| O encoder gira ao contrário | Troque `LUNET_ENCODER_CW` para `0` em `config.h` |
| O display não acende | Ordem dos pinos do módulo, ou endereço diferente de `0x3C` (acrescente `#define OLED_DISPLAY_ADDRESS 0x3D` ao `config.h`) |
| O display mostra a imagem de cabeça para baixo | Use `OLED_ROTATION_180` em `LUNET_OLED_ROTATION`, no `config.h` |
| O encoder não gira, mas o botão funciona | D22 ou D23 invertido na direita |

## Custo estimado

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

Cada teclado usa 2 das 5 placas: o lote atende a dois e sobra uma. O valor para dois divide as placas ao meio e conta todo o resto, fretes incluídos, uma vez por teclado. Tudo isso é para montagem à mão: a montagem na fábrica é um pedido para cada metade, com placas e taxas próprias. A [lista de materiais](bom.csv) separa o que foi pesquisado do que é estimativa.
