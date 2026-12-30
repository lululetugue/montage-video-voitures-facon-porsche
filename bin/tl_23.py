import json
exec(open('/root/le-dossier/bin/tl_22.py').read().split("CA='ILLU")[0].replace('2026-12-22-','2026-12-23-').split('NF={')[0])
NF=dict(k1=120,k2=100,r5=150,r1=240,r2=240,r3=240,r4=180,c1=240,c2=240,c3=240,c4=240)
def an(t,i,a=1,b=None,z=(1,1.05),**k): b=b or NF[i];return dict(t=t,img=i+'_%04d'%a,anim=i,n=b,k0=a-1,z=list(z),**k)
def st(t,i,z=(1,1.2),**k): return dict(t=t,img=i,z=list(z),**k)
def out(d,dur,cr,shots,ov,**k):
  dl=k.pop('dl',0);g=lambda v:round(v+dl,2) if v>3 else v
  for q in shots: q['t']=g(q['t'])
  for q in ov: q['t0'],q['t1']=g(q['t0']),g(q['t1'])
  dur=g(dur);k['flash']=[g(v) for v in k['flash']];k['silence']=[g(v) for v in k['silence']]
  ov=sorted(ov,key=lambda o:o['type']!='map');s=J+d+'/stills/'
  json.dump(dict(fps=60,lead=0,tempo=1,duration=dur,credit_size=30,credit_w=640,stills=s,anim_dir=s,out=J+d+'/video_muette.mp4',credits=cr,risers=[k['flash'][-1]],riser_vol=.22,boom_vol=.12,shots=shots,overlays=ov,**{**dict(sfx_gap=2.4,whoosh_vol=.13),**k}),open(J+d+'/timeline.json','w'),ensure_ascii=False,indent=0)
V=dict(trails=1,shake=2.2)
TI=lambda a,b,x='MODÈLES 3D ILLUSTRATIFS':dict(P(a,b,x,44),y=1640)
out('A',39.5,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\n007, KEVIN (SOHYALEBRET), ANDREW',[
 an(0,'r1',66,240,(1.12,1.3),**V,wheels=['u9']),an(3.25,'r2',1,120,(1.03,1.1),**V,wheels=['u9']),an(5.0,'r2',121,240,(1.08,1.12),**V,wheels=['u9']),an(7.75,'r4',gain=1.35,**dict(V,shake=1.2),wheels=['u9']),
 dict(t=11.2,img='s1',map=1,credits='CARTE : NATURAL EARTH (DOMAINE PUBLIC)'),st(12.7,'s1',(1.12,1.2),oy=95,**V),an(14.2,'r2',110,240,(1.1,1.15),**V,wheels=['u9']),st(15.95,'s2',(1.02,1.25),**V,wheels=['u9']),st(17.65,'s2',(1.5,1.6),glitch=1,wheels=['u9']),
 an(18.95,'r5',1,90,(1.03,1.05),**V,wheels=['u9']),an(21.45,'r5',90,150,(1.03,1.06),**V,wheels=['u9']),st(24.35,'s4',(1.03,1.15),**V,wheels=['bug']),an(27.65,'r3',z=(1.1,1.2),**V,wheels=['u9']),an(30.95,'r4',90,180,(1.1,1.2),gain=1.35,**V,wheels=['u9']),an(33.2,'r3',110,240,(1.2,1.3),**V,wheels=['u9']),
 an(35.66,'r3',40,240,(1.1,1.25),**V,wheels=['u9'])],[
 T(0,3.2,("PLUS RAPIDE QU'UN TGV",'w'),('EN ÉLECTRIQUE','r'),sizes=[110,150],inst=1),TI(0,3.2),dict(type='count',t0=0,t1=3.2,a=320,b=503,y=1330,size=200),dict(P(0,3.2,'TGV EN SERVICE : 320 KM/H',64),y=1500),
 T(3.25,4.95,('503','r'),('KM/H','w'),sizes=[330,170],inst=1),P(3.25,4.95,'RECORD DU 1ER NOVEMBRE 2026',80),
 T(5.0,7.7,('TGV EN SERVICE','w'),('320 KM/H','r'),sizes=[125,190],inst=1),dict(type='bars',t0=5.0,t1=7.7,max=503,rows=[('TGV EN SERVICE',320,'w'),('YANGWANG U9 XTREME',503,'r')]),
 T(7.75,11.15,('YANGWANG','w'),('U9 XTREME','r'),sizes=[150,170],inst=1),P(8.9,11.15,"≈ 2,5 MILLIONS D'EUROS",92),TI(7.75,11.15),
 dict(type='map',zoom=2.1,land=1,t0=11.2,t1=12.7,bbox=[50.5,57,22,27],box=[-60,620,1200,1060],marks=[dict(lon=54.4,lat=24.4,txt='ABOU DABI',dx=0,dy=95,dt=0,size=130,anchor='mm')]),
 T(11.2,14.15,('AUTOROUTE','w'),('FERMÉE','r'),sizes=[160,190],inst=1),
 T(14.2,15.9,('ILS ONT MÊME','w'),('BALAYÉ LA ROUTE','r'),sizes=[120,130],inst=1),
 T(15.95,17.6,('1 CAILLOU','w'),('À 500 KM/H…','r'),sizes=[170,140],inst=1),T(17.65,18.9,('GAME','r'),('OVER','r'),sizes=[260,260],inst=1),
 T(18.95,21.4,('4 MOTEURS','w'),('≈ 3 000 CH','r'),sizes=[150,190],inst=1),
 T(21.45,24.3,('30 CITADINES','r'),('EN UNE SEULE','w'),sizes=[150,130],inst=1),dict(type='cars',t0=21.45,t1=24.3,y=1130),dict(P(22.4,24.3,'30 × 100 CH',84),y=1660),
 T(24.35,27.6,('BUGATTI CHIRON','w'),('490 KM/H','r'),sizes=[125,200],inst=1),P(25.4,27.6,'RECORD ESSENCE DE 2019',84),
 T(27.65,30.9,('PULVÉRISÉE','r'),('PAR UNE ÉLECTRIQUE','w'),sizes=[165,110],inst=1),P(27.65,29.2,'503 CONTRE 490 KM/H',96),dict(type='battery',t0=29.2,t1=30.9),
 T(30.95,33.15,('LE','w'),('PIÈGE ?','r'),sizes=[150,230],inst=1),T(33.2,35.6,('1 SEUL SENS','r'),('BUGATTI AUSSI','w'),sizes=[165,130],inst=1),
 T(35.66,39.5,('ESSENCE…','w'),('OU ÉLECTRIQUE ?','r'),sizes=[170,130],inst=1),P(37.7,39.5,'ÉCRIS-LE EN COMMENTAIRE',90)],
 dl=.38,flash=[3.25,15.95,27.65],silence=[27.5,27.7],cam_jobs=['/root/le-dossier/jobs/t23/A%d.json'%q for q in(1,2,3,4)])
