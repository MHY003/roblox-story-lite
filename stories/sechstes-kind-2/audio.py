# Cuts the takes (narrator: Qwen3-TTS, teacher + ghost: ElevenLabs) into sentences, sets the pauses, adds music + effects.
# uv run --no-project --with numpy --with scipy python stories/sechstes-kind-2/audio.py
import json, subprocess, pathlib
import numpy as np
from scipy.signal import butter, sosfilt
SR=44100; D=pathlib.Path(__file__).parent
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
SRC={'ich':load(D/'voice/ich.mp3')}; SRC['lehrerin']=load(D/'voice/zwei.mp3'); SRC['geist']=SRC['lehrerin'].copy()
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def rms(x): 
    v=np.abs(x); v=v[v>.02]; return np.sqrt((v**2).mean())
for k in SRC: SRC[k]=filt(SRC[k],70); SRC[k]*=.13/rms(SRC[k])
# id, source, from, to, pause after, text
SEG=[
('a1','ich',0.32,3.27,0.45,'Die:0.40 richtige:0.54 Nummer:1.01 ist:1.40 die:2.32 Vier!:2.53'),
('a2','ich',3.66,4.96,0.45,'Er:3.74 hat:3.82 keinen:4.06 Schatten:4.39'),
('a3','ich',5.30,7.38,0.7,'Und:5.38 seine:5.54 Jacke:5.80 hing:6.14 nie:6.35 an:6.62 der:6.75 Wand:6.87'),
('a4','ich',7.78,9.11,0.35,'Ich:7.86 zeigte:8.02 auf:8.39 ihn:8.68'),
('t1','lehrerin',.05,3.05,.4,'Auf:.08 wen:.44 zeigst:.72 du?:1.24 Da:1.7 steht:1.92 doch:2.28 niemand!:2.44'),
('a5','ich',9.40,11.49,0.7,'Nur:9.48 ich:9.81 konnte:10.39 ihn:10.76 sehen:11.00'),
('a6','ich',11.85,14.24,0.4,'Nach:11.93 der:12.15 Schule:12.30 folgte:12.62 ich:13.05 ihm:13.24 in:13.43 den:13.56 Keller:13.81'),
('a7','ich',14.54,16.85,0.45,'Dort:14.62 hing:14.86 ein:15.05 uraltes:15.30 Klassenfoto:15.86'),
('a8','ich',17.22,18.54,0.8,'Und:17.30 er:17.46 war:17.62 darauf:17.91'),
('a9','ich',18.89,21.76,0.4,'Vor:18.97 dreißig:19.07 Jahren:19.55 hat:19.89 man:20.10 ihn:20.24 beim:20.40 Ausflug:20.60 vergessen:21.10'),
('a10','ich',22.13,23.64,0.6,'Niemand:22.21 hat:22.56 nachgezählt:22.74'),
('g1','geist',4.68,6.2,.7,'Zählst:4.8 du:5.24 mich:5.36 mit?:5.8'),
('a11','ich',24.38,27.11,0.4,'Ich:24.46 gab:24.62 ihm:24.85 die:24.98 Hand:25.13 und:25.43 sagte:25.62 Sechs:26.50'),
('a12','ich',27.75,28.87,1.5,'Da:27.83 lächelte:28.00 er:28.50'),
('a13','ich',29.25,31.80,0.4,'Am:29.33 nächsten:29.47 Morgen:29.83 zählte:30.22 die:30.58 Lehrerin:30.70 durch:31.24'),
('t2','lehrerin',7.15,10.55,.6,'Eins:7.22 zwei:7.68 drei:8.24 vier:8.88 fünf:9.16 Alle:9.88 da!:10.08'),
('a14','ich',32.26,34.24,0.8,'Aber:32.34 auf:32.55 meinem:32.78 Platz:33.18 saß:33.56 er:33.89'),
('a15','ich',34.58,36.33,0.4,'Dann:34.66 sah:35.02 ich:35.30 auf:35.44 den:35.63 Boden:35.83'),
('a16','ich',36.92,38.93,1.0,'Ich:37.00 hatte:37.20 keinen:37.51 Schatten:38.04 mehr:38.44'),
('a17','ich',39.46,42.63,0.5,'Bitte:39.54 schreib:40.40 eine:40.77 Sechs:41.05 in:41.43 die:41.57 Kommentare!:41.74'),
('a18','ich',43.05,44.94,0,'Damit:43.13 mich:43.46 jemand:43.68 mitzählt:44.02'),
]
def quiet(x,t,r=.09): # move a cut to the quietest spot nearby
    ts=np.arange(max(0,t-r),min(len(x)/SR-.012,t+r),.005); e=[np.square(x[int(a*SR):int((a+.012)*SR)]).sum() for a in ts]
    return float(ts[int(np.argmin(e))])
