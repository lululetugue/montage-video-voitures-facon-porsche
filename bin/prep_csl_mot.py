# six en ligne écorché, simplifié : 6 vrais pistons S54 (altrous, CC BY) + vilebrequin, bielles, chemises. Axe = y, vilebrequin en z=0, coupe côté -x
import bpy,mathutils,os,math
BASE=os.environ.get('LD_BASE','/root/le-dossier');V=mathutils.Vector;M4=mathutils.Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R_=.0455;L_=.139;P_=.091;Y=[(k-2.5)*P_ for k in range(6)];PH=[0,240,120,120,240,0]
def mat(n,c,r,m,coat=0):
  a=bpy.data.materials.new(n);a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=coat;return a
AL=mat('m_alu',(.42,.42,.44),.32,1);DK=mat('m_fonte',(.055,.055,.06),.42,.8);CV=mat('m_cache',(.018,.018,.02),.38,.2,.6);CB=mat('m_carbone',(.012,.012,.014),.2,.3,1);AC=mat('m_acier',(.62,.62,.64),.16,1);RG=mat('m_rouge',(.6,.012,.01),.3,.2,.8);GL=mat('m_verre',(.8,.85,.9),.05,0);PI=mat('m_piston',(.72,.72,.74),.24,1);FE=mat('m_feu',(1,.3,.06),.5,0)
def fin(o,n,m,bv=0,sm=1):
  o.name=n;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
  if bv:
    q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=3;q.limit_method='ANGLE';bpy.ops.object.modifier_apply(modifier='b')
  o.data.materials.clear();o.data.materials.append(m)
  if sm: bpy.ops.object.shade_smooth_by_angle(angle=.6)
  return o
def box(n,a,b,m,bv=.006):
  bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]);o=bpy.context.active_object;o.scale=[q-p for p,q in zip(a,b)];return fin(o,n,m,bv)
def cyl(n,c,r,d,ax,m,bv=.002,v=64):
  bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=v,location=c,rotation=dict(x=(0,math.pi/2,0),y=(math.pi/2,0,0),z=(0,0,0))[ax]);return fin(bpy.context.active_object,n,m,bv)
def tub(n,pts,r,m):
  c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.resolution_u=16;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
  for p,q in zip(s.bezier_points,pts): p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
  o=bpy.data.objects.new(n,c);sc.collection.objects.link(o);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH');o=bpy.context.active_object;o.data.materials.clear();o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def joi(L,n):
  bpy.ops.object.select_all(action='DESELECT')
  for o in L:o.select_set(True)
  bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();a=bpy.context.active_object;a.name=n;return a
# bas moteur
box('st1',(-.125,-.33,-.175),(.125,.33,-.075),DK,.02);box('st2',(-.145,-.325,-.078),(.145,.325,-.058),AL,.004)
for k in range(9): box('st3',(-.128,-.30+k*.075-.005,-.165),(.128,-.30+k*.075+.005,-.09),DK,.002)
box('st4',(.052,-.31,-.06),(.125,.31,.222),DK,.01)   # demi-bloc côté admission
for s in(-1,1): box('st5',(-.12,s*.318-.012,-.06),(.12,s*.318+.012,.222),AL,.006)
for k in range(6): cyl('st6',(.125,Y[k],.10),.03,.012,'x',AL)
# chemises en verre, joints
for k,y in enumerate(Y):
  bpy.ops.mesh.primitive_cylinder_add(radius=.0448,depth=.165,vertices=72,end_fill_type='NOTHING',location=(0,y,.138));fin(bpy.context.active_object,'ve%d'%k,GL,0)
  bpy.ops.mesh.primitive_torus_add(major_radius=.0455,minor_radius=.0022,major_segments=72,minor_segments=10,location=(0,y,.056));fin(bpy.context.active_object,'st7',AC)
