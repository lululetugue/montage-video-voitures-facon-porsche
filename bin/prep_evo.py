# Mercedes 190E 2.5-16 Evo II (SmashedBones, CC BY) : avant vers -y, centrée, roues séparées (rou_*)
import bpy,mathutils,os
B=os.environ.get('LD_BASE','/root/le-dossier')+'/models/';M4=mathutils.Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=B+'e134af74122e442f935dbaeee2af4558/model.glb');bpy.context.view_layer.update();R={}
for x in list(sc.objects):
  if x.type!='MESH': continue
  if x.name.startswith('Plane_') or x.name=='back_opony.001_0': bpy.data.objects.remove(x);continue
  M=x.matrix_world.copy();x.data=x.data.copy();x.parent=None;x.data.transform(M4.Translation((.055,1.855,.008))@M);x.matrix_world=M4();c=[v.co for v in x.data.vertices];m=[(min(p[i] for p in c)+max(p[i] for p in c))/2 for i in range(3)]
  for f in x.data.polygons: f.use_smooth=True
  if x.name.startswith(('rim','tire')): R.setdefault(('f' if m[1]<0 else 'r')+('l' if m[0]>0 else 'r'),[]).append(x)
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
for k,L in R.items():
  bpy.ops.object.select_all(action='DESELECT')
  for y in L:
    y.select_set(True);bpy.context.view_layer.objects.active=y
    if len(y.data.vertices)>20000:
      q=y.modifiers.new('d','DECIMATE');q.ratio=.25;bpy.ops.object.modifier_apply(modifier='d')
  bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();bpy.context.active_object.name='rou_'+k;print('ROU',k,[round(q,2) for q in bpy.context.active_object.dimensions])
S=dict([('Material.048',((.50,.51,.52),.24,.75,1)),('Material.038',((.50,.51,.52),.24,.75,1)),('szyby.001',((.006,.006,.007),.04,0,0)),('opony.001',((.014,.014,.014),.6,0,0)),('fele.001',((.60,.60,.62),.32,.25,1)),('Material.049',((.35,.35,.36),.3,1,0)),('metalic_parts.001',((.7,.7,.72),.12,1,0)),('Material.050',((.01,.01,.01),.5,0,0)),('Material.047',((.75,.75,.77),.08,.9,0)),('lusterka.001',((.7,.7,.7),.03,1,0)),('Material.051',((.5,.008,.006),.15,0,1)),('migacze.001',((.75,.22,.01),.2,0,1))])
for m in bpy.data.materials:
  b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
  if b is None or m.name not in S: continue
  c,r,me,co=S[m.name]
  for k,v in(('Base Color',(*c,1)),('Roughness',r),('Metallic',me),('Coat Weight',float(co)),('Alpha',1.)):
    for l in list(b.inputs[k].links): m.node_tree.links.remove(l)
    b.inputs[k].default_value=v
os.makedirs(B+'evo',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=B+'evo/model.glb',use_selection=True,export_format='GLB');print('EVO OK')
