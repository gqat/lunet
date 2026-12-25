# Design decisions

Why each part is on the board, and what would replace it. Reviewed for rev 3.3, before the first prototype: "expected" marks what nobody has measured yet.

A part stays only if it does something the keyboard would miss, at a fair price in money, solder joints and ways to fail.

| Part | Decision | Why | What it costs |
|---|---|---|---|
| OLED display | **keep, optional** | It shows the self-test, the layer and Caps Lock, and uses no extra wire. The knob next to it already needs the space | about 5% of the price. After a few weeks many people stop looking at it, so nothing depends on it: without a display the self-test types its result |
| Encoder | **keep** | Volume, scroll, tabs and screen brightness without a layer. It uses the free eighth column of the decoder | insulating tape under its body |
| Two inner keys, left only | **keep, may be left empty** | They use the same free column. On the right, that space is the encoder | they sit over the controller, which has to go underneath, and the socket of SW22 needs 0.6 mm filed off the pin header. Moving the controller does not solve it: 0.7 mm to the left puts the pins of the other side under the switch |
| One controller and an RJ45 cable | **keep** | Half the controllers, one firmware to flash. The plug locks, and does not short its contacts while being pulled out, as TRRS does | it looks like Ethernet and is not. The board says so on both faces |
| 74HC138 decoder | **keep** | Eight columns through three wires, with one diode per key and no ghosting | one SOIC-16 to solder |
| Key diodes | **changed in 3.3** | Each position takes a diode with leads or an SMD one. Before, a factory could not fit them, and SMD only would have taken the easy part from hand builders | the board was routed again |
| Fuse F1 | **keep** | A crushed or wrong cable does not pull down the 3.3 V of the controller | expected drop below 0.2 V |
| ESD parts D25, D26 | **keep, optional by hand** | The cable is touched by hands. The factory fits them for cents. Since 3.3 they protect the power wire too | the smallest joints on the board; the keyboard works without them |
| C1 on both halves | **changed in 3.3** | The ESD parts send a discharge into the 3.3 V, and the left half had no capacitor near them | one 100 nF capacitor |
| Pull-ups R1 to R3 | **keep** | On the left they pull up the rows that come back through the cable. On the right, the two display lines | R3 does nothing on the right, but leaving it out would make the halves differ for no gain |
| Hotswap sockets | **keep** | Changing switches without desoldering | required on two keys, optional on the others |
| Seven screws, four clamps | **keep** | The three middle screws keep the board from bending under the keys (expected) | they go in before the switches |
| Wedges and magnetic ring recess | **keep, optional** | Tilt for the price of filament | none if not used |
| LED on the controller | **removed in 3.3** | It faces the bottom of the case | none |
| Self-test | **keep** | A build with 200 joints fails somewhere. It says where to look | firmware only |

## Considered and rejected

- **Resistors in series with the cable lines**, against reflections and against someone plugging the keyboard into a network port. The outputs already run at the lowest drive (2 mA) with slow edges, and no resistor saves the controller from passive PoE. Twelve parts for little.
- **A controller on each half.** Two boards to buy and to flash, and a synchronization protocol, to remove one chip and three solder jumpers.
- **Wireless.** It needs another controller, a battery and other firmware on each half. That is another keyboard.
- **Low-profile Choc switches.** Another plate, case and key spacing. The footprint library already has them for whoever wants to start.
- **Zero-ohm resistors instead of JP1 to JP3.** Three drops of solder are quicker than three parts, and the self-test names a jumper that was forgotten.
