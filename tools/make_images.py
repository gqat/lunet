"""Drawings of the README and the manual, from the real geometry: docs/img/keymap.svg, layers.svg, selftest.svg and layout.jpg.
Lettering is converted to outlines, so it looks the same on every computer. layout.jpg needs build/top.png (tools/make_media.sh)."""
import json, sys, urllib.request
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from design import *
KM=["Tab Q W E R T Ctrl A S D F G Shift Z X C V B Del Space Win".split(),"[ P O I U Y ' ; L K J H Shift / . , M N Back Enter Alt".split()]
NAV=[["","Vol−","Vol+","Mute","Prev","Next","","Win","Alt","Ctrl","Shift","Caps","","Undo","Cut","Copy","Paste","PrtSc","","",""],["","Del","End","PgUp","PgDn","Home","","]","→","↑","↓","←","","`","M→","M↑","M↓","M←","","Clk1","Clk2"]]
NUM=[["","!","@","#","$","%","","{","[","(","−","=","","}","]",")","_","\\",",","0","."],["","*","9","8","7","^","","+","6","5","4","&","","/","3","2","1","|","","",""]]
# hold on the home row (home row mods) and the FUN layer (hold Win), from firmware/qmk/lunet/layers.h; same order as KM
HOLD={"A":"Win","S":"Alt","D":"Ctrl","F":"Shift","J":"Shift","K":"Ctrl","L":"Alt",";":"Win","Space":"NAV","Enter":"NUM","Win":"FUN"}
_FUN=[{"Q":"Boot","T":"Knob","G":"Display","B":"Test"},{"Y":"F12","U":"F7","I":"F8","O":"F9","H":"F11","J":"F4","K":"F5","L":"F6","N":"F10","M":"F1",",":"F2",".":"F3"}]
FUN=[[_FUN[h].get(k,"") for k in KM[h]] for h in (0,1)]
PAPER,INK,LIGHT,MOD,GREY,CABLE,LEAD="#eceeec","#24272a","#ffffff","#4a5054","#5f6669","#e3b51e","#9a7400"
def font(name):
    f=ROOT/f"build/fonts/{name}.ttf"
    if not f.exists():
        f.parent.mkdir(parents=True,exist_ok=True); pkg="plex-mono" if "Mono" in name else "plex-sans"
        urllib.request.urlretrieve(f"https://raw.githubusercontent.com/IBM/plex/master/packages/{pkg}/fonts/complete/ttf/IBM{name}.ttf",f)
    return f
_F={}
def text(x,y,t,size,fill=INK,face="PlexSans-Regular",anchor="middle"):
    """text as one path; (x, y) is on the baseline"""
    if face not in _F: f=TTFont(font(face)); _F[face]=(f,f.getGlyphSet(),f.getBestCmap(),f["hmtx"],f["head"].unitsPerEm)
    f,gs,cm,hm,em=_F[face]; k=size/em; g=[cm[ord(c)] for c in t]; w=sum(hm[n][0] for n in g)*k; x-={"start":0,"middle":w/2,"end":w}[anchor]; p=SVGPathPen(gs,ntos=lambda v:f"{v:.1f}".rstrip("0").rstrip("."))
    for n in g: gs[n].draw(TransformPen(p,(k,0,0,-k,x,y))); x+=hm[n][0]*k
    return f'<path fill="{fill}" d="{p.getCommands()}"/>'
B="PlexSans-SemiBold"
def bits(name): return (ROOT/f"build/oled/{name}.pbm").read_text().split()[3:]
def pixels(v):
    d=""
    for y in range(32):
        x=0
        while x<64:
            k=x
            while k<64 and v[y*64+k]=="1": k+=1
            if k>x: d+=f"M{x} {y}h{k-x}v1h{x-k}z"
            x=k+1
    return d
def screen(n=8):
    """sleeping cat: n frames taking turns, as the firmware draws them"""
    return "".join(f'<path d="{pixels(bits(f"cat-{i*32//n:02d}"))}" opacity="{int(i==0)}"><animate attributeName="opacity" values="{";".join("1" if j==i else "0" for j in range(n))}" dur="2.4s" calcMode="discrete" repeatCount="indefinite"/></path>' for i in range(n))
OUT=json.load(open(ROOT/"build/outline.json"))
def outline(X,Y,m=0): return "M"+"L".join(f"{X(x):.1f} {Y(y):.1f}" for x,y in OUT)+"z"
s=4.45
def cap(x,y,a,t,dark,hold="",on=None,size=0):
    w=17.6*s; fill,fg=(MOD,"#fff") if dark else (LIGHT,INK)
    if on is not None: fill,fg=(CABLE,INK) if on=="held" else (LIGHT,INK) if t else ("#363a3e",INK)
    g=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})"><rect x="{-w/2:.1f}" y="{-w/2:.1f}" width="{w:.1f}" height="{w:.1f}" rx="8" fill="{fill}"/>'
    z=size or (28 if len(t)==1 else 21 if len(t)<6 else 18)
    if t: g+=text(0,(0 if hold else 8),t,z,fg,B if len(t)>1 or not on else B)
    if hold: g+=text(0,29,hold,20,fg if dark else INK)
    return g+"</g>"
