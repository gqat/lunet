<p align="center"><img src="docs/img/capa.png" alt="Lunet, a 44-key split mechanical keyboard with an encoder" width="100%"></p>

<p align="center"><b>A split keyboard with 44 keys, an encoder and a display, run by one microcontroller over one network cable.</b></p>

<p align="center">A self-test names the part to check. A resettable fuse and ESD protection guard the cable lines. There is a variant for Brazilian ABNT2.</p>

<p align="center"><b>English</b> · <a href="README.pt-BR.md">Português</a> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="Firmware"></a>
  <img src="https://img.shields.io/badge/KiCad-10-1b1d24" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-1b1d24" alt="QMK and VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-1b1d24" alt="CERN-OHL-P 2.0">
</p>

> [!IMPORTANT]
> **Rev 3.3 has not been fabricated yet.** The design passes ERC, DRC, and matrix simulation, but no physical prototype exists. The images are renders. Verify components against the PCB before ordering in quantity.

## Why Lunet

- **It tells you what is wrong.** Press every key once: the display names the part to check, or the keyboard types it.
- **You solder as much as you want.** Order the SMD parts and every diode already fitted, or do it all by hand with ordinary diodes.
- **One controller, one common cable.** One firmware to flash, a plug that locks, and a fuse and ESD protection on the cable.
- **Try before you buy.** Print the [paper template](docs/layout-1-1.pdf) and put your hands on it.
- **Nothing hidden.** Every part has a [reason](docs/design-decisions.md), and every change is checked by tests that simulate both halves.

## Overview

| | |
|---|---|
| **Keys** | 44: 3×6 plus 3 thumb keys per half, and 2 inner keys on the left |
| **Encoder** | Push-button EC11 on the right: volume and mute by default, configurable per layer |
| **Display** | 0.49" OLED (64×32) above the encoder: a cat that sleeps while you type and wakes up for Caps Lock and the layer keys. Configurable and optional |
| **Switches** | MX, 19.05 mm pitch, hotswap |
| **Controller** | 1 RP2040-Zero, left half only |
| **Interconnect** | 8-wire straight-through network cable (RJ45) |
| **PCB** | reversible, 2-layer, 134.1 × 100.2 mm |
| **Self-test** | press every key once and the display names the part to check |
| **Firmware** | QMK, with VIA support, and a variant for Brazilian ABNT2 |
| **Case** | 3D-printed, fastened with 7 M2 screws per half; 4 of them also hold the switch plate |

<p align="center"><img src="docs/img/render-hero.jpg" alt="Lunet, a 44-key split mechanical keyboard with an encoder" width="100%"></p>

<p align="center"><img src="docs/img/render-use.gif" alt="Keys being pressed and encoder turning" width="80%"></p>

## Design

Lunet grew out of comparing 14 split keyboards, with measurements taken from each project's published files or, when none were available, from the [Split Keyboard Compare](https://github.com/jhelvy/splitKbCompare). Every decision has an origin:

