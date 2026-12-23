"""Monta a placa a partir do netlist (rodar com o Python do KiCad)."""
import pcbnew as pn, json, sys, os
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
SYS="C:/Program Files/KiCad/10.0/share/kicad/footprints/"
pos={}; LATE=[]
for i,(ref,r,c,x,y,a) in enumerate(KEYS):
    pos[ref]=(x,y,a,"F")
    dx,dy=rot(3.81,DIODE_DY,a); pos[f"D{i+1}"]=(x+dx,y+dy,a+180,"F")
pos["U1"]=(*MCU,0,"F"); pos["J1"]=(*RJ,90,"F")
pos["U2"]=(MCU[0]-3.81,MCU[1]+8.89,180,"B")
pos["C1"]=(MCU[0]-1.25,MCU[1]+13.6,0,"B")
for i in range(3): pos[f"R{i+1}"]=(87.4,46.2+3*i,0,"F")
for i in range(3): pos[f"JP{i+1}"]=(97.7,46.2+3*i,0,"B")
for i,h in enumerate(HOLES): pos[f"H{i+1}"]=(*h,0,"F")
for c in all_(get(net,"components"),"comp"):
    ref=get(c,"ref")[1]; lib,fpn=get(c,"footprint")[1].split(":")
    f=pn.FootprintLoad(str(HW/"lib"/f"{LIB}.pretty") if lib==LIB else f"{SYS}{lib}.pretty",fpn)
    f.SetFPID(pn.LIB_ID(lib,fpn)); f.SetReference(ref); f.SetValue(get(c,"value")[1])
    f.SetPath(pn.KIID_PATH("/"+get(c,"tstamps")[1])); f.SetSheetname("/"); f.SetSheetfile(f"{NAME}.kicad_sch")
    x,y,a,side=pos[ref]; b.Add(f); f.SetPosition(V(x,y))
    if side=="B": f.Flip(V(x,y),pn.FLIP_DIRECTION_LEFT_RIGHT)
    f.SetOrientationDegrees(a)
    if ref=="U2":                         # centraliza o DIP entre as fileiras do MCU
        bb=[p.GetPosition() for p in f.Pads()]
        cx=(min(p.x for p in bb)+max(p.x for p in bb))//2; cy=(min(p.y for p in bb)+max(p.y for p in bb))//2
        t=V(MCU[0],MCU[1]); f.Move(pn.VECTOR2I(t.x-cx,t.y-cy))
    if ref[0] in "H" or ref[:2]=="JP": f.Reference().SetVisible(False)
    if ref[0]=="D":
        f.Reference().SetVisible(False)
    if ref.startswith("SW"):
        px,py=rot(0,-7.65,a); f.Reference().SetPosition(V(x+px,y+py)); f.Reference().SetTextSize(pn.VECTOR2I(mm(.8),mm(.8))); f.Reference().SetTextThickness(mm(.12))
        LATE.append((ref,x+px,y+py,a))
    if ref=="U1": f.Reference().SetVisible(False)
    if ref[0] in "R": f.Reference().SetPosition(V(x-0+3.81,y)); f.Reference().SetTextSize(pn.VECTOR2I(mm(.8),mm(.8))); f.Reference().SetTextThickness(mm(.12))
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
    b.Add(q)
FS,BS=pn.F_SilkS,pn.B_SilkS
for t,x,y,a in LATE: txt(t,x,y,BS,.8,a)
for l,s in ((FS,"ESQUERDA"),(BS,"DIREITA")):
    txt(f"{TITLE} {REV}",96.5,58.3,l,1.6,th=.28)
txt("DIREITA: fechar JP1-3",94.5,55.3,BS,.9)
b.SetCopperLayerCount(2)
for l in (pn.F_Cu,pn.B_Cu):
    z=pn.ZONE(b); z.SetLayer(l); z.SetNet(N["GND"]); z.SetLocalClearance(mm(.25)); z.SetMinThickness(mm(.25))
    z.SetPadConnection(pn.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.3)); z.SetThermalReliefSpokeWidth(mm(.4))
    z.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName("GND")
    o=z.Outline(); o.NewOutline()
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    for q in ((min(xs),min(ys)),(max(xs),min(ys)),(max(xs),max(ys)),(min(xs),max(ys))): o.Append(V(*q))
    b.Add(z)
b.GetTitleBlock().SetTitle(f"{TITLE} - teclado split 36 teclas"); b.GetTitleBlock().SetRevision(REV)
b.BuildListOfNets()
pn.SaveBoard(str(HW/f"{NAME}.kicad_pcb"),b,True)
# copia so para o roteador: borda recuada e slots do RJ45 maiores garantem 0.4 mm ate o recorte
for s in [d for d in b.GetDrawings() if d.GetLayer()==pn.Edge_Cuts]: b.Remove(s)
edge(json.load(open(ROOT/"build/outline_route.json")))
for p in b.FindFootprintByReference("J1").Pads():
    if p.GetAttribute()==pn.PAD_ATTRIB_NPTH: p.SetSize(pn.VECTOR2I(mm(4.52+.5),mm(3.25+.5)))
pn.ExportSpecctraDSN(b,str(ROOT/"build"/f"{NAME}.dsn"))
print("ok",len(b.GetFootprints()))
