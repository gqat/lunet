"""Case imprimivel: bandeja + placa de switches, esquerda e direita (cadquery)."""
import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/"tools"))
import cadquery as cq
from shapely.geometry import box
from make_outline import shape
from design import *
OUT=pathlib.Path(__file__).resolve().parent/"stl"; OUT.mkdir(exist_ok=True)
GAP,WALL,FLOOR,STAND,PCB,ABOVE=.5,2.4,2.0,4.0,1.6,5.0   # ABOVE: topo do PCB ate o topo da placa (padrao MX)
def solid(poly,h,z=0):
    w=cq.Workplane("XY").workplane(offset=z).polyline([(x,-y) for x,y in poly.exterior.coords[:-1]]).close().extrude(h)
    return w
def blk(x0,x1,y0,y1,z0,z1): return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,-y1,z0))
s=shape()
inner=s.buffer(GAP).simplify(.02); outer=s.buffer(GAP+WALL).simplify(.02)
H=FLOOR+STAND+PCB+ABOVE
zp=FLOOR+STAND
tray=solid(outer,H).cut(solid(inner,H,FLOOR))
for x,y in HOLES:
    tray=tray.union(cq.Workplane("XY").workplane(offset=FLOOR).center(x,-y).circle(2.3).extrude(STAND))
    tray=tray.cut(cq.Workplane("XY").workplane(offset=.8).center(x,-y).circle(.85).extrude(H))
tray=tray.cut(blk(MCU[0]-6.5,MCU[0]+6.5,MCU[1]-20,MCU[1]-8,zp,H+1))          # USB-C
tray=tray.cut(blk(100,115,RJ[1]-14.8,RJ[1]+4.8,zp-.2,H+1))                    # RJ45
keys=s.intersection(box(-50,-50,MCU[0]-9.6,54)).union(s.intersection(box(-50,54,200,200))).buffer(-.2).buffer(-1).buffer(1).simplify(.02)
assert keys.geom_type=="Polygon"
plate=solid(keys,1.5)
for _,_,_,x,y,a in KEYS: plate=plate.cut(cq.Workplane("XY").transformed(offset=(x,-y,0),rotate=(0,0,a)).rect(14,14).extrude(1.5))
for x,y in HOLES[:5]: plate=plate.cut(cq.Workplane("XY").center(x,-y).circle(2.2).extrude(1.5))   # acesso ao parafuso M2
tot=0
for n,o in (("bandeja",tray),("placa",plate)):
    v=o.val(); assert o.solids().size()==1 and v.isValid(),n
    bb=v.BoundingBox(); tot+=v.Volume(); print(f"{n}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {v.Volume()/1000:.1f} cm3")
    cq.exporters.export(o,str(OUT/f"lunet_{n}_esquerda.stl"),tolerance=.05,angularTolerance=.2)
    cq.exporters.export(o.mirror("YZ"),str(OUT/f"lunet_{n}_direita.stl"),tolerance=.05,angularTolerance=.2)
print(f"PLA macico para as duas metades: {tot*2/1000*1.24:.0f} g")
