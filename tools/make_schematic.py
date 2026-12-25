"""Gera o esquematico (fios na matriz, rotulos entre blocos) e a biblioteca de simbolos."""
import uuid, re, json
from design import *
from sexpr import *
K=pathlib.Path(os.environ.get("KICAD10_SYMBOL_DIR","C:/Program Files/KiCad/10.0/share/kicad/symbols"))
def uid(*k): return str(uuid.uuid5(uuid.NAMESPACE_URL,"lunet-sch/"+"/".join(map(str,k))))
ROOTU=uid("root")
def libsym(lib,name):
    t=open(K/f"{lib}.kicad_sym",encoding="utf8").read()
    b=block(t,t.index(f'(symbol "{name}"'))
    assert "(extends" not in b, name
    return b
def box(name,ref,pins,w,fp,descr):
    h=max(p[3] for p in pins)+2.54
    lo=min(p[3] for p in pins)-2.54
    ps="".join(f'(pin {ty} line (at {x:g} {y:g} {a}) (length 2.54) (name "{n}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.27 1.27)))))\n' for num,n,x,y,a,ty in pins)
    pr=lambda k,v,y,hide="": f'(property "{k}" "{v}" (at 0 {y:g} 0) (effects (font (size 1.27 1.27)){hide}))\n'
    return f'''(symbol "{name}" (exclude_from_sim no) (in_bom yes) (on_board yes)
{pr("Reference",ref,h+1.5)}{pr("Value",name,lo-1.5)}{pr("Footprint",fp,0," (hide yes)")}{pr("Datasheet","",0," (hide yes)")}{pr("Description",descr,0," (hide yes)")}
(symbol "{name}_0_1" (rectangle (start {-w} {h:g}) (end {w} {lo:g}) (stroke (width 0.254) (type default)) (fill (type background))))
(symbol "{name}_1_1" {ps}))'''
L=["5V","GND","3V3","29","28","27","26","15","14"]
pins=[]
for i,n in enumerate(L):
    ty={"5V":"power_out","GND":"power_in","3V3":"power_out"}.get(n,"bidirectional")
    pins.append((n,n if n in("5V","GND","3V3") else "GP"+n,-12.7,10.16-2.54*i,0,ty))
for i in range(11): pins.append((str(i),f"GP{i}",12.7,10.16-2.54*i,180,"bidirectional"))
CUS={"RP2040_Zero":box("RP2040_Zero","U",pins,10.16,f"{LIB}:RP2040_Zero_THT","Waveshare RP2040-Zero, side pins"),
 "RJ45_Reversible":box("RJ45_Reversible","J",[(str(k),f"E{k}"+(f"/D{10-k}" if k>1 else "") if k<9 else "D1",-12.7,10.16-2.54*(k-1),0,"passive") for k in range(1,10)]+[("SH","SH",-12.7,-12.7,0,"passive")],10.16,f"{LIB}:RJ45_8P8C_Reversible","Reversible RJ45: E=pin with the connector on the left half, D=on the right half")}
CUS["Encoder_EC11"]=box("Encoder_EC11","ENC",[("A","A",-10.16,5.08,0,"passive"),("C","C",-10.16,0,0,"passive"),("B","B",-10.16,-5.08,0,"passive"),("S1","S1",10.16,5.08,180,"passive"),("S2","S2",10.16,-5.08,180,"passive"),("MP","MP",10.16,0,180,"passive")],7.62,f"{LIB}:Encoder_EC11_Switch","Rotary encoder with button")
CUS["OLED_I2C"]=box("OLED_I2C","DS",[(str(i+1),n,-10.16,3.81-2.54*i,0,"passive") for i,n in enumerate(("GND","VCC","SCL","SDA"))],7.62,f"{LIB}:OLED_0.49in_64x32_I2C","Display OLED 64x32 I2C")
(HW/"lib"/f"{LIB}.kicad_sym").write_text('(kicad_symbol_lib (version 20241209) (generator "design_py")\n'+"\n".join(CUS.values())+"\n)\n",encoding="utf8")
LIBS={}
def reg(lid):
    if lid in LIBS: return
    lib,n=lid.split(":")
    b=CUS[n] if lib==LIB else libsym(lib,n)
    LIBS[lid]=b.replace(f'(symbol "{n}"',f'(symbol "{lid}"',1)
