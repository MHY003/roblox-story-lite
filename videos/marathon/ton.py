# Ton: Ragtime, Motor, Publikum, Geräusche passend zu jeder Szene -> assets/mix.wav (-12 LUFS)  (MUSIK=0: nur Stimme + Geräusche -> assets/mix_ohne.wav)
import numpy as np,wave,subprocess,json,os
MU=float(os.environ.get('MUSIK',1)); AUS='assets/mix.wav' if MU else 'assets/mix_ohne.wav'
P=json.load(open('roh/plan.json')); D=P['D']; S={s['n']:s for s in P['SCH']}; J=json.load(open('overlay.json')); W=P['W']; SR=44100; N=int(D*SR); rng=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR; pi=np.pi
def tief(x,k): return np.convolve(x,np.ones(k)/k,'same')
def r(d): return rng.standard_normal(int(d*SR))
def put(b,x,t,v=1.):
    s=int(t*SR); x=x[max(0,-s):]; s=max(0,s); e=min(N,s+len(x)); b[s:e]+=v*x[:max(0,e-s)]
def sw(f0,f1,d,k=1.): x=T(d); return np.sin(2*pi*np.cumsum(f0*(f1/f0)**((x/d)**k))/SR)
with wave.open('voice/full.wav') as v: q=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768.
f=lambda x,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
voice=np.zeros(N); put(voice,f(q,'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=4:attack=4:release=90:makeup=2.5').astype(float),0); voice/=np.abs(voice).max()
# Musik: flotter Ragtime (eigene Melodie) mit Klavier, Tuba und Besen, passend zu 1904
bed=np.zeros(N); b=60/132; hz=lambda m:440*2**((m-69)/12); Zc={}
def kl(m,d=.5):   # leicht verstimmtes Saloon-Klavier
    if (m,d) not in Zc:
        x=T(d); Zc[m,d]=sum(np.sin(2*pi*hz(m)*q*k*(1+.0004*k*k)*x)*g*np.exp(-x*(5+2.2*k)) for q in(1,1.0045) for k,g in((1,1),(2,.55),(3,.35),(4,.2),(6,.1)))*np.minimum(1,x*400)*np.minimum(1,(d-x)*30)*.5
    return Zc[m,d]
