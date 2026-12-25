"""Board outline: same language as the Corne. Output: build/outline.json"""
import json, math
from shapely.geometry import box, Polygon
from shapely import affinity
from design import *
R=1.0            # minimum corner radius (factory router bit); visually it is a sharp corner
S,B=9.9,11.6     # half key cell; B includes the diode of the last row
def cell(ref,r,c,x,y,a):
    b=box(-S,-S,S,B if r==2 or c==6 else S)
    return affinity.translate(affinity.rotate(b,-a,origin=(0,0)),x,y)
def corner(k,dx,dy):
    _,_,_,x,y,a=KEYS[k]; ox,oy=rot(dx,dy,a); return x+ox,y+oy
def meet(p,a,q,b):
    """intersection of the lines p->a and q->b"""
    ux,uy,vx,vy=a[0]-p[0],a[1]-p[1],b[0]-q[0],b[1]-q[1]
    t=((q[0]-p[0])*vy-(q[1]-p[1])*vx)/(ux*vy-uy*vx); return p[0]+t*ux,p[1]+t*uy
def raw():
    """Corne style: 90-degree steps, straight inner side and a diagonal on the edge of the last
    thumb key. Below, the edge follows each column and each key of the fan: no empty area."""
    T=lambda c:STAGGER[c]-S
    X=cx
    F=lambda c:STAGGER[c]+2*U+B
    right=ZX+S; usb=MCU[1]-11.5
    t2i=corner(20,S,-S); L=T0[0]-S
    assert abs(t2i[0]-right)<.05                         # the diagonal starts at the side, with no step
    e=[(corner(k,-S,B),corner(k,S,B)) for k in (18,19,20)]
    p=Polygon([(X(0)-S,T(0)),(U-S,T(1)),(U-S,T(2)),(2*U-S,T(2)),(2*U-S,T(3)),(2*U+S,T(3)),(2*U+S,T(4)),(3*U+S,T(4)),(3*U+S,usb),
        (right,usb),(right,t2i[1]),e[2][1],meet(*e[1],*e[2]),meet(*e[0],*e[1]),e[0][0],
        (L,F(3)),(2*U-S,F(3)),(2*U-S,F(2)),(U-S,F(2)),(U-S,F(1)),(X(0)-S,F(0))])
    # at the borders between columns the edge always follows the most protruding key
    q=p.union(box(2*U-S,T(3),2*U+S,20)).union(box(X(0)-S,20,S,F(1))).union(box(9,20,2*U-S+.7,F(2))).union(box(U-S,T(2),30,20))
    return Polygon(q.simplify(.8).exterior)
def shape(ext=0,r=R):
    p=raw().buffer(ext,join_style="mitre") if ext else raw()
    return Polygon(p.buffer(-r,join_style="mitre").buffer(2*r,quad_segs=12).buffer(-r,quad_segs=12).exterior).simplify(.01)
if __name__=="__main__":
    (ROOT/"build").mkdir(exist_ok=True)
    s=shape(); b=s.bounds
    for k in KEYS+EXTRA:                                 # body and cap (18 mm, R2 corner) inside the outline
        c=affinity.translate(affinity.rotate(box(-7,-7,7,7).buffer(2),-k[5],origin=(0,0)),k[3],k[4])
        assert s.contains(c),k[0]
    json.dump([[round(x,3),round(y,3)] for x,y in s.exterior.coords[:-1]],open(ROOT/"build/outline.json","w"))
    i=s.buffer(-.4,quad_segs=8).simplify(.02)
    json.dump([[round(x,3),round(y,3)] for x,y in i.exterior.coords[:-1]],open(ROOT/"build/outline_route.json","w"))
    print("board %.1f x %.1f mm, %d vertices"%(b[2]-b[0],b[3]-b[1],len(s.exterior.coords)))
