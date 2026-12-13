"""Original looping instrumental cues and eight synthesized effects."""
import numpy as np, subprocess, shutil
from pathlib import Path
ff=shutil.which("ffmpeg") or next(Path("D:/Tools").glob("ffmpeg*/bin/ffmpeg.exe"))
sr=48000
rng=np.random.default_rng(91)
def save(name,w):
 w=np.tanh(w*.72)
 subprocess.run([str(ff),"-loglevel","error","-y","-f","f32le","-ar",str(sr),"-ac","2","-i","pipe:0","-c:a","libopus","-b:a","112k","assets/"+name+".opus"],input=w.astype("f").tobytes(),check=True)
def score(battle,region=0):
 beat=60/([142 if battle else 106,99,121,82,133,156][region])
 bars=24 if region else 32
 mix=np.zeros((round(sr*beat*bars*4),2))
 def note(at,midi,beats,gain,voice=0,pan=0):
  t=np.arange(int(sr*beats*beat))/sr
  f=440*2**((midi-69)/12); a=2*np.pi*t*f
  b=t/(beats*beat)
  env=(1-np.exp(-t*170))*np.minimum(1,(1-b)*12)
  y=np.sin(a)+.36*np.sin(a*2.003)+.12*np.sin(a*3.01)
  if voice==0:y=y*np.exp(-4*b)+.23*np.sin(4.01*a)*np.exp(-12*b)
  if voice==1:y=(np.sin(a+.13*np.sin(33*t))+.22*np.sin(a*2))*np.minimum(1,t*14)*np.sin(np.pi*b)**.45
  if voice==2:y=(np.sin(a*.997)+np.sin(a*1.002)+.31*np.sin(2*a))*np.sin(np.pi*b)**.6
  if voice==3:y=(np.sin(2*np.pi*(54*t-3*np.exp(-t*26)))+.35*rng.normal(size=len(t))*np.exp(-t*70))*np.exp(-t*14)
  if voice==4:y=np.diff(rng.normal(size=len(t)+1))*np.exp(-t*41)
  v=(gain*y*env)[:,None]*np.array([[1-pan,1+pan]])
  ix=int(at*beat*sr)%len(mix); n=min(len(v),len(mix)-ix)
  mix[ix:ix+n]+=v[:n];mix[:len(v)-n]+=v[n:]
 chords=[(50,57,64,66),(45,52,61,64),(47,54,62,66),(43,50,59,62),(40,47,55,62),(42,49,57,61),(43,50,57,59),(45,52,59,61)]
 melody=[[78,81,83,81],[76,73,74,76],[78,74,71,73],[74,78,79,81],[83,79,76,74],[73,76,78,81],[79,78,76,74],[73,71,69,76]]
 if region:
  # Different tonal centres, phrase shapes and rhythms per landscape.
  order=[[],[0,2,3,1,4,3,2,1],[3,0,1,2,3,0,4,1],[2,3,0,4,2,5,3,1],[4,5,2,3,4,0,1,5],[2,4,5,3,2,5,4,1]][region]
  transpose=[0,3,5,-2,-4,1][region]
  chords=[tuple(n+transpose for n in chord) for chord in chords]
  melody=[[n+transpose for n in row] for row in melody]
 for bar in range(bars):
  j=bar%8
  if battle:j=[2,5,3,1,2,0,4,5][j]
  if region:j=order[j]
  ch=chords[j];start=bar*4
  note(start,ch[0]-12,3.8,.16)
  for i in range(3):note(start,ch[1+i],4.5,.031,2,(-1)**i*.3)
  for i in range(8):
   arp=[[0,1,2,3,1,3,2,1],[0,2,1,3,1,2,3,2],[1,2,3,0,2,3,0,1],[3,2,1,2,0,1,3,1],[0,0,2,1,0,3,1,2],[0,3,1,2,0,3,2,1]][region]
   if region!=3 or i%2==0:note(start+i*.5,ch[arp[i]]+12,1.7,.082,0,.36*(-1)**i)
   if battle or bar>=8:
    if i in ([0,3,4,6] if battle else [0,4]):note(start+i*.5,38,.64,.21 if battle else .1,3)
    note(start+i*.5,44,.36,.036 if i%2 else .012,4,-.25)
   if battle:note(start+i*.5,ch[0]-(12 if i%2 else 0),.46,.16)
  phrases=[[(0,1.45),(1.5,.5),(2,.95),(3,1.15)],[(0,.66),(.75,.66),(1.5,1.34),(3,1)],[(.5,.5),(1,.45),(1.5,1),(3,1)],[(0,1.75),(2,1),(3,.45),(3.5,.52)],[(0,.48),(.5,1),(2,.75),(2.75,1.1)],[(0,.62),(.75,.67),(1.5,.94),(2.5,1.28)]]
  for i,(at,dur) in enumerate(phrases[region]):
   key=melody[j][i if bar//8%2==0 else [2,3,1,0][i]]
   if bar%8==7 and i>1:continue
   if region:key=melody[j][(i+bar//4+region)%4]
   note(start+at,key,dur,.2,0 if region in (2,3,5) else 1,-.1)
   if region==3:note(start+at,key+12,dur*1.85,.068,1,.44)
   if region in (4,5):note(start+at,key-12,dur,.055,2,-.3)
   if bar>=16:note(start+at,key+(12 if bar<24 else -12),dur*1.6,.075,0,.28)
 for dt in [.23,.39,.61,.93]:
  mix+=np.roll(mix[:,::-1],int(dt*sr),axis=0)*.12
 save(["duel" if battle else "breeze","petals","marina","snowfall","brass","zenith"][region],mix*.56)
import sys
for region in range(1,6):score(region>=4,region)
if "--regions" in sys.argv:sys.exit(0)
score(False);score(True)
for i,(f,to,length) in enumerate([(360,880,.18),(1300,200,.16),(170,45,.15),(900,1500,.31),(440,107,.38),(230,1280,.48),(660,900,1.13),(125,34,.65)]):
 t=np.arange(int(sr*length))/sr;v=t/length
 y=np.sin(6.283*(f*t+(to-f)*v*t/2))
 if i in (1,2,7):y=.24*np.convolve(rng.normal(size=len(t)),np.ones(6),mode="same")+y*(.1 if i==1 else 1)
 if i in (3,6):
  y=0
  for j,p in enumerate([1,1.25,1.5,2]):
   a=t-length*j*.16;y+=np.sin(6.283*f*p*a)*np.exp(-a*5/length)*(a>0)
 y=y*np.minimum(t*250,1)*(1-v)**1.6
 save("fx"+str(i),np.stack([y,y],axis=-1)*.32)
