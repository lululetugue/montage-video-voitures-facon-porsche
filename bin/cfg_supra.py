import json
BK=(.012,.012,.013)
c=dict(model='supraX',scale=1.065,yaw=90,off=[0,0,0],rm=['Object_%d'%i for i in(55,56,58,59,61,179,181,183,185,187,143,195)][:-1],rm_mat=['floor'],join=['Object_87','Object_88'],keep=[],ouvre=dict(objs=['Object_157','Object_161','Object_175','Object_209','Object_31'],box=[.50,-.52,.62,.34,1.0]),
 pivots=dict(hood=[0,-.58,.80],dl=[.80,-.57,.5],dr=[-.80,-.57,.5]),
 wheels=dict(fl=[.74,-1.215,.306],fr=[-.74,-1.215,.306],rl=[.74,1.175,.306],rr=[-.74,1.175,.306]),wheel_r=.315,
 zones=dict(hood=[[-.72,-1.94,.56,.72,-.54,.82]],
  dl=[[.45,-.66,.15,.95,.70,1.12]],dr=[[-.95,-.66,.15,-.45,.70,1.12]],
  fl=[[.45,-1.53,0,.90,-.90,.62]],fr=[[-.90,-1.53,0,-.45,-.90,.62]],rl=[[.45,.86,0,.90,1.49,.62]],rr=[[-.90,.86,0,-.45,1.49,.62]]),
 sens=dict(hood=-1,dl=-1,dr=1,wh=1),
 mats={'car_paint':dict(c=[.80,.062,.001],r=.30,m=.25,coat=1),'windows*':dict(glass=[.42,.42,.44],k=1.45),'HeadLight_Glass*':dict(glass=[.92,.92,.95],k=1.4),'Headlight_inner_Glass':dict(glass=[.9,.9,.95],k=1.4),
  'Black_plastic*':dict(c=BK,r=.38,m=0),'Material.067':dict(c=[.014,.014,.014],r=.72,m=0),'Metal_Rim':dict(c=[.55,.56,.58],r=.2,m=1),'Metal':dict(c=[.7,.7,.72],r=.15,m=1),'Metal.Ring_logo':dict(c=[.7,.7,.72],r=.15,m=1),
  'Material.009':dict(c=[.32,.32,.33],r=.3,m=1),'Material.010':dict(c=[.7,.02,.015],r=.35,m=0),'fabric':dict(c=[.030,.028,.028],r=.5,m=0),'color_plastic':dict(c=[.05,.05,.055],r=.4,m=0),
  'emision_headlight':dict(c=[1,.96,.88],r=.4,e=9),'emision_front':dict(c=[1,.45,.08],r=.4,e=1.2),'Glass_Orange':dict(c=[.9,.25,.02],r=.15),'Mirrors':dict(c=[.8,.8,.8],r=.03,m=1),
  'till_light_glass-red':dict(c=[.8,.01,.01],r=.1,e=1.5),'Till_LIght_Glass':dict(glass=[.8,.5,.5],k=1.4),'Till_Light_Plastic':dict(c=[.03,.03,.03],r=.3)},
 engine=dict(model='jz',scale=.86,rot=[0,0,-90]),prims=[['box',[0,-1.27,.15],[1.36,1.36,.03],[.012,.012,.013],.5],['box',[0,-.60,.42],[1.34,.03,.6],[.012,.012,.013],.5]])
json.dump(c,open('/root/le-dossier/jobs/supra/cfg.json','w'))
sh=lambda i,az,h,d,**k:dict(dict(id=i,n=2,cam=[d*__import__('math').cos(az),d*__import__('math').sin(az),h],look=[0,0,.55],lens=50),**k)
import math
