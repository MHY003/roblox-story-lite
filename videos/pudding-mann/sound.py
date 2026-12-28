# Musik + weiche Effekte (alles selbst erzeugt) + Stimme -> assets/mix.wav, -14 LUFS.  uv run -q --with numpy python sound.py
import json,subprocess,wave,numpy as np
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
voice=np.zeros(N)
for i,s in enumerate(Sc): put(voice,rd(f'voice/{i+1:02d}.wav'),s['t0'])
mus=np.zeros(N); b=60/118; bar=4*b
low=[(45,[57,60,64]),(45,[57,60,64]),(50,[57,62,65]),(40,[56,59,64])]     # a-Moll: schleichend
hi=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]      # C-Dur: Triumph ab Szene 16
mel=[69,None,72,71,69,None,64,None,69,72,76,None,74,71,68,None]; melH=[76,79,84,79,74,79,83,79,76,81,84,81,77,81,84,88]
win=Sc[15]['t0']; tens=(Sc[10]['t0'],Sc[12]['t0'])
for k in range(int(D/bar)+1):
    t0=k*bar; W=t0>=win-b; r,c=(hi if W else low)[k%4]; q=tens[0]-b<=t0<tens[1]
    for j,m in enumerate([r,r+7,r,r+7] if not W else [r,r+7,r+12,r+7]): put(mus,bass(m-12 if r>47 else m,.5),t0+j*b)
    for j in range(8):
        if j%2 or q or W: put(mus,pizz(c[j%3]+(12 if W else 0),.2),t0+j*b/2)
    for j in range(4):
        m=(melH if W else mel)[(k%4)*4+j]
        if m and not q: put(mus,(bell if W else pizz)(m+(0 if W else 12),.17),t0+j*b)
env=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); mus=mus/np.abs(mus).max()*.26*(1-.5*np.clip(env/.05,0,1))
mus*=np.clip(np.arange(N)/(.15*SR),0,1)*np.clip((N-np.arange(N))/(.9*SR),0,1)
fx=np.zeros(N); pop=lambda t,f=700,v=.22:put(fx,slide(f,f*1.7,.09,v,18),t); bonk=lambda t,v=.4:put(fx,slide(300,130,.25,v,12),t)
ding=lambda t:(put(fx,bell(88,.18),t),put(fx,bell(93,.18),t+.09))
w=lambda s,k:Sc[s-1]['w'][k]; t=lambda s:Sc[s-1]['t0']; d=lambda s:Sc[s-1]['d']
for k in range(10): pop(t(1)+.3+k*.16,420+k*35,.16)
bonk(w(2,5)); pop(w(3,7),500)
for k in range(10): pop(t(4)+.12+k*.11,500+k*45,.15)
bonk(w(5,6)+.1); ding(w(5,6)+.2); ding(w(6,8)); ding(w(7,9)+.1)
for k in range(15): pop(w(8,7)+.05+k*.05,900-k*30,.12)
for k in range(19): put(fx,slide(230,120,.16,.2,16),t(9)+.33+k*(d(9)-1)/22)
pop(w(10,5),520); bonk(w(10,8)+.1,.25)
for k in range(int(d(11)/.25)): put(fx,bell(96 if k%2 else 91,.06,.12),t(11)+k*.25)
for k in range(11): pop(t(12)+.15+k*.18,800+(k%3)*120,.1)
pop(w(13,5),600); pop(w(13,9),760); ding(w(13,12))
bonk(w(14,9)+.1); [put(fx,bell(90+k%4,.07,.3),w(14,5)+k*.09) for k in range(9)]
[put(fx,bell(84+k%3,.05,.1),w(15,3)+k*.07) for k in range(12)]; ding(w(15,6)+.2)
[put(fx,bell(m,.16),w(16,3)+k*.09) for k,m in enumerate((72,76,79,84,88))]
[bonk(t(17)+.35+k*(d(17)-1)/4,.2) for k in range(4)]; bonk(w(18,2)+.2); pop(w(19,1)-.05,450)
bonk(w(20,5)+.35,.3); ding(w(20,5)+.5)
mix=np.tanh((voice/np.abs(voice).max()*.9+mus+fx*.55)*1.05)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2','assets/mix.wav'],check=True); print('mix ok',D)
