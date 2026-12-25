"""Generates the footprint library (switches, keycaps, MCU, reversible RJ45)."""
import uuid
from design import *
P = HW/"lib"/f"{LIB}.pretty"; P.mkdir(parents=True, exist_ok=True)
for old in P.glob("*.kicad_mod"): old.unlink()
def uid(*k): return uuid.uuid5(uuid.NAMESPACE_URL, "/".join(map(str, k)))
class FP:
    def __init__(s, name, descr, tags, attr="through_hole"):
        s.n=name; s.i=0; s.o=[]; s.h=(name,descr,tags,attr)
    def u(s): s.i+=1; return f'(uuid "{uid(s.n,s.i)}")'
    def line(s,x1,y1,x2,y2,l,w=.12): s.o.append(f'(fp_line (start {x1:g} {y1:g}) (end {x2:g} {y2:g}) (stroke (width {w}) (type solid)) (layer "{l}") {s.u()})')
    def rect(s,x1,y1,x2,y2,l,w=.12): s.o.append(f'(fp_rect (start {x1:g} {y1:g}) (end {x2:g} {y2:g}) (stroke (width {w}) (type solid)) (fill no) (layer "{l}") {s.u()})')
    def circle(s,x,y,r,l,w=.12): s.o.append(f'(fp_circle (center {x:g} {y:g}) (end {x+r:g} {y:g}) (stroke (width {w}) (type solid)) (fill no) (layer "{l}") {s.u()})')
    def text(s,t,x,y,l,sz=1,ang=0):
        m=' (justify mirror)' if l.startswith("B.") else ''
        s.o.append(f'(fp_text user "{t}" (at {x:g} {y:g} {ang:g}) (layer "{l}") {s.u()} (effects (font (size {sz} {sz}) (thickness {sz*.15:g})){m}))')
    def pad(s,num,kind,shape,x,y,sx,sy,layers,drill=None,extra=""):
        d=f" (drill {drill})" if drill else ""
        s.o.append(f'(pad "{num}" {kind} {shape} (at {x:g} {y:g}) (size {sx:g} {sy:g}){d} (layers {layers}){extra} {s.u()})')
    def npth(s,x,y,d): s.pad("","np_thru_hole","circle",x,y,d,d,'"*.Cu" "*.Mask"',f"{d:g}")
    def pth(s,n,x,y,d,h,shape="circle"): s.pad(n,"thru_hole",shape,x,y,d,d,'"*.Cu" "*.Mask"',f"{h:g}",' (remove_unused_layers no)')
    def model(s,f,xyz=(0,0,0),r=(0,0,0)): s.o.append(f'(model "{f}" (offset (xyz {xyz[0]} {xyz[1]} {xyz[2]})) (scale (xyz 1 1 1)) (rotate (xyz {r[0]} {r[1]} {r[2]})))')
    def save(s,ry=-8.4,vy=8.4):
        n,d,t,a=s.h
        def prop(k,v,y,l,hide=""): return f'(property "{k}" "{v}" (at 0 {y:g} 0) (layer "{l}"){hide} {s.u()} (effects (font (size 1 1) (thickness 0.15))))'
        body="\n  ".join(s.o)
        (P/f"{n}.kicad_mod").write_text(f'(footprint "{n}"\n  (version 20241229) (generator "design_py") (layer "F.Cu")\n  (descr "{d}") (tags "{t}")\n  {prop("Reference","REF**",ry,"F.SilkS" if a!="board_only" else "F.Fab")}\n  {prop("Value",n,vy,"F.Fab")}\n  (attr {a})\n  {body}\n)\n',encoding="utf8")

M3="${KIPRJMOD}/lib/3dmodels/"
def keycap(f,u,px=19.05,py=19.05):
    f.rect(-px*u/2,-py/2,px*u/2,py/2,"Dwgs.User",.1)
