"""Contorno da placa (shapely). Saida: build/outline.json"""
import json
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from shapely import affinity
from design import *
def shape(top=9.9,side=9.9,bot=11.6,ext=0):
    P=[]
    for ref,r,c,x,y,a in KEYS:
        b=box(-side-ext,-top-ext,side+ext,(bot if r==2 or c==5 else 9.9)+ext)
        P.append(affinity.translate(affinity.rotate(b,-a,origin=(0,0)),x,y))
    P.append(box(80,MCU[1]-12.3-ext,104.9+ext,60))
    u=unary_union(P)
    f=6                       # fecha reentrancias e arredonda cantos
    u=u.buffer(f,quad_segs=16).buffer(-f-2,quad_segs=16).buffer(2,quad_segs=16)
    return Polygon(u.exterior).simplify(.02)
if __name__=="__main__":
    (ROOT/"build").mkdir(exist_ok=True)
    s=shape(); b=s.bounds
    json.dump([[round(x,3),round(y,3)] for x,y in s.exterior.coords[:-1]],open(ROOT/"build/outline.json","w"))
    i=s.buffer(-.4,quad_segs=8).simplify(.02)
    json.dump([[round(x,3),round(y,3)] for x,y in i.exterior.coords[:-1]],open(ROOT/"build/outline_route.json","w"))
    print("placa %.1f x %.1f mm, %d vertices"%(b[2]-b[0],b[3]-b[1],len(s.exterior.coords)))
