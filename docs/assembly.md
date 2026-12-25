# Assembly

Both halves use the **same PCB**. On the left half, the top face is `F` (jumpers labeled *RIGHT ONLY*). On the right half, flip the board over: the top face is `B` (74HC138 and the RP2040-Zero outline).

![The two faces of the same board: left half and right half](img/boards.jpg)

![The left half taken apart: keycaps, switches, switch plate, board, controller and case](img/exploded.jpg)

## What goes on each half

| Part | Left | Right |
|---|:---:|:---:|
| D1 to D21, SW1 to SW21, J1 | yes | yes |
| D22, D23, R1 to R3 (10k), C1 (100 nF) | yes | yes |
| D24 (encoder button) | **no** | yes |
| F1 (200 mA resettable fuse), D25 and D26 (SRV05-4) | yes | yes |
| SW22 and SW23 (two inner keys; may be left empty) | yes | **no** |
| U1 (RP2040-Zero) | yes | **no** |
| ENC1 (EC11 encoder) | **no** | yes |
| DS1 (OLED display, optional) | **no** | yes |
| U2 (74HC138D), C2 (10 µF) | **no** | yes |
| JP1 to JP3 | **open** | **bridged with solder** |

F1 is required: the cable is powered through it. D25 and D26 protect the cable lines against static discharge; the keyboard works without them.

## Before ordering parts

- **Tools:** soldering iron with a fine tip, solder, flux, tweezers, flush cutters, a small flat file, multimeter, Kapton tape, and a PH0 screwdriver whose shaft is at most 3 mm wide.
- **USB fit:** print `lunet_test_usb.stl` (2 g) and try your cable in it before printing the whole case.
- **Test the size on paper:** print [`layout-1-1.pdf`](layout-1-1.pdf) at 100% scale and check the 100 mm ruler.
- **RJ45:** 8P8C, 90°, THT, Amphenol 54602 / Ninigi GE footprint: two rows of 4 pins at 2.54 mm pitch and two 3.2 mm locating pegs spaced 11.43 mm apart. Models with LEDs do not fit. Prefer the unshielded plastic version.
- **Switches:** 5-pin.
- **RP2040-Zero:** version without pre-soldered headers.
- **Encoder:** push-button EC11, 5-pin, 15 mm shaft. Both 20 clicks/20 pulses and 30 clicks/15 pulses work; the second needs a setting (see the README).
- **Display (optional):** 0.49" OLED, 64x32, I2C, SSD1306 or SSD1315, with 4 pins at 2.54 mm pitch and a board no larger than 14.9 x 16.6 mm. **Check the pin order: GND, VCC, SCL, SDA.** Some modules swap GND and VCC, and connecting those directly destroys the display.

## Step by step

1. **SMD.** All on the `B` side. On both halves: D22, D23, R1 to R3, C1, F1, D25, and D26. On the right only: D24, U2, and C2. Every part has its name on the PCB. **Check the direction:** the band (cathode) of D22 to D24 goes to the closed end of the white outline, and pin 1 of U2, D25, and D26 to the mark. D25 or D26 the wrong way round shorts 3V3 to GND.
   **To have them soldered at the factory:** [`hardware/fabrication/`](../hardware/fabrication) has a parts list (`lunet-bom-*.csv`) and a placement file (`lunet-cpl-*.csv`) for each half, in JLCPCB's column format. The parts are already chosen (LCSC codes) and all sit on one face, `B` (*Bottom*), which includes the key diodes D1 to D21: skip step 4. Each half is a separate order. The files have not been used in an order yet, so check the position and rotation of every part in the preview, above all U2, D25, and D26.
