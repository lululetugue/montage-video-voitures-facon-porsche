import json,sys
TY=90
U='cd3d00f0d5614612a723ffc884d8cdc7';B='24c595760e194e63bcfc96508338fd3a';T='7080f07056054b70b5a32cf065f4310c';C='4ed9674d1adf406bb1b358dd4a8c93a1';F='abefde1453ae4d78bd9bea70e80bb1b0';R='1a4be5c0ebaa4e99b1ba2d7ea213818b';E='8553f94d06e24cb4b0fde1080f281674'
THR=1
D='/root/le-dossier/jobs/2026-12-23-'
u=dict(id='u9',model=U,len=5,yaw=90);b=dict(id='bug',model=B,len=4.6,yaw=90)
A=dict(out=D+'A/stills/',white=2,floor_rough=.75,road=[-1.9,1.9],posts=[-5.5,9],resume=1)
jobs={
'A1':dict(A,objs=[u,dict(id='tgv',model=T,len=75,yaw=TY,maxdim=120)],lin=1,shots=[dict(id='r1',n=240,road=260,o=dict(u9=dict(loc=[[0,[-9,0,0]],[.45,[0,0,0]],[1,[5.4,0,0]]]),tgv=dict(loc=[[0,[-30,4.6,0]],[1,[-44,4.6,0]]])),cam=[[0,[9,-6.5,1.6]],[1,[14,-6,1.9]]],look=[[0,[-1,1,1.1]],[1,[4,.8,1]]],lens=30)]),
'A2':dict(A,objs=[u],shots=[dict(id='r2',n=240,road=260,o=dict(u9={}),cam=[[0,[7.8,-3.4,.9]],[1,[5,-7.4,1.7]]],look=[.35,0,.65],lens=38),
  dict(id='r4',n=180,road=200,o=dict(u9={}),cam=[[0,[-7,-4.5,2.6]],[1,[-7,3,1.6]]],look=[0,0,.7],lens=38),
  dict(id='s1',o=dict(u9={}),cam=[.01,-.01,13],look=[0,0,0],lens=40),dict(id='s2',o=dict(u9={}),cam=[3.6,-3.6,.6],look=[1.5,-.9,.45],lens=50),dict(id='s3',o=dict(u9={}),cam=[8,0,.9],look=[0,0,.6],lens=50)]),
'A3':dict(A,objs=[u,b],lin=1,shots=[dict(id='r3',n=240,road=260,o=dict(u9=dict(loc=[[0,[-5.5,-1.7,0]],[1,[3,-1.7,0]]]),bug=dict(loc=[[0,[.2,1.7,0]],[1,[-2.2,1.7,0]]])),cam=[[0,[9.5,-7,2.6]],[1,[11,-5.5,2.2]]],look=[[0,[0,0,.6]],[1,[1,0,.6]]],lens=34),
  dict(id='s4',o=dict(bug={}),cam=[6.4,-5.4,1.5],look=[.5,0,.55],lens=40)])}
S=dict(out=D+'B/stills/',white=2,ls=2.2,floor=[.004,.006,.012],floor_rough=.6,resume=1)
f=dict(id='fl',model=F,len=31,yaw=-90);c=dict(id='cdg',model=C,len=26.1,yaw=90);e=dict(id='eif',model=E,len=33,col=[.5,.33,.2]);r=dict(id='raf',model=R,len=1.53,yaw=0)
jobs.update({
'B1':dict(S,objs=[f,e],shots=[dict(id='c1',n=240,o=dict(fl=dict(loc=[0,0,-1.2]),eif=dict(loc=[[0,[-15,9,0]],[.12,[-15,9,0]],[.62,[-15,9,5.4]]],rot=[[0,[0,0,0]],[.12,[0,3,0]],[.62,[0,100,0]],[.68,[0,96,0]],[.74,[0,100,0]]])),cam=[[0,[33,-30,17]],[1,[27,-27,21]]],look=[[0,[-3,3,10]],[.62,[0,3,2.5]],[1,[0,2,2]]],lens=[[0,27],[1,31]])]),
'B2':dict(S,objs=[f,c],shots=[dict(id='c2',n=240,o=dict(fl=dict(loc=[0,8,-1.2]),cdg=dict(loc=[-2,-5,-.95])),cam=[[0,[30,-9,9]],[1,[24,-22,17]]],look=[3,0,1],lens=27),dict(id='t2',o=dict(cdg=dict(loc=[0,0,-.95])),cam=[22,-13,6],look=[2,0,1.5],lens=32),dict(id='t1',o=dict(fl=dict(loc=[0,8,-1.2]),cdg=dict(loc=[-2,-5,-.95])),cam=[-.3,0,58],look=[0,0,0],lens=36)]),
'B3':dict(S,objs=[f,r],shots=[dict(id='c3',n=240,o=dict(fl=dict(loc=[0,0,-1.2]),raf=dict(loc=[[0,[4,-3.7,2.56]],[.3,[4.2,-3.7,2.56]],[.72,[14.8,-3.7,2.56]],[1,[23,-3.7,4.8]]],rot=[[0,[0,0,0]],[.7,[0,0,0]],[1,[0,-14,0]]])),cam=[[0,[7.2,-6.3,3.5]],[.3,[7.6,-6.4,3.5]],[.72,[18.6,-7.4,3.6]],[1,[27,-7.6,4.4]]],look=[[0,[4,-3.7,2.8]],[.3,[4.3,-3.7,2.8]],[.72,[14.6,-3.7,3]],[1,[23,-3.7,4.9]]],rig=[[0,[4,-3,0]],[1,[21,-3,0]]],lens=34),
  dict(id='c4',n=240,o=dict(fl=dict(loc=[0,0,-1.2])),cam=[[0,[27,-15,4]],[1,[22,-20,14]]],look=[5,-3,1.5],lens=29),dict(id='t3',o=dict(fl=dict(loc=[0,0,-1.2])),cam=[23,-3.7,8],look=[2,-3.7,1.8],lens=32)])})
for k,j in jobs.items(): json.dump(dict(j,threads=4,samples=5,dq='FAST'),open('/root/le-dossier/jobs/t23/%s.json'%k,'w'));json.dump(dict(j,only=[0,.5,1],samples=6,rx=270,ry=480,resume=0,threads=2,out='/root/le-dossier/jobs/t23/p_'),open('/root/le-dossier/jobs/t23/%s_t.json'%k,'w'))
