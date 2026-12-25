#!/usr/bin/env bash
# Pictures of the README. Usage: BPY=python-with-bpy PY=python-with-pillow-and-fonttools tools/make_media.sh [scene...]
# First run: tools/make_outline.py, make_keycap.py, make_switch.py, make_parts3d.py, make_parts_glb.sh, make_pcb_images.sh and firmware/test/test_display (screens in build/oled). IBM Plex is downloaded to build/fonts.
set -e; cd "$(dirname "$0")/.."; W="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"
declare -A Q=([hero]=2200x1100x72 [top]=2200x1048x64 [corner]=1500x1000x72 [explode]=1800x1575x64 [pcb]=2200x1000x48)
for s in ${@:-hero top corner explode pcb}; do "${BPY:-python}" tools/render.py $s "$W/build/$s.png" 0 ${Q[$s]} >"$W/build/$s.log" 2>&1 || { tail "$W/build/$s.log"; exit 1; }; done
"${KICAD_PY:-$KB/python}" tools/jumpers.py
"${PY:-python}" tools/make_images.py
