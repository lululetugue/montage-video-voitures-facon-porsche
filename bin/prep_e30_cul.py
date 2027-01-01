# six en ligne écorché, simplifié : 6 vrais pistons S54 (altrous, CC BY) + vilebrequin, bielles, chemises. Axe = y, vilebrequin en z=0, coupe côté -x
import bpy,mathutils,os,math
BASE=os.environ.get('LD_BASE','/root/le-dossier');V=mathutils.Vector;M4=mathutils.Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R_=.0455;L_=.139;P_=.091;Y=[(k-1.5)*P_ for k in range(4)];PH=[0,180,180,0]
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

# culasse du six cylindres : 4 cylindres d'un côté, 2 de l'autre (cut_), coupe entre les deux
P_=.091;Y=[(k-2.5)*P_ for k in range(6)];YC=(Y[3]+Y[4])/2
def part(n,y0,y1,ks):
  L=[box(n,(-.115,y0,0),(.115,y1,.085),AL,.003),box(n,(-.122,y0,-.008),(.122,y1,.010),AL,.002),box(n,(-.105,y0+.001,.085),(.105,y1-.001,.118),CV,.003)]
  for s in(-1,1): L.append(box(n,(s*.058-.040,y0+.002,.115),(s*.058+.040,y1-.002,.152),CV,.016))
  L.append(box(n,(-.018,y0+.004,.110),(.018,y1-.004,.128),CB,.004))
  for k in ks:
    y=Y[k];L+=[cyl(n,(0,y,.136),.016,.02,'z',DK),cyl(n,(0,y,.149),.009,.01,'z',RG)]
    for s in(-1,1):
      for q in(-1,1): L+=[cyl(n,(s*.112,y+q*.0005+q*.019,.045),.0165,.02,'x',AL),cyl(n,(s*.119,y+q*.019,.045),.0125,.012,'x',DK,.001)]
      L+=[cyl(n,(s*.104,y+.0455 if k not in(3,5) else y+.036,.124),.006,.012,'z',AC,.001,24),cyl(n,(s*.118,y-.036,.02),.006,.014,'x',AC,.001,24)]
      for j in range(3): L.append(box(n,(s*.058-.030,y-.026+j*.022,.149),(s*.058+.030,y-.020+j*.022,.1555),CV,.002))
  return L
for q,o in enumerate(part('st',-.276,YC+.012,range(4))): o.name='st%d'%q
for q,o in enumerate(part('cut',YC-.012,.276,(4,5))): o.name='cut%d'%q
os.makedirs(BASE+'/models/e30cul',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/e30cul/model.glb',use_selection=True,export_format='GLB',export_apply=True);print('CULASSE OK',YC)
