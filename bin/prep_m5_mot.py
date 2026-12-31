# V10 à 90° écorché, simplifié (alésage 92, course 75,2) : pistons S54 (altrous, CC BY) mis à la cote. Axe = y, banc ouvert côté -x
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

R_=.0376;L_=.1405;P_=.098;B=[-math.pi/4]*5+[math.pi/4]*5;Y=[(k%5-2)*P_+(-.0085 if k<5 else .0085) for k in range(10)];ID=[0,2,3,4,1]
def bk(o,b): o.data.transform(M4.Rotation(b,4,'Y'));return o
# bas moteur
box('st1',(-.135,-.29,-.165),(.135,.29,-.07),DK,.02);box('st2',(-.155,-.285,-.073),(.155,.285,-.052),AL,.004)
for k in range(8): box('st3',(-.138,-.26+k*.074-.005,-.155),(.138,-.26+k*.074+.005,-.085),DK,.002)
box('st5',(-.15,-.302,-.06),(.15,-.278,.13),AL,.01);box('st5',(-.15,.278,-.06),(.15,.302,.13),AL,.01)
for b,s in((-math.pi/4,-1),(math.pi/4,1)):
  if s>0: bk(box('st4',(.052,-.28,.075),(.095,.28,.212),DK,.008),b);box('st4',(.10,-.28,-.055),(.15,.28,.075),DK,.012)
  for q in(-1,1): bk(box('st6',(-.085,q*.272-.010,.085),(.085,q*.272+.010,.212),AL,.006),b)
  bk(box('st8',(-.088,-.285,.212),(.088,.285,.292),AL,.008),b);bk(box('st9',(-.080,-.28,.292),(.080,.28,.342),CV,.018),b);bk(box('st10',(-.026,-.265,.339),(.026,.265,.358),CB,.008),b)
  for k in range(5):
    y=Y[k+(5 if s>0 else 0)]
    bk(cyl('st11',(0,y,.362),.017,.014,'z',DK),b);bk(cyl('st12',(0,y,.371),.009,.007,'z',RG),b)
    for q in(-1,1): bk(cyl('st13',(q*.066,y+.047 if k<4 else y-.02,.340),.006,.012,'z',AC,.001,24),b)
    # échappement (dehors) et papillon individuel (dedans)
    e=s*.088;s<0 or bk(tub('st14',[(e,y,.252),(e+s*.05,y,.240),(e+s*.085,y+.01,.19),(e+s*.09,y+.02,.12)],.020,AC),b)
    i=-s*.088;bk(cyl('st15',(i-s*.012,y,.262),.030,.026,'x',AL),b);bk(cyl('st15',(i-s*.028,y,.262),.034,.008,'x',DK),b)
    x0,z0=(i-s*.03)*math.cos(b)+.262*math.sin(b),-(i-s*.03)*math.sin(b)+.262*math.cos(b)
    tub('st16',[(x0,y,z0),(x0-s*.02,y,z0+.035),(s*.062,y,.385)],.026,AL)
  s<0 or bk(tub('st17',[(s*.178,-.24,.12),(s*.18,.10,.115),(s*.17,.33,.10)],.030,AC),b)
  o=box('st18',(s*.008 if s>0 else -.128,-.265,.375),(.128 if s>0 else -.008,.265,.455),CB,.032)
  tub('st19',[(s*.068,-.25,.415),(s*.075,-.33,.41),(s*.13,-.39,.36)],.036,CB)
  bk(box('st20',(-.080,-.312,.06),(.080,-.288,.33),AL,.01),b)
for k,y in enumerate(Y):
  bpy.ops.mesh.primitive_cylinder_add(radius=.0474,depth=.13,vertices=72,end_fill_type='NOTHING',location=(0,y,.146));bk(fin(bpy.context.active_object,'ve%d'%k,GL,0),B[k])
  bpy.ops.mesh.primitive_torus_add(major_radius=.048,minor_radius=.0022,major_segments=72,minor_segments=10,location=(0,y,.082));bk(fin(bpy.context.active_object,'st7',AC),B[k])
for c,r in(((0,0),.070),((.13,.02),.036),((-.13,.03),.036),((0,.125),.045),((.085,.19),.03),((-.085,.19),.03)):
  cyl('st21',(c[0],-.330,c[1]),r,.026,'y',DK);cyl('st22',(c[0],-.346,c[1]),r*.55,.008,'y',AC)
cyl('st24',(0,.325,0),.12,.018,'y',AC)
# vilebrequin : 5 manetons partagés
PH=[-45-144*i for i in ID];v=[]
for k in range(5):
  y=(k-2)*P_;a=math.radians(PH[k]);px,pz=R_*math.sin(a),R_*math.cos(a);v.append(cyl('v',(px,y,pz),.024,.042,'y',AC))
  for s in(-1,1):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,y+s*.027,0));w=bpy.context.active_object;w.scale=(.064,.012,.118);w.rotation_euler=(0,a,0);v.append(fin(w,'v',AC,.012))
    bpy.ops.mesh.primitive_cylinder_add(radius=.052,depth=.012,vertices=64,location=(-px*.7,y+s*.027,-pz*.7),rotation=(math.pi/2,0,0));v.append(fin(bpy.context.active_object,'v',AC,.002))
v.append(cyl('v',(0,0,0),.028,.64,'y',AC));joi(v,'vil')
old=set(sc.objects);bpy.ops.import_scene.gltf(filepath=BASE+'/models/e2f54827ddfd435f9f60a5d371017638/model.glb');bpy.context.view_layer.update();pp=[]
for x in [q for q in sc.objects if q not in old]:
  if x.type!='MESH': continue
  x.data=x.data.copy();M=x.matrix_world.copy();x.parent=None;x.data.transform(M4.Translation((0,0,.030))@M4.Scale(.00106,4)@M);x.matrix_world=M4();x.data.materials.clear();x.data.materials.append(PI);pp.append(x)
p0=joi(pp,'pis0')
for x in [q for q in sc.objects if q not in old and q.type!='MESH']: bpy.data.objects.remove(x)
b=[box('b',(-.010,-.007,.024),(.010,.007,L_-.014),AC,.004),cyl('b',(0,0,0),.034,.0155,'y',AC),cyl('b',(0,0,L_),.018,.024,'y',AC)];b0=joi(b,'bie0')
bpy.ops.mesh.primitive_cylinder_add(radius=.042,depth=.010,vertices=48,location=(0,0,0));f0=fin(bpy.context.active_object,'feu0',FE,0)
for a in(p0,b0,f0):
  for k in range(1,10):
    c=a.copy();c.data=a.data;c.name=a.name[:-1]+str(k);sc.collection.objects.link(c)
os.makedirs(BASE+'/models/m5mot',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/m5mot/model.glb',use_selection=True,export_format='GLB',export_apply=True);print('MOTEUR OK',len(sc.objects))
