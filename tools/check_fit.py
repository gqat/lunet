"""Confere, em cada metade, o que o DRC nao ve: a placa e uma so, mas cada metade recebe pecas diferentes (rodar com o Python do KiCad).
1. pad nu de outra peca sob um corpo que pode ser metalico (RJ45, encoder); 2. solda sob o corpo de um switch."""
import pcbnew as pn, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from design import *
b=pn.LoadBoard(sys.argv[1] if len(sys.argv)>1 else str(HW/f"{NAME}.kicad_pcb")); mm=pn.FromMM
LEFT={"SW22","SW23","U1"}; RIGHT={"ENC1","DS1","U2","C1","C2","D24"}          # o resto vai nas duas
def on(ref,half): return ref not in (RIGHT if half=="left" else LEFT)
def rect(x0,y0,x1,y1):
    p=pn.SHAPE_POLY_SET(); p.NewOutline()
    for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)): p.Append(mm(x),mm(y))
    return p
def placed(p,f):
    a=f.GetOrientation()
    p.Rotate(a); p.Move(f.GetPosition()); return p
def pads(f): return [p for p in f.Pads() if p.GetAttribute()!=pn.PAD_ATTRIB_NPTH]
def overlap(body,p,layer):
    q=pn.SHAPE_POLY_SET(body); s=pn.SHAPE_POLY_SET(p.GetEffectivePolygon(layer)); q.BooleanIntersection(s); return q.Area()/1e12
bad=0
for half,top,mask in (("left",pn.F_Cu,pn.F_Mask),("right",pn.B_Cu,pn.B_Mask)):
    fps={f.GetReference():f for f in b.GetFootprints()}
    j=fps["J1"]  # corpo do RJ45: 15.3 x 17.75 mm, deslocado 1.27 na face B
    d=0 if half=="left" else 1.27; bodies=[("J1",placed(rect(-3.2+d,-3.77,12.1+d,13.97),j),0)]
    if half=="right": bodies.append(("ENC1",placed(rect(-5.85,-6.6,5.85,6),fps["ENC1"]),1))
    for ref,body,allowed in bodies:
        hit={}
        for f in b.GetFootprints():
            if f.GetReference()==ref: continue
            for p in pads(f):
                if p.IsOnLayer(mask) and p.IsOnLayer(top) and overlap(body,p,top)>.005: hit.setdefault(p.GetNetname(),[]).append(f"{f.GetReference()}.{p.GetNumber()}")
        ok=len(hit)<=allowed; bad+=not ok
        print("ok  " if ok else "ERRO",half,ref,"pads nus sob o corpo:",hit or "nenhum")      # uma rede so, com a carcaca isolada, nao fecha curto
    n=[]
    for ref,f in fps.items():
        if not ref.startswith("SW") or not on(ref,half): continue
        body=placed(rect(-6.9,-6.9,6.9,6.9),f)      # o corpo passa com folga no furo de 14 mm da placa superior
        for g in b.GetFootprints():
            if g is f or g.GetReference()==ref or not on(g.GetReference(),half): continue
            n+=[f"{ref} x {g.GetReference()}.{p.GetNumber()}" for p in pads(g) if p.IsOnLayer(mask) and p.IsOnLayer(top) and overlap(body,p,top)>.005]
    bad+=len(n); print("ok  " if not n else "ERRO",half,"solda sob switch:",n or "nenhuma")
sys.exit(bad>0)
