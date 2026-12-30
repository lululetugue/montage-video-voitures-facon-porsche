# v2 : pauses vivantes. <tempo> <prises> <fins> <silences après chaque phrase> <pause interne max>
# assemble les prises choisies : voix_monte.py <jobdir> <tempo> <prise0,prise1,...> -> voix.wav + phrases.json (texte = script.txt)
import sys,json,subprocess,numpy as np
J,tp,P=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(',');sr=48000
GAP=[float(x) for x in sys.argv[5].split(',')];PI_=float(sys.argv[6]);FIN=[float(x) for x in sys.argv[4].split(',')];txt=[l.strip() for l in open(J+'/script.txt') if l.strip()];out=[np.zeros(int(.08*sr),np.float32)];t=.08;ph=[]
for k,s in enumerate(P):
  a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{J}/prises/{k:02d}_{s}.wav','-af',f'highpass=f=70,atempo={tp}','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
  e=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'));l0=int((FIN[k]/tp-.02)*sr);l1=min(len(a)-1,l0+int(.32*sr));c=l0+int(e[l0:l1].argmin()) if l1>l0+10 else len(a);a=a[:c];e=e[:c];on=np.where(e>e.max()*.05)[0];a=a[max(0,on[0]-900):on[-1]+2000].copy()
  e=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'));q=e<e.max()*.03  # pauses internes ramenées à .16 s
  keep=np.ones(len(a),bool);i=0
  while i<len(a):
    if q[i]:
      j=i
      while j<len(a) and q[j]: j+=1
      if j-i>PI_*sr and j<len(a): keep[i+int(PI_/2*sr):j-int(PI_/2*sr)]=False
      i=j
    else: i+=480
  a=a[keep];a*=.16/np.sqrt((a[abs(a)>.01]**2).mean());f=240;a[:f]*=np.linspace(0,1,f);a[-f*4:]*=np.linspace(1,0,f*4)
  g=GAP[k];ph.append(dict(t0=round(t,2),t1=round(t+len(a)/sr,2),txt=txt[k]));out+=[a,np.zeros(int(g*sr),np.float32)];t+=len(a)/sr+int(g*sr)/sr
x=np.concatenate(out);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=110:makeup=5dB,alimiter=limit=0.85',J+'/voix.wav'],stdin=subprocess.PIPE);p.communicate(x.tobytes())
json.dump(ph,open(J+'/phrases.json','w'),ensure_ascii=False,indent=0)
for p in ph: print(p['t0'],p['t1'],p['txt'])
print('TOTAL',round(t,2))
