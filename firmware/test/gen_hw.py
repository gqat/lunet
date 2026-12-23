"""Le o netlist do KiCad e gera a tabela do hardware (as duas metades + cabo direto)."""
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
keys=[]                                     # por chave: (rede da linha, rede da coluna)
for i in range(1,24):
    assert P[(f"D{i}","1")] in (P[(f"SW{i}","1")],P[(f"SW{i}","2")])
    col=P[(f"SW{i}","2")]; assert P[(f"D{i}","1")]==P[(f"SW{i}","1")]; keys.append((P[(f"D{i}","2")],col))
# cabo: pino n esquerdo = pad n; pino n direito = pad 10-n (conector no verso)
cable={P[("J1",str(10-k))]:P[("J1",str(k))] for k in range(1,9)}   # rede direita -> rede esquerda
assert cable["GND"]=="GND" and cable["+3V3"]=="+3V3"
assert P[("U2","16")]=="+3V3"==P[("U2","6")] and P[("U2","8")]=="GND"==P[("U2","4")]==P[("U2","5")]
jp={}
for j in ("JP1","JP2","JP3"):
    a,b=P[(j,"1")],P[(j,"2")]; jp[a]=b
Y={P[("U2",p)]:i for i,p in enumerate(["15","14","13","12","11","10","9","7"])}
sel=[one(gpio(cable[P[("U2",p)]])) for p in ("1","2","3")]
def diode_row(net): return one([P[(r,"2")] for r,p in inv[net] if r[0]=="D" and p=="1"])
L=[(one(gpio(r)),one(gpio(c))) for r,c in keys]
assert P[("ENC1","C")]==P[("ENC1","S2")]
keys=keys[:21]+[(diode_row(P[("ENC1",n)]),P[("ENC1","C")]) for n in ("A","B","S1")]   # direita: A, B, botao
D=[(one(gpio(cable[jp[r]])),Y[c]) for r,c in keys]
assert P[("DS1","1")]=="GND" and P[("DS1","2")]=="+3V3"
print("static const int SCL=%d,SDA=%d;"%tuple(one(gpio(cable[P[("DS1",p)]])) for p in ("3","4")))
print("static const int SEL[3]={%s};"%",".join(map(str,sel)))
for nm,t in (("LEFT",L),("RIGHT",D)): print("static const int %s[%d][2]={%s};"%(nm,len(t),",".join("{%d,%d}"%x for x in t)))
