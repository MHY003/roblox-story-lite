# Cuts the ElevenLabs takes into sentences, sets the pauses, adds music + effects.
# uv run --no-project --with numpy --with scipy python stories/zwei-mamas-2/audio.py
import json, subprocess, pathlib
import numpy as np
from scipy.signal import butter, sosfilt
SR=44100; D=pathlib.Path(__file__).parent
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
SRC={'ich':load(D/'voice/ich.mp3'),'mama':load(D/'voice/mama.mp3')}
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def rms(x): 
    v=np.abs(x); v=v[v>.02]; return np.sqrt((v**2).mean())
for k in SRC: SRC[k]=filt(SRC[k],70); SRC[k]*=.13/rms(SRC[k])
# id, source, from, to, pause after, text
SEG=[
('r1','mama',8.98,12.24,.45,'Die:9.04 Frau:9.28 in:9.48 deinem:9.56 Zimmer…:9.88 ist:10.8 nicht:11.04 deine:11.28 Mama:11.56'),
('a1','ich',0,2.6,0.45,'Die:0.03 richtige:0.27 Antwort:0.92 ist:1.35 A!:2.02'),
('a2','ich',3.0,5.9,0.35,'Auf:3.03 dem:3.16 Foto:3.33 trägt:3.70 Mama:3.94 das:4.21 Herz:4.40 auf:4.65 der:4.82 anderen:4.96 Seite:5.34'),
('a3','ich',6.38,8.05,0.45,'B:6.41 war:6.58 nur:6.76 ihr:7.01 Spiegelbild:7.21'),
('m1','mama',2.98,4.2,.2,'Geh:3.04 nicht:3.2 raus!:3.44'),
('a4','ich',8.5,10.7,0.35,'Ich:8.53 rannte:8.67 los:8.97 Direkt:9.67 zur:9.99 Tür!:10.22'),
('a5','ich',11.08,13.05,0.5,'Draußen:11.11 stand:11.55 meine:11.93 echte:12.20 Mama:12.52'),
('a6','ich',13.42,16.62,0.35,'Hinter:13.45 uns:13.68 hörten:13.96 wir:14.24 Schritte:14.37 Sie:15.22 wurden:15.35 immer:15.69 schneller:15.93'),
('a7','ich',16.9,18.98,0.45,'Im:16.93 Flur:17.07 war:17.44 der:17.74 alte:17.83 Spiegel:18.12 leer:18.48'),
('a8','ich',19.17,20.98,0.25,'Da:19.66 packte:19.86 sie:19.92 meinen:20.18 Arm!:20.52'),
('a9','ich',21.22,23.47,0.3,'Ich:21.25 zog:21.40 sie:21.69 mit:21.85 aller:22.02 Kraft:22.27 vor:22.57 das:22.73 Glas:22.93'),
('a10','ich',23.62,24.98,0.75,'Ein:23.65 greller:24.01 Blitz!:24.30'),
('a11','ich',25.23,26.47,0.65,'Dann:25.26 war:25.80 es:25.97 still:26.11'),
('a12','ich',26.78,28.88,0.35,'Schnell:26.86 warf:27.17 ich:27.41 das:27.53 Tuch:27.73 über:27.95 den:28.12 Spiegel:28.31'),
('a13','ich',29.08,30.3,0.55,'Geschafft:29.64'),
('a14','ich',30.57,32.06,0.6,'Endlich:30.60 war:30.98 ich:31.14 in:31.27 Sicherheit:31.32'),
('a15','ich',32.35,34.93,0.4,'Aber:32.41 dann:32.75 sah:33.02 ich:33.24 das:33.36 Poster:33.57 an:33.91 meiner:34.04 Wand:34.28'),
('a16','ich',35.03,36.47,0.85,'Die:35.06 Schrift:35.14 war:35.44 falsch:35.64 herum:35.95'),
('a17','ich',36.76,38.81,0.7,'Nicht:36.79 sie:37.16 war:37.43 im:37.77 Spiegel:37.99 gefangen:38.27'),
('a18','ich',39.12,40.04,0.8,'Sondern:39.15 ich:39.62'),
('m2','mama',.05,.92,.75,'Schatz?:.16'),
('a19','ich',40.35,42.13,0.4,'Bitte:40.38 nimm:40.80 das:41.09 Tuch:41.37 weg!:41.64'),
('a20','ich',42.41,44.84,0.35,'Ab:42.44 welcher:42.59 Sekunde:42.93 war:43.37 ich:43.56 auf:43.64 der:43.81 falschen:43.90 Seite?:44.33'),
('a21','ich',45.03,46.46,0,'Schreib:45.06 es:45.30 mir:45.44 in:45.57 die:45.61 Kommentare!:45.72'),
]
def quiet(x,t,r=.09): # move a cut to the quietest spot nearby
    ts=np.arange(max(0,t-r),min(len(x)/SR-.012,t+r),.005); e=[np.square(x[int(a*SR):int((a+.012)*SR)]).sum() for a in ts]
    return float(ts[int(np.argmin(e))])