def pinpos(lid):
    out={}
    s=parse(LIBS[lid])
    for sub in all_(s,"symbol"):
        if not sub[1].endswith("_1"): continue      # estilo de corpo normal
        for p in all_(sub,"pin"): a=get(p,"at"); out[get(p,"number")[1]]=(float(a[1]),float(a[2]))
    return out
O=[];NP=[0]
def g(v): return f"{round(v,4):g}"
def wire(*pts):
    for i in range(len(pts)-1):
        a,b=pts[i],pts[i+1]
        O.append(f'(wire (pts (xy {g(a[0])} {g(a[1])}) (xy {g(b[0])} {g(b[1])})) (stroke (width 0) (type default)) (uuid "{uid("w",len(O))}"))')
def junc(x,y): O.append(f'(junction (at {g(x)} {g(y)}) (diameter 0) (color 0 0 0 0) (uuid "{uid("j",len(O))}"))')
def label(n,x,y,a=0):
    O.append(f'(label "{n}" (at {g(x)} {g(y)} {a}) (effects (font (size 1.27 1.27)) (justify {"right" if a==180 else "left"} bottom)) (uuid "{uid("l",len(O))}"))')
def nc(x,y): O.append(f'(no_connect (at {g(x)} {g(y)}) (uuid "{uid("n",len(O))}"))')
def text(t,x,y,s=1.8): O.append(f'(text "{t}" (exclude_from_sim no) (at {g(x)} {g(y)} 0) (effects (font (size {s} {s}) (bold yes)) (justify left)) (uuid "{uid("t",len(O))}"))')
def note(t,x,y): O.append(f'(text "{t}" (exclude_from_sim no) (at {g(x)} {g(y)} 0) (effects (font (size 1.3 1.3)) (justify left top)) (uuid "{uid("t",len(O))}"))')
def sym(lid,ref,val,x,y,rotd=0,fp="",rp=(2.5,-1.5),vp=(2.5,1.5),bom=True,hideval=False):
    reg(lid); pp=pinpos(lid); out={}
    for n,(px,py) in pp.items():
        a=math.radians(rotd); qx=px*math.cos(a)-py*math.sin(a); qy=px*math.sin(a)+py*math.cos(a)
        out[n]=(round(x+qx,4),round(y-qy,4))
    pw=lid.startswith("power:")
    P=lambda k,v,dx,dy,h: f'(property "{k}" "{v}" (at {g(x+dx)} {g(y+dy)} {rotd if rotd in(90,) else 0}) (effects (font (size 1.27 1.27)){" (justify left)" if not pw and rotd!=90 else ""}{" (hide yes)" if h else ""}))'
    O.append(f'''(symbol (lib_id "{lid}") (at {g(x)} {g(y)} {rotd}) (unit 1) (exclude_from_sim no) (in_bom {"yes" if bom else "no"}) (on_board yes) (dnp no) (uuid "{uid("s",ref)}")
{P("Reference",ref,*rp,pw)} {P("Value",val,*vp,hideval)} {P("Footprint",fp,0,0,True)} {P("Datasheet","",0,0,True)} {P("Description","",0,0,True)}
{" ".join(f'(pin "{n}" (uuid "{uid("p",ref,n)}"))' for n in pp)}
(instances (project "{NAME}" (path "/{ROOTU}" (reference "{ref}") (unit 1)))))''')
    return out
def pwr(n,x,y,rotd=0):
    NP[0]+=1; sym(f"power:{n}",f"#PWR{NP[0]:02d}",n,x,y,rotd,vp=(0,-3.8 if n!="GND" else 4.2),rp=(0,0))
DFP=f"{LIB}:D_DO-35_or_SOD-123_Reversible"
# --- matriz
X0,Y0=30.48,40.64; DX,DY=25.4,22.86
text("3x7 MATRIX PER HALF (column 6 = thumbs) - active-low columns, pulled-up rows",X0-10.16,Y0-12.7)
for r in range(3):
    y=Y0+r*DY; pts=[(X0-7.62,y)]
    for c in range(7): pts.append((X0+c*DX,y))
    wire(*pts); label(f"ROW{r}",X0-7.62,y)
    for c in range(7):
        i=next(i for i,k in enumerate(KEYS) if k[1]==r and k[2]==c); n=i+1; x=X0+c*DX
        if c<6: junc(x,y)
        sym("Device:D",f"D{n}","1N4148",x,y+3.81,90,DFP,rp=(-3.2,0),vp=(3.2,0),hideval=True)
        sym("Switch:SW_Push",f"SW{n}","MX",x+5.08,y+7.62,0,f"{LIB}:SW_MX_Hotswap_Reversible_1.00u",rp=(-2.5,-3.2),vp=(-2,3),hideval=True)
