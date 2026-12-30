from PIL import ImageChops
import cv2
# Compositeur LE DOSSIER : plans fixes -> travellings, titres, chiffres, étiquettes, pastilles, carte néon. Sortie vidéo muette.
import json,sys,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=json.load(open(sys.argv[1]));W,H=1080,1920;FPS=T.get('fps',30);A='/root/le-dossier/assets/'
conv=lambda r:max(0,(r-T.get('lead',0))/T.get('tempo',1))
F=lambda n,s:ImageFont.truetype(A+n,s)
RED=(232,28,36);WHITE=(255,255,255)
dur=T['duration'];N=int(dur*FPS)
PI,PN=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1);OUT='/tmp/essai.mp4' if len(sys.argv)>4 else T['out'].replace('.mp4','_%d.mp4'%PI) if PN>1 else T['out']
shots=[(conv(s['t']),s) for s in T['shots']]
ovs=[dict(o,t0=conv(o['t0']),t1=conv(o['t1'])) for o in T['overlays']]
cache={}
yy=np.linspace(0,1,1920)[:,None,None]
VEIL=(1-0.6*np.clip(1-yy/0.42,0,1)**1.3)*(1-0.35*np.clip((yy-0.45)/0.25,0,1)*np.clip((0.85-yy)/0.15,0,1))
def still(p):
  if p not in cache: cache[p]=Image.open(p).convert('RGB')
  return cache[p]
def ease(x): x=min(1,max(0,x));return 1-(1-x)**3
def fit(d,txt,font_name,maxw,size):
  while size>30:
    f=F(font_name,size)
    if d.textlength(txt,font=f)<=maxw: return f
    size-=4
  return F(font_name,size)