ak=[(48,(64,67,72)),(48,(64,67,72)),(43,(62,65,71)),(48,(64,67,72)),(45,(61,67,69)),(50,(62,65,69)),(43,(59,65,67)),(48,(64,67,72))]
mel=[(0,76),(1,79),(3,76),(4,79),(6,84),(7,79),(8,76),(9,79),(11,76),(12,74),(14,72),(16,74),(17,77),(19,74),(20,77),(22,83),(23,77),(24,76),(25,79),(27,84),(28,79),(30,76),(32,73),(33,76),(35,81),(36,79),(38,76),(40,77),(41,81),(43,77),(44,74),(46,72),(48,71),(49,74),(51,79),(52,77),(54,74),(56,72),(57,76),(59,79),(60,84)]
for i in range(int(D/(b/2))+1):
    B,A=ak[i//8%8]; z=i%8
    if z%4==0: x=T(.42); h=hz((B if z==0 else B-5)); put(bed,np.tanh(1.6*(np.sin(2*pi*h*x)+.5*np.sin(4*pi*h*x)+.25*np.sin(6*pi*h*x)))*np.exp(-x*5)*np.minimum(1,x*90),i*b/2,.42)
    if z%4==2: [put(bed,kl(q,.28),i*b/2,.15) for q in A]; n=r(.09); put(bed,(n-tief(n,6))*np.exp(-T(.09)*36),i*b/2,.12)
for c in range(int(D/(32*b))+1):
    for a,m in mel: put(bed,kl(m),(c*64+a)*b/2,.26); put(bed,kl(m-12),(c*64+a)*b/2,.11)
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
wz=lambda s,w:W[s-1][w][1]
def husten(): x=T(.22); n=r(.22); return (tief(n,7)-tief(n,60))*np.exp(-x*16)*np.minimum(1,x*120)*2.2
def peng(): x=T(1.1); n=r(1.1); return 2.6*tief(n,22)*np.exp(-x*6)+1.4*n*np.exp(-x*28)
def volk(d,h=1.): 
    n=r(d); x=T(d); y=sum(np.sin(2*pi*np.cumsum(f_*(1+.05*np.sin(2*pi*(3+f_%2)*x+f_)))/SR) for f_ in(420,510,633,780,905)); return ((tief(n,4)-tief(n,22))*1.3+.10*y)*np.minimum(1,np.minimum(x*8,(d-x)*5))*(.8+.2*np.sin(2*pi*5.3*x))*h
def wind(d): n=r(d); x=T(d); return (tief(n,9)-tief(n,90))*np.sin(pi*x/d)**.7*1.8
def schnarch(): x=T(.8); return np.tanh(2*np.sin(2*pi*np.cumsum(62+14*np.sin(pi*x/.8))/SR)*(1+.7*np.sin(2*pi*31*x)))*np.sin(pi*x/.8)**1.4+.25*(lambda n:tief(n,4)-tief(n,20))(r(.8))*np.sin(pi*x/.8)**2
def quiek(): x=T(.16); return np.sin(2*pi*np.cumsum(2300+900*np.sin(pi*x/.16))/SR)*np.sin(pi*x/.16)
def frech(): return sum(np.pad(plopp(h),(int(i*.09*SR),int((2-i)*.09*SR))) for i,h in enumerate((400,520,680)))
def traurig(): return sum(np.pad((lambda x:np.tanh(2*np.sin(2*pi*hz(m)*(1-.03*x)*x+.25*np.sin(2*pi*6*x)))*np.minimum(1,np.minimum(x*30,(l-x)*20)))(T(l)),(int(o*SR),int((1.3-o-l)*SR)))[:int(1.29*SR)] for m,o,l in((58,0,.28),(57,.3,.28),(56,.6,.68)))*.5
def schritte(n,f=4.6,v=.38,h=140): [F(n,i/f,bumm(.11,h),v) for i in range(int(d(n)*f))]
B_=lambda s,w,n:wz(s,w)-S[n]['t']
for n,a,e in(('ueberhol',62,88),('staub',70,130),('idee',55,75),('peng',70,95)): F(n,0,motor(d(n),a,e)[:int((d(n) if n!='peng' else B_(7,9,'peng'))*SR)],.26)
F('ueberhol',.25,hupe(.16),.3); F('ueberhol',.48,hupe(.3),.3)
F('fast',B_(1,7,'fast')-.12,sw(500,1700,.3),.3); F('fast',0,volk(d('fast')),.16)
F('roentgen',B_(2,6,'roentgen')-.05,sw(1600,90,.5),.3); F('roentgen',B_(2,6,'roentgen')-.05,bumm(1.3,110),.8); x=T(max(.4,S['roentgen']['e']-wz(2,6))); F('roentgen',B_(2,6,'roentgen'),np.sin(2*pi*(220+18*np.sin(2*pi*5*x))*x)*np.minimum(1,(x[-1]-x)*6)*.6,.22)
F('start',B_(3,3,'start')-.08,peng(),.9); [F('start',B_(3,3,'start')+i/9,bumm(.1,130),.3) for i in range(int((S['start']['e']-wz(3,3))*9))]
F('sonne',.05,sw(300,900,.35),.25); F('sonne',.3,sw(400,1500,.5),.16); F('sonne',.85,pling(),.4) if d('sonne')>1 else None
F('hitze',B_(4,5,'hitze'),wind(d('hitze')-B_(4,5,'hitze')),.5); F('staub',.1,wind(d('staub')-.1),1.); F('staub',.4,hupe(.25),.3)
[F('husten',.25+.4*i,husten(),.8) for i in range(int((d('husten')-.3)/.4))]; F('husten',0,wind(d('husten')),.35)
F('umfall',.5,bumm(.5,120),1.); F('umfall',.75,pling(),.25); [F('umfall',.4+i/6,bumm(.09,150),.3) for i in range(4)]
[F('krampf',.18+i/2.8,plopp(260),.35) for i in range(int(d('krampf')*2.8))]; F('idee',B_(6,7,'idee')-.02,pling(),.7); F('idee',.35,hupe(.2),.22)
Te=min(.75,B_(7,4,'einsteig')); F('einsteig',.2,sw(300,900,max(.2,Te-.2)),.25); F('einsteig',Te,bumm(.35,150),.8); F('einsteig',Te+.05,quietsch(.25),.2)
F('peng',B_(7,9,'peng')-.04,peng(),1.3); F('peng',B_(7,9,'peng')-.04,bumm(1.,90),1.1); F('peng',B_(7,9,'peng')+.2,scherb(),.3)
F('panne',.1,sw(700,200,.5),.2); F('panne',.1,(lambda n:n-tief(n,5))(r(d('panne')-.1))*.3,.3); schritte('weiter',5.2); schritte('erster',5.2,.3)
F('erster',B_(8,8,'erster'),volk(max(.4,S['jubel']['e']-wz(8,8))+.1),.55); F('erster',B_(8,8,'erster'),pling(),.5)
F('auf',max(0,B_(9,3,'auf')-.05),bumm(.6,170),.9); F('auf',max(0,B_(9,3,'auf')-.05),sw(1200,300,.35),.25); F('witz',B_(9,8,'witz')-.1,frech(),.5)
F('folgen1',1.15,pling(),.5); [F('folgen1',.9+i/3,plopp(220),.2) for i in range(int((d('folgen1')-1)*3))]
schritte('felix',5.); F('apfel',0,quietsch(.35),.3); F('apfel',B_(11,8,'apfel'),pling(),.5); [F('frisst',.05+i/4.2,biss(),.8) for i in range(int(d('frisst')*4.2))]
[F('bauch',.15+.35*i,blub(.35,.35),.7) for i in range(int(d('bauch')/.35))]; [F('schlaf',.15+i*1.1,schnarch(),.42) for i in range(int((d('schlaf')-.2)/1.1)+1)]
F('vierter',0,bumm(.3,150),.5); F('vierter',B_(13,3,'vierter')-.1,pling(),.5); F('vierter',.1,volk(d('vierter')-.1),.3); F('wiedas',.1,sw(350,800,.3),.25); F('wiedas',.5,sw(350,900,.35),.22)
T1=max(.9,B_(14,5,'umkipp')); [F('umkipp',.25+.3+(T1-.25)*k/17,plopp(300+rng.integers(0,200)),.4) for k in range(18)]; F('umkipp',T1+.35,bumm(.5,140),.7)
F('sieger',0,wind(d('sieger')),.5); [F('sieger',.2+i/2.2,bumm(.13,110),.4) for i in range(int(d('sieger')*2.2))]; F('bettel',.3,blub(.6,1.2),.3)
F('nein',B_(16,3,'nein')-.05,traurig(),.4); F('geheim',.25,sw(150,420,.6),.3); F('geheim',.7,klirr(.7),.3)
[(F('zutaten',max(.2,B_(17,j,'zutaten')-(.15 if j==1 else 0)),bumm(.35,170),1.),F('zutaten',max(.2,B_(17,j,'zutaten')-(.15 if j==1 else 0)),klirr(.8),.35)) for j in(1,2,4)]
Tr=B_(17,7,'ratte'); F('ratte',.15,quiek(),.25); F('ratte',.35,quiek(),.25); F('ratte',Tr-.02,bumm(1.2,80),1.2); F('ratte',Tr+.1,sw(2600,500,.3),.3); F('ratte',Tr+.38,plopp(220),.6)
x=T(d('hallu')); F('hallu',0,np.sin(2*pi*np.cumsum(500+260*np.sin(2*pi*2.3*x))/SR)*np.minimum(1,(x[-1]-x)*8),.25); [F('hallu',.1+.25*i,quiek(),.18) for i in range(int(d('hallu')*4)-1)]
schritte('getragen',4.4); F('getragen',.7*d('getragen'),volk(max(.5,d('getragen')*.3+d('gold'))),.45); F('gold',B_(18,9,'gold')-.05,pling(),.6)
F('undfred',.08,plopp(420),.5); schritte('boston',5.2,.28); Tb=min(d('boston')-.75,B_(19,7,'boston')); F('boston',Tb,volk(d('boston')-Tb+d('zufuss')),.45); F('boston',Tb,pling(),.4); [F('zufuss',.3+.28*i,plopp(260),.3) for i in range(3)]
[F('drei',B_(20,j,'drei')-.08,plopp(h),.55) for j,h in((4,300),(5,380),(6,470))]; [F('drei',B_(20,j,'drei')+.0,volk(.6),.25) for j in(4,5,6)]; F('folgen2',1.15,pling(),.5)
for a_,b_,x,k in J['fragen']:
    put(fx,frech(),wz(*a_)-.05,.4)
    if k: put(fx,pling() if k==1 else sw(400,130,.4),wz(*b_)+.1,.45)
duck=1-.45*np.clip(tief(np.abs(voice),6000)/.06,0,1); aus=np.clip((N-np.arange(N))/(.4*SR),0,1); still=1
mix=np.tanh(voice*.95+MU*bed*.46*duck*aus*still+np.tanh(fx)*.40*aus)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
def lufs(p,af=''): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'; g=0
for _ in range(4): g+=-12-lufs('voice/mix_raw.wav',L(g))
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2',AUS],check=True); print('mix ok',D,lufs(AUS))