T=.35; segs={}; words=[]; parts=[]
for id,src,a,b,gap,txt in SEG:
    x=SRC[src]; a=quiet(x,a,.05); b=quiet(x,b)
    c=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); c[:f]*=np.linspace(0,1,f); c[-3*f:]*=np.linspace(1,0,3*f)
    # whispers and calm lines closer in loudness
    c*=np.clip(.13/rms(c),.75,1.7)
    if id=='m2': # called from downstairs: room sound
        w=filt(c,200,3800); out=np.pad(w,(0,int(.6*SR)))
        for d,g in((.07,.35),(.13,.26),(.21,.18),(.32,.1)): out[int(d*SR):int(d*SR)+len(w)]+=w*g
        c=out*.95
    if id=='r1': c=np.tanh(filt(filt(c,380,3000),380,3000)*3.2)*.42 # through the phone
    W=[(w.rsplit(':',1)[0],float(w.rsplit(':',1)[1])-a) for w in txt.split()]
    L=b-a
    for i,(w,t) in enumerate(W): words.append(dict(w=w,t=round(T+max(0,t),3),e=round(T+(W[i+1][1] if i+1<len(W) else L+.15),3),who=src,seg=id))
    segs[id]=[round(T,3),round(T+L,3)]; parts.append((T,c)); T+=L+gap
DUR=round(T+2.0,2); N=int(DUR*SR)
voice=np.zeros(N+SR)
for t,c in parts: s=int(t*SR); voice[s:s+len(c)]+=c
voice=voice[:N]
hop=441; env=[float(np.sqrt(np.square(voice[i:i+hop]).mean())) for i in range(0,N,hop)]; m=np.percentile(env,95)
json.dump(dict(duration=DUR,segs=segs,words=words,env=[round(min(1,e/m),3) for e in env]),open(D/'timeline.json','w'),ensure_ascii=False)
# ---- music: dark drone, slow heartbeat, rising tension ----
R=np.random.default_rng(4); tt=np.arange(N)/SR; mus=np.zeros(N)
def put(buf,x,t,g=1):
    s=int(t*SR); x=np.array(x,float); f=int(.006*SR); r=min(len(x)//3,int(.04*SR)); x[:f]*=np.linspace(0,1,f); x[-r:]*=np.linspace(1,0,r)
    e=min(len(buf),s+len(x)); 
    if s<len(buf): buf[s:e]+=x[:e-s]*g
for f,g in((55,.5),(55.4,.4),(82.4,.22),(110.3,.16),(130.8,.1)): mus+=g*np.sin(2*np.pi*f*tt+f)*(.75+.25*np.sin(2*np.pi*.07*tt+f))
air=filt(R.standard_normal(N),250,900); mus+=air*.10*(.6+.4*np.sin(2*np.pi*.09*tt))
hz=lambda m:440*2**((m-69)/12)
def bell(m,d=3.2): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*hz(m)*t)+.35*np.sin(2*np.pi*hz(m)*2.01*t)*np.exp(-t*2))*np.exp(-t*1.5)*np.minimum(1,t/.02)
S=lambda i:segs[i][0]; E=lambda i:segs[i][1]
FLASH=E('a10')+.05
t=1.0; k=0; mel=[69,72,71,68,69,76,75,68] # music-box; after the flash the tune runs backwards (hidden hint)
while t<DUR-3:
    if not FLASH-.6<t<FLASH+1.6: put(mus,bell((mel if t<FLASH else mel[::-1])[k%8]),t,.16)
    k+=1; t+=1.6
