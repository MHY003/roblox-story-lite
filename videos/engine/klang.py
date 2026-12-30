# Ton für Filme im Kinobild-Stil: Stimme vorn, tiefer Puls, Meeresrauschen o. Ä., Wischer bei Schnitten, Einschläge bei "knall". -> assets/mix.wav (-12 LUFS)
#   uv run --with numpy --with opencv-python-headless --with pillow python ../engine/klang.py
import numpy as np,wave,subprocess,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from film import plan
D,S,C,w=plan(); SR=44100; N=int(D*SR); rng=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR
def tief(x,k): return np.convolve(x,np.ones(k)/k,'same')
def put(b,x,t):
    s=int(t*SR); x=x[max(0,-s):]; s=max(0,s); e=min(N,s+len(x)); b[s:e]+=x[:max(0,e-s)]
with wave.open('voice/full.wav') as v: r=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768.
f=lambda x,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
voice=np.zeros(N); put(voice,f(r,'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=4:attack=4:release=90:makeup=2.5').astype(float),0); voice/=np.abs(voice).max()
bed=np.zeros(N); t=np.arange(N)/SR; b=60/104; akk=[45,45,41,43]
for k in range(int(D/b)+1):
    m=akk[(k//8)%4]; h=440*2**((m-69)/12); x=T(.5); put(bed,.55*np.sin(2*np.pi*h*x)*np.exp(-x*7)+.25*np.sin(2*np.pi*h*2*x)*np.exp(-x*10),k*b)
    x=T(.05); put(bed,.05*rng.standard_normal(len(x))*np.exp(-x*90),k*b+b/2)
for k in range(0,int(D/(8*b))+1):
    m=akk[k%4]; x=T(8*b); env=np.minimum(1,np.minimum(x/1.2,(8*b-x)/1.2)); put(bed,.07*env*sum(np.sin(2*np.pi*440*2**((m+z-69)/12)*x*(1+e)) for z in (12,15,19) for e in (0,.004)),k*8*b)
meer=tief(rng.standard_normal(N),9)*(.55+.45*np.sin(2*np.pi*t/5.5))*.16
fx=np.zeros(N)
def wisch(a,v=.3): x=T(.32); n=rng.standard_normal(len(x)); n=n-tief(n,30); put(fx,v*n*np.sin(np.pi*x/.32)**3,a-.2)
def bumm(a,v=1.): x=T(2.2); p=2*np.pi*np.cumsum(120*np.exp(-x*6)+34)/SR; put(fx,v*(1.1*np.sin(p)*np.exp(-x*2.4)+2.6*tief(rng.standard_normal(len(x)),40)*np.exp(-x*2.2)+.5*tief(rng.standard_normal(len(x)),4)*np.exp(-x*9)),a)
def steig(a,d=2.2): x=T(d); n=rng.standard_normal(len(x)); put(fx,.35*(n-tief(n,12))*(x/d)**3+.12*np.sin(2*np.pi*np.cumsum(120+700*(x/d)**2)/SR)*(x/d)**2,a-d)
def stoss(a,v=.5): x=T(.5); put(fx,v*np.sin(2*np.pi*np.cumsum(110*np.exp(-x*14)+42)/SR)*np.exp(-x*8),a)
def pling(a): x=T(.6); [put(fx,.16*np.sin(2*np.pi*h*x)*np.exp(-x*8),a+i*.08) for i,h in enumerate((1319,1760))]
for i,z in enumerate(S):
    if i: wisch(z['t'])
    if z.get('knall'): bumm(z['t'],1.2 if z.get('blitz') else .8); 
    elif z.get('kamera')=='schock': stoss(z['t'],.8)
    if z.get('blitz'): steig(z['t'])
    if z.get('folgen'): pling(z['t']+.95)
    for q in range(min(6,z.get('regen',0))): x=T(.18); put(fx,.22*tief(rng.standard_normal(len(x)),25)*np.exp(-x*22)*4,z['t']+.25+q*(z['e']-z['t'])/7)
stoss(0,1.)
duck=1-.5*np.clip(tief(np.abs(voice),6000)/.06,0,1); aus=np.clip((N-np.arange(N))/(.35*SR),0,1)
mix=np.tanh(voice*.95+(bed*.22+meer*.5)*duck*aus+fx*.42*aus)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
def lufs(p,af=''): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'; g=0
for _ in range(4): g+=-12-lufs('voice/mix_raw.wav',L(g))
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2','assets/mix.wav'],check=True); print('mix ok',D,lufs('assets/mix.wav'))
