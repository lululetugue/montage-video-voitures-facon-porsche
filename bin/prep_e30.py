# BMW M3 E30 (supercarmodels, CC BY) : 4,346 m, avant vers -y ; groupes hood, dl, dr, roues, mot (moteur d'origine dans la baie), body
import bpy,mathutils,os,bmesh,math
BASE=os.environ.get('LD_BASE','/root/le-dossier');M4=mathutils.Matrix;K=4.346/20.35
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=BASE+'/models/a87016d8b1314b0b817977de0645a55a/model.glb');bpy.context.view_layer.update()
T=M4.Rotation(math.pi,4,'Z')@M4.Scale(K,4)@M4.Translation((-16.912,-43.67,0));ms=[]
for x in list(sc.objects):
  if x.type!='MESH': continue
  M=x.matrix_world.copy();x.data=x.data.copy();x.parent=None;x.data.transform(T@M);x.matrix_world=M4();ms.append(x)
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
W=dict(fl=(.69,-1.405),fr=(-.69,-1.405),rl=(.71,1.185),rr=(-.71,1.185));G={}
RM={'Cupper1Mtl','Dashglass1Mtl','Hub1Mtl','Upperarm1Mtl','Upperarmb1Mtl','Springtop1Mtl','Interior040interior0251Mtl'}
def sel(L):
  bpy.ops.object.select_all(action='DESELECT')
  for y in L:y.select_set(True)
  bpy.context.view_layer.objects.active=L[0]
for x in ms:
  mat=x.data.materials[0].name
  if mat in RM: bpy.data.objects.remove(x);continue
  bm=bmesh.new();bm.from_mesh(x.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4);bm.to_mesh(x.data);bm.free()
  b0=set(sc.objects);sel([x]);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
  for y in [x]+[q for q in sc.objects if q not in b0]:
    c=[v.co for v in y.data.vertices]
    if not c: continue
    a=[min(p[i] for p in c) for i in range(3)];b=[max(p[i] for p in c) for i in range(3)];m=[(p+q)/2 for p,q in zip(a,b)];k='body'
    w=min(W,key=lambda q:abs(W[q][0]-m[0])+abs(W[q][1]-m[1]));cote=a[0]*b[0]>0 and min(abs(a[0]),abs(b[0]))>.5
    if cote and a[1]>W[w][1]-.34 and b[1]<W[w][1]+.34 and b[2]<.66 and abs(m[0])>.6:
      k=w if math.hypot(m[1]-W[w][1],m[2]-.32)<.03 or b[1]-a[1]<.12 and math.hypot(m[1]-W[w][1],m[2]-.32)<.24 and mat not in('Brakes1Mtl','Miscb1Mtl') else 'h'+w
    elif mat in('Bumprearok0011Mtl','Chassis0051Mtl') and a[1]>-2.12 and b[1]<-.85 and a[2]>.66 and b[0]-a[0]>1.2: k='hood'
    elif b[1]<-.86 and a[2]>.84 and mat!='Wipers1Mtl' and abs(m[0])<.64: k='hood'
    elif mat=='Logo1Mtl' and b[1]<-1.7 and a[2]>.68: k='hood'
    elif cote and a[1]>-.84 and b[1]<.47 and a[2]>.27: k='dl' if a[0]>0 else 'dr'
    elif mat.startswith('Engine100') and -1.75<m[1]<-.98 and .34<m[2]<.86 and abs(m[0])<.34 and b[1]-a[1]<.78 and a[2]>.2 and b[2]<.86: k='mot'
    if (len(c)>150 and k!='body') or (k in('hood',) ): print('P',k,mat,len(c),[round(q,2) for q in a],[round(q,2) for q in b])
    G.setdefault((k,mat),[]).append(y)
for (k,mat),L in G.items():
  sel(L)
  if len(L)>1: bpy.ops.object.join()
  o=bpy.context.view_layer.objects.active;o.name=k+'_'+mat
  for f in o.data.polygons: f.use_smooth=True
  bm=bmesh.new();bm.from_mesh(o.data)
  for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>.6)
  bm.to_mesh(o.data);bm.free()
os.makedirs(BASE+'/models/e30',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/e30/model.glb',use_selection=True,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=85);print('E30 OK',sorted({k for k,_ in G}))
