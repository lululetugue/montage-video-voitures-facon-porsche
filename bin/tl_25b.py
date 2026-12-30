exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-25-'))
NF=dict(b0=92,b1=100,b12=84,b2=104,b8=64,b9=52,b10=66,b3=92,b4=92,b5=70,b6=54,b11=90);NV=()
Q=dict(shake=1.8);V=dict(trails=1,wheels=['te'])
REAR=[[-1.35,y,.98] for y in(-.45,0,.45)]
F=lambda **k:[dict(dict(q='te',src=REAR,w=.22),**k)]
AR=[[x,y,.05] for x in(-2.6,-1.6,-.5,.6) for y in(-1.5,1.5)]
c=[3.45,7.82,12.21,16.03,19.83,22.37,24.03,26.75,29.26,31.36,34.06,37.49];END=40.72
TR=dict(zip(c,['gauche','avant','avant','bas','arriere','tourne','haut','bas','avant','gauche','avant','droite']))
out2('B',END,'RENDU 3D BLENDER · MODÈLE CC BY / SKETCHFAB :\nANATOLIAN STUDIOS',[
 an(0,'b0',feu=F(vx=3.2,g=1.25),dy=80,z=(1.0,1.3),**Q,**V),an(c[0],'b1',z=(1.02,1.08),dy=60,**Q,**V),an(c[1],'b2',z=(1.22,1.42),dy=60),an(c[2],'b3',z=(1.02,1.08),dy=40),
 an(c[3],'b4',feu=[dict(q='te',src=[[-2.0,-.95,.03]],w=.3,on=[.72,9])],z=(1.0,1.15),dy=60),an(c[4],'b5',feu=F(g=.6),z=(1.02,1.1),dy=100,**Q),an(c[5],'b6',feu=[dict(q='te',src=AR,w=.35,g=1.25,rate=26)],z=(1.0,1.08),dy=120,**Q),
 st(c[6],'s7',(1.12,1.2),dy=110),an(c[7],'b8',z=(1.2,1.36),dy=160),an(c[8],'b9',z=(1.02,1.1),dy=60),an(c[9],'b10',z=(1.12,1.2),dy=40),an(c[10],'b11',z=(1.02,1.15),dy=60),an(c[11],'b12',feu=F(vx=1.2,g=1.0,on=[.2,9]),z=(1.0,1.06),dy=80,**Q)],[
 T(0,c[0]-.05,('ELLE PEUT','w'),('PRENDRE FEU','r'),sizes=[150,190],inst=1),P(1.6,c[0]-.05,'À CAUSE DE SA RÉPARATION ?!',84),TI(0,c[0]-.05,'SIMULATION 3D · MODÈLE ILLUSTRATIF'),
 T(c[0],c[1],('LAMBORGHINI','w'),('TEMERARIO','r'),sizes=[165,195],inst=1),P(4.9,6.1,'920 CHEVAUX',110),dict(type='count',t0=6.15,t1=c[1],a=250,b=343,ramp=.25,y=1340,size=200),
 T(c[1],10.32,('SOUCI','w'),('MOTEUR','r'),sizes=[170,210],inst=1),T(10.37,c[2],('DIRECTION','w'),('LE GARAGE','r'),sizes=[170,195],inst=1),P(11.12,c[2],'SOUS GARANTIE',100),
 T(c[2],14.18,('ON DÉMONTE','w'),("L'ESSENCE",'r'),sizes=[165,205],inst=1),T(14.23,c[3],('ET ON REMONTE','w'),('PARFOIS MAL','r'),sizes=[145,175],inst=1),TI(c[2],c[3],'SCHÉMA SIMPLIFIÉ'),
 dict(type='cercle',t0=c[3]-1.05,t1=c[3]-.15,x=500,y=800,rx=150,ry=120),
 T(c[3],18.06,("L'ESSENCE",'w'),('FUIT','r'),sizes=[190,280],inst=1),T(18.11,c[4],('1 ÉTINCELLE','w'),('SUFFIT','r'),sizes=[165,240],inst=1),
 T(c[4],c[5],('DÉJÀ ARRIVÉ','r'),('EN EUROPE','w'),sizes=[180,180],inst=1),P(20.75,c[5],'PETIT FEU, CONTENU',88),
 T(c[5],c[6],('NOUS :','w'),('« TOUT VA BIEN »','r'),sizes=[180,190],inst=1),
 T(c[6],c[7],('47 RAPPELÉES','r'),('AUX ÉTATS-UNIS','w'),sizes=[175,150],inst=1),dict(P(c[6]+.3,c[7],'SOURCE : NHTSA, RAPPEL 26V789',70),y=1790),dict(type='grid',t0=c[6],t1=c[7],t2=24.56,n=47,m=47,fill=.5,y=1560,cols=16),
 T(c[7],c[8],('LA SOLUTION ?','w'),('LE GARAGE','r'),sizes=[160,205],inst=1),P(28.18,c[8],'OUI, ENCORE',110),
 T(c[8],c[9],('RÉPARER','r'),('LA RÉPARATION','w'),sizes=[220,150],inst=1),
 T(c[9],c[10],('CETTE FOIS,','w'),('PROMIS','r'),sizes=[170,240],inst=1),dict(type='check',t0=c[9]+.1,t1=c[10],y=1230,rows=['DÉMONTER','REMONTER','REMONTER BIEN']),
 T(c[10],35.70,('TEMERARIO =','w'),('TÉMÉRAIRE','r'),sizes=[165,200],inst=1),P(34.73,c[11],'NOM D\'UN TAUREAU DE COMBAT',72),T(35.75,c[11],('ON ÉTAIT','w'),('PRÉVENUS','r'),sizes=[175,210],inst=1),
 T(c[11],END,('TU LEUR REDONNES','w'),('LES CLÉS ?','r'),sizes=[120,215],inst=1),P(38.81,END,'OUI OU NON, DIS-LE EN COMMENTAIRE',72)],
 flash=[c[1],18.91,c[9]],silence=[22.25,22.38],cam_jobs=['/root/le-dossier/jobs/t25/B%d.json'%q for q in range(1,6)])

import json as _j
_p='/root/le-dossier/jobs/2026-12-25-B/timeline.json';_t=_j.load(open(_p));_t.update(riser_vol=.35,whoosh_vol=.25,voix_gain=2.0,tr_d=.18,boom_vol=.17,impact_vol=.14,extra=[[0,'feu0',.5],[c[0]+.05,'moteur0',.14],[c[4]-1.0,'feu0',.55],[c[4]+.2,'feu0',.4],[c[5]+.15,'feu0',.55],[c[11]+1.2,'feu0',.5]]);_j.dump(_t,open(_p,'w'),ensure_ascii=False)
