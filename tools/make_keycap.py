"""1u keycap with a uniform profile (XDA type) for the renders: build/keycap.stl"""
import cadquery as cq
from design import *
H,RS=9.3,48.0        # height and radius of the spherical dish
def sec(w,h,r): return cq.Sketch().rect(w,w).vertices().fillet(r)
def cap():
    b=cq.Workplane("XY").placeSketch(sec(18.1,0,1.3),sec(17.3,0,1.9).moved(cq.Location(cq.Vector(0,0,4.2))),sec(14.6,0,2.6).moved(cq.Location(cq.Vector(0,0,H)))).loft()
    b=b.cut(cq.Workplane("XY").sphere(RS).translate((0,0,H-.95+RS)))
    b=b.edges(cq.selectors.BoxSelector((-9,-9,H-1.1),(9,9,H+.2))).fillet(.55)
    return b.cut(cq.Workplane("XY").placeSketch(sec(15.2,0,1),sec(12,0,1).moved(cq.Location(cq.Vector(0,0,H-2.6)))).loft())
if __name__=="__main__":
    c=cap(); assert c.val().isValid(); cq.exporters.export(c,str(ROOT/"build/keycap.stl"),tolerance=.008,angularTolerance=.06); bb=c.val().BoundingBox(); print("keycap",round(bb.xlen,2),round(bb.zlen,2))
