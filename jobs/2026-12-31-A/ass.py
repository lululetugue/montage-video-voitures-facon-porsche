import sys,json,subprocess;sys.path.insert(0,'/root/le-dossier/bin');from phon import lit
J='/root/le-dossier/jobs/2026-12-31-A';C=[40,27,21,40,2,26,2,14,3,43,53,22,4,2,1];L=json.load(open(J+'/voix.json'))[:15];open(J+'/script.txt','w').write('\n'.join(l['txt'] for l in L)+'\n');open(J+'/script_tts.txt','w').write('\n'.join(l['dire'][s%len(l['dire'])] for l,s in zip(L,C))+'\n')
F=[]
for k,s in enumerate(C): r=lit(f'{J}/prises/{k:02d}_{s}.wav',0,30);F.append(round(r[-1][1]+.12,2))
G=[.12,.10,.16,.14,.16,.12,.12,.34,.12,.18,.3,2.1,.16,.16,.4]
print(F,flush=True);subprocess.run([sys.executable,'/root/le-dossier/bin/voix_monte2.py',J,'1.05',','.join(map(str,C)),','.join(map(str,F)),','.join(map(str,G)),'.2'])
r=lit(J+'/voix.wav',0,60)
for p in json.load(open(J+'/phrases.json')): print(p['txt'],'|',' '.join(f'{a}{t}' for a,t,_ in r if p['t0']-.05<=t<=p['t1']+.05))
