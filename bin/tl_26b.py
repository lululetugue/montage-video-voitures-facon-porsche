exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-26-'))
NF=dict(b0=82,b1=84,b2=94,b3=74,b4=90,b5=70,b6=64,b7=76,b8=74,b9=100,b9b=72,b10=74,b11=64,b12=68,b13=86);NV=()
Q=dict(shake=1.4);V=dict(trails=1,shake=2.0,wheels=['f1'])
c=[2.87,6.06,9.35,11.96,15.29,17.81,20.03,22.79,25.39,29.25,31.98,34.38,36.86];END=40.4
TR=dict(zip(c,['avant','gauche','haut','bas','avant','bas','gauche','tourne','droite','avant','arriere','gauche','avant']))
B=lambda t0,t1,x,s=50:dict(P(t0,t1,x,s),y=1640)
out2('B',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nSPSVISION, NEELAMDEVI, MUNTASHIR_AL_ABID',[
 an(0,'b0',dy=110,z=(1.02,1.1)),an(c[0],'b1',dy=90,z=(1.0,1.06),**Q),an(c[1],'b2',dy=110,z=(1.02,1.1),**V),an(c[2],'b3',dy=110,z=(1.0,1.05)),an(c[3],'b4',dy=130,z=(1.12,1.22)),
 an(c[4],'b5',dy=100,z=(1.0,1.05),**dict(shake=2.4)),an(c[5],'b6',dy=80,z=(1.0,1.06),**Q),an(c[6],'b7',dy=120,z=(1.04,1.12)),an(c[7],'b9b',dy=100,z=(1.0,1.08),**Q),an(c[8],'b9',dy=130,z=(1.02,1.14)),
 an(c[9],'b10',dy=100,z=(1.0,1.08),**V),an(c[10],'b11',dy=100,z=(1.0,1.06),**dict(shake=1.8)),an(c[11],'b12',dy=110,z=(1.02,1.08),**Q),an(c[12],'b13',dy=90,z=(1.0,1.1))],[
 T(0,1.5,('TU PAIES','w'),('9 MILLIONS $','r'),sizes=[170,190],inst=1),T(1.55,c[0]-.05,('TU REPARS','w'),('À PIED','r'),sizes=[170,280],inst=1),TI(0,c[0]-.05,'SIMULATION 3D · MODÈLES ILLUSTRATIFS'),
 T(c[0],c[1],('VENDUE','r'),('ABOU DABI, 9 DÉCEMBRE','w'),sizes=[250,115],inst=1),dict(P(3.6,c[1],'9 005 000 $ FRAIS COMPRIS',80),y=1500),B(4.2,c[1],"SOURCE : RM SOTHEBY'S",52),
 T(c[1],c[2],('F1 McLAREN','w'),('2027','r'),sizes=[175,290],inst=1),
 T(c[2],c[3],('PAS ENCORE','w'),('CONSTRUITE','r'),sizes=[175,205],inst=1),dict(type='check',t0=10.1,t1=c[3],y=1330,rows=['PAYÉE','EXISTE… UN JOUR']),
 T(c[3],13.65,('CHOISIS','w'),('TON PILOTE','r'),sizes=[190,215],inst=1),T(13.7,c[4],('NORRIS','w'),('OU PIASTRI ?','r'),sizes=[200,205],inst=1),
 T(c[4],16.75,('ELLE PART','w'),('COURIR…','r'),sizes=[170,240],inst=1),T(16.8,c[5],('SANS','w'),('LUI','r'),sizes=[190,330],inst=1),
 T(c[5],c[6],('LIVRAISON','w'),('FIN 2029','r'),sizes=[175,240],inst=1),
 T(c[6],20.95,('3 ANS','r'),sizes=[330],inst=1),T(21.0,c[7],('TON COLIS PERDU','w'),('VA PLUS VITE','r'),sizes=[135,190],inst=1),dict(type='etoiles',t0=21.5,t1=c[7],y=1500),
 T(c[7],c[8],('McLAREN PROTÈGE','w'),('SES SECRETS','r'),sizes=[135,195],inst=1),
 T(c[8],27.75,('EN ATTENDANT :','w'),('UNE FAUSSE','r'),sizes=[145,210],inst=1),T(27.8,c[9],('ELLE NE','w'),('ROULE PAS','r'),sizes=[170,235],inst=1),dict(type='sign',t0=27.85,t1=c[9],y=1470,r=150),dict(P(26.3,27.75,'À LOUER, SI DISPONIBLE',80),y=1500),
 T(c[9],c[10],('EN CADEAU :','w'),('GRANDS PRIX','r'),sizes=[165,210],inst=1),dict(type='carte',t0=30.0,t1=c[10],y=1440,lignes=[('ACCÈS VIP',120,'white'),('GRANDS PRIX 2027',66,(225,30,38)),('SPECTATEUR SEULEMENT',56,'white')]),
 T(c[10],c[11],("CELLE D'AVANT",'w'),('11,5 M$','r'),sizes=[145,270],inst=1),B(33.0,c[11],"F1 2026, VENDUE EN DÉCEMBRE 2025"),
 T(c[11],c[12],("C'EST PRESQUE",'w'),('UNE PROMO','r'),sizes=[145,225],inst=1),
 T(c[12],39.2,('PAYER MAINTENANT','w'),('ROULER DANS 3 ANS','r'),sizes=[125,130],inst=1),T(39.25,END,('TOI ?','w'),('OUI OU NON','r'),sizes=[190,205],inst=1),dict(P(38.4,END,'ÉCRIS-LE EN COMMENTAIRE',88),y=1500)],
 flash=[1.5,c[8],35.0],silence=[],cam_jobs=['/root/le-dossier/jobs/t26/B%d.json'%q for q in range(1,11)])
import json as _j
_p='/root/le-dossier/jobs/2026-12-26-B/timeline.json';_t=_j.load(open(_p));_t.update(riser_vol=.3,whoosh_vol=.25,voix_gain=2.0,tr_d=.18,boom_vol=.2,impact_vol=.24,extra=[[c[0]+.42,'impact0',.3],[c[0]+1.9,'impact0',.24],[c[1]+.05,'moteur0',.13],[c[4]+.6,'moteur0',.2],[c[5]+.45,'impact0',.2],[c[7]+.4,'impact0',.2],[c[9]+.05,'moteur0',.13],[c[10]+.05,'moteur0',.12]]);_j.dump(_t,open(_p,'w'),ensure_ascii=False)
