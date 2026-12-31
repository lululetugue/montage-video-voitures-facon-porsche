# voix v3 : prononciation contrôlée son par son. usage : voix3.py <jobdir> <i> <n> <graines> [phrases]
# voix.json : [{txt: sous-titre, dire: [écritures], son: "phonèmes voulus"}]
import sys,os,json,torch,soundfile as sf
J,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);G=[int(x) for x in sys.argv[4].split(',')];O=set(sys.argv[5].split(',')) if len(sys.argv)>5 else None
torch.set_num_threads(max(1,4//n))
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from pathlib import Path
m=C.from_local(Path('/tmp/claude-0/s/406947109889/scratchpad/cbm'),'cpu');R='/root/le-dossier/jobs/2026-12-30-A/essais/ref_long.wav'
REG=[(.6,.45,.65),(.5,.5,.6),(.7,.35,.7)]
T=[(k,s,l['dire'][s%len(l['dire'])]) for s in G for k,l in enumerate(json.load(open(J+'/voix.json'))) if not O or str(k) in O]
for q,(k,s,d) in enumerate(T):
  p=f'{J}/prises/{k:02d}_{s}.wav'
  if q%n!=i or os.path.exists(p): continue
  ex,cf,te=REG[s%3];torch.manual_seed(s*100+k);m.prepare_conditionals(R,exaggeration=ex);w=m.generate(d,language_id='fr',exaggeration=ex,cfg_weight=cf,temperature=te);sf.write(p,w.squeeze(0).numpy(),m.sr);print('PRISE',k,s,round(w.shape[-1]/m.sr,2),flush=True)
print('FINI',i,flush=True)
