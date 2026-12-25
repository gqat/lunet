<p align="center"><img src="docs/img/capa.png" alt="Lunet, a 45-key split mechanical keyboard with an encoder" width="100%"></p>

<p align="center"><b>A keyboard cut in two: 45 keys, an encoder, one microcontroller and a network cable in between.</b></p>

<p align="center">No screen, no battery, no light show. Just a good keyboard, open and easy to remap, with a variant for Brazilian ABNT2.</p>

<p align="center"><b>English</b> · <a href="README.pt-BR.md">Português</a> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="Firmware"></a>
  <img src="https://img.shields.io/badge/KiCad-10-1b1d24" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-1b1d24" alt="QMK and VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-1b1d24" alt="CERN-OHL-P 2.0">
</p>

> [!IMPORTANT]
> **Rev 4.0 has not been fabricated yet.** The design passes ERC, DRC, and matrix simulation, but no physical prototype exists. The images are renders. Verify components against the PCB before ordering in quantity.

## Why Lunet

- **Only what gets used.** Letters where you expect them, volume on the encoder, and Print Screen on a key of its own. Whatever did not help with typing was left out.
- **You solder as much as you want.** Order the SMD parts and every diode already fitted, or do it all by hand with ordinary diodes.
- **One controller, one common cable.** One firmware to flash, a plug that locks, and a fuse and ESD protection on the cable.
- **Try before you buy.** Print the [paper template](docs/layout-1-1.pdf), put your hands on it, and [move keys around in Vial](#try-it-without-the-keyboard). It costs nothing.
- **Nothing hidden.** Every part has a [reason](docs/design-decisions.md), and every change is checked by tests that simulate both halves.

## Overview

| | |
|---|---|
| **Keys** | 45: 3×6 plus 3 thumb keys per half, 2 inner keys on the left and 1 on the right, above the encoder |
| **Encoder** | Push-button EC11 on the right: volume and mute by default, configurable per layer |
| **Switches** | MX, 19.05 mm pitch, hotswap |
| **Controller** | 1 RP2040-Zero, left half only |
| **Interconnect** | 8-wire straight-through network cable (RJ45) |
| **PCB** | reversible, 2-layer, 134.1 × 100.2 mm |
| **Firmware** | QMK, with VIA support, and a variant for Brazilian ABNT2 |
| **Case** | 3D-printed, fastened with 7 M2 screws per half; 4 of them also hold the switch plate |

<p align="center"><img src="docs/img/render-hero.jpg" alt="Lunet, a 45-key split mechanical keyboard with an encoder" width="100%"></p>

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
| Keys | 42, up to 46 | 36 | **45** |
| Encoder | optional, up to 4 | 1 | **1** |
| Display | optional OLED on each half | none on the PCB | **none** |
| Column stagger, pinky to inner column (mm) | 7.2 / 2.4 / 0 / 2.4 / 4.8 | 16.4 / 6.4 / 0 / 6.4 / 8.9 | **15 / 6 / 0 / 6 / 9** |
| Controllers | 2 RP2040, on the PCB | 1 RP2040-Zero | **1 RP2040-Zero** |
| Interconnect | TRRS | RJ45 | **RJ45** |
| PCB | one per side | reversible | **reversible** |
| Right-half scanning | its own controller | duplex matrix | **74HC138 decoder, one diode per key** |
| Soldering | meant for factory assembly (JLCPCB files published); by hand only the optional encoders and display | by hand: diodes (SMD or through-hole), module, encoder, RJ45, jumpers, and switches or sockets | **your choice: every SMD part, key diodes included, at the factory (JLCPCB files published) or by hand; the module, encoder, RJ45, jumpers, and sockets or switches by hand** |
| Protection on the cable lines | none (the ESD array is on USB) | none on the PCB | **resettable fuse and ESD arrays** |
| Remapping without compiling | VIA and Vial | Vial | **VIA or Vial** |

Competitor data comes from the Corne [repository](https://github.com/foostan/crkbd), [v4 build guide](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md) and [firmware page](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md), and from the Cheapino [repository](https://github.com/tompi/cheapino) and [v2 build guide](https://tompi.github.io/cheapino/doc/buildguide_v2.html), read in December 2026. Display, protection and stagger were read from their KiCad board files.

Choose another keyboard if you do not want to solder, want a design already proven in use (Lunet has no prototype yet), want low profile (Corne has a [Choc version](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)), or need wireless (Lunet is wired only).

**Why a network cable?** Because it does the job without a fuss. The alternatives got a fair hearing:

| Cable | For | Against |
|---|---|---|
| **Network (RJ45)** | 8 wires, locks in place, cheap, easy to solder. One decoder on the right half is enough | a big connector, and it looks like Ethernet without being it |
| **Headphone (TRRS)** | small, and common on split keyboards | 4 wires, so the right half needs more electronics. The contacts touch while the plug goes in: doing it with the keyboard powered can [damage something](https://docs.splitkb.com/hc/en-us/articles/360013290200) |
| **USB-C** | small, good-looking, and everybody has a cable | also needs more electronics on the right, has pins 0.5 mm apart, and invites you to plug the wrong half into a charger |

On a board that only ever came assembled from a factory, USB-C would be a fine choice. For soldering at home, the network cable wins. Unplug the USB before connecting or removing it, to be safe.

**Why a 74HC138?** A network cable has 8 wires, and the right half needs 7 key columns, 3 rows, and the encoder. On Lunet, 3 wires select the column, 3 return the rows, and 2 power the decoder. The encoder occupies the eighth column with no additional wire.

The key above the encoder did not need a wire either: it ties a whole row to GND, and the firmware recognizes the pattern. The price is small: while it is held, the bottom row of the right half, its inner thumb key and the encoder button stay as they were.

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
| Win | FUN | F1 to F12, key test, encoder type, and bootloader |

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

### Try it without the keyboard

<p align="center"><img src="docs/img/vial.png" alt="Lunet open in Vial: the keys on top, the functions below" width="90%"></p>

This is Lunet in Vial, and you can open the same thing with no keyboard at all:

1. Install [Vial](https://get.vial.today) and download [`vial.json`](firmware/qmk/lunet/keymaps/vial/vial.json) and [`lunet.vil`](firmware/lunet.vil).
2. In **File → Load dummy JSON...**, open `vial.json`. The keyboard appears, under the generic name *[Dummy Keyboard]*.
3. In **File → Load saved layout...**, open `lunet.vil`. The default keys appear.
4. Click a key, then pick its new function below. The numbers at the top are the layers.
5. Happy with it? **File → Save current layout...** keeps everything in a file, ready for the real keyboard.

With a real Lunet running the `vial` firmware, steps 2, 3 and 5 go away: it shows up by itself, and every change applies at once.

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
| Hotswap sockets | 42.00 | 7.42 |
| RP2040-Zero | 34.44 | 6.08 |
| Encoder and knob, 14 mm at most | 20.00 | 3.53 |
| Connectors, semiconductors, protection, cable, and screws | 66.00 | 11.66 |
| Case filament (~122 g) | 13.00 | 2.30 |
| Domestic shipping | 40.00 | 7.07 |
| 5 PCBs, including shipping and taxes | 177 to 283 | 31 to 50 |
| **Total, one keyboard** | **604 to 710** | **107 to 125** |
| **Per keyboard, building two from the same batch of boards** | **516 to 569** | **91 to 101** |

A keyboard uses 2 of the 5 boards, so the batch covers two and leaves one spare. The two-keyboard figure splits the PCB cost in half and counts everything else, shipping included, once per keyboard. All of this is for soldering by hand: factory assembly is a separate order for each half, with its own boards and fees. The [bill of materials](docs/bom.csv) separates researched prices from estimates.

</details>

## Verification

- ERC, DRC, and schematic-to-PCB parity pass with zero violations and zero unconnected nets.
- The test parses the KiCad netlist, simulates both halves, the cable, and the decoder, and runs the actual `matrix.c`: 195,488 situations covering all combinations of 1 to 4 contacts, plus Print Screen with every other key, with zero ghosting.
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

The [`lunet.pretty`](hardware/lib/lunet.pretty) library can be reused in other keyboards: reversible hotswap MX switches, Choc V1, keycap templates, encoder, RP2040-Zero, and reversible RJ45.

## Credits and license

Designed by Gabriel Pereira. Inspired by foostan's [Corne](https://github.com/foostan/crkbd) and tompi's [Cheapino](https://github.com/tompi/cheapino), where the idea of RJ45 holes shared by both faces comes from. Switch 3D model: [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware under [CERN-OHL-P v2](LICENSE). Firmware under [GPL-2.0-or-later](firmware/LICENSE).
