exec(open('/root/le-dossier/bin/tl_24.py').read().split("out2('B'")[0].replace('2026-12-24-','2026-12-26-'))
NF=dict(f1=200,f16=108,f14=118,f6=66,d1=84,d15=50,d11=50,c1=78,c2=62,c3=100,c4=60,c5=92,c6=44,c7=92,c8=100,c9=88,c10=48,c11=66,c12=62,c12b=62,c13=66,c14=100);NV=()
Q=dict(shake=1.2);V=dict(trails=1,shake=2.0)
c=[3.4,5.25,6.4,10.29,13.2,17.08,19.31,20.9,21.92,25.65,28.26,31.48,33.26,35.0,37.0];END=39.1
TR=dict(zip(c,['droite','gauche','droite','avant','gauche','avant','bas','haut','gauche','bas','tourne','droite','avant','gauche','avant']))
B=lambda t0,t1,x,s=54:dict(P(t0,t1,x,s),y=1640)
def C2(t0,t1,x,s=88): return dict(P(t0,t1,x,s),y=1500)
out2('C',END,'RENDU 3D BLENDER · MODÈLES CC BY / SKETCHFAB :\nXRAY_COLLECTION, AUTONGRAPHIC, REITAXAC, ANATOLIANSTUDIOS',[
 an(0,'f1',dy=370,z=(1.0,1.03),shake=1.0),an(c[0],'c13',dy=0,z=(1.02,1.08),**V),an(c[1],'c2',dy=0,z=(1.0,1.04)),an(c[2],'c3',dy=0,z=(1.02,1.06),**V),an(c[3],'c12',dy=0,z=(1.0,1.06)),an(c[4],'c12b',dy=60,z=(1.0,1.05)),
 an(c[5],'c4',dy=0,z=(1.0,1.05)),an(c[6],'c5',dy=0,z=(1.0,1.05)),an(c[7],'f6',dy=170,z=(1.0,1.06)),an(c[8],'c7',dy=110,z=(1.05,1.2)),an(c[9],'c8',dy=0,z=(1.1,1.2),**Q),an(c[10],'c9',dy=0,z=(1.05,1.2)),
 an(c[11],'f16',dy=60,z=(1.0,1.03),**V),an(c[12],'d11',dy=60,z=(1.0,1.04)),an(c[13],'f14',dy=170,z=(1.02,1.08)),an(c[14],'d15',dy=370,z=(1.0,1.0))],[
 T(0,1.95,('NE LA DÉFIE','w'),('JAMAIS','r'),sizes=[130,190],inst=1),T(2.0,c[0],('TU VAS','w'),('PERDRE','r'),sizes=[150,220],inst=1),TI(0,c[0],'SIMULATION 3D · SUPRA PRÉPARÉE, 1 000 CH'),
 T(c[0],c[1],('FAST AND','w'),('FURIOUS','r'),sizes=[185,250],inst=1),C2(3.75,c[1],'POUR LA FAMILLE',110),
 T(c[1],c[2],('TOYOTA','w'),('SUPRA MK4','r'),sizes=[170,215],inst=1),
 T(c[2],8.45,('330 CH','r'),("D'ORIGINE, EN EUROPE",'w'),sizes=[280,112],inst=1),T(8.5,c[3],('250 KM/H','r'),('BRIDÉE','w'),sizes=[225,190],inst=1),dict(type='count',t0=6.5,t1=c[3],a=0,b=250,ramp=2.6,y=1480,size=190),
 T(c[3],c[4],('AU JAPON','w'),('« 280 CH »','r'),sizes=[190,215],inst=1),C2(11.3,c[4],'CHIFFRE OFFICIEL',96),
 T(c[4],15.95,('PACTE ENTRE','w'),('CONSTRUCTEURS','r'),sizes=[160,160],inst=1),C2(14.6,15.95,'JAMAIS PLUS… SUR LE PAPIER',88),T(16.0,c[5],('PROMIS','w'),('JURÉ','r'),sizes=[150,220],inst=1),
 T(c[5],c[6],('SON VRAI','w'),('SECRET','r'),sizes=[170,275],inst=1),
 T(c[6],c[7],('LE','w'),('2JZ','r'),sizes=[120,330],inst=1),B(19.5,c[7],'6 EN LIGNE · 3 LITRES · VERSION PRÉPARÉE',54),
 T(c[7],c[8],('ON LE','w'),('SORT','r'),sizes=[120,190],inst=1),
 T(c[8],23.6,("D'ORIGINE",'w'),('2 TURBOS','r'),sizes=[160,230],inst=1),T(23.65,c[9],('ICI, UN SEUL','w'),('ÉNORME','r'),sizes=[160,265],inst=1),
 T(c[9],c[10],('BLOC EN','w'),('FONTE','r'),sizes=[170,300],inst=1),C2(26.9,c[10],'UN COFFRE-FORT',110),
 T(c[10],29.95,('MOTEUR','w'),('RENFORCÉ','r'),sizes=[180,240],inst=1),T(30.0,c[11],('+ DE 1 000','r'),('CHEVAUX','w'),sizes=[215,190],inst=1),dict(type='count',t0=28.4,t1=c[11],a=330,b=1000,ramp=1.7,y=1500,size=200,fmt='%d CH'),
 T(c[11],c[12],('× 3','r'),("LA PUISSANCE D'USINE",'w'),sizes=[250,112],inst=1),
 T(c[12],c[13],('TU','w'),('MONTES ?','r'),sizes=[170,250],inst=1),
 T(c[13],c[14],('CETTE SUPRA','w'),('DE 1993','r'),sizes=[165,230],inst=1),T(c[14],END,('OU LA','w'),('SUPERCAR ?','r'),sizes=[130,170],inst=1),B(37.15,END,'ÉCRIS-LE EN COMMENTAIRE',84)],
 flash=[.88,c[7]+.05,30.0],silence=[29.72,29.98],cam_jobs=['/root/le-dossier/jobs/t26/%s.json'%q for q in ('C1','C2','C3','C4','C5','C6','C7','C8','D1','D2','F1','F2','F3')])
import json as _j
_p='/root/le-dossier/jobs/2026-12-26-C/timeline.json';_t=_j.load(open(_p));_t.update(riser_vol=.3,whoosh_vol=.25,voix_gain=2.0,tr_d=.18,boom_vol=.15,impact_vol=.18,extra=[[.86,'gaz0',.5],[.95,'moteur0',.2],[c[1]+.05,'pop1',.3],[c[2]+.05,'moteur0',.15],[12.0,'impact0',.2],[c[5]+.35,'pop1',.3],[c[9]+.55,'impact0',.42],[c[11]+.05,'gaz0',.3],[c[11]+.05,'moteur0',.18],[c[12]+.1,'pop0',.3],[c[13]+1.75,'impact0',.24],[c[14]+.1,'feu0',.2]]);_j.dump(_t,open(_p,'w'),ensure_ascii=False)
