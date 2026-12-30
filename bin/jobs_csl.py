# BMW M3 CSL : duel chiffré + blague du pote. PC : LD_BASE=...le_dossier
import json,math,os,sys
B_=os.environ.get('LD_BASE','/root/le-dossier')+'/';P_=B_+'csl/';os.makedirs(P_+'stills',exist_ok=True)
E=lambda x:1-(1-min(1,max(0,x)))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def K(n,f): return [[i/(n-1),(lambda v:[round(q,4) for q in v] if isinstance(v,tuple) else round(v,4))(f(i/(n-1)))] for i in range(n)]
MB=[1.42,0,.50];OP=dict(dl=62,dr=62)
rp=lambda n,a,b:K(n,lambda u:a*u+(b-a)*u*u/2)  # vilebrequin : vitesse a -> b (degrés par plan)
S=[
 # 1 ouverture : la BM arrive en glisse et freine devant nous, phares de la rivale derrière
 dict(id='g1',s=3.8,mb=1,road=K(144,lambda u:26*(1-(1-min(1,u/.62))**2)),steer=K(144,lambda u:-24*math.sin(math.pi*min(1,u/.62))),roll=0,car=dict(loc=K(144,lambda u:(-3.4*(1-min(1,u/.62))**2,1.0*(1-sm(u/.62)),0)),rot=K(144,lambda u:(0,-1.5*sm((u-.50)/.1)*(1-sm((u-.66)/.2)),26*(1-sm((u-.12)/.52))))),cam=[[0,[2.6,-2.0,.42]],[.62,[4.6,-1.7,.48]],[1,[4.7,-1.5,.52]]],look=[[0,[-1.6,.7,.62]],[.62,[1.4,0,.62]],[1,[1.6,0,.62]]],lens=32),
 # 2 la BM double : la rivale recule dans le noir
 dict(id='g2',s=2.9,mb=1,road=150,car=dict(loc=[[0,[-1.6,0,0]],[1,[.6,0,0]]]),riv=dict(loc=K(156,lambda u:(-7-24*u*u,4.6,0))),cam=[[0,[6.0,-2.3,.7]],[1,[5.6,-2.0,.85]]],look=[[0,[-.2,.6,.66]],[1,[.4,.6,.7]]],lens=28),
 dict(id='g3',s=3.3,cam=[[0,[4.4,-4.4,.7]],[1,[5.8,-2.0,.62]]],look=[[0,[.5,0,.6]],[1,[1.0,0,.62]]],lens=34),
 dict(id='g4',s=3.4,mb=1,road=170,car=dict(loc=[[0,[-.8,0,0]],[1,[.9,0,0]]]),cam=[[0,[-6.2,-2.2,.75]],[1,[-5.2,-3.7,.95]]],look=[[0,[-.4,0,.65]],[1,[.4,0,.65]]],lens=33),
 dict(id='g5',s=3.5,mb=1,road=230,car=dict(loc=K(192,lambda u:(-3.2+5.6*sm(u),0,0))),riv=dict(loc=K(192,lambda u:(-14-14*u,4.4,0))),cam=[[0,[4.6,-2.6,.6]],[1,[7.6,-2.0,.8]]],look=[[0,[-1.6,.5,.7]],[1,[2.2,.5,.65]]],lens=30),
 dict(id='g6',s=3.7,cam=[[0,[.2,-6.2,1.0]],[1,[2.6,-5.2,1.5]]],look=[[0,[0,0,.65]],[1,[.25,0,.7]]],lens=25),
 dict(id='g7',s=2.4,el=120,cam=[[0,[1.5,-2.9,3.1]],[1,[-.9,-2.5,3.3]]],look=[[0,[-.1,0,1.2]],[1,[-.4,0,1.25]]],lens=36,fd=.2),
 dict(id='g8',s=1.7,dl=K(102,lambda u:62*E(u/.6)),dr=K(102,lambda u:62*E(u/.6)),el=70,int=40,ip=[.1,-.2,1.2],cam=[[0,[2.0,-5.2,1.6]],[1,[.7,-4.5,1.4]]],look=[[0,[.2,0,.7]],[1,[0,0,.72]]],lens=32),
 dict(id='g9',s=2.6,**OP,int=130,el=60,ip=[.1,-.2,1.2],cam=[[0,[-.6,-2.9,1.35]],[1,[-.42,-2.25,1.24]]],look=[[0,[-.25,.1,.7]],[1,[-.12,.1,.7]]],lens=26,fd=0),
 dict(id='g10',s=3.1,**OP,int=62,ip=[0,-.1,1.2],cam=[[0,[-.95,-.05,1.16]],[1,[-.55,0,1.12]]],look=[[0,[.5,.05,.84]],[1,[.62,0,.84]]],lens=22,fd=0),
 dict(id='g11',s=1.8,eng=dict(loc=MB,vil=rp(108,200,700)),hood=K(108,lambda u:70*E((u-.03)/.55)),el=[[0,20],[.45,200],[1,210]],cam=[[0,[5.6,-2.3,1.2]],[1,[4.3,-1.6,2.3]]],look=[[0,[1.3,0,.72]],[1,[1.4,0,.68]]],lens=36),
 dict(id='g12',s=2.6,nocar=1,el=190,eng=dict(loc=[0,0,.95],rot=K(156,lambda u:(0,0,-26+34*u)),vil=rp(156,700,1500)),cam=[[0,[-.2,-1.75,1.15]],[1,[.15,-1.35,1.05]]],look=[[0,[0,0,.95]],[1,[0,0,.94]]],lens=34,fd=.3),
 dict(id='g13',s=1.4,eng=dict(loc=K(96,lambda u:(1.42+1.15*sm((u-.3)/.7),0,.50+1.35*sm(u/.8))),rot=K(96,lambda u:(0,0,-18*sm(u))),vil=rp(96,300,800)),hood=70,el=210,cam=[[0,[4.5,-3.3,1.6]],[1,[5.7,-3.9,1.8]]],look=[[0,[1.5,0,.75]],[1,[1.8,0,1.3]]],lens=36),
 dict(id='g14',s=2.6,nocar=1,el=200,eng=dict(loc=[0,0,.95],rot=K(180,lambda u:(0,0,14-30*u)),vil=rp(180,900,6200)),cam=[[0,[.5,-1.25,1.05]],[1,[-.1,-.72,1.0]]],look=[[0,[.05,0,.96]],[1,[-.05,0,.97]]],lens=32,fd=.2),
 dict(id='g15',s=1.9,mb=1,road=260,car=dict(loc=[[0,[-2.4,0,0]],[1,[1.2,0,0]]]),cam=[[0,[3.0,-4.4,.5]],[1,[5.6,-4.2,.6]]],look=[[0,[-.8,0,.6]],[1,[1.6,0,.6]]],lens=30),
 dict(id='g16',s=2.2,mb=1,road=260,riv=dict(loc=[[0,[-8,4.6,0]],[1,[-22,4.6,0]]]),car=dict(loc=[[0,[.4,0,0]],[1,[1.4,0,0]]]),cam=[[0,[6.6,-1.6,.95]],[1,[7.0,-1.3,1.1]]],look=[[0,[0,.8,.72]],[1,[.4,.8,.75]]],lens=30),
 # fin : porte et capot se ferment, recadre exactement vers l'ouverture (boucle)
 dict(id='g17',s=4.0,hood=K(264,lambda u:70*(1-sm((u-.04)/.34))),dl=K(264,lambda u:62*(1-sm((u-.04)/.34))),dr=K(264,lambda u:62*(1-sm((u-.04)/.34))),eng=dict(loc=MB,vil=60),el=K(264,lambda u:140*(1-sm(u/.4))),cam=[[0,[4.8,-5.2,1.9]],[.7,[5.4,-2.2,.75]],[1,[4.7,-1.5,.52]]],look=[[0,[.4,0,.75]],[1,[1.6,0,.62]]],lens=33)]
for x in S: x['n']=round(x.pop('s')*60)
R_={'g1','g2','g4','g5','g15','g16'};M_={'g12','g14'};T_='test' in sys.argv
for nm,k in(('E',lambda i:i in M_),('R',lambda i:i in R_),('S',lambda i:i not in R_|M_)):
  j=dict(cfg=P_+'cfg.json',out=P_+'stills/',red=.24 if nm=='E' else .38,exp=.4,shots=[x for x in S if k(x['id'])],bounces=6,rx=1080,ry=1920,samples=64,dq='HIGH',dp='ACCURATE',gpu=1,resume=1,fstop=4,**(dict(road=[-2.6,2.9],mur=8,phares=1) if nm=='R' else {}))
  json.dump(j,open(P_+nm+'.json','w'))
  j.update(only=[0,.35,.7,1],out=P_+'apercu/',rx=360,ry=640,samples=24,resume=0);json.dump(j,open(P_+'A'+nm+'.json','w'))
print(sum(x['n'] for x in S),{x['id']:x['n'] for x in S})
