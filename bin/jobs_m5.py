# BMW M5 E60 : 107 chevaux cachés + pote en Lamborghini. PC : LD_BASE=...le_dossier
import json,math,os
B_=os.environ.get('LD_BASE','/root/le-dossier')+'/';P_=B_+'m5/';os.makedirs(P_+'stills',exist_ok=True)
E=lambda x:1-(1-min(1,max(0,x)))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def K(n,f): return [[i/(n-1),(lambda v:[round(q,4) for q in v] if isinstance(v,tuple) else round(v,4))(f(i/(n-1)))] for i in range(n)]
rp=lambda n,a,b:K(n,lambda u:a*u+(b-a)*u*u/2)
MO=[1.52,0,.60]
S=[
 dict(id='h1',s=2.9,mb=1,road=K(174,lambda u:30*(1-(1-min(1,u/.7))**2)),roll=0,steer=K(174,lambda u:-22*math.sin(math.pi*min(1,u/.7))),car=dict(loc=K(174,lambda u:(-2.3*(1-min(1,u/.7))**2,.6*(1-sm(u/.7)),0)),rot=K(174,lambda u:(0,-1.3*sm((u-.55)/.1)*(1-sm((u-.7)/.2)),20*(1-sm(u/.65))))),cam=[[0,[2.9,-1.9,.5]],[.65,[5.0,-1.9,.55]],[1,[5.1,-1.6,.6]]],look=[[0,[-.6,.35,.68]],[.65,[1.5,0,.66]],[1,[1.6,0,.68]]],lens=32),
 dict(id='h2',s=2.7,cam=[[0,[4.3,-1.7,.75]],[1,[3.5,-1.15,.86]]],look=[[0,[2.0,-.45,.72]],[1,[2.05,-.52,.72]]],lens=34,fd=.1),
 dict(id='h3',s=2.0,nocar=1,el=6,props=dict(b0=[0,.55],b1=[.55,1.01]),cam=[[0,[.10,-.62,1.36]],[.5,[.03,-.40,1.24]],[1,[0,-.36,1.22]]],look=[0,0,.98],lens=40,fd=0),
 dict(id='h4',s=2.4,mb=1,road=K(144,lambda u:20*u+150*u*u),car=dict(loc=K(144,lambda u:(-2.6+4.8*sm(u),0,0))),cam=[[0,[4.4,-2.4,.45]],[1,[7.4,-2.1,.65]]],look=[[0,[-1.0,.1,.68]],[1,[2.0,.1,.66]]],lens=30),
 dict(id='h5',s=3.2,cam=[[0,[4.9,-4.6,.75]],[1,[6.3,-2.2,.66]]],look=[[0,[.4,0,.66]],[1,[1.0,0,.68]]],lens=34),
 dict(id='h6',s=3.8,mb=1,nocar=1,road=170,riv=dict(loc=[[0,[-2.4,0,0]],[1,[1.0,0,0]]]),cam=[[0,[4.6,-2.4,.5]],[1,[5.6,-3.6,.7]]],look=[[0,[-1.0,0,.52]],[1,[.7,0,.55]]],lens=31),
 dict(id='h7',s=3.0,dl=K(180,lambda u:62*E((u-.35)/.4)),dr=K(180,lambda u:62*E((u-.35)/.4)),int=50,ip=[-.2,-.2,1.25],el=60,cam=[[0,[.6,-6.8,1.1]],[1,[-1.6,-5.6,1.35]]],look=[[0,[0,0,.72]],[1,[-.1,0,.74]]],lens=26),
 dict(id='h8',s=2.7,mb=1,road=190,riv=dict(loc=K(162,lambda u:(.4-3.4*sm(u),2.5,0))),car=dict(loc=K(162,lambda u:(-1.6+3.0*sm(u),0,0))),cam=[[0,[8.4,-.5,.8]],[1,[8.6,-.7,.95]]],look=[[0,[0,1.35,.66]],[1,[.7,1.05,.68]]],lens=30),
 dict(id='h9',s=1.9,props=dict(bb=[0,1.01]),el=80,cam=[[0,[-5.6,-1.6,1.7]],[1,[-3.9,-.55,1.62]]],look=[[0,[-1.5,0,1.05]],[1,[-1.8,0,1.26]]],lens=34,fd=.2),
 dict(id='h10',s=1.7,eng=dict(loc=MO,vil=rp(102,200,700)),hood=K(102,lambda u:66*E((u-.03)/.55)),el=[[0,20],[.45,190],[1,200]],cam=[[0,[5.8,-2.4,1.3]],[1,[4.6,-1.7,2.45]]],look=[[0,[1.4,0,.8]],[1,[1.5,0,.76]]],lens=36),
 dict(id='h11',s=2.9,nocar=1,el=190,eng=dict(loc=[0,0,.95],rot=K(174,lambda u:(-12-30*sm(u/.6),0,-20+22*u)),vil=rp(174,700,1500)),cam=[[0,[-.2,-1.95,1.05]],[1,[.12,-1.5,.98]]],look=[0,0,1.0],lens=33,fd=.3),
 dict(id='h12',s=2.5,mb=1,road=260,car=dict(loc=[[0,[-2.6,0,0]],[1,[1.2,0,0]]]),cam=[[0,[3.1,-4.6,.5]],[1,[5.9,-4.4,.65]]],look=[[0,[-.9,0,.66]],[1,[1.6,0,.66]]],lens=30),
 dict(id='h13',s=1.7,eng=dict(loc=K(102,lambda u:(1.52+1.1*sm((u-.3)/.7),0,.60+1.35*sm(u/.8))),rot=K(102,lambda u:(0,0,-18*sm(u))),vil=rp(102,300,800)),hood=66,el=210,cam=[[0,[4.7,-3.4,1.7]],[1,[5.9,-4.0,1.9]]],look=[[0,[1.6,0,.85]],[1,[1.9,0,1.4]]],lens=36),
 dict(id='h14',s=2.9,nocar=1,el=200,eng=dict(loc=[0,0,.95],rot=K(174,lambda u:(-40,0,12-22*u)),vil=rp(174,900,6200)),cam=[[0,[.5,-1.4,1.0]],[1,[-.1,-.85,.93]]],look=[[0,[.05,0,.98]],[1,[-.05,0,.97]]],lens=32,fd=.2),
 dict(id='h15',s=2.6,mb=1,road=280,car=dict(loc=[[0,[-1.0,0,0]],[1,[1.6,0,0]]]),cam=[[0,[-6.3,-2.0,.7]],[1,[-5.0,-3.6,.95]]],look=[[0,[-.8,0,.68]],[1,[.6,0,.7]]],lens=32),
 dict(id='h16',s=3.0,cam=[[0,[-5.6,-3.0,.85]],[1,[-5.9,.6,.8]]],look=[[0,[-.6,0,.7]],[1,[-1.0,0,.72]]],lens=33),
 dict(id='h17',s=2.6,mb=1,road=200,car=dict(loc=[[0,[-.6,0,0]],[1,[.5,0,0]]]),cam=[[0,[6.4,1.5,.6]],[1,[5.8,-1.3,.62]]],look=[[0,[.4,0,.68]],[1,[1.0,0,.68]]],lens=32),
 dict(id='h18',s=4.4,mb=1,road=K(264,lambda u:60*(1-(1-min(1,u/.75))**2)),riv=dict(loc=[[0,[-2.0,2.5,0]],[.6,[-.2,2.5,0]],[1,[-.2,2.5,0]]]),car=dict(loc=[[0,[-1.2,0,0]],[.6,[.3,0,0]],[1,[.3,0,0]]]),cam=[[0,[8.8,.6,.75]],[1,[8.3,.95,.72]]],look=[[0,[.2,1.3,.66]],[1,[.4,1.25,.64]]],lens=30)]
