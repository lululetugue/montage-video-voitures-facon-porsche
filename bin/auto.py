# LE DOSSIER, format « fiche voiture » (type Porsche) : une voiture articulée (capot, portes, roues) + un moteur séparé.
# usage : PART=0/2 python3 auto.py job.json ; job = {cfg, out, shots:[{id,n,cam,look,lens,road,hood,dl,dr,wh,steer,car:{loc,rot},eng:{loc,rot,sc}|absent,nocar,gl}]}
import bpy,sys,math,mathutils,json,os,time,bmesh
V=mathutils.Vector;R=math.radians;BASE=os.environ.get('LD_BASE','/root/le-dossier')
J=json.load(open(sys.argv[-1]));C=json.load(open(J['cfg']));os.makedirs(J['out'],exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def emp(n,l=(0,0,0),p=None):
  o=bpy.data.objects.new(n,None);sc.collection.objects.link(o);o.location=l;o.parent=p;return o
def load(m):
  old=set(sc.objects);bpy.ops.import_scene.gltf(filepath=BASE+'/models/'+m+'/model.glb');bpy.context.view_layer.update()
  new=[x for x in sc.objects if x not in old];ms=[x for x in new if x.type=='MESH']
  for x in ms:
    if x.data.users>1: x.data=x.data.copy()
    M=x.matrix_world.copy();x.parent=None;x.data.transform(M);x.matrix_world=mathutils.Matrix()
  for x in new:
    if x.type!='MESH': bpy.data.objects.remove(x)
  return ms
def bb(x):
  c=[v.co for v in x.data.vertices];return [min(p[i] for p in c) for i in range(3)],[max(p[i] for p in c) for i in range(3)]
def pbr(m,c=None,r=None,me=None,coat=0,em=0,tr=0):
  m.use_nodes=True;nt=m.node_tree;b=nt.nodes.get('Principled BSDF')
  if b is None: nt.nodes.clear();b=nt.nodes.new('ShaderNodeBsdfPrincipled');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(b.outputs[0],o.inputs[0])
  def s(k,v):
    for l in list(b.inputs[k].links): nt.links.remove(l)
    b.inputs[k].default_value=v
  if c is not None: s('Base Color',(*c,1))
  if r is not None: s('Roughness',r)
  if me is not None: s('Metallic',me)
  if coat: s('Coat Weight',1.);s('Coat Roughness',.03)
  if em: s('Emission Color',(*c,1));s('Emission Strength',em)
  s('Alpha',1.)
def glass(m,tint,k):  # vitre rapide : transparent teinté + reflet
  m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes.new;t=N('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*tint,1);g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.02;f=N('ShaderNodeFresnel');f.inputs[0].default_value=k;x=N('ShaderNodeMixShader');o=N('ShaderNodeOutputMaterial')
  nt.links.new(f.outputs[0],x.inputs[0]);nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0])
# --- voiture
car=emp('car');body=emp('body',p=car);S=C['scale']
ms=load(C['model'])
for x in list(ms):
  mn=[m.name for m in x.data.materials if m]
  if x.name in C.get('rm',[]) or any(k in C.get('rm_mat',[]) for k in mn): ms.remove(x);bpy.data.objects.remove(x)
join=[x for x in ms if x.name in C['join']]
if len(join)>1:
  bpy.ops.object.select_all(action='DESELECT')
  for x in join: x.select_set(True)
  bpy.context.view_layer.objects.active=join[0];bpy.ops.object.join();ms=[x for x in ms if x not in join[1:]]
