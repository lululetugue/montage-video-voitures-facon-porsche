# M3 CSL (niev, CC BY) : cm -> m, morceaux nommés par groupe (hood, dl, dr, roues, body)
import bpy,mathutils,os,bmesh
BASE=os.environ.get('LD_BASE','/root/le-dossier');M4=mathutils.Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=BASE+'/models/602369fdf95b4b70bc8e2485e4fdc8d3/model.glb');bpy.context.view_layer.update()
ms=[]
for x in list(sc.objects):
  if x.type!='MESH': continue
  if x.data.users>1: x.data=x.data.copy()
  M=x.matrix_world.copy();x.parent=None;x.data.transform(M4.Scale(.01,4)@M);x.matrix_world=M4();ms.append(x)
for x in list(sc.objects):
  if x.type!='MESH': bpy.data.objects.remove(x)
by={};BG=[]
for x in ms: by.setdefault(x.data.materials[0].name,[]).append(x)
W=dict(fl=(.75,-1.4705),fr=(-.75,-1.4705),rl=(.75,1.256),rr=(-.75,1.256));G={}
def add(k,x): G.setdefault((k,x.data.materials[0].name),[]).append(x)
def sel(L):
  bpy.ops.object.select_all(action='DESELECT')
  for y in L:y.select_set(True)
  bpy.context.view_layer.objects.active=L[0]
for mat,L in by.items():
  sel(L)
  if len(L)>1: bpy.ops.object.join()
  x=bpy.context.view_layer.objects.active;bm=bmesh.new();bm.from_mesh(x.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5)
  if mat=='doors':  # garniture : on coupe ce qui suit la porte
    for co in((0,-.60,0),(0,.50,0)): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=(0,1,0))
    f=[f for f in bm.faces if -.60<f.calc_center_median().y<.50 and f.calc_center_median().z>.27];bmesh.ops.split(bm,geom=f)
  if mat in('body','chrome','black','black_m','carbon'):  # baguettes qui traversent la porte : coupées aux joints
    bm.verts.index_update();vu=set()
    for v0 in bm.verts:
      if v0 in vu: continue
      pile=[v0];I=[];vu.add(v0)
      while pile:
        q=pile.pop();I.append(q)
        for e in q.link_edges:
          o=e.other_vert(q)
          if o not in vu: vu.add(o);pile.append(o)
      X=[abs(q.co.x) for q in I];Y=[q.co.y for q in I];Z=[q.co.z for q in I]
      if min(X)>.6 and min(Z)>.40 and max(Z)<.95 and max(Z)-min(Z)<.2 and max(Y)-min(Y)>.6 and min(Y)<.45 and max(Y)>-.75:
        print('BAGUETTE',mat,round(min(Y),2),round(max(Y),2),round(min(Z),2),round(max(Z),2));BG.extend(I)
    for co in((0,-.80,0),(0,.485,0)):
      vs=set(v for v in BG if v.is_valid);fs=[f for f in bm.faces if f.verts[0] in vs];es=list({e for f in fs for e in f.edges});vv=list({v for f in fs for v in f.verts})
      r=bmesh.ops.bisect_plane(bm,geom=vv+es+fs,plane_co=co,plane_no=(0,1,0));ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)];BG.extend(v for v in r['geom_cut'] if isinstance(v,bmesh.types.BMVert));bmesh.ops.split_edges(bm,edges=ed)
      BG.extend(v for v in bm.verts if v.is_valid and abs(v.co.y-co[1])<1e-5 and abs(v.co.x)>.6 and .4<v.co.z<.95)
    BG.clear()
  bm.to_mesh(x.data);bm.free();b0=set(sc.objects);sel([x]);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
  for y in [x]+[q for q in sc.objects if q not in b0]:
    c=[v.co for v in y.data.vertices]
    if not c: continue
    a=[min(p[i] for p in c) for i in range(3)];b=[max(p[i] for p in c) for i in range(3)];m=[(p+q)/2 for p,q in zip(a,b)];s=[q-p for p,q in zip(a,b)];k='body'
    w=min(W,key=lambda k:abs(W[k][0]-m[0])+abs(W[k][1]-m[1]))
    if min(abs(a[0]),abs(b[0]))>.60 and a[0]*b[0]>0 and a[1]>W[w][1]-.335 and b[1]<W[w][1]+.335 and b[2]<.655 and mat in('material_10','silver','logo','black','chrome','black_m','cent'):
      ex=((m[1]-W[w][1])**2+(m[2]-.3245)**2)**.5;k=('h' if ex>.05 and max(s)<.4 and mat!='logo' and s[1]>.05 else '')+w
    elif a[1]>-2.18 and b[1]<-.84 and a[2]>.49 and mat=='body' and s[0]>1.2: k='hood'
    elif b[1]<-2.0 and a[2]>.50 and max(abs(a[0]),abs(b[0]))<.30 and mat in('chrome','black','black_m','logo'): k='hood'
    elif mat=='logo' and a[2]>.68 and m[1]<-1.9: k='hood'
    elif a[0]*b[0]>0 and min(abs(a[0]),abs(b[0]))>.485 and a[1]>-.86 and b[1]<.575 and a[2]>.255 and not(mat=='body' and s[2]<.09 and s[1]>1.4) and mat not in('leather','material_10') : k='dl' if a[0]>0 else 'dr'
    if k=='body' and min(abs(a[0]),abs(b[0]))>.6 and a[0]*b[0]>0 and b[1]>-.8 and a[1]<.5 and mat in('chrome','silver','black','black_m','body'): print('PRES PORTE',mat,[round(q,2) for q in a],[round(q,2) for q in b])
    add(k,y)
for (k,mat),L in G.items():
  sel(L)
  if len(L)>1: bpy.ops.object.join()
  o=bpy.context.view_layer.objects.active;o.name=k+'_'+mat
  for f in o.data.polygons: f.use_smooth=True
  bm=bmesh.new();bm.from_mesh(o.data)
  for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>.6)
  bm.to_mesh(o.data);bm.free()
  c=[v.co for v in o.data.vertices];print('PIECE',o.name,len(L),[round(min(p[i] for p in c),2) for i in range(3)],[round(max(p[i] for p in c),2) for i in range(3)])
os.makedirs(BASE+'/models/csl',exist_ok=True);bpy.ops.object.select_all(action='SELECT');bpy.ops.export_scene.gltf(filepath=BASE+'/models/csl/model.glb',use_selection=True,export_format='GLB')