def shadow_text(img,xy,txt,f,fill,anchor='mm',blur=10):
  sh=Image.new('L',img.size,0);ImageDraw.Draw(sh).text(xy,txt,font=f,fill=200,anchor=anchor)
  sh=sh.filter(ImageFilter.GaussianBlur(blur));img.paste((0,0,0),(0,0),sh)
  sw=max(2,f.size//22) if f.size>=50 else 0
  ImageDraw.Draw(img).text(xy,txt,font=f,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=(0,0,0))
def pill(img,cx,cy,txt,size=44,a=1):
  d=ImageDraw.Draw(img);f=F('Anton-Regular.ttf',size);w=d.textlength(txt,font=f)
  a=max(0,a);s=0.35+0.65*a;pw,ph=(w+44)*s,(size*1.5)*s
  d.rounded_rectangle([cx-pw/2,cy-ph/2,cx+pw/2,cy+ph/2],radius=ph/2*0.35,fill=RED)
  f2=F('Anton-Regular.ttf',max(10,int(size*s)));d.text((cx,cy),txt,font=f2,fill=WHITE,anchor='mm')
def draw_title(img,o,p):
  d=ImageDraw.Draw(img);y=o.get('y',300)
  fs=[fit(d,txt,'Anton-Regular.ttf',860,o.get('sizes',[110]*9)[i]) for i,(txt,col) in enumerate(o['lines'])]
  for i,(txt,col) in enumerate(o['lines']):
    q=ease((p*o['dt']-i*0.12)/0.25) if o['dt']>0 and not o.get('instant') else 1
    f=fs[i]
    if o.get('instant') and o['t0']>0:
      el=p*o['dt'];x=back((el-i*.09)/.26)
      if el<i*.09: q=0
      else:
        if txt.isdigit() and len(txt)!=4 and not o.get('fixe'): txt=str(int(round(int(txt)*ease(el/.55))))
        if x!=1: f=F('Anton-Regular.ttf',max(20,int(fs[i].size*(.55+.45*x))))
    if q>0: shadow_text(img,(W//2,y+int((1-q)*40)),txt,f,RED if col=='r' else WHITE)
    if i+1<len(fs): y+=int((f.size+fs[i+1].size)/2*1.15)
def draw_number(img,o,p,t):
  d=ImageDraw.Draw(img);cy=o.get('y',1050);el=t-o['t0']
  q=1 if o['t0']<=0 else ease(el/0.35);v=o['value']*(0.5+0.5*q)
  s=f"{int(round(v)):,}".replace(',',' ') if o.get('int',True) else o['text']
  if o.get('text'): s=o['text']
  f=fit(d,s,'Anton-Regular.ttf',820,o.get('size',260))
  shadow_text(img,(W//2,cy),s,f,WHITE,blur=14)
  y2=cy+f.size*0.62
  if o.get('unit'): fu=F('Anton-Regular.ttf',70);shadow_text(img,(W//2,y2),o['unit'],fu,WHITE);y2+=70
  if o.get('caption'): fc=F('BebasNeue-Regular.ttf',58);shadow_text(img,(W//2,y2+10),o['caption'],fc,WHITE)
  if o.get('pill'): pill(img,W//2,cy-f.size*0.62,o['pill'],40,ease(el/0.25))
def draw_label(img,o,p,t):
  d=ImageDraw.Draw(img);el=t-o['t0'];q=ease(el/0.4)
  px,py=o['at'];tx,ty=o['to']
  d.ellipse([px-16,py-16,px+16,py+16],fill=RED,outline=WHITE,width=4)
  ex,ey=px+(tx-px)*q,py+(ty-py)*q;d.line([px,py,ex,ey],fill=WHITE,width=4)
  if q>0.9:
    f1=F('Anton-Regular.ttf',92);f2=F('BebasNeue-Regular.ttf',72);anc='ls' if tx>=px else 'rs'
    shadow_text(img,(tx+(12 if tx>=px else -12),ty-6),o['l1'],f1,WHITE,anchor=anc,blur=6)
    if o.get('l2'): shadow_text(img,(tx+(12 if tx>=px else -12),ty+70),o['l2'],f2,RED,anchor=anc,blur=6)
# carte néon
def load_map(o):
  g=json.load(open(A+'ne_50m_coastline.geojson'));x0,x1,y0,y1=o['bbox'];segs=[]
  for ft in g['features']:
    cs=ft['geometry']['coordinates'];cs=[cs] if ft['geometry']['type']=='LineString' else cs
    for line in cs:
      pts=[(lo,la) for lo,la in line if x0-3<lo<x1+3 and y0-3<la<y1+3]
      if len(pts)>1: segs.append(pts)
  return segs
MAPS={}
def proj(o,lo,la):
  x0,x1,y0,y1=o['bbox'];bx,by,bw,bh=o['box']
  return bx+(lo-x0)/(x1-x0)*bw,by+(y1-la)/(y1-y0)*bh
def draw_map(img,o,p,t):
  if id(o) not in MAPS: MAPS[id(o)]=load_map(o)
  segs=MAPS[id(o)];el=t-o['t0'];q=ease(el/1.6)
  if o.get('zoom'):
    if 'b0' not in o: o['b0'],o['bx']=o['bbox'],o['box']
    m=o['marks'][0];x,y=proj(dict(bbox=o['b0'],box=o['bx']),m['lon'],m['lat']);g=1+(o['zoom']-1)*p;bx,by,bw,bh=o['bx'];k=ease(p*1.4);cx,cy=x+(W/2-x)*k,y+(1080-y)*k
    o['box']=[cx-(x-bx)*g,cy-(y-by)*g,bw*g,bh*g]
  if o.get('land'):
    if 'polys' not in o:
      o['polys']=[]
      for ft in json.load(open(A+'ne_50m_land.geojson'))['features']:
        g=ft['geometry'];mp=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];o['polys']+=[pl for pl in mp if any(o['bbox'][0]-3<a[0]<o['bbox'][1]+3 and o['bbox'][2]-3<a[1]<o['bbox'][3]+3 for a in pl[0])]
    dl=ImageDraw.Draw(img)
    for pl in o['polys']:
      dl.polygon([proj(o,*a[:2]) for a in pl[0]],fill=(96,10,16))
      for h in pl[1:]: dl.polygon([proj(o,*a[:2]) for a in h],fill=(4,4,6))
    q=1
  layer=Image.new('RGB',img.size,(0,0,0));d=ImageDraw.Draw(layer)
  total=sum(len(s) for s in segs);lim=int(total*q);c=0
  for s in segs:
    pts=[proj(o,*a) for a in s[:max(0,min(len(s),lim-c))]];c+=len(s)
    if len(pts)>1: d.line(pts,fill=RED,width=5)
  glow=layer.filter(ImageFilter.GaussianBlur(9))
  arr=np.clip(np.asarray(img,dtype=np.int16)*(1 if o.get('land') else 0.35)+np.asarray(glow,dtype=np.int16)*2.2+np.asarray(layer,dtype=np.int16),0,255).astype(np.uint8)
  img.paste(Image.fromarray(arr))
  d=ImageDraw.Draw(img)
  for m in o.get('marks',[]):
    if el<m.get('dt',1.0): continue
    x,y=proj(o,m['lon'],m['lat']);r=12+6*abs(math.sin(el*5))
    d.ellipse([x-r,y-r,x+r,y+r],outline=WHITE,width=4);d.ellipse([x-7,y-7,x+7,y+7],fill=WHITE)
    shadow_text(img,(x+m.get('dx',24),y+m.get('dy',0)),m['txt'],F('Anton-Regular.ttf',m.get('size',50)),m.get('col') and RED or WHITE,anchor=m.get('anchor','lm'),blur=6)
  for lab in o.get('texts',[]):
    shadow_text(img,tuple(lab['xy']),lab['txt'],F('BebasNeue-Regular.ttf',lab.get('size',52)),RED if lab.get('r') else WHITE,blur=6)
def brand(img):
  d=ImageDraw.Draw(img);f=F('Anton-Regular.ttf',40);tw=d.textlength('LE DOSSIER',font=f)
  x=W-60-tw;d.rectangle([x-44,72,x-16,100],fill=RED);shadow_text(img,(x,86),'LE DOSSIER',f,WHITE,anchor='lm',blur=4)
def credits(img,txt):
  cs=T.get('credit_size',34);f=F('BebasNeue-Regular.ttf',cs);d=ImageDraw.Draw(img);y=56;lines=[]
  for para in txt.split('\n'):
    cur=''
    for w in para.split(' '):
      c=(cur+' '+w).strip()
      if cur and d.textlength(c,font=f)>T.get('credit_w',600): lines.append(cur);cur=w
      else: cur=c
    lines.append(cur)
  for line in lines: d.text((40,y),line,font=f,fill=(215,215,215),stroke_width=2,stroke_fill=(0,0,0));y+=int(cs*1.05)
PL=None
def plume(w,h):
  global PL
  if PL is None or PL[0].shape!=(h,w):
    yy,xx=np.mgrid[0:h,0:w];x=(xx-w/2)/(w/2);y=yy/h
    width=0.45+0.55*y;a=np.clip(1-np.abs(x)/width,0,1)**0.6*np.clip(1-y,0,1)**0.8*np.clip(y*12,0,1)
    PL=(a,y)
  return PL
def flame(img,sx,sy,w,t):
  h=int(w*3.6);a,y=plume(w,h)
  rng=np.random.default_rng(int(t*30));fl=0.85+0.15*rng.random()
  col=np.stack([np.full_like(y,1.0),0.75-0.5*y,0.35-0.33*y],-1)
  add=(a[...,None]*col*255*1.6*fl)
  x0,y0=int(sx-w/2),int(sy);H0=img.size[1];W0=img.size[0]
  xa,ya=max(0,x0),max(0,y0);xb,yb=min(W0,x0+w),min(H0,y0+h)
  if xb<=xa or yb<=ya: return img
  arr=np.asarray(img,dtype=np.float32).copy()
  arr[ya:yb,xa:xb]+=add[ya-y0:yb-y0,xa-x0:xb-x0];g=Image.fromarray(arr.clip(0,255).astype(np.uint8))
  glow=Image.fromarray(np.clip(add[...,:3]*0.6,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))
  big=Image.new('RGB',img.size);big.paste(glow,(x0,y0));return Image.fromarray(np.clip(np.asarray(g,dtype=np.float32)+np.asarray(big,dtype=np.float32),0,255).astype(np.uint8))
def explode(img,cx,cy,dt,seed=3):
  if dt<0 or dt>1.4: return img
  R=900*ease(dt/0.7);rng=np.random.default_rng(seed)
  yy,xx=np.mgrid[0:H:4,0:W:4].astype(np.float32);d=np.hypot(xx-cx,yy-cy)
  ang=np.arctan2(yy-cy,xx-cx);nz=0.75+0.25*np.sin(ang*5+dt*9)*0.5+0.12*np.sin(ang*11-dt*5)
  r=d/(R*nz+1);fade=max(0,1-max(0,dt-0.5)/0.9)
  a=np.clip(1-r,0,1)**0.7*fade
  core=np.clip(1-r*1.8,0,1)
  sm=np.clip(1-d/(R*1.15+1),0,1)**0.5*min(1,max(0,(dt-0.2)/0.5))*0.8
  col=np.stack([a*255*1.2,a*(120+135*core),a*(20+200*core**2)],-1)+(sm*(1-a))[...,None]*np.array([55,50,48])
  big=Image.fromarray(np.clip(col,0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR).filter(ImageFilter.GaussianBlur(6))
  arr=np.asarray(img,dtype=np.float32)*(1-0.3*fade)+np.asarray(big,dtype=np.float32)*1.3
  out=Image.fromarray(arr.clip(0,255).astype(np.uint8));dd=ImageDraw.Draw(out)
  for k in range(60):
    an=rng.uniform(0,6.283);sp=rng.uniform(500,1600);g=dt*sp;x=cx+math.cos(an)*g;y=cy+math.sin(an)*g+400*dt*dt
    rr=rng.uniform(3,9)*fade;c=(255,int(rng.uniform(120,230)),40)
    if rr>0.5: dd.line([x,y,x-math.cos(an)*rr*5,y-math.sin(an)*rr*5],fill=c,width=int(max(2,rr)))
  sh=int(28*fade*math.sin(dt*60));return out.transform(out.size,Image.AFFINE,(1,0,sh,0,1,-sh*0.6))
def streaks(img,t,seed=5,n=110,ang=2.6,col=(235,235,240)):
  # neige / traînées de vitesse
  rng=np.random.default_rng(seed);d=ImageDraw.Draw(img,'RGBA');vx,vy=math.cos(ang),math.sin(ang)
  for k in range(n):
    x0,y0,z=rng.uniform(0,W+400),rng.uniform(0,H+400),rng.uniform(.25,1);v=1500*z
    x=(x0+vx*v*t)%(W+400)-200;y=(y0+vy*v*t)%(H+400)-200;l=46*z
    d.line([x,y,x-vx*l,y-vy*l],fill=col+(int(150*z*z),),width=max(1,int(5*z)))
  return img
XX=np.linspace(0,1,256);PALT=np.stack([np.interp(XX,[0,.15,.4,.65,.85,1],c) for c in ([8,40,150,240,255,255],[4,8,20,90,200,255],[30,95,120,30,40,230])],-1)
def thermal(img,t):
  g=np.asarray(img.convert('L').filter(ImageFilter.GaussianBlur(3)),dtype=np.float32)/255;g=np.clip(g*2.3,0,1)**.7
  g=g*(.93+.07*np.sin(np.arange(H)*.8+t*30))[:,None];out=Image.fromarray(PALT[(g*255).astype(int)].astype(np.uint8));d=ImageDraw.Draw(out)
  return out
def target(img,x,y,t):
  d=ImageDraw.Draw(img);r=130+16*math.sin(t*7);c=WHITE
  for a,b in((-1,-1),(1,-1),(-1,1),(1,1)): d.line([x+a*r,y+b*r,x+a*r*.55,y+b*r],fill=c,width=8);d.line([x+a*r,y+b*r,x+a*r,y+b*r*.55],fill=c,width=8)
  return img
def phone(img,t):
  # aspect vidéo filmée au téléphone : bruit, tremblement, viseur
  rng=np.random.default_rng(int(t*15));dx,dy=14*math.sin(t*9.1)+7*math.sin(t*23),12*math.sin(t*7.7+1)
  img=img.transform(img.size,Image.AFFINE,(.94,0,W*.03+dx,0,.96,H*.02+dy));a=np.asarray(img.resize((W//3,H//3)),dtype=np.float32)
  a=a*1.25+18+rng.normal(0,13,a.shape[:2])[...,None];img=Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)
  d=ImageDraw.Draw(img)
  for x,y,a_,b in((70,240,1,1),(W-70,240,-1,1),(70,1500,1,-1),(W-70,1500,-1,-1)): d.line([x,y,x+90*a_,y],fill=WHITE,width=6);d.line([x,y,x,y+90*b],fill=WHITE,width=6)
  if int(t*2)%2==0: d.ellipse([100,270,130,300],fill=RED)
  return img
def filmed(img,t,pr,o):
  # silhouette lointaine sur ciel gris, façon vidéo amateur ; o=(échelle,x0,y0,x1,y1)
  from scipy import ndimage as nd
  a=np.asarray(img.resize((W//2,H//2)),dtype=np.float32);m=nd.binary_fill_holes(nd.binary_closing(a.max(-1)>3,iterations=4)).astype(np.float32)
  sc,x0,y0,x1,y1=o;w,h=int(W*sc),int(H*sc);g=np.linspace(0,1,H)[:,None];n=nd.zoom(np.random.default_rng(4).normal(0,1,(9,6)),(H/9,W/6),order=1)[:H,:W]
  sky=(np.stack([140+22*g,142+20*g,150+14*g],-1)+n[...,None]*9).clip(0,255).astype(np.uint8);sky=Image.fromarray(np.broadcast_to(sky,(H,W,3)).copy())
  pl=Image.fromarray((38+a.mean(-1)*.35).clip(0,255).astype(np.uint8)).resize((w,h));mk=Image.fromarray((m*235).astype(np.uint8)).resize((w,h)).filter(ImageFilter.GaussianBlur(3))
  sky.paste(Image.merge('RGB',(pl,pl,pl)),(int(x0+(x1-x0)*pr-w/2),int(y0+(y1-y0)*pr-h/2)),mk)
  return sky.filter(ImageFilter.GaussianBlur(2.5+2.5*max(0,math.sin(t*3.1))))
def glitch(img,t):
  rng=np.random.default_rng(int(t*12));a=np.asarray(img).copy()
  for k in range(7):
    y=int(rng.integers(200,1500));h=int(rng.integers(10,40));a[y:y+h]=np.roll(a[y:y+h],int(rng.integers(-120,120)),1)
  a[...,0]=np.roll(a[...,0],10,1);return Image.fromarray(a)
ANC={}
def anchor(s,name,crop,iw,ih):
  k=s['img']
  if k not in ANC: ANC[k]=json.load(open((T['anim_dir'] if s.get('anim') else T['stills'])+k+'.json'))
  ax,ay,_=ANC[k][name];x0,y0,cw,ch=crop
  return (ax*iw-x0)/cw*W,(ay*ih-y0)/ch*H
# décor lumineux qui défile en vraie perspective (caméra du rendu 3D), pour donner la vitesse
def ev(K,u,lin):
  if not (isinstance(K,list) and K and isinstance(K[0],list)): return K
  if u<=K[0][0]: return K[0][1]
  for (a,x),(b,y) in zip(K,K[1:]):
    if u<=b:
      f=(u-a)/(b-a);f=f if lin else f*f*(3-2*f)
      return [p+(q-p)*f for p,q in zip(x,y)] if isinstance(x,list) else x+(y-x)*f
  return K[-1][1]
CAMS={}
for jf in T.get('cam_jobs',[]):
  j=json.load(open(jf))
  for q in j['shots']: CAMS[q['id']]=(q,j.get('lin'))
WH=dict(mu=([(1.443,.351),(-1.275,.36)],.95,.32),f1=([(1.6,.33),(-1.9,.33)],.95,.33),te=([(1.17,.39),(-1.46,.405)],1.0,.305),u9=([(1.35,.37),(-1.57,.39)],1.0,.358),bug=([(1.36,.35),(-1.23,.35)],.95,.32),nev=([(1.24,.36),(-1.505,.36)],1.0,.31),tb=([(1.31,.36),(-1.455,.36)],1.02,.31),tw=([(1.17,.28),(-1.17,.28)],.86,.2))
def cam_of(sid,u,crop,iw,hh):
  sh,lin=CAMS[sid];c=np.array(ev(sh['cam'],u,lin),float);l=np.array(ev(sh['look'],u,lin),float);f=l-c;f/=np.linalg.norm(f)
  r=np.cross(f,[0,0,1]);r/=np.linalg.norm(r);x0,y0,cw,ch=crop;return sh,lin,c,f,r,np.cross(r,f),ev(sh.get('lens',32),u,lin)/36*H*iw/cw,(iw/2-x0)/cw*W,(iw*H/W/2-y0)/ch*H
SPR={}
def objet3d(img,sid,u,t,crop,iw,o):
  # image détourée posée dans la scène 3D : png, t0, pos (pied), h (mètres)
  q=t-conv(o['t0'])
  if q<0: return img
  sh,lin,c,f,r,up,F,X0,Y0=cam_of(sid,u,crop,iw,H);d=np.array(o['pos'],float)-c;z=d@f
  if z<.1: return img
  if o['png'] not in SPR: SPR[o['png']]=Image.open(o['png']).convert('RGBA')
  sp=SPR[o['png']];h=F*o['h']/z*back(q/.32);w=h*sp.width/sp.height
  if h<4: return img
  sp=sp.resize((int(w),int(h)),Image.LANCZOS);x=X0+F*(d@r)/z;y=Y0-F*(d@up)/z-F*.5*max(0,1-q/.2)**2
  om=Image.new('L',(W,H),0);ImageDraw.Draw(om).ellipse([x-w*.42,y-h*.05,x+w*.42,y+h*.05],fill=190);om=om.filter(ImageFilter.GaussianBlur(14));img=Image.composite(Image.new('RGB',(W,H),(4,4,5)),img,om)
  img.paste(sp,(int(x-w/2),int(y-h)),sp);return img
def fumee(img,sid,u,t,crop,iw,o):
  # panache gris qui sort de sous la voiture ; o = dict(t0,pos,n,amp)
  q=t-conv(o['t0'])
  if q<0: return img
  sh,lin,c,f,r,up,F,X0,Y0=cam_of(sid,u,crop,iw,H);a=np.zeros((H//4,W//4),np.float32);rg=np.random.default_rng(5);yy,xx=np.mgrid[0:H//4,0:W//4]
  for k in range(o.get('n',46)):
    b,vx,vy,vz,ph,sz=rg.random()*1.7,rg.normal()*.32,rg.normal()*.2-.12,.35+rg.random()*.5,rg.random()*6,.13+.13*rg.random();e=q-b
    if e<=0 or e>2.6: continue
    P=np.array(o['pos'][k%len(o['pos'])],float)+np.array([vx*e+.05*math.sin(e*3+ph),vy*e+.05*math.cos(e*2.4+ph),vz*e**.8]);d=P-c;z=d@f
    if z<.3: continue
    x=(X0+F*(d@r)/z)/4;y=(Y0-F*(d@up)/z)/4;R_=F*sz*(.45+e**.7)/z/4;g=np.exp(-((xx-x)**2+(yy-y)**2)/(2*(R_*.5)**2));a+=g*.30*min(1,e*5)*(1-e/2.6)
  ny=cv2.resize(np.random.default_rng(9).random((40,22)).astype(np.float32),(W//4*2,H//4*2),interpolation=cv2.INTER_CUBIC);sx,sy=int(q*20)%(W//4),int(q*55)%(H//4);nn=.45+1.1*cv2.GaussianBlur(ny[sy:sy+H//4,sx:sx+W//4],(0,0),2)
  a=cv2.resize(1-np.exp(-a*nn*o.get('amp',1)),(W,H),interpolation=cv2.INTER_CUBIC)[...,None].clip(0,1)*.88
  im=np.asarray(img).astype(np.float32);return Image.fromarray((im*(1-a)+np.array([150,143,142],np.float32)*a).clip(0,255).astype(np.uint8))
def wheels(img,sid,u,t,crop,iw,cars,debug=0):
  # roues qui tournent : flou de rotation dans le plan 3D de chaque roue
  from scipy.ndimage import map_coordinates as mc
  sh,lin,c,f,r,up,fp,ox,oy=cam_of(sid,u,crop,iw,H);A0=np.asarray(img,dtype=np.float32);R=A0.copy()
  for q in cars:
    ws,yo,rad=WH[q];loc=ev(sh['o'][q].get('loc',[0,0,0]),u,lin);sd=-1 if c[1]<loc[1] else 1;mi=-1 if sh['o'][q].get('rot')==[0,0,180] else 1;Y=loc[1]+sd*yo
    for wx,wz in ws:
      C=np.array([loc[0]+mi*wx,Y,wz]);d=C-c
      if d@f<.3 or (c[1]-Y)*sd/np.linalg.norm(d)<.16: continue
      px,py=ox+d@r/(d@f)*fp,oy-d@up/(d@f)*fp;b=rad*fp/(d@f)*1.35
      xa,xb,ya,yb=int(max(0,px-b)),int(min(W,px+b)),int(max(0,py-b)),int(min(H,py+b))
      if xb-xa<8 or yb-ya<8: continue
      gy,gx=np.mgrid[ya:yb,xa:xb].astype(np.float64);D=f*fp+(gx-ox)[...,None]*r-(gy-oy)[...,None]*up
      k=(Y-c[1])/D[...,1];a=c[0]+k*D[...,0]-C[0];z=c[2]+k*D[...,2]-C[2];ro=np.hypot(a,z);th=np.arctan2(z,a)
      if debug: R[ya:yb,xa:xb][abs(ro-rad)<.012]=(0,255,0);continue
      m=np.clip((rad-ro)/.02,0,1)[...,None]
      acc=0;n=14;spin=-31*t
      for i in range(n):
        an=th+spin+(i/n-.5)*1.5;P=np.stack([C[0]+ro*np.cos(an),np.full_like(ro,Y),C[2]+ro*np.sin(an)],-1)-c;dd=P@f
        X=np.clip(ox+P@r/dd*fp,0,W-1);Z=np.clip(oy-P@up/dd*fp,0,H-1);acc=acc+np.stack([mc(A0[...,e],[Z,X],order=1) for e in range(3)],-1)
      R[ya:yb,xa:xb]=R[ya:yb,xa:xb]*(1-m)+acc/n*m
  return Image.fromarray(R.clip(0,255).astype(np.uint8))
def sea(img,sid,u,t,crop,iw,v=2.2):
  # reflets de vagues sur l'eau, côté caméra seulement (jamais sur les bateaux)
  sh,lin,c,f,r,up,fp,ox,oy=cam_of(sid,u,crop,iw,H);rng=np.random.default_rng(3);lay=Image.new('RGB',(W,H));d=ImageDraw.Draw(lay)
  ys=[ev(o.get('loc',[0,0,0]),u,lin)[1]-(4.6 if q=='fl' else 3.6) for q,o in sh['o'].items() if q in('fl','cdg')];lim=min(ys)
  for q in range(2600):
    L=90;x=(rng.uniform(0,L)-v*t)%L-40;y=lim-rng.uniform(.02,1)*24+.25*math.sin(t*1.3+q);ln=rng.uniform(.3,1.6);am=rng.uniform(.25,1)*(.55+.45*math.sin(t*rng.uniform(1.5,4)+q))
    a,b=np.array([x,y,0])-c,np.array([x+ln*r[0],y+ln*r[1],0])-c;da,db=a@f,b@f
    if da<2 or db<2: continue
    m=am*min(1,30/da)*.5;d.line([(ox+a@r/da*fp,oy-a@up/da*fp),(ox+b@r/db*fp,oy-b@up/db*fp)],fill=(int(175*m),int(200*m),int(235*m)),width=max(1,int(.03*fp/da)))
  return Image.fromarray(np.clip(np.asarray(img,dtype=np.float32)+np.asarray(lay.filter(ImageFilter.GaussianBlur(1.2)),dtype=np.float32),0,255).astype(np.uint8))
def trails(img,sid,u,t,crop,iw,v=75,seed=7):
  sh,lin=CAMS[sid];c=np.array(ev(sh['cam'],u,lin),float);l=np.array(ev(sh['look'],u,lin),float);f=l-c;f/=np.linalg.norm(f)
  r=np.cross(f,[0,0,1]);r/=np.linalg.norm(r);up=np.cross(r,f);fp=ev(sh.get('lens',32),u,lin)/36*H;x0,y0,cw,ch=crop;k=iw/cw
  ox,oy=(iw/2-x0)/cw*W,(img.size[1]/2*0+ (iw*H/W)/2-y0)/ch*H
  rng=np.random.default_rng(seed);side=-1 if c[1]<=0 else 1;far=Image.new('RGB',(W,H));near=Image.new('RGB',(W,H));df,dn=ImageDraw.Draw(far),ImageDraw.Draw(near)
  top=abs(f[2])>.9
  for q in range(150):
    g=q%2;L=70;x=(rng.uniform(0,L)-v*t)%L-L/2
    if g: y=side*rng.uniform(2.9,8);z=.01;ln=rng.uniform(1.5,4)
    else: y=-side*rng.uniform(9,22);z=rng.uniform(.3,7);ln=rng.uniform(3,8)
    if top: y=rng.choice([-1,1])*rng.uniform(2.6,6);z=.01
    a,b=np.array([x,y,z])-c,np.array([x+ln,y,z])-c;da,db=a@f,b@f
    if da<1 or db<1: continue
    P=[(ox+(w@r)/d*fp*k,oy-(w@up)/d*fp*k) for w,d in((a,da),(b,db))];w=max(1,int((.035 if g else .05)*fp*k/((da+db)/2)))
    red=q%3!=0;m=rng.uniform(.35,.9)*(.55 if g else 1);col=tuple(int(m*e) for e in((255,30,30) if red else (255,235,225)))
    (dn if g or top else df).line(P,fill=col,width=w)
  a=np.asarray(img,dtype=np.float32);lum=np.asarray(img.convert('L').filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3)),dtype=np.float32)
  fa=np.asarray(far.filter(ImageFilter.GaussianBlur(2)),dtype=np.float32)*np.clip((14-lum)/8,0,1)[...,None]
  return Image.fromarray(np.clip(a+fa+np.asarray(near.filter(ImageFilter.GaussianBlur(2)),dtype=np.float32)*.8,0,255).astype(np.uint8))
def steam(img,sid,u,t,crop,iw,q='raf'):
  # vapeur de catapulte : fines bouffées au ras du pont derrière l'avion + flamme du réacteur
  sh,lin,c,f,r,up,fp,ox,oy=cam_of(sid,u,crop,iw,H);rng=np.random.default_rng(5);L=sh['o'][q]['loc'];K=4;lay=np.zeros((H//K,W//K),np.float32);gy,gx=np.mgrid[0:H//K,0:W//K].astype(np.float32)
  P=lambda v:(ox+v@r/(v@f)*fp,oy-v@up/(v@f)*fp,v@f)
  for e in range(260):
    bu=rng.uniform(.27,.66);rx,ry,rz,rs,ra=rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(0,1),rng.uniform(.5,1.4),rng.uniform(.3,1);age=(u-bu)*4
    if age<0 or age>1.1: continue
    b=ev(L,bu,lin);v=np.array([b[0]-.75+rx*.3-age*.3,b[1]+ry*(.06+age*.22),2.36+age*(.05+.26*rz)])-c
    if v@f<1: continue
    x,y,d=P(v);w=(.035+.13*age)*rs*fp/d/K;x/=K;y/=K
    if x<-w*2 or x>W/K+w*2: continue
    x0,x1,y0,y1=int(max(0,x-2.2*w)),int(min(W//K,x+2.2*w+1)),int(max(0,y-2.2*w)),int(min(H//K,y+2.2*w+1))
    if x1<=x0 or y1<=y0: continue
    lay[y0:y1,x0:x1]+=.34*ra*(1-age/1.1)*np.exp(-(((gx[y0:y1,x0:x1]-x)/w)**2+((gy[y0:y1,x0:x1]-y)/w)**2)*1.3)
  k=np.asarray(Image.fromarray(np.clip(1-np.exp(-lay),0,.62)).resize((W,H),Image.BICUBIC))[...,None];a=np.asarray(img,dtype=np.float32);a=a*(1-k)+np.array([232,222,222])*k
  if u>.24:
    b=ev(L,u,lin);o=sh['o'][q].get('rot',[0,0,0]);pt=-math.radians(ev(o,u,lin)[1]);pw=min(1,(u-.24)/.06);ln=(.55+.12*math.sin(t*71))*pw;ff=Image.new('RGB',(W,H));d=ImageDraw.Draw(ff)
    for m,col in((1,(150,45,8)),(.7,(255,120,30)),(.4,(255,225,170))):
      Q=[];
      for g,wd in((0,.075),(.35,.06),(1,.005)):
        dx=-.72-g*ln*m;C=np.array([b[0]+dx*math.cos(pt),b[1],b[2]+.27+dx*math.sin(pt)])-c
        if C@f<1: break
        x,y,dd=P(C);Q.append((x,y,wd*(.6+.4*m)*fp/dd))
      if len(Q)==3: d.polygon([(x,y-w) for x,y,w in Q]+[(x,y+w) for x,y,w in Q[::-1]],fill=col)
    a=a+np.asarray(ff.filter(ImageFilter.GaussianBlur(5)),dtype=np.float32)+.5*np.asarray(ff.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(9)).resize((W,H)),dtype=np.float32)
  return Image.fromarray(a.clip(0,255).astype(np.uint8))
_FL={}
def jets(img,sid,u,t,crop,iw,du,o):
  # gaz froid : bouffées éjectées sous l'engin (repère engin), étalées au sol ; o=dict(q,noz=[[x,y,z]],v,on=[u0,u1])
  sh,lin,c,f,r,up,fp,ox,oy=cam_of(sid,u,crop,iw,H);q=sh['o'][o.get('q','ro')];K=4;lay=np.zeros((H//K,W//K),np.float32);gy,gx=np.mgrid[0:H//K,0:W//K].astype(np.float32);on=o.get('on',[-9,9]);rate=o.get('rate',30);LIFE=o.get('life',.75);v0=o.get('v',6.0)
  def pose_(uu):
    uu=min(1,max(0,uu));A,B,C=[math.radians(a) for a in ev(q.get('rot',[0,0,0]),uu,lin)];ca,sa,cb,sb,cc,sc_=math.cos(A),math.sin(A),math.cos(B),math.sin(B),math.cos(C),math.sin(C)
    return np.array(ev(q.get('loc',[0,0,0]),uu,lin),float),np.array([[cc*cb,cc*sb*sa-sc_*ca,cc*sb*ca+sc_*sa],[sc_*cb,sc_*sb*sa+cc*ca,sc_*sb*ca-cc*sa],[-sb,cb*sa,cb*ca]])
  k1=int(math.floor(t*rate))
  for m in range(k1-int(LIFE*rate),k1+1):
    age=t-m/rate;ub=u-age*du
    if age<0 or not on[0]<=ub<=on[1]: continue
    L,R=pose_(ub);d0=R@np.array([0,0,-1.])
    for j,nz in enumerate(o['noz']):
      g=np.random.default_rng(abs(m)*97+j);e=g.normal(0,1,3);sp=.03+.15*age
      v=L+R@np.array(nz,float)+d0*(v0*(1-math.exp(-3.4*age))/1.6)+e*sp*.7
      if v[2]<.08:  # touche le sol : s'étale en couronne
        h=.08-v[2];an=g.uniform(0,6.283);v[0]+=math.cos(an)*h*1.1;v[1]+=math.sin(an)*h*1.1;v[2]=.08+.22*g.uniform(0,1)*min(2,h)
      w_=v-c;d=w_@f
      if d<.6: continue
      x,y=(ox+w_@r/d*fp)/K,(oy-w_@up/d*fp)/K;w=(.055+.26*age+(.16*g.uniform(.4,1.6) if v[2]<=.3 and age>.12 else 0))*fp/d/K*g.uniform(.7,1.3)
      x0,x1,y0,y1=int(max(0,x-2.2*w)),int(min(W//K,x+2.2*w+1)),int(max(0,y-2.2*w)),int(min(H//K,y+2.2*w+1))
      if x1<=x0 or y1<=y0: continue
      lay[y0:y1,x0:x1]+=o.get('a',.5)*max(0,1-age/LIFE)**1.3*g.uniform(.15,1)*(.6 if v[2]<=.3 else 1)*np.exp(-(((gx[y0:y1,x0:x1]-x)/w)**2+((gy[y0:y1,x0:x1]-y)/w)**2)*1.3)
  if on[0]<=u<=on[1]:  # coeur du jet : colonne continue et nette
    for e in range(78):
      age=e*.0032;L,R=pose_(u-age*du);d0=R@np.array([0,0,-1.])
      for j,nz in enumerate(o['noz']):
        v=L+R@np.array(nz,float)+d0*(v0*(1-math.exp(-3.4*age))/1.6)
        if v[2]<.05: continue
        w_=v-c;d=w_@f
        if d<.6: continue
        x,y=(ox+w_@r/d*fp)/K,(oy-w_@up/d*fp)/K;w=(.035+.34*age)*fp/d/K*(1+.18*math.sin(t*83+j*2+e*.3));x0,x1,y0,y1=int(max(0,x-2.4*w)),int(min(W//K,x+2.4*w+2)),int(max(0,y-2.4*w)),int(min(H//K,y+2.4*w+2))
        if x1<=x0 or y1<=y0: continue
        lay[y0:y1,x0:x1]+=.26*(1-e/78)**.7*np.exp(-(((gx[y0:y1,x0:x1]-x)/w)**2+((gy[y0:y1,x0:x1]-y)/w)**2)*1.3)
  k=np.asarray(Image.fromarray(np.clip(1-np.exp(-lay),0,o.get('max',.85))).resize((W,H),Image.BICUBIC))[...,None];a=np.asarray(img,dtype=np.float32)
  return Image.fromarray((a*(1-k)+np.array([238,236,240])*k).clip(0,255).astype(np.uint8))
def feu(img,sid,u,t,crop,iw,du,o):
  # vraies flammes (lumière additive) + fumée : foyers en repère engin ; o=dict(q,src=[[x,y,z]],w,h,vx,g)
  sh,lin,c,f,r,up,fp,ox,oy=cam_of(sid,u,crop,iw,H);q=sh['o'][o['q']];K=4;gy,gx=np.mgrid[0:H//K,0:W//K].astype(np.float32);heat=np.zeros((H//K,W//K),np.float32);smo=np.zeros_like(heat);rate=o.get('rate',40)*3.5;LIFE=.62;on=o.get('on',[-9,9]);g_=o.get('g',1)
  k1=int(math.floor(t*rate))
  for m in range(k1-int(1.3*rate),k1+1):
    age=t-m/rate;ub=u-age*du
    if age<0 or not on[0]<=ub<=on[1]: continue
    L=np.array(ev(q.get('loc',[0,0,0]),min(1,max(0,ub)),lin),float);mi=-1 if q.get('rot')==[0,0,180] else 1
    for j,nz in enumerate(o['src']):
      g=np.random.default_rng(abs(m)*131+j*7);e=g.normal(0,1,3);sm_=g.uniform()<.35
      if not sm_ and age>LIFE: continue
      gz=g_*min(1,(ub-on[0])*4+.25) if on[0]>0 else g_
      v=L+np.array(nz,float)*[mi,1,1]+np.array([e[0]*o.get('w',.22)-o.get('vx',0)*age*(1+.3*e[2]),e[1]*o.get('w',.22)*.8,age*(2.1+.5*e[2])*gz+.12*math.sin(m*.7+age*9)])
      w_=v-c;d=w_@f
      if d<.6: continue
      x,y=(ox+w_@r/d*fp)/K,(oy-w_@up/d*fp)/K;w=((.10+.38*age) if sm_ else (.15*(1-age/LIFE)**.8+.03))*gz*fp/d/K*g.uniform(.8,1.3)
      x0,x1,y0,y1=int(max(0,x-2.2*w)),int(min(W//K,x+2.2*w+1)),int(max(0,y-2.8*w)),int(min(H//K,y+2.8*w+1))
      if x1<=x0 or y1<=y0: continue
      s_=np.exp(-(((gx[y0:y1,x0:x1]-x)/w)**2+((gy[y0:y1,x0:x1]-y)/(w*(1.25 if not sm_ else 1)))**2)*1.3)
      if sm_: smo[y0:y1,x0:x1]+=.16*(40/rate)**.8*(1-age/1.3)*min(1,age*4)*s_
      else: heat[y0:y1,x0:x1]+=.42*(40/rate)**.75*(1-age/LIFE)*s_*g.uniform(.4,1.6)
  up_=lambda z:np.asarray(Image.fromarray(z).resize((W,H),Image.BICUBIC))[...,None];h=np.clip(up_(np.clip(heat,0,2.2)),0,2.2);k=np.clip(up_(1-np.exp(-smo)),0,.6);a=np.asarray(img,dtype=np.float32)
  a=a*(1-k)+np.array([52,44,44])*k;fl_=np.concatenate([np.clip(h*2.3,0,1)*255,np.clip(h*1.25-.12,0,1)**1.25*225,np.clip(h*.75-.55,0,1)*190],-1)*(.92+.08*math.sin(t*61))
  halo=np.asarray(Image.fromarray(cv2.GaussianBlur(np.clip(heat,0,1.2),(0,0),14)).resize((W,H),Image.BICUBIC))[...,None];a=a+halo*np.array([150,48,8])
  al=np.clip(h*1.7,0,1);return Image.fromarray((a*(1-al)+np.maximum(fl_,a*.35)*al+fl_*.12).clip(0,255).astype(np.uint8))
def flag(img,o,t):
  # drapeau qui flotte (dessiné), o['nat'] = fr | us
  if o['nat'] not in _FL:
    w,h=720,440;g=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(g)
    if o['nat']=='fr': d.rectangle([0,0,w//3,h],fill=(0,38,145));d.rectangle([2*w//3,0,w,h],fill=(225,0,15))
    else:
      for q in range(0,13,2): d.rectangle([0,q*h/13,w,(q+1)*h/13],fill=(178,34,52))
      d.rectangle([0,0,w*.4,7*h/13],fill=(40,45,110))
      for a in range(9):
        for b in range(6 if a%2==0 else 5):
          X=w*.4*((2*b+1+(a%2))/12);Y=7*h/13*((a+1)/10);d.polygon([(X+(9 if e%2==0 else 3.6)*math.sin(e*math.pi/5),Y-(9 if e%2==0 else 3.6)*math.cos(e*math.pi/5)) for e in range(10)],fill='white')
    _FL[o['nat']]=np.asarray(g,dtype=np.float32)
  A=_FL[o['nat']];h,w,_=A.shape;import cv2
  gy,gx=np.mgrid[0:h+90,0:w].astype(np.float32);am=6+22*gx/w;ph=gx/88-t*7;yy=gy-45-am*np.sin(ph);q=min(1,(t-o['t0'])/.22)
  P=cv2.remap(A,gx,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)*(.86+.2*np.cos(ph))[...,None];m=((yy>=0)&(yy<h-1)).astype(np.float32)*q
  x0,y0=(W-w)//2,int(o.get('y',1330)+(1-q)*60);R=np.asarray(img,dtype=np.float32).copy();z=R[y0:y0+h+90,x0:x0+w];m=cv2.GaussianBlur(m,(3,3),0)[...,None];R[y0:y0+h+90,x0:x0+w]=z*(1-m)+P*m
  return Image.fromarray(R.clip(0,255).astype(np.uint8))
def tween(A_,B_,f):
  # image intermédiaire nette : on suit le mouvement (flux optique) au lieu de superposer deux positions
  import cv2
  cv2.setNumThreads(1);a,b=np.asarray(A_),np.asarray(B_);ga,gb=[np.clip(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY).astype(np.float32)*1.6,0,255).astype(np.uint8) for x in(a,b)]
  D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST);u=D.calc(ga,gb,None);w=D.calc(gb,ga,None);h,l=ga.shape;gy,gx=np.mgrid[0:h,0:l].astype(np.float32)
  wa=cv2.remap(a,gx-f*u[...,0],gy-f*u[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);wb=cv2.remap(b,gx-(1-f)*w[...,0],gy-(1-f)*w[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  # là où les deux avis divergent, on garde l'image la plus proche dans le temps (pas de contour double)
  near,oth=(wa,wb) if f<.5 else (wb,wa);dv=cv2.GaussianBlur(np.abs(wa.astype(np.float32)-wb).max(-1),(5,5),0);m=(np.clip(1-dv/14,0,1)*min(f,1-f))[...,None]
  return Image.fromarray((near*(1-m)+oth*m).clip(0,255).astype(np.uint8))
# transitions continues : le plan sortant accélère dans un sens, l'entrant finit le même geste (s['tr'] du plan entrant)
TRD=T.get('tr_d',.22);TK={'droite':(-1,0,0,0),'gauche':(1,0,0,0),'haut':(0,1,0,0),'bas':(0,-1,0,0),'avant':(0,0,1,0),'arriere':(0,0,-1,0),'tourne':(0,0,.25,1),'tourne-':(0,0,.25,-1)}
def tr_q(t,i):
  # (genre, q) ; q>0 : sortie, q<0 : entrée
  if i+1<len(shots) and shots[i+1][1].get('tr') and shots[i+1][0]-t<TRD: return shots[i+1][1]['tr'],lambda x:max(0,1-(shots[i+1][0]-x)/TRD)**3
  if shots[i][1].get('tr') and t-shots[i][0]<TRD: return shots[i][1]['tr'],lambda x:-max(0,1-max(0,x-shots[i][0])/TRD)**3
  return None
def tr_warp(a,k,qf,t,border):
  cv2.setNumThreads(1);dx,dy,z,r=TK[k];q0,q1=qf(t-.5/FPS),qf(t+.5/FPS);v=abs(q1-q0);K=int(min(18,max(3,v*90)));out=np.zeros(a.shape,np.float32)
  for e in range(K):
    q=q0+(q1-q0)*(e+.5)/K;m=cv2.getRotationMatrix2D((W/2,H*.52),-55*r*q,math.exp(.75*z*q)*(1+.35*abs(q)*abs(r)));m[0,2]+=dx*430*q;m[1,2]+=dy*520*q
    out+=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=border,borderValue=0).reshape(a.shape)
  out/=K;vx=int(abs(dx)*430*v/K)|1;vy=int(abs(dy)*520*v/K)|1
  if vx>1 or vy>1: out=cv2.blur(out,(vx,vy)).reshape(a.shape)
  return out
def fil(img,t,k=1):
  # fil rouge : une seule ligne qui passe d'un titre au suivant
  ts=[o for o in ovs if o['type']=='title' and o['t0']<=t]
  if not ts: return
  d=ImageDraw.Draw(img)
  def geo(o):
    y=o.get('y',300);fs=[fit(d,x,'Anton-Regular.ttf',860,o.get('sizes',[110]*9)[i]) for i,(x,c) in enumerate(o['lines'])]
    for i in range(len(fs)-1): y+=int((fs[i].size+fs[i+1].size)/2*1.15)
    return y+fs[-1].size*.66,d.textlength(o['lines'][-1][0],font=fs[-1])
  y1,w1=geo(ts[-1]);y0,w0=geo(ts[-2]) if len(ts)>1 else (y1,0);x=min(1,(t-ts[-1]['t0'])/.42);q=1-(1-x)**3
  y=y0+(y1-y0)*q;w=w0+(w1-w0)*q+160*math.sin(math.pi*q);w*=k
  if w<8: return
  d.rounded_rectangle([W/2-w/2,y-6,W/2+w/2,y+6],radius=6,fill=RED)
def back(x): x=min(1,max(0,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-threads','2',OUT],stdin=subprocess.PIPE)
for n in ([int(float(x)*FPS) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N*PI//PN,N*(PI+1)//PN)):
  t=n/FPS
  i=max(k for k,(ts,_) in enumerate(shots) if ts<=t or k==0);ts,s=shots[i];te=shots[i+1][0] if i+1<len(shots) else dur
  pr=(t-ts)/max(0.01,te-ts)
  if s.get('map'): img=Image.new('RGB',(W,H),(4,4,6))
  else:
    if s.get('anim'):
      k0=s.get('k0',0);kf=min(s['n'],1+k0+pr*(s['n']-1-k0));kf=round(kf) if abs(kf-round(kf))<.06 else kf;k=int(kf);fr=kf-k;s['img']='%s_%04d'%(s['anim'],k);im=Image.open(T['anim_dir']+s['img']+'.png').convert('RGB')
      if fr>.04 and k<s['n']: im=tween(im,Image.open(T['anim_dir']+'%s_%04d.png'%(s['anim'],k+1)).convert('RGB'),fr)
    else: im=still(T['stills']+s['img']+'.png')
    iw,ih=im.size
    z0,z1=s.get('z',(1.0,1.12));z=z0+(z1-z0)*pr;cw,ch=iw/z,ih/z
    px,py=s.get('pan',(0,0));cx=iw/2+px*(iw-cw)/2*(pr*2-1);cy=ih/2+py*(ih-ch)/2*(pr*2-1)
    cy-=s.get('oy',0)*ih/H
    if s.get('choc'):
      q=t-conv(s['choc'][0])
      if 0<=q<1.2: a_=s['choc'][1]*iw/W*math.exp(-3.2*q);cx+=a_*math.sin(q*71);cy+=a_*math.sin(q*59+1);cx=min(max(cx,cw/2),iw-cw/2);cy=min(max(cy,ch/2),ih-ch/2)
    if s.get('shake'):
      q=s['shake']*iw/W;cx+=q*(math.sin(t*41)+.6*math.sin(t*67+1));cy+=q*(math.sin(t*53+2)+.6*math.sin(t*79));cx=min(max(cx,cw/2),iw-cw/2);cy=min(max(cy,ch/2),ih-ch/2)
    cx=min(max(cx,cw/2),iw-cw/2);cy=min(max(cy,ch/2),ih-ch/2)
    img=im.resize((W,H),Image.BICUBIC,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2));crop=(cx-cw/2,cy-ch/2,cw,ch)
    if s.get('vitres'):  # assombrit les reflets rosés brûlés (vitres, capot)
      a=np.asarray(img).astype(np.float32);sm=lambda x,l,h:np.clip((x-l)/(h-l),0,1);r,g=a[...,0],a[...,1];m=sm(r,95,175)*sm(g,55,110)*sm(r-g,6,24)*(1-sm(r-g,85,125))
      m=cv2.GaussianBlur(m,(0,0),1.6);a*=(1-s['vitres']*m)[...,None];img=Image.fromarray(a.clip(0,255).astype(np.uint8))
    if s.get('lum'): g_=float(np.interp(t,[conv(x[0]) for x in s['lum']],[x[1] for x in s['lum']]));img=Image.fromarray((np.asarray(img,dtype=np.float32)*g_).clip(0,255).astype(np.uint8))
    if s.get('gain'): img=img.point(lambda v:min(255,int(v*s['gain'])))
    if s.get('wheels'): img=wheels(img,s.get('anim') or s['img'],(kf-1)/(CAMS[s['anim']][0]['n']-1) if s.get('anim') else 0,t,crop,iw,s['wheels'],T.get('dbg',0))
    if s.get('sea'): img=sea(img,s.get('anim') or s['img'],(kf-1)/(CAMS[s['anim']][0]['n']-1) if s.get('anim') else 0,t,crop,iw)
    if s.get('steam'): img=steam(img,s['anim'],(kf-1)/(CAMS[s['anim']][0]['n']-1),t,crop,iw)
    if s.get('feu'):
      for jj in s['feu']: img=feu(img,s['anim'],(kf-1)/(CAMS[s['anim']][0]['n']-1),t,crop,iw,(s['n']-1-k0)/(CAMS[s['anim']][0]['n']-1)/max(.01,te-ts),jj)
    if s.get('jets'):
      for jj in s['jets']: img=jets(img,s['anim'],(kf-1)/(CAMS[s['anim']][0]['n']-1),t,crop,iw,(s['n']-1-k0)/(CAMS[s['anim']][0]['n']-1)/max(.01,te-ts),jj)
    if s.get('trails'): img=trails(img,s.get('anim') or s['img'],(kf-1)/(CAMS[s['anim']][0]['n']-1) if s.get('anim') else 0,t,crop,iw)
    if s.get('objet3d'): img=objet3d(img,s['anim'],(kf-1)/(s['n']-1),t,crop,iw,s['objet3d'])
    if s.get('fumee'): img=fumee(img,s['anim'],(kf-1)/(s['n']-1),t,crop,iw,s['fumee'])
    if s.get('flame'):
      bx,by=anchor(s,'base',crop,iw,ih);img=flame(img,bx,by,max(8,int(s['flame']*iw/cw*W)),t)
    if s.get('flicker'):
      a=np.asarray(img,dtype=np.float32);k=0.75+0.25*math.sin(t*23)*math.sin(t*7.1);a[...,1:]*=k;img=Image.fromarray(a.clip(0,255).astype(np.uint8))
    if s.get('explode') is not None:
      ex,ey=anchor(s,s.get('ex_anchor','base'),crop,iw,ih);img=explode(img,ex,ey,t-ts-s['explode'])
  if not s.get('map'):
    if s.get('dy'): img=img.transform(img.size,Image.AFFINE,(1,0,0,0,1,-s['dy']))
    if s.get('filmed'): img=filmed(img,t,pr,s['filmed'])
    if s.get('streaks'): img=streaks(img,t,ang=s.get('ang',2.6))
    if s.get('phone'): img=phone(img,t)
    if s.get('glitch'): img=glitch(img,t)
    if s.get('thermal'): img=thermal(img,t)
    if s.get('target'): img=target(img,s['target'][0],s['target'][1],t)
  # flash sur impacts
  for fl in T.get('flash',[]):
    dt=t-conv(fl)
    if 0<=dt<0.1: img=Image.blend(img,Image.new('RGB',(W,H),(255,255,255)),0.5*(1-dt/0.1))
  if not s.get('map'):
    a=np.asarray(img,dtype=np.float32);a=a*(VEIL**1.3 if s.get('filmed') else VEIL);img=Image.fromarray(a.clip(0,255).astype(np.uint8))
  tq=tr_q(t,i);cut=None
  if tq:
    cut=ts if tq[1](t)<0 or (t-ts<TRD and s.get('tr')) else te
    img=Image.fromarray(tr_warp(np.asarray(img),tq[0],tq[1],t,cv2.BORDER_REPLICATE).clip(0,255).astype(np.uint8));base=img.copy();fixe=lambda o:o['t0']<cut-.05 and o['t1']>cut+.05
    order=sorted((o for o in ovs if o['t0']<=t<o['t1']),key=fixe)
  else: order=[o for o in ovs if o['t0']<=t<o['t1']]
  pose=False
  def poser():
    b=np.asarray(base).astype(np.float32);v=np.asarray(img).astype(np.float32);m=cv2.dilate((np.abs(v-b).max(-1)>1).astype(np.float32),np.ones((3,3)))[...,None]
    M=tr_warp(m,tq[0],tq[1],t,cv2.BORDER_CONSTANT);C=tr_warp(v*m,tq[0],tq[1],t,cv2.BORDER_CONSTANT);return Image.fromarray((b*(1-M)+C).clip(0,255).astype(np.uint8))
  for o in order:
    if tq and not pose and fixe(o): img=poser();pose=True
    if 1:
      o['dt']=o['t1']-o['t0'];p=(t-o['t0'])/o['dt']
      k=o['type']
      if k=='title': draw_title(img,o,p)
      elif k=='number': draw_number(img,o,p,t)
      elif k=='label':
        if o.get('anchor') and not s.get('map'):
          ax,ay=anchor(s,o['anchor'],crop,iw,ih);o['at']=(ax+o.get('ox',0),ay+o.get('oy',0));o['to']=(o['at'][0]+o['dx'],o['at'][1]+o['dy'])
        draw_label(img,o,p,t)
      elif k=='pill': pill(img,o.get('x',W//2),o.get('y',560),o['text'],o.get('size',46),back((t-o['t0'])/.3))
      elif k=='cars':
        d=ImageDraw.Draw(img);m=int(min(1,(t-o['t0'])/o.get('fill',1.6))*30)
        for q in range(m):
          x,y=150+(q%6)*156,o.get('y',1130)+(q//6)*96;c=WHITE if q%2 else RED
          d.rounded_rectangle([x-58,y-8,x+58,y+20],radius=10,fill=c,outline=(0,0,0),width=2);d.polygon([(x-36,y-8),(x-22,y-34),(x+20,y-34),(x+38,y-8)],fill=c)
          for e in(-32,32): d.ellipse([x+e-13,y+8,x+e+13,y+34],fill=(15,15,15),outline=WHITE,width=3)
      elif k=='battery':
        d=ImageDraw.Draw(img);q=min(1,(t-o['t0'])/(o['t1']-o['t0'])*1.25);x0,y0=W//2-250,o.get('y',1330);v=int(100*q)
        d.rounded_rectangle([x0,y0,x0+470,y0+170],radius=34,outline=WHITE,width=10,fill=(8,8,10));d.rounded_rectangle([x0+478,y0+55,x0+504,y0+115],radius=10,fill=WHITE)
        if v>4: d.rounded_rectangle([x0+20,y0+20,x0+20+430*q,y0+150],radius=20,fill=RED if v<21 else (60,205,95))
      elif k=='bars':
        d=ImageDraw.Draw(img);q=ease((t-o['t0'])/1.5)
        for e,(nm,v,c) in enumerate(o['rows']):
          y=o.get('y',1290)+e*190;w=int(900*v/o['max']*q);d.rounded_rectangle([90,y,990,y+70],radius=18,fill=(28,28,32));d.rounded_rectangle([90,y,90+max(40,w),y+70],radius=18,fill=RED if c=='r' else (215,215,220))
          shadow_text(img,(90,y-34),nm,F('BebasNeue-Regular.ttf',64),WHITE,anchor='lm',blur=5);shadow_text(img,(990,y-36),'%d KM/H'%round(v*q),F('Anton-Regular.ttf',66),WHITE,anchor='rm',blur=5)
      elif k=='count':
        q=min(1,(t-o['t0'])/o['ramp'] if o.get('ramp') else p/.8);v=int(round(o['a']+(o['b']-o['a'])*(1-(1-q)**2)));shadow_text(img,(W//2,o.get('y',1400)),o.get('fmt','%d KM/H')%v,F('Anton-Regular.ttf',o.get('size',170)),RED if o.get('red') else WHITE)
      elif k=='sens':  # chevrons animés : sens de la marche
        d=ImageDraw.Draw(img);y=o['y'];f=F('Anton-Regular.ttf',58);d.rounded_rectangle([60,y-52,W-60,y+52],radius=20,fill=(8,8,10));d.text((90,y),o['text'],font=f,fill=(255,255,255),anchor='lm',stroke_width=6,stroke_fill=(0,0,0));x0=int(120+f.getlength(o['text']));ph=int(t*5)
        for e in range((W-90-x0)//62):
          c=RED if (e-ph)%4<2 else (90,16,22);x=x0+e*62
          d.polygon([(x,y-34),(x+24,y-34),(x+52,y),(x+24,y+34),(x,y+34),(x+28,y)],fill=c)
      elif k=='gear':  # sélecteur P R N D, R allumé + chevrons vers l'arrière
        d=ImageDraw.Draw(img);f=F('Anton-Regular.ttf',92);y=o.get('y',1590);x=W//2-255
        d.rounded_rectangle([x-75,y-75,x+585,y+75],radius=30,fill=(10,10,12),outline=(90,90,96),width=4)
        on=(t*3)%1<.72
        for e,c in enumerate('PRND'):
          xx=x+e*170
          if c=='R': d.rounded_rectangle([xx-60,y-62,xx+60,y+62],radius=22,fill=RED if on else (110,10,16))
          d.text((xx,y),c,font=f,fill=(255,255,255) if c=='R' else (95,95,100),anchor='mm')
      elif k=='grid':  # n petites voitures, m allumées en rouge à partir de t2
        d=ImageDraw.Draw(img);n,m,col=o['n'],o['m'],o.get('cols',19);dx=52;q=(t-o['t0'])/o.get('fill',.9);z=max(0,(t-o['t2'])/.8);lit=int(m*min(1,z))
        for e in range(min(n,int(n*q)+1)):
          x=W//2+(e%col-(col-1)/2)*dx;y=o.get('y',1290)+e//col*48;c=RED if e<lit else ((70,70,76) if z>0 else (235,235,240))
          d.rounded_rectangle([x-21,y-6,x+21,y+9],radius=5,fill=c);d.polygon([(x-13,y-6),(x-7,y-17),(x+8,y-17),(x+14,y-6)],fill=c)
          for g in(-12,12): d.ellipse([x+g-6,y+3,x+g+6,y+15],fill=(5,5,5),outline=c,width=2)
      elif k=='stamp':  # tampon rouge incliné qui s'écrase
        q=min(1,(t-o['t0'])/.14);f=F('Anton-Regular.ttf',o.get('size',210));tw_=f.getlength(o['text']);L=Image.new('RGBA',(int(tw_)+140,int(o.get('size',210)*1.5)),(0,0,0,0));d=ImageDraw.Draw(L)
        d.rounded_rectangle([12,12,L.width-13,L.height-13],radius=26,fill=(12,0,0,150),outline=RED+(255,) if len(RED)==3 else RED,width=16);d.text((L.width//2,L.height//2),o['text'],font=f,fill=RED,anchor='mm')
        L=L.rotate(o.get('rot',12),expand=True,resample=Image.BICUBIC);g=1+1.6*(1-q)**2;L=L.resize((int(L.width*g),int(L.height*g)));img.paste(L,(W//2-L.width//2,o.get('y',1330)-L.height//2),L)
      elif k=='cercle':  # cercle tracé à la main autour d'un détail : x,y,rx,ry
        q=min(1,(t-o['t0'])/.3);q=1-(1-q)**2;pu_=1+.05*math.sin(max(0,t-o['t0']-.3)*14)
        pts=[(o['x']+o['rx']*pu_*(1+.03*e/60)*math.cos(-2+e/60*6.6),o['y']+o['ry']*pu_*(1+.05*e/60)*math.sin(-2+e/60*6.6)) for e in range(int(60*q)+2)]
        d_=ImageDraw.Draw(img);d_.line(pts,fill=(0,0,0),width=22,joint='curve');d_.line(pts,fill=(255,255,255),width=13,joint='curve')
      elif k=='arrows':  # flèches animées : dir=1 vers le haut, -1 vers le bas
        d=ImageDraw.Draw(img,'RGBA')
        for x in o['x']:
          for e in range(3):
            ph=(t*1.8+e/3)%1;y=o['y']-o['dir']*(ph-.5)*o.get('h',260);al=int(255*math.sin(math.pi*ph)*back(min(1,(t-o['t0'])/.3)) if t-o['t0']<.3 else 255*math.sin(math.pi*ph));w=o.get('w',62);h=o['dir']*w*.7;c=(RED if o.get('red') else WHITE)[:3]
            d.polygon([(x-w,y+h),(x,y),(x+w,y+h),(x+w,y+h*1.75),(x,y+h*.75),(x-w,y+h*1.75)],fill=c+(max(0,al),))
      elif k=='check':  # check-liste qui se coche
        d=ImageDraw.Draw(img);x0,y0=190,o.get('y',1180);q=ease((t-o['t0'])/.25);y0=int(y0+(1-q)*500);n_=len(o['rows']);d.rounded_rectangle([x0,y0,W-x0,y0+110+n_*120],radius=26,fill=(238,234,226));d.rounded_rectangle([W//2-110,y0-26,W//2+110,y0+34],radius=16,fill=(120,120,126))
        for e,tx in enumerate(o['rows']):
          yy=y0+110+e*120;d.rounded_rectangle([x0+50,yy-38,x0+126,yy+38],radius=12,outline=(20,20,22),width=7);d.text((x0+160,yy),tx,font=F('Anton-Regular.ttf',62),fill=(18,18,20),anchor='lm')
          z=min(1,max(0,(t-o['t0']-.45-e*.42)/.16))
          if z>0: P_=[(x0+58,yy-2),(x0+84,yy+28),(x0+140,yy-52)];d.line([P_[0],(P_[0][0]+(P_[1][0]-P_[0][0])*min(1,z*2),P_[0][1]+(P_[1][1]-P_[0][1])*min(1,z*2))]+([(P_[1][0]+(P_[2][0]-P_[1][0])*(z*2-1),P_[1][1]+(P_[2][1]-P_[1][1])*(z*2-1))] if z>.5 else []),fill=(215,12,24),width=17,joint='curve')
      elif k=='carte':  # carte VIP qui claque
        el=t-o['t0'];x=back(el/.28);sc=1+1.6*(1-min(1,el/.16))**2;cw_,ch_=640,380;g=Image.new('RGBA',(cw_+60,ch_+60),(0,0,0,0));dd=ImageDraw.Draw(g);dd.rounded_rectangle([30,30,30+cw_,30+ch_],radius=34,fill=(14,14,16,255),outline=(225,30,38,255),width=8)
        sx=int((el*620)%1500)-300;hl=Image.new('L',g.size,0);ImageDraw.Draw(hl).polygon([(sx,30),(sx+90,30),(sx-60,30+ch_),(sx-150,30+ch_)],fill=60);mk=Image.new('L',g.size,0);ImageDraw.Draw(mk).rounded_rectangle([38,38,22+cw_,22+ch_],radius=28,fill=255);g.paste(Image.new('RGBA',g.size,(255,255,255,255)),(0,0),ImageChops.multiply(hl,mk));dd=ImageDraw.Draw(g)
        for q_,(tx,sz,cl) in enumerate(o['lignes']): dd.text((30+cw_//2,30+ch_*(.25+.28*q_)),tx,font=F('Anton-Regular.ttf',sz),fill=tuple(cl) if isinstance(cl,list) else cl,anchor='mm')
        g=g.resize((int(g.width*sc),int(g.height*sc))).rotate(-7+3*math.sin(t*2.2)+18*(1-min(1,el/.2)),expand=True,resample=Image.BICUBIC);al=min(1,el/.08);g.putalpha(g.getchannel('A').point(lambda v:int(v*al)));img.paste(g,(int(W/2-g.width/2),int(o['y']-g.height/2)),g)
      elif k=='etoiles':  # 5 étoiles qui s'allument une à une
        d=ImageDraw.Draw(img)
        for e in range(5):
          cx=W/2+(e-2)*150;el=t-o['t0']-.12*e;on_=el>0 and not(el>.9 and int(t*5)%2);r_=58*(.6+.4*back(el/.25)) if el>0 else 48
          d.polygon([(cx+(r_ if a%2==0 else r_*.42)*math.sin(a*math.pi/5),o['y']-(r_ if a%2==0 else r_*.42)*math.cos(a*math.pi/5)) for a in range(10)],fill=WHITE if on_ else (60,60,66),outline=(0,0,0))
      elif k=='frise':  # frise d'années : la voiture avance de a à b
        d=ImageDraw.Draw(img);y=o['y'];x0,x1=110,W-110;n_=o['b']-o['a'];q=ease((t-o['ts'])/o.get('dur',1.2)) if t>o['ts'] else 0;q0=ease((t-o['t0'])/.3);xe=x0+(x1-x0)*q0
        d.rounded_rectangle([x0,y-7,xe,y+7],radius=7,fill=(90,90,96));xc=x0+(x1-x0)*q;d.rounded_rectangle([x0,y-9,max(x0+18,xc),y+9],radius=9,fill=RED)
        for e in range(n_+1):
          x=x0+(x1-x0)*e/n_
          if x<=xe+1: d.ellipse([x-13,y-13,x+13,y+13],fill=RED if x<=xc+2 else (120,120,126))
        for e,a_ in((0,'lm'),(n_,'rm')): shadow_text(img,(x0-40 if e==0 else x1+40,y+72),str(o['a']+e),F('Anton-Regular.ttf',74),WHITE,anchor=a_)
        yy=y-40-abs(math.sin(q*math.pi*4))*38;c=WHITE;d.rounded_rectangle([xc-62,yy-22,xc+62,yy+8],radius=12,fill=c,outline=(0,0,0),width=2);d.polygon([(xc-44,yy-22),(xc-14,yy-50),(xc+20,yy-50),(xc+44,yy-22)],fill=c)
        for e in(-34,34): d.ellipse([xc+e-14,yy-2,xc+e+14,yy+26],fill=(15,15,15),outline=c,width=4)
        shadow_text(img,(W//2,y+190),str(o['a']+int(round(q*n_))),F('Anton-Regular.ttf',210),RED)
      elif k=='sign':  # panneau sens interdit qui tombe et rebondit
        q=back((t-o['t0'])/.32);R_=o.get('r',190);x,y=o.get('x',W//2),int(o['y']-(1-q)*700);an=8*math.exp(-4*(t-o['t0']))*math.sin(18*(t-o['t0']));L=Image.new('RGBA',(R_*2+20,R_*2+20),(0,0,0,0));d=ImageDraw.Draw(L)
        d.ellipse([4,4,R_*2+16,R_*2+16],fill=(255,255,255,255));d.ellipse([16,16,R_*2+4,R_*2+4],fill=(215,12,24,255));d.rounded_rectangle([R_*.36+10,R_*.78+10,R_*1.64+10,R_*1.22+10],radius=10,fill=(255,255,255,255));L=L.rotate(an,resample=Image.BICUBIC);img.paste(L,(int(x-L.width/2),int(y-L.height/2)),L)
      elif k=='notif':  # SMS du pote : msgs=[[t,texte],...], frappe lettre à lettre
        m_=[(conv(tm),tx) for tm,tx in o['msgs']];y=o.get('y',150);fs_=F('Anton-Regular.ttf',34);fb=F('Anton-Regular.ttf',56)
        for tm,tx in m_:
          el=t-tm
          if el<0: continue
          q=back(el/.28);hh=158;yy_=int(y-(1-q)*260);L=Image.new('RGBA',(W,hh+60),(0,0,0,0));d=ImageDraw.Draw(L)
          d.rounded_rectangle([70,30,W-70,30+hh],radius=38,fill=(244,242,240,250));d.rounded_rectangle([98,56,98+106,56+106],radius=26,fill=RED)
          d.ellipse([133,70,169,106],fill=WHITE);d.pieslice([117,108,185,186],180,360,fill=WHITE)
          d.text((232,72),o.get('nom','TON POTE'),font=fs_,fill=(120,118,120),anchor='lm');d.text((W-104,72),'maintenant',font=F('Anton-Regular.ttf',28),fill=(150,148,150),anchor='rm')
          d.text((232,132),tx[:max(1,int(el/.032))],font=fb,fill=(16,16,18),anchor='lm')
          sh=Image.new('L',L.size,0);ImageDraw.Draw(sh).rounded_rectangle([70,38,W-70,38+hh],radius=38,fill=170);img.paste((0,0,0),(0,yy_-30),sh.filter(ImageFilter.GaussianBlur(14)));img.paste(L,(0,yy_-30),L);y+=hh+22
      elif k=='toggle':  # interrupteur qui bascule à ts
        q=ease((t-conv(o['ts']))/.16) if t>=conv(o['ts']) else 0;q0=back((t-o['t0'])/.28);y=int(o['y']+(1-q0)*300);d=ImageDraw.Draw(img);f=F('Anton-Regular.ttf',66);w_=f.getlength(o['text'])+290;x0=W/2-w_/2
        d.rounded_rectangle([x0,y-72,x0+w_,y+72],radius=72,fill=(12,12,14),outline=(235,235,238),width=5);d.text((x0+52,y),o['text'],font=f,fill=WHITE,anchor='lm');x1=x0+w_-196
        d.rounded_rectangle([x1,y-42,x1+152,y+42],radius=42,fill=tuple(int(a_+(b_-a_)*q) for a_,b_ in zip((70,70,76),RED)));xk=x1+42+68*q;d.ellipse([xk-34,y-34,xk+34,y+34],fill=WHITE)
      elif k=='facture':  # papier qui claque : lignes=[[t,gauche,droite,rouge]]
        el=t-o['t0'];q=back(el/.3);L=Image.new('RGBA',(820,640),(0,0,0,0));d=ImageDraw.Draw(L);d.rounded_rectangle([10,10,810,630],radius=14,fill=(246,243,238,255));d.text((410,82),o['titre'],font=F('Anton-Regular.ttf',92),fill=(16,16,18),anchor='mm');d.rectangle([60,146,760,154],fill=RED)
        for e,(tl,g_,r_,c_) in enumerate(o['lignes']):
          if t<conv(tl): continue
          yy_=226+e*112;z_=o.get('tail',[62]*9)[e];d.text((60,yy_),g_,font=F('Anton-Regular.ttf',z_),fill=(40,40,44),anchor='lm');d.text((760,yy_),r_,font=F('Anton-Regular.ttf',z_+(16 if c_ else 0)),fill=RED if c_ else (16,16,18),anchor='rm')
        L=L.rotate(-3+14*(1-min(1,el/.25)),expand=True,resample=Image.BICUBIC);sh=L.getchannel('A').point(lambda v:v*.6).filter(ImageFilter.GaussianBlur(18));y=int(o['y']+(1-q)*900);img.paste((0,0,0),(W//2-L.width//2+8,y-L.height//2+20),sh);img.paste(L,(W//2-L.width//2,y-L.height//2),L)
      elif k=='argent':  # billets de dollars qui s'envolent
        rg=np.random.default_rng(4)
        for e in range(o.get('n',26)):
          x_,v_,ph_,sz=rg.uniform(0,W),rg.uniform(500,1150),rg.uniform(0,7),rg.uniform(.6,1.25);el=t-o['t0']-rg.uniform(0,.5)
          if el<0: continue
          y=H+80-v_*el;x_+=50*math.sin(ph_+el*4)
          if y<-90: continue
          b_=Image.new('RGBA',(150,76),(238,238,240,255));d=ImageDraw.Draw(b_);d.rectangle([5,5,144,70],outline=(200,16,30),width=4);d.text((75,37),'€',font=F('Anton-Regular.ttf',48),fill=(200,16,30),anchor='mm')
          b_=b_.resize((int(150*sz),max(8,int(76*sz*(.35+.65*abs(math.cos(ph_+el*5))))))).rotate(math.degrees(ph_+el*1.6),expand=True,resample=Image.BICUBIC);img.paste(b_,(int(x_-b_.width/2),int(y-b_.height/2)),b_)
      elif k=='cles':  # porte-clés qui se balance
        el=t-o['t0'];q=back(el/.35);L=Image.new('RGBA',(700,700),(0,0,0,0));d=ImageDraw.Draw(L);d.line([350,0,350,250],fill=(235,235,238),width=7);d.ellipse([306,236,394,324],outline=(235,235,238),width=13)
        d.rounded_rectangle([262,318,438,612],radius=52,fill=(14,14,16),outline=RED,width=9)
        for e in range(3): d.rounded_rectangle([302,360+e*62,398,404+e*62],radius=16,fill=RED if e==0 else (64,64,70))
        d.text((350,572),o.get('text','GT-R'),font=F('Anton-Regular.ttf',44),fill=WHITE,anchor='mm')
        L=L.rotate(22*math.exp(-1.1*el)*math.cos(el*6.5),center=(350,0),resample=Image.BICUBIC);img.paste(L,(W//2-350,int(o.get('y',0)-(1-q)*700)),L)
      elif k=='mots':  # sous-titres mot à mot : mots=[[t,mot,rouge]] ; une ligne à la fois
        f=F('Anton-Regular.ttf',o.get('size',66));sp=20;ws=[f.getlength(w[1])+(28 if w[2] else 0) for w in o['mots']];x=W/2-(sum(ws)+sp*(len(ws)-1))/2;y=o.get('y',1490)
        for (tm,tx,c_),w_ in zip(o['mots'],ws):
          el=t-conv(tm)
          if el>=0:
            q=ease(el/.1);yy_=y+(1-q)*26
            if c_: ImageDraw.Draw(img).rounded_rectangle([x,yy_-50,x+w_,yy_+50],radius=12,fill=WHITE);ImageDraw.Draw(img).text((x+w_/2,yy_),tx,font=f,fill=RED,anchor='mm')
            else: shadow_text(img,(x+w_/2,yy_),tx,f,WHITE,blur=6)
          x+=w_+sp
      elif k=='flag': img=flag(img,o,t)
      elif k=='bills':
        d=ImageDraw.Draw(img)
        for e in range(3):
          q=ease((t-o['t0']-.15-e*.28)/.22)
          if q<=0: continue
          y=o.get('y',1330)+e*178-(1-q)*160;x=W//2-250+(e-1)*46;d.rounded_rectangle([x,y,x+500,y+165],radius=22,fill=(24,92,58),outline=(190,235,205),width=8);d.ellipse([x+185,y+18,x+315,y+148],outline=(120,190,150),width=6)
          shadow_text(img,(x+250,y+84),'50 €',F('Anton-Regular.ttf',104),WHITE,blur=4)
      elif k=='map': draw_map(img,o,p,t)
      elif k=='stars':
        d=ImageDraw.Draw(img)
        for q in range(5):
          if t-o['t0']<q*.22: break
          cx,cy=W//2+(q-2)*165,o.get('y',480);pt=[(cx+math.sin(a*math.pi/5)*(75 if a%2==0 else 31),cy-math.cos(a*math.pi/5)*(75 if a%2==0 else 31)) for a in range(10)]
          d.polygon(pt,fill=(255,255,255) if int(t*5)%2 else RED,outline=(0,0,0))
  if tq and not pose: img=poser()
  if T.get('fil'): fil(img,t,max(0,1-2.2*abs(tq[1](t))) if tq else 1)
  brand(img);credits(img,s.get('credits',T['credits']))
  if len(sys.argv)>4: img.resize((360,640)).save('/tmp/claude-0/s/406947109889/scratchpad/e_%05d.png'%n)
  ff.stdin.write(img.tobytes())
ff.stdin.close();ff.wait();print('ok',N)
