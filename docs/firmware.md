# Firmware manual

**English** · [Português](firmware.pt-BR.md) · [简体中文](firmware.zh-CN.md)

## Install and remap

Download the `.uf2` file from the [latest release](https://github.com/gqat/lunet/releases/latest). To flash, hold **BOOT** while plugging in the USB cable and copy the file onto the `RPI-RP2` drive.

| Variant | For |
|---|---|
| `default` | computer set to a US layout, editable in [VIA](https://usevia.app) |
| `vial` | the same, editable in [Vial](https://get.vial.today), which needs no extra file |
| `abnt2` | computer set to Portuguese (Brazil ABNT2): the NUM symbols and `/` come out right, and `"`, `'`, and `;` move to the outer column of NUM. Editable in VIA |

To enter the bootloader from the keyboard, hold **Win + Q** for 2 seconds. A quick tap does nothing.

To remap any key or the encoder without recompiling, use the `vial` variant with Vial. With the other two, open [VIA](https://usevia.app), and load [`lunet-via.json`](../firmware/lunet-via.json) in the *Design* tab.

<p align="center"><img src="img/vial.png" alt="How the keyboard appears in Vial (drawn from the definition in the firmware)" width="90%"><br><sub>How the keyboard appears in Vial (drawn from the definition in the firmware)</sub></p>

## Keys and layers

![Keymap](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  H  J  K  L  ;  '
Shift  Z  X  C  V  B        |  N  M  ,  .  /  Shift
          Del  Space  Win   |  Alt  Enter  Backspace
```

The outer column carries Tab, Ctrl, and Shift on the left, and `[`, `'`, and Shift on the right. With the computer set to ABNT2, `[`, `'`, and `;` become `´`, `~`, and `ç`, so all accents are on the base layer.

**Home row mods.** A tap on `A S D F` or `J K L ;` types the letter. A hold gives a modifier:

| Keys | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| Hold | Win | Alt | Ctrl | Shift |

A hold counts after 200 ms, or as soon as you tap a key on the other hand. For a key on the same hand, wait the full 200 ms. In the middle of fast typing, Win, Alt, and Ctrl come out as letters: pause about 120 ms after the last letter before holding them. Shift needs no pause.

**Layers.** Hold a thumb key:

| Hold | Layer | What is there |
|---|---|---|
| Space | NAV | arrows, Home/End, page up/down, media, mouse, copy and paste |
| Enter | NUM | numbers on the right, symbols on the left |
| Win | FUN | F1 to F12, display, self-test, encoder type, and bootloader |

![Layers NAV, NUM and FUN](img/layers.svg)

## Encoder

| Layer | Turn | Press |
|---|---|---|
| Base | volume | mute |
| NAV | page scroll | middle mouse button |
| NUM | switch tab | mute |
| FUN | screen brightness | mute |

EC11 encoders come in two types. If the volume only changes every second click, choose *30 (15 pulses)* in the *Encoder* menu in VIA, hold **Win** and press **T**, or set `LUNET_ENCODER_30` to `1` in `config.h`.

## Display

<p align="center"><img src="img/display.gif" alt="Display animations: sleeping cat, Caps Lock, NAV layer, and F5" width="100%"></p>

A cat sleeps on the display while you type. It wakes up when you:

- **turn on Caps Lock:** it meows and the Caps Lock arrow jumps;
- **hold a layer key** (Space, Enter, or Win): each layer has its own animation;
- **press F1 to F12:** the key you pressed pops up.

To change what shows at rest, hold **Win** and press **G**: cat, moon, or display off. The *Display* menu in VIA also sets the brightness. The choice is saved on the keyboard. The display turns off after 5 minutes without typing (`LUNET_DISPLAY_TIMEOUT` in `config.h`).

The drawings are plain text in [`art.h`](../firmware/qmk/lunet/art.h), one character per pixel, so you can swap in your own pet.

## Self-test

<p align="center"><img src="img/selftest.svg" alt="Self-test on the display: map of the contacts while testing, and the part to check" width="100%"></p>

The first time the keyboard is powered with a display, it shows a map of all contacts. Press every key once and turn the knob: each contact fills in. When you stop, the display names the fault and the part to check, such as `SW5 L / CHECK D5`, `RIGHT ROW2 / JP2`, or `SHORT LEFT / SW2 SW3`. It is a strong hint, not a certainty: a cold joint anywhere on that path gives the same symptom.

The test ends by itself when everything works. To leave earlier, hold any key for 2 seconds. To run it again, hold **Win** and press **B**. Without a display, open a text editor first: the keyboard types the result.

## Build it yourself

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