T=.5; segs={}; words=[]; parts=[]
for id,src,a,b,gap,txt in SEG:
    x=SRC[src]; a=quiet(x,a,.05); b=quiet(x,b)
    c=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); c[:f]*=np.linspace(0,1,f); c[-3*f:]*=np.linspace(1,0,3*f)
    # whispers and calm lines closer in loudness
    c*=np.clip(.13/rms(c),.75,1.7)
    k=1
    if id=='g1': # the ghost: a child's voice in an empty cellar
        k=1/1.12; n=int(len(c)*k); c=np.interp(np.arange(n)/k,np.arange(len(c)),c); w=c; c=np.pad(c,(0,SR))
        for d,g in((.09,.4),(.19,.3),(.31,.2),(.47,.12)): c[int(d*SR):int(d*SR)+len(w)]+=filt(w,300,3500)*g
    W=[(w.rsplit(':',1)[0],(float(w.rsplit(':',1)[1])-a)*k) for w in txt.split()]
    L=(b-a)*k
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
t=.6; k=0; mel=[69,71,72,76,74,72,71,68] # music-box
while t<DUR-3: put(mus,bell(mel[k%8]),t,.16); k+=1; t+=1.6
fx=np.zeros(N)
def heart(): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(48+22*np.exp(-t*20))*t)*np.exp(-t*13)*np.minimum(1,t/.01)
def beats(a,b,p0,p1,g):
    t=a
    while t<b: put(fx,heart(),t,g); put(fx,heart(),t+.2,g*.7); t+=p0+(p1-p0)*(t-a)/(b-a)
beats(S('a5'),S('a9'),1.15,.9,.45); beats(S('a14'),DUR-1.2,1.05,.7,.45)
def step(): t=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*(95-90*t)*t)+.35*filt(R.standard_normal(len(t)),150,700))*np.exp(-t*20)*np.minimum(1,t/.008)
def buzz(d=.6): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*155*h*t)/h for h in(1,2,3,5))*(.8+.2*np.sin(2*np.pi*26*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
t=S('a6')+.1
while t<E('a6')+.3: put(fx,step(),t,.5); t+=.42
def swell(d): t=np.arange(int(d*SR))/SR; u=t/d; return sum(np.sin(2*np.pi*f*t*(1+.02*u)) for f in(207.6,220,233.1,311.1))*u**2.2*.25
put(fx,swell(1.4),S('a8')-1.0,.5); put(fx,swell(1.8),S('a13')-1.95,.6); put(fx,swell(1.6),S('a14')-.4,.4); put(fx,swell(2.0),S('a16')-.6,.6)
def low(d=1.8): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(42+30*np.exp(-t*5))*t)*np.exp(-t*2.2)*np.minimum(1,t/.03)
for s,g in((E('a1')-.35,.6),(E('a3')-.5,.4),(S('a8'),.6),(E('a11')-.2,.7),(S('a14')+.7,.6),(S('a16')+.3,.8)): put(fx,low(),s,g)
v=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); duck=1-.45*np.minimum(1,v/.05)
fade=np.minimum(1,tt/.4)*np.minimum(1,np.maximum(0,(DUR-tt)/.7))
mix=voice*1.0+(mus*.055*duck+fx*.16*(.7+.3*duck))*fade
wet=np.stack([mix,mix]); side=np.roll(mus,700)*.012*fade; wet[0]+=side; wet[1]-=side
(wet.T.astype(np.float32)).tofile(D/'out/mix.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i',str(D/'out/mix.f32'),'-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),str(D/'out/mix.wav')],check=True); (D/'out/mix.f32').unlink()
print(DUR,{k:v[0] for k,v in segs.items()})
