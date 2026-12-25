"""Reads the KiCad netlist and generates the hardware table (both halves + straight cable)."""
import sys,pathlib
R=pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"tools"))
from sexpr import *
n=parse(open(R/"build/lunet.net",encoding="utf8").read()); P={}
for x in all_(get(n,"nets"),"net"):
    for nd in all_(x,"node"): P[(get(nd,"ref")[1],get(nd,"pin")[1])]=get(x,"name")[1]
inv={}
for (r,p),v in P.items(): inv.setdefault(v,[]).append((r,p))
gpio=lambda net:[int(p) for r,p in inv[net] if r=="U1" and p.isdigit()]
def one(l): assert len(l)==1,l; return l[0]
keys=[]                                     # per key: (row net, column net)
for i in range(1,24):
    assert P[(f"D{i}","1")] in (P[(f"SW{i}","1")],P[(f"SW{i}","2")])
    col=P[(f"SW{i}","2")]; assert P[(f"D{i}","1")]==P[(f"SW{i}","1")]; keys.append((P[(f"D{i}","2")],col))
# cable: left pin n = pad n; right pin n = pad 10-n (connector on the back)
cable={P[("J1",str(10-k))]:P[("J1",str(k))] for k in range(1,9)}   # right net -> left net
assert cable["GND"]=="GND" and cable["/VLINK"]=="/VLINK" and {P[("F1","1")],P[("F1","2")]}=={"/VLINK","+3V3"}
assert {P[(d,p)] for d in ("D25","D26") for p in "1346"}>={f"/L{i}" for i in (2,3,4,6,7,8)}
assert {P[(f"R{i}",p)] for i in (1,2,3) for p in "12"}=={"+3V3","/L6","/L7","/L8"}
assert P[("U2","16")]=="+3V3"==P[("U2","6")] and P[("U2","8")]=="GND"==P[("U2","4")]==P[("U2","5")]
jp={}
for j in ("JP1","JP2","JP3"):
    a,b=P[(j,"1")],P[(j,"2")]; jp[a]=b
Y={P[("U2",p)]:i for i,p in enumerate(["15","14","13","12","11","10","9","7"])}
sel=[one(gpio(cable[P[("U2",p)]])) for p in ("1","2","3")]
def diode_row(net): return one([P[(r,"2")] for r,p in inv[net] if r[0]=="D" and p=="1"])
L=[(one(gpio(r)),one(gpio(c))) for r,c in keys]
assert P[("ENC1","C")]==P[("ENC1","S2")]
keys=keys[:21]+[(diode_row(P[("ENC1",n)]),P[("ENC1","C")]) for n in ("A","B","S1")]   # right: A, B, button
D=[(one(gpio(cable[jp[r]])),Y[c]) for r,c in keys]
tie=one([P[("SW24",p)] for p in "12" if P[("SW24",p)]!="GND"]); assert "GND" in (P[("SW24","1")],P[("SW24","2")])   # SW24: a row to GND
print("static const int TIE=%d;"%one(gpio(cable[jp[tie]])))
print("static const int SEL[3]={%s};"%",".join(map(str,sel)))
for nm,t in (("LEFT",L),("RIGHT",D)): print("static const int %s[%d][2]={%s};"%(nm,len(t),",".join("{%d,%d}"%x for x in t)))