for c in range(7):
    x=X0+c*DX+10.16
    ys=[Y0+r*DY+7.62 for r in range(3)]+[Y0+2*DY+15.24]
    wire(*[(x,y) for y in ys]); [junc(x,y) for y in ys[1:3]]
    label(f"COL{c}",x,ys[-1],0)
def stub(p,n,d,L=5.08):
    q=(p[0]+d*L,p[1]); wire(p,q); label(n,q[0],q[1],0 if d>0 else 180)
# --- zona interna: SW22/SW23 na esquerda, encoder na direita, mesmos diodos
x=X0+7*DX+7.62; text("INNER ZONE",x-2.54,Y0-12.7)
SOD="Diode_SMD:D_SOD-123"
e=sym(f"{LIB}:Encoder_EC11","ENC1","EC11 (right only)",x+43.18,Y0+DY+7.62,0,f"{LIB}:Encoder_EC11_Switch",rp=(-7,-11),vp=(-7,11.5))
nets=("ENC_A","ENC_B","ENC_S")
for r_ in range(3):
    y=Y0+r_*DY
    sym("Device:D",f"D{22+r_}","1N4148W",x,y+3.81,90,SOD,rp=(-3.2,0),vp=(3.2,0),hideval=True)
    wire((x-5.08,y),(x,y)); label(f"ROW{r_}",x-5.08,y,180)
    if r_<2:
        sym("Switch:SW_Push",f"SW{22+r_}","MX (left only)",x+5.08,y+7.62,0,f"{LIB}:SW_MX_Hotswap_1.00u",rp=(-2.5,-3.2),vp=(-2,3),hideval=True)
        wire((x+10.16,y+7.62),(x+12.7,y+7.62)); label("COL7",x+12.7,y+7.62)
        junc(x,y+7.62)
    wire((x,y+7.62),(x,y+11.43)); label(nets[r_],x,y+11.43)
for pin,n in (("A","ENC_A"),("B","ENC_B"),("C","COL7"),("S1","ENC_S"),("S2","COL7")): stub(e[pin],n,-1 if e[pin][0]<x+43.18 else 1,3.81)
nc(*e["MP"])
# --- MCU
bx,by=50.8,139.7
text("MCU - fit on the LEFT half ONLY",bx-22.86,by-20.32)
p=sym(f"{LIB}:RP2040_Zero","U1","RP2040-Zero",bx,by,0,f"{LIB}:RP2040_Zero_THT",rp=(-10,-15.2),vp=(-10,15.5))
for gp,n in GPIO.items(): stub(p[str(gp)],n,-1 if p[str(gp)][0]<bx else 1)
nc(*p["5V"])
wire(p["GND"],(p["GND"][0]-10.16,p["GND"][1]),(p["GND"][0]-15.24,p["GND"][1])); pwr("GND",p["GND"][0]-15.24,p["GND"][1])
fx=p["GND"][0]-10.16; junc(fx,p["GND"][1]); sym("power:PWR_FLAG","#FLG01","PWR_FLAG",fx,p["GND"][1],0,vp=(0,-3.8),rp=(0,0))
q=(p["3V3"][0]-10.16,p["3V3"][1]); wire(p["3V3"],(p["3V3"][0]-2.54,p["3V3"][1]))
wire((p["3V3"][0]-2.54,p["3V3"][1]),(p["3V3"][0]-2.54,by-15.24)); pwr("+3V3",p["3V3"][0]-2.54,by-15.24)
# --- RJ45
jx,jy=134.62,139.7
text("RJ45 LINK - straight cable (T568B-T568B)",jx-27.94,jy-20.32)
p=sym(f"{LIB}:RJ45_Reversible","J1","RJ45 8P8C",jx,jy,0,f"{LIB}:RJ45_8P8C_Reversible",rp=(-10,-15.2),vp=(-10,19))
for k in (2,3,4,6,7,8): stub(p[str(k)],f"L{k}",-1)
stub(p["5"],"VLINK",-1)
gx=p["1"][0]-20.32
wire(p["1"],(gx,p["1"][1]),(gx,p["9"][1]),(gx,p["SH"][1]),(gx,p["SH"][1]+5.08))
wire(p["9"],(gx,p["9"][1])); wire(p["SH"],(gx,p["SH"][1])); junc(gx,p["9"][1]); junc(gx,p["SH"][1]); pwr("GND",gx,p["SH"][1]+5.08)
# --- decodificador
ux,uy=218.44,139.7
text("DECODER - fit on the RIGHT half ONLY",ux-27.94,uy-25.4)
p=sym("74xx:74HC138","U2","74HC138D",ux,uy,0,"Package_SO:SOIC-16_3.9x9.9mm_P1.27mm",rp=(3,-14),vp=(3,12.5))
for pin,n in (("1","L8"),("2","L7"),("3","L6")): stub(p[pin],n,-1)
for i,pin in enumerate(["15","14","13","12","11","10","9","7"]): stub(p[pin],f"COL{i}",1)

