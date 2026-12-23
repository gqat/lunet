# Montagem

As duas metades usam a **mesma placa**. Na esquerda, a face de cima é a `F` (jumpers com o texto *RIGHT ONLY*). Na direita, vire a placa: a face de cima é a `B` (74HC138 e contorno do RP2040-Zero).

## O que vai em cada metade

| Peça | Esquerda | Direita |
|---|:---:|:---:|
| D1 a D21, SW1 a SW21, J1 | sim | sim |
| D22 a D24, R1 a R3 (10k) | sim | sim |
| F1 (fusível rearmável de 200 mA), D25 e D26 (SRV05-4) | sim | sim |
| SW22 e SW23 (duas teclas internas) | sim | **não** |
| U1 (RP2040-Zero) | sim | **não** |
| ENC1 (encoder EC11) | **não** | sim |
| DS1 (display OLED, opcional) | **não** | sim |
| U2 (74HC138D), C1 (100 nF), C2 (10 µF) | **não** | sim |
| JP1 a JP3 | **abertos** | **fechados com solda** |

O F1 é obrigatório: a alimentação do cabo passa por ele. D25 e D26 protegem as linhas do cabo contra descarga estática; o teclado funciona sem eles.

## Antes de pedir as peças

- **Encaixe do USB:** imprima `lunet_test_usb.stl` (2 g) e teste o seu cabo antes de imprimir o case inteiro.

- **Teste o tamanho no papel:** imprima [`layout-1-1.pdf`](layout-1-1.pdf) em 100% e confira a régua de 100 mm.
- **RJ45:** 8P8C, 90°, THT, padrão Amphenol 54602 / Ninigi GE: duas fileiras de 4 pinos a 2,54 mm e dois pinos-guia de 3,2 mm de diâmetro, com 11,43 mm entre centros. Modelos com LED não servem. Prefira o de plástico, sem blindagem.
- **Switches:** 5 pinos.
- **RP2040-Zero:** versão sem pinos soldados.
- **Encoder:** EC11 com botão, 5 pinos, eixo de 15 mm. Servem os de 20 cliques/20 pulsos e os de 30 cliques/15 pulsos; o segundo precisa de um ajuste (veja o README).
- **Display (opcional):** OLED de 0,49", 64x32, I2C, SSD1306 ou SSD1315, com 4 pinos a 2,54 mm e placa de até 14,9 x 16,6 mm. **Confira a ordem dos pinos: GND, VCC, SCL, SDA.** Há módulos com GND e VCC trocados, e ligá-los direto queima o display.

## Passo a passo

1. **SMD.** Nas duas metades: D22 a D24 (face `F`); R1 a R3, F1, D25 e D26 (face `B`). Só na direita: U2, C1 e C2 (face `B`). Toda peça tem o nome na placa. O U2 tem o pino 1 marcado.
2. **Direita:** feche JP1, JP2 e JP3 com uma gota de solda.
3. **Soquetes hotswap** na face de baixo, dentro do contorno branco. SW22 e SW23 só aceitam soquete; nas outras teclas ele é opcional e o switch pode ser soldado direto.
4. **Diodos D1 a D21** em cima. A faixa preta do diodo (catodo) fica junto à barra branca, no pad **quadrado**.
5. **Solde o J1 (RJ45)** em cima, nas duas metades, com a abertura para fora, e faça o [teste com multímetro](#teste-com-multímetro). Faça agora: depois o controlador esconde os contatos.
6. **Esquerda, RP2040-Zero:** fica **embaixo** da placa, sob SW22 e SW23, com o USB na borda de cima.
   1. Solde e teste antes os soquetes de SW22 e SW23: depois o módulo cobre os dois.
   2. Solde no módulo duas barras de pinos 1x9 (laterais) e uma 1x2 (GP9 e GP10, na borda oposta ao USB), e depois tudo na placa; o plástico da barra serve de espaçador. **Nunca monte o módulo rente à placa:** com o espaçador, sobra cerca de 0,7 mm entre ele e os soquetes.
   3. Corte rente os pinos que passarem para a face de cima, onde ficam as teclas.
7. **Direita, encoder:** ponha um pedaço de fita isolante (Kapton) sob o corpo e solde em cima, incluindo as duas abas laterais.
   **Display:** solde na placa um soquete fêmea 1x4 de 8,5 mm, com o GND no pad quadrado, e no módulo uma barra de pinos 1x4. Encaixe o módulo depois da placa superior. A altura é proposital: rente à placa, o knob taparia a tela. O teclado funciona sem ele.
8. **Switches, antes do case:** ponha a placa superior sobre o PCB e encaixe os switches, segurando cada soquete por baixo com o dedo. Apertar sem apoio pode arrancar o soquete.
9. **Case:** desça o conjunto na base. Prenda três parafusos M2 x 8 pelos furos da placa superior perto das colunas do médio e do indicador. Nos outros quatro furos (dois no mindinho, um entre as duas primeiras teclas do polegar e um ao lado do RJ45), ponha uma `lunet_clamp` com a aba para cima e um parafuso M2 x 12: ela impede a placa superior de subir.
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
3. O autodiagnóstico aparece no display. Aperte cada tecla uma vez e gire o encoder para os dois lados. Se faltar algo, o display diz a peça.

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
| O display não acende | Ordem dos pinos do módulo, ou endereço diferente de `0x3C` (mude `OLED_DISPLAY_ADDRESS`) |
| O display mostra a imagem invertida | Use `OLED_ROTATION_180` em `LUNET_OLED_ROTATION`, no `config.h` |
| O encoder não gira, mas o botão funciona | D22 ou D23 invertido na direita |
