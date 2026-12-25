# Manual do firmware

[English](firmware.md) · **Português** · [简体中文](firmware.zh-CN.md)

## Gravar e remapear

Baixe o arquivo `.uf2` na [versão mais recente](https://github.com/gqat/lunet/releases/latest). Para gravar, segure **BOOT** ao conectar o USB e copie o arquivo para o disco `RPI-RP2`.

| Variante | Para |
|---|---|
| `default` | computador em layout americano, editável no [VIA](https://usevia.app) |
| `vial` | o mesmo, editável no [Vial](https://get.vial.today), que não pede arquivo extra |
| `abnt2` | computador em Português (Brasil ABNT2): os símbolos da camada NUM e a `/` saem certos, e `"`, `'` e `;` ficam na coluna externa da NUM. Editável no VIA |

Para entrar no modo de gravação pelo teclado, segure **Win + Q** por 2 segundos. Um toque rápido não faz nada.

Para mudar qualquer tecla ou o encoder sem recompilar, use a variante `vial` com o Vial. Nas outras duas, abra o [VIA](https://usevia.app) e carregue [`lunet-via.json`](../firmware/lunet-via.json) na aba *Design*.

## Mudar as teclas no Vial

Dá para planejar o seu mapa antes de o teclado ficar pronto:

![O Lunet aberto no Vial: as teclas em cima, as funções embaixo](img/vial.png)

1. Instale o [Vial](https://get.vial.today) e baixe [`vial.json`](../firmware/qmk/lunet/keymaps/vial/vial.json) e [`lunet.vil`](../firmware/lunet.vil).
2. Em **File → Load dummy JSON...**, abra o `vial.json`. Aparece o desenho do teclado, com o nome genérico *[Dummy Keyboard]*.
3. Em **File → Load saved layout...**, abra o `lunet.vil`. Aparecem as teclas de fábrica.
4. Clique numa tecla e escolha a nova função embaixo. Os números no alto são as camadas.
5. Gostou? **File → Save current layout...** guarda tudo num arquivo, pronto para carregar no teclado de verdade.

Com um Lunet de verdade e o firmware `vial`, os passos 2, 3 e 5 somem: ele aparece sozinho, e cada mudança vale na hora.

## Teclas e camadas

![Mapa de teclas](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  PrtSc  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  knob   H  J  K  L  ;  '
Shift  Z  X  C  V  B        |         N  M  ,  .  /  Shift
          Del  Space  Win   |  Alt  Enter  Backspace
```

A coluna externa traz Tab, Ctrl e Shift na esquerda e `[`, `'` e Shift na direita. Com o sistema em ABNT2, `[`, `'` e `;` viram `´`, `~` e `ç`: a acentuação fica toda na camada base.

**Home row mods.** Um toque em `A S D F` ou `J K L ;` digita a letra. Segurar vira modificador:

| Teclas | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| Segurando | Win | Alt | Ctrl | Shift |

Segure por 200 ms, ou segure e toque uma tecla da outra mão. Para uma tecla da mesma mão, espere os 200 ms antes. No meio da digitação rápida, Win, Alt e Ctrl saem como letra: pare cerca de 120 ms depois da última letra antes de segurar. O Shift não precisa de pausa.

**Camadas.** Segure uma tecla do polegar:

| Segurando | Camada | O que tem |
|---|---|---|
| Space | NAV | setas, Home/End, página acima e abaixo, mídia, mouse, copiar, colar e refazer |
| Enter | NUM | números na direita, símbolos na esquerda |
| Win | FUN | F1 a F12, teste das teclas, tipo de encoder e modo de gravação |

![Camadas NAV, NUM e FUN](img/layers.svg)

## Encoder

| Camada | Girar | Pressionar |
|---|---|---|
| Base | volume | mudo |
| NAV | rolagem da página | botão do meio do mouse |
| NUM | troca de aba | mudo |
| FUN | brilho da tela | mudo |

Existem dois tipos de EC11. Se o volume só mudar a cada dois cliques, escolha *30 (15 pulses)* no menu *Encoder* do VIA, segure **Win** e aperte **T**, ou mude `LUNET_ENCODER_30` para `1` no `config.h`.

## Testar as teclas

Abra um editor de texto, segure **Win** e aperte **B**. Aperte cada tecla uma vez, inclusive o Print Screen, e gire o botão para os dois lados. Depois segure qualquer tecla por 2 segundos: o teclado digita o que faltou e a peça a conferir, como `SW5 L - CHECK D5`. É uma boa pista, não uma certeza: uma solda fria em qualquer ponto daquele caminho dá o mesmo sintoma.

## Print Screen

A tecla acima do botão giratório não tem fio próprio: ela liga uma linha inteira ao GND, e o firmware reconhece o padrão. Enquanto ela está apertada, a fileira de baixo da direita, o polegar interno e o botão do encoder ficam como estavam.

## Compilar

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
