import json,math
exec(open('/root/le-dossier/bin/jobs_25a.py').read().split("H0=lambda")[0].replace('2026-12-25-A','2026-12-26-A'))
MM='e28d4606eccc4e168950a00ae4010d85';SM='313c05fa917f451eae848dd361404a85';YE=[('Paint',(.86,.24,.0))]
mus=lambda i,**k:dict(dict(id=i,model=MM,len=4.81,yaw=90,paint=YE),**k)
mu=mus('mu');san=[dict(id='s%d'%k,model=SM,len=4.1,yaw=90) for k in range(6)]
RD=(.42,.0,.004);WT=(.85,.83,.8);GR=(.13,.13,.15)
cube=lambda i,a,h,x='TAXE',f=.42:dict(id=i,prim=[['box',[0,0,h/2],[a,a,h],[0,0,0],RD,.45,.35],['txt',[0,-a/2-.01,h/2],[a*f,0,0],[90,0,0],(1,1,1),.5,1.2,x],['txt',[a/2+.01,0,h/2],[a*f,0,0],[90,0,90],(1,1,1),.5,1.2,x],['txt',[-a/2-.01,0,h/2],[a*f,0,0],[90,0,-90],(1,1,1),.5,1.2,x]]+[['box',[0,0,h*z],[a*1.02,a*1.02,.05],[0,0,0],WT,.4,.4] for z in(.08,.92)])
E3=lambda x:1-(1-max(0,min(1,x)))**3
K=lambda n,f:[[i/(n-1),[round(float(v),4) for v in f(i/(n-1))]] for i in range(n)]
def bounce(u,t0,z0,h):  # chute de h, contact à t0, rebonds
  if u<t0: return z0+h*(1-(u/t0)**2)
  v=(u-t0)/(1-t0);return z0+(h*.05*abs(math.sin(v*9.4))*(1-v)**2)
# a0 : 1 -> 2 -> 2,5 Mustang
job('A1',[mu,mus('m2'),mus('m3',half=1)],[dict(id='a0',n=78,o=dict(mu=dict(loc=K(78,lambda u:(-.6+.9*u,-1.9*0-1.6,0))),m2=dict(loc=K(78,lambda u:(-.6+.9*u,-1.6+2.35*E3((u-.10)/.28),0))),m3=dict(loc=K(78,lambda u:(-.6+.9*u,-1.6+2.35*E3((u-.10)/.28)+2.35*E3((u-.42)/.28),0)))),cam=[[0,[7.6,-5.4,2.3]],[.4,[10.0,-6.0,4.0]],[1,[10.4,-5.6,4.6]]],look=[[0,[0,-1.2,.7]],[.5,[.2,.9,.6]],[1,[.2,1.0,.6]]],lens=32)],under=0)
job('A2',[mu],[dict(id='a1',n=66,road=70,o=dict(mu={}),cam=[[0,[-6.4,-6.6,1.0]],[.5,[-1,-9.6,1.0]],[1,[4.8,-7.6,.9]]],look=[0,0,.6],lens=33),
 dict(id='a12',n=74,road=140,o=dict(mu=dict(loc=[[0,[-1.2,0,0]],[1,[.6,0,0]]])),cam=[[0,[7.6,-3.0,.6]],[1,[7.0,-5.4,.9]]],look=[[0,[-.4,0,.6]],[1,[.6,0,.6]]],lens=33)],road=[-3.6,3.6],posts=[-6.5,9])
# tape-cul : planche inclinée ; la taxe tombe au premier plan, la voiture décolle
bd=dict(id='bd',prim=[['box',[0,0,0],[9.6,2.5,.16],[0,0,0],WT,.45,0],['box',[4.75,0,.02],[.1,2.52,.2],[0,0,0],RD,.4,.6],['box',[-4.75,0,.02],[.1,2.52,.2],[0,0,0],RD,.4,.6]]);pv=dict(id='pv',prim=[['cyl',[0,0,.45],[.9,.9,2.3],[90,0,0],GR,.4,0]])
an_=lambda s:14*math.radians(1)*s
def tilt(u,t0): # +1 : côté voiture en bas ; -1 : taxe en bas
  return 1 if u<t0 else 1-2*E3((u-t0)/.13)