for nm in C.get('ouvre',{}).get('objs',[]):  # faces de l'habitacle dans l'ouverture de porte -> suivent la porte
  x=bpy.data.objects.get(nm);z=C['ouvre']['box']
  if x is None: continue
  bm=bmesh.new();bm.from_mesh(x.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.faces.ensure_lookup_table()
  fs=[f for f in bm.faces if abs(f.calc_center_median().x)>z[0] and z[1]<f.calc_center_median().y<z[2] and z[3]<f.calc_center_median().z<z[4]]
  bmesh.ops.split(bm,geom=fs) if fs else 0;bm.to_mesh(x.data);bm.free()
parts=[]
for x in ms:
  if C.get('pre'): parts.append(x);continue  # normales d'origine gardées (sinon reflets ondulés)
  bm=bmesh.new();bm.from_mesh(x.data);(x.name in C.get('ouvre',{}).get('objs',[])) or bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(x.data);bm.free()
  if C.get('pre') or x.name in C.get('keep',[]): parts.append(x);continue
  before=set(sc.objects);bpy.ops.object.select_all(action='DESELECT');x.select_set(True);bpy.context.view_layer.objects.active=x
  bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
  parts+=[x]+[y for y in sc.objects if y not in before]
piv={k:emp(k,v,body) for k,v in C['pivots'].items()};wh={k:emp(k,v,body) for k,v in C['wheels'].items()};hub={k:emp('h'+k,v,body) for k,v in C['wheels'].items()};G={k:[] for k in list(piv)+list(wh)+['h'+q for q in wh]+['body']}
ins=lambda b,z:all(b[0][i]>=z[i] and b[1][i]<=z[i+3] for i in range(3))
for x in parts:
  b=bb(x);k='body'
  if C.get('pre'): q=x.name.split('_')[0];G[q if q in G else 'body'].append(x);continue
  for n,zs in C['zones'].items():
    if any(ins(b,z) for z in zs): k=n;break
  if k in wh:  # etriers : excentres -> moyeu fixe (braque sans tourner)
    w_=C['wheels'][k];dy_=(b[0][1]+b[1][1])/2-w_[1];dz_=(b[0][2]+b[1][2])/2-w_[2]
    if J.get('dbg') or 1: print('ROUE',k,x.name,round(dy_,3),round(dz_,3),[round(b[1][i]-b[0][i],3) for i in range(3)])
    if math.hypot(dy_,dz_)>.03: k='h'+k
  G[k].append(x)
for k,L in G.items():
  if not L: continue
  bpy.ops.object.select_all(action='DESELECT')
  for x in L: x.select_set(True)
  bpy.context.view_layer.objects.active=L[0]
  if len(L)>1: bpy.ops.object.join()
  o=bpy.context.view_layer.objects.active;p=body if k=='body' else (piv.get(k) or wh.get(k) or hub.get(k[1:]));o.parent=p
  if k!='body': o.data.transform(mathutils.Matrix.Translation(-V(p.location)))  # origine AU PIVOT : sinon le flou de mouvement decentre les roues
  o.location=(0,0,0)
  if J.get('dbg'): print('GRP',k,len(L),bb(o))
  for f in o.data.polygons: f.use_smooth=True
for m in bpy.data.materials:
  for k,d in C['mats'].items():
    if m.name==k or (k.endswith('*') and m.name.startswith(k[:-1])):
      if 'glass' in d and J.get('vitres_baissees') and m.name.startswith('windows'):
        m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();tb=nt.nodes.new('ShaderNodeBsdfTransparent');ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(tb.outputs[0],ou.inputs[0])
      elif 'glass' in d: glass(m,d['glass'],d.get('k',1.45))
      else: pbr(m,d.get('c'),d.get('r'),d.get('m'),d.get('coat',0),d.get('e',0))
      break
def txt(s):  # texte 3D : 'txt:POWER'
  bpy.ops.object.text_add();o=bpy.context.active_object;o.data.body=s;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.02;o.data.size=1;bpy.ops.object.convert(target='MESH')
def prim(ty,lo,di,co,ru,p,em=0,me=0,rot=(0,0,0)):
  dict(box=lambda:bpy.ops.mesh.primitive_cube_add(size=1),cyl=lambda:bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=64)).get(ty,lambda:txt(ty[4:]))()
  a=bpy.context.active_object;a.location=lo;a.scale=di;a.rotation_euler=[R(q) for q in rot];a.parent=p;m=bpy.data.materials.new('p');pbr(m,co,ru,me,em=em);a.data.materials.append(m);return a
