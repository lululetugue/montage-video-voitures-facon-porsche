# plans du duel BMW M3 CSL / Ferrari 360 (rendu dans le conteneur, CPU)
import json,os,sys
PC='LD_BASE' in os.environ;P_=os.environ.get('LD_BASE','/root/le-dossier')+'/csl/';sm=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
K=lambda n,f:[[i/(n-1),f(i/(n-1))] for i in range(n)]
S=[
 dict(id='f1',n=208,road=150,riv=dict(loc=K(208,lambda u:[1.3-1.9*sm(u),2.45,0])),car=dict(loc=K(208,lambda u:[-2.6+3.0*sm(u*1.05),0,0])),cam=[[0,[7.9,-.7,.62]],[1,[8.0,-.4,.8]]],look=[[0,[0,1.8,.62]],[1,[.2,1.25,.68]]],lens=[[0,27],[1,31]]),
 dict(id='f2',n=166,road=125,riv=dict(loc=K(166,lambda u:[-.6-7.5*u**1.7,2.45,0])),car=dict(loc=K(166,lambda u:[.4+1.3*sm(u),0,0])),cam=[[0,[8.0,-.4,.8]],[1,[7.2,-1.9,.75]]],look=[[0,[.2,1.25,.68]],[1,[.9,.7,.68]]],lens=31),
 dict(id='f4',n=204,nocar=1,road=165,riv=dict(loc=K(204,lambda u:[-.9+1.6*u,0,0])),cam=[[0,[5.9,-2.6,.62]],[1,[4.6,-4.3,.9]]],look=[[0,[.1,0,.55]],[1,[.4,0,.56]]],lens=33),
 dict(id='f5',n=210,road=230,car=dict(loc=K(210,lambda u:[-1.6+3.6*sm(u),0,0])),riv=dict(loc=K(210,lambda u:[-2.6-7*u,2.45,0])),cam=[[0,[5.6,.2,.75]],[1,[8.2,-.3,1.0]]],look=[[0,[-1.0,1.2,.66]],[1,[1.4,1.0,.66]]],lens=29),
 dict(id='f16',n=134,nocar=1,road=165,riv=dict(loc=K(134,lambda u:[-1.7+2.6*u,0,0])),cam=[[0,[3.0,-4.6,.5]],[1,[5.2,-3.9,.6]]],look=[[0,[-.6,0,.52]],[1,[1.0,0,.52]]],lens=30)]
for x in S: x['mb']=1
j=dict(cfg=P_+'cfg.json',out=P_+'stills/',red=.38,exp=.4,shots=S,bounces=4,rx=720,ry=1280,samples=20,dq='BALANCED',dp='FAST',resume=1,fstop=5.6,road=[-1.25,3.75],mur=8,rival=dict(model='f360',len=4.477,yaw=90),threads=1)
if PC: j.update(bounces=6,rx=1080,ry=1920,samples=64,dq='HIGH',dp='ACCURATE',gpu=1);j.pop('threads')
json.dump(j,open(P_+'F.json','w'));j.update(only=[0,.5,1],out=P_+'apercu_f/',rx=360,ry=640,samples=12,resume=0,threads=2);json.dump(j,open(P_+'AF.json','w'))
