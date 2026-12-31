# Lamborghini Gallardo 2004 (ALIEEEN, CC BY) : avant vers -y, 4,30 m, roues séparées (rou_*)
import bpy,mathutils,os,math
B=os.environ.get('LD_BASE','/root/le-dossier')+'/models/';M4=mathutils.Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=B+'e6a7d7e98f4c46ca841eb930184b0f09/model.glb');bpy.context.view_layer.update();ms=[]
for x in list(sc.objects):
  if x.type!='MESH': continue
  M=x.matrix_world.copy();x.data=x.data.copy();x.parent=None;x.data.transform(M4.Scale(4.30/2.89,4)@M4.Rotation(math.pi,4,'Z')@M4.Translation((0,.075,0))@M);x.matrix_world=M4();ms.append(x)
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
R={}
for x in ms:
  n={m.name for m in x.data.materials if m};c=[v.co for v in x.data.vertices];a=[min(p[i] for p in c) for i in range(3)];b=[max(p[i] for p in c) for i in range(3)]
  print('G',x.name,sorted(n),[round(q,2) for q in a],[round(q,2) for q in b])
  if n&{'Tires','Rims','disk','brake'}:
    bpy.ops.object.select_all(action='DESELECT');x.select_set(True);bpy.context.view_layer.objects.active=x;o0=set(sc.objects)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
    for y in [x]+[q for q in sc.objects if q not in o0]:
      c=[v.co for v in y.data.vertices];m=[sum(p[i] for p in c)/len(c) for i in range(3)]
      if 'brake' in n: continue
      R.setdefault(('f' if m[1]<0 else 'r')+('l' if m[0]>0 else 'r'),[]).append(y)
for k,L in R.items():
  bpy.ops.object.select_all(action='DESELECT')
  for y in L:y.select_set(True)
  bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.active_object;o.name='rou_'+k;c=[v.co for v in o.data.vertices];print('ROU',k,[round(min(p[i] for p in c),2) for i in range(3)],[round(max(p[i] for p in c),2) for i in range(3)])
for m in bpy.data.materials:
  b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
  if b is None: continue
  s=b.inputs
  def st(k,v):
    for l in list(s[k].links): m.node_tree.links.remove(l)
    s[k].default_value=v
  if m.name=='Main_Body': st('Base Color',(.80,.40,.008,1));st('Roughness',.25);st('Metallic',.1);st('Coat Weight',1.)
  if m.name=='Tires': st('Base Color',(.014,.014,.014,1));st('Roughness',.7);st('Metallic',0)
  if m.name=='Rims': st('Base Color',(.45,.45,.47,1));st('Roughness',.22);st('Metallic',1)
os.makedirs(B+'gal',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=B+'gal/model.glb',use_selection=True,export_format='GLB');print('GAL OK')
