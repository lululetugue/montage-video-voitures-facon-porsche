# BMW M5 E60 (tobsha.2011, CC BY) : échelle réelle 4,855 m, morceaux nommés par groupe (hood, dl, dr, roues, body)
import bpy,mathutils,os,bmesh
BASE=os.environ.get('LD_BASE','/root/le-dossier');M4=mathutils.Matrix;K=4.855/15.62
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=BASE+'/models/392389ddec344ea58427e327ffc9f97d/model.glb');bpy.context.view_layer.update()
ms=[]
for x in list(sc.objects):
  if x.type!='MESH': continue
  M=x.matrix_world.copy();x.data=x.data.copy();x.parent=None;x.data.transform(M4.Scale(K,4)@M4.Translation((0,0,3.0))@M);x.matrix_world=M4();ms.append(x)
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
W=dict(fl=(.86,-1.543),fr=(-.86,-1.543),rl=(.86,1.329),rr=(-.86,1.329));G={}
def sel(L):
  bpy.ops.object.select_all(action='DESELECT')
  for y in L:y.select_set(True)
  bpy.context.view_layer.objects.active=L[0]
for x in ms:
  mat=x.data.materials[0].name
  bm=bmesh.new();bm.from_mesh(x.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4)
  if mat in('material_1','material_27'):  # vitres latérales : coupées au montant central, l'avant suit la porte
    f=[f for f in bm.faces if abs(f.calc_center_median().x)>.58 and f.calc_center_median().z>.98 and -.82<f.calc_center_median().y<1.3]
    r=bmesh.ops.bisect_plane(bm,geom=f+list({e for q in f for e in q.edges})+list({v for q in f for v in q.verts}),plane_co=(0,.17,0),plane_no=(0,1,0));bmesh.ops.split_edges(bm,edges=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)])
  bm.to_mesh(x.data);bm.free()
  b0=set(sc.objects);sel([x]);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
  for y in [x]+[q for q in sc.objects if q not in b0]:
    c=[v.co for v in y.data.vertices]
    if not c: continue
    a=[min(p[i] for p in c) for i in range(3)];b=[max(p[i] for p in c) for i in range(3)];m=[(p+q)/2 for p,q in zip(a,b)];k='body'
    w=min(W,key=lambda q:abs(W[q][0]-m[0])+abs(W[q][1]-m[1]));cote=a[0]*b[0]>0 and min(abs(a[0]),abs(b[0]))>.55
    if cote and a[1]>W[w][1]-.37 and b[1]<W[w][1]+.37 and b[2]<.75: k=('h' if mat in('material_4','material_8') else '')+w
    elif a[1]>-2.40 and b[1]<-.85 and a[2]>.68 and b[2]<1.10 and b[0]-a[0]>1.3: k='hood'
    elif cote and a[1]>-1.0 and b[1]<.36 and a[2]>.28 and b[2]>.45 and b[1]-a[1]<1.4: k='dl' if a[0]>0 else 'dr'
    if len(c)>150 or k!='body': print('P',k,mat,len(c),[round(q,2) for q in a],[round(q,2) for q in b])
    G.setdefault((k,mat),[]).append(y)
for (k,mat),L in G.items():
  sel(L)
  if len(L)>1: bpy.ops.object.join()
  o=bpy.context.view_layer.objects.active;o.name=k+'_'+mat
  for f in o.data.polygons: f.use_smooth=True
  bm=bmesh.new();bm.from_mesh(o.data)
  for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>.6)
  bm.to_mesh(o.data);bm.free()
os.makedirs(BASE+'/models/m5',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/m5/model.glb',use_selection=True,export_format='GLB');print('M5 OK',sorted({k for k,_ in G}))