def mx(u):
    s=f"{u:.2f}u"
    f=FP(f"SW_MX_Hotswap_Reversible_{s}",f"Cherry MX {s}, solderable (3/5 pins) or Kailh CPG151101S11 socket on either face, reversible board","keyboard switch MX hotswap reversible")
    f.npth(0,0,3.9878); f.npth(-5.08,0,1.7018); f.npth(5.08,0,1.7018)
    for sg in (1,-1):                       # sg=1: normal switch seen from above rotates 180
        f.pth("1",-3.81,2.54*sg,2.2,1.5); f.pth("2",2.54,5.08*sg,2.2,1.5)
        f.npth(3.81,2.54*sg,3); f.npth(-2.54,5.08*sg,3)
        L="B" if sg==1 else "F"; ls=f'"{L}.Cu" "{L}.Mask"'  # no paste: sockets are soldered by hand, and on the other half this face is under the switch
        f.pad("2","smd","roundrect",7.085,2.54*sg,2.55,2.5,ls,None," (roundrect_rratio 0.1)")
        f.pad("1","smd","roundrect",-5.842,5.08*sg,2.55,2.5,ls,None," (roundrect_rratio 0.1)")
        k=f"{L}.SilkS"                      # socket outline
        f.line(-4.2,6.85*sg,4.9,6.85*sg,k); f.line(4.9,6.85*sg,4.9,4.3*sg,k)
        f.line(-4.2,6.85*sg,-4.2,6.55*sg,k)
        f.rect(-4.6,1*sg,5.1,6.9*sg,f"{L}.Fab",.1)
    f.rect(-7,-7,7,7,"F.Fab",.1)
    for L in "FB": f.rect(-7,-7,7,7,f"{L}.CrtYd",.05)
    keycap(f,u); f.text("%R".replace("%R","${REFERENCE}"),0,0,"F.Fab")
    f.model(M3+"SW_Cherry_MX_PCB.stp"); f.save()
def choc(u):
    s=f"{u:.2f}u"
    f=FP(f"SW_Choc_V1_Reversible_{s}",f"Kailh Choc V1 (PG1350) {s}, solderable on both faces, 18x17 mm pitch","keyboard switch choc PG1350 reversible")
    f.npth(0,0,3.43); f.npth(-5.5,0,1.7); f.npth(5.5,0,1.7)
    # 1 (0,±5.9) and 2 (±5,3.8): standard pins, mirrored in y
    for sg in (1,-1):
        f.pth("1",0,5.9*sg,2.2,1.27); f.pth("2",-5,3.8*sg,2.2,1.27)
    f.rect(-7.5,-7.5,7.5,7.5,"F.Fab",.1)
    for L in "FB": f.rect(-7.75,-7.75,7.75,7.75,f"{L}.CrtYd",.05)
    keycap(f,u,18,17); f.text("${REFERENCE}",0,0,"F.Fab"); f.save()
def cap(kind,u,px,py,top):
    s=f"{u:.2f}u"
    f=FP(f"Keycap_{kind}_{s}",f"{kind} {s} keycap template (no copper): cell, skirt, and top","keycap outline","board_only exclude_from_pos_files exclude_from_bom")
    w=px*u
    f.rect(-w/2,-py/2,w/2,py/2,"Dwgs.User",.1)
    f.rect(-w/2+.45,-py/2+.45,w/2-.45,py/2-.45,"F.SilkS",.15)
    f.rect(-w/2+top,-py/2+top,w/2-top,py/2-top,"F.Fab",.1)
    f.line(-1.5,0,1.5,0,"Dwgs.User",.1); f.line(0,-1.5,0,1.5,"Dwgs.User",.1); f.save()
