"""Imagens e GIFs do produto (Blender/Cycles via modulo bpy). Uso: render.py cena saida [frame total] """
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
# tema escuro: grafite, azul da noite e luz de lua
M=dict(case=mat("case",srgb("262A33"),.5),plate=mat("plate",srgb("2B2F39"),.48),cap=mat("cap",srgb("2C303A"),.6),thumb=mat("thumb",srgb("465075"),.58),
 accent=mat("accent",srgb("EFE6CF"),.5),pcb=mat("pcb",srgb("0D0F14"),.55),stem=mat("stem",srgb("14161B"),.5),metal=mat("metal",srgb("AEB3BF"),.28,1),
 dark=mat("dark",srgb("121317"),.45),cable=mat("cable",srgb("465075"),.65),chip=mat("chip",srgb("20304F"),.4),floor=mat("floor",srgb("07080A"),.6),ink=mat("ink",srgb("EFE6CF"),.6))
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
    """keycap modelada em CAD (tools/make_keycap.py)"""
    bpy.ops.wm.stl_import(filepath=str(ROOT/"build/keycap.stl")); o=bpy.context.selected_objects[0]; o.data.materials.clear(); smooth(o,40)
    me=o.data; bpy.data.objects.remove(o); return me
def swmesh(n,m):
    bpy.ops.wm.stl_import(filepath=str(ROOT/f"build/sw_{n}.stl")); o=bpy.context.selected_objects[0]; o.data.materials.clear(); o.data.materials.append(m); smooth(o,32)
    me=o.data; bpy.data.objects.remove(o); return me
M["smoke"]=mat("smoke",srgb("59627A"),.22); M["smoke"].node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value=.72; M["smoke"].node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value=1.45
SW={n:swmesh(n,M[k]) for n,k in (("base","dark"),("topo","smoke"),("haste","accent"),("metal","metal"))}
def pbt(m):
    """textura fina de PBT"""
    t=m.node_tree; n=t.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=9; n.inputs["Detail"].default_value=3
    c=t.nodes.new("ShaderNodeTexCoord"); b=t.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value=.10; b.inputs["Distance"].default_value=.05
    t.links.new(c.outputs["Object"],n.inputs["Vector"]); t.links.new(n.outputs["Fac"],b.inputs["Height"]); t.links.new(b.outputs["Normal"],t.nodes["Principled BSDF"].inputs["Normal"])
for k in ("cap","thumb","accent"): pbt(M[k])
FONT=bpy.data.fonts.load("C:/Windows/Fonts/seguisb.ttf") if pathlib.Path("C:/Windows/Fonts/seguisb.ttf").exists() else None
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
def moon2d(r):
    P=[]; d=.42*r; ri=.86*r; cx=(d*d+r*r-ri*ri)/(2*d); t=math.acos(cx/r); ti=math.atan2(r*math.sin(t),cx-d)
    for i in range(65): q=t+(2*math.pi-2*t)*i/64; P.append((r*math.cos(q),r*math.sin(q)))
    for i in range(65): q=(2*math.pi-ti)-(2*math.pi-2*ti)*i/64; P.append((d+ri*math.cos(q),ri*math.sin(q)))
    return P
