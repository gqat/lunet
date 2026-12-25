"""Parts for the renders: knob, plug and RJ45 connector."""
import cadquery as cq
from design import *
out=lambda o,n,t=.02,a=.12: cq.exporters.export(o,str(ROOT/f"build/{n}.stl"),tolerance=t,angularTolerance=a)
k=cq.Workplane("XY").circle(KNOB_D/2).extrude(11.5).faces(">Z").edges().fillet(.9)
g=cq.Workplane("XY").polarArray(KNOB_D/2+.15,0,360,34).circle(.36).extrude(9.6)
k=k.cut(g).faces(">Z").workplane().circle(KNOB_D/2-1.7).cutBlind(-.35)
k=k.cut(cq.Workplane("XY").box(.9,3.6,.5).translate((0,KNOB_D/2-3.6,11.15)).edges("|Z").fillet(.4))
out(k,"knob")
b=cq.Workplane("YZ").rect(11.4,8.2).extrude(9).edges("|X").fillet(1.1)
n=cq.Workplane("YZ").workplane(offset=9).rect(10,7).workplane(offset=11).circle(2.9).loft()
out(b.union(n),"plug")
# 8P8C connector: mouth at +x, with the latch slot on top
j=cq.Workplane("XY").box(16.2,15.4,13.2).edges("|X").fillet(.5).faces(">X").edges().chamfer(.35)
j=j.cut(cq.Workplane("XY").box(12,11.9,7.2).translate((4,0,-1.6))).cut(cq.Workplane("XY").box(12,6.2,3).translate((4,0,3.2))).cut(cq.Workplane("XY").box(12,3.4,1.6).translate((4,0,5)))
for y in (-4.6,4.6): j=j.cut(cq.Workplane("XY").box(9,.8,.5).translate((-1.5,y,6.6)))
out(j,"rj")
