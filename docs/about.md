# About Lunet

45 keys and a knob, in two halves. One RP2040-Zero on the left runs both, over a network cable.

No screen, no battery, no lights.

![Both halves of the Lunet on a grey surface, joined by a yellow network cable](img/hero.jpg)

> [!IMPORTANT]
> Nobody has built one yet. Rev 4.1 passes the electrical, mechanical and firmware checks; the pictures are renders of the CAD files. Order boards now and you're building the first ones. [Tell us how it went](https://github.com/gqat/lunet/issues/new?template=build-report.yml).

[build](assembly.md) · [gerbers](../hardware/fabrication/lunet-gerbers.zip) · [parts](bom.csv) · [firmware](https://github.com/gqat/lunet/releases/latest) · [case](../case/stl) · [schematic](schematic.pdf) · [board in the browser](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## Layout

![Top view. Each half is 140 mm wide and 107 mm deep. From the outer column to the inner index column, the keys sit 15, 15, 6, 0, 6 and 9 mm below the middle finger. Key pitch 19.05 mm](img/layout.jpg)

140 × 107 mm per half: three rows of six, three thumb keys. On the inside, two more keys on the left; Print Screen and the knob on the right. Columns follow the fingers, the middle finger's 15 mm above the pinky's.

Before buying anything, print the [template](layout-1-1.pdf) at 100% and put your hands on it.

| | |
|---|---|
| Switches | MX, hotswap, 19.05 mm apart |
| Knob | EC11 with a button. Volume and mute by default. 14 mm wide at most |
| Case | 3D-printed, 7 M2 screws per half. Optional 10° wedges tilt the halves outwards. A recess takes a 56 mm MagSafe-type ring, for magnetic phone stands |
| Connection | network cable between halves, USB-C to the computer |
| Firmware | QMK, with VIA or Vial |
| Cost | about US$ 107 to 125 for one, hand-soldered, switches and keycaps included, at Brazilian retail in December 2026 ([breakdown](assembly.md#estimated-cost)) |

![Print Screen, the knob and the cable on the right half](img/corner.jpg)

There used to be a display above the knob. You stop looking at those, so a key got the spot.

## One board, both halves

![The two faces of the same board: left half and right half](img/boards.jpg)

Flip it and it's the other half. Five boards, the usual minimum, make two keyboards and a spare.

All surface-mount parts, key diodes included, sit on one face: so a factory can fit them. Or solder by hand; key diodes can be the leaded kind. The [JLCPCB files](../hardware/fabrication) are ready but haven't been through a real order. The halves carry different parts, so factory assembly takes two orders.

## Keymap

![Base layer. The small word on a key is what it does while held](img/keymap.svg)

Tap `A`, get A. Hold it, get Win. The thumbs open three layers: arrows and mouse, numbers and symbols, F keys.

| Download | Change keys with |
|---|---|
| `lunet_vial.uf2` | [Vial](https://get.vial.today) |
| `lunet_default.uf2` | [VIA](https://usevia.app) |

Both expect a US layout on the computer. More in the [firmware manual](firmware.md).

## Building one

![The left half taken apart: keycaps, switches, switch plate, board, controller and case](img/exploded.jpg)

1. Print the paper template. Check it fits your hands.
2. Order the boards and the [parts](bom.csv).
3. Print the [case](../case/stl).
4. Follow the [build guide](assembly.md). Order matters: the controller goes under the two inner keys.
5. Flash the firmware and join the halves with a straight-through network cable, the common kind: same colour order in both plugs.

> [!CAUTION]
> It's an Ethernet connector, but it isn't Ethernet. Never plug a half into a router, a switch or a wall socket.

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

Hardware: [CERN-OHL-P v2](../LICENSE). Firmware: [GPL-2.0-or-later](../firmware/LICENSE).