ex=p["4"][0]-5.08
wire(p["4"],(ex,p["4"][1]),(ex,p["5"][1]),(ex,p["8"][1]+2.54)); wire(p["5"],(ex,p["5"][1])); junc(ex,p["5"][1]); pwr("GND",ex,p["8"][1]+2.54)
wire(p["6"],(ex-7.62,p["6"][1])); pwr("+3V3",ex-7.62,p["6"][1])
pwr("+3V3",*p["16"]); pwr("GND",*p["8"])
cx=ux+38.1
c=sym("Device:C","C1","100nF",cx,uy,0,"Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder",rp=(3,-1.3),vp=(3,1.5))
pwr("+3V3",*c["1"]); pwr("GND",*c["2"])
c=sym("Device:C","C2","10uF",cx+15.24,uy,0,"Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder",rp=(3,-1.3),vp=(3,1.5))
pwr("+3V3",*c["1"]); pwr("GND",*c["2"])
# --- display: divide A0 (SDA) e A1 (SCL) com a selecao de coluna
dx,dy=ux+99.06,uy
text("DISPLAY - RIGHT only (optional)",dx-27.94,uy-25.4)
p=sym(f"{LIB}:OLED_I2C","DS1","OLED 64x32",dx,dy,0,f"{LIB}:OLED_0.49in_64x32_I2C",rp=(-7,-8.5),vp=(-7,8.5))
stub(p["3"],"L7",-1); stub(p["4"],"L8",-1)
wire(p["2"],(p["2"][0]-15.24,p["2"][1])); pwr("+3V3",p["2"][0]-15.24,p["2"][1])
wire(p["1"],(p["1"][0]-5.08,p["1"][1]),(p["1"][0]-5.08,p["1"][1]-7.62),(p["1"][0]-20.32,p["1"][1]-7.62),(p["1"][0]-20.32,p["1"][1]+12.7)); pwr("GND",p["1"][0]-20.32,p["1"][1]+12.7)
# --- pull-ups do link
rx,ry=287.02,50.8
RX=0
text("LINK PULL-UPS - both halves",rx-10.16,ry-17.78)
for i,n in enumerate(["L8","L7","L6"]):
    x=rx+i*15.24
    r=sym("Device:R",f"R{i+1}","10k",x,ry,0,"Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder",rp=(2,-1),vp=(2,1.5))
    pwr("+3V3",*r["1"]); e=(x,r["2"][1]+5.08); wire(r["2"],e); label(n,*e,0)
