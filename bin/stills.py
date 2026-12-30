# Rend des plans fixes haute déf (pour travellings Ken Burns) au style LE DOSSIER.
import bpy,sys,math,mathutils,json
A=json.loads(open(sys.argv[-1]).read())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A['model'])
V=mathutils.Vector
def bb(o):
  v=[o.matrix_world@V(c) for c in o.bound_box];return [min(p[i] for p in v) for i in range(3)],[max(p[i] for p in v) for i in range(3)]
kx,ky=A['keep_xy']
for o in [o for o in sc.objects if o.type=='MESH']:
  a,b=bb(o)
  if math.hypot((a[0]+b[0])/2-kx,(a[1]+b[1])/2-ky)>A.get('keep_r',3.5): bpy.data.objects.remove(o)
M=[o for o in sc.objects if o.type=='MESH'];mn=[1e9]*3;mx=[-1e9]*3
for o in M:
  a,b=bb(o)
  for i in range(3): mn[i]=min(mn[i],a[i]);mx[i]=max(mx[i],b[i])
H=10.0;s=H/(mx[2]-mn[2]);split=A.get('split_z')
ship=[];boost=[]
for o in M:
  a,b=bb(o);((ship if split and (a[2]+b[2])/2>split else boost)).append(o)
def group(objs,name):
  bpy.context.view_layer.update()
  r=bpy.data.objects.new(name,None);sc.collection.objects.link(r)
  for o in objs:
    mw=o.matrix_world.copy();o.parent=r;o.matrix_world=mw
  return r
cx,cy=(mn[0]+mx[0])/2,(mn[1]+mx[1])/2
gs=group(ship,'ship');gb=group(boost,'booster')
for g in (gs,gb):
  g.scale=(s,s,s);g.location=(-cx*s,-cy*s,-mn[2]*s)
SZ=(split-mn[2])*s if split else H
R=max(mx[0]-mn[0],mx[1]-mn[1])*s/2
# matériaux
def mat(name,col,rough,metal=0,emit=None,es=0):
  m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
  p.inputs['Base Color'].default_value=col;p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
  if emit: p.inputs['Emission Color'].default_value=emit;p.inputs['Emission Strength'].default_value=es
  return m
bpy.ops.mesh.primitive_plane_add(size=600);fl=bpy.context.active_object;fl.data.materials.append(mat('floor',(0.004,0.004,0.004,1),0.22))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
# tour + bras (illustration)
tower=[];tm=mat('tour',(0.03,0.03,0.035,1),0.35,0.8)
TX=R*2.6+0.9
def box(loc,dim,m=tm):
  bpy.ops.mesh.primitive_cube_add(location=loc);o=bpy.context.active_object;o.scale=[d/2 for d in dim];o.data.materials.append(m);tower.append(o);return o
TH=H*1.12;tw=1.0
for dx in (-tw/2,tw/2):
  for dy in (-tw/2,tw/2): box((TX+dx,dy,TH/2),(0.08,0.08,TH))
n=int(TH/0.5)
for i in range(n+1):
  z=i*0.5
  for (a,b,c) in (((TX,-tw/2,z),(tw,0.05,0.05),0),((TX,tw/2,z),(tw,0.05,0.05),0),((TX-tw/2,0,z),(0.05,tw,0.05),0),((TX+tw/2,0,z),(0.05,tw,0.05),0)): box(a,b)
  if i<n:
    o=box((TX,-tw/2,z+0.25),(0.03,0.03,0.72));o.rotation_euler=(0,math.radians(63),0)
    o=box((TX,tw/2,z+0.25),(0.03,0.03,0.72));o.rotation_euler=(0,math.radians(-63),0)
armz=A.get('arm_z',SZ*0.93)
am=mat('bras',(0.05,0.05,0.055,1),0.3,0.9)
PIV={}
for sgn in (-1,1):
  L=TX+R*0.6
  pv=bpy.data.objects.new('piv%d'%sgn,None);sc.collection.objects.link(pv);pv.location=(TX-tw/2,sgn*(R+0.15),armz);PIV[sgn]=pv
  o=box(((TX-tw/2)-L/2+0.3,sgn*(R+0.15),armz),(L,0.1,0.18),am)
  bpy.context.view_layer.update();mw=o.matrix_world.copy();o.parent=pv;o.matrix_world=mw
  pv.rotation_euler=(0,0,sgn*math.radians(4))
  box((TX-tw/2-0.05,sgn*(R+0.15)*0.8,armz),(0.18,0.18,0.4),am)
for pv in PIV.values():
  for c in list(pv.children): tower.remove(c)
tg=group(tower+list(PIV.values()),'tower')
for pv in PIV.values():
  for c in pv.children: pass
