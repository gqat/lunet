# Changelog

The first two numbers follow the PCB revision printed on the board; the third changes with the firmware, files or documentation only.

## Unreleased

### Fixed

- The paper template labels the right thumb key Alt, not AltGr.

### Removed

- The `abnt2` firmware variant. Use `default` or `vial`, with the computer set to a US layout.
- The Portuguese and Chinese translations of the README and manuals. Documentation is in English only.

### Changed

- Shorter README: the layout, the keymap and the build overview are now in [docs/about.md](docs/about.md).

## 4.1.0

New PCB, routed again, and new case parts. Do not mix its files with those of 4.0. A 4.0 board needs the 4.0 firmware.

### Changed

- The knob now sits halfway between Print Screen and the network connector. It moved 1.7 mm down, and the connector 0.8 mm up on both halves.
- The controller uses GP13 instead of GP10, whose hole was in the way: solder single pins at GP9 and GP13.
- Shorter README: the Vial steps are now in the [firmware manual](docs/firmware.md).

## 4.0.0

New PCB, routed again. Do not mix its files with those of 3.3. The case bases are the same; the right switch plate is new.

### Added

- **Print Screen** has a key of its own, above the encoder (SW24, right half): 45 keys in total. It needs no extra wire, diode or chip.
- `firmware/lunet.vil`: the default keymap as a Vial layout, to see and change the keys in Vial without owning the keyboard.
- **Redo** (Ctrl + Y) on the NAV layer, next to Paste.
- Comparison of network, headphone and USB-C cables in the [design decisions](docs/design-decisions.md).

### Changed

- The knob can be 14 mm wide at most: a wider one rubs against the new key.
- The self-test types its result, and names the new key.
- Shorter README. The firmware manual, the full comparison and the cost table are now separate pages in `docs/`.
- New pictures, all made from the CAD files.
- The right switch plate is flat: it prints faster and without the display frame.

### Removed

- The display, with its connector, drawings, settings and layer animations.

## 3.3.0

New PCB, routed again. Do not mix its files with those of 3.2. The case is the same.

### Added

- `vial` firmware variant: remap in Vial, without loading a file.
- **Win + T** chooses the encoder type (20 or 30 clicks) without an app.
- [Why each part is on the board](docs/design-decisions.md), and what was rejected.

### Changed

- Each key diode position takes either a 1N4148 with leads or an SMD 1N4148W. A factory can now fit every diode, and hand builders keep the easy part.
- All SMD parts are on one face, so factory assembly needs only one side.
- The fused power wire of the cable now has ESD protection too, on a channel of D25 that was unused.
- C1 is fitted on both halves, next to the ESD parts.
- The `via` firmware variant is gone: `default` (US) is now editable in VIA too, like `abnt2`.
- VIA shows the thumb keys at their real angle.
- All comments in the scripts are in English.

### Fixed

- Factory assembly: U2, D25 and D26 had a rotation that JLCPCB reads differently from KiCad, and the solder paste layers were missing from the Gerbers.
- Assembly guide: list of tools, direction of every SMD part, how to test the inner sockets, and the first power-on without a display.
- Assembly guide: the socket of SW22 and the pin header of the controller overlap by about 0.5 mm. The guide now says where to file the header. This also applies to 3.2.
- Flashing another variant of the same release kept the keymap of the previous one.
- Solder paste openings of the switch sockets removed: on the right half they fell under the switches.

### Removed

- Control of the LED on the RP2040-Zero: it faces the bottom of the case and nobody sees it.

## 3.2.1

The PCB is the same as 3.2: boards and Gerbers of 3.2 remain valid.

### Fixed

- Display: a missing or late display could pass for a present one, and then never be set up.
- Display: the saved brightness was lost when the display was unplugged and plugged back.
- Self-test: a 30-click encoder resting between pulses was reported as `STUCK DOWN` before being turned.
- The LED of the controller stayed on while the computer slept.

### Added

- Factory assembly: LCSC part numbers in the parts lists of both halves.
- Every change to the hardware is now checked on GitHub: ERC, DRC, mechanical fit, and whether the Gerbers and factory files match the KiCad project.
- Releases include the Gerbers, factory files, case, VIA definition, schematic and paper template, with checksums.
- Contribution guide, changelog, and forms for build reports and problems.

## 3.2.0 (2026-12-23)

- PCB: orientation marks for the RP2040-Zero.
- Case: sturdier standoffs and a USB fit test piece.
- Factory assembly files for each half.
- Firmware: no false display detection without the right half, late display setup, clearer self-test.

## 3.1 (2026-12-23)

- Self-test that names the part to check.
- Resettable fuse and ESD protection on the cable lines.
- ABNT2 firmware variant.

## 3.0 (2026-12-23)

- 3×6 layout with 44 keys, OLED display on the right half, new case and documentation in English, Portuguese and Chinese.
