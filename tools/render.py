"""Product images and GIFs (Blender/Cycles via the bpy module). Usage: render.py scene output [frame total] """
import bpy, bmesh, math, sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from design import *
from mathutils import Vector, Matrix
SCENE,OUTF=sys.argv[1],sys.argv[2]; FR=float(sys.argv[3]) if len(sys.argv)>3 else 0
W,H,SPP=[int(v) for v in (sys.argv[4].split("x") if len(sys.argv)>4 else (1600,900,128))]
STL=ROOT/"case/stl"; ZP=9.6; PLATE=ZP+1.6+3.5
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
def mat(n,col,rough=.5,metal=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if coat: b.inputs["Coat Weight"].default_value=coat
    return m
def srgb(h): return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
# light keys and dark modifiers on a grey bench; the cable is the only strong color
M=dict(case=mat("case",srgb("24272A"),.55),plate=mat("plate",srgb("24272A"),.55),cap=mat("cap",srgb("DDDEDA"),.62),mod=mat("mod",srgb("33373A"),.62),
 knob=mat("knob",srgb("33373A"),.5),mark=mat("mark",srgb("DDDEDA"),.6),pcb=mat("pcb",srgb("0D0F14"),.55),stem=mat("stem",srgb("C9CCC8"),.45),metal=mat("metal",srgb("AEB3BF"),.28,1),
 dark=mat("dark",srgb("17191B"),.45),cable=mat("cable",srgb("E3B51E"),.5),floor=mat("floor",srgb("C8CCCA"),.75),ink=mat("ink",srgb("DDDEDA"),.6))
def obj(n,me,m,par=None):
    o=bpy.data.objects.new(n,me); me.materials.append(m); C.objects.link(o); o.parent=par; return o
def smooth(o,ang=35):
    for p in o.data.polygons: p.use_smooth=True
    o.data.set_sharp_from_angle(angle=math.radians(ang))
def rbox(n,x,y,z,r,m,par=None,seg=4):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1)
    for v in b.verts: v.co=Vector((v.co.x*x,v.co.y*y,v.co.z*z))
    bmesh.ops.bevel(b,geom=list(b.edges),offset=r,segments=seg,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(n); b.to_mesh(me); o=obj(n,me,m,par); smooth(o); return o
def cyl(n,r,h,m,par=None,bev=.6,seg=96,knurl=0):
    b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h)
    if knurl:
        for i,v in enumerate(b.verts):
            a=math.atan2(v.co.y,v.co.x); k=1-.025*(1+math.cos(a*knurl))/2; v.co.x*=k; v.co.y*=k
    e=[e for e in b.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6]
    bmesh.ops.bevel(b,geom=e,offset=bev,segments=4,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(n); b.to_mesh(me); o=obj(n,me,m,par); smooth(o); return o
def capmesh():
    """keycap modeled in CAD (tools/make_keycap.py)"""
    bpy.ops.wm.stl_import(filepath=str(ROOT/"build/keycap.stl")); o=bpy.context.selected_objects[0]; o.data.materials.clear(); smooth(o,40)
    me=o.data; bpy.data.objects.remove(o); return me
def swmesh(n,m):
    bpy.ops.wm.stl_import(filepath=str(ROOT/f"build/sw_{n}.stl")); o=bpy.context.selected_objects[0]; o.data.materials.clear(); o.data.materials.append(m); smooth(o,32)
    me=o.data; bpy.data.objects.remove(o); return me
M["smoke"]=mat("smoke",srgb("59627A"),.22); M["smoke"].node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value=.72; M["smoke"].node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value=1.45
SW={n:swmesh(n,M[k]) for n,k in (("base","dark"),("topo","smoke"),("haste","stem"),("metal","metal"))}
def pbt(m):
    """fine PBT texture"""
    t=m.node_tree; n=t.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=9; n.inputs["Detail"].default_value=3
    c=t.nodes.new("ShaderNodeTexCoord"); b=t.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value=.10; b.inputs["Distance"].default_value=.05
    t.links.new(c.outputs["Object"],n.inputs["Vector"]); t.links.new(n.outputs["Fac"],b.inputs["Height"]); t.links.new(b.outputs["Normal"],t.nodes["Principled BSDF"].inputs["Normal"])
def finish(m,layers=False):
    """edges softened by 0.25 mm; with layers, the 0.2 mm lines of a 3D print"""
    t=m.node_tree; p=t.nodes["Principled BSDF"]; v=t.nodes.new("ShaderNodeBevel"); v.samples=6; v.inputs["Radius"].default_value=.25
    if layers:
        c=t.nodes.new("ShaderNodeTexCoord"); w=t.nodes.new("ShaderNodeTexWave"); w.bands_direction='Z'; w.inputs["Scale"].default_value=1.57; w.inputs["Distortion"].default_value=.4; w.inputs["Detail Scale"].default_value=.2
        b=t.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value=.35; b.inputs["Distance"].default_value=.03
        t.links.new(c.outputs["Object"],w.inputs["Vector"]); t.links.new(w.outputs["Fac"],b.inputs["Height"]); t.links.new(v.outputs["Normal"],b.inputs["Normal"]); t.links.new(b.outputs["Normal"],p.inputs["Normal"])
    else: t.links.new(v.outputs["Normal"],p.inputs["Normal"])
for k in ("cap","mod"): pbt(M[k])
finish(M["case"],True); finish(M["plate"]); finish(M["knob"])
def mineral(m):
    """bench top: fine grain and a faint large-scale unevenness"""
    t=m.node_tree; p=t.nodes["Principled BSDF"]; c=t.nodes.new("ShaderNodeTexCoord"); mix=t.nodes.new("ShaderNodeMix"); mix.data_type='RGBA'; base=p.inputs["Base Color"].default_value[:]
    a=t.nodes.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value=.9; a.inputs["Detail"].default_value=6; f=t.nodes.new("ShaderNodeTexNoise"); f.inputs["Scale"].default_value=.012; f.inputs["Detail"].default_value=4
    k=t.nodes.new("ShaderNodeMath"); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=.55; r2=t.nodes.new("ShaderNodeMath"); r2.operation='MULTIPLY'; r2.inputs[1].default_value=.45
    for n in (a,f): t.links.new(c.outputs["Object"],n.inputs["Vector"])
    t.links.new(f.outputs["Fac"],r2.inputs[0]); t.links.new(a.outputs["Fac"],k.inputs[0]); t.links.new(r2.outputs[0],k.inputs[2]); t.links.new(k.outputs[0],mix.inputs["Factor"])
    mix.inputs["A"].default_value=(*[v*.86 for v in base[:3]],1); mix.inputs["B"].default_value=(*[min(1,v*1.12) for v in base[:3]],1); t.links.new(mix.outputs["Result"],p.inputs["Base Color"])
    b=t.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value=.12; b.inputs["Distance"].default_value=.05; t.links.new(a.outputs["Fac"],b.inputs["Height"]); t.links.new(b.outputs["Normal"],p.inputs["Normal"])
mineral(M["floor"])
CAP=capmesh()
def tube(n,pts,r,m,par=None):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=32
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for p,(co,l,rr) in zip(s.bezier_points,pts): p.co=co; p.handle_left=l; p.handle_right=rr
    o=bpy.data.objects.new(n,c); c.materials.append(m); C.objects.link(o); o.parent=par; return o
def stl(name,m,par):
    bpy.ops.wm.stl_import(filepath=str(STL/name)); o=bpy.context.selected_objects[0]; o.data.materials.clear(); o.data.materials.append(m); o.parent=par; smooth(o,30); return o
def part(n,m,par=None):
    bpy.ops.wm.stl_import(filepath=str(ROOT/f"build/{n}.stl")); o=bpy.context.selected_objects[0]; o.data.materials.clear(); o.data.materials.append(m); o.parent=par; smooth(o,32); return o
M["floor"].node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=.18
M["clear"]=mat("clear",(.9,.93,.95),.12); M["clear"].node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value=.9
M["black"]=mat("black",(.002,.002,.003),1); M["black"].node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=0
M["gold"]=mat("gold",srgb("D9A441"),.3,1)
UPC,UPL,USW,UCAP=40,74,96,132   # how far each layer rises in the exploded view
def skin(o,left,kind="skin"):
    """applies the board render (build/skin-*.png, no background) to the top side"""
    f=ROOT/f"build/{kind}-{'F' if left else 'B'}.png"
    if not f.exists(): return
    m=mat("skin",(0,0,0),.5); t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(str(f)); p=m.node_tree.nodes["Principled BSDF"]; m.node_tree.links.new(t.outputs["Color"],p.inputs["Base Color"]); m.node_tree.links.new(t.outputs["Alpha"],p.inputs["Alpha"])   # the holes are see-through
    me=o.data; me.materials.append(m); uv=me.uv_layers.new(name="uv"); xs=[v.co.x for v in me.vertices]; ys=[v.co.y for v in me.vertices]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    for p in me.polygons:
        if abs(p.normal.z)>.9:
            p.material_index=1
            for li in p.loop_indices:
                c=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((c.x-x0)/(x1-x0),(c.y-y0)/(y1-y0))
def parts(root,up):
    """board diodes and resistors, exported from KiCad by make_parts_glb.sh"""
    n=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(ROOT/"build/parts_left.glb"))
    e=bpy.data.objects.new("parts",None); C.objects.link(e); e.parent=root; e.scale=(1000,)*3; e.location=(-OX,OY,ZP+up)
    for o in set(bpy.data.objects)-n-{e}:
        if o.parent is None: o.parent=e