| Decision | Reference |
|---|---|
| Stepped outline, sharp corners, and extra inner keys | [Corne](https://github.com/foostan/crkbd) |
| Single controller, RJ45, and reversible PCB | [Cheapino](https://github.com/tompi/cheapino) |
| Pronounced column stagger and tight PCB outline | [Temper](https://github.com/raeedcho/temper), Cheapino |
| Push-button encoder | [Sofle](https://github.com/josefadamcik/SofleKeyboard) |
| Printable paper layout template to test before building | [Kyria](https://github.com/splitkb/kyria) |

| | Corne v4.1 (Cherry) | Cheapino v2 | **Lunet** |
|---|---|---|---|
| Keys | 42, up to 46 | 36 | **44** |
| Encoder | optional, up to 4 | 1 | **1** |
| Display | optional OLED on each half | none on the PCB | **optional 0.49" OLED on the right** |
| Column stagger, pinky to inner column (mm) | 7.2 / 2.4 / 0 / 2.4 / 4.8 | 16.4 / 6.4 / 0 / 6.4 / 8.9 | **15 / 6 / 0 / 6 / 9** |
| Controllers | 2 RP2040, on the PCB | 1 RP2040-Zero | **1 RP2040-Zero** |
| Interconnect | TRRS | RJ45 | **RJ45** |
| PCB | one per side | reversible | **reversible** |
| Right-half scanning | its own controller | duplex matrix | **74HC138 decoder, one diode per key** |
| Soldering | meant for factory assembly (JLCPCB files published); by hand only the optional encoders and display | by hand: diodes (SMD or through-hole), module, encoder, RJ45, jumpers, and switches or sockets | **your choice: every SMD part, key diodes included, at the factory (JLCPCB files published) or by hand; the module, encoder, RJ45, jumpers, and sockets or switches by hand** |
| Protection on the cable lines | none (the ESD array is on USB) | none on the PCB | **resettable fuse and ESD arrays** |
| Finding build faults | not covered by the build guide | press every key in Vial | **self-test names the part to check** |
| Remapping without compiling | VIA and Vial | Vial | **VIA or Vial** |

Competitor data comes from the Corne [repository](https://github.com/foostan/crkbd), [v4 build guide](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md) and [firmware page](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md), and from the Cheapino [repository](https://github.com/tompi/cheapino) and [v2 build guide](https://tompi.github.io/cheapino/doc/buildguide_v2.html), read in December 2026. Display, protection and stagger were read from their KiCad board files.

Choose another keyboard if you want a keyboard that needs no soldering, want a design already proven in use (Lunet has no prototype yet), want low profile (Corne has a [Choc version](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)), or need wireless (Lunet is wired only).

**Why a 74HC138?** A network cable has 8 wires, and the right half needs 7 key columns, 3 rows, and the encoder. On Lunet, 3 wires select the column, 3 return the rows, and 2 power the decoder. The encoder occupies the eighth column with no additional wire. The display uses two of the select wires as SDA and SCL between matrix scans: the scan order changes one wire at a time and never forms an I2C command.

<p align="center"><img src="docs/img/render-explode.gif" alt="Exploded view: keycaps, switches, switch plate, PCB, and bottom case" width="80%"></p>

## Firmware

![Keymap](docs/img/keymap.svg)

The outer column carries Tab, Ctrl, and Shift on the left, and `[`, `'`, and Shift on the right. With the computer set to ABNT2, `[`, `'`, and `;` become `´`, `~`, and `ç`, so all accents are on the base layer.

**Home row mods.** A tap on `A S D F` or `J K L ;` types the letter. A hold gives a modifier:

| Keys | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| Hold | Win | Alt | Ctrl | Shift |

Hold for 200 ms, or hold and tap a key on the other hand. For a key on the same hand, wait the 200 ms first. In the middle of fast typing, Win, Alt, and Ctrl come out as letters: pause briefly (120 ms) before holding them. Shift needs no pause.

**Layers.** Hold a thumb key:

| Hold | Layer | What is there |
|---|---|---|
| Space | NAV | arrows, Home/End, page up/down, media, mouse, copy and paste |
| Enter | NUM | numbers on the right, symbols on the left |
| Win | FUN | F1 to F12, display, self-test, encoder type, and bootloader |

Download the `.uf2` file from the [latest release](https://github.com/gqat/lunet/releases/latest). To flash, hold **BOOT** while plugging in USB and copy the file onto the `RPI-RP2` drive.

| Variant | For |
|---|---|
| `default` | computer set to a US layout, editable in [VIA](https://usevia.app) |
| `vial` | the same, editable in [Vial](https://get.vial.today), which needs no extra file |
| `abnt2` | computer set to Portuguese (Brazil ABNT2): the NUM symbols and `/` come out right, and `"`, `'`, and `;` move to the outer column of NUM. Editable in VIA |

To enter the bootloader from the keyboard, hold **Win + Q** for 2 seconds. A quick tap does nothing.

**Encoder per layer**

| Layer | Turn | Press |
|---|---|---|
| Base | volume | mute |
| NAV | page scroll | middle mouse button |
| NUM | switch tab | mute |
| FUN | screen brightness | mute |

EC11 encoders come in two types. If the volume only changes every second click, choose *30 (15 pulses)* in the *Encoder* menu in VIA, hold **Win** and press **T**, or set `LUNET_ENCODER_30` to `1` in `config.h`.

To remap any key or the encoder without recompiling, use the `vial` variant with Vial. With the other two, open [VIA](https://usevia.app), and load [`lunet-via.json`](firmware/lunet-via.json) in the *Design* tab.

<p align="center"><img src="docs/img/vial.png" alt="How the keyboard appears in Vial (drawn from the definition in the firmware)" width="90%"><br><sub>How the keyboard appears in Vial (drawn from the definition in the firmware)</sub></p>

**Display**

<p align="center"><img src="docs/img/display.gif" alt="Display animations: sleeping cat, Caps Lock, NAV layer, and F5" width="100%"></p>

A cat sleeps on the display while you type. It wakes up when you:

- **turn on Caps Lock:** it meows and the Caps Lock arrow jumps;
- **hold a layer key** (Space, Enter, or Win): each layer has its own animation;
- **press F1 to F12:** the key you pressed pops up.

To change what shows at rest, hold **Win** and press **G**: cat, moon, or display off. The *Display* menu in VIA also sets the brightness. The choice is saved on the keyboard. The display turns off after 5 minutes without typing (`LUNET_DISPLAY_TIMEOUT` in `config.h`).

**Self-test**

<p align="center"><img src="docs/img/selftest.png" alt="Self-test on the display: map of the contacts while testing, and the part to check" width="70%"></p>

The first time the keyboard is powered with a display, it shows a map of all contacts. Press every key once and turn the knob: each contact fills in. When you stop, the display names what is missing and the part to check, such as `SW5 L / CHECK D5`, `RIGHT ROW2 / JP2`, or `SHORT LEFT / SW2 SW3`. It is a strong hint, not a certainty: a cold joint anywhere on that path gives the same symptom.

The test ends by itself when everything works. To leave earlier, hold any key for 2 seconds. To run it again, hold **Win** and press **B**. Without a display, open a text editor first: the keyboard types the result.

The drawings are plain text in [`art.h`](firmware/qmk/lunet/art.h), one character per pixel, so you can swap in your own pet.

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

## PCB

| Left-half top face | Right-half top face |
|---|---|
| ![PCB, F side](docs/img/pcb-left.png) | ![PCB, B side](docs/img/pcb-right.png) |

- [Gerbers](hardware/fabrication/lunet-gerbers.zip): 2-layer, 1.6 mm, matte black solder mask
- [SMD parts and placement files](hardware/fabrication) for each half, for factory assembly: parts already chosen, all on one face (not tried in an order yet)
- See the board in the browser, without installing anything: [kicanvas.org](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)
- [Schematic PDF](docs/schematic.pdf)
- [1:1 printable layout template](docs/layout-1-1.pdf)
- [Case files (STL)](case/stl)

## Assembly

1. Print the layout template at 100% scale and test hand placement.
2. Order the PCBs and gather the parts from the [bill of materials](docs/bom.csv).
3. Follow the [assembly guide](docs/assembly.md). Order matters: the RP2040-Zero sits underneath the inner keys.
4. Flash the firmware and connect the halves with a **straight-through** cable.

> [!CAUTION]
> The RJ45 port on Lunet is **not Ethernet**. Never plug it into a router, switch, or network wall jack.

<details>
<summary><b>Estimated cost</b></summary>

Brazilian retail prices in December 2026, converted at USD 1 = R$ 5.66. One keyboard:

| Item | R$ | US$ |
|---|---:|---:|
| Switches, 2 kits | 149.86 | 26.48 |
| XDA PBT keycaps | 61.76 | 10.91 |
| Hotswap sockets | 41.00 | 7.24 |
| RP2040-Zero | 34.44 | 6.08 |
| Encoder and knob | 20.00 | 3.53 |
| 0.49" OLED display | 30.00 | 5.30 |
| Connectors, semiconductors, protection, cable, and screws | 66.00 | 11.66 |
| Case filament (~122 g) | 13.00 | 2.30 |
| Domestic shipping | 40.00 | 7.07 |
| 5 PCBs, including shipping and taxes | 177 to 283 | 31 to 50 |
| **Total, one keyboard** | **633 to 739** | **112 to 131** |
| **Per keyboard, building two from the same PCB batch** | **545 to 598** | **96 to 106** |

A keyboard uses 2 of the 5 boards, so the batch covers two and leaves one spare. The two-keyboard figure splits the PCB cost in half and counts everything else, shipping included, once per keyboard. All of this is for soldering by hand: factory assembly is a separate order for each half, with its own boards and fees. The [bill of materials](docs/bom.csv) separates researched prices from estimates.

</details>

## Verification

- ERC, DRC, and schematic-to-PCB parity pass with zero violations and zero unconnected nets.
- The test parses the KiCad netlist, simulates both halves, the cable, and the decoder, and runs the actual `matrix.c`: 195,630 scans covering all combinations of 1 to 4 contacts, with zero ghosting and no interference between the scan and the display.
- The self-test is checked against 33 simulated build faults: each one must name the right part.
- `tools/check_fit.py` checks each half for bare pads under metal bodies, solder under the switches, and case standoffs touching solder, which DRC cannot see on a shared PCB.
- GitHub repeats these checks on every change to the hardware, and compiles and tests the firmware on every change to it.

## Repository structure

| Folder | Contents |
|---|---|
| [`hardware/`](hardware) | KiCad 10 project, Gerbers, and footprint library |
| [`firmware/`](firmware) | QMK keyboard, VIA definition, and matrix test |
| [`case/`](case) | parametric model and STLs |
| [`docs/`](docs) | assembly guide, bill of materials, schematic, and layout template |
| [`CHANGELOG.md`](CHANGELOG.md) | what changed in each version |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | how to report a build or change the project |
| [`tools/`](tools) | scripts that generate everything from [`design.py`](tools/design.py) |

The [`lunet.pretty`](hardware/lib/lunet.pretty) library can be reused in other keyboards: reversible hotswap MX switches, Choc V1, keycap templates, encoder, display, RP2040-Zero, and reversible RJ45.

## Credits and license

Designed by Gabriel Pereira. Inspired by foostan's [Corne](https://github.com/foostan/crkbd) and tompi's [Cheapino](https://github.com/tompi/cheapino), where the idea of RJ45 holes shared by both faces comes from. Switch 3D model: [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware under [CERN-OHL-P v2](LICENSE). Firmware under [GPL-2.0-or-later](firmware/LICENSE).
