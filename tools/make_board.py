"""Monta a placa a partir do netlist (rodar com o Python do KiCad)."""
import pcbnew as pn, json, sys, os, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from design import *
from sexpr import *
mm=pn.FromMM
V=lambda x,y: pn.VECTOR2I(mm(OX+x),mm(OY+y))
net=parse(open(ROOT/"build"/f"{NAME}.net",encoding="utf8").read())
b=pn.NewBoard(str(HW/f"{NAME}.kicad_pcb")) if False else pn.BOARD()
PAD={}; N={}
for n in all_(get(net,"nets"),"net"):
    nm=get(n,"name")[1]; ni=pn.NETINFO_ITEM(b,nm); b.Add(ni); N[nm]=ni
    for nd in all_(n,"node"): PAD[(get(nd,"ref")[1],get(nd,"pin")[1])]=nm
SYS=pathlib.Path(os.environ.get("KICAD10_FOOTPRINT_DIR","C:/Program Files/KiCad/10.0/share/kicad/footprints"))
pos={}; LATE=[]
for i,(ref,r,c,x,y,a) in enumerate(KEYS):
    pos[ref]=(x,y,a,"F")
    dx,dy=rot(0,DIODE_DY,a); pos[f"D{i+1}"]=(x+dx,y+dy,a+180,"F")
for ref,r,c,x,y,a in EXTRA: pos[ref]=(x,y,a,"F")
pos["ENC1"]=(*ENC,180,"B"); pos["DS1"]=(*OLED,180,"B"); pos["U1"]=(*MCU,180,"B"); pos["J1"]=(*RJ,90,"F")
pos["U2"]=(96.2,SVC,90,"B"); pos["C1"]=(102.9,SVC,90,"B")
pos["C2"]=(102.9,SVC+5.2,90,"B"); pos["F1"]=(96.2,SVC+6.2,0,"B"); pos["D25"]=(83.4,SVC+1.6,90,"B"); pos["D26"]=(88.2,SVC+4.6,0,"B")
for i in range(3): pos[f"R{i+1}"]=(99.4,ZY+3.6-3.6*i,180,"B")   # sob o modulo na esquerda, sob o display elevado na direita
for i in range(3): pos[f"JP{i+1}"]=(92.7+2.7*i,SVC+2.2,90,"F"); pos[f"D{22+i}"]=(86.0,23.7+4.75*i,90,"B")   # toda peca SMD fica na face B
for i,h in enumerate(HOLES): pos[f"H{i+1}"]=(*h,0,"F")
for c in all_(get(net,"components"),"comp"):
    ref=get(c,"ref")[1]; lib,fpn=get(c,"footprint")[1].split(":")
    f=pn.FootprintLoad(str(HW/"lib"/f"{LIB}.pretty") if lib==LIB else str(SYS/f"{lib}.pretty"),fpn)
    f.SetFPID(pn.LIB_ID(lib,fpn)); f.SetReference(ref); f.SetValue(get(c,"value")[1])
    f.SetPath(pn.KIID_PATH("/"+get(c,"tstamps")[1])); f.SetSheetname("/"); f.SetSheetfile(f"{NAME}.kicad_sch")
    x,y,a,side=pos[ref]; b.Add(f); f.SetPosition(V(x,y))
    if side=="B": f.Flip(V(x,y),pn.FLIP_DIRECTION_LEFT_RIGHT)
    f.SetOrientationDegrees(a)
    if ref[0] in "H" or ref[:2]=="JP": f.Reference().SetVisible(False)
    if ref[0]=="D":
        f.Reference().SetVisible(False)
    if ref.startswith("SW"):
        px,py=(7.9,9.5) if ref=="SW19" else rot(0,-7.65,a); f.Reference().SetPosition(V(x+px,y+py)); f.Reference().SetTextSize(pn.VECTOR2I(mm(.8),mm(.8))); f.Reference().SetTextThickness(mm(.12))
        if ref not in ("SW22","SW23"): LATE.append((ref,x+px,y+py,a))
    if ref in ("U1","SW22","SW23"): f.Reference().SetVisible(False)
    if ref[0] in "RF" or ref in("C1","C2","U2","ENC1"): f.Reference().SetVisible(False)
    f.Value().SetVisible(False)
    if ref[:2]in("JP",): f.SetExcludedFromBOM(True); f.SetExcludedFromPosFiles(True)
    for p in f.Pads():
        nm=PAD.get((ref,p.GetNumber()))
        if nm: p.SetNet(N[nm])
pts=json.load(open(ROOT/"build/outline.json"))
def edge(q):
    r=[]
    for i in range(len(q)):
        s=pn.PCB_SHAPE(b,pn.SHAPE_T_SEGMENT); s.SetLayer(pn.Edge_Cuts); s.SetWidth(mm(.1))
        s.SetStart(V(*q[i])); s.SetEnd(V(*q[(i+1)%len(q)])); b.Add(s); r.append(s)
    return r