fx=np.zeros(N)
def heart(): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(48+22*np.exp(-t*20))*t)*np.exp(-t*13)*np.minimum(1,t/.01)
def beats(a,b,p0,p1,g):
    t=a
    while t<b: put(fx,heart(),t,g); put(fx,heart(),t+.2,g*.7); t+=p0+(p1-p0)*(t-a)/(b-a)
beats(0,E('r1'),1.0,.9,.5); beats(S('m1'),FLASH-.5,1.0,.62,.5); beats(S('a15'),S('a18'),1.1,.75,.5); beats(S('a18'),DUR-1.2,.85,.85,.42)
def step(): t=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*(95-90*t)*t)+.35*filt(R.standard_normal(len(t)),150,700))*np.exp(-t*20)*np.minimum(1,t/.008)
t=S('a6')+.1; gap=.62
while t<E('a6')+.3: put(fx,step(),t,.6); t+=gap; gap=max(.2,gap*.87)
for i in range(5): put(fx,step(),S('a4')+.15+i*.27,.35)
for s in (S('a18')+.45,S('a18')+1.0,S('m2')+1.0,S('m2')+1.3): put(fx,step(),s,.6) # hands on the glass
def swell(d): t=np.arange(int(d*SR))/SR; u=t/d; return sum(np.sin(2*np.pi*f*t*(1+.02*u)) for f in(207.6,220,233.1,311.1))*u**2.2*.25
put(fx,swell(1.3),S('r1')+1.5,.4); put(fx,swell(.9),S('a8')-.6,.5); put(fx,swell(2.6),FLASH-2.6,.75); put(fx,swell(1.6),S('a16')-1.0,.45); put(fx,swell(2.0),S('a17')+.2,.5); put(fx,swell(1.6),DUR-1.75,.4)
def shimmer(d=2.2): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*(1.6+i*.5)) for i,f in enumerate((1245,1661,2093,2794)))*.25*np.minimum(1,t/.05)
put(fx,shimmer(),FLASH-.05,.5)
def whoosh(d=.6): t=np.arange(int(d*SR))/SR; return filt(R.standard_normal(len(t)),200,1400)*np.sin(np.pi*t/d)**2
put(fx,whoosh(),S('a12')+.35,.45)
def low(d=1.8): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(42+30*np.exp(-t*5))*t)*np.exp(-t*2.2)*np.minimum(1,t/.03)
for s,g in((S('a3'),.45),(S('a7'),.4),(S('a8')+.45,.6),(FLASH-.03,.8),(S('a16'),.5),(S('a18'),.7),(S('a20'),.35)): put(fx,low(),s,g)
v=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); duck=1-.45*np.minimum(1,v/.05)
fade=np.minimum(1,tt/.4)*np.minimum(1,np.maximum(0,(DUR-tt)/.7))
mix=voice*1.0+(mus*.055*duck+fx*.16*(.7+.3*duck))*fade
wet=np.stack([mix,mix]); side=np.roll(mus,700)*.012*fade; wet[0]+=side; wet[1]-=side
(wet.T.astype(np.float32)).tofile(D/'out/mix.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i',str(D/'out/mix.f32'),'-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),str(D/'out/mix.wav')],check=True); (D/'out/mix.f32').unlink()
print(DUR,{k:v[0] for k,v in segs.items()})
