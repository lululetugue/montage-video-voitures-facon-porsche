import json
J='/root/le-dossier/jobs/2026-12-22-'
def T(t0,t1,*l,y=300,sizes=None,inst=0): return dict(type='title',t0=t0,t1=t1,lines=[list(x) for x in l],y=y,sizes=sizes or [150]*len(l),**({'instant':1} if inst else {}))
def P(t0,t1,x,s=84): return dict(type='pill',t0=t0,t1=t1,text=x,y=1380,size=s)
NF={'a1':240,'a2':180,'a0':180,'v1':276,'b1':200,'b0':288,'p1':145,'b2':235}  # vraies images 3D par animation, pour 60 i/s
def an(t,i,n,z=(1.3,1.45),k0=0,**k): return dict(t=t,img=i+'f_%04d'%(1+k0*NF[i]//n),anim=i+'f',n=NF[i],k0=k0*NF[i]//n,z=list(z),**k)
def st(t,i,z=(1.3,1.5),**k): return dict(t=t,img=i,z=list(z),**k)
def out(d,dur,cr,shots,ov,**k):
  ov=sorted(ov,key=lambda o:o['type']!='map')
  s=J+d+'/stills/';json.dump(dict(fps=60,lead=0,tempo=1,duration=dur,credit_size=30,credit_w=640,stills=s,anim_dir=s,out=J+d+'/video_muette.mp4',credits=cr,**{**dict(risers=[k['flash'][-1]],riser_vol=.22,sfx_gap=2.6,boom_vol=.12,whoosh_vol=.13),**k},shots=shots,overlays=ov),open(J+d+'/timeline.json','w'),ensure_ascii=False,indent=0)
CA='ILLUSTRATION 3D · APPAREIL RÉEL INCONNU\nMODÈLES : 42MANAKO (CC BY), MGG8 (CC0) / SKETCHFAB'
SC=lambda t0,t1,x:dict(type='pill',t0=t0,t1=t1,text=x,y=1380,size=90)
F1=(.85,500,1000,680,880);F2=(.6,820,1000,330,900)
out('A',42.8,CA,[
 an(0,'a1',45,(1,1),filmed=F1,phone=1),an(3.95,'a2',40,(1,1),filmed=F2,phone=1),
 an(6.93,'a2',40,(1.35,1.45),streaks=1,ang=3.0,dy=60),st(8.85,'s1',(1.25,1.45),dy=60),st(11.0,'s2',(1.0,1.15),dy=60),st(12.55,'s3',(1.0,1.03),dy=170),
 an(14.3,'a1',45,(1,1),filmed=(.75,480,1000,700,900),phone=1),st(16.35,'s4',(1.2,1.6)),
 an(18.1,'a1',45,(1.5,1.65),streaks=1,ang=3.0,dy=60),st(21.4,'s5',(1.0,1.2),dy=60),st(23.2,'s7',(1.0,1.12),glitch=1,dy=150),
 an(25.45,'v1',35,(1.3,1.4),k0=16,dy=40),st(27.95,'v2',(1.0,1.15)),
 an(30.05,'a0',36,(1.35,1.6),streaks=1,ang=3.0),an(33.05,'a2',40,(1.45,1.5),glitch=1,dy=60),
 st(35.75,'s4',(1.55,1.9),flicker=1),an(38.9,'a1',45,(1,1),filmed=F1,phone=1)],[
 T(0,3.9,('FILMÉ EN CHINE ?','w'),('VRAI OU FAKE ?','r'),sizes=[130,160],inst=1),P(0,3.9,'SIMULATION 3D',84),
 T(3.95,6.9,('FILMÉ AVEC','w'),('UN GRILLE-PAIN','r'),sizes=[140,140],inst=1),P(3.95,6.9,'SIMULATION 3D',84),
 T(6.93,8.8,('ILLUSTRATION','w'),('3D','r'),sizes=[140,200],inst=1),
 T(8.85,10.95,('1 SEUL','w'),('RÉACTEUR ?','r'),sizes=[170,170],inst=1),T(11.0,12.5,('2 DÉRIVES','r'),('INCLINÉES','w'),sizes=[170,150],inst=1),
 T(12.55,14.25,('SILHOUETTE','w'),('FURTIVE','r'),sizes=[140,170],inst=1),
 P(6.93,14.25,"SU-75 RUSSE, PAS L'AVION FILMÉ",60),
 T(14.3,16.3,('DEPUIS LE','w'),('20 DÉCEMBRE','r'),sizes=[120,160],inst=1),P(14.3,16.3,'SIMULATION 3D',84),
 T(16.35,18.05,('PÉKIN','r'),('SILENCE TOTAL','w'),sizes=[190,130],inst=1),
 T(18.1,23.15,('UNE PISTE','w'),('NON PROUVÉE','r'),sizes=[160,150],inst=1),P(19.6,25.4,'MODÈLE : SU-75, PAS LA MAQUETTE',72),
 T(23.2,25.4,('AVEC…','w'),('OU SANS PILOTE','r'),sizes=[170,130],inst=1),
 T(25.45,30.0,('RIVAL DU F-35B ?','r'),('PAS DE PREUVE','w'),sizes=[135,120],inst=1),P(25.45,30.0,'F-35B (MODÈLE 3D)',84),
 T(30.05,33.0,('CÔTÉ','w'),('DOUTE','r'),sizes=[150,200],inst=1),SC(31.0,33.0,'NON AUTHENTIFIÉE'),
 T(33.05,35.7,('DES COPIES','w'),('RETOUCHÉES PAR IA','r'),sizes=[150,120],inst=1),
 T(35.75,38.85,('RIEN DE PROUVÉ','r'),('TU TRANCHES','w'),sizes=[140,150],inst=1),
 T(38.9,42.8,('VRAI…','w'),('OU FAKE ?','r'),sizes=[180,180],inst=1),P(40.4,42.8,'ÉCRIS-LE EN COMMENTAIRE',90)],
 flash=[18.1,30.05],silence=[29.95,30.1])
CB='RECONSTITUTION 3D · MODÈLES CC BY / SKETCHFAB :\nWILLOWBOXART, ANDERTAN, LOBSTOR'
out('B',40.9,CB,[
 an(0,'b1',50,(1.25,1.4),streaks=1,dy=60),an(3.3,'b0',36,(1.3,1.42),streaks=1,k0=11,dy=60),
 st(6.25,'t1',(1.3,1.55),flicker=1,dy=60),st(8.6,'p2',(1.0,1.25)),an(10.3,'p1',30,(1.35,1.45)),st(12.7,'p3',(1.0,1.15)),
 st(15.35,'t1',(1.0,1.18)),an(17.95,'b2',35,(1.3,1.35),streaks=1),
 dict(t=20.15,img='t2',map=1,credits='CARTE : NATURAL EARTH (DOMAINE PUBLIC)'),st(22.6,'e3',(1.2,1.4),streaks=1,ang=5.7,dy=60),
 st(24.85,'r1',(1.3,1.5),thermal=1,dy=60),st(26.0,'r2',(1.0,1.1),thermal=1,target=[615,1150]),
 st(27.5,'e4',(1.2,1.4),streaks=1,dy=60),st(29.1,'e2',(1.0,1.12),dy=40),
 an(30.75,'b2',35,(1.25,1.3),streaks=1),an(34.65,'b0',36,(1.3,1.42),streaks=1,k0=6,dy=60),st(38.65,'r2',(1.0,1.12))],[
 T(0,3.25,('IL APPELLE LE PÈRE NOËL','w'),("L'ARMÉE RÉPOND",'r'),sizes=[95,150],inst=1),
 T(3.3,6.2,("L'ESCORTE",'w'),('DU PÈRE NOËL','r'),sizes=[160,140],inst=1),P(3.3,6.2,'AVIONS ILLUSTRATIFS',76),
 T(6.25,8.55,('RECHERCHÉ','w'),sizes=[170],inst=1),dict(type='stars',t0=6.25,t1=8.55,y=480),
 T(8.6,12.65,('1955','r'),('UN ENFANT APPELLE','w'),sizes=[230,115],inst=1),P(10.3,12.65,'« ALLÔ, PÈRE NOËL ? »',90),
 T(12.7,15.3,('AU BOUT DU FIL','w'),('UN COLONEL','r'),sizes=[120,170],inst=1),P(12.7,15.3,'ILLUSTRATION',76),
 T(15.35,17.9,('MISSION','w'),('ACCEPTÉE','r'),sizes=[170,170],inst=1),P(15.35,17.9,"SELON L'HISTOIRE OFFICIELLE",76),
 T(17.95,20.1,('DEPUIS 1955','r'),('CHAQUE ANNÉE','w'),sizes=[150,130],inst=1),
 dict(type='map',t0=20.15,t1=22.55,bbox=[-170,-50,20,84],box=[70,560,940,900],marks=[dict(lon=-100,lat=40,txt='ÉTATS-UNIS',dx=0,dy=60,dt=.1,size=84,anchor='mm'),dict(lon=-106,lat=57,txt='CANADA',dx=0,dy=-55,dt=.1,size=84,anchor='mm')]),
 T(20.15,22.55,('LE NORAD','r'),('SURVEILLE LES MISSILES','w'),sizes=[190,105],inst=1),
 T(22.6,24.8,('…ET SURVEILLE','w'),('UN TRAÎNEAU','r'),sizes=[120,150],inst=1),
 T(24.85,27.45,('NEZ DE RUDOLPHE','w'),sizes=[135],inst=1),P(24.85,27.45,'SELON LE NORAD',90),
 T(27.5,30.7,('LES CHASSEURS','r'),('LE REJOIGNENT','w'),sizes=[135,130],inst=1),P(27.5,30.7,'AVIONS ILLUSTRATIFS',76),
 T(30.75,34.6,('PROCHAINE MISSION','w'),('JEUDI','r'),sizes=[110,240],inst=1),P(32.6,34.6,'71E ANNÉE',100),
 T(34.65,40.9,("TU L'ESCORTES…",'w'),("OU TU L'INTERCEPTES ?",'r'),sizes=[140,115],inst=1),P(38.65,40.9,'ÉCRIS-LE EN COMMENTAIRE',90)],
 flash=[8.6,24.85],silence=[24.7,24.9])
