# Mix : voix + musique (bouclée, ducking) + SFX (whoosh/pop/boom/riser) -> audio final -14 LUFS
import json,sys,subprocess
J=sys.argv[1];T=json.load(open(J+'/timeline.json'));conv=lambda r:max(0,(r-T['lead'])/T['tempo'])
D=T['duration'];S='/root/le-dossier/sfx/';ev=[]
cuts=[conv(s['t']) for s in T['shots']][1:];GAP=T.get('sfx_gap',2.5);booms=[conv(f) for f in T['flash']]
for i,c in enumerate(cuts): ev.append((c-0.18,'whoosh%d'%(i%3),'whoosh'))
for i,o in enumerate(T['overlays']): ev.append((conv(o['t0']),'pop%d'%(i%3),'pop'))
for i,b in enumerate(booms): ev+=[(b-0.05,'boom%d'%(i%2),'boom'),(b-0.03,'impact0','impact')]
for r in T.get('risers',[]): ev.append((conv(r)-3.05,'riser0','riser'))
ev.sort();keep=[];last=-9
for t,f,k in ev:
  if k in('boom','riser','impact') or t-last>=GAP: keep.append((round(max(0,t),2),f,k));last=t if k not in('boom','riser','impact') else last
for t,f,v in T.get('extra',[]): keep.append((round(conv(t),2),f,'x%.2f'%v))
wi=0
for j,(t,f,k) in enumerate(keep):
  if k=='whoosh': keep[j]=(t,'whoosh%d'%(wi%3),k);wi+=1
json.dump([dict(t=t,type=k,file=f+'.wav') for t,f,k in keep],open(J+'/sfx.json','w'),indent=0)
vol={'whoosh':1.5*1.5*T.get('whoosh_vol',0.18),'pop':T.get('pop_vol',.32),'impact':T.get('impact_vol',.32),'boom':1.5*T.get('boom_vol',0.38),'riser':T.get('riser_vol',0.2)}
for _,_,k in keep:
  if k[0]=='x': vol[k]=float(k[1:])
inp=['-i',J+'/voix.wav','-stream_loop','2','-i','/root/le-dossier/music/musique_le_dossier.mp3']
fl=[];lab=[]
for i,(t,f,k) in enumerate(keep):
  inp+=['-i',S+f+'.wav'];ms=int(t*1000);fl.append(f'[{i+2}]volume={vol[k]},adelay={ms}|{ms}[s{i}]');lab.append(f'[s{i}]')
sil=T.get('silence')  # [début,fin] en s (temps vidéo) : quasi-silence musique avant révélation
mvol=f"highpass=f=70,bass=g={T.get('music_bass',-9)}:f=110,equalizer=f=450:t=o:w=1.6:g=7,equalizer=f=1100:t=o:w=1.6:g=6,equalizer=f=2600:t=o:w=1.2:g=-4,treble=g=4:f=4000,volume={T.get('music_vol',1.0)}"+(f",volume=enable='between(t,{sil[0]},{sil[1]})':volume=0.1" if sil else "")
fc=';'.join(fl+[f"[1]atrim=0:{D},asetpts=N/SR/TB,aresample=48000,{mvol},afade=t=out:st={D-0.4}:d=0.4[m]",
 "[0]aresample=48000,equalizer=f=2500:t=o:w=1.2:g=3.5,acompressor=threshold=-18dB:ratio=3:attack=5:release=90:makeup=%s,apad"%T.get('voix_gain',1.0)+",atrim=0:%s,asplit[v][vk]"%D,"[m][vk]sidechaincompress=threshold=0.1:ratio=2.2:attack=15:release=250[md]",
 f"[v][md]{''.join(lab)}amix=inputs={len(keep)+2}:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.8:level=false[a]"])
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[a]','-ac','2','-ar','48000',J+'/mix.wav'],check=True)
if T.get('lufs'):  # niveau final façon vidéo modèle : gain + limiteur jusqu'à la cible
  import re,os
  os.replace(J+'/mix.wav',J+'/mix0.wav');g=0
  for _ in range(4):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-y','-i',J+'/mix0.wav','-af',f"volume={g}dB,acompressor=threshold=-14dB:ratio=2.5:attack=8:release=120,alimiter=limit=0.84:attack=3:release=60:level=false,ebur128",'-ar','48000',J+'/mix.wav'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);print('LUFS',I,'gain',round(g,1))
    if abs(I-T['lufs'])<.3: break
    g+=(T['lufs']-I)*1.3
print(len(keep),'sfx')
