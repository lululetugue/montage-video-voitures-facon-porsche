# chasseur inconnu : silhouette mate sans marquage, train retiré ; radar gris sans logo
import bpy,mathutils
M='/root/le-dossier/models/'
def dark(n,c,r):
  m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=.3;return m
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=M+'1c40d63ec90c491eb34da95c106a7005/model.glb')
ms=[o for o in bpy.data.objects if o.type=='MESH'];body=max(ms,key=lambda o:max(o.dimensions));g=dark('mat',(.2,.2,.215),.45);v=dark('verre',(.01,.01,.012),.08)
for o in ms:
  bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True)
  bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-5);bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.update()
al=[]
for o in [o for o in bpy.data.objects if o.type=='MESH']:
  z=[(o.matrix_world@mathutils.Vector(c)) for c in o.bound_box];al.append((o,min(p.z for p in z),max(p.z for p in z),[round(d,2) for d in o.dimensions],o.name[:8]))
for a in sorted(al,key=lambda a:a[1])[:25]: print('P',a[4],round(a[1],3),round(a[2],3),a[3])
print('N',len(al),min(a[1] for a in al),max(a[2] for a in al))
lo=min(a[1] for a in al);hi=max(a[2] for a in al);mid=lo+(hi-lo)*.42;n=0
for o,a,b,d,_ in al:
  if b<mid: bpy.data.objects.remove(o);n+=1
print('retirés',n)
for o in bpy.data.objects:
  if o.type=='MESH':
    ismall=o.name.startswith('Object_5');o.data.materials.clear();o.data.materials.append(v if ismall else g)
bpy.ops.object.select_all(action='SELECT')
for o in bpy.data.objects:
  if o.type=='MESH':
    bpy.context.view_layer.objects.active=o
    if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
bpy.ops.object.shade_smooth_by_angle(angle=0.6)
bpy.ops.export_scene.gltf(filepath=M+'compo/inconnu.glb',export_format='GLB')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=M+'4be56951da39429a963ee12140bbff57/model.glb');g=dark('gris',(.35,.35,.36),.6)
for o in bpy.data.objects:
  if o.type=='MESH' and 'Dish' in o.name:o.data.materials.clear();o.data.materials.append(g)
bpy.ops.export_scene.gltf(filepath=M+'compo/radar.glb',export_format='GLB')
