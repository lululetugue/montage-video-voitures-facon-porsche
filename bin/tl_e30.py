exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2027-01-01-'))
import json as _j
END=38.0
NN=dict(n1=165,k2=120,k3=132,n4=138,k5=120,k6=198,k7=180,k8=144,n18=128,k10=216,k11=180,k12=144,k19=134,n14=166,n15=142,k16=134,n17=222)
Q=[('n1',0,0),('k2',2.72,0),('k3',4.7,0),('n4',6.5,0),('k5',8.78,0),('k6',10.2,30),('k7',12.9,0),('k8',15.55,0),('n18',17.84,0),('k10',19.95,0),('k11',22.36,76),('k12',23.9,0),('k19',25.2,0),('n14',27.3,0),('n15',30.05,0),('k16',32.4,0),('n17',34.32,0)]
NF=dict(NN);NV=();TT=[q[1] for q in Q]+[END]
for q,b in zip(Q,TT[1:]): assert q[2]+(b-q[1])*60<=NN[q[0]]+.5,q
TR=dict(zip(TT[1:-1],['avant','gauche','droite','avant','avant','avant','arriere','droite','gauche','avant','avant','droite','gauche','droite','tourne','gauche']))
mv={'n1':(1,1.2),'k2':(1,.8),'k11':(0,2.2),'k12':(1,4.0),'n18':(1,.5),'n15':(1,.9),'k16':(1,.7),'n17':(1,.5),'k7':(0,.9)}
def A(i,t):
  k=dict(z=(1.0,1.03))
  if i in mv:
    if mv[i][0]: k['trails']=1
    k['shake']=mv[i][1]
  return an(t,i,**k)
