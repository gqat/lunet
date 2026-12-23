"""Telas do display em docs/img/display.png. Entrada: build/oled/*.pbm, gerados por firmware/test/test_display.c."""
from PIL import Image, ImageDraw
from design import ROOT
N=("layer-base","layer-nav","layer-mods","speed"); K,G=5,36; w,h=64*K,32*K
im=Image.new("RGB",(4*w+5*G,h+2*G),"#0e0f13"); d=ImageDraw.Draw(im)
for i,n in enumerate(N):
    v=(ROOT/f"build/oled/{n}.pbm").read_text().split()[3:]; x0=G+i*(w+G)
    d.rounded_rectangle([x0-14,G-14,x0+w+13,G+h+13],10,fill="#000000",outline="#39425f",width=2)
    for j,b in enumerate(v):
        if b=="1": x,y=x0+j%64*K,G+j//64*K; d.rectangle([x,y,x+K-2,y+K-2],fill="#dbe6ff")
im.save(ROOT/"docs/img/display.png",optimize=True)
