#!/usr/bin/env bash
# Checks that the published files match the KiCad project: Gerbers, drill, factory BOM/placement files, the test's
# hardware table and the VIA definition. Nothing in the repository is changed when they match.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; PY="${PY:-python}"
F=hardware/fabrication; R=0; rm -rf build/published; mkdir -p build/published/gerbers
cp $F/*.csv build/published/; "$PY" -m zipfile -e $F/lunet-gerbers.zip build/published/gerbers
cp $F/lunet-gerbers.zip docs/schematic.pdf build/published/; cp firmware/lunet-via.json firmware/qmk/lunet/keymaps/vial/vial.json firmware/lunet.vil build/published/
bash tools/export_fab.sh >/dev/null
cp build/published/schematic.pdf docs/; cp build/published/lunet-gerbers.zip $F/   # they carry the export date
same() { if diff -r --strip-trailing-cr -I 'CreationDate' -I 'Created by' -I '^; DRILL file' -I '"Version"' "$1" "$2" >build/diff.txt; then echo "ok   $3"; else echo "OUT OF DATE: $3 (run $4)"; head -20 build/diff.txt; R=1; fi; }
same build/fab build/published/gerbers "Gerbers and drill files" tools/export_fab.sh
for f in $F/*.csv; do same "$f" "build/published/$(basename "$f")" "$(basename "$f")" tools/export_fab.sh; done
"${KICAD_PY:-$KB/python}" tools/check_cpl.py || R=1
"$KB/kicad-cli" sch export netlist --format kicadsexpr -o build/lunet.net hardware/lunet.kicad_sch >/dev/null
"$PY" firmware/test/gen_hw.py >build/hw.h; same build/hw.h firmware/test/hw.h "firmware/test/hw.h" "firmware/test/gen_hw.py"
"$PY" tools/make_via.py >/dev/null; same firmware/lunet-via.json build/published/lunet-via.json "lunet-via.json" tools/make_via.py
same firmware/qmk/lunet/keymaps/vial/vial.json build/published/vial.json "vial.json" tools/make_via.py
"$PY" tools/make_vil.py >/dev/null; same firmware/lunet.vil build/published/lunet.vil "lunet.vil" tools/make_vil.py
exit $R
