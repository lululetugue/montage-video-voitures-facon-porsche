exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-27-'))
ORD=[('g1',180),('n1',144),('g4',168),('g10',105),('n2',96),('n3',105),('g5',72),('g6',102),('g2',117),('g7',69),('g8',102),('g9',75),('g13',126),('g12',123),('g14',300),('g15',156),('n4',183),('g16',129)]
NF=dict(ORD);NV=();C={};t=0
for i,n in ORD: C[i]=round(t,3);t+=n/60
END=round(t,2);c=C;fin=lambda i:round(C[i]+NF[i]/60,3)
TR=dict(zip([c[i] for i,_ in ORD][1:],['avant','gauche','droite','avant','avant','arriere','avant','gauche','droite','haut','avant','droite','gauche','avant','bas','avant','arriere']))
B=lambda t0,t1,x,s=54:dict(P(t0,t1,x,s),y=1620)
M=lambda t1,*m,**k:dict(type='mots',t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
A=lambda i,**k:an(c[i],i,**dict(dict(z=(1.0,1.03)),**k))
nuit=lambda a,b:[[a,.5],[a+.12,.5],[a+.16,1.7],[a+.3,.5],[a+.38,1.7],[a+.6,.72],[b-.7,.8],[b-.4,1.0]]
out2('C',END,'RENDU 3D BLENDER · MODÈLE CC BY / SKETCHFAB :\nTGRRRR',[
 A('g1'),A('n1',lum=nuit(c['n1'],c['g4']),z=(1,1.06)),A('g4',**dict(trails=1,shake=1.2)),A('g10'),A('n2'),A('n3'),A('g5'),A('g6'),A('g2',trails=1,shake=1.0),A('g7'),A('g8'),A('g9'),A('g13',trails=1,shake=1.6),A('g12',shake=2.0),A('g14',z=(1.0,1.18),lum=[[c['g14'],1.0],[29.0,1.0],[29.05,2.0],[29.12,.2],[29.25,1.5],[29.33,.2],[29.5,.9],[29.58,.3],[29.75,.6],[30.2,.6],[30.3,1.0],[31.2,1.0]]),A('g15',lum=[[c['g15'],.6],[c['n4'],.6]]),A('n4',lum=nuit(c['n4'],c['g16']),z=(1,1.05)),A('g16')],[
 T(0,1.65,('NISSAN','w'),('GT-R','r'),sizes=[190,330],inst=1),T(1.68,c['n1'],('SURNOM','w'),('GODZILLA','r'),sizes=[150,300],inst=1),TI(-.6,c['n1'],'SIMULATION 3D'),dict(B(-.6,c['n1'],'TU PEUX Y PERDRE 20 000 $',66),y=1618),
 dict(type='notif',t0=c['n1'],t1=c['g4'],y=205,msgs=[[3.12,'Je suis en bas.'],[4.75,'Tu veux conduire ?']]),dict(T(5.02,c['g4'],('EN GODZILLA','r'),sizes=[150],inst=1),y=1290),
 T(c['g4'],6.7,('SI TU','w'),('CONDUIS…','r'),sizes=[150,230],inst=1),T(6.75,c['g10'],('TU PEUX PERDRE','w'),('20 000 $','r'),sizes=[120,260],inst=1),dict(type='argent',t0=7.2,t1=c['g10'],n=22),
 T(c['g10'],c['n2'],('4','r'),('PLACES','w'),sizes=[330,190],inst=1),
 T(c['n2'],c['n3'],('DEVANT','w'),('UN ROI','r'),sizes=[170,270],inst=1),T(c['n3'],c['g5'],('DERRIÈRE','w'),('UN SAC DE COURSES','r'),sizes=[170,150],inst=1),
 T(c['g5'],c['g6'],('LE','w'),('CAPOT','r'),sizes=[120,290],inst=1),T(c['g6'],c['g2'],('V6','r'),('2 TURBOS','w'),sizes=[330,170],inst=1),B(15.0,c['g2'],'VR38DETT · 3,8 LITRES',72),
 dict(type='count',t0=c['g2'],t1=c['g7'],a=0,b=485,ramp=.8,y=400,size=330,fmt='%d CH',red=1),B(16.9,c['g7'],'VERSION EUROPE',60),
 T(c['g7'],c['g8'],('ON LE','w'),('SORT','r'),sizes=[130,300],inst=1),T(c['g8'],c['g9'],('1 SEUL','r'),('ARTISAN','w'),sizes=[260,190],inst=1),
 T(c['g9'],c['g13'],('SIGNÉ','w'),('COMME UN TABLEAU','r'),sizes=[250,135],inst=1),
 T(c['g13'],c['g12'],('0 À 100','w'),('< 4 SECONDES','r'),sizes=[210,190],inst=1),dict(type='count',t0=c['g13'],t1=c['g12'],a=0,b=100,ramp=1.5,y=1660,size=170),
 T(c['g12'],c['g14'],('MODE','w'),('FUSÉE','r'),sizes=[150,310],inst=1),dict(type='toggle',t0=c['g12']+.1,t1=c['g14'],ts=c['g12']+.8,y=1660,text='LAUNCH CONTROL'),
 T(c['g14'],28.95,('SAUF QUE…','r'),('EN 2008','w'),sizes=[210,170],inst=1),T(29.0,c['g15'],('BOÎTE','w'),('CASSÉE','r'),sizes=[200,290],inst=1),dict(type='stamp',t0=30.2,t1=c['g15'],text='GARANTIE REFUSÉE',size=112,y=1290,rot=8),TI(27.1,c['g15'],'SOURCE : CARS.COM, 2008'),dict(B(28.1,c['g15'],'IL AVAIT COUPÉ L\'ESP',64),y=1618),
 dict(type='facture',t0=c['g15']+.08,t1=c['n4'],y=520,titre='FACTURE',lignes=[[31.75,'BOÎTE DE VITESSES','1',0],[32.2,'GARANTIE','REFUSÉE',0],[32.6,'SELON LE CLIENT','CARS.COM',0],[33.1,'TOTAL','20 000 $',1]],tail=[60,60,60,92]),
 dict(type='notif',t0=c['n4'],t1=c['g16'],y=205,msgs=[[34.6,'Je te laisse conduire ?'],[35.75,'Vas-y !!']]),dict(T(36.3,c['g16'],('CONDUIS ?','r'),sizes=[190],inst=1),y=1290),
 dict(type='cles',t0=c['g16'],t1=END,y=0),dict(T(c['g16']+.05,END,('RENDS-LUI','w'),('LES CLÉS','r'),sizes=[150,230],inst=1),y=1340),
 M(1.65,(.05,'Nissan'),(.56,'GT-R.',1)),M(c['n1'],(1.68,'Surnom :'),(2.5,'Godzilla.',1)),
 M(4.6,(3.2,'Ton'),(3.28,'pote',1),(3.56,"t'écrit"),(3.92,'un'),(4.04,'message :')),M(c['g4'],(4.7,'je'),(4.82,'suis'),(4.96,'en'),(5.12,'bas.',1)),
 M(6.72,(5.52,'Et'),(5.56,'si'),(5.68,'tu'),(5.8,'prends'),(5.98,'le'),(6.08,'volant,',1)),M(c['g10'],(6.78,'tu'),(6.86,'peux'),(7.0,'perdre'),(7.26,'20 000 $.',1)),
 M(c['n2'],(8.28,"D'abord,"),(8.9,'y a'),(9.08,'quatre'),(9.32,'places.',1)),
 M(c['n3'],(10.1,'Devant,'),(10.72,"t'es"),(10.8,'un'),(10.94,'roi.',1)),M(c['g5'],(11.56,'Derrière,'),(12.18,"t'es"),(12.26,'un'),(12.48,'sac de courses.',1)),
 M(c['g6'],(13.38,'On'),(13.48,'ouvre'),(13.82,'le'),(13.96,'capot.',1)),M(c['g2'],(14.54,'Six'),(14.78,'cylindres,'),(15.46,'deux'),(15.65,'turbos.',1)),
 M(c['g7'],(16.4,'485'),(17.02,'chevaux.',1)),M(c['g8'],(18.2,'On'),(18.32,'sort'),(18.58,'le'),(18.72,'moteur.',1)),
 M(c['g9'],(19.32,'Un'),(19.44,'seul',1),(19.6,'artisan'),(19.94,"l'a"),(20.08,'monté')),M(c['g13'],(21.03,'Y a'),(21.22,'même'),(21.4,'son'),(21.6,'nom'),(21.78,'dessus.',1)),
 M(c['g12'],(22.4,'Zéro'),(22.58,'à'),(22.74,'cent :'),(23.2,'moins de'),(23.5,'4 secondes.',1)),
 M(25.05,(24.4,'Et'),(24.56,'elle'),(24.72,'a'),(24.8,'un'),(24.88,'mode',1)),M(c['g14'],(25.1,'pour'),(25.26,'partir'),(25.56,'comme'),(25.82,'une'),(25.92,'fusée.',1)),
 M(27.9,(26.5,'Sauf'),(26.86,"qu'en"),(27.08,'2008,',1)),M(30.1,(27.94,'un'),(28.08,'propriétaire'),(28.84,'y a'),(29.06,'cassé'),(29.4,'sa boîte.',1)),M(c['g15'],(30.16,'Garantie'),(30.74,'refusée.',1)),
 M(c['n4'],(31.5,'Facture,'),(32.16,'selon'),(32.44,'lui :'),(33.02,'20 000 $.',1)),
 M(35.65,(34.06,'Alors'),(34.26,'si'),(34.56,'ton'),(34.7,'pote',1),(35.0,'te'),(35.14,'dit :')),M(c['g16'],(35.74,'vas-y,'),(36.3,'conduis…',1))],
 flash=[7.2,30.2,33.1],silence=[36.72,37.06],cam_jobs=['/root/le-dossier/gtr/%s.json'%q for q in 'ERS'])
import json as _j
_p='/root/le-dossier/jobs/2026-12-27-C/timeline.json';_t=_j.load(open(_p))
_t.update(fil=0,risers=[7.2,37.05],riser_vol=.3,whoosh_vol=.25,pop_vol=.22,voix_gain=2.0,tr_d=.18,boom_vol=.2,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[3.1,'sms0',.4],[4.75,'sms0',.4],[1.7,'gaz0',.4],[7.1,'argent0',.35],[13.35,'clic0',.4],[16.25,'moteur0',.3],[19.3,'impact0',.2],[22.3,'gaz0',.4],[25.16,'clic0',.6],[25.2,'gaz0',.45],[25.3,'moteur0',.25],[29.05,'impact0',.5],[30.2,'tampon0',.7],[31.85,'impact0',.45],[33.1,'argent0',.4],[34.6,'sms0',.4],[35.75,'sms0',.4],[28.1,'clic0',.3],[37.05,'impact0',.35],[37.1,'cles0',.35],[37.6,'clic0',.4]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,c)
