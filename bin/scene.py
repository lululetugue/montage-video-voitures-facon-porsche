# Studio LE DOSSIER : import modèle, fond noir, sol réfléchissant, lumière rouge contre-jour + blanc doux
import bpy,sys,math,mathutils,json
args=json.loads(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=args['model'])
keep=args.get('keep_xy');rad=args.get('keep_r',3.5)
meshes=[o for o in sc.objects if o.type=='MESH']
def bb(o):
  v=[o.matrix_world@mathutils.Vector(c) for c in o.bound_box]
  return [min(p[i] for p in v) for i in range(3)],[max(p[i] for p in v) for i in range(3)]
for o in meshes:
  mn,mx=bb(o)
  if keep and math.hypot((mn[0]+mx[0])/2-keep[0],(mn[1]+mx[1])/2-keep[1])>rad: bpy.data.objects.remove(o)
meshes=[o for o in sc.objects if o.type=='MESH']
mn=[1e9]*3;mx=[-1e9]*3
for o in meshes:
  a,b=bb(o)
  for i in range(3): mn[i]=min(mn[i],a[i]);mx[i]=max(mx[i],b[i])
# recentre: base au sol z=0, axe en x=y=0, hauteur normalisée
root=bpy.data.objects.new('root',None);sc.collection.objects.link(root)
for o in sc.objects:
  if o.parent is None and o!=root: o.parent=root
H=args.get('height',10.0);s=H/(mx[2]-mn[2])
root.scale=(s,s,s);root.location=(-(mn[0]+mx[0])/2*s,-(mn[1]+mx[1])/2*s,-mn[2]*s)
# sol noir réfléchissant
bpy.ops.mesh.primitive_plane_add(size=400);fl=sc.objects['Plane']
m=bpy.data.materials.new('floor');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value=(0.005,0.005,0.005,1);p.inputs['Roughness'].default_value=0.12;fl.data.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
def area(name,loc,col,energy,size):
  L=bpy.data.lights.new(name,'AREA');L.color=col;L.energy=energy;L.size=size
  o=bpy.data.objects.new(name,L);sc.collection.objects.link(o);o.location=loc
  d=mathutils.Vector((0,0,H*0.45))-o.location;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return o
area('rouge_g',(-H*0.5,H*0.6,H*0.5),(1,0.05,0.03),H*H*60,H*0.6)
area('rouge_d',(H*0.5,H*0.6,H*0.3),(1,0.05,0.03),H*H*45,H*0.6)
area('blanc',(H*0.4,-H*0.7,H*0.9),(1,0.97,0.95),H*H*14,H*0.9)
area('rouge_sol',(0,H*0.2,0.05*H),(1,0.02,0.02),H*H*8,H*0.3)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.lens=args.get('lens',35)
# Brume légère
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=args.get('samples',24)
sc.cycles.use_denoising=True;sc.cycles.max_bounces=4
sc.render.resolution_x=args.get('rx',1080);sc.render.resolution_y=args.get('ry',1920)
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast'
# Plans : liste de {f0,f1,from:[x,y,z],to:[x,y,z],tfrom,tto,lens}
tgt=bpy.data.objects.new('tgt',None);sc.collection.objects.link(tgt)
tc=cam.constraints.new('TRACK_TO');tc.target=tgt;tc.track_axis='TRACK_NEGATIVE_Z';tc.up_axis='UP_Y'
for sh in args['shots']:
  for f,pos,t,l in ((sh['f0'],sh['from'],sh['tfrom'],sh.get('lens0',sh.get('lens',35))),(sh['f1'],sh['to'],sh['tto'],sh.get('lens1',sh.get('lens',35)))):
    cam.location=[c*H for c in pos];cam.keyframe_insert('location',frame=f)
    tgt.location=[c*H for c in t];tgt.keyframe_insert('location',frame=f)
    cam.data.lens=l;cam.data.keyframe_insert('lens',frame=f)
  # coupe franche entre plans
for fc in list(cam.animation_data.action.fcurves if hasattr(cam.animation_data.action,'fcurves') else []):
  for k in fc.keyframe_points: k.interpolation='BEZIER'
sc.render.fps=30;sc.frame_start=args['frames'][0];sc.frame_end=args['frames'][1];sc.frame_step=args.get('step',1)
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=92
sc.render.filepath=args['out']
bpy.ops.render.render(animation=True)