# flamme (illustration)
fm=bpy.data.materials.new('flamme');fm.use_nodes=True;nt=fm.node_tree;nt.nodes.clear();N=nt.nodes;Lk=nt.links.new
em=N.new('ShaderNodeEmission');em.inputs[1].default_value=A.get('flame_strength',3.5)
tr=N.new('ShaderNodeBsdfTransparent');mix=N.new('ShaderNodeMixShader');out=N.new('ShaderNodeOutputMaterial')
tc=N.new('ShaderNodeTexCoord');sep=N.new('ShaderNodeSeparateXYZ');Lk(tc.outputs['Generated'],sep.inputs[0])
ramp=N.new('ShaderNodeValToRGB');Lk(sep.outputs['Z'],ramp.inputs[0])
ramp.color_ramp.elements[0].color=(0.8,0.06,0.01,1);ramp.color_ramp.elements[1].color=(1,0.55,0.18,1)
Lk(ramp.outputs[0],em.inputs[0])
lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=0.35
nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=6;Lk(tc.outputs['Object'],nz.inputs['Vector'])
m1=N.new('ShaderNodeMath');m1.operation='MULTIPLY';Lk(lw.outputs['Facing'],m1.inputs[0]);m1.inputs[1].default_value=1.0
m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';Lk(sep.outputs['Z'],m2.inputs[0]);Lk(nz.outputs['Fac'],m2.inputs[1])
m3=N.new('ShaderNodeMath');m3.operation='SUBTRACT';m3.inputs[0].default_value=1.0;Lk(m2.outputs[0],m3.inputs[1])
m4=N.new('ShaderNodeMath');m4.operation='MAXIMUM';Lk(m1.outputs[0],m4.inputs[0]);Lk(m3.outputs[0],m4.inputs[1])
Lk(m4.outputs[0],mix.inputs[0]);Lk(em.outputs[0],mix.inputs[1]);Lk(tr.outputs[0],mix.inputs[2]);Lk(mix.outputs[0],out.inputs[0])
fm.blend_method='BLEND' if hasattr(fm,'blend_method') else None
bpy.ops.mesh.primitive_cone_add(radius1=R*1.9,radius2=R*0.75,depth=H*0.5,location=(0,0,-H*0.25));fla=bpy.context.active_object;fla.data.materials.append(fm)
bpy.ops.object.light_add(type='POINT',location=(0,0,-0.5));fl_l=bpy.context.active_object;fl_l.data.color=(1,0.45,0.15);fl_l.data.energy=H*H*40;fl_l.data.shadow_soft_size=2
fla.hide_render=True;flame=[fl_l]
def light(name,loc,col,energy,size,tgt=(0,0,H*0.45)):
  L=bpy.data.lights.new(name,'AREA');L.color=col;L.energy=energy;L.size=size
  o=bpy.data.objects.new(name,L);sc.collection.objects.link(o);o.location=loc
  d=V(tgt)-o.location;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return o
light('rg',(-H*0.45,H*0.55,H*0.6),(1,0.04,0.02),H*H*55,H*0.35)
light('rd',(H*0.45,H*0.55,H*0.35),(1,0.04,0.02),H*H*40,H*0.35)
light('bl',(H*0.35,-H*0.7,H*0.9),(1,0.97,0.95),H*H*10,H*0.8)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.clip_end=2000
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=True;sc.cycles.max_bounces=4
sc.render.resolution_x=A.get('rx',1350);sc.render.resolution_y=A.get('ry',2400)
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast'
sc.render.image_settings.file_format='PNG'
def expand(sh):
  if 'anim' not in sh: return [sh]
  out=[];n=sh['anim']['n']
  for i in range(n):
    u=i/(n-1);u2=u*u*(3-2*u);d=dict(sh);d.pop('anim')
    for k,(a,b) in sh['anim']['keys'].items():
      d[k]=[x+(y-x)*u2 for x,y in zip(a,b)] if isinstance(a,list) else a+(b-a)*(u if k=='lift' else u2)
    d['id']='%s_%04d'%(sh['id'],i+1);out.append(d)
  return out
SH=[e for sh in A['shots'] if not A.get('only') or sh['id'] in A['only'] for e in expand(sh)]
for sh in SH:
  for g,v in ((gs,sh.get('ship',True)),(gb,sh.get('booster',True)),(tg,sh.get('tower',False))):
    for c in g.children_recursive: c.hide_render=not v
  fl_l.hide_render=True
  for sgn,pv in PIV.items(): pv.rotation_euler=(0,0,sgn*math.radians(sh.get('arm_open',4)))
  lift=sh.get('lift',0)*H;gs.location.z=-mn[2]*s+lift+sh.get('ship_dz',0)*H;gb.location.z=-mn[2]*s+lift
  fla.location.z=lift-H*0.25;fl_l.location.z=lift-0.3
  cam.location=[c*H for c in sh['cam']];d=V([c*H for c in sh['look']])-cam.location
  cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.rotation_euler.rotate_axis('Z',math.radians(sh.get('roll',0)))
  cam.data.lens=sh.get('lens',35);sc.cycles.samples=sh.get('samples',A.get('samples',32))
  from bpy_extras.object_utils import world_to_camera_view as w2c
  bpy.context.view_layer.update();rx,ry=sc.render.resolution_x,sc.render.resolution_y
  pts={'base':(0,0,lift),'btop':(0,0,SZ+lift),'ship':(0,0,(SZ+H)/2+lift+sh.get('ship_dz',0)*H),'nose':(0,0,H*0.97+lift+sh.get('ship_dz',0)*H),'arm':(TX*0.15,-(R+0.15),armz),'tower':(TX,-tw/2,TH*0.8)}
  anc={k:[round(v.x,4),round(1-v.y,4),round(v.z,2)] for k,v in ((k,w2c(sc,cam,V(p))) for k,p in pts.items())}
  json.dump(anc,open(A['out']+sh['id']+'.json','w'))
  sc.render.filepath=A['out']+sh['id']+'.png';bpy.ops.render.render(write_still=True)
  print('DONE',sh['id'],flush=True)
