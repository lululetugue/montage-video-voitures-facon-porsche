# Voix de secours Piper (gratuite) : 1 phrase par ligne de script.txt -> voix.wav + phrases.json (t0,t1,texte)
import sys,json,wave,subprocess,numpy as np
from piper_tts import PiperVoice,SynthesisConfig
J=sys.argv[1];M=sys.argv[2];sc=float(sys.argv[3]) if len(sys.argv)>3 else 0.95
v=PiperVoice.load(M);sr=v.config.sample_rate;out=[np.zeros(int(.12*sr),np.int16)];t=.12;ph=[]
for l in open(J+'/script.txt'):
  l=l.strip()
  if not l: continue
  a=np.concatenate([c.audio_int16_array for c in v.synthesize(l,SynthesisConfig(length_scale=sc))])
  nz=np.where(abs(a)>250)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
  g=np.zeros(int((.32 if l[-1] in '…?' else .2)*sr),np.int16);d=len(a)/sr
  ph.append(dict(t0=round(t,2),t1=round(t+d,2),txt=l));out+=[a,g];t+=d+len(g)/sr
x=np.concatenate(out);w=wave.open(J+'/voix_brute.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes(x.tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',J+'/voix_brute.wav','-af','highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=4dB,alimiter=limit=0.8','-ar','48000',J+'/voix.wav'],check=True)
json.dump(ph,open(J+'/phrases.json','w'),ensure_ascii=False,indent=0)
for p in ph: print(p['t0'],p['t1'],p['txt'])
print('TOTAL',round(t,2))
