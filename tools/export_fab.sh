#!/usr/bin/env bash
# Gerbers + furacao -> hardware/fabrication/lunet-gerbers.zip; esquematico em PDF.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; rm -rf build/fab; mkdir -p build/fab hardware/fabrication
"$KB/kicad-cli" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask -o build/fab/ hardware/lunet.kicad_pcb >/dev/null
"$KB/kicad-cli" pcb export drill --excellon-separate-th -o build/fab/ hardware/lunet.kicad_pcb >/dev/null
"$KB/kicad-cli" sch export pdf -o docs/esquematico.pdf hardware/lunet.kicad_sch >/dev/null
"${PY:-python}" - <<'P'
import zipfile,pathlib
with zipfile.ZipFile("hardware/fabrication/lunet-gerbers.zip","w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(pathlib.Path("build/fab").iterdir()): z.write(f,f.name); print(f.name,f.stat().st_size)
P