for d in C.get('prims',[]): prim(d[0],d[1],d[2],d[3],d[4],body,d[5] if len(d)>5 else 0,0,d[6] if len(d)>6 else (0,0,0))
body.scale=(S,S,S);body.rotation_euler=(0,0,R(C['yaw']));body.location=C.get('off',[0,0,0])
# --- rivale (voiture d'un bloc) : J['rival']={model,len,yaw}
riv=emp('riv');RW=[]
if J.get('rival'):
  RV=J['rival'];rr=emp('rr',p=riv);L_=load(RV['model'])
  ds_=sorted(max(x.dimensions) for x in L_)
  L_=[x for x in L_ if not (max(x.dimensions)>3*ds_[int(len(ds_)*.9)] and (bpy.data.objects.remove(x) or 1))]
  P_=[bb(x) for x in L_];m0=[min(b[0][i] for b in P_) for i in range(3)];m1=[max(b[1][i] for b in P_) for i in range(3)]
  k_=RV.get('len',4.7)/max(m1[0]-m0[0],m1[1]-m0[1]);ro=emp('ro',[-(m0[0]+m1[0])/2,-(m0[1]+m1[1])/2,-m0[2]],rr);rr.scale=[k_]*3;rr.rotation_euler=(0,0,R(RV.get('yaw',90)))
  for x in L_:
    x.parent=ro
    if x.name.startswith('rou_'):  # roues de la rivale : origine au centre pour tourner
      b=bb(x);q=V([(b[0][i]+b[1][i])/2 for i in range(3)]);x.data.transform(mathutils.Matrix.Translation(-q));x.location=q;RW.append(x)
  print('RIV',m0,m1,sorted({m.name for x in L_ for m in x.data.materials if m})[:40])
if J.get('phares'):  # rivale au loin : deux phares + halo rouge
  for y_ in(-.62,.62):
    prim('box',(0,y_,.62),(.05,.34,.10),(1,.96,.9),.4,riv,60)
  prim('box',(-.2,0,.55),(.3,1.7,.62),(.10,.003,.003),.25,riv,0,.4)
# --- moteur
eng=emp('eng');E=C['engine'];er=emp('er',p=eng);em_=load(E['model'])
P=[bb(x) for x in em_];mn=[min(b[0][i] for b in P) for i in range(3)];mx=[max(b[1][i] for b in P) for i in range(3)]
c0=[(a+b)/2 for a,b in zip(mn,mx)];eo=emp('eo',[-q for q in c0],er)
for x in em_:
  x.parent=eo
  for f in x.data.polygons: f.use_smooth=True
CU=[x for x in em_ if x.name.startswith('cut')];CC=V((0,.18,.07))
# MOTEUR ANIME : pieces pis/bie/feu 0-5 + vil
MO={x.name.split('.')[0]:x for x in em_ if x.name[:3] in('pis','bie','feu','vil')};YC=[(k-2.5)*.091 for k in range(6)];PHV=[0,240,120,120,240,0];ORDRE=[0,480,240,600,120,360];V10='pis9' in MO
if MO:
  for m in bpy.data.materials:
    if m.name=='m_verre': glass(m,(.90,.94,.97),1.25 if not V10 else 1.1)
    if m.name=='m_feu': pbr(m,(1,.24,.05),.5,0,em=22)
