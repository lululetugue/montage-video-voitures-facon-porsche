exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-31-'))
import json as _j
END=38.0
NFX={x['id']:x['n'] for q in 'ERS' for x in _j.load(open('/root/le-dossier/m5/%s.json'%q))['shots']}
c=dict(h1=0,h2=2.58,h3=4.66,h4=6.15,h5=8.48,h6=10.78,h7=13.85,h8=16.22,h9=18.28,h10=20.05,h11=21.22,h12=23.32,h13=25.25,h14=26.55,h15=28.3,h16=29.75,h17=31.86,h18=33.76);I=list(c);nx=dict(zip(I,[c[i] for i in I[1:]]+[END]));NV=()
K0=dict(h3=8,h14=60,h7=20,h15=30);NF=dict(NFX)
for i in I: assert (nx[i]-c[i])*60+K0.get(i,0)<=NFX[i]*1.02,(i,(nx[i]-c[i])*60,NFX[i])
TR=dict(zip([c[i] for i in I][1:],['avant','haut','avant','gauche','droite','arriere','avant','gauche','avant','avant','droite','arriere','avant','avant','gauche','droite','avant']))
A=lambda i,**k:an(c[i],i,**dict(dict(z=(1.0,1.03)),**k))
B=lambda t0,t1,x,s=54,y=1620:dict(P(t0,t1,x,s),y=y)
M=lambda t1,*m,**k:dict(type='mots',t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
FX=lambda o:dict(o,fixe=1)
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nTOBSHA.2011 · ALIEEEN · ALTROUS',[
 A('h1',trails=1,shake=.8),A('h2'),A('h3'),A('h4',trails=1,shake=1.6),A('h5'),A('h6',trails=1,shake=.8),A('h7'),A('h8',trails=1,shake=.9),A('h9'),A('h10'),A('h11'),A('h12',trails=1,shake=.8),A('h13'),A('h14',shake=1.4),A('h15',trails=1,shake=1.6),A('h16'),A('h17',trails=1,shake=.7),A('h18',trails=1,shake=.7)],[
 FX(T(0,c['h2'],('TA BM TE CACHE','w'),('107 CHEVAUX','r'),sizes=[165,230],inst=1)),B(-.6,c['h2'],'BMW M5 E60',60),
 T(c['h2'],3.96,('AU DÉMARRAGE','w'),sizes=[190],inst=1),FX(T(3.98,c['h3'],('AU DÉMARRAGE','w'),('400 CH','r'),sizes=[150,340],inst=1)),B(c['h2'],c['h3'],'RÉGLAGE PAR DÉFAUT, DIXIT BMW',52),
 T(c['h3'],5.6,('UN','w'),('BOUTON','r'),sizes=[150,320],inst=1),T(5.62,c['h4'],('ET','w'),('BOUM','r'),sizes=[150,380],inst=1),
 dict(type='count',t0=c['h4'],t1=7.34,a=400,b=507,ramp=.55,y=400,size=330,fmt='%d CH',red=1),B(c['h4'],7.34,'+107 CH · BOUTON POWER',58),
 T(7.38,c['h5'],('BMW','w'),('M5','r'),sizes=[190,400],inst=1),T(c['h5'],c['h6'],('BMW M5','w'),('E60','r'),sizes=[190,380],inst=1),B(c['h5'],c['h6'],'LANCÉE EN 2004 · V10 5.0',56),
 T(c['h6'],12.72,('TON POTE :','w'),('LAMBORGHINI','r'),sizes=[150,240],inst=1),FX(T(12.76,c['h7'],('LAMBORGHINI','w'),('500 CH','r'),sizes=[170,340],inst=1)),B(c['h6'],c['h7'],'GALLARDO, PREMIÈRE VERSION',52),
 FX(T(c['h7'],15.28,('TOI :','w'),('4 PORTES','r'),sizes=[150,290],inst=1)),T(15.3,c['h8'],('BÉBÉ','w'),('À BORD','r'),sizes=[220,290],inst=1),
 FX(T(c['h8'],c['h9'],('BM  507 CH','w'),('LAMBO  500 CH','r'),sizes=[230,190],inst=1)),B(c['h8'],c['h9'],'+7 CH POUR LA BERLINE',58),
 T(c['h9'],c['h10'],("C'EST POUR",'w'),('LA FAMILLE','r'),sizes=[170,260],inst=1),dict(type='stamp',t0=19.1,t1=c['h10'],text='FAMILY.',size=170,y=1500,rot=8),
 T(c['h10'],c['h11'],('ON OUVRE','w'),('LE CAPOT','r'),sizes=[170,270],inst=1),
 FX(T(c['h11'],22.24,('10','r'),('CYLINDRES','w'),sizes=[340,190],inst=1)),FX(T(22.26,c['h12'],('0','r'),('TURBO','w'),sizes=[340,230],inst=1)),B(c['h11'],c['h12'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['h12'],c['h13'],('COMME LA','w'),('FORMULE 1','r'),sizes=[160,280],inst=1),B(c['h12'],c['h13'],"V10 EN F1 JUSQU'EN 2005",56),
 T(c['h13'],c['h14'],('ON LE SORT','r'),sizes=[190],inst=1),dict(type='count',t0=c['h14'],t1=c['h15'],a=1000,b=8250,ramp=1.3,y=400,size=180,fmt='%d TR/MIN',red=1),B(c['h14'],c['h15'],'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',48,1660),
 T(c['h15'],c['h16'],('ÉCOUTE','w'),('ÇA','r'),sizes=[200,360],inst=1),B(27.7,c['h15'],"VRAI SON D'UNE BMW M6",56,1560),B(c['h15'],c['h16'],"VRAI SON D'UNE BMW M6",60),
 T(c['h16'],30.86,("MOTEUR DE L'ANNÉE",'w'),sizes=[150],inst=1),FX(T(30.88,c['h17'],("MOTEUR DE L'ANNÉE",'w'),('2005 + 2006','r'),sizes=[140,250],inst=1)),B(c['h16'],c['h17'],'LE V10 DE LA M5 · TOUTES CATÉGORIES',50),
 T(c['h17'],33.1,('TU ROULES','w'),('EN BM ?','r'),sizes=[180,300],inst=1),T(33.12,c['h18'],('RESPECT','r'),sizes=[320],inst=1),
 T(c['h18'],35.3,('TON','w'),('ÉQUIPE ?','r'),sizes=[170,300],inst=1),T(35.32,36.04,('BM','w'),sizes=[330],inst=1),T(36.06,END,('BM','w'),('OU LAMBO ?','r'),sizes=[250,270],inst=1),B(35.32,END,'OU MERCEDES ? AUDI ? ÉCRIS TON CAMP',56),
 M(c['h2'],(.1,'Ta'),(.28,'BM',1),(.86,'te'),(1.04,'cache'),(1.58,'107'),(2.08,'chevaux.',1)),
 M(c['h3'],(2.66,'Au'),(2.76,'démarrage,',1),(3.52,'elle'),(3.7,"t'en"),(3.82,'donne'),(4.0,'400.',1)),
 M(5.44,(4.72,'Un'),(4.9,'bouton…',1)),M(c['h4'],(5.46,'et'),(5.62,'boum :',1)),M(7.34,(6.16,'507 !',1)),
 M(c['h5'],(7.4,'BMW'),(8.36,'M5.',1)),M(c['h6'],(9.6,'La'),(9.78,'E60.',1)),
 M(12.74,(10.84,'Ton'),(11.04,'pote',1),(11.4,'arrive'),(11.78,'en'),(11.9,'Lamborghini.',1)),M(c['h7'],(12.84,'500'),(13.3,'chevaux.',1)),
 M(15.28,(13.9,'Toi ?',1),(14.38,'Quatre'),(14.72,'portes.',1)),M(c['h8'],(15.32,'Bébé',1),(15.62,'à'),(15.74,'bord.')),
 M(c['h9'],(16.32,'Et'),(16.78,'7',1),(17.08,'chevaux'),(17.44,'de'),(17.56,'plus',1),(17.82,'que'),(17.96,'lui !')),
 M(c['h10'],(18.36,"C'est"),(18.62,'pour'),(19.08,'la'),(19.22,'famille.',1)),
 M(c['h11'],(20.12,'On'),(20.34,'ouvre'),(20.58,'le'),(20.72,'capot.',1)),M(22.24,(21.26,'Dix',1),(21.42,'cylindres.')),M(c['h12'],(22.26,'Zéro',1),(22.64,'turbo.')),
 M(c['h13'],(23.38,'Comme'),(23.6,'la'),(23.74,'Formule 1,',1),(24.56,'à'),(24.64,"l'époque.")),
 M(26.58,(25.34,'On'),(25.48,'sort'),(25.82,'le'),(25.94,'moteur.',1)),M(c['h15'],(26.62,'Écoute-le'),(27.08,'hurler !',1)),
 M(30.88,(29.8,'Moteur'),(30.2,'de'),(30.32,"l'année.",1)),M(c['h17'],(30.9,'Deux',1),(31.06,'fois'),(31.24,'de'),(31.34,'suite.')),
 M(33.1,(31.94,'Tu'),(32.1,'roules'),(32.3,'en'),(32.42,'BM ?',1)),M(c['h18'],(33.12,'Respect.',1)),
 M(35.3,(33.86,'Alors,'),(34.42,'ton'),(34.58,'équipe ?',1)),M(END,(35.32,'BM…',1),(36.04,'ou'),(36.12,'Lamborghini ?',1))],
 flash=[6.15,19.1],silence=[],cam_jobs=['/root/le-dossier/m5/%s.json'%q for q in 'ERS'])
