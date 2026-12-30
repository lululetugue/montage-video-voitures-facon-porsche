# GT-R, 27/12 B : plans calés sur la voix, 60 i/s réels
import json,math,sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'local'
E=lambda x:1-(1-min(1,max(0,x)))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def K(n,f): return [[i/(n-1),(lambda v:[round(q,4) for q in v] if isinstance(v,tuple) else round(v,4))(f(i/(n-1)))] for i in range(n)]
EB=dict(loc=[1.552,.007,.593])
RO=dict(road=150,mb=1)
S=[ # id, durée (s)
 dict(id='g1',s=3.0,mb=1,car=dict(loc=K(90,lambda u:(-.2*sm(u/.4)+30*max(0,u-.56)**2,0,0)),rot=K(90,lambda u:(0,-1.7*sm((u-.52)/.08)*(1-sm((u-.8)/.2)),0))),cam=[[0,[5.0,-2.2,.62]],[.55,[4.7,-1.5,.5]],[1,[7.6,-3.0,.9]]],look=[[0,[1.4,0,.62]],[.55,[1.5,0,.6]],[1,[4.2,0,.7]]],lens=[[0,34],[1,30]]),
 dict(id='g2',s=3.0,**RO,car=dict(loc=[[0,[-1.0,0,0]],[1,[.6,0,0]]]),cam=[[0,[7.0,-2.6,.5]],[.5,[4.4,-5.4,.85]],[1,[-1.6,-6.2,1.1]]],look=[[0,[.6,0,.62]],[1,[.2,0,.62]]],lens=33),
 dict(id='g3',s=1.65,cam=[[0,[-5.6,2.4,.7]],[1,[-5.0,-2.0,.95]]],look=[-.6,0,.65],lens=36),
 dict(id='g4',s=2.35,mb=1,road=120,car=dict(loc=[[0,[-.8,0,0]],[1,[.9,0,0]]]),cam=[[0,[-6.4,-2.0,.6]],[1,[-5.4,-3.6,.8]]],look=[[0,[-.4,0,.65]],[1,[.6,0,.65]]],lens=34),
 dict(id='g5',s=1.15,eng=EB,hood=K(60,lambda u:74*E((u-.05)/.7)),el=[[0,20],[.5,190],[1,190]],cam=[[0,[5.9,-2.4,1.3]],[1,[4.9,-1.7,2.4]]],look=[[0,[1.2,0,.75]],[1,[1.35,0,.8]]],lens=36),
 dict(id='g6',s=2.65,eng=EB,hood=74,el=210,cam=[[0,[3.6,-1.3,2.7]],[.5,[2.6,-.5,2.3]],[1,[3.2,-1.7,1.75]]],look=[[0,[1.5,0,.6]],[1,[1.55,0,.62]]],lens=38),
 dict(id='g7',s=1.45,eng=dict(loc=K(87,lambda u:(1.552+1.1*sm((u-.3)/.7),.007,.593+1.3*sm(u/.8))),rot=K(87,lambda u:(0,0,-20*sm(u)))),hood=74,el=210,cam=[[0,[4.6,-3.2,1.6]],[1,[5.9,-4.0,1.8]]],look=[[0,[1.6,0,.8]],[1,[1.9,0,1.35]]],lens=36),
 dict(id='g8',s=2.4,nocar=1,el=180,red=1,eng=dict(loc=[0,0,1.05],rot=K(144,lambda u:(0,0,-25+130*u))),cam=[[0,[2.3,-2.2,1.7]],[1,[1.6,-1.9,1.45]]],look=[0,0,1.02],lens=38),
 dict(id='g9',s=2.65,nocar=1,el=180,eng=dict(loc=[0,0,1.05],rot=K(159,lambda u:(0,0,105+35*u))),cam=[[0,[1.2,-1.4,2.1]],[1,[.7,-1.0,2.0]]],look=[[0,[0,0,1.1]],[1,[0,0,1.12]]],lens=38),
 dict(id='g10',s=3.05,dl=K(183,lambda u:64*E(u/.35)),dr=K(183,lambda u:64*E(u/.35)),el=70,cam=[[0,[1.8,-5.8,1.7]],[.5,[-1.2,-4.3,1.6]],[1,[-2.6,-3.5,1.65]]],look=[[0,[.1,0,.7]],[1,[-.2,.1,.75]]],lens=32),
 dict(id='g11',s=2.65,cam=[[0,[6.6,.02,.5]],[1,[4.7,.02,.62]]],look=[[0,[1.8,0,.62]],[1,[1.8,0,.64]]],lens=36),
 dict(id='g12',s=2.6,mb=1,road=K(156,lambda u:0 if u<.45 else 90*(u-.45)**2),roll=0,car=dict(rot=K(156,lambda u:(0,-1.6*sm((u-.42)/.1),0))),cam=[[0,[3.6,-2.3,.42]],[1,[3.0,-2.9,.5]]],look=[[0,[1.35,-.7,.42]],[1,[1.0,-.5,.5]]],lens=36),
 dict(id='g13',s=2.55,mb=1,road=190,car=dict(loc=K(153,lambda u:(-6+9.5*sm(u),0,0))),cam=[[0,[7.8,-3.0,.6]],[1,[8.6,-2.2,.8]]],look=[[0,[-.5,0,.7]],[1,[2.6,0,.65]]],lens=32),
 dict(id='g14',s=3.8,car=dict(loc=[0,0,0]),nohood=0,hood=K(228,lambda u:22*sm((u-.1)/.25)),cam=[[0,[5.6,-4.6,2.2]],[1,[4.2,-3.6,1.5]]],look=[[0,[.6,0,.6]],[1,[.8,0,.65]]],lens=34),
 dict(id='g15',s=2.85,nocar=1,el=170,eng=dict(loc=K(171,lambda u:(0,0,.31+1.9*max(0,1-(u/.16)**2)+(.06*math.sin(math.pi*min(1,(u-.16)/.07)) if u>.16 else 0))),rot=K(171,lambda u:(0,0,18+25*u))),cam=[[0,[2.7,-2.5,.8]],[1,[1.7,-2.1,.95]]],look=[[0,[0,0,.6]],[1,[0,0,.35]]],lens=36),
 dict(id='g16',s=2.3,hood=K(138,lambda u:74*(1-sm((u-.05)/.4))),dl=K(138,lambda u:64*(1-sm((u-.05)/.4))),dr=K(138,lambda u:64*(1-sm((u-.05)/.4))),eng=EB,el=K(138,lambda u:150*(1-sm(u/.4))),cam=[[0,[4.6,-5.6,2.0]],[1,[6.4,-2.6,.85]]],look=[[0,[.4,0,.8]],[1,[.9,0,.62]]],lens=34)]
