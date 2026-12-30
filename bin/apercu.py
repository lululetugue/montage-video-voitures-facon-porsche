# aperçu d'un modèle : python3 apercu.py modele sortie.png [azimut hauteur]
import bpy,sys,math,mathutils
V=mathutils.Vector
n,out=sys.argv[1:3];az,el=[float(q) for q in (sys.argv[3:5] or (35,14))]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=f'/root/le-dossier/models/{n}/model.glb');bpy.context.view_layer.update()
ms=[x for x in sc.objects if x.type=='MESH']
ds=sorted(max(x.dimensions) for x in ms);
for x in ms:
  if max(x.dimensions)>3*ds[int(len(ds)*.9)] or 'floor' in [m.name for m in x.data.materials if m]: print('RM',x.name,tuple(x.dimensions));bpy.data.objects.remove(x)
ms=[x for x in sc.objects if x.type=='MESH']
ps=[x.matrix_world@V(c) for x in ms for c in x.bound_box];mn=V([min(p[i] for p in ps) for i in range(3)]);mx=V([max(p[i] for p in ps) for i in range(3)]);C=(mn+mx)/2;L=max(mx-mn)
print('DIM',tuple(mx-mn))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.55,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
for a in (30,150,270):
  l=bpy.data.lights.new('l','AREA');l.energy=60*L*L;l.size=L;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=C+V((math.cos(math.radians(a))*L,math.sin(math.radians(a))*L,L));o.rotation_euler=(C-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(c);sc.camera=c;c.data.lens=50;a=math.radians(az);e=math.radians(el)
c.location=C+V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*L*1.6;c.rotation_euler=(C-c.location).to_track_quat('-Z','Y').to_euler();c.data.clip_end=L*50;c.data.clip_start=L/1000
sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.render.resolution_x=640;sc.render.resolution_y=420;sc.render.filepath=out;bpy.ops.render.render(write_still=True)