M["floor"].node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=.18
M["glass"]=mat("glass",(.001,.001,.0015),.12,0,.5); M["glow"]=mat("glow",(1,1,1),.5); _g=M["glow"].node_tree.nodes["Principled BSDF"]; _g.inputs["Emission Color"].default_value=(.75,.86,1,1); _g.inputs["Emission Strength"].default_value=2.2
M["black"]=mat("black",(.002,.002,.003),1); M["black"].node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=0
M["gold"]=mat("gold",srgb("D9A441"),.3,1)
UPC,UPL,USW,UCAP=36,60,76,97   # quanto cada camada sobe na vista explodida
def skin(o,left):
    """aplica o render da placa (build/skin-*.png, sem fundo) na face de cima"""
    f=ROOT/f"build/skin-{'F' if left else 'B'}.png"
    if not f.exists(): return
    m=mat("skin",(0,0,0),.5); t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(str(f)); m.node_tree.links.new(t.outputs["Color"],m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    me=o.data; me.materials.append(m); uv=me.uv_layers.new(name="uv"); xs=[v.co.x for v in me.vertices]; ys=[v.co.y for v in me.vertices]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    for p in me.polygons:
        if p.normal.z>.9:
            p.material_index=1
            for li in p.loop_indices:
                c=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((c.x-x0)/(x1-x0),(c.y-y0)/(y1-y0))
def oledmesh(f):
    """pixels acesos de uma tela desenhada pelo proprio firmware (firmware/test/test_display.c); area ativa de 11.2 x 5.6 mm"""
    v=[int(c) for c in f.read_text().split()[1:]]; w,h=v[:2]; d=11.2/w; b=bmesh.new()
    for i,on in enumerate(v[2:]):
        if on:
            x,y=(i%w-w/2)*d,(h/2-i//w)*d; b.faces.new([b.verts.new((x+a*d,y+c*d,0)) for a,c in ((.04,-.96),(.96,-.96),(.96,-.04),(.04,-.04))])
    me=bpy.data.meshes.new("tela"); b.to_mesh(me); return me
def parts(root,up):
    """diodos e resistores da placa, exportados do KiCad por make_parts_glb.sh"""
    n=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(ROOT/"build/parts_left.glb"))
    e=bpy.data.objects.new("parts",None); C.objects.link(e); e.parent=root; e.scale=(1000,)*3; e.location=(-OX,OY,ZP+up)
    for o in set(bpy.data.objects)-n-{e}:
        if o.parent is None: o.parent=e
def mcu(root,ex):
    """RP2040-Zero com as barras de pinos; no explodido desce, sai para o lado e vira para mostrar os componentes"""
    e=bpy.data.objects.new("mcu",None); C.objects.link(e); e.parent=root
    q=min(1,max(0,(ex-.45)/.55)); q=q*q*(3-2*q)
    e.location=(MCU[0]+40*q,-MCU[1]-52*q,ZP-3+ex*22); e.rotation_euler=(math.radians(-32)*q,math.pi*q,0)
    def b(x,y,z,w,h,d,m,r=.1): o=rbox("m",w,h,d,r,M[m],e,2); o.location=(x,y,z); return o
    b(0,0,0,18,23.5,1,"chip",.3); b(0,9.4,-2.1,8.9,7.3,3.2,"metal",1.2)            # placa e USB-C
    b(0,-.6,-.95,7,7,.9,"dark"); b(-5,4.3,-.8,2,2,.6,"dark"); b(4.6,4.4,-.85,2.5,2,.7,"metal"); b(0,-6.3,-.95,2,2,.9,"accent")
    for x in (-3.6,3.6): b(x,-9.3,-1.1,3,3.4,1.2,"metal"); b(x,-9.3,-1.9,1.4,1.4,.6,"dark")   # BOOT e RESET
    for x in (-7.62,7.62):
        b(x,0,1.75,2.5,22.8,2.5,"dark")
        for i in range(9): y=(i-4)*2.54; b(x,y,-.55,1.7,1.7,.12,"gold",.03); b(x,y,1.6,.64,.64,6.4,"gold",.08)
    b(-3.81,-10.16,1.75,5,2.5,2.5,"dark")
    for x in (-5.08,-2.54): b(x,-10.16,1.6,.64,.64,6.4,"gold",.08)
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
    for i,(ref,rr,c,x,y,a) in enumerate(KEYS+(EXTRA if left else [])):
        down=3.4*(press.get(ref,0) if press else 0)
        k=bpy.data.objects.new("cap",CAP); C.objects.link(k); k.parent=root
        k.data=CAP if CAP.materials else CAP
        ang=math.radians(a if left else -a) if c!=7 else 0
        k.location=(X(x),-y,ZP+1.6+8.4-down+ex*UCAP); k.rotation_euler.z=ang
        if not k.data.materials: k.data.materials.append(M["cap"])
        k.material_slots[0].link='OBJECT'; k.material_slots[0].material=M["accent"] if i==19 else M["thumb"] if c in (6,7) else M["cap"]
        for nm,me in SW.items():
            w=bpy.data.objects.new("sw_"+nm,me); C.objects.link(w); w.parent=root; w.rotation_euler.z=ang
            w.location=(X(x),-y,ZP+1.6+ex*USW-(down if nm=="haste" else 0))
    j=part("rj",M["dark"],root); j.rotation_euler.z=0 if left else math.pi; j.location=(X(RJ[0]+5.3),-(RJ[1]-4.445 if left else RJ[1]-5.715),ZP+1.6+6.6+up)
    if not left:
        e=rbox("enc",11.7,12.6,6.5,.4,M["metal"],root,3); e.location=(X(ENC[0]),-ENC[1],ZP+1.6+3.2+up)
        sh=cyl("shaft",3,12,M["metal"],root,.3); sh.location=(X(ENC[0]),-ENC[1],ZP+1.6+11+up)
        kn=part("knob",M["accent"],root); kn.location=(X(ENC[0]),-ENC[1],ZP+1.6+8.6+ex*UCAP); kn.rotation_euler.z=-turn
        # display OLED: modulo, vidro e o que o firmware mostra
        ox,oy,oz=X(OLED[0]),-(OLED[1]-1.5+OLED_BOX[1]/2),ZP+1.6+OLED_UP+up
        so=rbox("soq",10.2,2.5,OLED_UP,.1,M["dark"],root,1); so.location=(ox,-OLED[1],oz-OLED_UP/2)
        o=rbox("oled",*OLED_BOX,1.2,.15,M["pcb"],root,2); o.location=(ox,oy,oz+.6)
        o=rbox("vidro",14.4,11.5,1.4,.2,M["glass"],root,3); o.location=(ox,oy-.6,oz+1.9)
        o=obj("tela",oledmesh(ROOT/f"build/oled/cat-{int(FR*32)%32 if SCENE=='use' else 2:02d}.pbm"),M["glow"],root); o.location=(ox,oy-.4,oz+2.63)
        mk=rbox("mark",1.1,4.2,.3,.12,M["black"],kn,2); mk.location=(0,4.4,11.2)
    else: mcu(root,ex); parts(root,up)
    # marca na placa superior
    P=moon2d(1.55); bb=bmesh.new(); th=math.radians(28)
    bx,by=BADGE; ox=X(bx)-(0 if left else 20)
    fc=bb.faces.new([bb.verts.new((ox+px*math.cos(th)+py*math.sin(th)*1,-by+px*math.sin(th)*1-py*math.cos(th),0)) for px,py in P]); fc.normal_update()
    if fc.normal.z<0: fc.normal_flip()
    me=bpy.data.meshes.new("moon"); bb.to_mesh(me); mo=obj("moon",me,M["ink"],root); mo.location.z=PLATE+1.5+.03+ex*UPL
    for t,dx,dy,sz in ((f"LUNET R{REV}",2.6,.25,1.7),("MADE BY GABRIEL PEREIRA",2.6,-1.3,1.15)):
        tc=bpy.data.curves.new("t",'FONT'); tc.body=t; tc.size=sz; tc.materials.append(M["ink"]); tc.space_character=1.12
        if FONT: tc.font=FONT
        to=bpy.data.objects.new("t",tc); C.objects.link(to); to.parent=root; to.location=(X(bx)+dx if left else X(bx)+dx-20,-by+dy,PLATE+1.5+.04+ex*UPL)
    return root
def stage(cam,tgt,lens=60,fs=0):
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*srgb("2A2F3C"),1); w.node_tree.nodes["Background"].inputs[1].default_value=.6
    me=bpy.data.meshes.new("floor"); me.from_pydata([(-4000,-4000,0),(4000,-4000,0),(4000,4000,0),(-4000,4000,0)],[],[(0,1,2,3)]); obj("floor",me,M["floor"])
    def area(loc,sz,e):
        l=bpy.data.lights.new("a",'AREA'); l.size=sz; l.energy=e; o=bpy.data.objects.new("a",l); C.objects.link(o); o.location=loc
        o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-340,330,330),240,5.2e6); area((380,300,240),260,4.2e6); area((0,-300,520),420,1.9e6)
    c=bpy.data.cameras.new("c"); c.lens=lens; c.clip_end=9000; o=bpy.data.objects.new("c",c); C.objects.link(o); o.location=cam
    o.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); S.camera=o
    if fs: c.dof.use_dof=True; c.dof.focus_distance=(Vector(tgt)-Vector(cam)).length; c.dof.aperture_fstop=fs
