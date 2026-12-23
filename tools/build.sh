#!/usr/bin/env bash
# Regera tudo: simbolos, footprints, esquematico, placa, (roteamento com ROUTE=1) e verificacoes.
set -e; cd "$(dirname "$0")/.."; mkdir -p build
KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; PY="${PY:-python}"
"$PY" tools/make_footprints.py; "$PY" tools/make_schematic.py; "$PY" tools/make_outline.py
"$KB/kicad-cli" sch export netlist --format kicadsexpr -o build/lunet.net hardware/lunet.kicad_sch >/dev/null
"$KB/python" tools/make_board.py
if [ -n "$ROUTE" ]; then "$FREEROUTING" -de build/lunet.dsn -do hardware/routing/lunet.ses -mp 20 > build/route.log 2>&1; fi
if [ -f hardware/routing/lunet.ses ]; then "$KB/python" tools/finish_board.py; fi
"$PY" tools/set_stackup.py
bash tools/check.sh || if grep -q via_dangling build/drc.json; then "$KB/python" tools/prune_vias.py; bash tools/check.sh; else exit 1; fi
