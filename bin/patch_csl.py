# ajoute à auto.py : moteur animé (sh['eng']['vil'] = angle en degrés), phares de la rivale (J['phares'])
import os,sys
p=os.environ.get('LD_BASE','/root/le-dossier')+'/bin/auto.py';s=open(p,encoding='utf-8').read()
if 'MOTEUR ANIME' in s: sys.exit('deja fait')
s=s.replace("er.scale=[E['scale']]*3;","""# MOTEUR ANIME : pieces pis/bie/feu 0-5 + vil
MO={x.name.split('.')[0]:x for x in em_ if x.name[:3] in('pis','bie','feu','vil')};YC=[(k-2.5)*.091 for k in range(6)];PHV=[0,240,120,120,240,0];ORDRE=[0,480,240,600,120,360]
if MO:
  for m in bpy.data.materials:
    if m.name=='m_verre': glass(m,(.90,.94,.97),1.25)
    if m.name=='m_feu': pbr(m,(1,.24,.05),.5,0,em=22)
def moteur(a):
  for k in range(6):
    t=R(a+PHV[k]);x,z=.0455*math.sin(t),.0455*math.cos(t);h=math.sqrt(.139**2-x*x);MO['pis%d'%k].location=(0,YC[k],z+h)
    b=MO['bie%d'%k];b.location=(x,YC[k],z);b.rotation_euler=(0,math.atan2(-x,h),0);f=(a+PHV[k]-ORDRE_[k])%720;q=max(0,1-f/85.) if f<85 else 0.0
    o=MO['feu%d'%k];o.location=(0,YC[k],z+h+.032+.012*q);o.scale=(max(.001,q**.3),max(.001,q**.3),max(.001,.4+q));o.hide_render=q<=.02 or not eng.get('on',1)
  MO['vil'].rotation_euler=(0,R(a),0)
ORDRE_=[(PHV[k]+d)%720 for k,d in enumerate(ORDRE)]
ORDRE_=[o-(o%360) for o in ORDRE_]
er.scale=[E['scale']]*3;""",1)
s=s.replace("  c=V(ev(sh['cam'],u));l=V(","  if e and MO: moteur(ev(e.get('vil',0),u))\n  c=V(ev(sh['cam'],u));l=V(",1)
s=s.replace("# --- moteur\n","""if J.get('phares'):  # rivale au loin : deux phares + halo rouge
  for y_ in(-.62,.62):
    prim('box',(0,y_,.62),(.05,.34,.10),(1,.96,.9),.4,riv,60)
  prim('box',(-.2,0,.55),(.3,1.7,.62),(.10,.003,.003),.25,riv,0,.4)
# --- moteur
""",1)
s=s.replace("    for c in root.children_recursive: c.hide_render=not on or","    root['on']=int(bool(on))\n    for c in root.children_recursive: c.hide_render=not on or",1)
s=s.replace("for d in C.get('prims',[]): prim(d[0],d[1],d[2],d[3],d[4],body)","for d in C.get('prims',[]): prim(d[0],d[1],d[2],d[3],d[4],body,d[5] if len(d)>5 else 0,0,d[6] if len(d)>6 else (0,0,0))")
assert s.count('MOTEUR ANIME')==1 and 'moteur(ev' in s and "J.get('phares')" in s
open(p,'w',encoding='utf-8',newline='\n').write(s);print('patch ok')
