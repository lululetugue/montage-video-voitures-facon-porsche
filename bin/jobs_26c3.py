exec(open('/root/le-dossier/bin/jobs_26c2.py').read())
X=lambda u:-.25*sm(u/.24)+30*max(0,u-.30)**2
job('F1',[dict(id='f1',n=200,mb=1,rig=K(60,lambda u:(max(0,X(u))*.9,0,0)),car=dict(loc=K(200,lambda u:(X(u),0,0)),rot=K(200,lambda u:(0,-1.6*sm((u-.28)/.08)*(1-sm((u-.6)/.2)),0))),
   riv=dict(loc=K(200,lambda u:(13*max(0,u-.36)**2,2.55,0))),props=dict(base=[0,2],r=[0,.25],v=[.25,2]),
   cam=K(200,lambda u:(8.3-1.0*sm(u/.3)+max(0,X(u))*.9,-1.5-.9*sm((u-.3)/.6),.85-.2*sm(u/.3)+.25*sm((u-.4)/.5))),look=K(200,lambda u:(1.2+max(0,X(u))*.9,1.05-.15*sm((u-.3)/.6),.98-.1*sm((u-.4)/.5))),lens=[[0,37],[.4,34],[1,34]])],props=feu,rival=RV,**RT)
job('F2',[dict(id='f16',n=108,mb=1,road=120,car=dict(loc=[[0,[-5.5,0,0]],[1,[4.2,0,0]]]),riv=dict(loc=[[0,[.6,2.6,0]],[1,[-2.2,2.6,0]]]),cam=[[0,[7.6,-3.4,.75]],[1,[8.6,-2.6,.95]]],look=[[0,[-.5,.9,.75]],[1,[1.6,.8,.7]]],lens=32)],rival=RV,**RT)
_c14={s['id']:s for s in json.load(open('/root/le-dossier/jobs/t26/C8.json'))['shots']}['c14'];_c6={s['id']:s for s in json.load(open('/root/le-dossier/jobs/t26/C4.json'))['shots']}['c6']
_c14.update(id='f14',n=118,eng=dict(loc=K(100,lambda u:(1.27+.75*(1-sm((u-.45)/.25)),0,.50+1.15*(1-sm((u-.45)/.25)))),rot=K(100,lambda u:(0,0,-60*(1-sm((u-.3)/.35))))))
_c6.update(id='f6',n=66,eng=EB(loc=K(66,lambda u:(1.27+.95*sm((u-.25)/.75),0,.50+1.25*sm((u-.02)/.85))),rot=K(66,lambda u:(0,0,-25*sm(u)))))
job('F3',[_c14,_c6])
