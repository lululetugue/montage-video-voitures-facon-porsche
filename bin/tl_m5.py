exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-31-'))
import json as _j
END=38.7
NN=dict(zip(['h%d'%i for i in range(1,19)],[174,162,120,144,192,228,180,162,114,102,174,150,102,174,156,180,156,262]))
Q=[('h1',0,0),('h2',2.83,0),('h3',4.95,0),('h4',6.72,0),('h5',8.5,103),('h6',9.97,0),('h7',13.06,20),('h9',14.54,0),('h8',15.46,0),('h9',17.5,11),('h10',19.2,0),('h11',20.3,0),('h12',23.2,0),('h9',25.05,11),('h13',26.76,40),('h14',27.76,0),('h15',30.64,30),('h16',31.46,0),('h17',33.41,0),('h18',35.31,0)]
NF=dict(NN);NV=();TT=[q[1] for q in Q]+[END]
for q,b in zip(Q,TT[1:]): assert q[2]+(b-q[1])*60<=NN[q[0]]+2,q
TR=dict(zip(TT[1:-1],['avant','haut','avant','gauche','droite','arriere','avant','gauche','droite','avant','avant','droite','avant','arriere','avant','avant','gauche','droite','avant']))
mv={'h1':(1,.8),'h4':(1,1.6),'h6':(1,.8),'h8':(1,.9),'h12':(1,.8),'h14':(0,2.2),'h15':(1,2.6),'h17':(1,.7),'h18':(1,.7)}
def A(i,t): 
  k=dict(z=(1.0,1.03))
  if i in mv:
    if mv[i][0]: k['trails']=1
    k['shake']=mv[i][1]
  if t==25.05: k['z']=(1.12,1.3)
  return an(t,i,**k)
