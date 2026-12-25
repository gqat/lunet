#!/usr/bin/env bash
# Board images without components: the textures used by render.py (build/skin-*.png).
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
import re
t=re.sub(r'\(layers [^)]*\)',lambda m:re.sub(r' "[FB*]\.Paste"','',m[0]),"".join(o))   # no solder paste: the bare pads are gold
open('build/bare.kicad_pcb','w',encoding='utf8').write(t.replace('(color "Black")','(color "#0C0D11EE")'))
P
for x in "top F left" "bottom B right"; do set -- $x
  "$KB/kicad-cli" pcb render --side $1 -w 2000 --height 1800 --background transparent --quality basic --use-board-stackup-colors -o build/raw-$2.png build/bare.kicad_pcb >/dev/null & done; wait
"${PY:-python}" - <<'P'
from PIL import Image, ImageChops, ImageDraw, ImageFilter
for f in "FB":
    a=Image.open(f"build/raw-{f}.png").convert("RGBA"); a=a.crop(a.getchannel("A").point(lambda v:255*(v>128)).getbbox()); a.save(f"build/skin-{f}.png")
    r,g,b,al=a.split(); y=ImageChops.subtract(ImageChops.darker(r,g),b).point(lambda v:min(255,round(v*1.35)))   # KiCad's lemon yellow -> ENIG gold
    a=Image.composite(ImageChops.multiply(a.convert("RGB"),Image.new("RGB",a.size,"#E3CB8C")).convert("RGB"),a.convert("RGB"),y); a=ImageChops.add(a,Image.merge("RGB",(y.point(lambda v:0),y.point(lambda v:0),y.point(lambda v:v*62//255)))); a.putalpha(al); a.save(f"build/skin-{f}.png")
    # flat-{f}: the board lying on the bench. Light from the upper left: each hole has a shadow on that side and bench on the other.
    out=al.point(lambda v:255*(v>128)); n=Image.new("L",(a.width+2,a.height+2)); n.paste(out,(1,1)); ImageDraw.floodfill(n,(0,0),128)
    hole=n.crop((1,1,a.width+1,a.height+1)).point(lambda v:255*(v==0)); q=round(.75*a.width/137)
    lit=ImageChops.multiply(hole,ImageChops.offset(hole,q,q)).filter(ImageFilter.GaussianBlur(q/8))
    floor=Image.composite(Image.new("RGB",a.size,"#8E9291"),Image.new("RGB",a.size,"#17191A"),lit)
    c=Image.composite(a.convert("RGB"),floor,al); c.putalpha(ImageChops.lighter(al,hole)); c.save(f"build/flat-{f}.png")
P