def end(x,s,h=0): # point de la planche à l'abscisse x
  a=math.radians(10.5)*s;return (x*math.cos(a),0,.98+x*math.sin(a)+h)
T0=.42
job('A3',[mu,bd,pv,cube('tx',2.1,2.1)],[dict(id='a2',n=80,o=dict(pv={},bd=dict(loc=[0,0,.98],rot=K(80,lambda u:(0,-10.5*tilt(u,T0),0))),
  mu=dict(loc=K(80,lambda u:end(-2.2,tilt(u,T0),.08) if u<T0+.05 else (-2.2-.3*(u-T0),0,1.3+4.3*E3((u-T0-.05)/.75))),rot=K(80,lambda u:(0,-10.5 if u<T0 else -10.5+34*(u-T0),0))),
  tx=dict(loc=K(80,lambda u:(3.6,0,end(3.6,1,.08)[2]+6*(1-(u/T0)**2)) if u<T0 else end(3.6,tilt(u,T0),.08)),rot=K(80,lambda u:(0,-10.5*(1 if u<T0 else tilt(u,T0)),0)))),cam=[[0,[12.0,-9.4,2.4]],[.42,[11.4,-9.0,2.2]],[1,[12.4,-10.0,1.8]]],look=[[0,[1.3,0,2.2]],[1,[1.0,0,2.9]]],lens=33),
 dict(id='a3',n=78,o=dict(pv={},bd=dict(loc=[0,0,.98],rot=[0,10.5,0]),tx=dict(loc=list(end(3.6,-1,.08)),rot=[0,10.5,0]),mu=fly(78,lambda u:(-1.6,0,4.2+1.0*math.sin(math.pi*u),-25+50*u,-24+30*u,18*u))),cam=[[0,[7.0,-12.4,1.0]],[1,[5.0,-13.6,1.1]]],look=[[0,[.9,0,3.2]],[1,[.8,0,3.0]]],lens=34)],under=500)
job('A4',[mu],[dict(id='a4',n=84,o=dict(mu={}),cam=[[0,[-6.4,-2.0,.6]],[1,[-5.4,-3.8,.9]]],look=[[0,[-1.6,0,.6]],[1,[-1.0,0,.7]]],lens=33),
 dict(id='a10',n=80,o=dict(mu={}),cam=[[0,[-7.4,1.6,1.3]],[.55,[-4.6,.1,.75]],[1,[-4.2,-.1,.68]]],look=[[0,[-1.8,0,.7]],[.55,[-2.3,0,.6]],[1,[-2.3,0,.58]]],lens=33)],under=0,white=2.6)
# plafond explosé
TL=[(x,y) for x in(-3.2,-1.6,0,1.6,3.2) for y in(-1.6,0,1.6)];TC=.34
tiles=[dict(id='t%d'%k,prim=[['box',[0,0,0],[1.52,1.52,.14],[0,0,0],WT,.6,.12]]) for k in range(len(TL))]
def tile(k):
  x,y=TL[k];r=[math.sin(k*7.3),math.cos(k*4.1),math.sin(k*2.7+1)];d=math.hypot(x,y);far=d>3.4
  def L(u):
    v=max(0,u-TC-.02*d)*1.9
    return (x+(1.6*x/3+.7*r[0])*v*1.6,y+(1.2*y/1.6+.6*r[1])*v*1.6,3.5+(4.6-.7*d+r[2])*v-4.6*v*v)
  return dict(loc=K(90,L),rot=K(90,lambda u:[300*q*max(0,u-TC-.02*d) for q in r]))