V10=len([q for q in MO if q[:3]=='pis'])==10;PH10=[-45-144*q for q in(0,2,3,4,1)]
def moteur10(a):  # V10 à 90°, manetons partagés, ordre 1-6-5-10-2-7-3-8-4-9
  for k in range(10):
    p=k%5;s=-1 if k<5 else 1;b=R(45*s);t=R(a+PH10[p]);y=(p-2)*.098+s*.0085;x,z=.0376*math.sin(t-b),.0376*math.cos(t-b);h=math.sqrt(.1405**2-x*x)
    o=MO['pis%d'%k];o.location=((z+h)*math.sin(b),y,(z+h)*math.cos(b));o.rotation_euler=(0,b,0)
    q=MO['bie%d'%k];q.location=(.0376*math.sin(t),y,.0376*math.cos(t));q.rotation_euler=(0,b+math.atan2(-x,h),0)
    f=(a-144*(0,2,3,4,1)[p]-(90 if k>4 else 0))%720;g=max(0,1-f/85.) if f<85 else 0.0;w=z+h+.032+.010*g
    o=MO['feu%d'%k];o.location=(w*math.sin(b),y,w*math.cos(b));o.rotation_euler=(0,b,0);o.scale=(max(.001,g**.3),max(.001,g**.3),max(.001,.4+g));o.hide_render=g<=.02 or not eng.get('on',1)
  MO['vil'].rotation_euler=(0,R(a),0)
def moteur(a):
  if V10: return moteur10(a)
  for k in range(NC):
    t=R(a+PHV[k]);x,z=.0455*math.sin(t),.0455*math.cos(t);h=math.sqrt(.139**2-x*x);MO['pis%d'%k].location=(0,YC[k],z+h)
    b=MO['bie%d'%k];b.location=(x,YC[k],z);b.rotation_euler=(0,math.atan2(-x,h),0);f=(a+PHV[k]-ORDRE_[k])%720;q=max(0,1-f/85.) if f<85 else 0.0
    o=MO['feu%d'%k];o.location=(0,YC[k],z+h+.032+.012*q);o.scale=(max(.001,q**.3),max(.001,q**.3),max(.001,.4+q));o.hide_render=q<=.02 or not eng.get('on',1)
  MO['vil'].rotation_euler=(0,R(a),0)
NC=len([q for q in MO if q[:3]=='pis']) or 6
if NC==4: YC=[(k-1.5)*.091 for k in range(4)];PHV=[0,180,180,0];ORDRE=[0,540,180,360]  # 1-3-4-2
ORDRE_=[(PHV[k]+d)%720 for k,d in enumerate(ORDRE)]
ORDRE_=[o-(o%360) for o in ORDRE_]
er.scale=[E['scale']]*3;er.rotation_euler=[R(q) for q in E['rot']]
HZ=(mx[2]-mn[2])/2*E['scale'];print('ENG',mn,mx,HZ)
if J.get('eng_sol'):
  for s_ in J['shots']:
    for k_ in ([] if 'eng' not in s_ else [s_['eng']['loc']]):
      for q_ in k_: q_[1][2]+=HZ-J['eng_sol']
# --- studio
bpy.ops.mesh.primitive_plane_add(size=600);fl=bpy.data.materials.new('sol');pbr(fl,(.010,.010,.012),J.get('floor_r',.22));bpy.context.active_object.data.materials.append(fl)
road=emp('road')
if J.get('road'):
  for yy in J['road']:
    for k in range(-16,17):
      prim('box',(k*9,yy,.004),(3.2,.13,.006),(.9,.9,.9),.6,road,.25)
  for k in range(-40,41): prim('box',(k*3.6,J.get('mur',5.2),.35),(1.6,.05,.05),(1,.03,.02),.5,road,5)
PR={}
for k_,L in J.get('props',{}).items():
  PR[k_]=emp('pr_'+k_)
  for d in L: prim(d[0],d[1],d[2],d[3],d[4],PR[k_],d[5] if len(d)>5 else 0,0,d[6] if len(d)>6 else (0,0,0))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.006,.005,.006,1)
rig=emp('rig')
def area(loc,at,col,en,sx,sy):
  L=bpy.data.lights.new('a','AREA');L.shape='RECTANGLE';L.color=col;L.energy=en*(J.get('red',1) if col[1]<.2 else 1);L.size=sx;L.size_y=sy;o=bpy.data.objects.new('a',L);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.parent=rig;return L