for x in S: x['n']=round(x.pop('s')*60)
N=(.012,.012,.013);dk=lambda z,led:[['box',[0,0,.90],[.9,.7,.06],[.004,.004,.005],.35],['box',[0,0,.933],[.36,.24,.012],[.012,.012,.013],.25],['cyl',[0,0,.945],[.215,.215,.016],[.30,.30,.32],.22],['cyl',[0,0,z],[.19,.19,.04],[.022,.022,.024],.35],['txt:POWER',[0,0,z+.0208],[.052,.052,.02],[1,1,1] if not led else [1,.05,.03],.4,3 if not led else 14],['box',[0,-.062,z+.021],[.05,.007,.003],[.12,.01,.01] if not led else [1,.05,.03],.4,0 if not led else 30]]
AN=[45,0,0];q=22.6  # vitre arrière : normale penchée vers l'arrière
PR=dict(b0=dk(.968,0),b1=dk(.956,1),bb=[['box',[-1.80,0,1.42],[.008,.34,.34],[.95,.58,.01],.4,.6,[45,0,0]],['box',[-1.806,0,1.42],[.006,.355,.355],N,.5,0,[45,0,0]],['txt:BÉBÉ',[-1.812,0,1.455],[.135,.135,.01],N,.5,0,[90,0,-90]],['txt:À BORD',[-1.812,0,1.355],[.095,.095,.01],N,.5,0,[90,0,-90]]])
PR['bb'][1][1][0]=-1.794
R_={'h1','h4','h6','h8','h12','h15','h17','h18'};M_={'h3','h11','h14'}
for nm,k in(('E',lambda i:i in M_),('R',lambda i:i in R_),('S',lambda i:i not in R_|M_)):
  j=dict(cfg=P_+'cfg.json',out=P_+'stills/',red=.24 if nm=='E' else .38,exp=.4,shots=[x for x in S if k(x['id'])],props=PR,bounces=6,rx=1080,ry=1920,samples=64,dq='HIGH',dp='ACCURATE',gpu=1,resume=1,fstop=4,**(dict(road=[-1.25,3.75],mur=8,rival=dict(model='gal',len=4.30,yaw=90)) if nm=='R' else {}))
  json.dump(j,open(P_+nm+'.json','w'));j.update(only=[0,.5,1],out=P_+'apercu/',rx=270,ry=480,samples=12,resume=0,bounces=4,dq='FAST',dp='FAST');j.pop('gpu');j['threads']=1;json.dump(j,open(P_+'A'+nm+'.json','w'))
print(sum(x['n'] for x in S))
