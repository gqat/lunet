# Design decisions

Why each part is there. Reviewed for rev 4.1, before any prototype, so "expected" marks what has not been measured.

A part stays only if the keyboard would miss it, at a fair price in money, solder joints and ways to fail.

| Part | Decision | Why | What it costs |
|---|---|---|---|
| Key above the encoder (SW24) | **added in 4.0** | Print Screen fills the gap. All eight wires and 24 contacts on the right were taken, so it ties a whole row to GND and the firmware recognizes it: no wire, diode or chip | while it is held, the bottom row of the right half, its inner thumb key and the encoder button stay as they were. All eight contacts of that row at once would read as this key. The knob can be 14 mm wide at most |
| Encoder | **keep** | Volume straight away; scroll, tabs and screen brightness on the layers. It uses the free eighth column of the decoder | insulating tape under its body |
| Two inner keys, left only | **keep, may be left empty** | They use the same free column. On the right, that space is Print Screen and the encoder | they sit over the controller, which has to go underneath, and the socket of SW22 needs 0.6 mm filed off the pin header. Moving the controller does not solve it: 0.7 mm to the left puts the pins of the other side under the switch |
| One controller and an RJ45 cable | **keep** | Half the controllers, one firmware to flash. The plug locks, solders easily and, unlike TRRS, does not short its contacts while going in. See the table below | it looks like Ethernet and is not. The board says so on both faces |
| 74HC138 decoder | **keep** | Eight columns through three wires, with one diode per key and no ghosting | one SOIC-16 to solder |
| Key diodes | **changed in 3.3** | Each position takes a diode with leads or an SMD one. Before, a factory could not fit them, and SMD only would have taken the easy part from hand builders | the board was routed again |
| Fuse F1 | **keep** | A crushed or wrong cable does not pull down the 3.3 V of the controller | expected drop below 0.2 V |
| ESD parts D25, D26 | **keep, optional by hand** | The cable is touched by hands. The factory fits them for cents. Since 3.3 they protect the power wire too | the smallest joints on the board; the keyboard works without them |
| C1 on both halves | **changed in 3.3** | The ESD parts send a discharge into the 3.3 V, and the left half had no capacitor near them | one 100 nF capacitor |
| Pull-ups R1 to R3 | **keep** | On the left they pull up the rows that come back through the cable. On the right they keep the decoder inputs at a known level when the cable is out | the right half would work without them, but leaving them out would make the halves differ for no gain |
| Hotswap sockets | **keep** | Changing switches without desoldering | required on SW22 to SW24, optional on the rest |
| Seven screws, four clamps | **keep** | The three middle screws keep the board from bending under the keys (expected) | they go in before the switches |
| Wedges and magnetic ring recess | **keep, optional** | Tilt for the price of filament | none if not used |
| LED on the controller | **removed in 3.3** | It faces the bottom of the case | none |
| Self-test | **keep** | With 200 solder joints, a fault is likely. The test says where to look | firmware only |

## Which cable between the halves

Checked again for 4.0, against USB-C and headphone (TRRS) cables.

| | RJ45 | TRRS | USB-C |
|---|---|---|---|
| Wires for signals and power | 8 | 4 | 4 on many cables, more on full-featured ones |
| Electronics on the right half | 74HC138 | I2C expander | I2C expander, plus a regulator if it carries 5 V |
| Connecting it while powered | not recommended | can short 3.3 V to GND | not recommended |
| Soldering | eight pins at 2.54 mm | four or five large pins | pads at 0.5 mm |
| Wrong thing to plug it into | network port; passive PoE can destroy the controller | headphone output | charger or computer |
| Size and looks | the worst | good | the best |

RJ45 stays: it can be soldered by hand, and the matrix needs no protocol. For a keyboard sold assembled, USB-C would be the first choice.

## Ruled out

- **A display.** It was on the board up to 3.3. It added about 5% to the price and took the best position for a key.
- **Resistors in series with the cable lines**, against reflections and against someone plugging the keyboard into a network port. The outputs already run at the lowest drive (2 mA) with slow edges, and no resistor saves the controller from passive PoE. Twelve parts for little.
- **A controller on each half.** Two boards to buy and to flash, and a synchronization protocol, to remove one chip and three solder jumpers.
- **Wireless.** It needs another controller, a battery and other firmware on each half. That is a different keyboard.
- **Low-profile Choc switches.** Another plate, case and key spacing. The footprint library already includes them.
- **Zero-ohm resistors instead of JP1 to JP3.** Three drops of solder are quicker than three parts, and the self-test names a jumper that was forgotten.

## Tests

- ERC, DRC, and schematic-to-PCB parity pass with zero violations and zero unconnected nets.
- The test parses the KiCad netlist, simulates both halves, the cable, and the decoder, and runs the actual `matrix.c`: 195,488 situations covering all combinations of 1 to 4 contacts, plus Print Screen with every other key, with zero ghosting.
- The self-test is checked against more than 30 simulated build faults: each one must name the right part.
- `tools/check_fit.py` checks each half for bare pads under metal bodies, solder under the switches, and case standoffs touching solder, which DRC cannot see on a shared PCB.
- GitHub runs the board checks on every hardware change, and compiles and tests the firmware on every firmware change.
