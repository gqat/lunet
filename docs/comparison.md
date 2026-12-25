# Comparison and origins

**English** · [Português](comparison.pt-BR.md) · [简体中文](comparison.zh-CN.md)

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
| Finding build faults | not covered by the build guide | press every key in Vial | **self-test names the part to check** |
| Remapping without compiling | VIA and Vial | Vial | **VIA or Vial** |

Competitor data comes from the Corne [repository](https://github.com/foostan/crkbd), [v4 build guide](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md) and [firmware page](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md), and from the Cheapino [repository](https://github.com/tompi/cheapino) and [v2 build guide](https://tompi.github.io/cheapino/doc/buildguide_v2.html), read in December 2026. Display, protection and stagger were read from their KiCad board files.

Choose another keyboard if you want a keyboard that needs no soldering, want a design already proven in use (Lunet has no prototype yet), want low profile (Corne has a [Choc version](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)), or need wireless (Lunet is wired only).

**Why a 74HC138?** A network cable has 8 wires, and the right half needs 7 key columns, 3 rows, and the encoder. On Lunet, 3 wires select the column, 3 return the rows, and 2 power the decoder. The encoder occupies the eighth column with no additional wire.

The key above the encoder did not need a wire either: it ties a whole row to GND, and the firmware recognizes the pattern. The price is small: while it is held, the bottom row of the right half, its inner thumb key and the encoder button stay as they were.

## What the tests cover

- ERC, DRC, and schematic-to-PCB parity pass with zero violations and zero unconnected nets.
- The test parses the KiCad netlist, simulates both halves, the cable, and the decoder, and runs the actual `matrix.c`: 195,488 situations covering all combinations of 1 to 4 contacts, plus Print Screen with every other key, with zero ghosting.
- The self-test is checked against more than 30 simulated build faults: each one must name the right part.
- `tools/check_fit.py` checks each half for bare pads under metal bodies, solder under the switches, and case standoffs touching solder, which DRC cannot see on a shared PCB.
- GitHub runs the board checks on every hardware change, and compiles and tests the firmware on every firmware change.