k=J.get('light',1)
IL=bpy.data.lights.new('int','POINT');IL.color=(1,.93,.85);IL.energy=J.get('int',9);IL.shadow_soft_size=.15;io=bpy.data.objects.new('int',IL);sc.collection.objects.link(io);io.location=(-.1,0,1.0);io.parent=car;io.visible_camera=False;io.visible_glossy=False
area((0,-2.6,4.6),(0,-.6,.6),(1,.97,.94),330*k,7,1.0);area((0,2.4,4.8),(0,.6,.8),(1,.97,.94),230*k,7,.8)   # bandes au plafond
area((7,-5,2.4),(0,0,.7),(1,.97,.95),260*k,3,2);area((-7,-5.5,2.2),(0,0,.7),(1,.95,.93),170*k,3,2)
area((-6,6,3),(0,0,.6),(1,.04,.025),750*k,5,3);area((7,6,3),(0,0,.6),(1,.04,.025),650*k,5,3);area((0,8,1.2),(0,0,.6),(1,.05,.03),260*k,10,1)
el=area((0,-1.5,3.2),(0,0,.9),(1,.98,.95),0,1.6,1.2)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.clip_end=800;cam.data.clip_start=.02
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=True;sc.cycles.denoising_use_gpu=False;sc.cycles.denoising_quality=J.get('dq','FAST');sc.cycles.denoising_prefilter=J.get('dp','FAST');sc.cycles.max_bounces=J.get('bounces',4);sc.cycles.transparent_max_bounces=12;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;sc.cycles.sample_clamp_indirect=4
if J.get('gpu'):
  p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices()
  for d in p.devices: d.use=d.type=='OPTIX'
  if not any(d.use for d in p.devices): sys.exit('PAS DE GPU OPTIX')
  sc.cycles.device='GPU';sc.cycles.denoising_use_gpu=True
sc.render.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy';sc.view_settings.exposure=J.get('exp',0)
if J.get('threads'): sc.render.threads_mode='FIXED';sc.render.threads=J['threads']
sc.render.resolution_x,sc.render.resolution_y=J.get('rx',720),J.get('ry',1280);sc.cycles.samples=J.get('samples',14)
def ev(K,u):
  if not (isinstance(K,list) and K and isinstance(K[0],list)): return K
  if u<=K[0][0]: return K[0][1]
  for (a,x),(b,y) in zip(K,K[1:]):
    if u<=b:
      f=(u-a)/(b-a);f=f*f*(3-2*f);return [p+(q-p)*f for p,q in zip(x,y)] if isinstance(x,list) else x+(y-x)*f
  return K[-1][1]
