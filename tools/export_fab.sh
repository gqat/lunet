#!/usr/bin/env bash
# Gerbers + furacao -> hardware/fabrication/lunet-gerbers.zip; BOM/CPL SMD (JLCPCB) por metade; esquematico em PDF.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; rm -rf build/fab; mkdir -p build/fab hardware/fabrication
"$KB/kicad-cli" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask -o build/fab/ hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" pcb export drill --excellon-separate-th -o build/fab/ hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" pcb export pos --format csv --units mm --smd-only --side both -o build/pos.csv hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" sch export pdf -o docs/schematic.pdf hardware/lunet.kicad_sch >/dev/null & P+=($!)
for p in "${P[@]}"; do wait "$p"; done
"${PY:-python}" - <<'P'
import collections, csv, pathlib, sys, zipfile
sys.path.insert(0, "tools")
from design import LEFT, RIGHT, NAME, LCSC
with zipfile.ZipFile(f"hardware/fabrication/{NAME}-gerbers.zip","w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(pathlib.Path("build/fab").iterdir()): z.write(f,f.name); print(f.name,f.stat().st_size)
rows = list(csv.DictReader(open("build/pos.csv", encoding="utf8")))
for half, skip in (("left", RIGHT), ("right", LEFT)):
    kept = [r for r in rows if r["Ref"] not in skip]
    cpl = pathlib.Path(f"hardware/fabrication/{NAME}-cpl-{half}.csv")
    with open(cpl, "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(["Designator","Mid X","Mid Y","Layer","Rotation"])
        for r in kept:
            w.writerow([r["Ref"], f"{float(r['PosX']):.4f}mm", f"{float(r['PosY']):.4f}mm",
                        "Top" if r["Side"]=="top" else "Bottom", f"{float(r['Rot'])%360:g}"])
    grp = collections.defaultdict(list)
    for r in kept: grp[(r["Val"], r["Package"])].append(r["Ref"])
    bom = pathlib.Path(f"hardware/fabrication/{NAME}-bom-{half}.csv")
    with open(bom, "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(["Comment","Designator","Footprint","LCSC Part #"])
        for (val, pkg), refs in sorted(grp.items(), key=lambda kv: kv[1][0]):
            w.writerow([val, ",".join(sorted(refs)), pkg, LCSC[val]])
    print(f"{cpl.name}: {len(kept)} pecas SMD; {bom.name}: {len(grp)} itens")
P
