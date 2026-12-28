# Cuts the ElevenLabs takes into sentences, sets the pauses, adds music + effects.
# uv run --no-project --with numpy --with scipy python stories/zwei-mamas/audio.py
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
('n1','ich',.25,2.58,.30,'Heute:.32 Nacht:.72 hat:1.04 mich:1.2 meine:1.36 Mama:1.6 gerufen:1.96'),
('n2','ich',3.30,4.50,.22,'Das:3.36 Schlimmste:3.48 ist:4.08'),
('n3','ich',4.64,6.40,.70,'Sie:4.72 stand:4.88 schon:5.24 neben:5.52 mir:5.84'),
('n4','ich',6.82,9.00,.45,'Papa:6.88 war:7.2 an:7.32 diesem:7.44 Abend:7.76 nicht:8.05 zu:8.24 Hause:8.4'),
('n5','ich',9.45,12.05,.30,'Im:9.52 Flur:9.68 hängt:10.04 der:10.28 alte:10.4 Spiegel:10.72 von:11.12 meiner:11.24 Oma:11.52'),
('n6','ich',12.25,14.50,.40,'Nachts:12.32 muss:12.85 er:13.08 immer:13.32 zugedeckt:13.52 sein:14.08'),
('n7','ich',14.86,17.45,1.0,'Aber:14.93 in:15.12 dieser:15.24 Nacht:15.6 lag:15.92 das:16.16 Tuch:16.32 auf:16.56 dem:16.72 Boden:16.92'),
('n8','ich',17.95,20.00,.35,'Dann:18.05 hörte:18.24 ich:18.56 das:18.72 erste:18.88 Geräusch:19.2'),
('n9','ich',20.12,21.50,.30,'Unten:20.2 rief:20.52 meine:20.68 Mama:20.92'),
('m1','mama',.05,1.98,.50,'Schatz?:.16 Komm:1.04 mal:1.2 runter!:1.36'),
('n10','ich',21.70,23.20,.10,'Ich:21.81 wollte:21.88 gerade:22.28 zur:22.64 Tür:22.88'),
('n11','ich',23.21,25.20,.25,'Da:23.68 packte:23.84 mich:24.13 eine:24.32 Hand!:24.64'),
('n12','ich',25.40,26.35,.45,'Es:25.48 war:25.6 Mama:25.76'),
('m2','mama',2.98,6.70,.55,'Geh:3.04 nicht:3.2 raus:3.44 Das:4.48 da:4.72 unten…:4.88 bin:5.84 nicht:6.0 ich:6.24'),
('n13','ich',26.60,28.35,.30,'Dann:26.64 kam:26.88 das:27.12 zweite:27.28 Geräusch:27.68'),
('n14','ich',28.50,29.35,.40,'Schritte:28.6'),
('n15','ich',29.42,31.60,.80,'Ganz:29.48 langsam:29.92 die:30.64 Treppe:30.8 hoch:31.12'),
('n16','ich',31.90,33.62,.35,'Und:31.96 dann:32.08 klingelte:32.4 mein:32.84 Handy:33.04'),
('n17','ich',33.76,36.00,.45,'Auf:33.84 dem:33.96 Display:34.08 stand:34.64 Mama:35.31'),
('m3','mama',7.66,12.24,.55,'Mach:7.75 die:7.92 Tür:8.08 auf!:8.32 Die:9.04 Frau:9.28 in:9.48 deinem:9.56 Zimmer…:9.88 ist:10.8 nicht:11.04 deine:11.28 Mama:11.56'),
('n18','ich',36.03,38.55,.30,'Ganz:36.08 langsam:36.48 drehte:37.12 ich:37.52 mich:37.68 um:37.92'),
('n19','ich',38.72,39.95,1.0,'Und:38.77 sie:38.88 lächelte:39.04'),
('n20','ich',40.18,42.20,.25,'Bitte:40.37 du:40.8 musst:40.92 mir:41.16 jetzt:41.28 helfen!:41.52'),
('n21','ich',42.30,44.00,.35,'Nur:42.4 eine:42.64 von:42.88 beiden:43.08 ist:43.36 echt:43.6'),
('n22','ich',44.04,45.66,.95,'Schau:44.12 dir:44.32 das:44.48 Foto:44.64 genau:45.0 an:45.36'),
('n23','ich',45.72,46.90,.70,'Siehst:45.8 du:46.04 den:46.16 Fehler?:46.32'),
('n24','ich',46.98,49.40,.45,'Schreib:47.03 A:47.36 oder:47.76 B:48.0 in:48.28 die:48.4 Kommentare:48.56'),
('n25','ich',49.46,51.00,0,'Ich:49.52 habe:49.68 nicht:49.92 mehr:50.13 viel:50.28 Zeit:50.48'),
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
    if id=='m1': # called from downstairs: room sound
        w=filt(c,200,3800); out=np.pad(w,(0,int(.6*SR)))
        for d,g in((.07,.35),(.13,.26),(.21,.18),(.32,.1)): out[int(d*SR):int(d*SR)+len(w)]+=w*g
        c=out*.95
    if id=='m3': c=np.tanh(filt(filt(c,380,3000),380,3000)*3.2)*.42 # through the phone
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
t=1.0; k=0; mel=[69,72,71,68,69,76,75,68] # music-box
while t<DUR-3: put(mus,bell(mel[k%8]),t,.16); k+=1; t+=1.6
S=lambda i:segs[i][0]; E=lambda i:segs[i][1]
fx=np.zeros(N)
def heart(): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(48+22*np.exp(-t*20))*t)*np.exp(-t*13)*np.minimum(1,t/.01)
def beats(a,b,p0,p1,g):
    t=a
    while t<b: put(fx,heart(),t,g); put(fx,heart(),t+.2,g*.7); t+=p0+(p1-p0)*(t-a)/(b-a)
