# phonèmes réellement prononcés (wav2vec2 espeak). usage : phon.py f1.wav f2.wav …  -> « nom : phonèmes »
import sys,json,torch,subprocess,numpy as np
from transformers import Wav2Vec2ForCTC
D='/tmp/claude-0/s/406947109889/scratchpad/phon/'
torch.set_num_threads(4);m=Wav2Vec2ForCTC.from_pretrained(D).eval();v={i:c for c,i in json.load(open(D+'vocab.json')).items()}
def lit(f,a=None,b=None):
  c=['ffmpeg','-v','error']+(['-ss',str(a),'-to',str(b)] if a is not None else [])+['-i',f,'-ac','1','-ar','16000','-f','f32le','-']
  x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32);x=(x-x.mean())/(x.std()+1e-7)
  with torch.no_grad(): p=m(torch.tensor(x)[None]).logits[0].softmax(-1)
  q=p.argmax(-1).tolist();o=[];l=-1
  for k,i in enumerate(q):
    if i!=l and i>3 and not v[i].startswith('<'): o.append((v[i],round(k*.02,2),round(float(p[k,i]),2)))
    l=i
  return o
if __name__=='__main__':
  for f in sys.argv[1:]: print(f.split('/')[-1],':',' '.join(x[0] for x in lit(f)))
