# Changelog

The first two numbers follow the PCB revision printed on the board; the third changes with the firmware, files or documentation only.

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