B=lambda t0,t1,x,s=66,y=1645:dict(P(t0,t1,x,s),y=y)
M=lambda t1,*m,**k:dict(type='mots',t0=m[0][0],t1=t1,mots=[[a,b,int(len(r)>0)] for a,b,*r in m],**k)
FX=lambda o:dict(o,fixe=1)
W=lambda t0,t1,a,b=None,s=(170,270):T(t0,t1,(a,'w'),(b,'r'),sizes=list(s),inst=1) if b else T(t0,t1,(a,'w'),sizes=[s[0]],inst=1)
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nTOBSHA.2011 · ALIEEEN · ALTROUS',[A(i,t) for i,t,_ in Q],[
 FX(W(0,2.83,'CETTE BM TE CACHE','107 CHEVAUX',(148,230))),B(-.6,2.83,'DEVINE LAQUELLE',70),
 W(2.83,3.5,'AU DÉMARRAGE',s=(190,)),FX(W(3.52,4.95,'AU DÉMARRAGE','400 CH',(150,300))),B(2.83,4.95,"RÉGLAGE D'USINE",70),
 W(4.95,5.96,'UN SEUL','BOUTON',(150,320)),W(5.98,6.72,'ET','BOUM',(150,380)),
 dict(type='count',t0=6.72,t1=8.5,a=400,b=507,ramp=.4,y=400,size=330,fmt='%d CH',red=1),B(6.72,8.5,'+107 CH · BOUTON POWER',66),
 W(8.5,9.97,'BMW M5','E60',(190,290)),B(8.5,9.97,'V10 5.0 · PRÉSENTÉE EN 2004',62),
 W(9.97,12.05,'TON POTE :','LAMBORGHINI',(150,240)),FX(W(12.07,13.06,'LAMBORGHINI','500 CH',(170,300))),B(9.97,13.06,'PREMIÈRE GALLARDO',68),
 FX(W(13.06,14.54,'TOI :','4 PORTES',(150,290))),W(14.54,15.46,'BÉBÉ À BORD',s=(210,)),
 FX(T(15.46,17.5,('BM  507 CH','w'),('LAMBO  500 CH','r'),sizes=[230,190],inst=1)),B(15.46,17.5,'+7 CH POUR LA BERLINE',66),
 W(17.5,19.2,"C'EST POUR",'LA FAMILLE',(170,250)),dict(type='stamp',t0=18.44,t1=19.2,text='FAMILY.',size=170,y=1210,rot=-7),
 W(19.2,20.3,'ON OUVRE','LE CAPOT',(170,260)),
 W(20.3,21.4,'10 CYLINDRES',s=(210,)),FX(W(21.42,22.44,'10 CYLINDRES','0 TURBO',(190,270))),W(22.46,23.2,'ZÉRO','EXCUSE',(190,310)),B(20.3,23.2,'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',56,1660),
 W(23.2,25.05,'COMME UNE','FORMULE 1',(160,280)),B(23.2,25.05,'EN 2005, LA F1 ROULE EN V10',62),W(25.05,26.76,'AVEC UN','SIÈGE BÉBÉ',(150,260)),
 T(26.76,27.76,('ON LE SORT','r'),sizes=[190],inst=1),dict(type='count',t0=27.76,t1=30.64,a=1000,b=8250,ramp=2.5,y=400,size=190,fmt='%d TR/MIN',red=1),B(27.76,29.24,'MOTEUR ÉCORCHÉ, SIMPLIFIÉ',56,1660),
 B(29.26,31.46,"VRAI SON D'UNE BMW M6",70),W(30.64,31.46,'ÉCOUTE','ÇA',(190,260)),
 W(31.46,32.46,"MOTEUR DE L'ANNÉE",s=(150,)),FX(W(32.48,33.41,"MOTEUR DE L'ANNÉE",'2005 + 2006',(140,250))),B(31.46,33.41,'TOUTES CATÉGORIES',68),
 W(33.41,34.68,'TU ROULES','EN BM ?',(180,300)),T(34.7,35.31,('RESPECT','r'),sizes=[320],inst=1),
 T(35.31,36.86,('TON','w'),('ÉQUIPE ?','r'),sizes=[170,300],inst=1),W(36.88,37.58,'BM',s=(330,)),W(37.6,END,'BM','OU LAMBO ?',(250,270)),B(36.88,END,'MERCEDES ? AUDI ? ÉCRIS TON CAMP',60),
 M(2.83,(.12,'Cette'),(.48,'BM',1),(1.2,'te'),(1.4,'cache'),(1.98,'107'),(2.32,'chevaux.',1)),
 M(4.95,(2.88,'Au'),(3.0,'démarrage,',1),(3.8,'elle'),(3.96,"t'en"),(4.08,'donne'),(4.26,'400.',1)),
 M(5.96,(4.98,'Un'),(5.16,'seul'),(5.44,'bouton…',1)),M(6.72,(5.98,'et'),(6.16,'boum :',1)),M(7.62,(6.74,'507 !',1)),
 M(9.97,(7.7,"C'est"),(7.88,'la'),(8.12,'M5',1),(9.04,'E60.',1)),
 M(12.05,(10.02,'Ton'),(10.24,'pote',1),(10.6,'arrive'),(10.98,'en'),(11.1,'Lamborghini.',1)),M(13.06,(12.08,'500'),(12.54,'chevaux.',1)),
 M(14.54,(13.12,'Toi ?',1),(13.62,'Quatre'),(13.96,'portes.',1)),M(15.46,(14.56,'Bébé',1),(14.86,'à'),(14.98,'bord.')),
 M(17.5,(15.54,'Et'),(16.0,'7',1),(16.3,'chevaux'),(16.66,'de'),(16.78,'plus',1),(17.04,'que'),(17.18,'lui !')),
 M(19.2,(17.58,"C'est"),(17.84,'pour'),(18.3,'la'),(18.44,'famille.',1)),
 M(20.3,(19.3,'On'),(19.5,'ouvre'),(19.74,'le'),(19.88,'capot.',1)),M(21.4,(20.46,'Dix',1),(20.64,'cylindres.')),M(22.44,(21.42,'Zéro',1),(21.74,'turbo.')),M(23.2,(22.48,'Zéro',1),(22.84,'excuse.',1)),
 M(25.05,(23.62,'Comme'),(23.8,'une'),(23.98,'Formule 1…',1)),M(26.76,(25.16,'avec'),(25.44,'un'),(25.56,'siège',1),(26.02,'bébé.',1)),
 M(28.1,(26.84,'On'),(27,'sort'),(27.32,'le'),(27.44,'moteur.',1)),M(29.22,(28.16,'Écoute-le'),(28.64,'hurler !',1)),
 M(32.46,(31.34,'Moteur'),(31.74,'de'),(31.86,"l'année.",1)),M(33.41,(32.48,'Deux',1),(32.62,'fois'),(32.8,'de'),(32.9,'suite.')),
 M(34.68,(33.48,'Tu'),(33.64,'roules'),(33.84,'en'),(33.96,'BM ?',1)),M(35.31,(34.7,'Respect.',1)),
 M(36.86,(35.42,'Alors,'),(35.98,'ton'),(36.14,'équipe ?',1)),M(END,(36.88,'BM…',1),(37.6,'ou'),(37.72,'Lamborghini ?',1))],
 flash=[6.72,18.44],silence=[],cam_jobs=['/root/le-dossier/m5/%s.json'%q for q in 'ERS'])
_p='/root/le-dossier/jobs/2026-12-31-A/timeline.json';_t=_j.load(open(_p))
assert len(_t['shots'])==len(Q)
for s,q,b in zip(sorted(_t['shots'],key=lambda s:s['t']),Q,TT[1:]): s['k0']=q[2];s['img']=q[0]+'_%04d'%(q[2]+1);s['n']=min(NN[q[0]],q[2]+round((b-q[1])*60)+1)
_t.update(fil=0,risers=[6.72],riser_vol=.25,whoosh_vol=.2,pop_vol=.13,voix_gain=2.0,tr_d=.18,boom_vol=.25,impact_vol=.2,lufs=-10.5,music_bass=-1,extra=[[0,'m6_demarre',.25],[3.52,'impact0',.3],[6.06,'clic0',.8],[6.18,'impact0',.32],[6.72,'m6_passage',.38],[8.5,'impact0',.25],[10.0,'f360_gaz',.28],[14.0,'clic0',.6],[14.56,'pop0',.6],[15.5,'m3_accel',.24],[18.44,'tampon0',.44],[19.24,'clic0',.6],[21.42,'impact0',.3],[22.46,'impact0',.45],[23.24,'nurburg',.34],[26.76,'cles0',.5],[29.16,'m6_hurle',1.25],[32.48,'tampon0',.5],[33.46,'m6_passage',.22],[34.7,'impact0',.4],[37.6,'impact0',.35],[25.1,'tampon0',.6]])
_j.dump(_t,open(_p,'w'),ensure_ascii=False);print(END,len(_t['overlays']))
