# SFX originaux synthétisés (numpy) : whoosh, pop, boom, riser. 48 kHz stéréo.
import numpy as np,wave,os,sys
SR=48000;out=sys.argv[1];os.makedirs(out,exist_ok=True);rng=np.random.default_rng(7)
def save(n,x):
  x=x/np.max(np.abs(x)+1e-9)*0.9;st=np.stack([x,x],1)
  with wave.open(f'{out}/{n}.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
def lp(x,a):  # filtre passe-bas à coefficient variable
  y=np.zeros_like(x);p=0.
  for i in range(len(x)): p+=a[i]*(x[i]-p);y[i]=p
  return y
for k in range(3):
  d=0.45+0.1*k;n=int(SR*d);t=np.linspace(0,1,n);noise=rng.standard_normal(n)
  a=0.02+0.5*np.sin(np.pi*t)**2*(0.6+0.2*k);x=lp(noise,a)-lp(lp(noise,a),a*0.3)
  save(f'whoosh{k}',x*np.sin(np.pi*t)**1.5)
for k in range(3):
  n=int(SR*0.09);t=np.arange(n)/SR;f=900+400*k
  save(f'pop{k}',np.sin(2*np.pi*f*t*(1-t*3))*np.exp(-t*60))
for k in range(2):
  n=int(SR*1.6);t=np.arange(n)/SR;f=55-15*t-5*k
  sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2);nz=lp(rng.standard_normal(n),np.full(n,0.05))*np.exp(-t*6)
  save(f'boom{k}',sub+0.8*nz)
n=int(SR*3);t=np.linspace(0,1,n);nz=rng.standard_normal(n);x=lp(nz,0.01+0.4*t**2)*t**2
save('riser0',x+0.3*np.sin(2*np.pi*np.cumsum(200+600*t**2)/SR)*t**3)
print('ok')
