# LE DOSSIER : scène à plusieurs engins qui bougent séparément (course, comparaison, catapultage). usage : python3 multi.py job.json
import time,bpy,sys,math,mathutils,json,os
V=mathutils.Vector
J=json.load(open(sys.argv[-1]));os.makedirs(J['out'],exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;O={}
for o in J['objs']:
  if o.get('prim'):  # primitives : prim=[[type,loc,dims,rot°,couleur,rugosité,émission],...]
    p=bpy.data.objects.new(o['id'],None);sc.collection.objects.link(p);O[o['id']]=p
    for ty,lo,di,ro_,co,ru,em,*tx in o['prim']:
      if ty=='txt':  # texte 3D : dernier champ = texte, di[0] = hauteur
        cu=bpy.data.curves.new('t','FONT');cu.body=tx[0];cu.font=bpy.data.fonts.load('/root/le-dossier/assets/Anton-Regular.ttf',check_existing=True);cu.size=di[0];cu.extrude=.02;cu.align_x='CENTER';cu.align_y='CENTER';a=bpy.data.objects.new('t',cu);sc.collection.objects.link(a);a.location=lo;a.rotation_euler=[math.radians(q) for q in ro_];a.parent=p;m=bpy.data.materials.new('p');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*co,1);b.inputs['Emission Color'].default_value=(*co,1);b.inputs['Emission Strength'].default_value=em;cu.materials.append(m);continue
      dict(box=lambda:bpy.ops.mesh.primitive_cube_add(size=1),cyl=lambda:bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=48),sph=lambda:bpy.ops.mesh.primitive_uv_sphere_add(radius=.5,segments=32,ring_count=16),tor=lambda:bpy.ops.mesh.primitive_torus_add(major_radius=.5,minor_radius=.09))[ty]()
      a=bpy.context.active_object;a.location=lo;a.scale=di;a.rotation_euler=[math.radians(q) for q in ro_];a.parent=p;m=bpy.data.materials.new('p');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*co,1);b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=.6 if ru<.35 else 0
      if ty!='box': bpy.ops.object.shade_smooth()
      if em: b.inputs['Emission Color'].default_value=(*co,1);b.inputs['Emission Strength'].default_value=em
      a.data.materials.append(m)
    continue
  old=set(sc.objects);bpy.ops.import_scene.gltf(filepath='/root/le-dossier/models/'+o['model']+'/model.glb');bpy.context.view_layer.update()
  new=[x for x in sc.objects if x not in old]
  for w in o.get('rm',[]):
    for x in [x for x in new if x.type=='MESH' and w in x.name]: new.remove(x);bpy.data.objects.remove(x)
  if o.get('maxdim'):
    for x in [x for x in new if x.type=='MESH' and max(x.dimensions)>o['maxdim']]: new.remove(x);bpy.data.objects.remove(x)
  if o.get('col'):
    m0=bpy.data.materials.new('c');m0.use_nodes=True;p0=m0.node_tree.nodes['Principled BSDF'];p0.inputs['Base Color'].default_value=(*o['col'],1);p0.inputs['Roughness'].default_value=.45
    for x in new:
      if x.type=='MESH': x.data.materials.clear();x.data.materials.append(m0)
  for w,c in o.get('paint',[]):  # repeint les matériaux dont le nom contient w
    for x in new:
      for m in (x.data.materials if x.type=='MESH' else []):
        if m and w in m.name and m.use_nodes and m.node_tree.nodes.get('Principled BSDF'):
          b=m.node_tree.nodes['Principled BSDF']
          for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
          b.inputs['Base Color'].default_value=(*c,1)
  ps=[x.matrix_world@V(c) for x in new if x.type=='MESH' for c in x.bound_box]
  mn=[min(p[i] for p in ps) for i in range(3)];mx=[max(p[i] for p in ps) for i in range(3)];s=o['len']/max(mx[i]-mn[i] for i in range(3))
  ms=[x for x in new if x.type=='MESH']
  if len(ms)>1 and not o.get('nojoin') and not o.get('expl'):
    for x in ms:
      if x.data.users>1: x.data=x.data.copy()
      M=x.matrix_world.copy();x.parent=None;x.matrix_world=M
    bpy.ops.object.select_all(action='DESELECT')
    for x in ms: x.select_set(True)
    bpy.context.view_layer.objects.active=ms[0];bpy.ops.object.join();k0=bpy.context.view_layer.objects.active
    for x in [x for x in sc.objects if x not in old and x is not k0]: bpy.data.objects.remove(x)
    new=[k0]
  if o.get('expl'):  # pièces séparées : s'écartent du centre (clé 'ex' dans les plans)
    for x in ms:
      if x.data.users>1: x.data=x.data.copy()
      M=x.matrix_world.copy();x.parent=None;x.matrix_world=M
    for x in [x for x in sc.objects if x not in old and x.type!='MESH']: bpy.data.objects.remove(x)
    new=ms;C=V([(mn[i]+mx[i])/2 for i in range(3)])
    for x in ms:
      c=sum((x.matrix_world@V(q) for q in x.bound_box),V())/8-C;x['b']=list(x.location);x['d']=[c[0]*1.2,c[1]*.75,abs(c[2])*1.5+(mx[2]-mn[2])*(.25+.5*(ms.index(x)%3))]
  print('DIM',o['id'],[round((mx[i]-mn[i])*s,2) for i in range(3)],round(s,4))
  r=bpy.data.objects.new(o['id']+'_r',None);sc.collection.objects.link(r)
  for x in new:
    if x.parent is None: x.parent=r
  if o.get('half'):  # ne garde que l'avant (axe long du modèle)
    import bmesh
    ax=max(range(3),key=lambda i:mx[i]-mn[i]);mid=(mn[ax]+mx[ax])/2
    for x in [x for x in new if x.type=='MESH']:
      bm=bmesh.new();bm.from_mesh(x.data);bm.transform(x.matrix_world);no=[0,0,0];no[ax]=1.;co=[0,0,0];co[ax]=mid
      g=list(bm.verts)+list(bm.edges)+list(bm.faces);bmesh.ops.bisect_plane(bm,geom=g,plane_co=co,plane_no=no,clear_outer=o['half']>0,clear_inner=o['half']<0);bm.transform(x.matrix_world.inverted());bm.to_mesh(x.data);bm.free()
  p=bpy.data.objects.new(o['id'],None);sc.collection.objects.link(p);y=bpy.data.objects.new(o['id']+'_y',None);sc.collection.objects.link(y)
  r.parent=y;y.parent=p;r.scale=(s,s,s);r.location=(-(mn[0]+mx[0])/2*s,-(mn[1]+mx[1])/2*s,-mn[2]*s);y.rotation_euler=(0,0,math.radians(o.get('yaw',0)));O[o['id']]=p
