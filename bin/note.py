# note chaque prise : distance entre les sons voulus (voix.json) et les sons entendus. usage : note.py <jobdir>
import sys,json,glob,re,os,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from phon import lit
J=sys.argv[1];L=json.load(open(J+'/voix.json'));F=J+'/notes.json';N=json.load(open(F)) if os.path.exists(F) else {}
eq={'ɑ':'a','ə':'ø','œ':'ø','ɔ':'o','ɛ':'e','œ̃':'ɛ̃','ŋ':'n'}
def d(a,b):
  p=list(range(len(b)+1))
  for i,x in enumerate(a):
    c=[i+1]
    for j,y in enumerate(b): c.append(min(p[j+1]+(.3 if x=='ə' else 1),c[j]+(.3 if y=='ə' else 1),p[j]+(0 if x==y else .25 if eq.get(x,x)==eq.get(y,y) else 1)))
    p=c
  return p[-1]
P=[int(x) for x in os.environ.get('PART','0/1').split('/')];F2=F if P[1]==1 else F[:-5]+'_%d.json'%P[0]
for q,f in enumerate(sorted(glob.glob(J+'/prises/*.wav'))):
  if q%P[1]!=P[0]: continue
  k=os.path.basename(f)[:-4]
  if k in N: continue
  w=wave.open(f);T=w.getnframes()/w.getframerate();r=lit(f,0,T);a=L[int(k[:2])]['son'].split();b=[x[0] for x in r];N[k]=[round(d(a,b)/len(a),3),round(T,2),' '.join(b)];json.dump(N,open(F2,'w'),ensure_ascii=False)
for i,l in enumerate(L):
  R=sorted((v[0],k,v[1],v[2]) for k,v in N.items() if int(k[:2])==i)
  if R: print(i,l['txt'],'\n   veut',l['son'])
  for x in R[:3]: print('   ',*x)