NI=lambda a,b,x='MODÈLE 3D ILLUSTRATIF',s=70:P(a,b,x,s)
out('B',39.3,'RENDU 3D · NAVIRES ILLUSTRATIFS · MODÈLES CC BY / SKETCHFAB :\nVERON66, M. ARRAFI, SDC PERFORMANCE, SIPRIV',[
 an(0,'c1',14,dy=165,sea=1),an(3.35,'c4',1,150,sea=1),st(5.45,'t3',(1,1.4)),an(8.35,'k2',1,100,(1,1.03),gain=1.15),an(11.5,'c2',sea=1),
 an(14.15,'k1',22,120,(1.06,1.06),shake=7,steam=1,gain=1.2),an(17.3,'c3',66,186,(1.12,1.2),shake=5,steam=1,gain=1.25),an(21.2,'c2',90,200,(1.05,1.12),sea=1,gain=1.25),an(24.95,'k1',38,92,(1.12,1.12),shake=9,steam=1,gain=1.2),st(26.9,'t2',(1,1.3),sea=1),
 an(29.0,'c4',100,235,(1.05,1.05),sea=1,gain=1.35),st(32.7,'t1',(1,1.35),dy=150),an(35.85,'c3',150,240,(1,1.05),steam=1,gain=1.2)],[
 T(0,3.3,('CE BATEAU EST PRESQUE','w'),('UNE TOUR EIFFEL','r'),sizes=[100,145],inst=1),dict(NI(0,3.3,s=44),y=1700),
 T(3.35,5.4,('IL COÛTERA','w'),('ENVIRON…','r'),sizes=[130,170],inst=1),dict(type='count',t0=3.35,t1=5.4,a=0,b=10,ramp=.45,fmt='%d MILLIARDS €',size=150,y=1330),dict(P(4.1,5.4,'ET TOI, TU PAIES COMBIEN ?',76),y=1520),
 T(5.45,8.3,('FRANCE LIBRE','r'),('FUTUR PORTE-AVIONS','w'),sizes=[165,110],inst=1),NI(5.45,8.3),
 T(8.35,11.4,('310 MÈTRES','r'),('≈ 80 000 TONNES','w'),sizes=[180,125],inst=1),dict(P(8.8,11.4,'TOUR EIFFEL : 330 M',80),y=1775),
 T(11.5,14.1,('CHARLES DE GAULLE','w'),('LE PETIT FRÈRE','r'),sizes=[115,150],inst=1),P(11.9,14.1,'261 M CONTRE 310 M',96),
 NI(14.15,17.25,'AVION ILLUSTRATIF',50),T(14.15,17.25,('MISSION :','w'),('LANCER DES RAFALE','r'),sizes=[140,120],inst=1),
 T(17.3,21.15,('UN LANCE-PIERRE','w'),('GÉANT','r'),sizes=[125,220],inst=1),
 T(21.2,24.9,('IL S\'APPELLE','w'),('FRANCE LIBRE…','r'),sizes=[120,160],inst=1),dict(type='flag',nat='fr',t0=22.6,t1=24.9,y=1290),
 T(24.95,26.85,('CATAPULTE','w'),('AMÉRICAINE','r'),sizes=[165,165],inst=1),dict(type='flag',nat='us',t0=24.95,t1=26.85,y=1230),dict(P(25.4,26.85,'MADE IN USA',100),y=1790),
 T(26.9,28.95,('DÉJÀ LE CAS SUR LE','w'),('CHARLES DE GAULLE','r'),sizes=[105,125],inst=1),
 T(29.0,32.65,('EN SERVICE','w'),('PAS AVANT…','r'),sizes=[130,170],inst=1),dict(type='count',t0=29.0,t1=32.65,a=2026,b=2038,fmt='%d',size=330,y=1330,red=1),
 T(32.7,35.8,('≈ 150 €','r'),('PAR FRANÇAIS','w'),sizes=[220,140],inst=1),dict(type='bills',t0=32.7,t1=35.8,y=1230),dict(P(33.9,35.8,'ÉTALÉS SUR DES ANNÉES',72),y=1800),
 T(35.85,39.3,('TU PAIES…','w'),('OU PAS ?','r'),sizes=[170,200],inst=1),P(37.6,39.3,'ÉCRIS-LE EN COMMENTAIRE',90)],
 flash=[3.35,24.95],silence=[24.5,25.0],cam_jobs=['/root/le-dossier/jobs/t23/B%d.json'%q for q in(1,2,3,5,6)])
