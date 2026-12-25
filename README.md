# Lunet

A split keyboard with 45 keys and a knob. One RP2040-Zero, on the left half, runs both halves over a network cable.

No screen, no battery, no lights. It just types.

**English** · [Português](README.pt-BR.md) · [简体中文](README.zh-CN.md)

![Both halves of the Lunet on a grey surface, joined by a yellow network cable](docs/img/hero.jpg)

> [!IMPORTANT]
> Nobody has built a Lunet yet. Revision 4.0 passes the electrical, mechanical and firmware checks, and the pictures on this page are renders of the real CAD files. If you order boards now, you are building the first ones. [Tell us how it went](https://github.com/gqat/lunet/issues/new?template=build-report.yml).

[Build guide](docs/assembly.md) · [Gerbers](hardware/fabrication/lunet-gerbers.zip) · [Parts list](docs/bom.csv) · [Firmware](https://github.com/gqat/lunet/releases/latest) · [Case](case/stl) · [Schematic](docs/schematic.pdf) · [Board in the browser](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## Layout

![Top view. Each half is 140 mm wide and 107 mm deep. From the outer column to the inner index column, the keys sit 15, 15, 6, 0, 6 and 9 mm below the middle finger. Key pitch 19.05 mm](docs/img/layout.jpg)

Each half measures 140 × 107 mm and has three rows of six and three thumb keys. The left half has two more keys on the inside, and the right half has Print Screen and the knob there. The columns follow the length of the fingers: the middle finger sits 15 mm above the pinky.

To feel the layout before buying anything, print the [paper template](docs/layout-1-1.pdf) at 100% and put your hands on it.

| | |
|---|---|
| Switches | MX, in hotswap sockets, 19.05 mm apart |
| Knob | EC11 encoder with a button: volume and mute, until you change it. Up to 14 mm wide |
| Case | 3D-printed, 7 M2 screws per half. Optional 10° wedges tilt the halves outwards, and a recess takes a 56 mm MagSafe-type ring, to hold them on a magnetic phone stand |
| Firmware | QMK, with VIA or Vial |
| Cost | about US$ 107 to 125 for one, soldered by hand, with switches and keycaps, at Brazilian retail prices in December 2026 ([breakdown](docs/assembly.md#estimated-cost)) |

![Print Screen, the knob and the cable on the right half](docs/img/corner.jpg)

There was a display above the knob once. People stop looking at those after a few weeks, so the best spot went to a key.

## One board for both halves

![The two faces of the same board: left half and right half](docs/img/boards.jpg)

The board is reversible: turn it over and it is the other half. Five boards, the usual minimum order, make two keyboards and leave one spare.

All the surface-mount parts, key diodes included, sit on one face, so a factory can fit them. They can also be soldered by hand, and the key diodes can be ordinary ones with leads. The [files for JLCPCB](hardware/fabrication) are ready, but have not been used in a real order yet. Each half carries different parts, so factory assembly takes two orders.

## Keymap

![Base layer. The small word on a key is what it does while held](docs/img/keymap.svg)

Tap `A`, get an A. Hold it, get Win. The thumb keys open three layers: arrows and mouse, numbers and symbols, and F keys.

| Download | For a computer set to |
|---|---|
| `lunet_vial.uf2` | US layout. Change keys with [Vial](https://get.vial.today) |
| `lunet_default.uf2` | US layout. Change keys with [VIA](https://usevia.app) |
| `lunet_abnt2.uf2` | Brazilian ABNT2. Change keys with VIA |

The [firmware manual](docs/firmware.md) has the layers, the knob and the key test.

## Try it without owning one

![Lunet open in Vial: the keys on top, the functions below](docs/img/vial.png)

This is Lunet in Vial, and you can open the same thing with no keyboard at all:

1. Install [Vial](https://get.vial.today) and download [`vial.json`](firmware/qmk/lunet/keymaps/vial/vial.json) and [`lunet.vil`](firmware/lunet.vil).
2. In **File → Load dummy JSON...**, open `vial.json`. The keyboard appears, under the generic name *[Dummy Keyboard]*.
3. In **File → Load saved layout...**, open `lunet.vil`. The default keys appear.
4. Click a key, then pick its new function below. The numbers at the top are the layers.
5. Happy with it? **File → Save current layout...** keeps everything in a file, ready for the real keyboard.

With a real Lunet running the `vial` firmware, steps 2, 3 and 5 go away: it shows up by itself, and every change applies at once.

## Building one

![The left half taken apart: keycaps, switches, switch plate, board, controller and case](docs/img/exploded.jpg)

1. Print the paper template and check that the layout fits your hands.
2. Order the boards and gather the [parts](docs/bom.csv).
3. Print the [case](case/stl).
4. Follow the [build guide](docs/assembly.md). The order matters: the controller goes under the two inner keys.
5. Copy the firmware onto the controller and join the halves with a straight-through network cable, the common kind: the coloured wires are in the same order in both plugs.

> [!CAUTION]
> The connector is the one used for Ethernet, but this is not Ethernet. Never plug a half into a router, a switch or a wall socket.

## Why a network cable

Because it does the job without a fuss. The alternatives got a fair hearing:

| Cable | For | Against |
|---|---|---|
| **Network (RJ45)** | 8 wires, locks in place, cheap, easy to solder. One decoder on the right half is enough | a big connector, and it looks like Ethernet without being it |
| **Headphone (TRRS)** | small, and common on split keyboards | 4 wires, so the right half needs more electronics. The contacts touch while the plug goes in: doing it with the keyboard powered can [damage something](https://docs.splitkb.com/hc/en-us/articles/360013290200) |
| **USB-C** | small, good-looking, and everybody has a cable | also needs more electronics on the right, has pins 0.5 mm apart, and invites you to plug the wrong half into a charger |

On a board that only ever came assembled from a factory, USB-C would be a fine choice. For soldering at home, the network cable wins. Unplug the USB before connecting or removing it, to be safe.

## Lunet, Corne or Cheapino

| | Corne v4.1 | Cheapino v2 | Lunet |
|---|---|---|---|
| Keys | 42 to 46 | 36 | 45 |
| Middle finger above pinky | 7.2 mm | 16.4 mm | 15 mm |
| Controllers | 2 | 1 | 1 |
| Cable | TRRS | RJ45 | RJ45, with fuse and ESD protection |
| Low-profile version | yes | no | no |
| Built and in use | for years | yes | not yet |

Pick a Corne if you want something proven, low-profile, or with almost no soldering. The [full comparison](docs/comparison.md) has the sources, and [design decisions](docs/design-decisions.md) says why each part is there.

## In this repository

| | |
|---|---|
| [`hardware`](hardware) | KiCad 10 project, Gerbers, factory files and a [footprint library](hardware/lib/lunet.pretty) you can reuse |
| [`firmware`](firmware) | QMK keyboard and its tests, which simulate both halves, the cable and more than 30 build faults |
| [`case`](case) | parametric model and STL files |
| [`tools`](tools) | the scripts that generate the board, the case and these pictures from [`design.py`](tools/design.py) |

What changed in each version is in the [changelog](CHANGELOG.md). To contribute, read [the guide](CONTRIBUTING.md).

## Credits

Designed by Gabriel Pereira. The outline and the inner keys come from foostan's [Corne](https://github.com/foostan/crkbd). The single controller, the network cable and the connector holes shared by both faces come from tompi's [Cheapino](https://github.com/tompi/cheapino). The switch model in the renders is from [kiswitch](https://github.com/kiswitch/kiswitch), CC BY-SA 4.0.

Hardware: [CERN-OHL-P v2](LICENSE). Firmware: [GPL-2.0-or-later](firmware/LICENSE).