def board(side,ox,oy,L,layer=None,held=()):
    sg=1 if side==0 else -1; X=lambda x:ox+sg*x*s; Y=lambda y:oy+y*s
    o=[f'<path d="{outline(X,Y)}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>']
    for i,(ref,r,c,x,y,a) in enumerate(KEYS):
        t=L[side][i]; k=KM[side][i]
        o.append(cap(X(x),Y(y),-a*sg,t,c in (0,6),"" if layer else HOLD.get(k,"") if (c<6 and c) or k in ("Space","Enter","Win") else "",None if not layer else "held" if k in held else "x"))
    if side==0:
        for (ref,r,c,x,y,a),t in zip(EXTRA,("Play","Esc")): o.append(cap(X(x),Y(y),0,"" if layer else t,True,on=None if not layer else "x"))
    else:
        x,y,w,h=X(OLED[0]),Y(OLED[1]-1.5+OLED_BOX[1]/2),OLED_BOX[0]*s,OLED_BOX[1]*s-8
        o.append(f'<g transform="translate({x:.1f} {y-4:.1f})"><rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#000"/><g transform="translate(-32 -16)" fill="#e8eefc">{screen() if not layer else ""}</g></g>')
        x,y=X(ENC[0]),Y(ENC[1]); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="38" fill="{MOD}"/><path d="M{x:.1f} {y-30:.1f}v13" stroke="#fff" stroke-width="4"/>')
    for r in (RJ,): o.append(f'<rect x="{X(r[0]+5.3)-36:.1f}" y="{Y(r[1]-5)-34:.1f}" width="72" height="68" rx="3" fill="#0f1112"/>')
    return "".join(o)
W=1370
def svg(name,h,body,label):
    (ROOT/f"docs/img/{name}").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-label="{label}"><rect width="{W}" height="{h}" fill="{PAPER}"/>{body}</svg>',encoding="utf8")
def pair(L,oy,**k): return board(0,172,oy,L,**k)+board(1,W-172,oy,L,**k)
svg("keymap.svg",560,pair(KM,92),"Base layer. The small word on a key is what it does while held")
b=""; y=0
for nm,key,L,enc in (("NAV","Space",NAV,"knob: page scroll, press for middle click"),("NUM","Enter",NUM,"knob: switch tab, press for mute"),("FUN","Win",FUN,"knob: screen brightness, press for mute")):
    b+=text(44,y+58,nm,34,INK,B,"start")+text(128,y+58,f"while {key} is held",22,GREY,anchor="start")+text(W-44,y+58,enc,22,GREY,anchor="end")+pair(L,y+190,layer=nm,held=(key,)); y+=640
