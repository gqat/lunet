# Comparison and origins

Lunet started from a comparison of 14 split keyboards, measured from their published files or, where there were none, from [Split Keyboard Compare](https://github.com/jhelvy/splitKbCompare). The main decisions and their references:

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

**Why a 74HC138?** A network cable has 8 wires; the right half has 7 key columns, 3 rows and an encoder. Three wires pick the column, three bring back the rows, two power the decoder. The encoder takes the eighth column, no extra wire.

The key above the encoder needs no wire either: it ties a whole row to GND and the firmware spots it. The limitation: while it is held, the right half's bottom row, inner thumb key and encoder button stay as they were.