B=lambda t0,t1,x,s=66,y=1315:dict(P(t0,t1,x,s),y=y)
M=lambda t1,*m,**k:dict(type='mots',size=78,y=1440,t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
FX=lambda o:dict(o,fixe=1)
W=lambda t0,t1,a,b=None,s=(170,270):T(t0,t1,(a,'w'),(b,'r'),sizes=list(s),inst=1) if b else T(t0,t1,(a,'w'),sizes=[s[0]],inst=1)
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nSUPERCARMODELS · SMASHEDBONES · ALTROUS',[A(i,t) for i,t,_ in Q],[
 FX(W(0,2.72,'TON POTE EN MERCEDES','A 5 ANS DE RETARD',(122,185))),B(-.6,2.72,'FACE À CETTE M3, EN DTM',66),
 W(2.72,4.7,'À CAUSE DE','CETTE BM',(170,260)),
 W(4.7,6.5,'BMW M3','E30',(190,300)),B(4.7,6.5,'PRÉSENTÉE EN 1985',64),
 W(6.5,7.49,'LUI :',s=(240,)),W(7.51,8.78,'4 CYLINDRES ?','MDR',(170,300)),
 W(8.78,10.2,'ON OUVRE','LE CAPOT',(170,260)),
 W(10.2,12.9,'CULASSE DE LA M1','6 CYLINDRES',(150,230)),B(10.2,12.9,'SCHÉMA SIMPLIFIÉ',56),
 W(12.9,14.76,'ON EN COUPE','2',(170,330)),W(14.78,15.55,'IL EN RESTE','4',(170,360)),B(14.78,15.55,"BRO… ILS L'ONT SCIÉE",72),
 W(15.55,17.84,'PROTOTYPE EN','2 SEMAINES',(160,240)),B(15.55,17.84,'SUR UN BLOC 4 CYLINDRES BMW',56),
 W(17.84,19.95,'TON POTE ET','SES JANTES',(170,240)),B(18.0,19.95,'3 MOIS QU\'IL HÉSITE',70),
 FX(W(19.95,21.28,'200 CH',s=(300,))),FX(T(21.3,22.36,('200 CH','w'),('1 200 KG','r'),sizes=[260,260],inst=1)),
 dict(type='count',t0=23.12,t1=25.2,a=2000,b=6750,ramp=1.9,y=400,size=190,fmt='%d TR/MIN',red=1),B(23.12,25.2,"VRAI SON D'UNE AUTRE M3",66),W(22.36,23.1,'MONTE LE SON',s=(190,)),
 T(25.2,27.3,('CHAMPION','w'),('DU MONDE','r'),sizes=[190,250],inst=1),B(25.2,27.3,"TOURISME 1987 · ET CHAMPION DTM",56),
 W(27.3,28.62,'MERCEDES','RÉPOND',(190,240)),T(28.64,30.05,('UNE ÉTAGÈRE','r'),sizes=[215],inst=1),B(27.3,30.05,'EVO II · LA RIPOSTE DE 1990',60),
 FX(W(30.05,32.4,'M3 : 1987','MERCEDES : 1992',(230,190))),B(30.05,32.4,'PREMIER TITRE PILOTE EN DTM',62),
 W(32.4,33.72,'TU ROULES','EN BM ?',(180,300)),T(33.74,34.32,('RESPECT','r'),sizes=[320],inst=1),
 T(34.32,35.72,('TON','w'),('ÉQUIPE ?','r'),sizes=[170,300],inst=1),W(35.74,36.12,'BM',s=(330,)),W(36.14,END,'BM','OU MERCEDES ?',(250,210)),B(35.74,END,'ÉCRIS TON CAMP',74),
 M(1.66,(.1,'Ton'),(.3,'pote',1),(.84,'en'),(.94,'Mercedes')),M(2.72,(1.7,'a'),(1.82,'perdu',1),(2.08,'5'),(2.32,'ans.',1)),
 M(4.7,(2.7,'À'),(2.82,'cause'),(3.48,'de'),(3.6,'cette'),(3.96,'BM.',1)),
 M(6.5,(4.84,"C'est"),(5.06,'la'),(5.26,'M3',1),(5.9,'E30.',1)),
 M(7.84,(6.62,'Lui,'),(7.0,'il'),(7.18,'rigole :',1)),M(8.78,(7.88,'« 4'),(8.18,'cylindres ? »',1)),
 M(10.2,(8.88,'On'),(9.1,'ouvre'),(9.62,'le'),(9.76,'capot.',1)),
 M(11.72,(10.34,'BMW',1),(10.76,'prend'),(11.16,'la'),(11.3,'culasse',1)),M(12.9,(11.76,'de'),(12.06,'la'),(12.18,'M1.',1)),
 M(14.44,(13.02,'Et'),(13.08,'elle'),(13.2,'coupe'),(13.52,'2',1),(13.96,'cylindres.')),M(15.55,(14.48,'À'),(14.8,'la'),(14.9,'scie.',1)),
 M(17.84,(15.64,'Prototype',1),(16.26,'prêt'),(16.68,'en'),(17.0,'2',1),(17.24,'semaines.',1)),
 M(18.8,(17.92,'Ton'),(18.06,'pote',1),(18.28,'met'),(18.42,'plus'),(18.62,'longtemps')),M(19.95,(18.82,'à'),(19.0,'choisir'),(19.28,'ses'),(19.46,'jantes.',1)),
 M(21.26,(20.14,'200',1),(20.48,'chevaux.')),M(22.36,(21.32,'1 200',1),(21.9,'kilos.')),M(23.1,(22.44,'Écoute-la.',1)),
 M(26.26,(25.3,'Première'),(25.71,'saison :')),M(27.3,(26.3,'champion',1),(26.66,'du'),(26.78,'monde.',1)),
 M(28.45,(27.43,'Mercedes'),(27.83,'répond'),(28.15,'avec…')),M(30.05,(28.49,'une'),(28.73,'étagère.',1)),
 M(31.34,(30.16,'Premier'),(30.34,'titre'),(30.58,'pilote :',1)),M(32.4,(31.38,'5',1),(31.64,'ans',1),(31.78,'plus'),(31.96,'tard.')),
 M(33.72,(32.55,'Tu'),(32.71,'roules'),(32.93,'en'),(33.05,'BM ?',1)),M(34.32,(33.77,'Respect.',1)),
 M(35.72,(34.43,'Alors,'),(34.99,'ton'),(35.15,'équipe ?',1)),M(END,(35.79,'BM…',1),(36.25,'ou'),(36.37,'Mercedes ?',1))],
 flash=[14.78,25.2],silence=[],cam_jobs=['/root/le-dossier/e30/%s.json'%q for q in 'CERST'])
_p='/root/le-dossier/jobs/2027-01-01-A/timeline.json';_t=_j.load(open(_p));assert len(_t['shots'])==len(Q)
for s,q,b in zip(sorted(_t['shots'],key=lambda s:s['t']),Q,TT[1:]): s['k0']=q[2];s['img']=q[0]+'_%04d'%(q[2]+1);s['n']=min(NN[q[0]],q[2]+round((b-q[1])*60)+1)
_t.update(fil=0,risers=[],riser_vol=.25,whoosh_vol=.2,pop_vol=.13,voix_gain=2.0,tr_d=.18,boom_vol=.25,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[0,'m3_vitesses',.3],[2.74,'impact0',.28],[4.73,'clic0',.5],[7.51,'sms0',.35],[8.95,'clic0',.6],[9.85,'tampon0',.35],[12.95,'scie0',.62],[15.2,'metal0',.6],[16.9,'impact0',.35],[17.0,'cles0',.35],[20.15,'clic0',.6],[21.32,'impact0',.3],[23.09,'m3_hurle',1.35],[25.25,'impact0',.3],[28.64,'pop0',.6],[28.72,'pop1',.6],[28.8,'pop2',.6],[29.15,'boom0',.95],[31.38,'impact0',.32],[33.77,'impact0',.35],[34.4,'m3_depart',.14],[36.25,'impact0',.3]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,len(_t['overlays']))
