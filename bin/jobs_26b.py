exec(open('/root/le-dossier/bin/jobs_26a.py').read().split("# a0 :")[0].replace("2026-12-25-A','2026-12-26-A'","2026-12-25-A','2026-12-26-B'"))
FM='e89589184eac42c08028db5cba3f6499';PA=[('material_10',(.9,.17,.0)),('material_6',(.02,.02,.025)),('material_9',(.02,.02,.025))]
f=lambda i,**k:dict(dict(id=i,model=FM,len=5.5,yaw=90,paint=PA),**k)
f1=f('f1');ho=dict(id='ho',model='a42d8857681243559041b2b74af72206',len=1.8,yaw=0);ga=dict(id='ga',model='0e80fda58290484e95cdc18c2e7d9c1a',len=3,yaw=0)
KR=(.42,.23,.09)
pod=dict(id='po',prim=[['cyl',[0,0,.12],[6.6,6.6,.24],[0,0,0],(.02,.02,.022),.3,0],['tor',[0,0,.24],[7.2,7.2,.5],[0,0,0],RD,.4,1.6]])
def colis(i,a,b,h,x,f): return dict(id=i,prim=[['box',[0,0,h/2],[a,b,h],[0,0,0],KR,.85,0],['box',[0,0,h/2],[a*1.004,b*.16,h*1.004],[0,0,0],(.75,.6,.36),.5,0],['txt',[0,-b/2-.01,h*.62],[f,0,0],[90,0,0],(.03,.01,.0),.6,0,x],['txt',[a/2+.01,0,h*.3],[f*.8,0,0],[90,0,90],(.03,.01,.0),.6,0,x]])
tour=lambda u:[0,0,55*math.sin(u*9)]
# b0 : l'acheteur et la F1, qui disparaît dans le sol
job('B1',[f1,ho,pod],[dict(id='b0',n=82,o=dict(po={},f1=dict(loc=K(82,lambda u:(0,0,.26-3.2*max(0,min(1,(u-.52)/.16))**2)),rot=K(82,lambda u:(0,0,-20+40*u))),ho=dict(loc=[2.6,-3.7,0],rot=K(82,lambda u:(0,0,150-130*E3((u-.66)/.25))))),cam=[[0,[7.6,-10.2,2.2]],[.5,[6.6,-9.8,2.0]],[1,[5.0,-8.8,1.7]]],look=[[0,[.5,0,.9]],[.55,[.6,-.4,.9]],[1,[2.0,-2.4,1.05]]],lens=33),
 dict(id='b13',n=86,o=dict(po={},ho=dict(loc=[.9,-3.7,0],rot=K(86,lambda u:(0,0,70*math.sin(u*8))))),cam=[[0,[1.6,-8.6,1.5]],[1,[.4,-9.6,1.8]]],look=[[0,[.9,-3.0,1.0]],[1,[.5,-2.4,1.1]]],lens=33)],under=0)
blk=dict(id='bk',prim=[['cyl',[0,0,.18],[2.0,2.0,.36],[0,0,0],(.10,.03,.012),.35,0],['cyl',[0,0,.37],[1.6,1.6,.05],[0,0,0],(.16,.05,.02),.3,0]])
def strike(u): # deux coups
  g=lambda v:-34*(1-min(1,max(0,v))**2) if v<1 else -9*math.sin(min(1,(v-1)*3)*math.pi)
  return g(u/.26) if u<.42 else (-34*math.sin(math.pi/2*min(1,(u-.42)/.14)) if u<.56 else g((u-.56)/.13))
job('B2',[ga,blk],[dict(id='b1',n=84,o=dict(bk=dict(loc=[1.22,0,0]),ga=dict(loc=K(84,lambda u:(0+1.5*(1-math.cos(math.radians(strike(u)))),0,.40-1.5*math.sin(math.radians(strike(u))))),rot=K(84,lambda u:(0,strike(u),0)))),cam=[[0,[4.4,-4.6,2.0]],[1,[3.4,-4.2,1.5]]],look=[[0,[.7,0,1.0]],[1,[.8,0,.7]]],lens=33)],under=80)
job('B3',[f1],[dict(id='b2',n=94,o=dict(f1={}),cam=[[0,[7.4,-1.2,.6]],[.5,[5.6,-6.0,1.2]],[1,[-1.6,-9.2,1.5]]],look=[[0,[.8,0,.5]],[1,[0,0,.5]]],lens=33),
 dict(id='b5',n=70,road=60,o=dict(f1=dict(loc=K(70,lambda u:(-1.5+16*max(0,u-.35)**2/.42,0,0)))),cam=[[0,[-6.8,-3.2,1.1]],[1,[-7.0,-3.0,1.0]]],look=[[0,[0,0,.6]],[1,[4,0,.6]]],lens=33),
 dict(id='b10',n=74,road=150,o=dict(f1=dict(loc=[[0,[-1.0,0,0]],[1,[.8,0,0]]])),cam=[[0,[7.0,-3.6,.5]],[1,[6.0,-6.4,.8]]],look=[0,0,.5],lens=33),
 dict(id='b11',n=64,road=110,o=dict(f1={}),cam=[[0,[-6.6,1.6,1.0]],[1,[-6.0,-3.6,1.2]]],look=[[0,[-.6,0,.6]],[1,[-.2,0,.6]]],lens=33)],road=[-3.6,3.6],posts=[-6.5,9])
