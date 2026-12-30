# LE DOSSIER : rendu d'un engin "horizontal" (avion, voiture, navire) — plans fixes + animations simples
# usage : python3 jet.py job.json   (bpy en module)
import bpy,sys,math,mathutils,json,os
from bpy_extras.object_utils import world_to_camera_view
J=json.load(open(sys.argv[-1]));os.makedirs(J['out'],exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=J['model'])
bpy.context.view_layer.update()
meshes=[o for o in sc.objects if o.type=='MESH']
mn=[1e9]*3;mx=[-1e9]*3
for o in meshes:
  for c in o.bound_box:
    p=o.matrix_world@mathutils.Vector(c)
    for i in range(3): mn[i]=min(mn[i],p[i]);mx[i]=max(mx[i],p[i])
L=10.0;s=L/max(mx[i]-mn[i] for i in range(3))
root=bpy.data.objects.new('root',None);sc.collection.objects.link(root)
for o in list(sc.objects):
  if o.parent is None and o!=root: o.parent=root
inner=bpy.data.objects.new('inner',None);sc.collection.objects.link(inner)
root.parent=inner
root.scale=(s,s,s);root.location=(-(mn[0]+mx[0])/2*s,-(mn[1]+mx[1])/2*s,-(mn[2]+mx[2])/2*s)
# axe long de l'engin -> X (option rot0 en degrés pour corriger l'orientation du modèle)
r0=J.get('rot0',[0,0,0]);root.rotation_euler=[math.radians(a) for a in r0]
HH=(mx[2]-mn[2])*s
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,0));fl=bpy.context.active_object
m=bpy.data.materials.new('floor');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value=(0.005,0.005,0.005,1);p.inputs['Roughness'].default_value=J.get('floor_rough',0.2);fl.data.materials.append(m)
if J.get('no_floor'): bpy.data.objects.remove(fl)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
def area(name,loc,col,energy,size,aim=(0,0,1.5)):
  Lg=bpy.data.lights.new(name,'AREA');Lg.color=col;Lg.energy=energy;Lg.size=size
  o=bpy.data.objects.new(name,Lg);sc.collection.objects.link(o);o.location=loc;o.visible_camera=False
  d=mathutils.Vector(aim)-o.location;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return o
area('rouge_g',(-6,7,5),(1,0.05,0.03),2600,6)
area('rouge_d',(6,7,3),(1,0.05,0.03),2000,6)
area('blanc',(4,-7,9),(1,0.97,0.95),500*J.get('white',1),9)
area('rouge_sol',(0,3,0.4),(1,0.02,0.02),300,3)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast'
def lerp(a,b,u): return [x+(y-x)*u for x,y in zip(a,b)] if isinstance(a,list) else a+(b-a)*u
def frames(sh):
  if 'anim' not in sh: return [(sh['id'],sh)]
  n=sh['anim']['n'];out=[]
  for k in range(n):
    u=k/max(1,n-1);u2=u*u*(3-2*u);d=dict(sh)
    for key,(a,b) in sh['anim']['keys'].items(): d[key]=lerp(a,b,u2)
    out.append(('%s_%04d'%(sh['id'],k+1),d))
  return out
for sh in J['shots']:
  big='anim' not in sh
  sc.cycles.samples=J.get('samples_still',32) if big else J.get('samples',16)
  sc.render.resolution_x,sc.render.resolution_y=(1350,2400) if big else (J.get('rx',720),J.get('ry',1280))
  for q,(name,d) in enumerate(frames(sh)):
    if J.get('resume') and (q<sh['anim'].get('start',0) or os.path.exists(J['out']+name+'.json')): continue
    inner.location=(0,0,d.get('z',HH/2+0.05));inner.rotation_euler=[math.radians(a) for a in d.get('rot',[0,0,0])]
    cam.location=d['cam'];cam.data.lens=d.get('lens',35)
    v=mathutils.Vector(d['look'])-mathutils.Vector(d['cam']);cam.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
    bpy.context.view_layer.update()
    sc.render.filepath=J['out']+name+'.png';bpy.ops.render.render(write_still=True)
    M=inner.matrix_world
    pts={'nose':M@mathutils.Vector((L/2,0,0)),'tail':M@mathutils.Vector((-L/2,0,0)),'center':M@mathutils.Vector((0,0,0)),'top':M@mathutils.Vector((0,0,HH/2))}
    an={k:[round(c,4) for c in world_to_camera_view(sc,cam,p)[:2]] for k,p in pts.items()}
    an={k:[x,1-y] for k,(x,y) in an.items()}
    json.dump(an,open(J['out']+name+'.json','w'));print('DONE',name,flush=True)
