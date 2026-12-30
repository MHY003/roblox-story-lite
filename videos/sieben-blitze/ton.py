# Ton: Banjo-Country, Donner, Geräusche passend zu jeder Szene -> assets/mix.wav (-12 LUFS)
import numpy as np,wave,subprocess,json
P=json.load(open('roh/plan.json')); D=P['D']; S={s['n']:s for s in P['SCH']}; J=json.load(open('overlay.json')); W=P['W']; SR=44100; N=int(D*SR); rng=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR; pi=np.pi
def tief(x,k): return np.convolve(x,np.ones(k)/k,'same')
def r(d): return rng.standard_normal(int(d*SR))
def put(b,x,t,v=1.):
    s=int(t*SR); x=x[max(0,-s):]; s=max(0,s); e=min(N,s+len(x)); b[s:e]+=v*x[:max(0,e-s)]
def sw(f0,f1,d,k=1.): x=T(d); return np.sin(2*pi*np.cumsum(f0*(f1/f0)**((x/d)**k))/SR)
with wave.open('voice/full.wav') as v: q=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768.
f=lambda x,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
voice=np.zeros(N); put(voice,f(q,'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=4:attack=4:release=90:makeup=2.5').astype(float),0); voice/=np.abs(voice).max()
# Musik: flotter Banjo-Country mit Bass, Schlagzeug-Wischen und Mundharmonika
bed=np.zeros(N); b=60/138; hz=lambda m:440*2**((m-69)/12)
def zupf(h,d=.45,s=.996):   # gezupfte Saite
    n=int(SR/h); y=rng.uniform(-1,1,n); m=int(d*SR); o=np.empty(m+n); o[:n]=y-tief(y,3)*.3
    for a in range(n,m+n,n-1): e=min(m+n,a+n-1); q=o[a-n:e-n+1]; o[a:e]=s*.5*(q[:-1]+q[1:])[:e-a]
    return o[:m]*np.minimum(1,(d-T(d)[:m])*30)
ak=[(43,55,59,62,67),(43,55,59,62,67),(48,55,60,64,67),(43,55,59,62,67),(50,54,57,62,66),(48,55,60,64,67),(43,55,59,62,67),(50,54,57,62,66)]; roll=[2,3,4,1,3,4,2,4]; Zc={}
def zz(m):
    if m not in Zc: Zc[m]=zupf(hz(m))
    return Zc[m]