_p='/root/le-dossier/jobs/2026-12-31-A/timeline.json';_t=_j.load(open(_p))
for s in _t['shots']: i=s['anim'];s['k0']=K0.get(i,0);s['img']=i+'_%04d'%(s['k0']+1);s['n']=min(NFX[i],s['k0']+round((nx[i]-c[i])*60)+1);print(i,s['t'],s['k0'],s['n'],s.get('tr'))
_t.update(fil=0,risers=[6.15,27.6],riser_vol=.25,whoosh_vol=.2,pop_vol=.13,voix_gain=2.0,tr_d=.18,boom_vol=.25,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[0,'m6_demarre',.34],[3.98,'impact0',.3],[5.62,'clic0',.8],[5.66,'impact0',.45],[6.15,'m6_passage',.38],[8.48,'impact0',.25],[10.8,'f360_gaz',.28],[14.75,'clic0',.6],[15.3,'pop0',.6],[16.25,'m3_accel',.24],[19.1,'tampon0',.7],[20.08,'clic0',.6],[22.26,'impact0',.3],[23.34,'nurburg',.34],[25.3,'cles0',.5],[27.55,'m6_hurle',1.0],[30.88,'tampon0',.5],[31.9,'m6_passage',.22],[33.12,'impact0',.4],[36.06,'impact0',.35]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,len(_t['overlays']))
