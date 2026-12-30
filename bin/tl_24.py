import json
exec(open('/root/le-dossier/bin/tl_23.py').read().split("V=dict(")[0].replace('2026-12-23-','2026-12-24-'))
NF=dict(v0=170,v6=120,v13=96,v1=200,v2=190,v3=250,v4=140,v5=120,v7=210,v8=210,v9=160,v10=170,v11=170,v12=250)
Q=dict(trails=1,shake=2.2);N=dict(wheels=['nev']);B=dict(wheels=['tb'])
TI=lambda a,b,x='MODÈLES 3D ILLUSTRATIFS':dict(P(a,b,x,44),y=1720)
NV=('v0','v1','v2','v3','v4','v5','v6','v7','s1','s2');an0,st0=an,st
def an(t,i,*a,**k): return an0(t,i,*a,**dict(({'vitres':.62} if i in NV else {}),**k))
def st(t,i,*a,**k): return st0(t,i,*a,**dict(k,**({'vitres':.62} if i in NV and 'vitres' not in k else {})))
TR={2.8:'droite',5.9:'avant',10.0:'gauche',12.4:'droite',14.35:'avant',16.9:'tourne',18.45:'avant',20.65:'arriere',24.15:'avant',28.4:'droite',31.2:'tourne-',35.05:'gauche',37.9:'arriere',40.15:'avant'}
def out2(d,dur,cr,sh,ov,**k):
  for s in sh:
    if s['t'] in TR: s['tr']=TR[s['t']]
  for o in ov:  # un texte tient jusqu'à la coupe pour partir avec le plan
    for c in TR:
      if 0<c-o['t1']<=.12: o['t1']=c
  out(d,dur,cr,sh,ov,fil=1,**dict(k,sfx_gap=1.0,whoosh_vol=.2))
out2('B',41.65,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nKEVIN, GRAVEDIGGERMONSTERTRUCK, BLENDER STUDIO',[
 an(0,'v0',40,170,z=(1.02,1.08),wheels=['nev','tw'],**Q),an(2.8,'v2',z=(1.05,1.12),**Q,**N),an(5.9,'v3',z=(1.02,1.05)),an(10.0,'v4',46,140,z=(1.08,1.12),gain=1.15),an(12.4,'v5',z=(1.02,1.08),**Q,**N),
 an(14.35,'v6',z=(1.03,1.1),**Q,**N),st(16.9,'s1',(1.08,1.16),oy=-60),st(18.45,'s2',(1.0,1.25),vitres=.4),an(20.65,'v7',1,125,z=(1.05,1.25)),
 an(24.15,'v8',1,210,z=(1.0,1.08),gain=1.4),an(28.4,'v9',z=(1.03,1.08),**Q,**B),an(31.2,'v10',z=(1.02,1.1),**Q,**B),an(35.05,'v11',z=(1.02,1.1),**Q,**B),an(37.9,'v12',1,150,vitres=.28,z=(1.03,1.1),wheels=['nev','tb'],**Q),an(40.15,'v13',z=(1.03,1.08),wheels=['tw'],**Q)],[
 T(0,2.75,('CETTE VOITURE DOUBLE','w'),('EN MARCHE ARRIÈRE','r'),sizes=[118,135],inst=1),dict(P(0,2.75,'TWINGO 1.2 60 CH À FOND : 151 KM/H',60),y=1340),TI(0,2.75,'SIMULATION 3D · MODÈLES ILLUSTRATIFS'),dict(type='sens',t0=0,t1=2.75,y=1210,text='SENS DE LA ROUTE'),dict(type='gear',t0=0,t1=5.85,y=1575),
 T(2.8,5.85,('PIED AU PLANCHER','r'),('À RECULONS','w'),sizes=[130,190],inst=1),dict(type='count',t0=2.8,t1=5.85,a=200,b=275,ramp=.4,y=1340,size=200),
 T(5.9,9.95,('RIMAC','w'),('NEVERA','r'),sizes=[170,230],inst=1),P(6.9,8.3,'CROATE · 100 % ÉLECTRIQUE',80),P(8.3,9.95,"≈ 2 MILLIONS D'EUROS",96),
 T(10.0,12.35,('MOONWALK','r'),('1 914 CHEVAUX','w'),sizes=[210,140],inst=1),dict(P(10.4,12.35,'MICHAEL VALIDERAIT',96),y=1400),
 T(12.4,14.3,('RECORD DU MONDE','r'),('OFFICIEL','w'),sizes=[140,170],inst=1),P(12.8,14.3,'GUINNESS, OCTOBRE 2023',84),
 T(14.35,16.85,('SAUF QUE…','r'),('PROBLÈME','w'),sizes=[190,170],inst=1),T(16.9,18.4,('150','r'),('PRÉVUES AU MOINS','w'),sizes=[270,112],inst=1),
 T(18.45,20.6,('71','r'),('CONSTRUITES','w'),sizes=[270,140],inst=1),dict(type='grid',y=1360,fill=.7,t0=16.9,t1=20.6,t2=18.6,n=150,m=71),
 T(20.65,24.1,("C'EST",'w'),('FINI','r'),sizes=[150,280],inst=1),P(21.7,22.9,'PRODUCTION ARRÊTÉE',96),P(22.9,24.1,'AUCUNE REMPLAÇANTE',96),
 T(24.15,25.35,('POURQUOI','w'),('SI PEU ?','r'),sizes=[170,220],inst=1),T(25.4,28.35,('LES TRÈS RICHES','w'),('VEULENT DU THERMIQUE','r'),sizes=[135,115],inst=1),P(25.6,28.35,'DIXIT MATE RIMAC, EN 2024',80),
 T(28.4,31.15,('MATE RIMAC DIRIGE','w'),('BUGATTI','r'),sizes=[115,250],inst=1),P(29.2,31.15,'LE MÊME PATRON !',100),
 T(31.2,35.0,('TOURBILLON','w'),('V16 HYBRIDE','r'),sizes=[165,175],inst=1),P(33.0,35.0,'+ 3 MOTEURS ÉLECTRIQUES',84),
 T(35.05,37.85,('250','r'),('EXEMPLAIRES','w'),sizes=[270,140],inst=1),dict(type='stamp',t0=36.6,t1=37.85,text='VENDUES',y=1400),
 T(37.9,40.1,('LE SILENCE…','w'),('OU LE V16 ?','r'),sizes=[165,190],inst=1),T(40.15,41.65,('OU LA','w'),('TWINGO ?','r'),sizes=[170,230],inst=1),P(40.25,41.65,'ÉCRIS-LE EN COMMENTAIRE',90)],
 flash=[2.8,14.35,18.45,36.6],silence=[20.35,20.65],cam_jobs=['/root/le-dossier/jobs/t24/N%d.json'%q for q in range(1,10)])
