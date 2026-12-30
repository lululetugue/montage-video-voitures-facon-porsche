# nettoie le moteur GT-R : retire les caissons (îlots très simples et gros) invisibles en vrai
import bpy,os
B=os.environ.get('LD_BASE','/root/le-dossier')+'/models/gtrmot/'
if not os.path.exists(B+'brut.glb'): os.replace(B+'model.glb',B+'brut.glb')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;bpy.ops.import_scene.gltf(filepath=B+'brut.glb')
for x in [x for x in sc.objects if x.type=='MESH']:
  bpy.ops.object.select_all(action='DESELECT');x.select_set(True);bpy.context.view_layer.objects.active=x
  bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-5);bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
n=0
for x in list(sc.objects):
  if x.type=='MESH' and len(x.data.polygons)<=60 and sorted(x.dimensions)[1]>.09: print('RM',x.name,len(x.data.polygons),[round(q,2) for q in x.dimensions]);bpy.data.objects.remove(x);n+=1
for x in sc.objects:
  if x.type=='MESH':
    for p in x.data.polygons:p.use_smooth=True
    x.data.set_sharp_from_angle(angle=.6)
bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=B+'model.glb',use_selection=True,export_format='GLB');print('RETIRES',n)