edge(pts)
def txt(t,x,y,l,sz=1,a=0,th=None):
    q=pn.PCB_TEXT(b); q.SetText(t); q.SetPosition(V(x,y)); q.SetLayer(l); q.SetTextSize(pn.VECTOR2I(mm(sz),mm(sz)))
    q.SetTextThickness(mm(th or sz*.15)); q.SetTextAngleDegrees(a)
    if l==pn.B_SilkS: q.SetMirrored(True)
    b.Add(q); return q
FS,BS=pn.F_SilkS,pn.B_SilkS
for t,x,y,a in LATE: txt(t,x,y,BS,.8,a)
def moon(x,y,r,l,ang=-28):
    """lua crescente: arco externo + arco interno deslocado"""
    P=[]; d=.42*r; ri=.86*r
    cx=(d*d+r*r-ri*ri)/(2*d); t=math.acos(cx/r); ti=math.atan2(r*math.sin(t),cx-d)
    n=40
    for i in range(n+1): q=t+(2*math.pi-2*t)*i/n; P.append((r*math.cos(q),r*math.sin(q)))
    for i in range(n+1): q=(2*math.pi-ti)-(2*math.pi-2*ti)*i/n; P.append((d+ri*math.cos(q),ri*math.sin(q)))
    k=math.radians(ang); m=-1 if l==pn.B_SilkS else 1
    g=pn.PCB_SHAPE(b,pn.SHAPE_T_POLY); g.SetLayer(l); g.SetWidth(0); g.SetFilled(True)
    v=pn.VECTOR_VECTOR2I()
    for px,py in P: v.append(V(x+m*(px*math.cos(k)-py*math.sin(k)),y+px*math.sin(k)+py*math.cos(k)))
    g.SetPolyPoints(v); b.Add(g)
def brand(l):
    m=-1 if l==pn.B_SilkS else 1; x,y=BADGE; x+=20.5 if m<0 else 0
    def left(t,dx,dy,sz,th):
        txt(t,x+m*dx,y+dy,l,sz,th=th).SetHorizJustify(pn.GR_TEXT_H_ALIGN_LEFT)
    moon(x,y,1.45,l)
    left(f"{TITLE} R{REV}",2.5,-.7,1.0,.16)
    left(f"MADE BY {AUTHOR}",2.5,.85,.8,.12)
for l in (FS,BS): brand(l)
# nome de cada peca SMD na face em que ela entra
for i in range(3):
    txt(f"D{22+i}",88.1,23.7+4.75*i,BS,.8,90); txt(f"JP{i+1}",92.7+2.7*i,SVC+4.5,FS,.8)
    txt(f"R{i+1}",96.2 if i==2 else 99.4,5.5 if i==2 else ZY+1.9-3.6*i,BS,.8)
for t,x,y in (("U2",96.2,SVC),("C1",102.9,SVC-2.8),("C2",102.9,SVC+8),("F1",99.2,SVC+6.2),("D25",83.4,SVC+4.9),("D26",88.2,SVC+7.2)): txt(t,x,y,BS,.8)
txt("ENC1: TAPE",94.5,34.95,BS,.8)
for l in (FS,BS): txt("NOT ETHERNET",92.4,36.1,l,.9)
# orientacao do RP2040-Zero na face B (componentes voltados para fora; GND tambem marca o pino 1 do display)
for t,x,y in (("5V",101.0,-.26),("GND",100.3,2.28),("3V3",100.4,3.95),("GP0",84.5,-.26),("USB",95.25,-.95),("PARTS",98.1,14.6),("FACE OUT",98.1,16.0)): txt(t,x,y,BS,.8)
txt("RIGHT",102.1,SVC+1.6,FS,.8); txt("ONLY",102.1,SVC+2.9,FS,.8)
b.SetCopperLayerCount(2)
for l in (pn.F_Cu,pn.B_Cu):
    z=pn.ZONE(b); z.SetLayer(l); z.SetNet(N["GND"]); z.SetLocalClearance(mm(.25)); z.SetMinThickness(mm(.25))
    z.SetPadConnection(pn.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.3)); z.SetThermalReliefSpokeWidth(mm(.4))
    z.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName("GND")
    o=z.Outline(); o.NewOutline()
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    for q in ((min(xs),min(ys)),(max(xs),min(ys)),(max(xs),max(ys)),(min(xs),max(ys))): o.Append(V(*q))
    b.Add(z)
b.GetTitleBlock().SetTitle(f"{TITLE} - 44-key split keyboard + encoder"); b.GetTitleBlock().SetRevision(REV)
b.BuildListOfNets()
pn.SaveBoard(str(HW/f"{NAME}.kicad_pcb"),b,True)
# copia so para o roteador: borda recuada e slots do RJ45 maiores garantem 0.4 mm ate o recorte
for s in [d for d in b.GetDrawings() if d.GetLayer()==pn.Edge_Cuts]: b.Remove(s)
edge(json.load(open(ROOT/"build/outline_route.json")))
for p in b.FindFootprintByReference("J1").Pads():
    if p.GetAttribute()==pn.PAD_ATTRIB_NPTH: p.SetSize(pn.VECTOR2I(mm(4.52+.5),mm(3.25+.5)))
pn.ExportSpecctraDSN(b,str(ROOT/"build"/f"{NAME}.dsn"))
print("ok",len(b.GetFootprints()))