job('B4',[f('fx',expl=1)],[dict(id='b3',n=74,o=dict(fx=dict(ex=[[i/73,round(.95*E3(i/73/.4)+.12*i/73,4)] for i in range(74)],rot=K(74,lambda u:(0,0,24*u)))),cam=[[0,[7.0,-7.6,1.8]],[1,[7.6,-9.6,2.4]]],look=[[0,[0,0,.8]],[1,[0,0,1.6]]],lens=32),
 dict(id='b8',n=74,o=dict(fx=dict(ex=[[0,.9],[.42,0],[1,0]])),cam=[[0,[7.0,-8.0,1.8]],[1,[5.6,-8.8,1.5]]],look=[[0,[0,0,1.2]],[1,[0,0,.9]]],lens=32)],under=200)
job('B5',[f('f1'),f('f2',paint=[('material_10',(.9,.17,.0)),('material_6',(.01,.12,.5)),('material_9',(.02,.02,.025))])],[dict(id='b4',n=90,o=dict(f1=dict(loc=K(90,lambda u:(.4-.0*u,-1.55-2*(1-E3((u+.12)/.3)),0))),f2=dict(loc=K(90,lambda u:(.4,1.55+2*(1-E3((u+.12)/.3)),0)))),cam=[[0,[12.4,-1.6,3.0]],[1,[11.8,1.6,3.4]]],look=[[0,[0,0,.5]],[1,[0,0,.4]]],lens=32)],under=0)
co=colis('co',5.9,2.6,1.75,'COLIS F1',.72);cp=colis('cp',1.5,1.1,1.0,'COLIS PERDU',.2)
job('B6',[co,ho],[dict(id='b6',n=64,o=dict(co=dict(loc=K(64,lambda u:(-.4,.6,bounce(u,.32,0,7)))),ho=dict(loc=[2.3,-2.0,0],rot=K(64,lambda u:(0,0,120-60*E3((u-.3)/.3))))),cam=[[0,[5.6,-9.6,1.8]],[1,[4.6,-9.2,1.6]]],look=[[0,[.2,0,1.5]],[1,[.4,0,1.1]]],lens=33)],under=0)
job('B7',[f('f1'),cp],[dict(id='b7',n=76,road=0,o=dict(f1=dict(loc=[.2,1.5,0]),cp=dict(loc=K(76,lambda u:(-7+15*(u**1.5) if u<.62 else -7+15*(.62**1.5)+7.2*(u-.62)**.9*.25,-1.7,.12+.10*abs(math.sin(u*40))*(1-u))),rot=K(76,lambda u:(3*math.sin(u*37),4*math.sin(u*29),14*math.sin(u*7))))),cam=[[0,[5.6,-9.8,1.6]],[1,[6.4,-9.4,1.5]]],look=[[0,[.3,0,.9]],[1,[.7,0,.8]]],lens=33)],road=[-3.6,3.6],posts=[-6.5,9])
sec=dict(id='se',prim=[['box',[0,0,.95],[6.4,2.9,1.9],[0,0,0],RD,.5,.25],['txt',[0,-1.47,.95],[1.25,0,0],[90,0,0],(1,1,1),.5,1.2,'SECRET'],['txt',[3.22,0,.95],[.62,0,0],[90,0,90],(1,1,1),.5,1.2,'SECRET']])
job('B8',[f1,sec],[dict(id='b9b',n=72,o=dict(f1={},se=dict(loc=K(72,lambda u:(0,0,0 if u>.5 else bounce(u,.3,0,6)))),),cam=[[0,[7.4,-8.6,1.6]],[1,[6.2,-9.4,1.5]]],look=[[0,[0,0,1.3]],[1,[0,0,1.0]]],lens=32)],under=0)
fk=f('fk',paint=None,col=KR);fk.pop('paint')
job('B9',[fk,ho],[dict(id='b9',n=100,o=dict(fk=dict(loc=K(100,lambda u:(0+.25*max(0,math.sin(u*14))*(u>.45),0,0)),rot=K(100,lambda u:(1.6*math.sin(u*28)*(u>.45),0,0))),ho=dict(loc=K(100,lambda u:(-3.5+.25*max(0,math.sin(u*14))*(u>.45),-.2,0)),rot=[0,0,90])),cam=[[0,[5.0,-10.6,1.5]],[1,[2.4,-11.4,1.6]]],look=[[0,[-.4,0,.8]],[1,[-.4,0,.8]]],lens=33)],under=0)
pr=dict(id='pr',prim=[['box',[0,0,.55],[3.4,.14,1.1],[0,0,0],RD,.45,.4],['txt',[0,-.08,.55],[.98,0,0],[90,0,0],(1,1,1),.5,1.3,'- 21 %']])
job('B10',[f1,pr],[dict(id='b12',n=68,o=dict(f1={},pr=dict(loc=K(68,lambda u:(-.6,-.2,bounce(u,.36,1.18,6))),rot=K(68,lambda u:(0,-6,24)))),cam=[[0,[6.4,-9.2,1.0]],[1,[5.2,-9.0,1.2]]],look=[.2,0,1.05],lens=33)],under=60)
if __name__=='__main__':
  D='/root/le-dossier/jobs/t26/'
  for n,j in JOBS.items(): json.dump(j,open(D+'%s.json'%n,'w'));json.dump(dict(j,only=[0,.45,1],rx=270,ry=480,threads=1,samples=4,resume=0,out=D+'T_'),open(D+'T_%s.json'%n,'w'))
  print(sum(s.get('n',1) for j in JOBS.values() for s in j['shots']))
