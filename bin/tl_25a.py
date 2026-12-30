exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-25-'))
NF=dict(a0=86,a12=70,a2=120,a1=44,a3=50,a4=42,a6=50,a10=70,a8=62,a5=52,a7=50,a11=54);NV=()
Q=dict(shake=2.0)
CAR=[[x,y,.12] for x in(-1.35,-.65,0,.65,1.35) for y in(-.6,.6)]
G=lambda **k:[dict(dict(noz=CAR,a=.36,rate=150),**k)]
EXT=[dict(q='ro',noz=[[x,y,-1.0] for x in(-1.6,-.8,0,.8,1.6) for y in(-.42,.42)],a=.36,rate=150)]
c=[2.87,5.17,10.84,13.88,16.66,19.67,22.59,25.67,29.65,32.52,36.07,39.89];END=43.2
TR=dict(zip(c,['avant','gauche','avant','tourne','arriere','haut','droite','gauche','avant','gauche','avant','haut']))
SIM='SIMULATION 3D · MODÈLES ILLUSTRATIFS';GZ=[(0,.5),(c[1],.45),(c[1]+2.7,.4),(c[2],.45),(c[3],.4),(c[4],.55),(c[5]+.7,.5),(c[7],.35),(c[8],.45),(c[11],.45)]
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nMETAREX.4D, HASHIKEMU, LOÏC, LIRON',[
 an(0,'a0',dy=165,jets=G(),z=(1.04,1.08),**Q),an(c[0],'a4',1,42,dy=110,jets=G(),z=(1.05,1.14),**Q),an(c[1],'a2',dy=150,jets=G(on=[-9,.9]),z=(1.03,1.07),**Q),an(c[2],'a3',dy=130,jets=G(),z=(1.03,1.1),**Q),an(c[3],'a6',30,50,dy=140,jets=G(),z=(1.12,1.2),**Q),
 an(c[4],'a5',dy=90,jets=EXT,z=(1.03,1.12),**Q),an(c[5],'a6',dy=150,jets=G(),z=(1.03,1.06),**Q),an(c[6],'a7',z=(1.02,1.08),trails=1,shake=2.2),an(c[7],'a8',jets=G(on=[-9,.5]),z=(1.02,1.1)),
 an(c[8],'a4',dy=60,jets=G(),z=(1.0,1.16),**Q),an(c[9],'a10',z=(1.02,1.1),trails=1,shake=1.6),an(c[10],'a2',76,120,dy=150,jets=G(on=[-9,.92]),z=(1.04,1.08),**Q),an(c[11],'a12',dy=165,jets=G(),z=(1.0,1.05),**Q)],[
 T(0,2.8,('CETTE VOITURE','w'),('VOLE','r'),sizes=[140,250],inst=1),dict(P(1.15,2.8,'ET INTERDITE DE ROUTE ?!',92),y=1500),TI(0,2.8,SIM),
 T(c[0],c[1],('TESLA ROADSTER','w'),('ROCKET','r'),sizes=[135,240],inst=1),
 T(c[1],8.6,('SANS PILOTE','r'),('AU TEXAS','w'),sizes=[180,165],inst=1),T(8.65,c[2],('UN TONNEAU','r'),('EN PLEIN AIR','w'),sizes=[180,145],inst=1),dict(P(c[1],c[2],'VRAIE DÉMO DU 15/10/2026, REFAITE EN 3D',54),y=1640),dict(P(6.2,c[2],'SOURCE : AVIATION WEEK',52),y=1760),
 T(c[2],11.75,("PAS D'AILES",'w'),sizes=[190],inst=1),T(11.8,12.75,("PAS D'HÉLICE",'w'),sizes=[180],inst=1),T(12.8,c[3],('JUSTE','w'),('DU GAZ','r'),sizes=[165,240],inst=1),
 T(c[3],c[4],('10','r'),('PROPULSEURS','w'),sizes=[230,150],inst=1,),dict(P(14.9,c[4],'AVEC SPACEX',100),y=1560),
 T(c[4],c[5],('10 EXTINCTEURS','r'),('SOUS TES FESSES','w'),sizes=[145,135],inst=1),
 T(c[5],21.05,('LE GAZ','w'),('DESCEND','r'),sizes=[170,220],inst=1),T(21.1,c[6],('LA VOITURE','w'),('MONTE','r'),sizes=[160,240],inst=1),dict(type='arrows',t0=c[5],t1=c[6],x=[150,930],y=1420,dir=-1,red=1),dict(type='arrows',t0=21.1,t1=c[6],x=[150,930],y=900,dir=1),
 T(c[6],c[7],('« PAS BESOIN','w'),('DE ROUTE ! »','r'),sizes=[165,175],inst=1),P(23.4,c[7],'DOC AVAIT RAISON (VERSION 8 BITS)',66),
 T(c[7],c[8],('INTERDITE','r'),('SUR ROUTE','w'),sizes=[210,165],inst=1),dict(type='sign',t0=27.6,t1=c[8],y=1430,r=170),dict(P(26.4,c[8],'TESLA : « NOT APPROVED FOR PUBLIC ROAD USE »',50),y=1690),
 T(c[8],31.0,('1 SEULE','r'),('PLACE','w'),sizes=[190,190],inst=1),T(31.05,c[9],('SUR','w'),('INVITATION','r'),sizes=[165,190],inst=1),dict(type='carte',t0=30.0,t1=c[9],y=1440,lignes=[('INVITATION',120,'white'),('TESLA ROADSTER ROCKET',56,(225,30,38)),('1 PERSONNE. PAS 2.',72,'white')]),
 T(c[9],34.35,('PROMISE POUR','w'),('2020','r'),sizes=[145,250],inst=1),T(34.4,c[10],('ANNONCÉE POUR','w'),('2028','r'),sizes=[145,250],inst=1),dict(type='frise',t0=c[9],t1=c[10],ts=34.3,dur=1.1,a=2020,b=2028,y=1330),
 T(c[10],37.75,('8 ANS','r'),('DE RETARD','w'),sizes=[220,165],inst=1),T(37.8,c[11],('MÊME GTA 6','r'),('EST SORTI AVANT','w'),sizes=[185,130],inst=1),dict(type='etoiles',t0=37.9,t1=c[11],y=1560),P(36.6,37.75,'SI 2028 EST TENU',84),
 T(c[11],41.3,('VOITURE','w'),('DU FUTUR…','r'),sizes=[190,185],inst=1),T(41.35,END,('OU JOUET DE','w'),('MILLIARDAIRE ?','r'),sizes=[150,155],inst=1),dict(P(41.6,END,'ÉCRIS-LE EN COMMENTAIRE',90),y=1500)],
 flash=[c[2],27.6,37.8],silence=[25.55,25.8],extra=[(t,'gaz0',v) for t,v in GZ],voix_gain=2.0,cam_jobs=['/root/le-dossier/jobs/t25/A%d.json'%q for q in range(1,7)])
import json as _j
_p='/root/le-dossier/jobs/2026-12-25-A/timeline.json';_t=_j.load(open(_p));_t.update(riser_vol=.35,whoosh_vol=.25);_j.dump(_t,open(_p,'w'),ensure_ascii=False)