def mx_single(u,short=""):
    """short: pad 2 loses 0.75 mm next to the socket, so it stays clear of the encoder body on the other half"""
    s=f"{u:.2f}u"+short; x2,w2=(6.217,1.8) if short else (5.842,2.55)
    f=FP(f"SW_MX_Hotswap_{s}",f"Cherry MX {s} with Kailh CPG151101S11 socket on the back","keyboard switch MX hotswap")
    f.npth(0,0,3.9878); f.npth(-5.08,0,1.7018); f.npth(5.08,0,1.7018); f.npth(-3.81,-2.54,3); f.npth(2.54,-5.08,3)
    for n,x,y,w in (("1",-7.085,-2.54,2.55),("2",x2,-5.08,w2)): f.pad(n,"smd","roundrect",x,y,w,2.5,'"B.Cu" "B.Mask"',None," (roundrect_rratio 0.1)")
    f.line(-4.9,-6.2,-4.9,-4.3,"B.SilkS"); f.rect(-5.1,-6.9,4.6,-1,"B.Fab",.1)
    f.rect(-7,-7,7,7,"F.Fab",.1); keycap(f,u)   # no courtyard: on the other half the area is the encoder's
    f.text("${REFERENCE}",0,0,"F.Fab")
    f.model(M3+"SW_Cherry_MX_PCB.stp"); f.save()
mx_single(1); mx_single(1,"_Short")
def mx_back(u):
    """the mirror of mx_single: switch on side B, socket on side F; shares the center and the pegs with SW22"""
    s=f"{u:.2f}u"
    f=FP(f"SW_MX_Hotswap_Back_{s}",f"Cherry MX {s} on side B with Kailh CPG151101S11 socket on side F","keyboard switch MX hotswap back")
    f.npth(3.81,-2.54,3); f.npth(-2.54,-5.08,3)      # center and pegs: the holes of SW22
    for n,x,y,w in (("1",6.705,-2.54,1.79),("2",-5.842,-5.08,2.55)): f.pad(n,"smd","roundrect",x,y,w,2.5,'"F.Cu" "F.Mask"',None," (roundrect_rratio 0.1)")   # pad 1 is shorter: pin B of the encoder is next to it
    f.line(4.9,-6.2,4.9,-4.3,"F.SilkS"); f.rect(-4.6,-6.9,5.1,-1,"F.Fab",.1)
    f.rect(-7,-7,7,7,"B.Fab",.1)      # no courtyard: on the other half the area belongs to SW22 and U1
    f.text("${REFERENCE}",0,0,"B.Fab"); f.save()
mx_back(1)
for u in (1,1.25,1.5,2): mx(u); cap("MX_XDA",u,19.05,19.05,2.4)
for u in (1,1.5): choc(u); cap("Choc_MBK",u,18,17,1.6)

# RP2040-Zero on a pin header (USB up); sides plus GP9 and GP13
f=FP("RP2040_Zero_THT","Waveshare RP2040-Zero on 2.54 mm headers, side pins plus GP9 and GP13","RP2040 Zero")
def side(n,x,y,shape="oval"):               # 1.4 mm wide: solder does not get under the body of SW22
    f.pad(n,"thru_hole",shape,x,y,1.4,1.7,'"*.Cu" "*.Mask"',"1",' (remove_unused_layers no)')
for i,n in enumerate(["5V","GND","3V3","29","28","27","26","15","14"]):
    side(n,-7.62,-10.16+2.54*i,"rect" if i==0 else "oval")
    f.text(n,-5.4,-10.16+2.54*i,"F.Fab",.8)
for i in range(9):
    side(str(i),7.62,-10.16+2.54*i); f.text(str(i),5.6,-10.16+2.54*i,"F.Fab",.8)
# GP9 and GP13: mask closed on the module side, which on the other half sits under the encoder body
for n,x in (("9",5.08),("13",-5.08)): f.pad(n,"thru_hole","circle",x,10.16,1.6,1.6,'"*.Cu" "B.Mask"',"1",' (remove_unused_layers no)')
f.rect(-9,-12.1,9,11.4,"F.Fab",.1); f.rect(-4.5,-13.2,4.5,-6,"F.Fab",.1)
f.line(-8.9,-11,-8.9,10.9,"F.SilkS"); f.line(8.9,-11,8.9,10.9,"F.SilkS")

