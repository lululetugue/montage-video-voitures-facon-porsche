exec(open('/root/le-dossier/bin/jobs_26c.py').read())
g=lambda n:_g[n]
import copy
_a={s['id']:s for q in range(1,9) for s in json.load(open('/root/le-dossier/jobs/t26/C%d.json'%q))['shots']}
job('C9',[_a['c11']],int=14,vitres_baissees=1)
job('C10',[_a['c8']],red=.2,eng_sol=.33)
