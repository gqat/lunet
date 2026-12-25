#!/usr/bin/env bash
# Images and GIFs for the README. Usage: BPY=python-with-bpy tools/make_media.sh [hero|use|explode]
set -e; cd "$(dirname "$0")/.."; W="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; BPY="${BPY:-python}"; mkdir -p build/f
# first run: tools/make_parts_glb.sh (components) and firmware/test/test_display (screens in build/oled)
if [ "$1" = hero ]; then
  "$BPY" tools/render.py hero "$W/build/hero.png" 0 1800x820x96 >/dev/null 2>&1
  ffmpeg -v error -y -i build/hero.png -q:v 2 docs/img/render-hero.jpg
else
  N=${N:-32}
  for i in $(seq 0 $((N-1))); do f=build/f/$1-$(printf %03d $i).png; [ -s $f ] || "$BPY" tools/render.py $1 "$W/$f" $(awk "BEGIN{print $i/$N}") 720x${3:-400}x${2:-20} >/dev/null 2>&1; done
  ffmpeg -v error -y -framerate 14 -i build/f/$1-%03d.png -vf "split[a][b];[a]palettegen=max_colors=160:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" docs/img/render-$1.gif
fi
