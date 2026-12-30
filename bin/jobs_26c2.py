exec(open('/root/le-dossier/bin/jobs_26c.py').read())
RV=dict(model='4b848fdaca2d44c29d961428e40d0ca2',len=4.7,yaw=180)
A0=dict(cam=[8.3,-1.5,.85],look=[1.2,1.05,.98],lens=33)
job('D1',[dict(id='d1',n=84,mb=1,car=dict(loc=K(84,lambda u:(-.25*sm(u/.38)+32*max(0,u-.44)**2,0,0)),rot=K(84,lambda u:(0,-1.6*sm((u-.42)/.08)*(1-sm((u-.75)/.2)),0))),
   riv=dict(loc=K(84,lambda u:(13*max(0,u-.50)**2,2.55,0))),props=dict(base=[0,2],r=[0,.40],v=[.40,2]),
   cam=[[0,A0['cam']],[.45,[7.3,-1.5,.65]],[1,[6.4,-3.0,.8]]],look=[[0,A0['look']],[.5,[1.3,1.0,1.0]],[1,[3.2,.6,.85]]],lens=[[0,37],[1,33]]),
  dict(id='d15',n=50,riv=dict(loc=[0,2.55,0]),props=dict(base=[0,2],r=[0,2]),cam=[[0,[9.6,1.3,1.9]],[1,A0['cam']]],look=[[0,[.8,1.2,.9]],[1,A0['look']]],lens=37)],props=feu,rival=RV,**RT)
job('D2',[dict(id='d11',n=50,dl=K(50,lambda u:66*E((u-.06)/.5)),dr=K(50,lambda u:66*E((u-.06)/.5)),el=60,cam=[[0,[5.6,-3.4,1.2]],[1,[4.2,-4.9,2.3]]],look=[[0,[.3,0,.65]],[1,[-.1,0,.6]]],lens=33)],int=14)