for x in S: x['n']=round(x.pop('s')*60);x.pop('red',0)
RT=dict(road=[-2.6,2.9],mur=6.5)
CF=dict(road=RT,flat={});R_={'g1','g2','g4','g12','g13'}
L='/root/le-dossier/jobs/';P_='C:/CHEMIN/le_dossier/gtr/'
for nm,k in(('R',lambda i:i in R_),('E',lambda i:i in('g8','g9','g15')),('S',lambda i:i not in R_ and i not in('g8','g9','g15'))):
  b=dict(red=.22 if nm=='E' else .38,exp=.3,shots=[x for x in S if k(x['id'])],bounces=6,**(RT if nm=='R' else {}))
  json.dump(dict(b,cfg=L+'gtr/cfg.json',out=L+'t27/prev/',rx=270,ry=480,samples=10,threads=1,only=[.05,.5,.95]),open(L+'t27/T_%s.json'%nm,'w'))
  json.dump(dict(b,cfg=P_+'cfg.json',out=P_+'stills/',rx=1080,ry=1920,samples=96,dq='HIGH',dp='ACCURATE',gpu=1,resume=1,fstop=4),open(L+'t27/%s.json'%nm,'w'),separators=(',',':'))
print(sum(x['n'] for x in S),{x['id']:x['n'] for x in S})
