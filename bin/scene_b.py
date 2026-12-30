# compose l'escorte : traîneau + Père Noël + 2 rennes + 2 F/A-18 (option sans jets) -> glb
import bpy,math,mathutils,sys
V=mathutils.Vector;M='/root/le-dossier/models/'
def imp(p):
  a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=p);return [o for o in bpy.data.objects if o not in a]
def bake(o):  # maillage en coordonnées monde, sans parent
  m=o.matrix_world.copy();me=o.data.copy();me.transform(m);n=bpy.data.objects.new(o.name+'_b',me);bpy.context.scene.collection.objects.link(n);return n
def join(obs):
  bpy.ops.object.select_all(action='DESELECT')
  for o in obs:o.select_set(True)
  bpy.context.view_layer.objects.active=obs[0]
  if len(obs)>1: bpy.ops.object.join()
  return bpy.context.active_object
def center(o,size,rot,pos,zb=True):
  vs=[v.co for v in o.data.vertices];mn=V([min(v[i] for v in vs) for i in range(3)]);mx=V([max(v[i] for v in vs) for i in range(3)])
  c=(mn+mx)/2
  if zb:c.z=mn.z
  s=size/max(mx-mn);o.data.transform(mathutils.Matrix.Translation(V(pos))@mathutils.Matrix.Rotation(math.radians(rot),4,'Z')@mathutils.Matrix.Scale(s,4)@mathutils.Matrix.Translation(-c))
  return o
def dup(o,off):
  n=bpy.data.objects.new(o.name+'d',o.data.copy());bpy.context.scene.collection.objects.link(n);n.data.transform(mathutils.Matrix.Translation(V(off)));return n
def mat(n,col,em=0,rough=.5,metal=0):
  m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
  if em:p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=em
  return m
def rope(a,b,m):
  c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=.02;s=c.splines.new('POLY');s.points.add(8)
  for i in range(9):
    u=i/8;p=V(a).lerp(V(b),u);p.z-=.12*4*u*(1-u);s.points[i].co=(*p,1)
  o=bpy.data.objects.new('r',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m)
def build(out,jets=True,only=None):
  bpy.ops.wm.read_factory_settings(use_empty=True)
  bpy.context.view_layer.update();obs=imp(M+'516e18053eb540839a9d9a1a6b721b81/model.glb');bpy.context.view_layer.update()
  g=lambda k:bake([o for o in obs if o.type=='MESH' and k in o.name][0])
  sl,sa,re=g('SantaSleigh'),g('Character_Santa'),g('Reindeer')
  for o in obs:bpy.data.objects.remove(o)
  gold=mat('or',(.9,.55,.12),0,.3,.8);nez=mat('nez',(1,.004,.004),1.1)
  if only!='renne':
    center(sl,3.4,90,(-1.6,0,0));center(sa,1.75,90,(-1.75,0,.55))
  else:
    for o in(sl,sa):bpy.data.objects.remove(o)
  center(re,1.9,90,(1.7,.55,.15))
  zs=[v.co for v in re.data.vertices];xm=max(v.x for v in zs);nv=[v for v in zs if v.x>xm-.02];np=sum((v for v in nv),V())/len(nv)
  rs=[re]
  if only!='renne':
    rs+=[dup(re,(0,-1.1,0)),dup(re,(1.9,0,.1)),dup(re,(1.9,-1.1,.1))];np+=V((1.9,-1.1,.1))
    for y in(.55,-.55): rope((-.1,y*.7,.55),(1.4,y,.95),gold);rope((2.2,y,.95),(3.3,y,1.05),gold)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.085 if only!='renne' else .1,location=np);bpy.context.active_object.data.materials.append(nez)
  if jets:
    j=imp(M+'f71e9fea01e24fea9b1b380161d21d38/model.glb');bpy.context.view_layer.update();b=[bake(o) for o in j if o.type=='MESH']
    for o in j:bpy.data.objects.remove(o)
    J=join(b);center(J,8.5,0,(-1.8,4.3,1.5));dup(J,(-2.6,-8.4,-1.6))
  bpy.ops.export_scene.gltf(filepath=out,export_format='GLB');print('OK',out)
build(M+'compo/escorte.glb');build(M+'compo/traineau.glb',False);build(M+'compo/renne.glb',False,'renne')