for o in J['objs']:  # cut : retire les morceaux (îlots) dont le pied est dans la boîte [x0,y0,x1,y1,hauteur mini] (repère engin, posé à 0)
  if not o.get('cut'): continue
  import bmesh
  bpy.context.view_layer.update()
  for x in [x for x in O[o['id']].children_recursive if x.type=='MESH']:
    bm=bmesh.new();bm.from_mesh(x.data);M=x.matrix_world;seen=set();dl=[]
    for v0 in bm.verts:
      if v0 in seen: continue
      st=[v0];seen.add(v0);I=[]
      while st:
        v=st.pop();I.append(v)
        for e in v.link_edges:
          w=e.other_vert(v)
          if w not in seen: seen.add(w);st.append(w)
      P=[M@v.co for v in I];a=[min(p[i] for p in P) for i in range(3)];b=[max(p[i] for p in P) for i in range(3)]
      for q in o['cut']:
        if a[0]>=q[0] and a[1]>=q[1] and b[0]<=q[2] and b[1]<=q[3] and b[2]>q[4]: dl+=I;print('CUT',o['id'],[round(z,2) for z in a+b],len(I))
    if not o.get('cutdry'): bmesh.ops.delete(bm,geom=list(set(dl)),context='VERTS');bm.to_mesh(x.data)
    bm.free()
def mat(n,c,r,e=0):
  m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Specular IOR Level'].default_value=.22
  if e: p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=e
  return m
