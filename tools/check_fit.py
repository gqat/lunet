"""Checks, for each half, what the DRC cannot see: the board is one, but each half gets different parts (run with KiCad's Python).
1. bare pad of another part under a body that may be metal (RJ45, encoder); 2. solder under a switch body;
3. case standoff x pads and SMD parts/sockets on the bottom side of each half."""
import pcbnew as pn, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from design import *
b=pn.LoadBoard(sys.argv[1] if len(sys.argv)>1 else str(HW/f"{NAME}.kicad_pcb")); mm=pn.FromMM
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
# the encoder is flipped: seen from side F, its body reaches 6.6 mm toward pins A and B and 6 mm the other way
r_post=float(os.environ.get("POST_TOP_R",POST_TOP_R))
bad=0
for half,top,mask,bot,bmask,bfab in (("left",pn.F_Cu,pn.F_Mask,pn.B_Cu,pn.B_Mask,pn.B_Fab),("right",pn.B_Cu,pn.B_Mask,pn.F_Cu,pn.F_Mask,pn.F_Fab)):
    fps={f.GetReference():f for f in b.GetFootprints()}
    j=fps["J1"]  # RJ45 body: 15.3 x 17.75 mm, shifted 1.27 on side B
    d=0 if half=="left" else 1.27; bodies=[("J1",placed(rect(-3.2+d,-3.77,12.1+d,13.97),j),0)]
    if half=="right": bodies.append(("ENC1",placed(rect(-5.85,-6,5.85,6.6),fps["ENC1"]),1))
    for ref,body,allowed in bodies:
        hit={}
        for f in b.GetFootprints():
            if f.GetReference()==ref: continue
            for p in pads(f):
                if p.IsOnLayer(mask) and p.IsOnLayer(top) and overlap(body,p,top)>.005: hit.setdefault(p.GetNetname(),[]).append(f"{f.GetReference()}.{p.GetNumber()}")
        ok=len(hit)<=allowed; bad+=not ok
        print("ok  " if ok else "ERROR",half,ref,"bare pads under the body:",hit or "none")      # one net only: with the housing isolated, it does not close a short
    n=[]
    for ref,f in fps.items():
        if not ref.startswith("SW") or not on(ref,half): continue
        body=placed(rect(-6.9,-6.9,6.9,6.9),f)      # the body clears the 14 mm hole in the switch plate
        for g in b.GetFootprints():
            if g is f or g.GetReference()==ref or not on(g.GetReference(),half): continue
            n+=[f"{ref} x {g.GetReference()}.{p.GetNumber()}" for p in pads(g) if p.IsOnLayer(mask) and p.IsOnLayer(top) and overlap(body,p,top)>.005]
    bad+=len(n); print("ok  " if not n else "ERROR",half,"solder under a switch:",n or "none")
    # case standoff (radius r_post) x pads, hotswap sockets and SMD bodies on the bottom side
    ph=[]; best=(1e9,"")
    for hi,(hx,hy) in enumerate(HOLES,1):
        hc=pn.VECTOR2I(mm(OX+hx),mm(OY+hy))
        for ref,f in fps.items():
            if ref.startswith("H") or not on(ref,half): continue
            for p in pads(f):
                if p.IsOnLayer(bot) and p.IsOnLayer(bmask):
                    cl=pn.SHAPE_POLY_SET(p.GetEffectivePolygon(bot)).Distance(hc)/1e6-r_post
                    if cl<best[0]: best=(cl,f"H{hi} x {ref}.{p.GetNumber()}")
                    if cl<POST_CLEAR: ph.append(f"H{hi} x {ref}.{p.GetNumber()} ({cl:+.3f} mm)")
            if ref.startswith("SW"):
                fpn=str(f.GetFPID().GetLibItemName())
                sg=1 if bot==pn.B_Cu else -1
                if "Reversible" in fpn: sb=placed(rect(-4.6,1*sg,5.1,6.9*sg),f)
                elif "Back" in fpn: sb=placed(rect(-4.6,-6.9,5.1,-1),f)       # right half only, socket on side F
                else: sb=placed(rect(-5.1,-6.9,4.6,-1),f) if bot==pn.B_Cu else None
                if sb is not None:
                    cl=sb.Distance(hc)/1e6-r_post
                    if cl<best[0]: best=(cl,f"H{hi} x {ref} socket")
                    if cl<POST_CLEAR: ph.append(f"H{hi} x {ref} socket ({cl:+.3f} mm)")
            elif (f.GetAttributes()&pn.FP_SMD) and f.GetLayer()==bot:
                ds=[]
                for g in f.GraphicalItems():
                    if g.GetLayer()==bfab and isinstance(g,pn.PCB_SHAPE):
                        poly=pn.SHAPE_POLY_SET(); g.TransformShapeToPolygon(poly,bfab,0,mm(.01),pn.ERROR_INSIDE)
                        if not poly.IsEmpty(): ds.append(poly.Distance(hc)/1e6)
                if ds:
                    cl=min(ds)-r_post
                    if cl<best[0]: best=(cl,f"H{hi} x {ref} body")
                    if cl<POST_CLEAR: ph.append(f"H{hi} x {ref} body ({cl:+.3f} mm)")
    bad+=len(ph)
    print("ok  " if not ph else "ERROR",half,f"standoffs (r={r_post:.2f}, min={best[0]:+.3f} mm at {best[1]}):",ph or "no collision")
sys.exit(bad>0)
