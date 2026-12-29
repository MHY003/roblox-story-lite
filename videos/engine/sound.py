# Musik + weiche Effekte (alles selbst erzeugt) + Stimme -> assets/mix.wav, -11.5 LUFS.  uv run -q --with numpy python ../engine/sound.py
import os,json,subprocess,wave,numpy as np
SR=44100; P=json.load(open('assets/plan.json')); D=P['duration']; N=int(D*SR); Sc=P['scenes']
rng=np.random.default_rng(3)
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def put(b,x,t):
    s=int(t*SR); x=np.array(x,float); a=min(len(x)//4,int(.004*SR)); r=min(len(x)//3,int(.03*SR)); x[:a]*=np.linspace(0,1,a); x[-r:]*=np.linspace(1,0,r)**2
    if s<0: x=x[-s:]; s=0
    e=min(N,s+len(x)); 
    if e>s: b[s:e]+=x[:e-s]
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def pizz(m,v,d=.4): t=T(d); f=hz(m); return v*sum(np.sin(2*np.pi*f*k*t)/k**1.5*np.exp(-t*(9+4*k)) for k in range(1,6))
def bass(m,v,d=.45): t=T(d); f=hz(m); return v*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*5)
def bell(m,v,d=.7): t=T(d); f=hz(m); return v*(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*5)
def slide(a,b,d,v,k=8): t=T(d); f=a+(b-a)*t/d; return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
voice=np.zeros(N); full=os.path.exists('voice/full.wav')
if full: put(voice,rd('voice/full.wav'),0)
else:
  for i,s in enumerate(Sc): put(voice,rd(f'voice/{i+1:02d}.wav'),s['t0'])
# Stimme nach vorn: Sätze gleich laut, verdichtet, mehr Präsenz
for z in Sc:
    a,b_=int(z['t0']*SR),min(N,int((z['t0']+z['d'])*SR)); y=voice[a:b_]; l=np.abs(y)>.02
    if l.any(): voice[a:b_]=y*min(6,.16/np.sqrt(np.mean(y[l]**2)))
f=lambda x,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
voice=np.resize(f(voice,'highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=4:attack=4:release=90:makeup=2.5'),N).astype(float)
mus=np.zeros(N); b=60/118; bar=4*b
low=[(45,[57,60,64]),(45,[57,60,64]),(50,[57,62,65]),(40,[56,59,64])]     # a-Moll: schleichend
hi=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]      # C-Dur: Triumph ab Szene 16
mel=[69,None,72,71,69,None,64,None,69,72,76,None,74,71,68,None]; melH=[76,79,84,79,74,79,83,79,76,81,84,81,77,81,84,88]
win=Sc[P['win']-1]['t0']; tens=tuple(Sc[k-1]['t0'] for k in P['tense'])
for k in range(int(D/bar)+1):
    t0=k*bar; W=t0>=win-b; r,c=(hi if W else low)[k%4]; q=tens[0]-b<=t0<tens[1]
    for j,m in enumerate([r,r+7,r,r+7] if not W else [r,r+7,r+12,r+7]): put(mus,bass(m-12 if r>47 else m,.5),t0+j*b)
    for j in range(8):
        if j%2 or q or W: put(mus,pizz(c[j%3]+(12 if W else 0),.2),t0+j*b/2)
    for j in range(4):
        m=(melH if W else mel)[(k%4)*4+j]
        if m and not q: put(mus,(bell if W else pizz)(m+(0 if W else 12),.17),t0+j*b)
env=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); mus=mus/np.abs(mus).max()*.24*(1-.62*np.clip(env/.05,0,1))
mus*=np.clip(np.arange(N)/(.15*SR),0,1)*np.clip((N-np.arange(N))/(.9*SR),0,1)
fx=np.zeros(N); pop=lambda t,f=700,v=.22:put(fx,slide(f,f*1.7,.09,v,18),t); bonk=lambda t,v=.4:put(fx,slide(300,130,.25,v,12),t)
ding=lambda t:(put(fx,bell(88,.18),t),put(fx,bell(93,.18),t+.09))
def coins(t,n=9): [put(fx,bell(86+k%4,.06,.2),t+k*.08) for k in range(n)]
def rise(t): [put(fx,bell(m,.15),t+k*.09) for k,m in enumerate((72,76,79,84,88))]
def ticks(t,n=10): [put(fx,bell(96 if k%2 else 91,.05,.1),t+k*.2) for k in range(n)]
def whee(t): put(fx,slide(260,760,.7,.16,2.5),t)
def rumble(t): put(fx,slide(70,95,1.4,.3,1.2),t)
def bumm(t):  # Explosion: tiefer Schlag + dumpfes Rauschen
    n=np.convolve(rng.standard_normal(int(1.8*SR)),np.ones(60)/60,'same'); x=T(1.8)
    put(fx,1.6*n*np.exp(-x*2.6)*3+slide(110,34,1.8,.9,2.6)[:len(x)],t)
F=dict(pop=pop,bonk=bonk,ding=ding,coins=coins,rise=rise,ticks=ticks,whee=whee,rumble=rumble,bumm=bumm)
for kind,s,k,*o in P['fx']:
    z=Sc[s-1]; j=k if isinstance(k,int) else next(i for i,x in enumerate(z['k']) if x.startswith(k))
    F[kind](z['w'][j]+(o[0] if o else 0))
mix=np.tanh((voice/np.abs(voice).max()*.9+mus+fx*.42)*1.05)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
def lufs(p,af): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
Z=-11.5; g=Z-lufs('voice/mix_raw.wav','')   # Ziel-Lautheit; Limiter fängt Spitzen ab
L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'
for _ in range(3): g+=Z-lufs('voice/mix_raw.wav',L(g))
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2','assets/mix.wav'],check=True); print('mix ok',D,'LUFS',lufs('assets/mix.wav',''))
