import json
S='/root/le-dossier/jobs/2026-12-24-B/stills/'
nev=dict(id='nev',model='dce6df46393244f2a8408df7ec15dad6',len=4.75,yaw=90);tw=dict(id='tw',model='a96fb412e30f450c864f74e2124ac2de',len=3.43,yaw=-90);tb=dict(id='tb',model='4efeff45ae9e4e69b603162c872943c3',len=4.67,yaw=90)
R=[0,0,180]
def job(n,objs,shots,**k): json.dump(dict(dict(out=S,white=2,floor_rough=.75,road=[-3.6,0,3.6],posts=[-6.5,9],resume=1,lin=1,threads=4,samples=5,dq='FAST',objs=objs,shots=shots),**k),open('/root/le-dossier/jobs/t24/%s.json'%n,'w'))
job('N1',[nev,tw],[dict(id='v1',n=200,road=175,o=dict(nev=dict(rot=R,loc=[[0,[-3.9,-1.75,0]],[1,[4.2,-1.75,0]]]),tw=dict(loc=[[0,[.8,1.75,0]],[1,[-1.6,1.75,0]]])),cam=[[0,[9.5,-7,2.5]],[1,[11,-6,2.2]]],look=[[0,[-.6,0,.6]],[1,[1,0,.6]]],lens=33)])
job('N2',[nev],[dict(id='v2',n=190,road=230,o=dict(nev=dict(rot=R)),cam=[[0,[-7,-4.6,1.6]],[1,[-6.6,-1.4,1.1]]],look=[0,0,.6],lens=38),
 dict(id='v5',n=120,road=150,o=dict(nev=dict(rot=R)),cam=[[0,[4.4,-3.1,.45]],[1,[1.2,-4.2,.5]]],look=[[0,[.8,-.5,.55]],[1,[-.6,-.5,.55]]],lens=30)])
job('N3',[nev],[dict(id='v3',n=250,o=dict(nev={}),cam=[[0,[6.6,-4.6,1.3]],[.55,[1.5,-7.6,1.7]],[1,[-4.6,-6.4,1.5]]],look=[0,0,.55],lens=32),
 dict(id='v4',n=140,o=dict(nev=dict(rot=R,loc=[[0,[-4.6,0,0]],[1,[3.4,0,0]]])),cam=[0,-10.5,1.2],look=[0,0,.75],lens=33),
 dict(id='v7',n=210,o=dict(nev=dict(loc=[[0,[0,0,0]],[.25,[2,0,0]],[1,[26,0,0]]])),cam=[[0,[-6.4,-2.6,1.3]],[1,[-6.4,-1.6,1.2]]],look=[[0,[0,0,.6]],[1,[12,0,.6]]],lens=38),
 dict(id='s1',o=dict(nev={}),cam=[.01,-.01,13],look=[0,0,0],lens=40),dict(id='s2',o=dict(nev={}),cam=[5.2,-2.6,.8],look=[1.2,-.2,.5],lens=46)],road=None)
job('N4',[tb],[dict(id='v8',n=210,o=dict(tb={}),cam=[[0,[7.4,-1.2,.5]],[1,[5.6,-3.4,.75]]],look=[0,0,.6],lens=38)],road=None,white=.35)
job('N5',[tb],[dict(id='v9',n=160,road=170,o=dict(tb={}),cam=[[0,[7.8,-3.4,.9]],[1,[5,-7.4,1.7]]],look=[.35,0,.65],lens=38),
 dict(id='v10',n=170,road=190,o=dict(tb={}),cam=[[0,[-7,4,2.3]],[1,[-6.8,-3.6,1.5]]],look=[0,0,.65],lens=38),
 dict(id='v11',n=170,road=120,o=dict(tb={}),cam=[[0,[5.4,-5.6,1.1]],[1,[2.6,-7.4,1.5]]],look=[.2,0,.6],lens=31)])
job('N6',[nev,tb],[dict(id='v12',n=250,road=280,o=dict(nev=dict(loc=[[0,[-1.6,-1.75,0]],[.5,[1.2,-1.75,0]],[1,[.2,-1.75,0]]]),tb=dict(loc=[[0,[.8,1.75,0]],[.5,[-.8,1.75,0]],[1,[1.2,1.75,0]]])),cam=[[0,[9.8,-5.5,2]],[1,[10.6,2.5,2.3]]],look=[.4,0,.6],lens=34)])
job('N7',[nev],[dict(id='v6',n=120,road=120,o=dict(nev=dict(rot=R)),cam=[[0,[-5.6,-5.4,3.4]],[1,[-7.2,2.6,1.2]]],look=[[0,[0,0,.5]],[1,[-.3,0,.6]]],lens=36)])
job('N8',[tw],[dict(id='v13',n=96,road=90,o=dict(tw=dict(loc=[[0,[-5.5,0,0]],[1,[1.8,0,0]]])),cam=[[0,[7.2,-3.6,.9]],[1,[7,-2.2,.8]]],look=[[0,[-.8,0,.7]],[1,[1,0,.65]]],lens=36)])
job('N9',[nev,tw],[dict(id='v0',n=170,road=150,o=dict(nev=dict(rot=R,loc=[[0,[-4.4,-1.75,0]],[1,[3.4,-1.75,0]]]),tw=dict(loc=[[0,[1.0,1.75,0]],[1,[-1.9,1.75,0]]])),cam=[[0,[-1.2,-13.2,3.6]],[1,[1.8,-12.2,3.1]]],look=[[0,[-.5,0,.55]],[1,[.7,0,.55]]],lens=33)])
