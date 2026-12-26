# About Lunet

A split keyboard with 45 keys and a knob. One RP2040-Zero on the left half runs both halves over a network cable.

No screen, no battery, no lights.

> [!IMPORTANT]
> No Lunet has been built yet. Revision 4.1 passes the electrical, mechanical and firmware checks, and the pictures are renders of the CAD files. Boards ordered now will be the first ones built. [Send a build report](https://github.com/gqat/lunet/issues/new?template=build-report.yml).

[build](assembly.md) · [gerbers](../hardware/fabrication/lunet-gerbers.zip) · [parts](bom.csv) · [firmware](https://github.com/gqat/lunet/releases/latest) · [case](../case/stl) · [schematic](schematic.pdf) · [board in the browser](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## Layout

![Top view. Each half is 140 mm wide and 107 mm deep. From the outer column to the inner index column, the keys sit 15, 15, 6, 0, 6 and 9 mm below the middle finger. Key pitch 19.05 mm](img/layout.jpg)

Each half measures 140 × 107 mm, with three rows of six keys and three thumb keys. The inner side holds two more keys on the left, and Print Screen and the knob on the right. The columns follow the fingers: the middle finger's column sits 15 mm above the pinky's.

To try the layout before buying parts, print the [template](layout-1-1.pdf) at 100% and rest your hands on it.

| | |
|---|---|
| Switches | MX, hotswap, 19.05 mm apart |
| Knob | EC11 with a button. Volume and mute by default. 14 mm wide at most |
| Case | 3D-printed, 7 M2 screws per half. Optional 10° wedges tilt the halves outwards. A recess takes a 56 mm MagSafe-type ring, for magnetic phone stands |
| Connection | network cable between halves, USB-C to the computer |
| Firmware | QMK, with VIA or Vial |
| Cost | about US$ 107 to 125 for one, hand-soldered, switches and keycaps included, at Brazilian retail in December 2026 ([breakdown](assembly.md#estimated-cost)) |

![Print Screen, the knob and the cable on the right half](img/corner.jpg)

Earlier revisions had a display above the knob. Print Screen replaced it in 4.0.

## One board, both halves

![The two faces of the same board: left half and right half](img/boards.jpg)

Turned over, the board for one half serves the other. Five boards, the usual minimum order, make two keyboards and one spare.

All surface-mount parts, key diodes included, sit on one face, so a factory can fit them. They can also be soldered by hand, and the key diodes can be leaded. The [JLCPCB files](../hardware/fabrication) are ready but have not been used in an order yet. The halves carry different parts, so factory assembly takes two orders.

## Keymap

![Base layer. The small word on a key is what it does while held](img/keymap.svg)

A tap on `A` types the letter; holding it gives Win. The thumb keys open three layers: arrows and mouse, numbers and symbols, and F keys.

| Download | Change keys with |
|---|---|
| `lunet_vial.uf2` | [Vial](https://get.vial.today) |
| `lunet_default.uf2` | [VIA](https://usevia.app) |

Both expect a US layout on the computer. More in the [firmware manual](firmware.md).

## Building one

![The left half taken apart: keycaps, switches, switch plate, board, controller and case](img/exploded.jpg)

1. Print the paper template and check that the layout fits your hands.
2. Order the boards and the [parts](bom.csv).
3. Print the [case](../case/stl).
4. Follow the [build guide](assembly.md). The order matters: the controller goes under the two inner keys.
5. Flash the firmware and join the halves with a straight-through network cable (the same color order in both plugs). Connect it with USB unplugged.

> [!CAUTION]
> The connector is the one used for Ethernet, but this is not Ethernet. Never plug a half into a router, a switch or a wall socket.

## In this repository

| | |
|---|---|
| [`hardware`](../hardware) | KiCad 10 project, Gerbers, factory files, a reusable [footprint library](../hardware/lib/lunet.pretty) |
| [`firmware`](../firmware) | QMK keyboard, plus tests that simulate both halves, the cable and 30+ build faults |
| [`case`](../case) | parametric model and STLs |
| [`docs`](../docs) | [firmware](firmware.md), [design decisions](design-decisions.md), [origins](comparison.md) |
| [`tools`](../tools) | scripts that make the board, case and pictures from [`design.py`](../tools/design.py) |

[Changelog](../CHANGELOG.md) · [Contributing](../CONTRIBUTING.md)

## Credits

Designed by Gabriel Pereira. Outline and inner keys from foostan's [Corne](https://github.com/foostan/crkbd). Single controller, network cable and shared connector holes from tompi's [Cheapino](https://github.com/tompi/cheapino). Switch model in the renders from [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware and documentation: [CERN-OHL-P v2](../LICENSE). Firmware: [GPL-2.0-or-later](../firmware/LICENSE).
