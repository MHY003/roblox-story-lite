# Geräusche und Endmischung für die 3D-Filme (ab `paket`): im Videoordner `from geraeusche import *`, Geräusche mit F(szene,versatz,klang,laut) setzen, dann fertig().
# Ohne Musik: der TikTok-Sound kommt erst beim Hochladen in der App dazu.
import numpy as np,wave,subprocess,json,os
P=json.load(open('roh/plan.json')); D=P['D']; S={s['n']:s for s in P['SCH']}; J=json.load(open('overlay.json')); W=P['W']; SR=44100; N=int(D*SR); rng=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR; pi=np.pi
def tief(x,k): return np.convolve(x,np.ones(k)/k,'same')
def r(d): return rng.standard_normal(int(d*SR))
def put(b,x,t,v=1.):
    s=int(t*SR); x=x[max(0,-s):]; s=max(0,s); e=min(N,s+len(x)); b[s:e]+=v*x[:max(0,e-s)]
def sw(f0,f1,d,k=1.): x=T(d); return np.sin(2*pi*np.cumsum(f0*(f1/f0)**((x/d)**k))/SR)
with wave.open('voice/full.wav') as v: q=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768.
f=lambda x,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
voice=np.zeros(N); put(voice,f(q,'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=4:attack=4:release=90:makeup=2.5').astype(float),0); voice/=np.abs(voice).max()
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
B_=lambda s,w,n:wz(s,w)-S[n]['t']
hz=lambda m:440*2**((m-69)/12)
def schritte(n,f=4.6,v=.38,h=140): [F(n,i/f,bumm(.11,h),v) for i in range(int(d(n)*f))]
def fertig(aus_='assets/mix.wav',abstand=15.,spitze=10.):   # Geräusche: im Mittel so viele dB unter der Stimme, Spitzen höchstens 'spitze' dB darunter; weichen beim Sprechen zusätzlich aus
    global fx
    def huell(x,ms): k=max(1,int(ms*SR/1000)); c=np.cumsum(np.concatenate([[0],x**2])); i=np.arange(len(x)); a=np.maximum(0,i-k//2); b=np.minimum(len(x),i+k//2+1); return np.sqrt((c[b]-c[a])/(b-a))
    sp=huell(voice,120); an=sp>.15*np.percentile(sp,95); vr=np.sqrt(np.mean(voice[an]**2)); ziel=vr*10**(-abstand/20); mx=vr*10**(-spitze/20); e=huell(fx,40); g=ziel/np.maximum(np.sqrt(np.mean(fx[e>1e-3]**2)),1e-6); fx=fx*g; e=e*g
    fx=fx*np.minimum(1,mx/np.maximum(e,1e-9))*(1-.35*np.minimum(1,sp/vr)); fx=np.tanh(fx/(mx*3))*mx*3; L_=lambda x:20*np.log10(max(x,1e-9)); print('Geräusche unter Stimme: Mittel',round(L_(vr)-L_(np.sqrt(np.mean(fx[e>1e-3]**2))),1),'dB, lauteste 40 ms',round(L_(vr)-L_(huell(fx,40).max()),1),'dB')
    aus=np.clip((N-np.arange(N))/(.3*SR),0,1); mix=np.tanh(voice*.95+fx*aus)
    with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
    def lufs(p,af=''): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
    L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'; g=0
    for _ in range(4): g+=-12-lufs('voice/mix_raw.wav',L(g))
    subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2',aus_],check=True); print('mix ok',D,lufs(aus_))
