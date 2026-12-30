# Ton: schleichender 30er-Jahre-Swing, Geräusche passend zu jeder Szene -> assets/mix.wav (-12 LUFS)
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
# Musik: Kontrabass läuft, Besen swingt, gestopfte Trompete antwortet
bed=np.zeros(N); b=60/132; hz=lambda m:440*2**((m-69)/12)
bass=[[38,41,45,44],[43,46,45,41],[38,41,43,44],[45,43,40,37]]; mel=[(0,69,.5),(1.66,68,.3),(2,69,.6),(5,72,.4),(5.66,70,.3),(6,69,.8),(8,65,.5),(9.66,67,.3),(10,65,.6),(13,64,.35),(13.66,61,.3),(14,62,1.)]
for k in range(int(D/b)+1):
    h=hz(bass[k//4%4][k%4]); x=T(.42); put(bed,(np.sin(2*pi*h*x)+.5*np.sin(4*pi*h*x)*np.exp(-x*9)+.2*np.sin(6*pi*h*x)*np.exp(-x*14))*np.exp(-x*5.5)*np.minimum(1,x*250),k*b,.6)
    n=r(.12); n=n-tief(n,6); x=T(.12); put(bed,n*np.exp(-x*28),k*b,.05); 
    if k%2: put(bed,n*np.exp(-x*40),k*b+b*.66,.05); y=r(.09); put(bed,(y-tief(y,20))*np.exp(-T(.09)*38),k*b,.10)
    if k%4==1 or k%4==3: [put(bed,np.sin(2*pi*hz(z)*T(.12))*np.exp(-T(.12)*22),k*b+b*.66,.07) for z in((57,62,65) if k//4%4 in(0,2) else (58,62,67) if k//4%4==1 else (57,61,64))]
for c in range(int(D/(16*b))+1):
    for a,m,l in mel: x=T(l*b*1.6); h=hz(m)*(1+.006*np.sin(2*pi*5.5*x)); w=np.cumsum(h)/SR*2*pi; put(bed,(np.sin(w)+.6*np.sin(2*w)+.45*np.sin(3*w)+.25*np.sin(4*w))*np.minimum(1,x*40)*np.exp(-x*3.2),(c*16+a)*b,.07)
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
F('treffer',0,hupe(.28),.5); F('treffer',.0,quietsch(.3),.4); F('treffer',.13,bumm(),1.3); F('treffer',.16,scherb(),.5); F('treffer',.2,sw(300,1300,.7),.18)
F('lacher',.25,klirr(),.25); F('strasse',0,(lambda n:tief(n,40)*3*np.sin(pi*T(d('strasse'))/d('strasse')))(r(d('strasse'))),.35)
[F('bande',.15+i*.37,sw(150,110,.12)*np.exp(-T(.12)*9),.35) for i in range(int((d('bande')-.2)/.37))]
F('vertrag',.5,bumm(.7,130),1.); [F('vertrag',.8+i*.13,klirr(1.4),.10) for i in range(6)]
F('schnaps',.75,blub(d('schnaps')-1.1),.5); u=0
while u<d('trinkt')-.1: F('trinkt',u+.08,blub(.14,.7),.5); F('trinkt',u+.28,klirr(.8+.5*u/d('trinkt')),.22); u+=.336
F('frost',.8,blub(d('frost')-1.,1.3),.6); F('nocheins',.02,blub(.4,.7),.7); F('nocheins',.5,sw(200,900,.35),.25); F('nocheins',.55,klirr(.7),.3); F('nocheins',.95,blub(.8,1.6),.45)
[F('gift',.3+i*.2,(lambda n:n-tief(n,5))(r(.07))*np.sin(pi*T(.07)/.07),.35) for i in range(int((d('gift')-.3)/.2))]
[F('nichts',a,plopp(700),.4) for a in(.36,.61)]
[F('brot',.25+.16*i,platsch(.3),.45) for i in range(4)]; [F('brot',1.35+.09*i,klirr(1.7),.22) for i in range(9)]; F('brot',d('brot')-.4,bumm(.4,140),.5)
[F('biss',(i+.32)*max(.7,d('biss')-.35)/3,biss(),1.) for i in range(3)]
F('schnee',.9,sw(700,180,.5),.2); F('schnee',1.45,bumm(.8,80),.8); F('eimer',.32,platsch(1.1),1.); [F('eimer',.9+i*.05,klirr(1.9),.14) for i in range(9)]
F('tuer',0,np.sin(2*pi*np.cumsum(300+90*np.sin(2*pi*9*T(.5))+200*T(.5))/SR)*np.sin(pi*T(.5)/.5)**2,.2); F('tuer',.05,tief(r(1.6),30)*2.5*np.sin(pi*T(1.6)/1.6),.5); F('tuer',.95,scherb(),.55)
F('folgen1',.2,motor(d('folgen1')-.2,45,120)*np.linspace(0,1,int((d('folgen1')-.2)*SR))**2,.4); F('folgen1',1.15,pling(),.5); F('folgen1',d('folgen1')-.5,hupe(.4),.35)
F('fahrer',0,motor(d('fahrer'),85,150),.38); F('fahrer',.1,hupe(.25),.35); F('fahrer',.45,hupe(.3),.35)
F('rums',0,quietsch(.3),.5); F('rums',.28,bumm(1.5,110),1.6); F('rums',.32,scherb(),.7); F('rums',.45,sw(260,1500,.7,.7)*np.sin(pi*T(.7)/.7),.2); F('rums',1.13,bumm(.9,70),1.1); [F('rums',1.25+i*.12,plopp(1300+200*(i%2)),.2) for i in range(5)]
[F('bett',(i+1)*d('bett')/3,(lambda n:n-tief(n,12))(r(.25))*np.sin(pi*T(.25)/.25)**2,.35) for i in(0,1)]
F('zurueck',.4,klirr(),.35); [F('zurueck',.9+.18*i,bumm(.6,85),.8) for i in range(3)]
x=T(d('gas')); n=r(d('gas')); F('gas',0,(n-tief(n,5))*np.minimum(1,x*2)*np.minimum(1,(d('gas')-x)*3),.16); F('gas',d('gas')-.9,sw(420,130,.7)*np.exp(-T(.7)*2),.25)
[F('tuscheln',.1+i*.17,(lambda n:n-tief(n,4))(r(.11))*np.sin(pi*T(.11)/.11),.13) for i in range(int((d('tuscheln')-.2)/.17))]
u=.1
while u<d('grab')-.3: F('grab',u+.1,(lambda n:tief(n,4)-tief(n,40))(r(.25))*np.exp(-T(.25)*12),1.); F('grab',u+.95,bumm(.3,60),.4); u+=1.15
F('grab',d('grab')*.86,np.sin(2*pi*np.cumsum(240+60*np.sin(2*pi*11*T(.35)))/SR)*np.sin(pi*T(.35)/.35),.25)
x=T(1.); F('knast',.26,bumm(.8,120)+.5*sum(np.sin(2*pi*h*T(.8))*np.exp(-T(.8)*4) for h in(523,811,1240)),.9)
x=T(.6); F('stuhl',.55,np.tanh(4*np.sin(2*pi*60*x)+3*np.sin(2*pi*120*x))*(.5+.5*rng.random(len(x)))*.6,.5); F('stuhl',1.15,bumm(1.,70),.7); [F('stuhl',1.74+.02*i,plopp(200),.35) for i in range(4)]
F('folgen2',.3,klirr(),.3); F('folgen2',1.15,pling(),.5)
for i,j in J['ueberlebt']: put(fx,bumm(.4,160),W[i-1][j][1]+.2,.45); put(fx,pling(),W[i-1][j][1]+.24,.35)
for i,_ in J['versuche']: put(fx,plopp(300),W[i-1][0][1]-.05,.5)
duck=1-.45*np.clip(tief(np.abs(voice),6000)/.06,0,1); aus=np.clip((N-np.arange(N))/(.4*SR),0,1); g=S['gas']; still=np.ones(N); still[int(g['t']*SR):int(g['e']*SR)]=.25; still=tief(still,8000)
mix=np.tanh(voice*.95+bed*.34*duck*aus*still+np.tanh(fx)*.40*aus)
with wave.open('voice/mix_raw.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
def lufs(p,af=''): return float(subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',af+'ebur128','-f','null','-'],capture_output=True,text=True).stderr.rsplit('I:',1)[1].split()[0])
L=lambda g:f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0,'; g=0
for _ in range(4): g+=-12-lufs('voice/mix_raw.wav',L(g))
subprocess.run(['ffmpeg','-y','-v','error','-i','voice/mix_raw.wav','-af',L(g)+'anull','-ar','48000','-ac','2','assets/mix.wav'],check=True); print('mix ok',D,lufs('assets/mix.wav'))
