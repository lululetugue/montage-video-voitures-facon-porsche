# bruitages originaux (numpy) : sms, clic, cles, tampon, argent
import numpy as np,wave
SR=48000;rng=np.random.default_rng(3)
def save(n,x):
  x=x/np.abs(x).max()*.9;s=np.stack([x,x],1);w=wave.open(f'/root/le-dossier/sfx/{n}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((s*32767).astype('<i2').tobytes());w.close()
def ton(f,d,k,h=(1,.35,.12)): t=np.arange(int(SR*d))/SR;return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*k)*np.minimum(1,t/.003)
def pose(L,d):
  x=np.zeros(int(SR*d))
  for t,s,g in L: i=int(t*SR);s=s[:len(x)-i];x[i:i+len(s)]+=s*g
  return x
save('sms0',pose([(0,ton(1318,.35,11),1),(.11,ton(1760,.5,8),1)],.65))
b=lambda d,k:rng.standard_normal(int(SR*d))*np.exp(-np.arange(int(SR*d))/SR*k)
save('clic0',pose([(0,b(.03,250),1),(.055,b(.05,160),1.3),(.055,ton(190,.1,45),1.2)],.18))
save('cles0',pose([(rng.uniform(0,.55),ton(rng.uniform(3200,7600),.22,rng.uniform(18,40),(1,.5,.3)),rng.uniform(.3,1)) for _ in range(22)],.8))
save('tampon0',pose([(0,ton(70,.35,13),2.2),(0,b(.12,45),.8),(.004,ton(140,.2,22),1)],.4))
save('argent0',pose([(0,b(.04,120),.5),(.05,ton(2093,.6,7),1),(.13,ton(2637,.7,6),1)],.9))
