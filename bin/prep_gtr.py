# prépare la GT-R (Tgrrrr, CC BY) : centre, pièces nommées par groupe (préfixe), moteur dans un fichier à part
import bpy,mathutils,os
BASE=os.environ.get('LD_BASE','/root/le-dossier')
V=mathutils.Vector;D=V((2.142,.90,.322))
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=BASE+'/models/c8cd27c3c8cf4e2d86da031f1e98f8c8/model.glb');bpy.context.view_layer.update()
o={}
for x in list(sc.objects):
  if x.type!='MESH': continue
  if x.data.users>1: x.data=x.data.copy()
  M=x.matrix_world.copy();x.parent=None;x.data.transform(mathutils.Matrix.Translation(D)@M);x.matrix_world=mathutils.Matrix()
  n=x.name.split('.');o[int(n[1]) if len(n)>1 else 0]=x
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
g={**{i:'dr' for i in range(17,24)},**{i:'dl' for i in range(48,55)},24:'hood',25:'hood',**{i:'eng' for i in range(62,67)}}
wh={70,71,72,73,74,75,76,77,78,82,83,84,85};W=dict(fl=(.86,-1.36),fr=(-.86,-1.36),rl=(.86,1.36),rr=(-.86,1.36))
for i,x in o.items():
  if i not in wh: x.name=g.get(i,'body')+'_%d'%i;continue
  before=set(sc.objects);bpy.ops.object.select_all(action='DESELECT');x.select_set(True);bpy.context.view_layer.objects.active=x
  bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-5);bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
  L={}
  for y in [x]+[q for q in sc.objects if q not in before]:
    c=[v.co for v in y.data.vertices];cx,cy=[(min(p[k] for p in c)+max(p[k] for p in c))/2 for k in(0,1)]
    k=min(W,key=lambda k:abs(W[k][0]-cx)+abs(W[k][1]-cy));L.setdefault(('h' if i in(71,72,73,83,84,85) else '')+k,[]).append(y)
  for k,ys in L.items():
    bpy.ops.object.select_all(action='DESELECT')
    for y in ys:y.select_set(True)
    bpy.context.view_layer.objects.active=ys[0]
    if len(ys)>1:bpy.ops.object.join()
    a=bpy.context.view_layer.objects.active;a.name=k+'_%d'%i;c=[v.co for v in a.data.vertices];print('ROUE',a.name,[round((min(p[q] for p in c)+max(p[q] for p in c))/2,3) for q in range(3)],[round(max(p[q] for p in c)-min(p[q] for p in c),3) for q in range(3)],len(ys))
for f,t in(('gtrmot',1),('gtr',0)):
  bpy.ops.object.select_all(action='DESELECT')
  for x in sc.objects:x.select_set(x.name.startswith('eng_')==bool(t))
  bpy.ops.export_scene.gltf(filepath=BASE+'/models/%s/model.glb'%f,use_selection=True,export_format='GLB')
