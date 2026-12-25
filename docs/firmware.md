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

## Changing keys in Vial

You can plan your keymap before the keyboard is built:

![Lunet open in Vial: the keys on top, the functions below](img/vial.png)

1. Install [Vial](https://get.vial.today) and download [`vial.json`](../firmware/qmk/lunet/keymaps/vial/vial.json) and [`lunet.vil`](../firmware/lunet.vil).
2. In **File → Load dummy JSON...**, open `vial.json`. The keyboard appears, under the generic name *[Dummy Keyboard]*.
3. In **File → Load saved layout...**, open `lunet.vil`. The default keys appear.
4. Click a key, then pick its new function below. The numbers at the top are the layers.
5. Happy with it? **File → Save current layout...** keeps everything in a file, ready for the real keyboard.

With a real Lunet running the `vial` firmware, steps 2, 3 and 5 go away: it shows up by itself, and every change applies at once.

## Keys and layers

![Keymap](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  PrtSc  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  knob   H  J  K  L  ;  '
Shift  Z  X  C  V  B        |         N  M  ,  .  /  Shift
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
| Space | NAV | arrows, Home/End, page up/down, media, mouse, copy, paste, and redo |
| Enter | NUM | numbers on the right, symbols on the left |
| Win | FUN | F1 to F12, key test, encoder type, and bootloader |

![Layers NAV, NUM and FUN](img/layers.svg)

## Encoder

| Layer | Turn | Press |
|---|---|---|
| Base | volume | mute |
| NAV | page scroll | middle mouse button |
| NUM | switch tab | mute |
| FUN | screen brightness | mute |

EC11 encoders come in two types. If the volume only changes every second click, choose *30 (15 pulses)* in the *Encoder* menu in VIA, hold **Win** and press **T**, or set `LUNET_ENCODER_30` to `1` in `config.h`.

## Testing the keys

Open a text editor, hold **Win** and press **B**. Press every key once, Print Screen included, and turn the knob both ways. Then hold any key for 2 seconds: the keyboard types what is missing and the part to check, such as `SW5 L - CHECK D5`. It is a good clue, not a certainty: a cold joint anywhere on that path gives the same symptom.

## Print Screen

The key above the knob has no wire of its own: it ties a whole row to GND, and the firmware recognizes the pattern. While you hold it, the bottom row of the right half, its inner thumb key and the knob button stay as they were.

## Build it yourself

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