for i in range(int(D/(b/2))+1):
    A=ak[i//8%8]; put(bed,zz(A[roll[i%8]]+(12 if roll[i%8]<2 else 0)),i*b/2,.30)
    if i%4==0: x=T(.4); h=hz(A[0] if i%8==0 else A[0]-5); put(bed,(np.sin(2*pi*h*x)+.5*np.sin(4*pi*h*x)*np.exp(-x*8))*np.exp(-x*6)*np.minimum(1,x*250),i*b/2,.6)
    if i%4==2: n=r(.1); put(bed,(n-tief(n,8))*np.exp(-T(.1)*32),i*b/2,.16); [put(bed,zz(q),i*b/2,.12) for q in A[2:]]
har=[(0,74,1.5),(2,71,1),(3,74,1),(4,76,2),(6,74,2),(8,74,1.5),(10,78,1),(11,74,1),(12,72,1.5),(14,71,1),(15,69,1)]
for c in range(int(D/(32*b))+1):
    for a,m,l_ in har: x=T(l_*b); w=2*pi*np.cumsum(hz(m)*(1+.007*np.sin(2*pi*5*x)))/SR; put(bed,(np.sin(w)+.5*np.sin(2*w)+.4*np.sin(3*w)+.2*np.sin(5*w))*np.minimum(1,np.minimum(x*25,(l_*b-x)*12)),(c*32+16+a)*b,.05)
fx=np.zeros(N); F=lambda n,u,x,v=1.: put(fx,x,S[n]['t']+u,v)
def wisch(): x=T(.26); n=r(.26); return (n-tief(n,30))*np.sin(pi*x/.26)**3
def bumm(d=1.2,h=95): x=T(d); return np.sin(2*pi*np.cumsum(h*np.exp(-x*9)+36)/SR)*np.exp(-x*5)*1.1+2.2*tief(r(d),30)*np.exp(-x*7)
def klirr(m=1): x=T(.5); return sum(np.sin(2*pi*h*m*x)*np.exp(-x*(9+i*3)) for i,h in enumerate((2093,3150,4870)))/3
def scherb(): return sum(np.pad(klirr(1+.5*rng.random()),(int(k*.028*SR),int((9-k)*.028*SR)))[:int(.75*SR)] for k in range(9))/3
def platsch(d=.9): x=T(d); n=r(d); return (tief(n,5)-tief(n,60))*np.minimum(1,x*30)*np.exp(-x*4)*1.6
def blub(d,g=1): 
    o=np.zeros(int(d*SR))
    for _ in range(int(d*14)): x=T(.07); y=np.sin(2*pi*np.cumsum(rng.uniform(250,500)*g*(1+x*9))/SR)*np.sin(pi*x/.07); a=rng.integers(0,max(1,len(o)-len(x))); o[a:a+len(x)]+=y*.5
    return o
def hupe(d=.45): x=T(d); return np.tanh(2*sum(np.sign(np.sin(2*pi*h*x))*.3 for h in(311,392)))*np.minimum(1,np.minimum(x,d-x)*60)*.5
def motor(d,a=60,e=110): x=T(d); w=2*pi*np.cumsum(np.linspace(a,e,len(x)))/SR; return np.tanh(np.sin(w)+.6*np.sin(2*w+1)+.5*np.sin(.5*w))*(.7+.3*np.sin(w/2))
def quietsch(d=.4): x=T(d); return np.sin(2*pi*np.cumsum(1900+250*np.sin(2*pi*31*x)-600*x/d)/SR)*np.sin(pi*x/d)*.5
def biss(): return sum(np.pad((lambda n:n-tief(n,8))(r(.05))*np.exp(-T(.05)*70),(int(k*.03*SR),int((3-k)*.03*SR))) for k in range(4))
def plopp(h=420): x=T(.12); return np.sin(2*pi*np.cumsum(h+2600*x)/SR)*np.exp(-x*22)
def pling(): x=T(.7); return sum(np.pad(np.sin(2*pi*h*x)*np.exp(-x*7),(int(i*.08*SR),int((1-i)*.08*SR))) for i,h in enumerate((1319,1760)))*.5
for i,s in enumerate(P['SCH']):
    if i: put(fx,wisch(),s['t']-.16,.22)
d=lambda n:S[n]['e']-S[n]['t']
def donner(d=1.9): x=T(d); n=r(d); return 3.2*tief(n,70)*np.exp(-x*2.6)*(1+.6*np.sin(2*pi*3.1*x))+1.2*(n-tief(n,8))*np.exp(-x*32)
def zisch(d=.35): x=T(d); return (np.tanh(5*np.sin(2*pi*55*x)+4*np.sin(2*pi*110*x+1))*.5+.5*(lambda n:n-tief(n,4))(r(d)))*(.55+.45*np.sign(np.sin(2*pi*23*x)))*np.minimum(1,(d-x)*12)
def feuer(d): n=r(d); k=(rng.random(len(n))>.9993)*rng.uniform(.4,1,len(n)); return tief(n,60)*1.6*np.minimum(1,T(d)*6)*np.minimum(1,(d-T(d))*8)+np.convolve(k,np.exp(-T(.012)*400)*rng.choice([-1,1],int(.012*SR)),'same')*.9
def regen(d): n=r(d); return (tief(n,3)-tief(n,25))*np.minimum(1,T(d)*5)*np.minimum(1,(d-T(d))*5)
wz=lambda s,w:W[s-1][w][1]
BL=[.32,1.02,1.72,S['turm']['t']+.12,S['bein']['t']+.1,wz(4,7)-.05,wz(5,5)-.42,wz(6,6)-.42,wz(9,10)-.45,wz(10,7)+.12,wz(11,4)+.05,wz(15,6)+.25]
BL=[x for i,x in enumerate(BL) if i>2 or x<S['treffer']['e']-.45]
for x in BL: put(fx,donner(),x,1.15); put(fx,zisch(),x+.03,.5); put(fx,bumm(.7,120),x,.9); put(fx,sw(500,1500,.4),x+.4,.12)
x=wz(14,3)-.1; put(fx,donner(),x,.8)
for n in 'treffer turm flucht bein truck jagd jagd2 renn'.split(): F(n,0,regen(d(n)),.22)
for n in 'turm flucht haare schulter'.split(): F(n,0,feuer(d(n)),.5)
F('loesch',0,feuer(.7),.5); F('loesch',.55,platsch(1.),1.); y=r(1.); F('loesch',.7,(y-tief(y,5))*np.minimum(1,T(1.)*12)*np.exp(-T(1.)*3.2),.35)
F('russ',.3,(lambda n:tief(n,6)-tief(n,50))(r(.3))*np.sin(pi*T(.3)/.3)**2,1.); F('russ',.75,plopp(500),.4)
F('schild',.4,sw(700,300,.4),.15); F('vorstell',.35,plopp(650),.35)
[F('flucht',i/4.4,bumm(.12,130),.45) for i in range(int(d('flucht')*4.4))]; [F('renn',i/5.4,bumm(.12,130),.45) for i in range(4)]; [F('haare',i/5.6,bumm(.12,150),.4) for i in range(int(d('haare')*5.6))]
[F('bein',.55+i*.38,plopp(260),.35) for i in range(2)]
for n,a,e in(('truck',70,95),('brauen',60,55),('jagd',100,150),('jagd2',120,160)): F(n,0,motor(d(n),a,e),.26)
F('jagd',0,quietsch(.35),.3); [F('brauen',.3+.12*i,sw(900,350,.35),.16) for i in(0,1)]
F('garten',0,(lambda n:tief(n,3)-tief(n,12))(r(max(.3,BL[-6]-S['garten']['t'] if len(BL)>6 else 1))),.12); [F('garten',.2+.33*i,sw(2300+300*(i%2),2900,.09)*np.sin(pi*T(.09)/.09),.13) for i in range(4)]
[F('schulter',.1+i/4.5,plopp(180),.4) for i in range(5)]; F('haus',.35,blub(.6,.8),.4)
F('kanister',.35,bumm(.3,160),.4); F('kanister',.5,blub(1.2,.8),.35); F('kanister',1.3,pling(),.35)
F('folgen1',1.15,pling(),.5); F('folgen1',.4,sw(70,130,d('folgen1')-.5)*np.linspace(0,1,int((d('folgen1')-.5)*SR))**2,.35)
[F('spazier',.1+a,np.sin(2*pi*np.cumsum(h*(1+.01*np.sin(2*pi*6*T(l_))))/SR)*np.sin(pi*T(l_)/l_)**.5,.12) for a,h,l_ in((0,1175,.2),(.24,1318,.2),(.48,1568,.35),(.9,1318,.2),(1.14,1568,.4))]
F('angeln',.1,blub(.5,.6),.3); F('angeln',d('angeln')-.6,sum(np.pad(sw(1800+300*i,2400,.1)*np.sin(pi*T(.1)/.1),(int(i*.13*SR),int((3-i)*.13*SR))) for i in range(4)),.13)
x=T(1.1); w=2*pi*np.cumsum(85+25*np.sin(pi*x/1.1)+rng.normal(0,14,len(x)))/SR; F('baer',.55,np.tanh(2.5*(np.sin(w)+.7*np.sin(2*w)+.5*np.sin(3*w)))*np.sin(pi*x/1.1)**.6*(.75+.25*np.sin(2*pi*27*x)),.55); F('baer',.75,platsch(.4),.4)
Ta=min(max(.45,wz(13,5)-S['ast']['t']),d('ast')-.5); F('ast',Ta-.14,wisch(),.5); F('ast',Ta,bumm(.5,210),1.4); F('ast',Ta,plopp(330),.8); F('ast',Ta+.1,pling(),.3)
Tt=max(.4,wz(13,10)-S['tafel']['t']+.15); [F('tafel',.05+i*(Tt-.35)/21,(lambda n:n-tief(n,5))(r(.045))*np.sin(pi*T(.045)/.045),.35) for i in range(21)]; F('tafel',Tt,pling(),.55)
[F('rekord',i*.09,sum(np.sin(2*pi*h*q*T(.5)) for q in(1,2,3))*np.exp(-T(.5)*5),.14) for i,h in enumerate((523,659,784,1047))]; y=r(1.); F('rekord',.1,(tief(y,4)-tief(y,40))*np.sin(pi*T(1.))*.8,.5)
F('chef',max(.3,wz(14,4)-S['chef']['t']),sw(300,1500,.35),.25); [F('chef',wz(14,4)-S['chef']['t']+i/6,bumm(.1,140),.4) for i in range(6)]
F('folgen2',1.15,pling(),.5)
for i,j in J['ueberlebt']: put(fx,bumm(.4,160),W[i-1][j][1]+.2,.45); put(fx,pling(),W[i-1][j][1]+.24,.35)
for i,_ in J['versuche']: put(fx,plopp(300),W[i-1][0][1]-.05,.5)
duck=1-.45*np.clip(tief(np.abs(voice),6000)/.06,0,1); aus=np.clip((N-np.arange(N))/(.4*SR),0,1); still=1
mix=np.tanh(voice*.95+bed*.34*duck*aus*still+np.tanh(fx)*.40*aus)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
def lufs(p,af=''): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'; g=0
for _ in range(4): g+=-12-lufs('voice/mix_raw.wav',L(g))
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2','assets/mix.wav'],check=True); print('mix ok',D,lufs('assets/mix.wav'))
