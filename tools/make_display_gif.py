"""Animacoes do display em docs/img/display.gif. Entrada: build/oled/*.pbm, gerados por firmware/test/test_display.c."""
from PIL import Image, ImageDraw
from design import ROOT
N=("cat","caps","nav","f5"); K,G=5,36; w,h=64*K,32*K; F=[]
for f in range(32):
    im=Image.new("RGB",(4*w+5*G,h+2*G),"#0e0f13"); d=ImageDraw.Draw(im)
    for i,n in enumerate(N):
        v=(ROOT/f"build/oled/{n}-{f:02d}.pbm").read_text().split()[3:]; x0=G+i*(w+G)
        d.rounded_rectangle([x0-14,G-14,x0+w+13,G+h+13],10,fill="#000000",outline="#39425f",width=2)
        for j,b in enumerate(v):
            if b=="1": x,y=x0+j%64*K,G+j//64*K; d.rectangle([x,y,x+K-2,y+K-2],fill="#dbe6ff")
    F.append(im.quantize(8,dither=Image.Dither.NONE))
F[0].save(ROOT/"docs/img/display.gif",save_all=True,append_images=F[1:],duration=[70,80]*16,loop=0,optimize=True)