for s in (-1,1): f.rect(6.6*s,-11.3,9.25*s,11.1,"F.CrtYd",.05)
f.save(13,14.5)
f=FP("Encoder_EC11_Switch","EC11 encoder with button, compact tabs to share the area with MX switches","rotary encoder EC11")
for n,x in (("B",-2.5),("C",0),("A",2.5)): f.pth(n,x,-7.5,1.7,1)
for n,x in (("S1",-2.5),("S2",2.5)): f.pth(n,x,7,1.7,1)
for x in (-5.6,5.6): f.pad("MP","thru_hole","oval",x,0,1.9,3.2,'"*.Cu" "*.Mask"',"oval 1.4 2.7",' (remove_unused_layers no)')
f.rect(-5.85,-6.6,5.85,6,"F.Fab",.1); 
f.circle(0,0,3,"F.Fab",.1); 
# no courtyard: shares the area with SW23 and U1, which only exist on the other half
f.save(-9.3,9)
# key diode: 1N4148 through-hole (either side) OR 1N4148W SMD (side B), same spot; origin at the center, as the factory expects
f=FP("D_DO-35_or_SOD-123_Reversible","One diode, two options: 1N4148 DO-35 (7.62 mm pitch, either face) or 1N4148W SOD-123 on the back","diode reversible DO-35 SOD-123")
f.pth("1",-3.81,0,1.6,.8,"rect"); f.pth("2",3.81,0,1.6,.8)
for n,s in (("1",-1),("2",1)):
    f.pad(n,"smd","rect",1.65*s,0,.9,1.2,'"B.Cu" "B.Mask" "B.Paste"')
    f.pad(n,"smd","rect",2.6*s,0,1.6,.5,'"B.Cu"')         # connects the SMD pad to the hole, covered by the mask
for L in "FB": f.rect(-4.8,-1.15,4.8,1.15,f"{L}.CrtYd",.05)
f.rect(-2.1,-1,2.1,1,"F.SilkS"); f.rect(-1.9,-.9,-1.3,.9,"F.SilkS",.3)
for y in (-1,1): f.line(-2.1,y,2.1,y,"B.SilkS")
f.line(-2.56,-.85,-2.56,.85,"B.SilkS",.3)                  # cathode on side B: between the hole and the SMD pad
f.rect(-2,-.95,2,.95,"F.Fab",.1); f.rect(-1.4,-.9,1.4,.9,"B.Fab",.1)
f.model("${KICAD10_3DMODEL_DIR}/Diode_THT.3dshapes/D_DO-35_SOD27_P7.62mm_Horizontal.step",(-3.81,0,0)); f.save(-2,2)

# RJ45: 9 holes serve the connector at the front (pin n = hole n) and at the back (pin n = hole 10-n)
f=FP("RJ45_8P8C_Reversible","Horizontal THT 8P8C RJ45, mountable on either face; shared holes; slots fit shielded and unshielded parts","RJ45 8P8C reversible")
for k in range(9): f.pth(str(k+1),1.27*k,-2.54*(k%2),1.5,.9,"rect" if k in (0,8) else "circle")
for x in (-.635,10.795): f.pad("","np_thru_hole","oval",x,6.35,4.52,3.25,'"*.Cu" "*.Mask"',"oval 4.52 3.25")
for x in (-2.69,12.85): f.pad("SH","thru_hole","oval",x,9.4,3.7,2.1,'"*.Cu" "*.Mask"',"oval 2.87 1.6",' (remove_unused_layers no)')
for L,d in (("F",0),("B",1.27)):
    a,b=-3.2+d,12.1+d
    f.rect(a,-3.77,b,13.97,f"{L}.Fab",.1)
    f.line(a,-3.9,b,-3.9,f"{L}.SilkS"); f.line(a,-3.9,a,4.3,f"{L}.SilkS"); f.line(b,-3.9,b,4.3,f"{L}.SilkS")
    f.rect(-4.95,-4.27,14.85,14.47,f"{L}.CrtYd",.05)
f.text("1",0,1.6,"F.SilkS",.8); f.text("1",10.16,1.6,"B.SilkS",.8)
f.save(-5,16)
print(len(list(P.glob("*.kicad_mod"))),"footprints in",P)
