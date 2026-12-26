# Contributing

Issues and pull requests welcome, in English.

**The most useful contribution is a [build report](https://github.com/gqat/lunet/issues/new?template=build-report.yml).** No Lunet is confirmed working yet. Which parts fit, what you measured and what was unclear matter more than code.

## Where to change what

`hardware/` is generated. Edit the source and run the script, or the next run overwrites your change.

| To change | Edit | Then run |
|---|---|---|
| Key positions, pin map, screw holes, factory part numbers | `tools/design.py` | `tools/build.sh` (needs `ROUTE=1` and `FREEROUTING` when parts move), then `tools/export_fab.sh`; `case/make_case.py` too if keys or holes moved |
| Schematic | `tools/make_schematic.py` | `tools/build.sh` |
| Footprints | `tools/make_footprints.py` | `tools/build.sh` |
| Gerbers, factory BOM and placement files, schematic PDF | nothing: they come from the board | `tools/export_fab.sh` |
| Case | `case/make_case.py` | `python case/make_case.py` (needs `cadquery` and `shapely`) |
| Key map | `firmware/qmk/lunet/layers.h` | `python tools/make_vil.py`. The drawings keep their own labels: edit and run `tools/make_images.py` and `tools/make_layout_pdf.py`. Then [compile with QMK](docs/firmware.md#build-it-yourself) |
| VIA and Vial definitions | `firmware/qmk/lunet/keyboard.json` or `tools/make_via.py` | `python tools/make_via.py`, then `python tools/make_vil.py` |

The scripts expect KiCad 10 in its default Windows folder. Elsewhere, set `KICAD_BIN` (folder of `kicad-cli`), `KICAD_PY` (the Python that has `pcbnew`) and `PY`:

```bash
KICAD_BIN=/usr/bin KICAD_PY=python3 PY=python3 bash tools/check.sh
```

## Before opening a pull request

| Changed | Run |
|---|---|
| `hardware/` or `tools/` | `bash tools/check.sh` and `bash tools/check_generated.sh` |
| `firmware/` | the commands of the `matrix-test` job in [`firmware.yml`](.github/workflows/firmware.yml): any C compiler, no keyboard needed |

GitHub runs these on pull requests that touch those files. A firmware fix should come with a test that fails without it; `firmware/test/` runs the real firmware on a simulated board.

Contributions are published under the licenses of the project: [CERN-OHL-P v2](LICENSE) for hardware and documentation, [GPL-2.0-or-later](firmware/LICENSE) for firmware.
