# BMW M3 E30 contre Mercedes 190E : la culasse sciée. PC : LD_BASE=...le_dossier
import json,math,os,random
B_=os.environ.get('LD_BASE','/root/le-dossier')+'/';P_=B_+'e30/';os.makedirs(P_+'stills',exist_ok=True)
E=lambda x:1-(1-min(1,max(0,x)))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def K(n,f): return [[i/(n-1),(lambda v:[round(q,4) for q in v] if isinstance(v,tuple) else round(v,4))(f(i/(n-1)))] for i in range(n)]
rp=lambda n,a,b:K(n,lambda u:a*u+(b-a)*u*u/2)
MO=[1.36,0,.60];SX=-.091
S=[
 dict(id='k1',s=2.8,mb=1,road=170,riv=dict(loc=K(168,lambda u:(.7-2.6*sm(u),2.3,0))),car=dict(loc=K(168,lambda u:(-1.3+2.9*sm(u),0,0))),cam=[[0,[8.3,-.5,.8]],[1,[8.5,.5,1.0]]],look=[[0,[0,1.2,.62]],[1,[.5,1.0,.62]]],lens=30),
 dict(id='k2',s=2.0,mb=1,road=K(120,lambda u:26*(1-(1-min(1,u/.75))**2)),roll=0,steer=K(120,lambda u:-20*math.sin(math.pi*min(1,u/.75))),car=dict(loc=K(120,lambda u:(-2.2*(1-min(1,u/.75))**2,.5*(1-sm(u/.75)),0)),rot=K(120,lambda u:(0,-1.3*sm((u-.55)/.1)*(1-sm((u-.72)/.2)),22*(1-sm(u/.7))))),cam=[[0,[3.0,-2.0,.5]],[.7,[4.5,-1.9,.55]],[1,[4.55,-1.7,.58]]],look=[[0,[-.5,.3,.62]],[.7,[1.2,0,.6]],[1,[1.25,0,.6]]],lens=31),
 dict(id='k3',s=2.2,cam=[[0,[4.9,2.6,.62]],[1,[4.6,-1.6,.72]]],look=[[0,[.6,0,.62]],[1,[.8,0,.62]]],lens=32),
 dict(id='k4',s=2.6,riv=dict(loc=[-.2,-1.25,0]),car=dict(loc=[-.2,1.25,0]),cam=[[0,[7.2,-1.6,.75]],[1,[6.1,-1.5,.72]]],look=[[0,[1.2,-.05,.6]],[1,[1.3,-.35,.62]]],lens=29),
 dict(id='k5',s=2.0,hood=K(120,lambda u:74*E((u-.08)/.6)),el=[[0,20],[.45,170],[1,190]],cam=[[0,[3.1,-4.5,1.3]],[1,[2.0,-2.9,2.1]]],look=[[0,[1.1,0,.75]],[1,[1.25,0,.72]]],lens=33),
 dict(id='k6',s=3.3,nocar=1,job='C',el=210,eng=dict(loc=[0,0,.95],rot=K(198,lambda u:(20,0,36-56*sm(u)))),cam=[[0,[.1,-1.22,1.32]],[1,[-.05,-.95,1.27]]],look=[0,0,.95],lens=33,fd=.15),
 dict(id='k7',s=3.0,nocar=1,job='C',el=210,eng=dict(loc=[0,0,.95]),props=dict(scie=[0,.80]),pl=dict(scie=K(180,lambda u:(SX,.17*math.sin(u/.62*math.pi*8)*(1 if u<.62 else 0),1.135-.27*min(1,u/.62)**1.1+(max(0,u-.66)*3.5)))),
  cut=K(180,lambda u:(.05*E((u-.60)/.05)+.25*max(0,u-.66),-1.6*max(0,u-.66)**2*4,-120*max(0,u-.66))),cam=[[0,[-.92,-1.02,1.40]],[.6,[-.72,-.92,1.30]],[1,[-.66,-1.02,1.16]]],look=[[0,[-.05,-.05,.98]],[.62,[-.07,0,.95]],[1,[-.08,0,.86]]],lens=32,fd=.1),
 dict(id='k8',s=2.4,hood=74,mot=K(144,lambda u:1.15*(1-sm(u/.62))-.02*math.sin(math.pi*min(1,max(0,(u-.62)/.16)))),el=200,cam=[[0,[2.5,-3.3,1.75]],[1,[2.0,-2.6,1.85]]],look=[[0,[1.25,0,1.1]],[.6,[1.3,0,.75]],[1,[1.3,0,.7]]],lens=33),
 dict(id='k9',s=3.0,mb=1,nocar=1,road=K(180,lambda u:5*u),riv=dict(loc=[0,0,0]),cam=[[0,[1.95,-2.5,.5]],[1,[1.6,-1.95,.42]]],look=[[0,[1.35,-.7,.36]],[1,[1.42,-.7,.33]]],lens=34,fd=.1),
 dict(id='k10',s=3.6,dl=K(216,lambda u:58*E((u-.12)/.4)),dr=K(216,lambda u:58*E((u-.12)/.4)),int=45,ip=[-.1,-.2,1.15],el=50,cam=[[0,[1.3,-6.6,1.05]],[1,[-1.5,-5.4,1.35]]],look=[[0,[.1,0,.66]],[1,[.1,0,.68]]],lens=25.5),
 dict(id='k11',s=3.0,nocar=1,el=200,eng=dict(loc=[0,0,.95],rot=K(180,lambda u:(-16,0,18-28*u)),vil=rp(180,900,6000)),cam=[[0,[.35,-1.20,1.06]],[1,[-.08,-.78,1.02]]],look=[[0,[.03,0,.98]],[1,[-.03,0,.99]]],lens=32,fd=.15),
 dict(id='k12',s=2.4,mb=1,road=K(144,lambda u:10*u+130*u*u),car=dict(loc=K(144,lambda u:(-1.6+4.0*sm(u),0,0))),cam=[[0,[-4.6,-1.7,.5]],[1,[-3.3,-2.6,.7]]],look=[[0,[-1.2,0,.6]],[1,[1.6,0,.62]]],lens=29),
 dict(id='k13',s=3.0,props=dict(a87=[0,1.01]),el=40,cam=[[0,[5.6,-4.2,.7]],[1,[6.6,-1.3,.85]]],look=[[0,[-.2,.2,1.05]],[1,[-.3,.25,1.1]]],lens=28),
 dict(id='k14',s=3.4,nocar=1,riv=dict(loc=[0,0,0]),props=dict(etag=[.46,1.01]),el=90,cam=[[0,[-5.3,-1.9,1.0]],[.45,[-4.5,-1.2,1.25]],[1,[-3.9,-.75,1.42]]],look=[[0,[-1.3,0,.85]],[.45,[-2.0,0,1.12]],[1,[-2.05,0,1.28]]],lens=33,fd=.1),
 dict(id='k15',s=2.6,mb=1,road=200,riv=dict(loc=K(156,lambda u:(-1.6-1.3*sm(u),2.3,0))),car=dict(loc=K(156,lambda u:(.2+1.0*sm(u),0,0))),cam=[[0,[8.0,-.9,.8]],[1,[8.4,.5,.95]]],look=[[0,[-.2,1.0,.62]],[1,[.3,1.0,.62]]],lens=30),
 dict(id='k16',s=2.8,mb=1,road=220,car=dict(loc=[[0,[-.8,0,0]],[1,[.6,0,0]]]),cam=[[0,[5.6,1.5,.5]],[1,[5.2,-1.5,.58]]],look=[[0,[.2,0,.6]],[1,[.9,0,.6]]],lens=31),
 dict(id='k17',s=4.8,mb=1,road=K(288,lambda u:60*(1-(1-min(1,u/.6))**2)),riv=dict(loc=[[0,[-1.6,2.25,0]],[.55,[-.1,2.25,0]],[1,[-.1,2.25,0]]]),car=dict(loc=[[0,[-.8,0,0]],[.55,[.3,0,0]],[1,[.3,0,0]]]),cam=[[0,[8.3,.5,.7]],[1,[7.7,.9,.68]]],look=[[0,[.2,1.15,.6]],[1,[.4,1.12,.58]]],lens=30)]
