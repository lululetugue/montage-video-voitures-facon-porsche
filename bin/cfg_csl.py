import json,os
B=os.environ.get('LD_BASE','/root/le-dossier');BK=(.012,.012,.013)
c=dict(model='csl',pre=1,scale=1.0,yaw=90,off=[0,0,0],rm=[],rm_mat=[],join=[],keep=[],
 pivots=dict(hood=[0,-.87,.90],dl=[.83,-.80,.6],dr=[-.83,-.80,.6]),
 wheels=dict(fl=[.76,-1.4705,.3245],fr=[-.76,-1.4705,.3245],rl=[.75,1.256,.3245],rr=[-.75,1.256,.3245]),wheel_r=.3245,zones={},sens=dict(hood=-1,dl=-1,dr=1,wh=1),
 mats={'body':dict(c=[.33,.355,.375],r=.27,m=.85,coat=1),'carbon':dict(c=[.016,.016,.018],r=.2,m=.35,coat=1),'black':dict(c=BK,r=.4,m=0),'black_m':dict(c=[.02,.02,.021],r=.55,m=0),'doors':dict(c=[.03,.03,.032],r=.6,m=0),
  'glass':dict(glass=[.94,.95,.97],k=1.4),'d_glass':dict(glass=[.42,.43,.45],k=1.45),'r_glass':dict(glass=[.85,.06,.04],k=1.4),'o_glass':dict(glass=[.95,.5,.15],k=1.4),'lamp':dict(c=[.30,.30,.32],r=.12,m=.6,coat=1),
  'chrome':dict(c=[.72,.72,.74],r=.1,m=1),'silver':dict(c=[.40,.40,.42],r=.2,m=1),'material_10':dict(c=[.016,.016,.016],r=.68,m=0),'leather':dict(c=[.028,.028,.03],r=.55,m=0),'logo':dict(c=[.02,.02,.022],r=.3,m=.4),'plate':dict(c=[.02,.02,.022],r=.4,m=0),'cent':dict(c=[.05,.05,.055],r=.4,m=.3),'material_18':dict(c=[.02,.02,.02],r=.5,m=0),'material_19':dict(c=[.02,.02,.02],r=.4,m=0),'material':dict(c=[.02,.02,.021],r=.6,m=0)},
 engine=dict(model='cslmot',scale=1.0,rot=[0,0,90]),
 prims=[['box',[0,-1.40,.27],[1.10,1.0,.04],[.012,.012,.013],.6],['box',[0,-.90,.55],[1.25,.03,.56],[.014,.014,.015],.6],['box',[.60,-1.36,.50],[.05,.84,.36],[.014,.014,.015],.6],['box',[-.60,-1.36,.50],[.05,.84,.36],[.014,.014,.015],.6],['box',[0,-1.93,.42],[.9,.04,.28],[.02,.02,.022],.5]]+[['cyl',[q*x,y,.615],[.062,.062,.012],[1,.97,.92],.4,26,[90,0,0]] for q in(-1,1) for x,y in((.43,-1.985),(.575,-1.90))])
json.dump(c,open(B+'/csl/cfg.json','w'))
