# Firmware manual

## Install and remap

Download a `.uf2` from the [latest release](https://github.com/gqat/lunet/releases/latest). Hold **BOOT**, plug in USB, and copy the file to the `RPI-RP2` drive.

| Variant | For |
|---|---|
| `default` | editable in [VIA](https://usevia.app) |
| `vial` | editable in [Vial](https://get.vial.today), no extra file |

Both expect the computer to be set to a US layout.

Bootloader from the keyboard: hold the **Win** thumb key (left half, innermost) and **Q** for 2 seconds. A tap does nothing.

No recompiling to remap a key or the encoder. With `vial`, open Vial. With `default`, open [VIA](https://usevia.app) and load [`lunet-via.json`](../firmware/lunet-via.json) in the *Design* tab.

## Changing keys in Vial

A keymap can be planned without the keyboard:

![Lunet open in Vial: the keys on top, the functions below](img/vial.png)

1. Install [Vial](https://get.vial.today) and download [`vial.json`](../firmware/qmk/lunet/keymaps/vial/vial.json) and [`lunet.vil`](../firmware/lunet.vil).
2. In **File → Load dummy JSON...**, open `vial.json`. The keyboard appears, under the generic name *[Dummy Keyboard]*.
3. In **File → Load saved layout...**, open `lunet.vil`. The default keys appear.
4. Click a key, then pick its new function below. The numbers at the top are the layers.
5. **File → Save current layout...** saves it to a file for the real keyboard.

With a real Lunet on `vial`, skip 2, 3 and 5: it appears by itself, and changes apply at once.

## Keys and layers

![Keymap](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  PrtSc  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  knob   H  J  K  L  ;  '
Shift  Z  X  C  V  B        |         N  M  ,  .  /  Shift
          Del  Space  Win   |  Alt  Enter  Backspace
```

The outer column carries Tab, Ctrl, and Shift on the left, and `[`, `'`, and Shift on the right.

**Home row mods.** A tap on `A S D F` or `J K L ;` types the letter. A hold gives a modifier:

| Keys | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| Hold | Win | Alt | Ctrl | Shift |

A hold counts after 200 ms, or once you tap a key with the other hand (same hand: wait the 200 ms). Mid-typing, Win, Alt, and Ctrl come out as letters, so pause about 120 ms after the last letter before holding them. Shift needs no pause.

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

EC11 encoders come in two types. If the volume changes only every second click, do one of these: pick *30 (15 pulses)* in VIA's *Encoder* menu, press **Win + T** (it toggles), or set `LUNET_ENCODER_30` to `1` in `config.h`.

## Testing the keys

Open a text editor, hold **Win** and press **B**. Press every key once, Print Screen included, and turn the knob both ways. Then hold any key for 2 seconds: the keyboard types what is missing and the part to check, such as `SW5 L - CHECK D5`. If nothing is missing, it types `ALL OK`. The result is an indication, not a certainty: a cold joint anywhere on the path gives the same symptom.

## Print Screen

The key above the knob has no wire of its own. It ties a whole row to GND and the firmware recognizes the pattern. While it is held, the right half's bottom row, inner thumb key and knob button stay as they were.

## Build it yourself

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

`-km vial` needs the [vial-qmk](https://github.com/vial-kb/vial-qmk) fork.