for x in S: x['n']=round(x.pop('s')*60)
W=(.34,.15,.05);AC=(.62,.62,.64)
PR=dict(scie=[['box',[0,0,.060],[.0035,.90,.105],AC,.22,0,[0,0,0]]]+[['box',[0,-.39+i*.020,.0075],[.0034,.0125,.0125],AC,.25,0,[45,0,0]] for i in range(40)]+[['box',[0,-.47,.085],[.026,.05,.17],W,.35],['box',[0,-.54,.085],[.026,.035,.15],W,.35],['box',[0,-.505,.158],[.026,.10,.03],W,.35],['box',[0,-.505,.012],[.026,.10,.03],W,.35]]+[['cyl',[0,-.47,z],[.014,.014,.03],(.7,.5,.15),.2,0,[0,90,0]] for z in(.05,.12)],
 a87=[['txt:1987',[-2.6,.9,2.15],[1.75,1.75,.10],[1,.96,.94],.4,5,[90,0,90]]])
z=1.262;random.seed(4);e=[]
y=-.46
for w,h,c in((.035,.21,(.55,.03,.02)),(.05,.24,(.03,.10,.35)),(.03,.19,(.75,.6,.2)),(.045,.23,(.05,.25,.10)),(.04,.20,(.8,.8,.78)),(.05,.25,(.45,.05,.30)),(.035,.21,(.02,.02,.022))): e.append(['box',[-2.16,y,z+h/2],[.16,w*.94,h],list(c),.5]);y+=w
e.append(['box',[-2.16,y+.055,z+.098],[.16,.035,.22],[.7,.25,.03],.5,0,[-24,0,0]])
e+=[['cyl',[-2.16,.36,z+.06],[.15,.15,.12],[.45,.14,.06],.6],['cyl',[-2.16,.36,z+.125],[.17,.17,.025],[.45,.14,.06],.6]]
for i in range(22): a=i*137.5;t=14+(i%4)*15;e.append(['box',[-2.16+.07*math.cos(math.radians(a))*math.sin(math.radians(t))*1.5,.36+.10*math.sin(math.radians(a))*math.sin(math.radians(t)),z+.20+.06*math.cos(math.radians(t))],[.035,.006,.20],[.03,.26+.05*(i%3),.04],.45,0,[0,t,a]])
e+=[['box',[-2.16,.10,z+.075],[.012,.13,.15],[.65,.45,.12],.3,0,[0,-10,0]],['box',[-2.168,.10,z+.075],[.008,.10,.12],[.85,.85,.82],.5,0,[0,-10,0]]]
PR['etag']=e
R_={'k1','k2','k9','k12','k15','k16','k17'}
for nm,k in(('C',lambda x:x.get('job')=='C'),('E',lambda x:x['id']=='k11'),('R',lambda x:x['id'] in R_),('S',lambda x:x['id'] not in R_|{'k11'} and 'job' not in x)):
  L=[x for x in S if k(x)]
  j=dict(cfg=P_+('cfgc.json' if nm=='C' else 'cfg.json'),out=P_+'stills/',red=.24 if nm in 'EC' else .38,exp=.55,light=1.15,shots=L,props=PR,bounces=6,rx=1080,ry=1920,samples=56,dq='HIGH',dp='ACCURATE',gpu=1,resume=1,fstop=5,**(dict(rival=dict(model='evo',len=4.543,yaw=90)) if nm in 'RS' else {}),**(dict(road=[-1.15,3.4],mur=7) if nm=='R' else {}))
  json.dump(j,open(P_+nm+'.json','w'));j.update(only=[0,.5,1],out=P_+'apercu/',rx=270,ry=480,samples=12,resume=0,bounces=4,dq='FAST',dp='FAST');j.pop('gpu');j['threads']=2;json.dump(j,open(P_+'A'+nm+'.json','w'))
print(sum(x['n'] for x in S),[(x['id'],x['n']) for x in S])
