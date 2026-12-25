# Contributing

Issues and pull requests are welcome in English, Portuguese or Chinese.

**The most useful contribution is a [build report](https://github.com/gqat/lunet/issues/new?template=build-report.yml).** No Lunet has been confirmed working yet: which parts fit, what you measured and what confused you matter more than code.

## Where to change what

The files in `hardware/` are generated. Change the source and run the script, otherwise the next run erases your edit.

| To change | Edit | Then run |
|---|---|---|
| Key positions, pin map, screw holes, factory part numbers | `tools/design.py` | `tools/build.sh` (needs `ROUTE=1` and `FREEROUTING` when parts move) |
| Schematic | `tools/make_schematic.py` | `tools/build.sh` |
| Footprints | `tools/make_footprints.py` | `tools/build.sh` |
| Gerbers, factory BOM and placement files, schematic PDF | nothing: they come from the board | `tools/export_fab.sh` |
| Case | `case/make_case.py` | `python case/make_case.py` (needs `cadquery` and `shapely`) |
| Key map | `firmware/qmk/lunet/layers.h` | QMK, see below |
| VIA and Vial definitions | `firmware/qmk/lunet/keyboard.json` or `tools/make_via.py` | `python tools/make_via.py` |
| Display drawings | `firmware/qmk/lunet/art.h`, one character per pixel | the display test |

The scripts expect KiCad 10 in its default Windows folder. Elsewhere, set `KICAD_BIN` (folder of `kicad-cli`), `KICAD_PY` (the Python that has `pcbnew`) and `PY`:

```bash
KICAD_BIN=/usr/bin KICAD_PY=python3 PY=python3 bash tools/check.sh
```

## Before opening a pull request

| Changed | Run |
|---|---|
| `hardware/` or `tools/` | `bash tools/check.sh` and `bash tools/check_generated.sh` |
| `firmware/` | the commands of the `matrix-test` job in [`firmware.yml`](.github/workflows/firmware.yml): any C compiler, no keyboard needed |

GitHub runs the same checks on every pull request. A firmware fix should come with a test that fails without it: the tests in `firmware/test/` run the real firmware against a simulated board.

A change in the text of `README.md` or `docs/assembly.md` also goes in the `.pt-BR` and `.zh-CN` versions. If you do not write one of the languages, say so in the pull request.

Contributions are published under the licenses of the project: [CERN-OHL-P v2](LICENSE) for hardware and documentation, [GPL-2.0-or-later](firmware/LICENSE) for firmware.
