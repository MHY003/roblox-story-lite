# Ton: nur Stimme und leise Geräusche -> assets/mix.wav. Der TikTok-Sound wird erst in der App dazugelegt.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from geraeusche import *
for i,s in enumerate(P['SCH']):
    if i: put(fx,wisch(),s['t']-.14,.16)
def b(s,w,n): return max(0,wz(s,w)-S[n]['t'])
def tick(): x=T(.03); return np.sin(2*pi*1800*x)*np.exp(-x*180)
def zirp(n):   # leise Nacht
    o=np.zeros(int(d(n)*SR)); q=np.arange(len(o))/SR; return np.sin(2*pi*4100*q)*(np.sin(2*pi*14*q)>.2)*(np.sin(2*pi*.9*q)>.1)*.5
def klingel(): x=T(.5); return np.sin(2*pi*(950+180*(np.sin(2*pi*18*x)>0))*x)*np.minimum(1,(.5-x)*20)*.5
def maeh(): x=T(.55); f=330+20*np.sin(2*pi*9*x); k=np.cumsum(f)/SR; return (sum(np.sin(2*pi*k*h)/h for h in range(1,7)))*(.6+.4*np.sin(2*pi*9*x))*np.minimum(1,np.minimum(x*18,(.55-x)*9))*.45
def rotor(n): x=T(d(n)); f=np.linspace(5,15,len(x)); k=np.cumsum(f)/SR; q=r(d(n)); return (tief(q,30)*3)*np.maximum(0,np.sin(2*pi*k))**2
def dampf(n): x=T(d(n)); q=r(d(n)); return (q-tief(q,4))*np.maximum(0,np.sin(2*pi*4.5*x))**4*.7
def pfeife(): x=T(.55); return (np.sin(2*pi*740*x)+np.sin(2*pi*932*x)+.4*r(.55))*np.minimum(1,np.minimum(x*25,(.55-x)*8))*.3
NA=('hook','selbst','hilft','folgen1','schaf','plakat','uhr','auf_','mitten')
[F(n,0,zirp(n),.05) for n in NA]; schritte('hook',2.2,.15)
F('hook',b(1,6,'hook')-.1,bumm(.35,150),.6); F('hook',b(1,6,'hook')-.05,quietsch(.3),.15); F('selbst',b(2,3,'selbst')-.12,wisch(),.4); F('selbst',b(2,3,'selbst')+.05,bumm(.3,170),.5); F('selbst',b(2,6,'selbst')-.05,pling(),.4); F('haeh',.05,frech(),.3)
F('bus',0,motor(max(.4,d('bus')*.8),70,50),.3); F('bus',d('bus')*.8,quietsch(.25),.12); F('bus',.1,pling(),.3); F('schlucht',0,wind(d('schlucht')),.25)
schritte('aus',5.,.22); F('aus',b(5,3,'aus')-.1,plopp(420),.35); F('fehler',b(5,11,'fehler')-.1,traurig(),.2); F('um',max(0,b(6,3,'um')-.35),sw(400,1500,.35),.25); F('um',b(6,3,'um')-.1,plopp(380),.5); F('um',b(6,5,'um')-.1,pling(),.35)
[F('frisch',.1+.22*i,sw(1500,2100,.1),.08) for i in range(max(1,int(b(6,9,'frisch')/.22)))]; F('frisch',b(6,9,'frisch')-.1,pling(),.45); schritte('ein',3.8,.22); F('keiner',b(7,7,'keiner')-.15,frech(),.3); F('keiner',b(7,7,'keiner'),plopp(330),.35)
[F('fahrer',i*.24,tick(),.35) for i in range(int(d('fahrer')/.24))]; F('fehlt',b(8,7,'fehlt')-.1,bumm(.35,140),.6); F('fehlt',b(8,7,'fehlt'),quietsch(.3),.15); F('ruf',.05,klingel(),.16); F('irre',b(9,10,'irre')-.1,bumm(.3,160),.5); F('irre',b(9,10,'irre'),frech(),.3)
F('steck',b(10,5,'steck')-.1,sw(300,1100,.3),.25); F('steck',b(10,5,'steck')+.15,pling(),.3); F('steck',b(10,8,'steck')-.1,pling(),.35); F('hoert',b(11,4,'hoert')-.1,frech(),.3); F('was',.05,plopp(420),.35)
F('hilft',b(12,3,'hilft')-.15,pling(),.45); F('hilft',b(12,3,'hilft')-.15,plopp(450),.35); F('folgen1',1.15,pling(),.35); schritte('viele',7.,.25); F('viele',.08,bumm(.3,150),.45); F('autos',0,motor(d('autos'),90,120),.3); F('heli',0,rotor('heli'),.5); F('schaf',b(15,3,'schaf')-.05,maeh(),.3); F('plakat',b(15,8,'plakat')-.1,frech(),.35)
[F('uhr',i*.09,tick(),.35) for i in range(int(d('uhr')*.75/.09))]; F('uhr',d('uhr')*.76,bumm(.5,190),.45); F('auf_',b(16,4,'auf_')-.1,pling(),.4); F('moment',.05,bumm(.3,170),.5); F('mitten',b(17,6,'mitten')-.15,bumm(.5,120),.7); F('mitten',b(17,6,'mitten')-.1,quietsch(.35),.18)
F('anders',b(18,4,'anders')-.1,plopp(380),.5); F('anders',b(18,6,'anders')-.1,plopp(480),.5); F('vorbei',0,volk(d('vorbei')),.3); F('peinlich',b(19,11,'peinlich')-.1,traurig(),.3); F('frage',.1,frech(),.3); [F('komm',.1+.25*i,plopp(400+70*i),.35) for i in range(3)]
F('affe',0,dampf('affe'),.25); F('affe',b(21,3,'affe')-.1,plopp(360),.5); F('affe',min(d('affe')-.6,b(21,6,'affe')),pfeife(),.22); F('jahre',.05,bumm(.3,170),.45); F('jahre',.1,pling(),.35); F('hebel',0,dampf('hebel'),.22); F('hebel',b(22,2,'hebel')+.1,klirr(.4),.3); F('hebel',b(22,2,'hebel')+.35,pling(),.35); F('folgen2',1.15,pling(),.35)
for a_,b_,x,k in J['fragen']:
    put(fx,frech(),wz(*a_)-.05,.18)
    if k: put(fx,pling(),wz(*b_)+.1,.25)
fertig()
