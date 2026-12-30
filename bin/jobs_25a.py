import json,math,numpy as np
S='/root/le-dossier/jobs/2026-12-25-A/stills/'
ro=dict(id='ro',model='1fbf29e297bd4a17ac39a00a378441d8',len=4.4,yaw=90);cy=dict(id='cy',model='657e71b3e2ad468196668e9c9df708fb',len=5.68,yaw=0)
de=dict(id='de',model='391b1ce9e5914e328be9127e77c6d5a0',len=4.22,yaw=0,rm=['Shock','Stars']);tg=dict(id='tg',model='7080f07056054b70b5a32cf065f4310c',len=75,yaw=90,maxdim=120)
ex=[dict(id='e%d'%k,model='5676b179b3b744c0aaae53a3dcea2300',len=1.0,yaw=k*47) for k in range(10)]
def fly(n,f):  # f(u)->(x,y,z centre, roulis°, tangage°, lacet°) : pivot au centre de la voiture (h .55)
  L=[];R=[]
  for i in range(n):
    u=i/(n-1);x,y,z,a,b,c=f(u);A,B,C=[math.radians(q) for q in(a,b,c)]
    Rx=np.array([[1,0,0],[0,math.cos(A),-math.sin(A)],[0,math.sin(A),math.cos(A)]]);Ry=np.array([[math.cos(B),0,math.sin(B)],[0,1,0],[-math.sin(B),0,math.cos(B)]]);Rz=np.array([[math.cos(C),-math.sin(C),0],[math.sin(C),math.cos(C),0],[0,0,1]])
    o=np.array([x,y,z])-Rz@Ry@Rx@np.array([0,0,.55]);L.append([u,[round(float(q),4) for q in o]]);R.append([u,[round(a,3),round(b,3),round(c,3)]])
  return dict(loc=L,rot=R)
sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)));si=lambda u,k,p=0:math.sin(2*math.pi*k*u+p)
JOBS={}
def job(n,objs,shots,**k): JOBS[n]=dict(dict(out=S,white=2,under=500,floor_rough=.75,resume=1,lin=1,threads=4,samples=5,dq='FAST',objs=objs,shots=shots),**k)
H0=lambda u:(-1.1+1.5*u,0,3.35+.35*math.sin(math.pi*u),10*si(u,.5)+ (0 if u<.55 else 360*sm((u-.55)/.75)),-14+10*u,0)
c0=dict(cam=[[0,[4.6,-11.6,1.5]],[1,[3.4,-11.9,1.7]]],look=[0,0,2.0],lens=36)
E0=H0(0)
job('A1',[ro,cy],[dict(id='a0',n=86,o=dict(cy={},ro=fly(86,H0)),**c0),
 dict(id='a12',n=70,o=dict(cy={},ro=fly(70,lambda u:(-1.1,0,3.35-1.1*(1-sm(u)),12*si(u,1)*(1-u),-14*sm(u),0))),**dict(c0,cam=[[0,[5.6,-10.4,1.1]],[1,[4.6,-11.6,1.5]]])),
 dict(id='a2',n=120,o=dict(cy={},ro=fly(120,lambda u:(-5+9.5*u,0,1.0+3.2*math.sin(math.pi*(.1+.8*u)),360*sm((u-.18)/.6),-22*math.cos(math.pi*u),0))),cam=[[0,[6.0,-12.6,1.2]],[1,[7.4,-12.2,1.4]]],look=[[0,[-1.6,0,2.0]],[.5,[0,0,2.4]],[1,[1.9,0,1.9]]],lens=33)],under=170)
job('A2',[ro],[dict(id='a1',n=44,o=dict(ro={}),cam=[[0,[6.8,-3.4,.8]],[1,[4.6,-5.8,1.1]]],look=[0,0,.55],lens=34),
 dict(id='a3',n=50,o=dict(ro=fly(50,lambda u:(0,0,2.5+.25*si(u,.6),-16+8*si(u,.5),-9+5*u,25*u))),cam=[[0,[5.6,-4.8,.35]],[1,[4.2,-6.0,.4]]],look=[0,0,2.1],lens=33),
 dict(id='a4',n=42,o=dict(ro=fly(42,lambda u:(0,0,1.8+.3*u,6*si(u,.7),-7,0))),cam=[[0,[-6.6,-3.2,.7]],[1,[-5.2,-4.6,.8]]],look=[0,0,1.45],lens=35),
 dict(id='a6',n=50,o=dict(ro=fly(50,lambda u:(0,0,.6+2.9*sm(u*1.1),3*si(u,1),-3*si(u,.5),0))),cam=[[0,[1.5,-11.5,1.6]],[1,[-.5,-11.8,1.9]]],look=[0,0,1.9],lens=36),
 dict(id='s1',o=dict(ro={}),cam=[.01,-.01,10],look=[0,0,0],lens=40),
 dict(id='a10',n=70,o=dict(ro={}),cam=[[0,[-7,-3.6,1.7]],[.5,[-2,-7.6,1.3]],[1,[4.4,-6.2,1.0]]],look=[0,0,.6],lens=33)])
job('A3',[ro],[dict(id='a8',n=62,o=dict(ro=fly(62,lambda u:(-5.5+5.5*sm(u/.55),0,.55+2.3*(1-sm(u/.55)),8*si(u,1)*(1-sm(u/.5)),-8*(1-sm(u/.6)),0))),cam=[[0,[8.4,-3.0,1.0]],[1,[6.4,-2.6,.85]]],look=[[0,[-1,0,1.3]],[.55,[0,0,.75]],[1,[0,0,.7]]],lens=36)],road=[-3.6,3.6],posts=[-6.5,9])
gr=[(-1.6+.8*(k%5),-.42 if k<5 else .42) for k in range(10)]
job('A4',[ro]+ex,[dict(id='a5',n=52,o=dict(ro=fly(52,lambda u:(0,0,2.45+.12*si(u,1),2*si(u,1),0,0)),**{'e%d'%k:dict(loc=[[i/51,[x,y,1.92+.12*si(i/51,1)]] for i in range(52)],rot=[180,0,k*47]) for k,(x,y) in enumerate(gr)}),cam=[[0,[4.6,-7.6,.7]],[1,[2.4,-8.6,.9]]],look=[0,0,1.65],lens=34)])
job('A5',[de],[dict(id='a7',n=50,road=60,o=dict(de=fly(50,lambda u:(-1.5+1.5*u,0,1.9+.3*si(u,.8),7*si(u,.6),-7,0))),cam=[[0,[7.6,-3.6,.7]],[1,[5.6,-5.0,.9]]],look=[0,0,1.5],lens=35)],road=[-3.6,3.6],posts=[-6.5,9])
job('A6',[ro,tg],[dict(id='a11',n=54,o=dict(ro={},tg=dict(loc=[[0,[-50,5,0]],[1,[-24,5,0]]])),cam=[[0,[5.6,-7.4,1.5]],[1,[4.6,-8.2,1.6]]],look=[0,1,1.1],lens=33)])
if __name__=='__main__':
  for n,j in JOBS.items(): json.dump(j,open('/root/le-dossier/jobs/t25/%s.json'%n,'w'))
  for n,j in JOBS.items(): json.dump(dict(j,only=[0,.5,1],rx=270,ry=480,threads=1,samples=4,resume=0,out='/root/le-dossier/jobs/t25/T_'),open('/root/le-dossier/jobs/t25/T_%s.json'%n,'w'))
  print(sum(s.get('n',1) for j in JOBS.values() for s in j['shots']))
