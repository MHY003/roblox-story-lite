# Cuts the ElevenLabs takes into sentences, sets the pauses, adds music + effects.
# uv run --no-project --with numpy --with scipy python stories/sechstes-kind/audio.py
import json, subprocess, pathlib
import numpy as np
from scipy.signal import butter, sosfilt
SR=44100; D=pathlib.Path(__file__).parent
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
SRC={'ich':load(D/'voice/ich.mp3')}
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def rms(x): 
    v=np.abs(x); v=v[v>.02]; return np.sqrt((v**2).mean())
for k in SRC: SRC[k]=filt(SRC[k],70); SRC[k]*=.13/rms(SRC[k])
# id, source, from, to, pause after, text
SEG=[
('s1','ich',0,2.5,.3,'In:.067 meiner:.24 Klasse:.56 sind:.96 fünf:1.52 Kinder:1.84'),
('s2','ich',2.9,5.2,.75,'Aber:2.96 auf:3.2 unserem:3.36 Klassenfoto:3.68 sind:4.36 sechs:4.64'),
('s3','ich',5.9,7.8,.4,'Und:5.98 keiner:6.1 weiß:6.4 wer:6.747 zu:6.88 viel:7.04 ist:7.44'),
('s4','ich',8.02,9.55,2.9,'Ich:8.08 fragte:8.24 unsere:8.64 Lehrerin:8.88'),
('s5','ich',9.72,12.4,.4,'Aber:9.84 im:10.08 Klassenzimmer:10.28 stehen:10.96 nur:11.24 fünf:11.48 Stühle:11.76'),
('s6','ich',12.55,14.7,.75,'Und:12.688 an:12.8 der:12.92 Wand:13.04 hängen:13.36 nur:13.56 fünf:13.8 Jacken:14.2'),
('s7','ich',15.0,16.95,.35,'In:15.1 der:15.2 Nacht:15.36 konnte:15.68 ich:15.92 nicht:16.08 schlafen:16.28'),
('s8','ich',17.05,19.2,.35,'Plötzlich:17.64 vibrierte:18.04 mein:18.48 Handy:18.64'),
('s9','ich',19.4,20.6,.5,'Unbekannte:19.52 Nummer:20.08'),
('s10','ich',20.78,22.2,.8,'Hör:20.872 auf:21.12 zu:21.36 zählen:21.6'),
('s11','ich',22.45,24.45,.35,'Ich:22.6 schrieb:22.68 zurück:22.92 Wer:23.6 bist:23.84 du?:24.08'),
('s12','ich',24.6,26.08,3.9,'Die:24.704 Antwort:24.8 kam:25.2 sofort:25.48'),
('s13','ich',26.22,28.72,.35,'Am:26.385 nächsten:26.48 Morgen:26.8 standen:27.12 wir:27.44 alle:27.68 in:27.84 einer:28.0 Reihe:28.24'),
('s14','ich',28.86,29.9,.7,'Alle:28.95 lächelten:29.2'),
('s15','ich',30.08,33.5,.7,'Aber:30.16 einem:30.52 von:30.88 uns:31.12 fehlt:31.44 etwas:31.76 das:32.2 jeder:32.4 Mensch:32.8 hat:33.16'),
('s16','ich',33.62,34.75,.6,'Schau:33.76 genau:34.0 hin!:34.32'),
('s17','ich',34.84,36.25,.7,'Wer:34.95 gehört:35.12 nicht:35.44 zu:35.68 uns?:35.84'),
('s18','ich',36.36,38.13,.7,'Schreib:36.44 mir:36.72 die:36.84 Nummer:36.96 in:37.16 die:37.24 Kommentare:37.36'),
('s19','ich',38.22,39.62,.25,'Aber:38.385 sag:38.56 sie:38.8 nicht:38.933 laut:39.12'),
('s20','ich',39.72,40.6,0,'Er:39.84 hört:40.0 mit:40.32'),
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
    if id=='s10': # the message: deeper, slower, with a cold room behind it
        k=1/.8; n=int(len(c)*k); c=np.interp(np.arange(n)/k,np.arange(len(c)),c); w=c; c=np.pad(c,(0,SR))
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
t=.6; k=0; mel=[76,74,72,69,71,72,68,69] # music-box
while t<DUR-3: put(mus,bell(mel[k%8]),t,.16); k+=1; t+=1.6
fx=np.zeros(N)
def heart(): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(48+22*np.exp(-t*20))*t)*np.exp(-t*13)*np.minimum(1,t/.01)
def beats(a,b,p0,p1,g):
    t=a
    while t<b: put(fx,heart(),t,g); put(fx,heart(),t+.2,g*.7); t+=p0+(p1-p0)*(t-a)/(b-a)
beats(S('s7'),E('s8'),1.2,1.0,.4); beats(S('s10'),S('s13')-.3,1.05,.62,.55); beats(S('s15'),DUR-1.2,1.0,.7,.42)
def step(): t=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*(95-90*t)*t)+.35*filt(R.standard_normal(len(t)),150,700))*np.exp(-t*20)*np.minimum(1,t/.008)
def buzz(d=.6): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*155*h*t)/h for h in(1,2,3,5))*(.8+.2*np.sin(2*np.pi*26*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
for s in (S('s8')+.05,S('s8')+.95,S('s9')-.15,S('s10')-.4,E('s12')+.35): put(fx,buzz(),s,.13)
def swell(d): t=np.arange(int(d*SR))/SR; u=t/d; return sum(np.sin(2*np.pi*f*t*(1+.02*u)) for f in(207.6,220,233.1,311.1))*u**2.2*.25
put(fx,swell(1.2),S('s2')+1.0,.4); put(fx,swell(1.3),E('s4')+1.2,.4); put(fx,swell(1.6),E('s12')+.9,.7); put(fx,swell(3.0),S('s15')+.4,.45); put(fx,swell(1.6),DUR-1.9,.5)
def low(d=1.8): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(42+30*np.exp(-t*5))*t)*np.exp(-t*2.2)*np.minimum(1,t/.03)
for s,g in((E('s2')-.3,.5),(E('s6')-.3,.4),(S('s10'),.6),(E('s12')+2.5,.75),(S('s16'),.45),(S('s20'),.7)): put(fx,low(),s,g)
v=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); duck=1-.45*np.minimum(1,v/.05)
fade=np.minimum(1,tt/.4)*np.minimum(1,np.maximum(0,(DUR-tt)/.7))
mix=voice*1.0+(mus*.055*duck+fx*.16*(.7+.3*duck))*fade
wet=np.stack([mix,mix]); side=np.roll(mus,700)*.012*fade; wet[0]+=side; wet[1]-=side
(wet.T.astype(np.float32)).tofile(D/'out/mix.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i',str(D/'out/mix.f32'),'-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),str(D/'out/mix.wav')],check=True); (D/'out/mix.f32').unlink()
print(DUR,{k:v[0] for k,v in segs.items()})
