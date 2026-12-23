"""Importa o roteamento (SES), preenche os planos e confere a regra de 45 graus."""
import pcbnew as pn, sys, os, math, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from design import *
p=str(HW/f"{NAME}.kicad_pcb"); b=pn.LoadBoard(p)
assert pn.ImportSpecctraSES(b,str(HW/"routing"/f"{NAME}.ses"))
def seg(t,a,c):
    n=pn.PCB_TRACK(b); n.SetStart(pn.VECTOR2I(*a)); n.SetEnd(pn.VECTOR2I(*c)); n.SetWidth(t.GetWidth()); n.SetLayer(t.GetLayer()); n.SetNet(t.GetNet()); b.Add(n); return n
def tracks(): return [t for t in b.GetTracks() if t.GetClass()=="PCB_TRACK"]
# segmento em angulo livre -> reta + diagonal de 45
for t in tracks():
    a,c=t.GetStart(),t.GetEnd(); dx,dy=c.x-a.x,c.y-a.y; m=min(abs(dx),abs(dy))
    if m>2000 and abs(abs(dx)-abs(dy))>2000:
        sx,sy=(1 if dx>0 else -1),(1 if dy>0 else -1); k=(a.x+sx*m,a.y+sy*m)
        seg(t,(a.x,a.y),k); seg(t,k,(c.x,c.y)); b.Remove(t)
VIAS=[t for t in b.GetTracks() if t.GetClass()=="PCB_VIA"]
# trilha que parou na beirada do pad da mesma rede: entra 0.4 mm no pad
for t in tracks():
    for e in (t.GetStart(),t.GetEnd()):
        for q in b.GetPads():
            if q.GetNetCode()!=t.GetNetCode() or not q.IsOnLayer(t.GetLayer()): continue
            r=q.GetBoundingBox(); dx=max(r.GetLeft()-e.x,0,e.x-r.GetRight()); dy=max(r.GetTop()-e.y,0,e.y-r.GetBottom())
            if 0<dx+dy<150000 and min(dx,dy)==0 and not any(o.HitTest(e) for o in tracks() if o.m_Uuid!=t.m_Uuid and o.GetLayer()==t.GetLayer()):
                c=q.GetPosition(); k=(e.x+(0 if dx==0 else (400000 if c.x>e.x else -400000)),e.y+(0 if dy==0 else (400000 if c.y>e.y else -400000)))
                seg(t,(e.x,e.y),k); print("trilha estendida ate",q.GetParentFootprint().GetReference(),q.GetNumber())
# canto de 90 -> chanfro de 45
for _ in range(12):
    at=collections.defaultdict(list)
    for t in tracks():
        for e in (0,1):
            p0=t.GetEnd() if e else t.GetStart(); at[(p0.x,p0.y,t.GetLayer())].append((t,e))
    hit={(q.GetPosition().x,q.GetPosition().y) for q in list(b.GetPads())+[v for v in b.GetTracks() if v.GetClass()=="PCB_VIA"]}
    used=set(); n=0
    for (x,y,l),v in at.items():
        if len(v)!=2 or (x,y) in hit or any(id(t) in used for t,_ in v): continue
        vec=[]
        for t,e in v:
            o=t.GetStart() if e else t.GetEnd(); vec.append((o.x-x,o.y-y))
        L=[math.hypot(*q) for q in vec]
        if min(L)<1000: continue
        k=(vec[0][0]*vec[1][0]+vec[0][1]*vec[1][1])/L[0]/L[1]
        if .68<k<.73:            # agudo (45): corta com perpendicular, o 90 restante vira chanfro na proxima volta
            d=.45*min(L[0]/math.sqrt(2),L[1]); (t1,e1),(t2,e2)=v; used|={id(t1),id(t2)}
            q1=tuple(round(o+w/L[0]*d*math.sqrt(2)) for o,w in zip((x,y),vec[0])); q2=tuple(round(o+w/L[1]*d) for o,w in zip((x,y),vec[1]))
            (t1.SetEnd if e1 else t1.SetStart)(pn.VECTOR2I(*q1)); (t2.SetEnd if e2 else t2.SetStart)(pn.VECTOR2I(*q2)); seg(t1,q1,q2); n+=1; continue
        if abs(k)>.05: continue
        d=min(.8e6,min(L)*.45); P=[]
        for w in VIAS:               # o chanfro nao pode encostar em via de outra rede
            if w.GetNetCode()==v[0][0].GetNetCode(): continue
            ox,oy=w.GetPosition().x-x,w.GetPosition().y-y; pr=[(ox*q[0]+oy*q[1])/ln for q,ln in zip(vec,L)]
            if min(pr)>0 and max(pr)<2.5e6: d=min(d,max(.2e6,sum(pr)-(w.GetWidth(pn.F_Cu)/2+.33e6)*math.sqrt(2)))
        for (t,e),q,ln in zip(v,vec,L):
            p1=(round(x+q[0]/ln*d),round(y+q[1]/ln*d)); P.append(p1); used.add(id(t))
            (t.SetEnd if e else t.SetStart)(pn.VECTOR2I(*p1))
        seg(v[0][0],*P); n+=1
    if not n: break
for q in b.FindFootprintByReference('J1').Pads():
    if q.GetNumber() =='1': q.SetThermalSpokeAngleDegrees(45)
for t in tracks():
    if t.GetWidth()<200000: t.SetWidth(200000)
