exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-30-'))
import json as _j
V_=dict(tu=39.76,et=40.98,bm=42.4,merc=43.0,audi=43.84);G17=40.85;END=44.6
NFX={x['id']:x['n'] for q in 'ERSF' for x in _j.load(open('/root/le-dossier/csl/%s.json'%q))['shots']}
c=dict(f1=0,f2=3.42,g3=6.15,f4=9.3,f5=12.65,f16=14.1,g6=16.1,g7=19.3,g8=21.3,g9=22.65,g10=25.0,g11=26.0,g12=27.4,g13=30.0,g14=31.4,g4=33.55,g2=35.28,g1=38.15,g17=G17);NV=()
I=list(c);nx=dict(zip(I,[c[i] for i in I[1:]]+[END]))
import glob as _g
NFX={i:min(NFX[i],max(int(f[-8:-4]) for f in _g.glob('/root/le-dossier/jobs/2026-12-30-B/stills/%s_*.png'%i))) for i in c}  # images réellement rendues
K0=dict(g14=24);NF={i:NFX[i] for i in I}
for i in I: assert (nx[i]-c[i])*60+K0.get(i,0)<=NFX[i]*1.07,(i,(nx[i]-c[i])*60,NFX[i])
TR=dict(zip([c[i] for i in I][1:],['avant','gauche','droite','arriere','gauche','arriere','haut','bas','avant','avant','arriere','avant','arriere','avant','droite','avant','gauche','arriere']))
A=lambda i,**k:an(c[i],i,**dict(dict(z=(1.0,1.03)),**k))
B=lambda t0,t1,x,s=54,y=1620:dict(P(t0,t1,x,s),y=y)
M=lambda t1,*m,**k:dict(type='mots',t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
FX=lambda o:dict(o,fixe=1)
out2('B',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nNIEV · ALTROUS · BUNNAMCHAI.BU1',[
 A('f1',trails=1,shake=.9),A('f2',trails=1,shake=.8),A('g3'),A('f4',trails=1,shake=.7),A('f5',trails=1,shake=1.0),A('f16',trails=1,shake=.8),A('g6'),A('g7'),A('g8'),A('g9'),A('g10'),A('g11'),A('g12'),A('g13'),A('g14',shake=1.4),A('g4',trails=1,shake=1.6),A('g2',trails=1,shake=.8),A('g1',trails=1,shake=.9),A('g17')],[
 T(0,1.4,('360 CH','w'),('VS 425 CH','r'),sizes=[240,270],inst=1),T(1.4,c['f2'],('65 CH DE MOINS','w'),('LA BM GAGNE ?','r'),sizes=[165,205],inst=1),B(-.6,c['f2'],'FERRARI ILLUSTRÉE : 360 MODENA',36,1700),B(-.6,c['f2'],'BMW M3 CSL  VS  FERRARI 360 CHALLENGE STRADALE',40),
 T(c['f2'],4.86,('ET LA BM','w'),sizes=[230],inst=1),T(4.9,c['g3'],('ELLE BAT','w'),('LA FERRARI','r'),sizes=[150,230],inst=1),B(c['f2'],c['g3'],'NÜRBURGRING : 7 MIN 50 VS 7 MIN 56',54),TI(c['f2'],c['f4'],'SIMULATION 3D'),
 T(c['g3'],c['f4'],('BMW','w'),('M3 CSL','r'),sizes=[190,320],inst=1),B(7.1,c['f4'],'2003 · 1 383 EXEMPLAIRES',56),
 T(c['f4'],10.85,('TON POTE :','w'),('FERRARI','r'),sizes=[150,270],inst=1),T(10.9,c['f5'],('PRESQUE','w'),('2× PLUS CHÈRE','r'),sizes=[170,190],inst=1),B(c['f4'],10.85,'ILLUSTRATION : FERRARI 360 MODENA',52),dict(type='argent',t0=11.3,t1=c['f5'],n=18),B(10.9,c['f5'],'NEUVES : 87 900 €  VS  171 200 €',52),
 FX(T(c['f5'],c['g6'],('BM  7 MIN 50','w'),('FERRARI  7 MIN 56','r'),sizes=[210,170],inst=1)),B(c['f5'],c['g6'],'NÜRBURGRING · PLUS DE 20 KM',54),B(c['f5'],c['g6'],'ESSAIS SPORT AUTO 2003 / 2004, JOURS DIFFÉRENTS',46,1715),dict(type='stamp',t0=15.1,t1=c['g6'],text='EMOTIONAL DAMAGE',size=112,y=1290,rot=8),
 T(c['g6'],17.72,('TON SECRET ?','w'),('UN RÉGIME','r'),sizes=[160,240],inst=1),dict(type='count',t0=17.75,t1=c['g7'],a=0,b=110,ramp=.45,y=400,size=330,fmt='-%d KG',red=1),B(17.95,c['g7'],'COMPARÉE À LA M3 NORMALE',56),
 T(c['g7'],c['g8'],('TOIT EN','w'),('CARBONE','r'),sizes=[150,300],inst=1),
 T(c['g8'],c['g9'],('ON OUVRE','w'),sizes=[230],inst=1),T(c['g9'],24.1,('PAS DE','w'),('CLIM','r'),sizes=[160,330],inst=1),T(24.13,c['g10'],('PAS DE','w'),('RADIO','r'),sizes=[160,330],inst=1),B(c['g9'],c['g10'],'DE SÉRIE, À LA LIVRAISON',52),
 T(c['g10'],c['g11'],('LA','w'),('MUSIQUE ?','r'),sizes=[130,260],inst=1),T(c['g11'],c['g12'],('SOUS LE','w'),('CAPOT','r'),sizes=[130,310],inst=1),
 FX(T(c['g12'],28.68,('6','r'),('CYLINDRES','w'),sizes=[340,190],inst=1)),FX(T(28.72,c['g13'],('0','r'),('TURBO','w'),sizes=[340,230],inst=1)),B(c['g12'],c['g13'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['g13'],c['g14'],('ON LE SORT','r'),sizes=[190],inst=1),dict(type='count',t0=c['g14'],t1=c['g4'],a=1000,b=7900,ramp=.9,y=400,size=180,fmt='%d TR/MIN',red=1),B(c['g14'],c['g4'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['g4'],c['g2'],('ÉCOUTE','w'),('ÇA','r'),sizes=[200,360],inst=1),B(c['g4'],c['g2'],"VRAI SON D'UNE BMW M3",60),
 FX(T(c['g2'],c['g1'],("MOTEUR DE L'ANNÉE",'w'),('2001','r'),sizes=[140,360],inst=1)),B(c['g2'],c['g1'],'LE S54 DE LA M3 · TOUTES CATÉGORIES',50),
 T(c['g1'],V_['tu']-.04,('TU ROULES','w'),('EN BM ?','r'),sizes=[180,300],inst=1),T(V_['tu'],c['g17'],('TU LE SAVAIS','w'),('DÉJÀ','r'),sizes=[160,340],inst=1),
 T(c['g17'],V_['bm']-.04,('ET TOI,','w'),('TON ÉQUIPE ?','r'),sizes=[170,220],inst=1),T(V_['bm'],V_['audi']-.04,('BM, MERCEDES','w'),sizes=[190],inst=1),T(V_['audi'],END,('BM, MERCEDES','w'),('OU AUDI ?','r'),sizes=[190,280],inst=1),B(V_['bm'],END,'OU FERRARI ? ÉCRIS TON CAMP',62),
 M(1.38,(.05,'360'),(.55,'chevaux',1)),M(c['f2'],(1.4,'contre'),(1.72,'425.',1)),
 M(4.9,(3.45,'Et'),(3.7,"c'est"),(4.24,'la'),(4.4,'BM',1)),M(c['g3'],(4.76,'qui'),(4.92,'bat'),(5.08,'la'),(5.24,'Ferrari !',1)),
 M(c['f4'],(6.2,'BMW'),(7.06,'M3',1),(8.12,'CSL.',1)),
 M(10.88,(9.36,'Ton'),(9.46,'pote',1),(9.74,'roule'),(10.02,'en'),(10.1,'Ferrari.',1)),M(c['f5'],(10.92,'Presque'),(11.26,'deux'),(11.64,'fois'),(11.78,'plus'),(12.0,'chère.',1)),
 M(14.08,(12.68,'Et'),(12.8,'au'),(12.92,'Nürburgring,',1)),M(c['g6'],(14.1,'il'),(14.2,'finit'),(14.54,'six'),(14.76,'secondes'),(15.16,'derrière'),(15.4,'toi.',1)),
 M(17.88,(16.1,'Ton'),(16.24,'secret ?',1),(17.0,'Un'),(17.12,'régime.',1)),M(c['g7'],(17.92,'110'),(18.26,'kilos',1),(18.6,'en'),(18.75,'moins.')),
 M(c['g8'],(19.38,'Même'),(19.66,'le'),(19.85,'toit'),(20.1,'est'),(20.25,'en'),(20.42,'carbone.',1)),
 M(c['g9'],(21.35,'On'),(21.48,'ouvre'),(21.76,'la'),(21.9,'porte.',1)),M(24.1,(22.68,'Pas'),(22.82,'de'),(22.94,'climatisation.',1)),M(c['g10'],(24.16,'Pas'),(24.3,'de'),(24.44,'radio.',1)),
 M(26.0,(25.1,'La'),(25.24,'musique ?',1)),M(c['g12'],(26.02,'Elle'),(26.28,'est'),(26.4,'sous'),(26.68,'le'),(26.82,'capot.',1)),
 M(28.72,(27.6,'Six',1),(27.84,'cylindres.')),M(c['g13'],(28.74,'Et'),(28.86,'zéro',1),(29.24,'turbo.',1)),
 M(c['g14'],(30.3,'On'),(30.44,'sort'),(30.78,'le'),(30.96,'moteur.',1)),M(33.7,(31.74,'Presque'),(32.02,'8 000',1),(32.6,'tours'),(32.9,'par'),(33.12,'minute !')),
 M(c['g1'],(35.36,'Élu'),(35.72,'moteur'),(36.28,'de'),(36.44,"l'année,",1),(37.0,'en'),(37.28,'2001.',1)),
 M(V_['tu']-.02,(38.46,'Si'),(38.62,'tu'),(38.76,'roules'),(38.96,'en'),(39.06,'BM…',1)),M(c['g17'],(V_['tu'],'tu'),(V_['tu']+.1,'le'),(V_['tu']+.22,'savais'),(V_['tu']+.5,'déjà.',1)),
 M(V_['bm']-.02,(V_['et'],'Et'),(V_['et']+.1,'toi,',1),(V_['et']+.55,"t'es"),(V_['et']+.68,'quelle'),(V_['et']+.8,'équipe ?',1)),M(END,(V_['bm'],'BM,',1),(V_['merc'],'Mercedes…',1),(V_['audi']-.4,'ou'),(V_['audi'],'Audi ?',1))],
 flash=[4.9,15.1],silence=[33.62,35.2],cam_jobs=['/root/le-dossier/csl/%s.json'%q for q in 'ERSF'])
_p='/root/le-dossier/jobs/2026-12-30-B/timeline.json';_t=_j.load(open(_p))
for s in _t['shots']: i=s['anim'];s['k0']=K0.get(i,0);s['n']=min(NFX[i],s['k0']+round((nx[i]-c[i])*60))
def pose(t,i,k0,te,**k):  # plan réutilisé : départ t, clip i à partir de l'image k0, fin te
  m=max(int(f[-8:-4]) for f in _g.glob('/root/le-dossier/jobs/2026-12-30-B/stills/%s_*.png'%i))
  o=[s for s in _t['shots'] if s['t']==t];b=dict(o[0]) if o else dict([s for s in _t['shots'] if s['t']<t][-1])
  for q in('trails','lum','shake'): b.pop(q,None)
  b.update(t=t,anim=i,img=i+'_%04d'%(k0+1),k0=k0,n=min(m,k0+round((te-t)*60)),**k);_t['shots']=sorted([s for s in _t['shots'] if s['t']!=t]+[b],key=lambda s:s['t'])
def coupe(t,te): s=[s for s in _t['shots'] if s['t']==t][0];s['n']=min(s['n'],s.get('k0',0)+round((te-t)*60))
coupe(0,1.4);pose(1.4,'f16',0,3.42,trails=1,shake=.8,tr='droite',lum=[[1.4,1.2],[3.42,1.2]]);_t['shots'][0]['lum']=[[0,1.25],[1.4,1.25]]
coupe(6.15,7.75);pose(7.75,'g15',0,9.3,trails=1,shake=.7,tr='gauche')
pose(25.0,'g4',104,26.0,trails=1,shake=1.0)
coupe(G17,V_['bm']);pose(V_['bm'],'f1',72,END,trails=1,shake=.7,tr='droite',lum=[[42,1.2],[45,1.2]])
S_=_t['shots']
for q,s in enumerate(S_):  # pas d'interpolation si assez de vraies images
  m=max(int(f[-8:-4]) for f in _g.glob('/root/le-dossier/jobs/2026-12-30-B/stills/%s_*.png'%s['anim']));d=round(((S_[q+1]['t'] if q+1<len(S_) else END)-s['t'])*60);s['n']=min(m,s.get('k0',0)+d+1);print(s['anim'],s['t'],'exact' if s['n']==s.get('k0',0)+d+1 else 'interpole %d/%d'%(s['n']-s.get('k0',0),d))
_t.update(fil=0,risers=[4.9,33.5],riser_vol=.25,whoosh_vol=.2,pop_vol=.13,voix_gain=2.0,tr_d=.18,boom_vol=.25,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[0,'m3_depart',.30],[1.4,'f360_gaz2',.42],[3.45,'m3_accel',.28],[4.92,'impact0',.4],[6.2,'clic0',.3],[9.35,'f360_gaz',.32],[11.3,'argent0',.35],[12.6,'nurburg',.42],[15.1,'tampon0',.7],[17.75,'impact0',.35],[21.35,'clic0',.6],[22.68,'clic0',.4],[24.16,'clic0',.4],[26.0,'z3_start',.32],[28.72,'impact0',.3],[30.35,'cles0',.5],[33.5,'m3_vitesses',1.0],[38.2,'m3_accel',.28],[V_['bm'],'impact0',.35]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,len(_t['overlays']))
