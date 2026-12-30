exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-30-'))
import json as _j
NFX={x['id']:x['n'] for q in 'ERS' for x in _j.load(open('/root/le-dossier/csl/%s.json'%q))['shots']}
c=dict(g1=0,g2=3.42,g3=6.15,g4=9.3,g5=12.65,g6=16.1,g7=19.3,g8=21.3,g9=22.65,g10=25.05,g11=28.05,g12=29.35,g13=31.9,g14=33.3,g15=35.5,g16=37.15,g17=39.35);END=43.2;NV=()
I=list(c);nx=dict(zip(I,[c[i] for i in I[1:]]+[END]))
K0=dict(g14=24);NF={i:NFX[i] for i in I}
for i in I: assert (nx[i]-c[i])*60+K0.get(i,0)<=NFX[i]+1,(i,(nx[i]-c[i])*60,NFX[i])
TR=dict(zip([c[i] for i in I][1:],['avant','gauche','arriere','droite','gauche','haut','bas','avant','avant','arriere','avant','arriere','avant','droite','avant','arriere']))
A=lambda i,**k:an(c[i],i,**dict(dict(z=(1.0,1.03)),**k))
B=lambda t0,t1,x,s=54,y=1620:dict(P(t0,t1,x,s),y=y)
M=lambda t1,*m,**k:dict(type='mots',t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nNIEV (VOITURE) · ALTROUS (PISTON)',[
 A('g1',trails=1,shake=1.2),A('g2',trails=1,shake=.8),A('g3'),A('g4',trails=1,shake=.6),A('g5',trails=1,shake=1.0),A('g6'),A('g7'),A('g8'),A('g9'),A('g10',lum=[[c['g10'],1.25],[c['g11'],1.25]]),A('g11'),A('g12'),A('g13'),A('g14',shake=1.4),A('g15',trails=1,shake=1.0),A('g16',trails=1,shake=.8),A('g17')],[
 T(0,c['g2'],('360 CH','w'),('VS 425 CH','r'),sizes=[240,270],inst=1),
 B(-.6,c['g2'],'BMW M3 CSL  VS  FERRARI CHALLENGE STRADALE',42),
 T(c['g2'],4.86,('ET LA BM','w'),sizes=[230],inst=1),T(4.9,c['g3'],('ELLE BAT','w'),('LA FERRARI','r'),sizes=[150,230],inst=1),TI(c['g2'],c['g4'],'SIMULATION 3D'),
 T(c['g3'],c['g4'],('BMW','w'),('M3 CSL','r'),sizes=[190,320],inst=1),B(7.1,c['g4'],'2003 · 1 383 EXEMPLAIRES',56),
 T(c['g4'],10.85,('TON POTE :','w'),('FERRARI','r'),sizes=[150,270],inst=1),T(10.9,c['g5'],('PRESQUE','w'),('2× PLUS CHÈRE','r'),sizes=[170,190],inst=1),B(c['g4'],10.85,'TOI : LA BM  ·  LUI : LA FERRARI',52),dict(type='argent',t0=11.3,t1=c['g5'],n=18),B(10.9,c['g5'],'NEUVES : 87 900 €  VS  171 200 €',52),
 T(c['g5'],14.35,('SUR LE','w'),('NÜRBURGRING','r'),sizes=[140,220],inst=1),T(14.4,c['g6'],('IL FINIT','w'),('6 S DERRIÈRE','r'),sizes=[170,205],inst=1),
 T(c['g6'],17.72,('SON SECRET ?','w'),('UN RÉGIME','r'),sizes=[160,240],inst=1),dict(type='count',t0=17.75,t1=c['g7'],a=0,b=110,ramp=.6,y=400,size=330,fmt='-%d KG',red=1),B(17.95,c['g7'],'COMPARÉE À LA M3 NORMALE',56),
 T(c['g7'],c['g8'],('TOIT EN','w'),('CARBONE','r'),sizes=[150,300],inst=1),
 T(c['g8'],c['g9'],('ON OUVRE','w'),sizes=[230],inst=1),T(c['g9'],24.1,('PAS DE','w'),('CLIM','r'),sizes=[160,330],inst=1),T(24.13,c['g10'],('PAS DE','w'),('RADIO','r'),sizes=[160,330],inst=1),B(c['g9'],c['g10'],'DE SÉRIE, À LA LIVRAISON',52),
 dict(type='notif',t0=c['g10'],t1=c['g11'],y=205,msgs=[[25.5,'Elle est où, la musique ?']]),
 T(c['g11'],c['g12'],('SOUS LE','w'),('CAPOT','r'),sizes=[130,310],inst=1),
 T(c['g12'],30.4,('6','r'),('CYLINDRES','w'),sizes=[340,190],inst=1),T(30.44,c['g13'],('0','r'),('TURBO','w'),sizes=[340,230],inst=1),B(c['g12'],c['g13'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['g13'],c['g14'],('ON LE','w'),('SORT','r'),sizes=[130,320],inst=1),dict(type='count',t0=c['g14'],t1=c['g15'],a=1000,b=7900,ramp=1.7,y=400,size=205,fmt='%d TR/MIN',red=1),B(c['g14'],c['g15'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['g15'],36.95,('BM','w'),('7 MIN 50','r'),sizes=[190,290],inst=1),T(37.0,c['g17'],('SA FERRARI','w'),('7 MIN 56','r'),sizes=[190,290],inst=1),B(c['g15'],c['g17'],'ESSAIS SPORT AUTO 2003 / 2004 · JOURS DIFFÉRENTS',42,1690),
 dict(type='stamp',t0=38.35,t1=c['g17'],text='EMOTIONAL DAMAGE',size=112,y=1290,rot=8),
 T(c['g17'],41.85,('LA FERRARI','r'),('DE TON POTE ?','w'),sizes=[220,170],inst=1),T(41.9,END,('OU LA','w'),('BM ?','r'),sizes=[170,360],inst=1),B(41.9,END,'RÉPONDS EN COMMENTAIRE',60),
 M(1.62,(.05,'360'),(.55,'chevaux',1)),M(c['g2'],(1.4,'contre'),(1.72,'425.',1)),
 M(4.9,(3.45,'Et'),(3.7,"c'est"),(4.24,'la'),(4.4,'BM',1)),M(c['g3'],(4.76,'qui'),(4.92,'bat'),(5.08,'la'),(5.24,'Ferrari !',1)),
 M(c['g4'],(6.2,'BMW'),(7.06,'M3',1),(8.12,'CSL.',1)),
 M(10.88,(9.36,'Ton'),(9.46,'pote',1),(9.74,'roule'),(10.02,'en'),(10.1,'Ferrari.',1)),M(c['g5'],(10.92,'Presque'),(11.26,'deux'),(11.64,'fois'),(11.78,'plus'),(12.0,'chère.',1)),
 M(14.08,(12.68,'Et'),(12.8,'au'),(12.92,'Nürburgring,',1)),M(c['g6'],(14.1,'il'),(14.2,'finit'),(14.54,'six'),(14.76,'secondes'),(15.16,'derrière'),(15.4,'toi.',1)),
 M(17.88,(16.1,'Ton'),(16.24,'secret ?',1),(17.0,'Un'),(17.12,'régime.',1)),M(c['g7'],(17.92,'110'),(18.26,'kilos',1),(18.6,'en'),(18.75,'moins.')),
 M(c['g8'],(19.38,'Même'),(19.66,'le'),(19.85,'toit'),(20.1,'est'),(20.25,'en'),(20.42,'carbone.',1)),
 M(c['g9'],(21.35,'On'),(21.48,'ouvre'),(21.76,'la'),(21.9,'porte.',1)),M(24.1,(22.68,'Pas'),(22.82,'de'),(22.94,'climatisation.',1)),M(c['g10'],(24.16,'Pas'),(24.3,'de'),(24.44,'radio.',1)),
 M(26.2,(25.08,'Ton'),(25.22,'pote',1),(25.46,'te'),(25.66,'dit :')),M(c['g11'],(26.22,'mais'),(26.38,'elle'),(26.6,'est'),(26.75,'où,'),(27.1,'la'),(27.22,'musique ?',1)),
 M(c['g12'],(28.08,'Sous'),(28.38,'le'),(28.52,'capot.',1)),M(30.44,(29.36,'Six',1),(29.5,'cylindres.')),M(c['g13'],(30.48,'Et'),(30.56,'zéro',1),(30.96,'turbo.',1)),
 M(c['g14'],(31.95,'On'),(32.1,'sort'),(32.42,'le'),(32.62,'moteur.',1)),M(c['g15'],(33.42,'Presque'),(33.7,'8 000',1),(34.26,'tours'),(34.56,'par'),(34.78,'minute !')),
 M(36.98,(35.6,'7'),(35.84,'minutes'),(36.08,'50.',1)),M(c['g17'],(37.04,'La'),(37.16,'Ferrari :'),(37.94,'7'),(38.1,'minutes'),(38.34,'56.',1)),
 M(40.15,(39.4,'Alors ?',1)),M(41.88,(40.2,'Tu'),(40.32,'prends'),(40.5,'la'),(40.62,'Ferrari',1),(40.96,'de'),(41.14,'ton'),(41.3,'pote…')),M(END,(41.92,'ou'),(42.02,'la'),(42.12,'BM ?',1))],
 flash=[4.9,38.35],silence=[],cam_jobs=['/root/le-dossier/csl/%s.json'%q for q in 'ERS'])
_p='/root/le-dossier/jobs/2026-12-30-A/timeline.json';_t=_j.load(open(_p))
for s in _t['shots']: i=s['anim'];s['k0']=K0.get(i,0);s['n']=min(NFX[i],s['k0']+round((nx[i]-c[i])*60))
_t.update(fil=0,risers=[4.9,35.4],riser_vol=.3,whoosh_vol=.25,pop_vol=.22,voix_gain=2.0,tr_d=.18,boom_vol=.25,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[.0,'six1',.5],[1.68,'impact0',.45],[3.45,'gaz0',.4],[4.92,'impact0',.5],[6.2,'moteur0',.2],[11.3,'argent0',.4],[12.7,'gaz0',.35],[17.75,'impact0',.35],[21.35,'clic0',.6],[22.68,'clic0',.4],[24.16,'clic0',.4],[25.5,'sms0',.45],[28.08,'clic0',.6],[28.15,'moteur0',.35],[30.5,'impact0',.35],[32.6,'impact0',.3],[33.3,'six0',.5],[37.1,'clic0',.4],[38.35,'tampon0',.75],[41.92,'impact0',.45]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,len(_t['overlays']))
