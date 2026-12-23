"""Case imprimivel: base + placa superior, por metade (cadquery)."""
import sys,pathlib,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/"tools"))
import cadquery as cq
from shapely.geometry import box
from make_outline import shape,raw
from design import *
OUT=pathlib.Path(__file__).resolve().parent/"stl"; OUT.mkdir(exist_ok=True)
[f.unlink() for f in OUT.glob("lunet_*.stl")]
GAP,WALL,FLOOR,STAND,PCB,ABOVE=.5,2.6,2.2,7.6,1.6,5.0  # STAND: o RP2040-Zero fica sob a placa
def solid(poly,h,z=0): return cq.Workplane("XY").workplane(offset=z).polyline([(x,-y) for x,y in poly.exterior.coords[:-1]]).close().extrude(h)
def facet(ext,h,z=0,r=1.1):
    """prisma facetado com cantos em arco verdadeiro"""
    p=raw().buffer(ext,join_style="mitre").simplify(.01)
    return solid(p,h,z).edges("|Z").fillet(r)
def blk(x0,x1,y0,y1,z0,z1): return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,-y1,z0))
s=shape(); inner=shape(GAP); outer=shape(GAP+WALL,1.2)   # mesmas facetas da placa; tudo imprime sem suporte
H=FLOOR+STAND+PCB+ABOVE; ZP=FLOOR+STAND
RJY=(RJ[1]-14.6,RJ[1]+4.6)
CLAMP=[HOLES[i] for i in (0,1,5,6)]       # furos com espaco para a aba da bucha ao lado da borda dos switches (15.6 mm)
USB=(14.0,ZP-8.8,ZP-.8)                   # largura e altura da janela: cabe a capa de um cabo USB-C comum
def tray(left):
    t=facet(GAP+WALL,H).faces("<Z").chamfer(.8).cut(solid(inner,H,FLOOR))
    base_h=STAND-POST_NECK-(POST_BASE_R-POST_TOP_R)   # cone de 45 graus: base larga para a rosca M2, topo fino para livrar solda
    post=(cq.Workplane("XZ").moveTo(0,0).lineTo(POST_BASE_R,0).lineTo(POST_BASE_R,base_h)
          .lineTo(POST_TOP_R,STAND-POST_NECK).lineTo(POST_TOP_R,STAND).lineTo(0,STAND).close().revolve(360,(0,0,0),(0,1,0)))
    for x,y in HOLES:
        t=t.union(post.translate((x,-y,FLOOR)))
        t=t.cut(cq.Workplane("XY").workplane(offset=.8).center(x,-y).circle(.85).extrude(H))
    if left:
        t=t.cut(blk(MCU[0]-9.4,MCU[0]+9.4,MCU[1]-12.5,MCU[1]-9,FLOOR,H))                  # ponta do modulo, que passa 0,6 mm da placa
        t=t.cut(blk(MCU[0]-USB[0]/2,MCU[0]+USB[0]/2,MCU[1]-20,MCU[1]-9,*USB[1:]))                 # USB-C sob a placa
        t=t.cut(cq.Workplane("XY").center(MCU[0],-(MCU[1]+4.25)).slot2D(14,5,0).extrude(FLOOR)) # acesso a BOOT/RESET (STEP Waveshare: +-4.5, +4.25)
    t=t.cut(cq.Workplane("XY").center(38,-26).circle(28.2).circle(23).extrude(1.0))   # anel MagSafe 56 x 46 mm, para tenting
    t=t.cut(blk(100,115,*RJY,ZP-.2,H+1))
    # aviso gravado na parede, ao lado do RJ45 (na direita o texto nasce espelhado, porque a peca e espelhada na exportacao)
    xw=t.val().BoundingBox().xmax
    w=cq.Workplane("YZ").text("NOT ETHERNET",4,1,kind="bold").val()
    if not left: w=w.mirror("XZ")
    t=t.cut(cq.Workplane(obj=w).translate((xw-.6,-(RJY[0]-18),H/2)))
    for x,y in ((1-U,12),(2-U,58),(100,3),(99,81)):                                          # rebaixo para pes de 8 mm
        t=t.cut(cq.Workplane("XY").center(x,-y).circle(4.2).extrude(.8))
    return t