bpy.ops.mesh.primitive_plane_add(size=900);bpy.context.active_object.data.materials.append(mat('sol',J.get('floor',[.006,.006,.007]),J.get('floor_rough',.35)))
road=bpy.data.objects.new('road',None);sc.collection.objects.link(road);G=J.get('dash',14)
if J.get('road'):
  w=mat('blanc',(1,1,1),.6,.35);rd=mat('rouge',(1,.02,.02),.6,1.6)
  for k in range(-14,15):
    for yy,m,l in [(q,w,4.5) for q in J['road']]+[(q,rd,1.2) for q in J.get('posts',[])]:
      bpy.ops.mesh.primitive_plane_add(size=1,location=(k*G,yy,.02));a=bpy.context.active_object;a.scale=(l,.16,1);a.data.materials.append(m);a.parent=road
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(*J.get('world',[.004,.003,.004]),1)
rig=bpy.data.objects.new('rig',None);sc.collection.objects.link(rig);k=J.get('ls',1)
for loc,col,en,sz in [((-7,8,6),(1,.05,.03),3000,7),((8,8,4),(1,.05,.03),2400,7),((4,-9,9),(1,.97,.95),1500*J.get('white',1),9),((-6,-8,5),(1,.97,.95),500*J.get('white',1),7)]:
  L=bpy.data.lights.new('a','AREA');L.color=col;L.energy=en*k*k;L.size=sz*k;o=bpy.data.objects.new('a',L);sc.collection.objects.link(o);o.location=[c*k for c in loc];o.visible_camera=False;o.visible_glossy=True
  o.rotation_euler=(V((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler();o.parent=rig
if J.get('under'):  # lumière du sol vers le haut (dessous d'un engin en vol)
  L=bpy.data.lights.new('u','AREA');L.color=(1,.9,.88);L.energy=J['under'];L.size=7;o=bpy.data.objects.new('u',L);sc.collection.objects.link(o);o.location=(0,-2.5,.05);o.rotation_euler=(math.pi+.25,0,0);o.visible_camera=False;o.parent=rig
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.clip_end=2000
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=J.get('dn',True);sc.cycles.denoising_use_gpu=False;sc.cycles.denoising_quality=J.get('dq','BALANCED');sc.cycles.max_bounces=3;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast'
if J.get('threads'): sc.render.threads_mode='FIXED';sc.render.threads=J['threads']
def ev(K,u):  # K = valeur fixe ou [[t,val],...] ; interpolation lissée entre clés
  if not (isinstance(K,list) and K and isinstance(K[0],list)): return K
  if u<=K[0][0]: return K[0][1]
  for (a,x),(b,y) in zip(K,K[1:]):
    if u<=b:
      f=(u-a)/(b-a);f=f if J.get('lin') else f*f*(3-2*f)
      return [p+(q-p)*f for p,q in zip(x,y)] if isinstance(x,list) else x+(y-x)*f
  return K[-1][1]
F=J.get('only');PK,PN=[int(x) for x in os.environ.get('PART','0/1').split('/')];cnt=0
for sh in J['shots']:
  n=sh.get('n',1);big=n==1 and not F
  sc.cycles.samples=24 if big else J.get('samples',10);sc.render.resolution_x,sc.render.resolution_y=(1350,2400) if big else (J.get('rx',720),J.get('ry',1280))
  for i in (range(n) if not F else [int(f*(n-1)) for f in F]):
    fp=J['out']+'%s_%04d'%(sh['id'],i+1) if n>1 else J['out']+sh['id']
    cnt+=1
    if cnt%PN!=PK: continue
    if J.get('resume') and os.path.exists(fp+'.ok'): continue
    u=i/max(1,n-1)
    for q,p in O.items():
      d=sh.get('o',{}).get(q);on=d is not None
      for c in p.children_recursive: c.hide_render=not on
      if on: p.location=ev(d.get('loc',[0,0,0]),u);p.rotation_euler=[math.radians(a) for a in ev(d.get('rot',[0,0,0]),u)];p.scale=ev(d.get('sc',[1,1,1]),u)
      if on and 'ex' in d:
        k_=ev(d['ex'],u)
        for c in p.children_recursive:
          if 'b' in c: c.location=[a+b*k_ for a,b in zip(c['b'],c['d'])]
    road.location=(-(ev(sh.get('road',0),u) if not isinstance(sh.get('road'),(int,float)) else sh['road']*u)%G,0,0)
    c=V(ev(sh['cam'],u));l=V(ev(sh['look'],u));cam.location=c;cam.data.lens=ev(sh.get('lens',32),u);cam.rotation_euler=(l-c).to_track_quat('-Z','Y').to_euler();rig.location=ev(sh.get('rig',[0,0,0]),u)
    t0=time.time();sc.render.filepath=fp+'.png';bpy.ops.render.render(write_still=True)
    if not F: open(fp+'.ok','w').close();
    print(round(time.time()-t0,1),'DONE',fp.split('/')[-1],flush=True)