def poly(n,pts,z0,z1,m,par,bev=0):
    """prism from a list of (x, y) points"""
    b=bmesh.new(); f=b.faces.new([b.verts.new((x,y,z0)) for x,y in pts]); g=bmesh.ops.extrude_face_region(b,geom=[f])
    bmesh.ops.translate(b,vec=(0,0,z1-z0),verts=[v for v in g["geom"] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    me=bpy.data.meshes.new(n); b.to_mesh(me); o=obj(n,me,m,par)
    if bev: v=o.modifiers.new("b",'BEVEL'); v.width=bev; v.segments=3
    return o
def arc(cx,cy,r,a0,a1,n=14): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def stadium(w,h): r=h/2; return arc(w/2-r,0,r,-90,90,20)+arc(-w/2+r,0,r,90,270,20)
def mcu(root,ex):
    """Waveshare RP2040-Zero on pin headers; in the exploded view it goes down, moves to the side and turns to show the components.
    (u, v, h): seen from the component side, right, towards the USB port and above the board; in the model that is (-u, v, -.5-h)"""
    e=bpy.data.objects.new("mcu",None); C.objects.link(e); e.parent=root
    q=min(1,max(0,(ex-.45)/.55)); q=q*q*(3-2*q)
    e.location=(MCU[0]+40*q,-MCU[1]-52*q,ZP-3+ex*22); e.rotation_euler=(math.radians(-32)*q,math.pi*q,0)
    blue=mat("mcu_mask",srgb("1A4C9C"),.38,0,.3); silk=mat("mcu_silk",srgb("E8E9E4"),.6); white=mat("mcu_white",srgb("EDEBE2"),.45)
    hole=mat("mcu_hole",srgb("08090B"),.8); solder=mat("mcu_solder",srgb("C4C7CC"),.3,1); mark=mat("mcu_mark",srgb("8A8D90"),.6); W,T,R=9,11.75,.5
    def flat(n,pts,h0,h1,m,bev=0): return poly(n,[(-u,v) for u,v in pts],-.5-h0,-.5-h1,m,e,bev)
    def box(u,v,h,w,d,t,m,r=.08): o=rbox("m",w,d,t,min(r,w*.45,d*.45,t*.45),m,e,3); o.location=(-u,v,-.5-h-t/2); return o
    def disc(u,v,h,r,t,m,sy=1,bev=.03): o=cyl("d",r,t,m,e,min(bev,t*.45),48); o.location=(-u,v,-.5-h-t/2); o.scale.y=sy; return o
    def label(t,u,v,size=1.3,turn=0,align='CENTER',h=.04,m=silk,squeeze=1):
        c=bpy.data.curves.new(t,'FONT'); c.body=t; c.size=size; c.align_x=align; c.align_y='CENTER'; c.offset=size*.018
        o=bpy.data.objects.new(t,c); c.materials.append(m); C.objects.link(o); o.parent=e; o.location=(-u,v,-.5-h); o.scale.x=squeeze; o.rotation_euler=(0,math.pi,math.radians(-turn))
    ys=[(i-4)*2.54 for i in range(9)]; xs=[(i-2)*2.54 for i in range(5)]
    # board with plated half holes on three edges
    out=arc(-W+.4,-T+.4,.4,180,270,4)
    for x in xs: out+=arc(x,-T,R,180,0)
    out+=arc(W-.4,-T+.4,.4,270,360,4)
    for y in ys: out+=arc(W,y,R,270,90)
    out+=arc(W-.4,T-.4,.4,0,90,4)+arc(-W+.4,T-.4,.4,90,180,4)
    for y in reversed(ys): out+=arc(-W,y,R,90,-90)
    bd=flat("board",out,0,-1,blue); gold=M["gold"]
    def pad(cx,cy,ang,edge):
        """pad from the hole to the board edge, drawn pointing right and turned by ang"""
        L=edge; p=arc(0,0,.8,90,270)+[(L,-.8)]+arc(L,0,R,270,90)+[(L,.8)]; c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        for h0,h1 in ((0,.05),(-1,-1.05)): flat("pad",[(cx+x*c-y*s_,cy+x*s_+y*c) for x,y in p],h0,h1,gold)
        wall=[(cx+x*c-y*s_,cy+x*s_+y*c) for x,y in arc(L,0,R,270,90)+arc(L,0,R-.09,90,270)]; flat("wall",wall,.02,-1.02,gold)
        disc(cx,cy,.04,.46,.02,hole)
    for y in ys: pad(W-1.38,y,0,1.38); pad(-W+1.38,y,180,1.38)
    for x in xs: pad(x,-T+1.59,270,1.59)
    for y,l,r in zip(reversed(ys),("5V","GND","3V3","29","28","27","26","15","14"),"012345678"): dy=.3 if r=="8" else 0; label(l,-6.72,y+dy,1.05,align='LEFT',squeeze=.78); label(r,6.72,y+dy,1.05,align='RIGHT',squeeze=.78)
    for x,l in zip(xs,("13","12","11","10","9")): label(l,x,-8.55,1.1)
    label("RP2040-Zero",0,1.15,1.55); label("BOOT",-4.3,-1.25,1.15); label("RESET",4.3,-1.25,1.15); label("Waveshare",5.15,4.6,1.05,90)
    # USB-C: hollow shell with its tongue and contacts
    def shell(n,w,h,v0,v1,m,bev=.05):
        o=poly(n,stadium(w,h),0,v1-v0,m,e,bev); o.location=(0,v0,-.5-.05-3.26/2); o.rotation_euler.x=-math.pi/2; return o
    usb=shell("usb",8.94,3.26,5.5,12.7,mat("mcu_steel",srgb("D6D5D0"),.24,1)); cut=shell("cut",8.34,2.66,7.2,13.5,hole,0); cut.hide_render=True; cut.hide_viewport=True
    bo=usb.modifiers.new("hollow",'BOOLEAN'); bo.operation='DIFFERENCE'; bo.object=cut; bo.solver='EXACT'; usb.modifiers.move(len(usb.modifiers)-1,0)
    shell("back",8.34,2.66,7.1,7.3,hole,0); box(0,9.6,1.33,6.7,4.6,.7,M["dark"],.25)
    for i in range(10): box((i-4.5)*.5,10,2.03,.24,3.4,.03,gold)
    for i in range(12): box((i-5.5)*.5,5.05,0,.27,1,.22,solder)
    for x in (-4.6,4.6):
        for y in (7,10.6): box(x,y,0,.7,1.5,.5,solder,.22)
    for i in range(8):                                                   # test pads under the port
        u=(i-3.5)*.92; flat("tp",[(u+x,3+y) for y,x in stadium(1.35,.66)],0,.04,solder); disc(u,3,.04,.17,.02,hole,2.2)
    # flash, status LED, passives
    box(0,-1.15,0,3.3,2.2,.55,M["dark"],.1); label("P25Q16",0,-.85,.62,h=.57,m=mark); label("2023",0,-1.6,.62,h=.57,m=mark); disc(-1.3,-.45,.55,.16,.02,mark)
    for x in (-1.2,-.4,.4,1.2):
        for y in (-2.4,.1): box(x,y,0,.35,.5,.18,solder)
    box(0,-4.4,0,1.9,1.9,.6,white,.15); box(0,-4.4,.6,1.35,1.35,.12,M["clear"],.05); box(.2,-4.6,.72,.35,.35,.03,gold)
    for x,y in ((-1.8,-3.6),(-1.8,-5.2),(1.8,-3.6),(1.8,-5.2),(0,-6.4),(-1.3,-6.4),(1.3,-6.4)):
        box(x,y,0,.95,.5,.4,M["dark"] if y==-6.4 else mat("mcu_cap",srgb("9A7B5A"),.6),.06)
        for k in (-.42,.42): box(x+k,y,0,.22,.54,.43,solder,.05)
    # BOOT and RESET
    for x in (-4.25,4.25):
        for dx in (-1.4,1.4):
            for dy in (-1.75,1.75): box(x+dx,-5.2+dy,0,.55,.55,.18,solder)
        box(x,-5.2,0,2.8,4.3,1.1,white,.25); box(x,-5.2,1.1,2.6,4.1,.3,solder,.1); disc(x,-5.2,1.4,1.05,.6,white,1.3,.25)
    # other face, against the plate: the microcontroller and its crystal
    box(0,-.6,-1.9,7,7,.9,M["dark"],.15); box(0,-7,-1.75,3.2,2.5,.75,M["metal"],.25)
    for i in range(14):
        k=(i-6.5)*.45
        for x,y,w,d in ((k,-4.25,.22,.5),(k,3.05,.22,.5),(-3.65,-.6+k,.5,.22),(3.65,-.6+k,.5,.22)): box(x,y,-1.12,w,d,.12,solder,.03)
    # pin headers on the sides plus the two single pins
    def pin(u,v): box(u,v,-5.3,.64,.64,5.8,gold,.1); disc(u,v,.05,.56,.22,solder,1,.2)
    def b(u,v,w,d): box(u,v,-3.5,w,d,2.5,M["dark"],.12)
    for x in (-7.62,7.62):
        for y in ys: b(x,y,2.5,2.42); pin(x,y)
    for x in (-5.08,5.08): b(x,-10.16,2.5,2.5); pin(x,-10.16)
def half(left,ex=0,press=None,turn=0):
    """ex: 0 montado, 1 explodido"""
    side="left" if left else "right"; sg=1 if left else -1
    root=bpy.data.objects.new("half",None); C.objects.link(root); X=lambda x:sg*x
    stl(f"lunet_base_{side}.stl",M["case"],root)
    pl=stl(f"lunet_plate_{side}.stl",M["plate"],root); pl.location.z=PLATE+ex*UPL
    import json
    pts=json.load(open(ROOT/"build/outline.json")); b=bmesh.new()
    f=b.faces.new([b.verts.new((X(x),-y,0)) for x,y in pts]); r=bmesh.ops.extrude_face_region(b,geom=[f])
    bmesh.ops.translate(b,vec=(0,0,1.6),verts=[v for v in r["geom"] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    me=bpy.data.meshes.new("pcb"); b.to_mesh(me); pc=obj("pcb",me,M["pcb"],root); skin(pc,left); up=ex*UPC; pc.location.z=ZP+up
    for i,(ref,rr,c,x,y,a) in enumerate(KEYS+(EXTRA if left else [("SW24",0,7,*PRT,0)])):
        down=3.4*(press.get(ref,0) if press else 0)
        k=bpy.data.objects.new("cap",CAP); C.objects.link(k); k.parent=root
        k.data=CAP if CAP.materials else CAP
        ang=math.radians(a if left else -a) if c!=7 else 0
        k.location=(X(x),-y,ZP+1.6+8.4-down+ex*UCAP); k.rotation_euler.z=ang+math.radians(((i*37+(0 if left else 11))%9-4)*.09)   # real keycaps never sit perfectly square
        if not k.data.materials: k.data.materials.append(M["cap"])
        k.material_slots[0].link='OBJECT'; k.material_slots[0].material=M["mod"] if c in (0,6,7) else M["cap"]
        for nm,me in SW.items():
            w=bpy.data.objects.new("sw_"+nm,me); C.objects.link(w); w.parent=root; w.rotation_euler.z=ang
            w.location=(X(x),-y,ZP+1.6+ex*USW-(down if nm=="haste" else 0))
    j=part("rj",M["dark"],root); j.rotation_euler.z=0 if left else math.pi; j.location=(X(RJ[0]+5.3),-(RJ[1]-4.445 if left else RJ[1]-5.715),ZP+1.6+6.6+up)
    if not left:
        e=rbox("enc",11.7,12.6,6.5,.4,M["metal"],root,3); e.location=(X(ENC[0]),-ENC[1],ZP+1.6+3.2+up)
        sh=cyl("shaft",3,12,M["metal"],root,.3); sh.location=(X(ENC[0]),-ENC[1],ZP+1.6+11+up)
        kn=part("knob",M["knob"],root); kn.location=(X(ENC[0]),-ENC[1],ZP+1.6+8.6+ex*UCAP); kn.rotation_euler.z=-turn
        mk=rbox("mark",1,3.4,.3,.12,M["mark"],kn,2); mk.location=(0,KNOB_D/2-3.6,11.2)
    else: mcu(root,ex); parts(root,up)
    return root
def stage(tgt,dist,elev,yaw=0,lens=85,ortho=0,fs=0):
    """daylight softbox from the upper left with a weak fill; camera given by distance, elevation and yaw"""
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.80,.87,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.42
    me=bpy.data.meshes.new("floor"); me.from_pydata([(-4000,-4000,0),(4000,-4000,0),(4000,4000,0),(-4000,4000,0)],[],[(0,1,2,3)]); obj("floor",me,M["floor"])
    l=bpy.data.lights.new("a",'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=620,420; l.energy=3.3e7; l.color=(1,.965,.91); o=bpy.data.objects.new("a",l); C.objects.link(o)
    o.location=Vector(tgt)+Vector((-900,620,820)); o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler()
    e,y=math.radians(elev),math.radians(yaw); cam=Vector(tgt)+dist*Vector((math.cos(e)*math.sin(y),-math.cos(e)*math.cos(y),math.sin(e)))
    c=bpy.data.cameras.new("c"); c.lens=lens; c.clip_end=9000; o=bpy.data.objects.new("c",c); C.objects.link(o); o.location=cam
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    o.rotation_euler=(Vector(tgt)-cam).to_track_quat('-Z','Y').to_euler() if elev<89.9 else (0,0,0); S.camera=o
    if fs: c.dof.use_dof=True; c.dof.focus_distance=dist; c.dof.aperture_fstop=fs
def pair(gap=92,ang=-8,**k):
    L=half(True,**{**k,"turn":0}); R=half(False,**k)
    a=math.radians(ang); cx,cy=50.5,38
    for o,s in ((L,1),(R,-1)):
        # center of the half at (∓(gap+62), 0), turned outward
        m=Matrix.Translation((-s*(gap/2+73.5),0,0))@Matrix.Rotation(s*a,4,'Z')@Matrix.Translation((-s*cx,cy,0)); o.matrix_world=m
    return L,R
def cable(L,R):
    bpy.context.view_layer.update(); z=ZP+1.6+5
    a=L.matrix_world@Vector((RJ[0]+13,-(RJ[1]-4.4),z)); b=R.matrix_world@Vector((-(RJ[0]+13),-(RJ[1]-5.7),z))
    da=(L.matrix_world.to_3x3()@Vector((1,0,0))); db=(R.matrix_world.to_3x3()@Vector((-1,0,0)))
    for p,d in ((a,da),(b,db)):
        for n,m in (("plug","cable"),("plugc","clear")): pl=part(n,M[m]); pl.location=p+d*(-2.2); pl.rotation_euler.z=math.atan2(d.y,d.x)
    a=a+da*19; b=b+db*19; w=b-a      # slack: falls to the bench and wanders before it reaches the other half
    p=[(a,a-da*8,a+da*22)]
    for f,dy,t in ((.36,-17,(17,-2,0)),(.68,15,(17,3,0))): q=a+w*f; q.z=2.7; q.y+=dy; t=Vector(t); p.append((q,q-t,q+t))
    tube("cable",p+[(b,b+db*22,b-db*8)],2.7,M["cable"])
HALF=lambda o,p: o.matrix_world@Vector(p)
if SCENE=="hero":
    L,R=pair(); cable(L,R); stage((0,14,8),1035,55,9)
elif SCENE=="top":
    L,R=pair(gap=66,ang=0); cable(L,R); stage((0,0,0),1500,90,ortho=420)      # straight: tools/make_images.py draws the dimensions over it
elif SCENE=="corner":
    L,R=pair(); cable(L,R); q=HALF(R,(-ENC[0],-ENC[1],14)); stage((q.x+16,q.y-4,14),400,68,24,fs=9)
elif SCENE=="pcb":
    import json
    for left,sg in ((True,1),(False,-1)):
        pts=json.load(open(ROOT/"build/outline.json")); b=bmesh.new(); f=b.faces.new([b.verts.new((sg*(x-50.5),38-y,0)) for x,y in pts]); g=bmesh.ops.extrude_face_region(b,geom=[f])
        bmesh.ops.translate(b,vec=(0,0,1.6),verts=[v for v in g["geom"] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
        me=bpy.data.meshes.new("pcb"); b.to_mesh(me); o=obj("pcb",me,M["pcb"]); skin(o,left,"flat"); o.location=(-sg*78,0,.4); o.rotation_euler.z=math.radians(-sg*4)
    stage((0,0,0),1500,90,ortho=335)
elif SCENE=="explode":
    o=half(True,ex=1); o.matrix_world=Matrix.Rotation(math.radians(20),4,'Z')@Matrix.Translation((-48.5,40,0)); stage((26,0,64),660,27,0)
S.render.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=8
p=bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX','CUDA','HIP','ONEAPI'):
    try:
        p.compute_device_type=t; p.get_devices()
        if any(d.type==t for d in p.devices):
            for d in p.devices: d.use=d.type==t
            S.cycles.device='GPU'; break
    except Exception: pass
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=0
S.render.resolution_x,S.render.resolution_y=W,H; S.render.filepath=OUTF; S.render.image_settings.file_format='PNG'
S.unit_settings.scale_length=.001
bpy.ops.render.render(write_still=True); print("device",S.cycles.device)
