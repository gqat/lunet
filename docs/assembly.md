# Assembly

Both halves use the **same PCB**. On the left half, the top face is `F` (jumpers labeled *RIGHT ONLY*). On the right half, flip the board over: the top face is `B` (74HC138 and the RP2040-Zero outline).

## What goes on each half

| Part | Left | Right |
|---|:---:|:---:|
| D1 to D21, SW1 to SW21, J1 | yes | yes |
| D22 to D24, R1 to R3 (10k) | yes | yes |
| F1 (200 mA resettable fuse), D25 and D26 (SRV05-4) | yes | yes |
| SW22 and SW23 (two inner keys) | yes | **no** |
| U1 (RP2040-Zero) | yes | **no** |
| ENC1 (EC11 encoder) | **no** | yes |
| DS1 (OLED display, optional) | **no** | yes |
| U2 (74HC138D), C1 (100 nF), C2 (10 µF) | **no** | yes |
| JP1 to JP3 | **open** | **bridged with solder** |

F1 is required: the cable is powered through it. D25 and D26 protect the cable lines against static discharge; the keyboard works without them.

## Before ordering parts

- **USB fit:** print `lunet_test_usb.stl` (2 g) and try your cable in it before printing the whole case.

- **Test the size on paper:** print [`layout-1-1.pdf`](layout-1-1.pdf) at 100% scale and check the 100 mm ruler.
- **RJ45:** 8P8C, 90°, THT, Amphenol 54602 / Ninigi GE footprint: two rows of 4 pins at 2.54 mm pitch and two 3.2 mm locating pegs spaced 11.43 mm apart. Models with LEDs do not fit. Prefer the unshielded plastic version.
- **Switches:** 5-pin.
- **RP2040-Zero:** version without pre-soldered headers.
- **Encoder:** push-button EC11, 5-pin, 15 mm shaft. Both 20 clicks/20 pulses and 30 clicks/15 pulses work; the second needs a setting (see the README).
- **Display (optional):** 0.49" OLED, 64x32, I2C, SSD1306 or SSD1315, with 4 pins at 2.54 mm pitch and a board no larger than 14.9 x 16.6 mm. **Check the pin order: GND, VCC, SCL, SDA.** Some modules swap GND and VCC, and connecting those directly destroys the display.

## Step by step

1. **SMD.** On both halves: D22 to D24 (`F` side); R1 to R3, F1, D25, and D26 (`B` side). On the right only: U2, C1, and C2 (`B` side). Every part has its name on the PCB. Pin 1 of U2 is marked.
2. **Right half:** bridge JP1, JP2, and JP3 with a solder blob.
3. **Hotswap sockets** on the bottom face, inside the white silkscreen outline. SW22 and SW23 require sockets; on all other keys they are optional and the switch can be soldered directly.
4. **Diodes D1 to D21** on the top face. The cathode band faces the white bar, toward the **square** pad.
5. **Solder J1 (RJ45)** on the top face on both halves, with the opening facing outward, and run the [multimeter test](#multimeter-test). Do it now: later the controller hides the pads.
6. **Left half, RP2040-Zero:** mounts **underneath** the PCB, below SW22 and SW23, with the USB port on the top edge.
   1. Solder and test the SW22 and SW23 hotswap sockets first: once installed, the controller covers both.
   2. Solder two 1x9 pin headers (sides) and one 1x2 header (GP9 and GP10, on the edge opposite the USB port) to the module, then solder them all to the PCB; the plastic body of the header acts as the spacer. **Never seat the module flush against the PCB:** there is about 0.7 mm of clearance to the sockets.
   3. Trim flush any pins protruding through the top face where the switches sit.
7. **Right half, encoder:** put a piece of insulating tape (Kapton) under its body, then solder it on the top face, including both side tabs.
   **Display:** solder an 8.5 mm 1x4 female socket to the PCB, with GND on the square pad, and a 1x4 pin header to the module. Plug the module in after the switch plate is on. The height is deliberate: flush with the PCB, the knob would hide the screen. The keyboard works without it.
8. **Switches, before the case:** put the switch plate over the PCB and press the switches in, holding each hotswap socket from below with a finger. Pressing without support can tear the socket off.
9. **Case:** lower the set into the bottom case. Fasten three M2 x 8 screws through the plate holes near the middle and index columns. In the other four holes (two by the pinky, one between the first two thumb keys, one beside the RJ45), insert a `lunet_clamp` with the flange up and an M2 x 12 screw: it keeps the plate from lifting.
10. **Keycaps and knob.** On the left half, SW1 to SW21 sit rotated 180° relative to the right half. This is normal.

## 3D-printed case

| File | Description | Quantity |
|---|---|:---:|
| `lunet_base_left.stl`, `lunet_base_right.stl` | bottom case with seven M2 standoffs | 1 each |
| `lunet_plate_left.stl`, `lunet_plate_right.stl` | switch plate, 1.5 mm | 1 each |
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
3. The self-test appears on the display. Press every key once and turn the knob both ways. If something is missing, the display names the part.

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
| Display stays dark | Module pin order, or an address other than `0x3C` (change `OLED_DISPLAY_ADDRESS`) |
| Display image is upside down | Set `LUNET_OLED_ROTATION` to `OLED_ROTATION_180` in `config.h` |
| Encoder does not turn, but push button works | D22 or D23 reversed on the right half |
