"""README cover: base illustration (docs/img/src) + stars and clouds."""
import math, sys, pathlib
from PIL import Image, ImageDraw, ImageFilter
R=pathlib.Path(__file__).resolve().parent.parent
im=Image.open(R/"docs/img/src/capa-base.png").convert("RGB"); W,H=im.size; K=4
# the inner key of the left half, mirrored, where the drawing had a display; the knob right below keeps its edge
cap=im.crop((556,388,641,469)).transpose(Image.Transpose.FLIP_LEFT_RIGHT); keep=Image.new("L",cap.size,255); ImageDraw.Draw(keep).ellipse((18,75,88,145),fill=0)
im.paste(cap,(W-641,388),keep)
im.paste(im.getpixel((1148,130)),(1140,95,1156,110))          # stray dot from the original illustration
m=Image.new("RGBA",(W*K,H*K),(0,0,0,0)); d=ImageDraw.Draw(m)
GOLD,WHITE=(246,205,110),(226,232,250)
def spark(x,y,r,c,a=255):
    p=[]
    for i in range(48):                                       # astroide: quatro pontas finas
        t=2*math.pi*i/48; co,s=math.cos(t),math.sin(t)
        p.append(((x+r*abs(co)**2.6*math.copysign(1,co))*K,(y+r*abs(s)**2.6*math.copysign(1,s))*K))
    d.polygon(p,fill=(*c,a))
def dot(x,y,r,c,a=200): d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=(*c,a))
for s in ((196,176,19,GOLD),(430,92,12,WHITE,225),(1292,84,20,GOLD),(1540,206,14,WHITE,225),(840,352,11,GOLD,235),(196,652,12,WHITE,215),(800,644,13,GOLD,235),(1500,650,15,GOLD)): spark(*s)
for p in ((90,92,2.6),(300,60,2),(318,236,2.8),(505,214,2),(60,280,2),(700,54,2.2),(935,66,2.8),(1180,150,2.2),(1200,262,2.8),(1608,96,2.6),(1440,48,2),(1622,300,2.2),(735,410,2.2),(930,420,2.6),(900,560,2.4),(690,690,2.4),(60,640,2.4),(1000,640,2),(1640,660,2.6)): dot(*p,WHITE)
im.paste(Image.alpha_composite(im.convert("RGBA"),m.resize((W,H),Image.LANCZOS)).convert("RGB"))
# flat clouds behind the keyboard: only fill the sky, found by flood fill from the edges
base=Image.open(R/"docs/img/src/capa-base.png").convert("RGB"); f=base.copy(); KEY=(255,0,255)
for q in ((5,5),(W-6,5),(5,H-6),(W-6,H-6),(840,700),(840,300)):
    if f.getpixel(q)!=KEY: ImageDraw.floodfill(f,q,KEY,thresh=26)
sky=Image.new("L",(W,H)); sky.putdata([255 if v==KEY else 0 for v in f.get_flattened_data()])
sky=sky.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
def cloud(x,y,s,c):
    """straight base on y; bubbles of growing radius up to the center"""
    L=Image.new("L",(W*2,H*2)); g=ImageDraw.Draw(L)
    for dx,dy,r in ((-150,-26,30),(-104,-48,50),(-34,-78,70),(48,-62,58),(108,-40,42),(152,-22,26)):
        g.ellipse([2*(x+(dx-r)*s),2*(y+(dy-r)*s),2*(x+(dx+r)*s),2*(y+(dy+r)*s)],fill=255)
    g.rounded_rectangle([2*(x-184*s),2*(y-54*s),2*(x+182*s),2*y],radius=54*s,fill=255)
    if y<H: g.rectangle([0,2*y,W*2,H*2],fill=0)
    a=Image.composite(L.resize((W,H),Image.LANCZOS),Image.new("L",(W,H)),sky); im.paste(Image.new("RGB",(W,H),c),(0,0),a)
BACK,FRONT=(25,33,54),(35,45,72)
for c in ((1010,H+14,.80,BACK),(330,H+12,.98,BACK),(1330,H+12,.98,BACK),(118,H+16,.86,FRONT),(1575,H+16,.86,FRONT),(790,H+16,.80,FRONT),(66,300,.36,BACK),(1610,262,.36,BACK),(420,196,.40,BACK),(1330,190,.44,BACK)): cloud(*c)
im.save(R/"docs/img/capa.png",optimize=True); print(W,H,(R/"docs/img/capa.png").stat().st_size)
