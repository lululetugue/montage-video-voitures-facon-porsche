# GT-R format « ton pote » : plans calés sur la voix clonée (38 s). PC : LD_BASE=...le_dossier ; ici : /root/le-dossier
import json,math,os
B_=os.environ.get('LD_BASE','/root/le-dossier')+'/';P_=B_+'gtr/';os.makedirs(P_+'stills',exist_ok=True)
E=lambda x:1-(1-min(1,max(0,x)))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def K(n,f): return [[i/(n-1),(lambda v:[round(q,4) for q in v] if isinstance(v,tuple) else round(v,4))(f(i/(n-1)))] for i in range(n)]
EB=dict(loc=[1.552,.007,.593]);OP=dict(dl=64,dr=64,el=70)
S=[
 dict(id='g1',s=3.0,mb=1,car=dict(loc=K(90,lambda u:(-.2*sm(u/.4)+30*max(0,u-.56)**2,0,0)),rot=K(90,lambda u:(0,-1.7*sm((u-.52)/.08)*(1-sm((u-.8)/.2)),0))),cam=[[0,[5.0,-2.2,.62]],[.55,[4.7,-1.5,.5]],[1,[7.6,-3.0,.9]]],look=[[0,[1.4,0,.62]],[.55,[1.5,0,.6]],[1,[4.2,0,.7]]],lens=[[0,34],[1,30]]),
 dict(id='n1',s=2.4,cam=[[0,[6.6,.02,.5]],[1,[5.3,.02,.6]]],look=[1.8,0,.62],lens=36,fd=0),
 dict(id='g4',s=2.8,mb=1,road=120,car=dict(loc=[[0,[-.8,0,0]],[1,[.9,0,0]]]),cam=[[0,[-6.4,-2.0,.6]],[1,[-5.4,-3.6,.8]]],look=[[0,[-.4,0,.65]],[1,[.6,0,.65]]],lens=34),
 dict(id='g10',s=1.75,dl=K(105,lambda u:64*E(u/.55)),dr=K(105,lambda u:64*E(u/.55)),el=70,int=40,ip=[.1,-.2,1.2],cam=[[0,[1.8,-5.8,1.7]],[1,[-1.0,-4.2,1.6]]],look=[[0,[.1,0,.7]],[1,[-.2,.1,.75]]],lens=32),
 dict(id='n2',s=1.6,**OP,int=110,ip=[.1,-.2,1.2],cam=[[0,[-.35,-2.3,1.3]],[1,[-.05,-1.6,1.12]]],look=[[0,[-.5,.1,.65]],[1,[-.65,.1,.62]]],lens=28,fd=0),
 dict(id='n3',s=1.75,**OP,int=170,ip=[-.15,0,1.2],cam=[[0,[.4,-.08,1.13]],[.55,[-.02,0,1.15]],[1,[-.15,0,1.15]]],look=[[0,[-1.0,.05,.72]],[1,[-1.2,0,.75]]],lens=20,fd=0),
 dict(id='g5',s=1.2,eng=EB,hood=K(60,lambda u:74*E((u-.05)/.7)),el=[[0,20],[.5,190],[1,190]],cam=[[0,[5.9,-2.4,1.3]],[1,[4.9,-1.7,2.4]]],look=[[0,[1.2,0,.75]],[1,[1.35,0,.8]]],lens=36),
 dict(id='g6',s=1.7,eng=EB,hood=74,el=210,cam=[[0,[3.6,-1.3,2.7]],[1,[2.6,-.5,2.3]]],look=[[0,[1.5,0,.6]],[1,[1.55,0,.62]]],lens=38),
 dict(id='g2',s=1.95,mb=1,road=150,car=dict(loc=[[0,[-1.0,0,0]],[1,[.4,0,0]]]),cam=[[0,[6.2,-3.6,.6]],[.5,[4.6,-5.6,.85]],[1,[2.8,-6.6,1.0]]],look=[[0,[.6,0,.62]],[1,[.5,0,.62]]],lens=33),
 dict(id='g7',s=1.15,eng=dict(loc=K(69,lambda u:(1.552+1.1*sm((u-.3)/.7),.007,.593+1.3*sm(u/.8))),rot=K(69,lambda u:(0,0,-20*sm(u)))),hood=74,el=210,cam=[[0,[4.6,-3.2,1.6]],[1,[5.9,-4.0,1.8]]],look=[[0,[1.6,0,.8]],[1,[1.9,0,1.35]]],lens=36),
 dict(id='g8',s=1.7,nocar=1,el=180,eng=dict(loc=[0,0,1.05],rot=K(102,lambda u:(0,0,-25+110*u))),cam=[[0,[1.7,-1.6,2.7]],[1,[1.2,-1.3,2.6]]],look=[0,0,1.05],lens=38,fd=.4),
 dict(id='g9',s=1.25,nocar=1,el=180,eng=dict(loc=[0,0,1.05],rot=K(75,lambda u:(0,0,85+22*u))),cam=[[0,[1.0,-1.1,2.65]],[1,[.7,-.85,2.45]]],look=[[0,[0,0,1.1]],[1,[0,0,1.12]]],lens=38,fd=.25),
 dict(id='g13',s=2.1,mb=1,road=190,car=dict(loc=K(126,lambda u:(-6+9.5*sm(u),0,0))),cam=[[0,[7.8,-3.0,.6]],[1,[8.6,-2.2,.8]]],look=[[0,[-.5,0,.7]],[1,[2.6,0,.65]]],lens=32),
 dict(id='g12',s=2.05,mb=1,road=K(123,lambda u:0 if u<.4 else 90*(u-.4)**2),roll=0,car=dict(rot=K(123,lambda u:(0,-1.6*sm((u-.37)/.1),0))),cam=[[0,[3.6,-2.3,.42]],[1,[3.0,-2.9,.5]]],look=[[0,[1.35,-.7,.42]],[1,[1.0,-.5,.5]]],lens=36,fd=.2),
 dict(id='g14',s=5.0,eng=EB,el=60,hood=K(300,lambda u:22*sm((u-.42)/.14)),cam=[[0,[5.8,-4.8,2.3]],[1,[3.9,-3.3,1.4]]],look=[[0,[.6,0,.6]],[1,[.8,0,.65]]],lens=34),
 dict(id='g15',s=2.6,nocar=1,el=170,eng=dict(loc=K(156,lambda u:(0,0,.31+1.9*max(0,1-(u/.16)**2)+(.06*math.sin(math.pi*min(1,(u-.16)/.07)) if u>.16 else 0))),rot=K(156,lambda u:(0,0,18+23*u))),cam=[[0,[2.0,-2.0,1.5]],[1,[1.3,-1.4,1.6]]],look=[[0,[0,0,.55]],[1,[0,0,.4]]],lens=36,fd=.4),
 dict(id='n4',s=3.05,cam=[[0,[4.4,-2.5,.55]],[1,[5.4,.02,.55]]],look=[[0,[1.5,0,.6]],[1,[1.8,0,.62]]],lens=36,fd=0),
 dict(id='g16',s=2.15,hood=K(129,lambda u:74*(1-sm((u-.05)/.4))),dl=K(129,lambda u:64*(1-sm((u-.05)/.4))),dr=K(129,lambda u:64*(1-sm((u-.05)/.4))),eng=EB,el=K(129,lambda u:150*(1-sm(u/.4))),cam=[[0,[4.6,-5.6,2.0]],[1,[6.4,-2.6,.85]]],look=[[0,[.4,0,.8]],[1,[.9,0,.62]]],lens=34)]
for x in S: x['n']=round(x.pop('s')*60)
R_={'g1','g2','g4','g12','g13'};M_={'g8','g9','g15'}
for nm,k in(('E',lambda i:i in M_),('R',lambda i:i in R_),('S',lambda i:i not in R_|M_)):
  json.dump(dict(cfg=P_+'cfg.json',out=P_+'stills/',red=.22 if nm=='E' else .38,exp=.4,shots=[x for x in S if k(x['id'])],bounces=6,rx=1080,ry=1920,samples=96,dq='HIGH',dp='ACCURATE',gpu=1,resume=1,fstop=4,**(dict(road=[-2.6,2.9],mur=6.5) if nm=='R' else {})),open(P_+nm+'.json','w'))
open(P_+'list.txt','w',newline='\n').write(''.join("file 'stills/%s_%04d.png'\nduration 0.0166667\n"%(x['id'],i+1) for x in S for i in range(x['n'])))
print(sum(x['n'] for x in S),{x['id']:x['n'] for x in S})
