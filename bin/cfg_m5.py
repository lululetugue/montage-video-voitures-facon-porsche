import json,os
B=os.environ.get('LD_BASE','/root/le-dossier');N=(.012,.012,.013);M=lambda c,r,m=0,**k:dict(c=list(c),r=r,m=m,**k)
c=dict(model='m5',pre=1,scale=1.0,yaw=90,off=[0,0,0],rm=[],rm_mat=['material_2'],join=[],keep=[],
 pivots=dict(hood=[0,-.92,1.02],dl=[.87,-.90,.6],dr=[-.87,-.90,.6]),
 wheels=dict(fl=[.83,-1.543,.351],fr=[-.83,-1.543,.351],rl=[.83,1.329,.351],rr=[-.83,1.329,.351]),wheel_r=.351,zones={},sens=dict(hood=-1,dl=-1,dr=1,wh=1),
 mats={'material_0':M((.010,.032,.115),.24,.6,coat=1),'material_1':M((.03,.03,.032),.25,.3),'material_10':M(N,.6),'material_11':M(N,.6),'material_3':M(N,.55),'material_9':M(N,.6),'material_16':M(N,.4),'material_24':M(N,.45),'material_26':M((.045,.028,.02),.5),
  'material_12':M((.50,.50,.52),.18,1),'material_4':M((.32,.32,.33),.3,1),'material_8':M((.10,.10,.105),.35,.8),'material_25':M((.014,.014,.014),.7),'material_13':M((.4,.4,.42),.3,1),'material_15':M((.6,.6,.62),.03,1),
  'material_5':dict(glass=[.94,.94,.95],k=1.4),'material_6':M((.6,.02,.015),.25),'material_7':dict(glass=[.8,.03,.02],k=1.4),'material_17':M((.65,.65,.67),.12,1),'material_18':M((.05,.05,.055),.2,.6),'material_19':M((.8,.35,.05),.3),'material_20':dict(glass=[.96,.97,.98],k=1.12),'material_21':dict(glass=[.92,.94,.97],k=1.4),'material_22':dict(glass=[.93,.94,.96],k=1.2),
  'material_27':dict(glass=[.50,.51,.53],k=1.45),'material_28':dict(glass=[.72,.73,.75],k=1.45),'material_23':M((.015,.015,.016),.4)},
 engine=dict(model='m5mot',scale=1.0,rot=[0,0,90]),
 prims=[['box',[0,-1.50,.30],[1.20,1.05,.04],[.012,.012,.013],.6],['box',[0,-.98,.62],[1.35,.03,.62],[.014,.014,.015],.6],['box',[.66,-1.50,.56],[.05,.96,.42],[.014,.014,.015],.6],['box',[-.66,-1.50,.56],[.05,.96,.42],[.014,.014,.015],.6],['box',[0,-2.03,.50],[1.0,.04,.36],[.02,.02,.022],.5]]+[['cyl',[q*x,y,z],[d,d,.008],[1,.97,.92],.4,e,[90,0,0]] for q in(-1,1) for x,y,z,d,e in((.565,-2.17,.675,.075,24),(.69,-2.11,.685,.080,24))])
json.dump(c,open(B+'/m5/cfg.json','w'))
