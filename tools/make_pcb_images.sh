#!/usr/bin/env bash
# Imagens da placa sem componentes: docs/img/pcb-*.png e as texturas usadas por render.py.
set -e; cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"
"${PY:-python}" - <<'P'
s=open('hardware/lunet.kicad_pcb',encoding='utf8').read(); o=[]; i=0
while True:
    j=s.find('(model ',i)
    if j<0: o.append(s[i:]); break
    o.append(s[i:j]); d=0; k=j; q=False
    while True:
        c=s[k]
        if c=='"': q=not q
        elif not q: d+=(c=='(')-(c==')')
        k+=1
        if d==0: break
    i=k
open('build/bare.kicad_pcb','w',encoding='utf8').write("".join(o).replace('(color "Black")','(color "#0C0D11EE")'))
P
for x in "top F esquerda" "bottom B direita"; do set -- $x
  "$KB/kicad-cli" pcb render --side $1 -w 2000 --height 1800 --background transparent --quality basic --use-board-stackup-colors -o build/raw-$2.png build/bare.kicad_pcb >/dev/null & done; wait
"${PY:-python}" - <<'P'
from PIL import Image
for f,n in (("F","esquerda"),("B","direita")):
    a=Image.open(f"build/raw-{f}.png").convert("RGBA"); a=a.crop(a.getchannel("A").point(lambda v:255*(v>128)).getbbox()); a.save(f"build/skin-{f}.png")
    w=1100; h=round(a.height*w/a.width); a=a.resize((w,h),Image.LANCZOS)
    b=Image.new("RGBA",(w+120,h+120),"#2a2e39"); b.alpha_composite(a,(60,60)); b.convert("RGB").save(f"docs/img/pcb-{n}.png",optimize=True)
P