# --- protecao do cabo: fusivel rearmavel na alimentacao e supressores nas seis linhas, nas duas metades
sx,sy=370.84,50.8
text("LINK PROTECTION - both halves",sx-25.4,ry-17.78)
q=sym("Device:Polyfuse","F1","200mA",sx,sy,90,"Fuse:Fuse_0805_2012Metric_Pad1.15x1.40mm_HandSolder",rp=(-1.3,-3),vp=(-3,3.5))
l,r=sorted((q["1"],q["2"])); stub(l,"VLINK",-1); wire(r,(r[0]+5.08,r[1])); pwr("+3V3",r[0]+5.08,r[1])
for i,nets_ in enumerate((("L2","L3","L4","VLINK"),("L6","L7","L8",None))):
    y=sy+30.48+i*38.1
    q=sym("Power_Protection:SRV05-4",f"D{25+i}","SRV05-4",sx,y,0,"Package_TO_SOT_SMD:SOT-23-6_Handsoldering",rp=(3,-12),vp=(3,12))
    pwr("GND",*q["2"]); pwr("+3V3",*q["5"])
    for pin,n in zip(("1","3","4","6"),nets_):
        if n: stub(q[pin],n,-1 if q[pin][0]<sx else 1)
        else: nc(*q[pin])
# --- jumpers
text("JUMPERS - solder closed on the RIGHT half ONLY",rx-10.16,ry+27.94)
for i,(a,b) in enumerate((("ROW0","L2"),("ROW1","L3"),("ROW2","L4"))):
    y=ry+38.1+i*10.16
    j=sym("Jumper:SolderJumper_2_Open",f"JP{i+1}","Right",rx+15.24,y,0,"Jumper:SolderJumper-2_P1.3mm_Open_TrianglePad1.0x1.5mm",rp=(-2,-3),vp=(0,3),bom=False,hideval=True)
    stub(j["1"],a,-1); stub(j["2"],b,1)
# --- furos
for i in range(len(HOLES)):
    sym("Mechanical:MountingHole",f"H{i+1}","M2",30.48+i*15.24,180.34,0,"MountingHole:MountingHole_2.2mm_M2",rp=(2.6,-1),vp=(2.6,1),bom=False)
note("Right half = same board flipped. Cable pin n lands on net L(10-n):\\nS0 L2>L8, S1 L3>L7, S2 L4>L6 | R0 L2>L8, R1 L3>L7, R2 L4>L6 | 3V3 on pin 5 (after F1), GND on pin 1.",38.1,187.96)
import datetime
hdr=f'''(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{ROOTU}") (paper "A3")
(title_block (title "{TITLE} - 44-key split keyboard + encoder") (date "{datetime.date.today()}") (rev "{REV}") (comment 1 "One reversible board for both halves"))
(lib_symbols
'''
(HW/f"{NAME}.kicad_sch").write_text(hdr+"\n".join(LIBS.values())+"\n)\n"+"\n".join(O)+'\n(sheet_instances (path "/" (page "1")))\n(embedded_fonts no)\n)\n',encoding="utf8")
(HW/"fp-lib-table").write_text(f'(fp_lib_table\n  (version 7)\n  (lib (name "{LIB}")(type "KiCad")(uri "${{KIPRJMOD}}/lib/{LIB}.pretty")(options "")(descr "Lunet"))\n)\n')
(HW/"sym-lib-table").write_text(f'(sym_lib_table\n  (version 7)\n  (lib (name "{LIB}")(type "KiCad")(uri "${{KIPRJMOD}}/lib/{LIB}.kicad_sym")(options "")(descr "Lunet"))\n)\n')
pro={"board":{"design_settings":{"rules":{"min_clearance":0.2,"min_track_width":0.2,"min_copper_edge_clearance":0.4,"min_hole_clearance":0.2,"min_hole_to_hole":0.25,"min_through_hole_diameter":0.3,"min_via_diameter":0.5,"min_resolved_spokes":1}}},
"erc":{},"meta":{"filename":f"{NAME}.kicad_pro","version":3},
"net_settings":{"classes":[{"name":"Default","clearance":0.2,"track_width":0.25,"via_diameter":0.7,"via_drill":0.35,"microvia_diameter":0.3,"microvia_drill":0.1,"diff_pair_gap":0.25,"diff_pair_width":0.2,"wire_width":6,"bus_width":12,"line_style":0,"pcb_color":"rgba(0, 0, 0, 0.000)","schematic_color":"rgba(0, 0, 0, 0.000)","priority":2147483647}],"meta":{"version":4}},
"sheets":[[ROOTU,"Root"]],"text_variables":{}}
pf=HW/f"{NAME}.kicad_pro"
if not pf.exists(): pf.write_text(json.dumps(pro,indent=2))