svg("layers.svg",y+10,b,"Layers NAV, NUM and FUN")
# self-test: the message on the display and the part it names, on the face of the right half that gets soldered
k=4; ox,oy=796,128; X=lambda x:ox+x*k; Y=lambda v:oy+v*k; P=8; dx,dy=86,136
b=f'<rect x="60" y="{dy-26}" width="{64*P+52}" height="{32*P+52}" rx="6" fill="#0b0c0d"/><g transform="translate({dx} {dy}) scale({P})" fill="#e8eefc" shape-rendering="crispEdges"><path d="{pixels(bits("test-01"))}"/></g>'
b+=f'<path d="{outline(X,Y)}" fill="{INK}"/>'
for ref,r,c,x,y,a in KEYS+EXTRA: b+=f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{2*k:.1f}" fill="{PAPER}"/>'
J=json.load(open(ROOT/"build/jumpers.json")); pads=lambda cx,cy,q,f:"".join(f'<rect x="{cx-1.05*q:.1f}" y="{cy+d*q-.65*q:.1f}" width="{2.1*q:.1f}" height="{1.3*q:.1f}" fill="{f}"/>' for d in (-.8,.8))
hue=lambda n:CABLE if n=="JP3" else "#8d9396"
for n,(x,y) in J.items(): b+=pads(X(x),Y(y),k,hue(n))
jx,jy=X(J["JP2"][0]),Y(J["JP2"][1]); lx,ly,lw,lh,q=700,460,300,132,20      # the three jumpers, enlarged
line=f'fill="none" stroke="{LEAD}" stroke-width="4"'
b+=f'<rect x="{jx-20:.1f}" y="{jy-13:.1f}" width="40" height="26" rx="4" {line}/><path d="M{jx+14:.1f} {jy+13:.1f}V{ly+lh-24}H{lx+lw}M{dx+19.5*P:.0f} {dy+28.5*P:.0f}H650V{ly+lh/2:.0f}H{lx}" {line}/><rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="6" fill="{INK}" stroke="{LEAD}" stroke-width="4"/>'
for i,n in enumerate(sorted(J,key=lambda n:J[n][0])): cx=lx+66+i*84; b+=pads(cx,ly+48,q,hue(n))+text(cx,ly+112,n,22,"#fff",B)
b+=text(60,56,"The display, enlarged",24,GREY,anchor="start")+text(X(-29),56,"Right half, seen from below",24,GREY,anchor="start")+text(lx,ly+lh+38,"JP3 is open: close it with solder",24,INK,B,"start")
svg("selftest.svg",676,b,"The display reads RIGHT ROW3, JP3, and a line leads to jumper JP3 on the right half, seen from below")
# renders: dimensions on the top view, names on the exploded view
from PIL import Image, ImageDraw, ImageFont
def lettering(im,z): f=ImageFont.truetype(str(font("PlexSans-Regular")),z); return ImageDraw.Draw(im),f
def save(im,name,w=1800): im=im.convert("RGB"); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); im.save(ROOT/f"docs/img/{name}.jpg",quality=88,optimize=True,progressive=True)
if (ROOT/"build/top.png").exists():
    im=Image.open(ROOT/"build/top.png").convert("RGB"); d,f=lettering(im,31); q=im.width/420; cx,cy=im.width/2,im.height/2
    PX=lambda x:cx+(-(66/2+73.5)-50.5+x)*q; PY=lambda y:cy-(38-y)*q      # board coordinates of the left half -> pixels
    def dim(a,c,t,side):
        """line with end ticks; the text goes beside it"""
        h=a[1]==c[1]; d.line([a,c],fill=INK,width=3)
        for x,y in (a,c): d.line([(x,y-9),(x,y+9)] if h else [(x-9,y),(x+9,y)],fill=INK,width=3)
        m=((a[0]+c[0])/2,(a[1]+c[1])/2); w=d.textlength(t,f)
        d.text({"up":(m[0]-w/2,m[1]-54),"down":(m[0]-w/2,m[1]+10),"left":(m[0]-w-16,m[1]-20),"right":(m[0]+16,m[1]-20)}[side],t,font=f,fill=INK)
    x0,x1,y0,y1=-32.05,108.25,-13,94.49
    dim((PX(x0),PY(y1+9)),(PX(x1),PY(y1+9)),"140 mm per half","down")
    M=lambda x:im.width-PX(x)
    vx=M(x0)+34; dim((vx,PY(y0)),(vx,PY(y1)),"","right"); t="107 mm"; w=round(d.textlength(t,f)); r=Image.new("L",(w,44)); ImageDraw.Draw(r).text((0,0),t,font=f,fill=255); r=r.rotate(90,expand=True)
    im.paste(INK,(round(vx)+12,round((PY(y0)+PY(y1))/2-w/2)),r)
    top={c:min(y for _,_,cc,_,y,_ in KEYS if cc==c) for c in range(6)}; col={c:next(x for _,_,cc,x,_,_ in KEYS if cc==c) for c in range(6)}
    base=PY(y0-14)
    for c in range(6):
        t=f"{top[c]:g}"; w=d.textlength(t,f); d.text((PX(col[c])-w/2,base-34),t,font=f,fill=INK); d.line([(PX(col[c]),base+10),(PX(col[c]),PY(top[c]-14.5))],fill=INK,width=2)
    d.text((PX(col[5])+44,base-34),"mm below the middle finger",font=f,fill=INK)
    r0,r1=M(col[2]),M(col[3]); dim((r1,PY(y0-9)),(r0,PY(y0-9)),"19.05 mm","up")
    save(im,"layout")
if (ROOT/"build/explode.png").exists():
    im=Image.open(ROOT/"build/explode.png").convert("RGB"); d,f=lettering(im,40); u=im.width/800
    for t,x,y in (("Keycaps",522,118),("Switches",522,240),("Switch plate",522,305),("Board, with the connector",522,365),("Controller, under\nthe inner keys",617,425),("Case",522,520)): d.text((x*u+14,y*u-24),t,font=f,fill=INK)
    save(im.crop((0,0,im.width,round(im.height*.92))),"exploded",1500)
if (ROOT/"build/pcb.png").exists():
    im=Image.open(ROOT/"build/pcb.png").convert("RGB"); d,f=lettering(im,38)
    for t,x in (("Left half",.232),("Right half",.768)): d.text((im.width*x-d.textlength(t,f)/2,im.height*.9),t,font=f,fill=INK)
    save(im.crop((0,round(im.height*.1),im.width,im.height)),"boards",1600)
if (ROOT/"build/hero.png").exists(): im=Image.open(ROOT/"build/hero.png"); save(im.crop((0,round(im.height*.11),im.width,im.height)),"hero",2000)
if (ROOT/"build/corner.png").exists(): save(Image.open(ROOT/"build/corner.png"),"corner",1600)
