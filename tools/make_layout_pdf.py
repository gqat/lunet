"""1:1 paper template (A4 landscape): print at 100% and test the finger reach before building."""
from design import *
K=72/25.4; W,H=297,210; o=["0.6 w 0.2 G"]
def poly(p): o.append(" ".join(f"{x*K:.2f} {y*K:.2f} {'m' if i==0 else 'l'}" for i,(x,y) in enumerate(p))+" h S")
def text(t,x,y,s,c=False):
    if c: x-=len(t)*s*.5*.3528/2
    o.append(f"BT /F1 {s} Tf {x*K:.2f} {y*K:.2f} Td ({t}) Tj ET")
def circle(x,y,r): poly([(x+r*math.cos(i*math.pi/24),y+r*math.sin(i*math.pi/24)) for i in range(48)])
L=["Tab",*"QWERT","Ctrl",*"ASDFG","Shift",*"ZXCVB"]; R=["[",*"POIUY","'",*";LKJH","Shift",*"/.,MN"]
for side,ox in ((0,40.5),(1,W-40.5)):
    sg=1 if side==0 else -1; oy=H-42
    ks=[(k,(L if side==0 else R)[i] if i<NG else ("Del","Space","Win")[i-NG] if side==0 else ("Bksp","Enter","AltGr")[i-NG]) for i,k in enumerate(KEYS)]
    if side==0: ks+=[(EXTRA[0],"Play"),(EXTRA[1],"Esc")]
    else: ks+=[(("SW24",0,7,*PRT,0),"PrtSc")]
    for (ref,r,c,x,y,a),t in ks:
        X,Y=ox+sg*x,oy-y; a=0 if c==7 else a*sg; q=[]
        for px,py in ((-9.1,-9.1),(9.1,-9.1),(9.1,9.1),(-9.1,9.1)):
            k=math.radians(a); q.append((X+px*math.cos(k)-py*math.sin(k),Y+px*math.sin(k)+py*math.cos(k)))
        poly(q); text(t,X,Y-1.4,11,True)
    if side: circle(ox-ENC[0],oy-ENC[1],KNOB_D/2); text("Vol",ox-ENC[0],oy-ENC[1]-1.4,10,True)
text(f"{TITLE} R{REV}   |   1:1   |   A4, print at 100%, no scaling",22,14,10)
y=24; poly([(22,y),(122,y),(122,y+.01)]); [poly([(22+i*10,y),(22+i*10,y+(4 if i%5==0 else 2)),(22+i*10,y)]) for i in range(11)]; text("0",21,y+5.5,8); text("100 mm",117,y+5.5,8)
s="\n".join(o).encode("latin1")
objs=[b"<</Type/Catalog/Pages 2 0 R>>",b"<</Type/Pages/Kids[3 0 R]/Count 1>>",f"<</Type/Page/Parent 2 0 R/MediaBox[0 0 {W*K:.2f} {H*K:.2f}]/Contents 4 0 R/Resources<</Font<</F1 5 0 R>>>>>>".encode(),b"<</Length %d>>stream\n"%len(s)+s+b"\nendstream",b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
out=b"%PDF-1.4\n"; off=[]
for i,b in enumerate(objs): off.append(len(out)); out+=b"%d 0 obj\n"%(i+1)+b+b"\nendobj\n"
x=len(out); out+=b"xref\n0 6\n0000000000 65535 f \n"+b"".join(b"%010d 00000 n \n"%v for v in off)+b"trailer<</Size 6/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF"%x
(ROOT/"docs/layout-1-1.pdf").write_bytes(out)