job('A5',[mu]+tiles,[dict(id='a5',n=90,o=dict(mu=fly(90,lambda u:(-.2,0,.55+(.0 if u<.16 else 3.9*E3((u-.16)/.62)),4*math.sin(9*u)*(u>.16),-26*E3((u-.12)/.3)+10*u,0)),**{'t%d'%k:tile(k) for k in range(len(TL))}),cam=[[0,[6.0,-10.4,1.3]],[1,[4.6,-11.6,1.7]]],look=[[0,[0,0,1.9]],[1,[0,0,3.1]]],lens=34)],under=420)
GP=[(0+2.3*0,0)]
G6=[(1.6,-2.9),(1.6,0),(1.6,2.9),(-3.2,-2.9),(-3.2,0),(-3.2,2.9)]
job('A6',san,[dict(id='a6',n=88,o={'s%d'%k:dict(loc=K(88,(lambda k:lambda u:(*G6[k],0 if u>.72 else max(0,bounce(min(1,max(0,(u+.16-.08*k)/.62)),.42,0,5.5)) if u+.16>.08*k else 9))(k))) for k in range(6)},cam=[[0,[12.4,-7.4,5.4]],[1,[11.4,-9.6,6.2]]],look=[[0,[0,.3,1.2]],[1,[-.3,.3,.6]]],lens=32)],under=0)
pump=dict(id='pp',prim=[['box',[0,0,1.0],[.8,.6,2.0],[0,0,0],RD,.4,.15],['box',[0,-.31,1.5],[.6,.03,.42],[0,0,0],(.75,.9,1),.3,1.2],['box',[0,-.31,.95],[.6,.03,.2],[0,0,0],WT,.4,.3],['box',[0,0,.05],[1.3,1.1,.1],[0,0,0],GR,.6,0],['tor',[.46,0,1.0],[.7,.7,1.2],[90,0,90],(.02,.02,.02),.6,0],['box',[.5,-.2,1.35],[.1,.12,.34],[0,20,0],GR,.4,0]])
job('A7',san+[pump],[dict(id='a7',n=66,o=dict(pp=dict(loc=[1.6,1.55,0]),**{'s%d'%k:dict(loc=K(66,(lambda k:lambda u:(1.0-4.7*k-3.2*(1-E3(u/.7)),0,0))(k))) for k in range(6)}),cam=[[0,[9.4,-5.6,2.2]],[1,[8.4,-6.4,2.5]]],look=[[0,[.3,.6,.9]],[1,[0,.6,.8]]],lens=32)],under=0)
# la taxe sur le toit
job('A8',[mu,cube('tx',1.5,1.5),cube('dz',1.62,.5,'+ 10 000 €',.22)],[dict(id='a8',n=64,o=dict(mu=dict(loc=K(64,lambda u:(0,0,-.05*E3((u-.25)/.08)))),tx=dict(loc=K(64,lambda u:(-.45,0,bounce(min(1,u/1.0),.25,1.36,4.5))))),cam=[[0,[7.4,-4.4,1.2]],[1,[6.0,-6.2,1.4]]],look=[0,0,1.45],lens=33),
 dict(id='a9',n=66,o=dict(mu=dict(loc=K(66,lambda u:(0,0,-.05-.06*E3((u-.4)/.08)))),tx=dict(loc=K(66,lambda u:(-.45,0,1.36-.06*E3((u-.4)/.08)))),dz=dict(loc=K(66,lambda u:(-.45,0,bounce(u,.4,2.80,4.5))),rot=[0,0,12])),cam=[[0,[-1.6,-9.6,1.5]],[1,[1.0,-9.6,1.4]]],look=[0,0,1.8],lens=34),
 dict(id='a11',n=100,o=dict(mu=dict(loc=K(100,lambda u:(-15+15*E3(u/.5),0,-.07*E3((u-.62)/.06)))),dz=dict(loc=K(100,lambda u:(-.45,0,1.36+9*(1-min(1,max(0,(u-.42)/.2))**2)+(0 if u<.62 else .16*abs(math.sin((u-.62)*22))*(1-(u-.62)/.38)**2))),rot=[0,0,-8])),cam=[[0,[6.8,-2.4,.8]],[1,[5.8,-4.2,1.1]]],look=[[0,[-2,0,.8]],[.5,[0,0,1.0]],[1,[0,0,1.1]]],lens=33),
 dict(id='a13',n=80,o=dict(mu=dict(loc=[0,0,-.11]),tx=dict(loc=[-.45,0,1.30]),dz=dict(loc=[-.45,0,2.80],rot=[0,0,12])),cam=[[0,[4.6,-8.6,.7]],[1,[7.6,-5.6,1.0]]],look=[0,0,1.6],lens=33)],under=60)