WR=C['wheel_r']
def pose(sh,u,n):
  g=lambda k,d=0:ev(sh.get(k,d),u)
  car.location=ev(sh.get('car',{}).get('loc',[0,0,0]),u);car.rotation_euler=[R(a) for a in ev(sh.get('car',{}).get('rot',[0,0,0]),u)]
  piv['hood'].rotation_euler=(R(C['sens']['hood']*g('hood')),0,0);piv['dl'].rotation_euler=(0,0,R(C['sens']['dl']*g('dl')));piv['dr'].rotation_euler=(0,0,R(C['sens']['dr']*g('dr')))
  d=g('road') if not isinstance(sh.get('road',0),(int,float)) else sh.get('road',0)*u
  a=(d+(car.location[0] if sh.get('roll',1) else 0))/WR
  for k,o in hub.items(): o.rotation_euler=(0,0,R(g('steer')) if k[0]=='f' else 0)
  for k,o in wh.items(): o.rotation_mode='ZXY';o.rotation_euler=(a*C['sens']['wh'],0,R(g('steer')) if k[0]=='f' else 0)
  road.location=(-(d%9),0,0)
  rv=sh.get('riv')
  if rv: riv.location=ev(rv['loc'],u);riv.rotation_euler=[R(q) for q in ev(rv.get('rot',[0,0,0]),u)]
  for o in RW: o.rotation_euler=((d+riv.location[0])/.322,0,0)
  e=sh.get('eng')
  if e: eng.location=ev(e['loc'],u);eng.rotation_euler=[R(q) for q in ev(e.get('rot',[0,0,0]),u)];q=ev(e.get('sc',1),u);eng.scale=(q,q,q)
  if e and MO: moteur(ev(e.get('vil',0),u))
  if 'mot' in piv: piv['mot'].location=V(C['pivots']['mot'])+V((0,0,g('mot')))
  ct=ev(sh.get('cut',[0,0,0]),u)  # morceau scié : avance, chute, bascule
  for o in CU:
    q=mathutils.Matrix.Rotation(R(ct[2]),4,'X');z=CC+V((0,ct[0],ct[1]));o.matrix_basis=mathutils.Matrix.Translation(z)@q@mathutils.Matrix.Translation(-CC)
  for k_,K in sh.get('pl',{}).items(): PR[k_].location=ev(K,u)
  c=V(ev(sh['cam'],u));l=V(ev(sh['look'],u));cam.location=c;cam.data.dof.use_dof=bool(J.get('fstop'));cam.data.dof.aperture_fstop=J.get('fstop',4) or 4;cam.data.dof.focus_distance=max(.3,(l-c).length-sh.get('fd',.9));cam.data.lens=ev(sh.get('lens',35),u);cam.rotation_euler=(l-c).to_track_quat('-Z','Y').to_euler();rig.location=ev(sh.get('rig',[0,0,0]),u);el.energy=g('el',0);IL.energy=g('int',J.get('int',9));io.location=sh.get('ip',(-.1,0,1.0))
PK,PN=[int(x) for x in os.environ.get('PART','0/1').split('/')];cnt=0;F=J.get('only')
for sh in J['shots']:
  n=sh['n']
  for root,on in((car,not sh.get('nocar')),(eng,'eng' in sh),(riv,'riv' in sh)):
    root['on']=int(bool(on))
    for c in root.children_recursive: c.hide_render=not on or c.name.startswith('int') and not sh.get('int',1)
  for c in piv['hood'].children_recursive: c.hide_render=bool(sh.get('nocar') or sh.get('nohood'))
  sc.render.use_motion_blur=bool(sh.get('mb'));sc.render.motion_blur_shutter=.5
  for i in (range(n) if not F else [int(f*(n-1)) for f in F]):
    fp=J['out']+'%s_%04d'%(sh['id'],i+1);cnt+=1
    if cnt%PN!=PK or (J.get('resume') and os.path.exists(fp+'.ok')): continue
    if sh.get('mb'):  # flou réel : deux clés autour de l'image
      for fr,uu in((0,(i-.5)/(n-1)),(1,i/(n-1)),(2,(i+.5)/(n-1))):
        pose(sh,min(1,max(0,uu)),n)
        for o in [car,road,cam,*wh.values(),*hub.values(),riv,*RW]:
          o.keyframe_insert('location',frame=fr);o.keyframe_insert('rotation_euler',frame=fr)
      sc.frame_set(1)
    else:
      for o in [car,road,cam,*wh.values(),*hub.values(),riv,*RW]:
        if o.animation_data: o.animation_data_clear()
      pose(sh,i/max(1,n-1),n)
    uu=i/max(1,n-1)
    for k_,o in PR.items():
      z=sh.get('props',{}).get(k_)
      for c in o.children: c.hide_render=not(z and z[0]<=uu<z[1])
    t0=time.time();sc.render.filepath=fp+'.png';bpy.ops.render.render(write_still=True)
    if not F: open(fp+'.ok','w').close()
    print(round(time.time()-t0,1),'DONE',os.path.basename(fp),flush=True)
