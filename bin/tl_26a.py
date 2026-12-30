exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-26-'))
NF=dict(a3b=78,a13b=80,a15=78,a0b=78,a12b=74,a0=78,a1=66,a2=80,a3=78,a4=84,a5=90,a6=88,a7=66,a8=64,a9=66,a10=80,a11=100,a12=74,a13=80,a14=48);NV=()
Q=dict(shake=1.4);V=dict(trails=1,shake=2.0,wheels=['mu'])
c=[2.75,5.15,8.36,11.11,14.33,15.85,17.39,20.49,22.69,26.72,29.58,32.84,36.63];END=39.8
TR=dict(zip(c,['gauche','avant','bas','tourne','droite','haut','bas','gauche','avant','droite','arriere','avant','tourne-']))
SM=[dict(q='mu',noz=[[-2.3,-.6,.42],[-2.3,.6,.42]],a=.2,rate=130,v=1.4,life=1.1,max=.55)]
B=lambda t0,t1,x,s=50:dict(P(t0,t1,x,s),y=1640)
out2('A',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nHOMICIVAN53, TONIELPRO520',[
 an(0,'a0b',dy=120,z=(1.12,1.0),gain=1.18),an(c[0],'a1',dy=100,z=(1.06,1.14),gain=1.1,**V),an(c[1],'a2',dy=140,z=(1.0,1.04),gain=1.1,**Q),an(c[2],'a3b',dy=60,z=(1.0,1.05),gain=1.1,**Q),an(c[3],'a4',dy=90,z=(1.02,1.16),jets=SM,gain=1.08),
 an(c[4],'a14',dy=140,z=(1.02,1.14),**dict(shake=2.6)),an(c[5],'a5',dy=210,z=(1.0,1.05),gain=1.08,**Q),an(c[6],'a6',dy=60,z=(1.0,1.06)),an(c[7],'a7',dy=120,z=(1.05,1.16)),an(c[8],'a15',dy=130,z=(1.0,1.1),**Q),
 an(c[9],'a12b',dy=110,z=(1.02,1.1),**V),an(c[10],'a10',dy=130,z=(1.02,1.12)),an(c[11],'a11',14,100,dy=100,z=(1.0,1.08),gain=1.1,**Q),an(c[12],'a13b',dy=150,z=(1.0,1.1),gain=1.08)],[
 T(0,c[0]-.05,('ACHÈTE 1 MUSTANG','w'),('PAIES-EN 2,5','r'),sizes=[135,195],inst=1),dict(P(.6,c[0]-.05,'60 000 € + 90 000 € DE TAXE',74),y=1480),TI(0,c[0]-.05,'SIMULATION 3D · MODÈLES ILLUSTRATIFS'),
 T(c[0],c[1],('FORD MUSTANG GT','w'),('≈ 60 000 €','r'),sizes=[135,210],inst=1),dict(P(3.5,c[1],'NEUVE, SANS LA TAXE',84),y=1480),
 T(c[1],6.5,('LA TAXE AU','w'),('1ER JANVIER','r'),sizes=[165,205],inst=1),T(6.5,c[2],('LA TAXE','w'),('90 000 €','r'),sizes=[170,235],inst=1),dict(P(6.7,c[2],'MAXIMUM 2027 · CIBS, ART. L421-62',62),y=1620),
 T(c[2],c[3],('TAXE','r'),('PLUS CHÈRE QUE LA VOITURE','w'),sizes=[260,100],inst=1),dict(P(9.7,c[3],'NON, CE N\'EST PAS UNE BLAGUE',72),y=1500),
 T(c[3],12.3,('ÇA S\'APPELLE','w'),('LE MALUS','r'),sizes=[140,230],inst=1),T(12.35,c[4],('+ ÇA POLLUE','w'),('+ TU PAIES','r'),sizes=[165,200],inst=1),B(c[3],c[4],'VOITURES NEUVES, À L\'IMMATRICULATION'),
 T(c[4],c[5],('MOTEUR V8','w'),('≈ 275 g DE CO2','r'),sizes=[180,165],inst=1),
 T(c[5],c[6],('ELLE EXPLOSE','w'),('LE PLAFOND','r'),sizes=[165,200],inst=1),
 T(c[6],c[7],('LA TAXE =','w'),('6 SANDERO','r'),sizes=[165,215],inst=1),dict(P(18.9,c[7],'NEUVES, DÈS ≈ 14 000 €',84),y=1500),dict(P(18.0,c[8],'MODÈLE ILLUSTRATIF · PRIX DE BASE HORS MALUS',50),y=1640),
 T(c[7],c[8],('ET IL RESTE','w'),("L'ESSENCE",'r'),sizes=[165,230],inst=1),
 T(c[8],24.75,('MÊME LA SANDERO','w'),('EST TAXÉE','r'),sizes=[130,215],inst=1),T(24.8,c[9],('SANDERO ESSENCE','w'),('≈ 650 €','r'),sizes=[130,250],inst=1),dict(P(25.2,c[9],'EN 2027, CONTRE ≈ 330 € EN 2026',68),y=1520),
 T(c[9],c[10],('EN ALLEMAGNE','w'),('0 €','r'),sizes=[150,300],inst=1),dict(P(27.7,c[10],"À L'ACHAT (HORS TAXE ANNUELLE)",68),y=1500),
 T(c[10],c[11],('LE PIÈGE','r'),("LA DATE D'IMMATRICULATION",'w'),sizes=[230,100],inst=1),dict(type='cercle',t0=31.2,t1=c[11]-.12,x=540,y=1078,rx=205,ry=125),dict(P(31.5,c[11],'PAS LA DATE DE COMMANDE',80),y=1500),
 T(c[11],34.75,('COMMANDÉE HIER','w'),('LIVRÉE EN JANVIER','r'),sizes=[135,135],inst=1),T(34.8,c[12],('TU PERDS','w'),('10 000 €','r'),sizes=[190,240],inst=1),dict(P(35.2,c[12],'80 000 € EN 2026 → 90 000 € EN 2027',62),y=1620),
 T(c[12],38.05,('CETTE TAXE :','w'),('NORMALE ?','r'),sizes=[165,210],inst=1),T(38.1,END,('OU','w'),('ABUSÉE ?','r'),sizes=[150,260],inst=1),dict(P(37.5,END,'ÉCRIS-LE EN COMMENTAIRE',88),y=1610)],
 flash=[6.5,16.3,34.8],silence=[34.5,34.78],cam_jobs=['/root/le-dossier/jobs/t26/A%d.json'%q for q in range(1,15)])
import json as _j
_p='/root/le-dossier/jobs/2026-12-26-A/timeline.json';_t=_j.load(open(_p));_t.update(riser_vol=.42,whoosh_vol=.25,voix_gain=2.0,tr_d=.18,boom_vol=.2,impact_vol=.24,extra=[[1.35,'impact0',.24],[c[0]+.05,'moteur0',.13],[c[3]+.1,'moteur0',.12],[c[4]+.05,'moteur0',.09],[c[8]+1.2,'impact0',.24],[c[9]+.05,'moteur0',.13]]);_j.dump(_t,open(_p,'w'),ensure_ascii=False)