# culasse, couvre-culasse, bobines
box('st8',(-.115,-.325,.222),(.115,.325,.30),AL,.008);box('st9',(-.105,-.318,.30),(.105,.318,.355),CV,.018);box('st10',(-.03,-.30,.352),(.03,.30,.372),CV,.008)
for k,y in enumerate(Y):
  cyl('st11',(0,y,.378),.017,.016,'z',DK);cyl('st12',(0,y,.388),.009,.008,'z',RG)
  for s in(-1,1): cyl('st13',(s*.088,y+.045 if k<5 else y-.02,.352),.007,.012,'z',AC,.001,24)
  cyl('st14',(-.119,y,.258),.027,.012,'x',AC);cyl('st15',(-.127,y,.258),.021,.006,'x',DK)
  tub('st16',[(.11,y,.265),(.17,y,.285),(.225,y,.315)],.025,AL);cyl('st17',(.16,y,.280),.031,.014,'x',DK)
o=box('st18',(.215,-.31,.235),(.36,.31,.40),CB,.04)
tub('st19',[(.29,-.30,.33),(.29,-.40,.33),(.22,-.46,.31)],.05,CB)
# distribution et poulies à l'avant (-y)
box('st20',(-.11,-.352,-.06),(.11,-.325,.34),AL,.01)
for c,r in(((0,0),.072),((.085,.13),.04),((-.085,.12),.036),((-.02,.20),.045)):
  cyl('st21',(c[0],-.372,c[1]),r,.026,'y',DK);cyl('st22',(c[0],-.388,c[1]),r*.55,.008,'y',AC)
box('st23',(-.10,.33,-.12),(.10,.36,.20),AL,.01);cyl('st24',(0,.372,0),.125,.018,'y',AC)
# mobiles
v=[]
for k,y in enumerate(Y):
  a=math.radians(PH[k]);px,pz=R_*math.sin(a),R_*math.cos(a);v.append(cyl('v',(px,y,pz),.0245,.026,'y',AC))
  for s in(-1,1):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,y+s*.020,0));w=bpy.context.active_object;w.scale=(.068,.013,.135);w.rotation_euler=(0,a,0);v.append(fin(w,'v',AC,.012))
    bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=.013,vertices=64,location=(-px*.75,y+s*.020,-pz*.75),rotation=(math.pi/2,0,0));v.append(fin(bpy.context.active_object,'v',AC,.002))
v.append(cyl('v',(0,0,0),.028,.70,'y',AC));joi(v,'vil')
old=set(sc.objects);bpy.ops.import_scene.gltf(filepath=BASE+'/models/e2f54827ddfd435f9f60a5d371017638/model.glb');bpy.context.view_layer.update();pp=[]
for x in [q for q in sc.objects if q not in old]:
  if x.type!='MESH': continue
  x.data=x.data.copy();M=x.matrix_world.copy();x.parent=None;x.data.transform(M4.Translation((0,0,.030))@M4.Scale(.001,4)@M);x.matrix_world=M4();x.data.materials.clear();x.data.materials.append(PI);pp.append(x)
p0=joi(pp,'pis0')
for x in [q for q in sc.objects if q not in old and q.type!='MESH']: bpy.data.objects.remove(x)
b=[box('b',(-.011,-.009,.025),(.011,.009,L_-.014),AC,.004),cyl('b',(0,0,0),.036,.024,'y',AC),cyl('b',(0,0,L_),.018,.024,'y',AC)];b0=joi(b,'bie0')
bpy.ops.mesh.primitive_cylinder_add(radius=.040,depth=.010,vertices=48,location=(0,0,0));f0=fin(bpy.context.active_object,'feu0',FE,0)
for a in(p0,b0,f0):
  for k in range(1,6):
    c=a.copy();c.data=a.data;c.name=a.name[:-1]+str(k);sc.collection.objects.link(c)
os.makedirs(BASE+'/models/cslmot',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/cslmot/model.glb',use_selection=True,export_format='GLB',export_apply=True);print('MOTEUR OK',len(sc.objects))