def pair(gap=74,ang=-8,**k):
    L=half(True,**{**k,"turn":0}); R=half(False,**k)
    a=math.radians(ang); cx,cy=50.5,38
    for o,s in ((L,1),(R,-1)):
        # centro da metade em (∓(gap+62), 0), girada para fora
        m=Matrix.Translation((-s*(gap/2+73.5),0,0))@Matrix.Rotation(s*a,4,'Z')@Matrix.Translation((-s*cx,cy,0)); o.matrix_world=m
    return L,R
def cable(L,R):
    bpy.context.view_layer.update(); z=ZP+1.6+5
    a=L.matrix_world@Vector((RJ[0]+13,-(RJ[1]-4.4),z)); b=R.matrix_world@Vector((-(RJ[0]+13),-(RJ[1]-5.7),z))
    da=(L.matrix_world.to_3x3()@Vector((1,0,0))); db=(R.matrix_world.to_3x3()@Vector((-1,0,0)))
    for p,d in ((a,da),(b,db)):
        pl=part("plug",M["cable"]); pl.location=p+d*(-3); pl.rotation_euler.z=math.atan2(d.y,d.x)
    a=a+da*15; b=b+db*15
    mid=(a+b)/2; mid.z=2.6; mid.y+=26
    tube("cable",[(a,a-da*10,a+da*16),(mid,mid+Vector((-16,0,0)),mid+Vector((16,0,0))),(b,b+db*16,b-db*10)],2.5,M["cable"])
