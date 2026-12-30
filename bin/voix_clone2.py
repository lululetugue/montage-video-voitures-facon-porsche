# Voix clonée en local (Chatterbox multilingue, MIT, gratuit). usage : voix_clone.py <jobdir> <modele> <i> <n> <graines,>
import sys,os,torch,soundfile as sf,time
J,M,i,n,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),[int(x) for x in sys.argv[5].split(',')]
torch.set_num_threads(max(1,4//n))
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from pathlib import Path
m=C.from_local(Path(M),'cpu');m.prepare_conditionals('/root/le-dossier/jobs/2026-12-30-A/essais/ref_long.wav',exaggeration=.75)
L=[l.strip() for l in open(J+'/script_tts.txt') if l.strip()]
for s in S:
  for k,l in enumerate(L):
    p=f'{J}/prises/{k:02d}_{s}.wav'
    if (len(sys.argv)>6 and str(k) not in sys.argv[6].split(",")) or (s+k)%n!=i or os.path.exists(p): continue
    torch.manual_seed(s*100+k);t=time.time();w=m.generate(l,language_id='fr',exaggeration=.75,cfg_weight=.3,temperature=.8);sf.write(p,w.squeeze(0).numpy(),m.sr);print('PRISE',k,s,round(w.shape[-1]/m.sr,2),'s en',round(time.time()-t),flush=True)
