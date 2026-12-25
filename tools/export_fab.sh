#!/usr/bin/env bash
# Gerbers + furacao -> hardware/fabrication/lunet-gerbers.zip; BOM/CPL SMD (JLCPCB) por metade; esquematico em PDF.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; rm -rf build/fab; mkdir -p build/fab hardware/fabrication
"$KB/kicad-cli" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask -o build/fab/ hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" pcb export drill --excellon-separate-th -o build/fab/ hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" pcb export pos --format csv --units mm --side both -o build/pos.csv hardware/lunet.kicad_pcb >/dev/null & P+=($!)
"$KB/kicad-cli" sch export pdf -o docs/schematic.pdf hardware/lunet.kicad_sch >/dev/null & P+=($!)
for p in "${P[@]}"; do wait "$p"; done
"${PY:-python}" - <<'P'
import collections, csv, pathlib, sys, zipfile
# A JLCPCB conta o angulo da face de baixo pelo outro lado e desenha CIs deitados, com o pino 1 embaixo a esquerda
def angle(r):
    a = float(r["Rot"]) if r["Side"] == "top" else 180 - float(r["Rot"])
    return (a - 90 * r["Package"].startswith(("SOT-23", "SOIC"))) % 360
sys.path.insert(0, "tools")
from design import LEFT, RIGHT, NAME, LCSC
with zipfile.ZipFile(f"hardware/fabrication/{NAME}-gerbers.zip","w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(pathlib.Path("build/fab").iterdir()): z.write(f,f.name); print(f.name,f.stat().st_size)
rows = list(csv.DictReader(open("build/pos.csv", encoding="utf8")))
for r in rows:
    if r["Val"] == "1N4148": r["Side"] = "bottom"   # diodo de tecla: footprint na face F, pads SMD na B
for half, skip in (("left", RIGHT), ("right", LEFT)):
    kept = [r for r in rows if r["Ref"] not in skip and r["Val"] in LCSC]
    cpl = pathlib.Path(f"hardware/fabrication/{NAME}-cpl-{half}.csv")
    with open(cpl, "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(["Designator","Mid X","Mid Y","Layer","Rotation"])
        for r in kept:
            w.writerow([r["Ref"], f"{float(r['PosX']):.4f}mm", f"{float(r['PosY']):.4f}mm",
                        "Top" if r["Side"]=="top" else "Bottom", f"{angle(r):g}"])
    grp = collections.defaultdict(list)
    for r in kept: grp[LCSC[r["Val"]]].append(r)
    bom = pathlib.Path(f"hardware/fabrication/{NAME}-bom-{half}.csv")
    with open(bom, "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(["Comment","Designator","Footprint","LCSC Part #"])
        for code, rs in sorted(grp.items(), key=lambda kv: min(r["Ref"] for r in kv[1])):
            refs = sorted((r["Ref"] for r in rs), key=lambda s: (s[0], int(s[1:])))
            w.writerow([max(r["Val"] for r in rs), ",".join(refs), min((r["Package"] for r in rs), key=len), code])
    print(f"{cpl.name}: {len(kept)} pecas SMD; {bom.name}: {len(grp)} itens")
P