if SCENE=="hero":
    L,R=pair(); cable(L,R); stage((0,-420,440),(0,-3,6),51)
elif SCENE=="top":
    L,R=pair(); cable(L,R); stage((0,-2,760),(0,-1.9,0),62)
elif SCENE=="knob":
    L,R=pair(); cable(L,R); q=R.matrix_world@Vector((-ENC[0],-ENC[1],22)); stage((q.x-120,q.y-190,135),(q.x+26,q.y-6,14),70,5.6)
elif SCENE=="caps":
    L,R=pair(); cable(L,R); q=L.matrix_world@Vector((57,-44,20)); stage((q.x-20,q.y-190,165),(q.x+8,q.y+2,14),62)
elif SCENE=="switch":
    o=half(True,ex=1); o.matrix_world=Matrix.Rotation(math.radians(16),4,'Z')@Matrix.Translation((-48.5,40,0)); q=o.matrix_world@Vector((57,-50,74)); stage((q.x-40,q.y-190,q.z+75),(q.x,q.y+4,q.z+4),62)
elif SCENE=="explode":
    t=FR; e=.5-.5*math.cos(2*math.pi*t); e=e*e*(3-2*e)
    o=half(True,ex=e); o.matrix_world=Matrix.Rotation(math.radians(18+10*math.sin(2*math.pi*t)),4,'Z')@Matrix.Translation((-48.5,40,0)); stage((8,-500,306),(8,0,56),64)
elif SCENE=="use":
    t=FR; seq=["SW12","SW10","SW5","SW17","SW20"]; pr={}
    for i,k in enumerate(seq):
        d=abs(((t*len(seq)-i-.5)+len(seq)/2)%len(seq)-len(seq)/2); pr[k]=max(0,1-d/.55)**.6 if d<.55 else 0
    L,R=pair(press=pr,turn=2*math.pi*t); cable(L,R); q=R.matrix_world@Vector((-ENC[0],-ENC[1],22)); stage((q.x-70,q.y-215,190),(q.x+34,q.y-14,14),66)
S.render.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=8
p=bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX','CUDA','HIP','ONEAPI'):
    try:
        p.compute_device_type=t; p.get_devices()
        if any(d.type==t for d in p.devices):
            for d in p.devices: d.use=d.type==t
            S.cycles.device='GPU'; break
    except Exception: pass
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.25
S.render.resolution_x,S.render.resolution_y=W,H; S.render.filepath=OUTF; S.render.image_settings.file_format='PNG'
S.unit_settings.scale_length=.001
bpy.ops.render.render(write_still=True); print("dispositivo",S.cycles.device)
