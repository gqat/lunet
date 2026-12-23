#!/usr/bin/env bash
# Componentes da metade esquerda para a vista explodida: build/parts_left.glb, usado por render.py.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"
"$KB/kicad-cli" pcb export glb -f --no-board-body --component-filter "$(printf 'D%d,' $(seq 1 26))R1,R2,R3,F1" -o build/parts_left.glb hardware/lunet.kicad_pcb >/dev/null
