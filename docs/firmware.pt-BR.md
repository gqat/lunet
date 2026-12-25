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

<p align="center"><img src="img/vial.png" alt="Como o teclado aparece no Vial (desenho feito a partir da definição que vai no firmware)" width="90%"><br><sub>Como o teclado aparece no Vial (desenho feito a partir da definição que vai no firmware)</sub></p>

## Teclas e camadas

![Mapa de teclas](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  H  J  K  L  ;  '
Shift  Z  X  C  V  B        |  N  M  ,  .  /  Shift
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
| Space | NAV | setas, Home/End, página acima e abaixo, mídia, mouse, copiar e colar |
| Enter | NUM | números na direita, símbolos na esquerda |
| Win | FUN | F1 a F12, display, autodiagnóstico, tipo de encoder e modo de gravação |

![Camadas NAV, NUM e FUN](img/layers.svg)

## Encoder

| Camada | Girar | Pressionar |
|---|---|---|
| Base | volume | mudo |
| NAV | rolagem da página | botão do meio do mouse |
| NUM | troca de aba | mudo |
| FUN | brilho da tela | mudo |

Existem dois tipos de EC11. Se o volume só mudar a cada dois cliques, escolha *30 (15 pulses)* no menu *Encoder* do VIA, segure **Win** e aperte **T**, ou mude `LUNET_ENCODER_30` para `1` no `config.h`.

## Display

<p align="center"><img src="img/display.gif" alt="Animações do display: gatinho dormindo, Caps Lock, camada NAV e F5" width="100%"></p>

Um gatinho dorme no display enquanto você digita. Ele acorda quando você:

- **ativa o Caps Lock:** ele mia e a seta do Caps Lock pula;
- **segura uma tecla de camada** (Space, Enter ou Win): cada camada tem a sua animação;
- **aperta de F1 a F12:** a tecla apertada aparece na tela.

Para mudar o que aparece em repouso, segure **Win** e aperte **G**: gatinho, lua ou display desligado. O menu *Display* do VIA também ajusta o brilho. A escolha fica salva no teclado. O display apaga depois de 5 minutos sem digitar (`LUNET_DISPLAY_TIMEOUT`, no `config.h`).

Os desenhos são texto puro em [`art.h`](../firmware/qmk/lunet/art.h), um caractere por pixel: dá para trocar pelo seu próprio bichinho.

## Autodiagnóstico

<p align="center"><img src="img/selftest.svg" alt="Autodiagnóstico no display: mapa dos contatos durante o teste e a peça a conferir" width="100%"></p>

Na primeira vez que o teclado liga com o display, aparece um mapa de todos os contatos. Aperte cada tecla uma vez e gire o encoder: cada contato se preenche. Quando você para, o display mostra o defeito e a peça a conferir, como `SW5 L / CHECK D5`, `RIGHT ROW2 / JP2` ou `SHORT LEFT / SW2 SW3`. É uma boa pista, não uma certeza: uma solda fria em qualquer ponto daquele caminho dá o mesmo sintoma.

O teste termina sozinho quando tudo funciona. Para sair antes, segure qualquer tecla por 2 segundos. Para repetir, segure **Win** e aperte **B**. Sem display, abra antes um editor de texto: o teclado digita o resultado.

## Compilar

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