def plate(left):
    p=solid(shape(GAP-.25),1.5)
    p=p.cut(blk(RJ[0]-4.6,130,RJY[0]-.6,RJY[1]+.6,0,2))
    ks=KEYS+(EXTRA if left else [])
    for _,_,_,x,y,a in ks: p=p.cut(cq.Workplane("XY").transformed(offset=(x,-y,0),rotate=(0,0,a)).rect(14,14).extrude(1.5))
    if not left: p=p.cut(cq.Workplane("XY").center(ENC[0],-ENC[1]).rect(13.4,14.6).extrude(1.5))
    if not left:      # janela do display, aberta ate a parede do case
        p=p.cut(blk(OLED[0]-OLED_BOX[0]/2-.3,OLED[0]+OLED_BOX[0]/2+.3,OLED[1]-9,OLED[1]-1.5+OLED_BOX[1]+.3,0,2))
        # moldura de tres lados em volta do display elevado; o lado do knob fica aberto
        xi=OLED_BOX[0]/2+.3; y0=OLED[1]-1.75; y1=OLED[1]-1.5+OLED_BOX[1]; top=OLED_UP+2.6-3.5
        for sx in (-1,1): p=p.union(blk(*sorted((OLED[0]+sx*xi,OLED[0]+sx*(xi+1))),y0,y1,0,top))
        # parede de tras nasce na mesa (z=0) dentro do contorno da placa (livra a parede da base e o soquete 1x4) e abre a 45 graus acima da base
        yo=MCU[1]-11.5-(GAP-.25); yi=OLED[1]-1.45; bw=2*(xi+1)
        back=(cq.Workplane("YZ").workplane(offset=OLED[0]-xi-1)
              .polyline([(-yo,0),(-yi,0),(-yi,1.6),(-y0,1.6+(yi-y0)),(-y0,top),(-(y0-1.2),top),(-(y0-1.2),1.6+(yo-(y0-1.2))),(-yo,1.6)])
              .close().extrude(bw))
        p=p.union(back)
    for x,y in HOLES: p=p.cut(cq.Workplane("XY").center(x,-y).circle(1.75 if (x,y) in CLAMP else 2.1).extrude(1.5))
    return p
def clamp():
    """bucha com aba: entra por cima no furo de 3.5 mm dos 4 pontos CLAMP (0.5 mm de apoio radial), apoia no PCB e impede a placa superior de subir"""
    for x,y in CLAMP:
        for k in KEYS+EXTRA:                                   # aba de 4.5 mm longe da borda de cada switch
            dx,dy=rot(x-k[3],y-k[4],-k[5]); assert math.hypot(max(abs(dx)-7.8,0),max(abs(dy)-7.8,0))>2.35,(k[0],x,y)
    return cq.Workplane("XY").circle(2.25).extrude(.6).union(cq.Workplane("XY").circle(1.65).extrude(.6+ABOVE)).cut(cq.Workplane("XY").circle(1.1).extrude(9))
def usb_test():
    """so o canto do USB da base esquerda: imprime em minutos e confere o cabo antes da peca inteira"""
    return tray(True).intersect(blk(MCU[0]-13,MCU[0]+20,MCU[1]-20,MCU[1]+2,0,H))
def wedge(deg=10):
    """cunha: aro sob a base, lado do polegar mais alto; a base encaixa no rebaixo de 1.6 mm"""
    lip=shape(GAP+WALL+.25); out=shape(GAP+WALL+2.2,1.2); ins=shape(-7)
    x0=out.bounds[0]; k=math.radians(deg); top=5
    w=solid(out,60).cut(solid(ins,60)).cut(solid(lip,60,top-1.6))
    # corta por baixo: o plano da mesa sobe na direcao do mindinho
    w=w.translate((-x0,0,0)); L=200
    keep=cq.Workplane("XZ").moveTo(-5,5*math.tan(k)-.1).lineTo(L,-L*math.tan(k)-.1).lineTo(L,80).lineTo(-5,80).close().extrude(300,both=True)
    body=solid(out,top).cut(solid(ins,top)).cut(solid(lip,top,top-1.6)).translate((-x0,0,0))
    skirt=solid(out,60,-60).cut(solid(ins,60,-60)).translate((-x0,0,0)).intersect(keep)
    w=body.union(skirt).rotate((0,0,0),(0,1,0),-deg)          # deitada na face que apoia na mesa
    w=w.translate((x0,0,-w.val().BoundingBox().zmin)); assert sum(f.Area() for f in w.faces("<Z").vals())>4000
    return w
def export(o,n,left=None):
    v=o.val(); assert o.solids().size()==1 and v.isValid(),(n,o.solids().size())
    bb=v.BoundingBox(); print(f"{n} {'' if left is None else 'E' if left else 'D'}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {v.Volume()/1000*1.24:.0f} g PLA")
    cq.exporters.export(o.mirror("YZ") if left is False else o,str(OUT/f"lunet_{n}{'' if left is None else '_left' if left else '_right'}.stl"),tolerance=.05,angularTolerance=.2)
if __name__=="__main__":
    for left in (True,False): export(tray(left),"base",left); export(plate(left),"plate",left)
    for left in (True,False): export(wedge(),"wedge10",left)
    export(clamp(),"clamp"); export(usb_test(),"test_usb")