beats(S('n11'),E('m2'),1.1,1.0,.5); beats(S('n17'),S('n20'),1.1,.7,.6); beats(S('n20'),DUR-1.2,.85,.85,.42)
def step(): t=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*(95-90*t)*t)+.35*filt(R.standard_normal(len(t)),150,700))*np.exp(-t*20)*np.minimum(1,t/.008)
steps=[E('n13')+.08,S('n14')+.75,E('n14')+.35,S('n15')+.8,S('n15')+1.55,E('n15')+.2]
for s in steps: put(fx,step(),s,.55)
def buzz(d=.75): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*155*h*t)/h for h in(1,2,3,5))*(.8+.2*np.sin(2*np.pi*26*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
for s in(S('n16')-.35,S('n16')+.85,S('n17')-.25,S('n17')+1.0): put(fx,buzz(),s,.12)
def swell(d): t=np.arange(int(d*SR))/SR; u=t/d; return sum(np.sin(2*np.pi*f*t*(1+.02*u)) for f in(207.6,220,233.1,311.1))*u**2.2*.25
put(fx,swell(1.4),S('n7')+1.6,.35); put(fx,swell(1.1),S('n11')-.75,.55); put(fx,swell(2.4),S('n18')+.9,.5); put(fx,swell(1.6),DUR-1.75,.4)
def low(d=1.8): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(42+30*np.exp(-t*5))*t)*np.exp(-t*2.2)*np.minimum(1,t/.03)
for s,g in((S('n3'),.45),(S('n7'),.4),(S('n11')+.5,.6),(E('n17')-.7,.45),(S('n19'),.75),(S('n21'),.35)): put(fx,low(),s,g)
v=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); duck=1-.45*np.minimum(1,v/.05)
fade=np.minimum(1,tt/.4)*np.minimum(1,np.maximum(0,(DUR-tt)/.7))
mix=voice*1.0+(mus*.055*duck+fx*.16*(.7+.3*duck))*fade
wet=np.stack([mix,mix]); side=np.roll(mus,700)*.012*fade; wet[0]+=side; wet[1]-=side
(wet.T.astype(np.float32)).tofile(D/'out/mix.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i',str(D/'out/mix.f32'),'-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),str(D/'out/mix.wav')],check=True); (D/'out/mix.f32').unlink()
print(DUR,{k:v[0] for k,v in segs.items()})