# retoque deste roteamento em volta do D26: folga da rede L7 e uma via para o GND do pino 2, que ficou cercado
def at(x,y): return round((OX+x)*1e6),round((OY+y)*1e6)
def near(p,q): return math.hypot(p.x-q[0],p.y-q[1])<3000
def redo(net,old,new):
    for a,c in old:
        hit=[t for t in tracks() if t.GetNetname()==net and ((near(t.GetStart(),at(*a)) and near(t.GetEnd(),at(*c))) or (near(t.GetStart(),at(*c)) and near(t.GetEnd(),at(*a))))]
        assert len(hit)==1,("o roteamento mudou: refaca o retoque",net,a,c); ref=(hit[0].GetWidth(),hit[0].GetLayer(),hit[0].GetNet()); b.Remove(hit[0])
    for a,c in zip(new,new[1:]):
        n=pn.PCB_TRACK(b); n.SetStart(pn.VECTOR2I(*at(*a))); n.SetEnd(pn.VECTOR2I(*at(*c))); n.SetWidth(ref[0]); n.SetLayer(ref[1]); n.SetNet(ref[2]); b.Add(n)
redo("/L7",[((85.556,66.279),(85.556,64.238)),((85.556,64.238),(85.667,64.127)),((85.667,64.127),(85.802,64.127)),((85.802,64.127),(86.002,63.927)),((86.002,63.927),(86.002,63.816)),((86.002,63.816),(86.093,63.725)),((86.093,63.725),(86.625,63.725)),((86.625,63.725),(86.85,63.5))],
    [(85.556,66.279),(85.556,64.198),(86.254,63.5),(86.85,63.5)])
redo("/L6",[((89.353,66.716),(87.905,65.267)),((87.905,65.267),(87.772,65.4)),((87.772,65.4),(86.85,65.4))],[(89.353,66.716),(88.037,65.4),(86.85,65.4)])
redo("/L6",[((87.989,61.576),(87.989,65.183)),((87.989,65.183),(87.905,65.267))],[(87.989,61.576),(87.989,62.2),(88.46,62.671),(88.46,65.823)])
v=pn.PCB_VIA(b); v.SetPosition(pn.VECTOR2I(*at(87.85,64.3))); v.SetWidth(600000); v.SetDrill(300000); v.SetNet(b.FindNet("GND")); b.Add(v); VIAS.append(v)
# costura de GND: vias em grade onde os dois planos existem, para a face F nao ficar com cobre solto
Z=list(b.Zones())
for z in Z: z.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_NEVER)
pn.ZONE_FILLER(b).Fill(b.Zones())
F=[z.GetFilledPolysList(z.GetLayer()) for z in Z]; gnd=Z[0].GetNet(); RV=620000
pts=[(0,0)]+[(round(r*math.cos(i*math.pi/8)),round(r*math.sin(i*math.pi/8))) for r in (RV,RV//2) for i in range(16)]
ok=lambda x,y: all(f.Contains(pn.VECTOR2I(x+a,y+c)) for f in F for a,c in pts)
bb=b.GetBoardEdgesBoundingBox(); G=8000000; W=3000000; nv=0; mm=1000000
marca=(OX*mm+BADGE[0]*mm-3*mm,OX*mm+BADGE[0]*mm+24*mm,OY*mm+BADGE[1]*mm-2.5*mm,OY*mm+BADGE[1]*mm+2.5*mm)
for gx in range(bb.GetLeft(),bb.GetRight(),G):
    for gy in range(bb.GetTop(),bb.GetBottom(),G):
        c=[(abs(dx)+abs(dy),gx+G//2+dx,gy+G//2+dy) for dx in range(-W,W+1,500000) for dy in range(-W,W+1,500000)]
        for _,x,y in sorted(c):
            if marca[0]<x<marca[1] and marca[2]<y<marca[3]: continue
            if ok(x,y) and all(math.hypot(w.GetPosition().x-x,w.GetPosition().y-y)>900000 for w in VIAS):
                v=pn.PCB_VIA(b); v.SetPosition(pn.VECTOR2I(x,y)); v.SetWidth(600000); v.SetDrill(300000); v.SetNet(gnd); b.Add(v); nv+=1; break
print("vias de costura",nv)
for z in Z: z.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_ALWAYS)
pn.ZONE_FILLER(b).Fill(b.Zones()); pn.SaveBoard(p,b)
tr=[t for t in b.GetTracks() if t.GetClass()=="PCB_TRACK"]; L=0; bad=[]
for t in tr:
    d=t.GetEnd()-t.GetStart(); L+=t.GetLength()/1e6
    if min(abs(d.x),abs(d.y))>2000 and abs(abs(d.x)-abs(d.y))>2000: bad.append((t.GetNetname(),d.x/1e6,d.y/1e6))
at=collections.defaultdict(list)
for t in tr:
    for a,c in ((t.GetStart(),t.GetEnd()),(t.GetEnd(),t.GetStart())): at[(a.x,a.y,t.GetLayer())].append((c.x-a.x,c.y-a.y))
pads={(q.GetPosition().x,q.GetPosition().y) for q in list(b.GetPads())+[v for v in b.GetTracks() if v.GetClass()=='PCB_VIA']}
sharp=0
for (x,y,l),v in at.items():
    if len(v)==2 and (x,y) not in pads and min(math.hypot(*q) for q in v)>1000:   # ignora residuo < 1 um
        (a,c),(d,e)=v; k=(a*d+c*e)/math.hypot(a,c)/math.hypot(d,e)
        if k>-.70: sharp+=1; bad.append(("canto",(x/1e6,y/1e6),round(k,2)))
print(f"{len(tr)} trilhas, {L:.0f} mm, {sum(t.GetClass()=='PCB_VIA' for t in b.GetTracks())} vias; fora da regra: {len(bad)}; cantos >45: {sharp}",bad[:5])
