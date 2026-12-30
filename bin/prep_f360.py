# Ferrari 360 : carrosserie CC BY (bunnamchai.bu1) + peinture, vitres, feux, jantes et dessous ajoutés -> models/f360
import bpy,math,mathutils,os
V=mathutils.Vector;B='/root/le-dossier/models/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=B+'0b498beb338447e9aee41f8f22a3c516/model.glb')
o=[x for x in bpy.data.objects if x.type=='MESH'][0];M=o.matrix_world.copy();o.parent=None;o.data.transform(M);o.matrix_world=mathutils.Matrix()
o.data.transform(mathutils.Matrix.Translation((-1.017,0,0))@mathutils.Matrix.Scale(.001,4))
for x in list(bpy.data.objects):
  if x is not o: bpy.data.objects.remove(x)
def mat(n,c,r,me=0,coat=0,em=0):
  m=bpy.data.materials.new('fr_'+n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs
  b['Base Color'].default_value=(*c,1);b['Roughness'].default_value=r;b['Metallic'].default_value=me
  if coat: b['Coat Weight'].default_value=1;b['Coat Roughness'].default_value=.03
  if em: b['Emission Color'].default_value=(*c,1);b['Emission Strength'].default_value=em
  return m
P=dict(rouge=mat('rouge',(.62,.008,.006),.25,.1,1),vitre=mat('vitre',(.008,.008,.01),.04,0,1),phare=mat('phare',(.75,.77,.8),.08,.7,1,.25),feu=mat('feu',(1,.02,.01),.2,0,0,7),noir=mat('noir',(.012,.012,.013),.55),pneu=mat('pneu',(.014,.014,.015),.75),alu=mat('alu',(.55,.55,.57),.22,1),etrier=mat('etrier',(.7,.01,.01),.35),optique=mat('optique',(1,.96,.9),.3,0,0,12))
K=['rouge','vitre','phare','feu','noir']
o.data.materials.clear();[o.data.materials.append(P[k]) for k in K]
def dans(p,L):
  c=False;j=len(L)-1
  for i in range(len(L)):
    if (L[i][1]>p[1])!=(L[j][1]>p[1]) and p[0]<(L[j][0]-L[i][0])*(p[1]-L[i][1])/(L[j][1]-L[i][1])+L[i][0]: c=not c
    j=i
  return c
PORTE=[(487,277),(560,228),(640,185),(680,176),(740,175),(823,181),(813,259),(700,264)];CUST=[(838,182),(900,195),(955,212),(958,222),(935,240),(838,262)]
PARE=[(352,0),(360,100),(385,195),(420,238),(470,250),(480,248),(600,188),(625,168),(622,130),(615,0)];LUN=[(917,0),(918,80),(922,140),(950,163),(1050,171),(1150,160),(1180,148),(1195,100),(1205,0)]
PHA=[(92,170),(95,210),(130,245),(196,268),(198,240),(180,200),(150,165),(110,153)];CAL=[(110,-85),(130,-60),(240,-75),(245,-95),(235,-128),(150,-110)]
for f in o.data.polygons:
  c=f.center;n=f.normal;px=690+(c.y-2.237)*300;pz=310-(c.z-.52)*300;ax=abs(c.x)*300;f.use_smooth=True;k=0
  if abs(n.x)>.35 and ax>100 and (dans((px,pz),PORTE) or dans((px,pz),CUST)): k=1
  elif n.z>.15 and c.z>.6 and (dans((px,ax+.01),PARE) or dans((px,ax+.01),LUN)): k=1
  elif n.z>.1 and c.z>.3 and dans((px,ax),PHA): k=2
  elif c.y>4.0 and n.y>.25 and min(math.hypot(ax-217,(c.z-.58)*300),math.hypot(ax-157,(c.z-.58)*300))<24: k=3
  elif c.y<.6 and dans((ax,(c.z-.52)*300),CAL): k=4
  f.material_index=k
def pr(t,lo,di,m,rot=(0,0,0),nm='p'):
  dict(box=lambda:bpy.ops.mesh.primitive_cube_add(size=1),cyl=lambda:bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=72))[t]()
  a=bpy.context.active_object;a.scale=di;a.rotation_euler=[math.radians(q) for q in rot];a.location=lo;a.data.materials.append(P[m]);a.name=nm
  bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return a
pr('box',(0,2.33,.17),(1.35,3.9,.30),'noir');pr('box',(0,2.33,.05),(1.75,1.55,.08),'noir')
for s in(-1,1):
  for z_ in((.62,.52,.50),): pr('cyl',(s*z_[0],.50,.565),(.10,.10,.02),'optique',(62,0,0))
Z=.205;R_=.322
for q,(s,y,x,w) in dict(fl=(1,1.06,.835,.215),fr=(-1,1.06,.835,.215),rl=(1,3.617,.82,.265),rr=(-1,3.617,.82,.265)).items():
  L=[]
  bpy.ops.mesh.primitive_torus_add(major_radius=R_-.052,minor_radius=.052,major_segments=96,minor_segments=20);a=bpy.context.active_object;a.scale=(1,1,w/.104);a.data.materials.append(P['pneu']);bpy.ops.object.transform_apply(scale=True);L.append(a)
  bpy.ops.mesh.primitive_torus_add(major_radius=.236,minor_radius=.013,major_segments=96,minor_segments=12,location=(0,0,w*.40));a=bpy.context.active_object;a.data.materials.append(P['alu']);bpy.ops.object.transform_apply(location=True);L.append(a)
  bpy.ops.mesh.primitive_cylinder_add(radius=.238,depth=w*.8,end_fill_type='NOTHING',vertices=96);a=bpy.context.active_object;a.data.materials.append(P['noir']);L.append(a)
  L.append(pr('cyl',(0,0,-.02),(.32,.32,.02),'alu'));L.append(pr('cyl',(0,0,w*.33),(.12,.12,.05),'alu'))
  L.append(pr('cyl',(0,0,-w*.3),(.47,.47,.01),'noir'))
  for i in range(5):
    a=pr('box',(.145,0,w*.33),(.20,.052,.026),'alu')
    for v in a.data.vertices:
      if v.co.x<.1: v.co.y*=.72
    a.data.transform(mathutils.Matrix.Rotation(math.radians(72*i),4,'Z'));L.append(a)
  bpy.ops.object.select_all(action='DESELECT');[a.select_set(True) for a in L];bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();a=bpy.context.active_object
  for f in a.data.polygons: f.use_smooth=len(f.vertices)==4 and f.area<.002
  a.data.transform(mathutils.Matrix.Translation((s*x,y,Z))@mathutils.Matrix.Rotation(math.radians(90*s),4,'Y'));a.name='rou_'+q
  pr('box',(s*(x+w*.12),y+.13,Z+.02),(.06,.07,.16),'etrier')
os.makedirs(B+'f360',exist_ok=True);bpy.ops.export_scene.gltf(filepath=B+'f360/model.glb',export_format='GLB',export_yup=True);print('F360 OK')