job('A9',[mu],[dict(id='a14',n=48,o=dict(mu={}),cam=[[0,[6.6,1.2,.55]],[1,[4.3,-1.5,.75]]],look=[[0,[1.4,0,.7]],[1,[1.5,0,.75]]],lens=33)],under=60)
DE_=dict(id='de',prim=[['box',[0,0,4.1],[.3,26,1.35],[0,0,0],(.05,.05,.055),.4,.0],['box',[0,0,2.72],[.3,26,1.35],[0,0,0],(.6,.0,.005),.5,.9],['box',[0,0,1.34],[.3,26,1.35],[0,0,0],(1,.55,.0),.5,.8]])
job('A10',[mu,mus('m2'),mus('m3',half=1)],[dict(id='a0b',n=78,o=dict(mu=dict(loc=K(78,lambda u:(.2+.5*u,-1.6-.5*E3((u-.05)/.25),0))),m2=dict(loc=K(78,lambda u:(.1+.4*u,.75,bounce(u+.12,.30,0,5)))),m3=dict(loc=K(78,lambda u:(1.5+.3*u,4.0,bounce(u,.52,0,6))),rot=K(78,lambda u:(0,0,-150+45*E3((u-.2)/.7))))),cam=[[0,[7.0,-4.4,1.5]],[.45,[11.6,-4.6,4.0]],[1,[12.4,-4.2,4.4]]],look=[[0,[.1,-1.3,.75]],[.45,[.2,1.0,.7]],[1,[.2,1.15,.6]]],lens=32)],under=0)
job('A11',[mu,DE_],[dict(id='a12b',n=74,road=140,o=dict(mu=dict(loc=[[0,[-1.2,0,0]],[1,[.6,0,0]]]),de=dict(loc=[-9,2.5,0])),cam=[[0,[7.6,-3.0,.8]],[1,[7.0,-5.4,1.1]]],look=[[0,[-.4,0,.8]],[1,[.4,0,.8]]],lens=33)],road=[-3.6,3.6])
def net(o):  # texte 3D net : moins d'émission
  import copy;o=copy.deepcopy(o)
  for q in o['prim']:
    if q[0]=='txt': q[6]=.55
  return o
_q=JOBS['A3' if any(x.get('id')=='a3' for x in JOBS['A3']['shots']) else 'A3']
def refait(sid,nid,job_,**k):
  import copy
  for j in list(JOBS.values()):
    for sh in j['shots']:
      if sh['id']==sid:
        z=copy.deepcopy(sh);z['id']=nid;z.update(k);JOBS[job_]=dict(copy.deepcopy(j),shots=[z]);JOBS[job_]['objs']=[net(o) if 'prim' in o else o for o in JOBS[job_]['objs']];return
refait('a3','a3b','A12',cam=[[0,[7.6,-15.6,1.1]],[1,[5.6,-16.8,1.2]]],look=[[0,[1.0,0,3.2]],[1,[1.0,0,3.0]]])
refait('a13','a13b','A13')
job('A14',[san[0],net(cube('tp',.95,.95,'650 €',.3))],[dict(id='a15',n=78,o={'s0':dict(loc=K(78,lambda u:(0,0,-.09*max(0,min(1,(u-.3)/.05))*(1+.6*math.exp(-9*max(0,u-.33))*math.cos(40*(u-.33)))))),'tp':dict(loc=K(78,lambda u:(-.25,0,1.46+bounce(u,.3,0,6))),rot=K(78,lambda u:(0,0,-20+14*E3(u/.5))))},cam=[[0,[6.2,-4.6,1.3]],[1,[5.4,-5.2,1.5]]],look=[[0,[0,0,1.05]],[1,[0,0,1.1]]],lens=33)],under=60)
if __name__=='__main__':
  D='/root/le-dossier/jobs/t26/'
  for n,j in JOBS.items(): json.dump(j,open(D+'%s.json'%n,'w'));json.dump(dict(j,only=[0,.45,1],rx=270,ry=480,threads=1,samples=4,resume=0,out=D+'T_'),open(D+'T_%s.json'%n,'w'))
  print(sum(s.get('n',1) for j in JOBS.values() for s in j['shots']))
