# Design decisions

Why each part is on the board, and what would replace it. Reviewed for rev 4.0, before the first prototype: "expected" marks what nobody has measured yet.

A part stays only if it does something the keyboard would miss, at a fair price in money, solder joints and ways to fail.

| Part | Decision | Why | What it costs |
|---|---|---|---|
| Key above the encoder (SW24) | **added in 4.0** | The empty space there now holds Print Screen. All eight wires and all 24 contacts of the right half were taken, so the key ties a whole row to GND and the firmware recognizes the pattern: no wire, diode or chip | while it is held, the bottom row of the right half, its inner thumb key and the encoder button stay as they were. All eight contacts of that row at once would read as this key. The knob can be 14 mm wide at most |
| Encoder | **keep** | Volume, scroll, tabs and screen brightness without a layer. It uses the free eighth column of the decoder | insulating tape under its body |
| Two inner keys, left only | **keep, may be left empty** | They use the same free column. On the right, that space is Print Screen and the encoder | they sit over the controller, which has to go underneath, and the socket of SW22 needs 0.6 mm filed off the pin header. Moving the controller does not solve it: 0.7 mm to the left puts the pins of the other side under the switch |
| One controller and an RJ45 cable | **keep** | Half the controllers, one firmware to flash. The plug locks, is easy to solder, and does not short its contacts while going in, as TRRS does. See the comparison below | it looks like Ethernet and is not. The board says so on both faces |
| 74HC138 decoder | **keep** | Eight columns through three wires, with one diode per key and no ghosting | one SOIC-16 to solder |
| Key diodes | **changed in 3.3** | Each position takes a diode with leads or an SMD one. Before, a factory could not fit them, and SMD only would have taken the easy part from hand builders | the board was routed again |
| Fuse F1 | **keep** | A crushed or wrong cable does not pull down the 3.3 V of the controller | expected drop below 0.2 V |
| ESD parts D25, D26 | **keep, optional by hand** | The cable is touched by hands. The factory fits them for cents. Since 3.3 they protect the power wire too | the smallest joints on the board; the keyboard works without them |
| C1 on both halves | **changed in 3.3** | The ESD parts send a discharge into the 3.3 V, and the left half had no capacitor near them | one 100 nF capacitor |
| Pull-ups R1 to R3 | **keep** | On the left they pull up the rows that come back through the cable. On the right they keep the decoder inputs at a known level when the cable is out | the right half would work without them, but leaving them out would make the halves differ for no gain |
| Hotswap sockets | **keep** | Changing switches without desoldering | required on two keys, optional on the others |
| Seven screws, four clamps | **keep** | The three middle screws keep the board from bending under the keys (expected) | they go in before the switches |
| Wedges and magnetic ring recess | **keep, optional** | Tilt for the price of filament | none if not used |
| LED on the controller | **removed in 3.3** | It faces the bottom of the case | none |
| Self-test | **keep** | A build with 200 joints fails somewhere. It says where to look | firmware only |

## Which cable between the halves

Reviewed again for 4.0, with USB-C and headphone (TRRS) cables as the alternatives.

| | RJ45 | TRRS | USB-C |
|---|---|---|---|
| Wires for signals and power | 8 | 4 | 4 on many cables, more on full-featured ones |
| Electronics on the right half | 74HC138 | I2C expander | I2C expander, plus a regulator if it carries 5 V |
| Connecting it while powered | not recommended | can short 3.3 V to GND | not recommended |
| Soldering | eight pins at 2.54 mm | four or five large pins | pads at 0.5 mm |
| Wrong thing to plug it into | network port; passive PoE can destroy the controller | headphone output | charger or computer |
| Size and looks | the worst | good | the best |

RJ45 stays because the board is meant to be soldered by hand, and because the matrix is read without a protocol. For a keyboard sold assembled, USB-C would be the first choice.

## Considered and rejected

- **A display.** It was on the board up to 3.3. After a few weeks most people stop looking at it, it cost about 5% of the price, and it took the best spot for a key.
- **Resistors in series with the cable lines**, against reflections and against someone plugging the keyboard into a network port. The outputs already run at the lowest drive (2 mA) with slow edges, and no resistor saves the controller from passive PoE. Twelve parts for little.
- **A controller on each half.** Two boards to buy and to flash, and a synchronization protocol, to remove one chip and three solder jumpers.
- **Wireless.** It needs another controller, a battery and other firmware on each half. That is another keyboard.
- **Low-profile Choc switches.** Another plate, case and key spacing. The footprint library already has them for whoever wants to start.
- **Zero-ohm resistors instead of JP1 to JP3.** Three drops of solder are quicker than three parts, and the self-test names a jumper that was forgotten.