2. **Right half:** bridge JP1, JP2, and JP3 with a solder blob.
3. **Hotswap sockets** on the bottom face, inside the white silkscreen outline. SW22 and SW23 have no outline: there the socket sits over the two 3 mm holes and leaves the 4 mm center hole free. SW22 and SW23 require sockets; on all other keys they are optional and the switch can be soldered directly.
4. **Diodes D1 to D21.** Each position takes one diode, of either type: a 1N4148 with leads, on the top face, or a 1N4148W (SMD) on the `B` side. The cathode band faces the white bar, toward the **square** pad.
5. **Solder J1 (RJ45)** on the top face on both halves, with the opening facing outward, and run the [multimeter test](#multimeter-test). Do it now: later the controller hides the pads.
6. **Left half, RP2040-Zero:** mounts **underneath** the PCB, below SW22 and SW23, with the USB port toward the top edge and the **component side (USB connector, BOOT and RESET buttons) facing away from the PCB**, toward the case floor. The flat side of the module faces the PCB. Looking at the underside of the board with the top edge away from you, the module's 5V pin is at the top left and GP0 at the top right.
   1. Solder the SW22 and SW23 hotswap sockets first and test them: with a switch plugged in, the multimeter beeps between its two contacts only while you press it. Once installed, the controller covers both.
   2. Solder two 1x9 pin headers (sides) and one 1x2 header (GP9 and GP10, on the edge opposite the USB port) to the module. **The short side of each pin (3 mm) goes into the module.** The long side goes through the PCB and is trimmed. The other way round, the pins stick out below the module beyond the 7.6 mm of room in the case. The plastic body of the header sits between module and PCB and acts as the spacer. **Never seat the module flush against the PCB:** even with the spacer, only about 0.7 mm is left to the sockets. **File the plastic next to pins GP2 to GP6 by 0.6 mm, on the side that faces the middle of the module:** the SW22 socket needs that space (0.55 mm by the drawings). Before soldering, the header must sit flat on the PCB. Not needed if SW22 stays empty and has no socket.
   3. **Check before soldering to the PCB:** the module's 5V pin is over the **square** pad, GP0 is over the pad marked **GP0**, and you can see the BOOT and RESET buttons. The PCB is marked `5V`, `GND`, `3V3`, `GP0`, `USB`, and `PARTS FACE OUT`.
   4. Solder, then trim flush the pins protruding through the top face, where the switches sit.
7. **Right half, encoder:** put a piece of insulating tape (Kapton) under its body, then solder it on the top face, including both side tabs.
   **Display:** solder an 8.5 mm 1x4 female socket to the row of four holes near the top edge, and a 1x4 pin header to the back of the module. GND goes on the square pad: a module plugged in backwards is destroyed. Plug the module in after the switch plate is on. The height is deliberate: flush with the PCB, the knob would hide the screen. The keyboard works without it.
8. **Switches and three screws, before the case.** Three M2 x 8 screws go through the plate holes near the middle and index columns, and their heads rest on the PCB, under the plate. With the neighboring switches in place, a 3.8 to 4 mm head no longer passes: two switch bodies (15.6 mm) leave only 3.45 mm between them. So follow this order:
   1. Put the switch plate over the PCB and press in SW1, SW6, SW13, and SW18, at the corners. This holds the plate in position.
   2. Drop the three M2 x 8 screws into their holes.
   3. Press in the remaining switches. Hold each hotswap socket from below with a finger: pressing without support can tear the socket off. Without sockets, solder the switches now. Do not rest the board on the screw tips.
9. **Case:** lower the set into the bottom case, guiding the three screw tips into the standoffs. Tighten the M2 x 8 screws with a screwdriver whose tip and shaft are at most 3 mm wide (a PH0, for example). In the other four holes (two by the pinky, one between the first two thumb keys, one beside the RJ45), insert a `lunet_clamp` with the flange up and an M2 x 12 screw: it keeps the plate from lifting.
10. **Keycaps and knob.** On the left half, SW1 to SW21 sit rotated 180° relative to the right half. This is normal.

## 3D-printed case

| File | Description | Quantity |
|---|---|:---:|
| `lunet_base_left.stl`, `lunet_base_right.stl` | bottom case with seven M2 standoffs | 1 each |
| `lunet_plate_left.stl`, `lunet_plate_right.stl` | switch plate, 1.5 mm; the right one has the display frame | 1 each |
| `lunet_clamp.stl` | bushing that holds the switch plate down; print with the flange on the bed | 8 |
| `lunet_test_usb.stl` | USB corner of the left case, to test the cable first | 1 |
| `lunet_wedge10_left.stl`, `lunet_wedge10_right.stl` | 10° tenting wedge, optional | 1 each |

0.2 mm layer height, 4 perimeters. The standoff holes are 1.7 mm so the M2 screws cut their own threads. The bottom case has recesses for four 8 mm feet and a 56 mm MagSafe ring.

## Multimeter test

In continuity mode, before soldering the RP2040-Zero:

- 3V3 and GND must **not** beep on either half.
- With the cable connected, GND and 3V3 on one half must beep with their counterparts on the other half.

Use a **straight-through** cable (both ends wired in the same color order). A crossover cable will not work.

## First power-on

1. Flash the firmware: hold **BOOT** while plugging in USB, then copy the `.uf2` file onto the `RPI-RP2` drive. The BOOT button is reachable through the slot under the left case.
2. Unplug USB, connect the two halves, and plug USB back in. Always connect the network cable with USB unplugged.
3. The self-test appears on the display. Press every key once and turn the knob both ways. If something is missing, the display names the part. Without a display, open a text editor, press **Win + B**, do the same, and hold any key for 2 seconds: the keyboard types the result.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| **Any key or half that does not respond** | **Run the self-test (Win + B): it names the part** |
| Single key does not respond | Reversed diode or cold solder joint on the switch |
| Entire row on the right half does not respond | JP1, JP2, or JP3 left open |
| Right half completely dead | Crossover cable, reversed 74HC138, or cold joint on F1 |
| Right-half columns in the wrong order | Cold solder joint on pins 1 to 3 of the 74HC138 |
| Encoder only responds every second click | It is a 30-click type: set `LUNET_ENCODER_30` to `1`, or change it in VIA |
| Encoder turns backwards | Change `LUNET_ENCODER_CW` to `0` in `config.h` |
| Display stays dark | Module pin order, or an address other than `0x3C` (add `#define OLED_DISPLAY_ADDRESS 0x3D` to `config.h`) |
| Display image is upside down | Set `LUNET_OLED_ROTATION` to `OLED_ROTATION_180` in `config.h` |
| Encoder does not turn, but push button works | D22 or D23 reversed on the right half |

## Estimated cost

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

A keyboard uses 2 of the 5 boards, so the batch covers two and leaves one spare. The two-keyboard figure splits the PCB cost in half and counts everything else, shipping included, once per keyboard. All of this is for soldering by hand: factory assembly is a separate order for each half, with its own boards and fees. The [bill of materials](bom.csv) separates researched prices from estimates.
