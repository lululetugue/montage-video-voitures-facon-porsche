exec(open('/root/le-dossier/bin/tl_27c.py').read())
import json
p='/root/le-dossier/jobs/2026-12-27-C/timeline.json';T_=json.load(open(p));D=2.0;S=lambda x:round(x+D,3) if x>=30.12 else x
T_['duration']=round(T_['duration']+D,2)
T_['risers']=[S(x) for x in T_['risers']];T_['flash']=[S(x) for x in T_['flash']];T_['silence']=[S(x) for x in T_['silence']];T_['extra']=[[S(a),b,c_] for a,b,c_ in T_['extra']]
for s in T_['shots']:
    s['t']=S(s['t']);s['lum']=[[S(a),b] for a,b in s['lum']] if 'lum' in s else None
    if s['lum'] is None:del s['lum']
    if s['anim']=='g14':s.update(n=420,choc=[29.05,34],fumee=dict(t0=29.1,pos=[[1.3,-.85,.1],[-1.45,-.85,.1],[-1.45,-.85,.1],[-1.6,.5,.1]],n=190,amp=2.4),z=[1.0,1.14],lum=[[26.4,1],[29.0,1],[29.05,2],[29.12,.3],[29.25,1.5],[29.33,.35],[29.5,1],[29.6,.6],[29.9,.95],[33.4,1]])
    if s['anim']=='n3':s.update(objet3d=dict(png='/root/le-dossier/assets/sac_courses.png',t0=12.42,pos=[-1.02,-.31,.56],h=.55),lum=[[11.5,1.45],[13.4,1.45]])
    if s['anim']=='n2':s['lum']=[[9.9,1.3],[11.6,1.3]]
    if s['anim']=='n1':s['lum']=[[a,max(b,.85)] for a,b in s['lum']]
    if s['anim']=='n4':s['lum']=[[a,max(b,.8)] for a,b in s['lum']]
    if s['anim']=='g15':s.update(img='g4_0001',anim='g4',n=168,z=[1.12,1.0],lum=[[33.4,1.25],[36,1.25]],fumee=dict(t0=32.6,pos=[[-1.5,-.7,.15],[-1.9,.2,.15]],n=90,amp=1.5))
    if s['anim']=='g10':s['lum']=[[8.2,1.3],[9.9,1.3]]
O=[]
for o in T_['overlays']:
    for k in('t0','t1','ts'):
        if k in o:o[k]=S(o[k])
    for k in('msgs','mots','lignes'):
        if k in o:o[k]=[[S(m[0]),*m[1:]] for m in o[k]]
    if o['type']=='pill' and ('ESP' in o['text'] or 'PERDRE 20' in o['text']):continue
    if o['type']=='title' and o['t0']==0:o.update(lines=[['1 ERREUR =','w'],['20 000 $','r']],sizes=[150,310])
    if o['type']=='pill' and o['text']=='SIMULATION 3D':o.update(t0=1.68)
    if o['type']=='title' and o['t0']==29.0:o['t1']=30.15
    if o['type']=='mots' and o['mots'][0][1]=='un' and o['t0']==27.94:o['t1']=30.15
    if o['type']=='pill' and 'CARS.COM' in o['text']:o.update(text='RECONSTITUTION · SOURCE : CARS.COM, 2008',size=40)
    if o['type']=='notif' and o['t0']>30:o.update(t0=S(35.6),msgs=[[S(35.75),'Vas-y, conduis !']])
    O.append(o)
O+=[dict(type='title',t0=30.2,t1=S(31.4),lines=[['ANTIPATINAGE','w']],y=245,sizes=[130],instant=1),dict(type='title',t0=30.2,t1=33.4,lines=[['COUPÉ','r']],y=480,sizes=[270],instant=1),dict(type='mots',t0=30.2,t1=32.15,mots=[[30.2,'Il',0],[30.38,'avait',0],[30.52,'coupé',0],[30.95,"l'antipatinage.",1]]),dict(type='pill',t0=S(31.6),t1=S(34.0),text='RECONSTITUTION',size=44,y=1720)]
T_['overlays']=O;T_['extra']=[e for e in T_['extra'] if e[0] not in(28.1,36.6)]+[[12.42,'clic0',.45],[29.05,'tampon0',.5],[30.55,'clic0',.6],[39.05,'boom1',.4]]
json.dump(T_,open(p,'w'),ensure_ascii=False);print(T_['duration'])
