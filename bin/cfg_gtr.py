import json,math
BK=(.012,.012,.013)
c=dict(model='gtr',pre=1,scale=1.03,yaw=90,off=[0,0,0],rm=['body_1'],rm_mat=['floor'],join=[],keep=[],
 pivots=dict(hood=[0,-.76,.985],dl=[.90,-.60,.55],dr=[-.90,-.60,.55]),
 wheels=dict(fl=[.746,-1.353,.366],fr=[-.746,-1.353,.366],rl=[.746,1.356,.362],rr=[-.746,1.356,.362]),wheel_r=.373,zones={},sens=dict(hood=-1,dl=-1,dr=1,wh=1),
 mats={'lambert1':dict(c=[.25,.255,.27],r=.3,m=.9,coat=1),'Glass':dict(glass=[.42,.42,.44],k=1.45),'dark_glassw':dict(glass=[.12,.12,.13],k=1.45),'WhiteLightGlass':dict(glass=[.92,.92,.95],k=1.4),
  'RedightGlass':dict(glass=[.8,.12,.1],k=1.4),'RedLights':dict(c=[.9,.01,.01],r=.2,e=3),'chrome_light':dict(c=[1,.96,.9],r=.3,e=5),'side_light':dict(c=[1,.45,.08],r=.3,e=.8),
  'mirror':dict(c=[.8,.8,.8],r=.03,m=1),'chrome':dict(c=[.7,.7,.72],r=.12,m=1),'stop_red':dict(c=[.62,.012,.01],r=.3,coat=1),'RedMet':dict(c=[.55,.01,.008],r=.28,m=.3,coat=1),
  'tire':dict(c=[.014,.014,.014],r=.7,m=0),'bottomBumpers':dict(c=BK,r=.35,m=0),'wheel':dict(c=[.10,.10,.105],r=.22,m=1)},
 engine=dict(model='gtrmot',scale=1.03,rot=[0,0,90]),prims=[])
json.dump(c,open('/root/le-dossier/jobs/gtr/cfg.json','w'))
