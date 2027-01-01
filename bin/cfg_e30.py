import json,os
B=os.environ.get('LD_BASE','/root/le-dossier');N=(.012,.012,.013);M=lambda c,r,m=0,**k:dict(c=list(c),r=r,m=m,**k)
c=dict(model='e30',pre=1,scale=1.0,yaw=90,off=[0,0,0],rm=[],rm_mat=[],join=[],keep=[],
 pivots=dict(hood=[0,-2.07,.73],dl=[.72,-.74,.6],dr=[-.72,-.74,.6],mot=[0,-1.35,.5]),
 wheels=dict(fl=[.69,-1.405,.316],fr=[-.69,-1.405,.316],rl=[.71,1.185,.325],rr=[-.71,1.185,.325]),wheel_r=.318,zones={},sens=dict(hood=1,dl=-1,dr=1,wh=1),
 mats={'Bumprearok0011Mtl':M((.56,.008,.006),.2,.0,coat=1),'Chassis0051Mtl':M((.34,.008,.006),.4),'Engine10011Mtl':M(N,.5),'Wipers1Mtl':M(N,.45),'Interior0081Mtl':M((.02,.02,.022),.6),'Interior0221Mtl':M((.03,.03,.032),.6),'Interior0191Mtl':M(N,.6),'Interior0231Mtl':M(N,.6),'Interior0321Mtl':M((.02,.02,.021),.5),'Trunk1Mtl':M(N,.6),'Movsteer100041Mtl':M(N,.45),
  'Window1Mtl':dict(glass=[.60,.61,.63],k=1.45),'Tailsglow1Mtl':dict(glass=[.74,.75,.77],k=1.45),'Tails20011Mtl':M((.5,.06,.004),.2,0,coat=1),'Tails20031Mtl':M((.5,.008,.006),.2,0,coat=1),'Tails20021Mtl':M((.7,.7,.7),.15,.5),'Engine10021Mtl':M((.55,.55,.57),.18,1)},
 engine=dict(model='e30mot',scale=1.0,rot=[0,0,90]),
 prims=[['cyl',[q*x,y,.632],[d,d,.006],[1,.95,.86],.4,e,[90,0,0]] for q in(-1,1) for x,y,d,e in((.415,-2.012,.10,16),(.59,-1.972,.10,16))])
json.dump(c,open(B+'/e30/cfg.json','w'));c['engine']=dict(model='e30cul',scale=1.0,rot=[0,0,90]);json.dump(c,open(B+'/e30/cfgc.json','w'))
