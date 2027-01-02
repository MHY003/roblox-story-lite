# Ton: nur Stimme und leise Geräusche -> assets/mix.wav. Der TikTok-Sound wird erst in der App dazugelegt.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from geraeusche import *
for i,s in enumerate(P['SCH']):
    if i: put(fx,wisch(),s['t']-.14,.16)
def b(s,w,n): return max(0,wz(s,w)-S[n]['t'])
def knips(): x=T(.05); k=np.sin(2*pi*2600*x)*np.exp(-x*160); return np.concatenate([k,np.zeros(int(.05*SR)),k*.7])
def saftig(): return platsch(.5)
def klopf(): return np.concatenate([bumm(.11,210) for _ in range(3)])
def reib(d_): x=T(d_); n=r(d_); return (tief(n,4)-tief(n,30))*np.abs(np.sin(2*pi*3.5*x))*.8
def tick(): x=T(.03); return np.sin(2*pi*1800*x)*np.exp(-x*180)
def rausch(d_): x=T(d_); return r(d_)*.4*np.minimum(1,(d_-x)*20)
def kling(): return klirr(1.5)
def tuet(): x=T(.18); return np.sin(2*pi*1000*x)*np.minimum(1,np.minimum(x,.18-x)*80)*.5
def scheine_(n): [F(n,i*.11,(lambda q:(q-tief(q,6))*np.exp(-T(.06)*50))(r(.06)),.18) for i in range(int(d(n)/.11)-1)]
F('hook',.05,kling(),.3); scheine_('hook'); F('hook',b(1,7,'hook')-.12,saftig(),.7); F('hook',b(1,7,'hook')-.1,bumm(.3,170),.5); F('hook',b(1,7,'hook')-.05,quietsch(.25),.15)
[F('kamera',.2+.9*i,sw(700,760,.35),.08) for i in range(3)]; F('kamera',b(2,9,'kamera')-.1,sw(300,1600,.35),.25); F('kamera',b(2,9,'kamera'),pling(),.35)
F('test',b(3,3,'test')-.1,plopp(420),.4); F('test',b(3,7,'test')-.1,knips(),.4); F('klappt',b(3,11,'klappt')-.1,pling(),.4)
F('stadt',b(4,1,'stadt'),pling(),.35); schritte('stadt',3.8,.2); F('kumpel',b(4,7,'kumpel')-.1,plopp(380),.45); F('kumpel',b(4,7,'kumpel'),pling(),.3)
F('schrift',.15,reib(max(.5,d('schrift')*.75)),.25); F('schrift',b(5,4,'schrift'),frech(),.3); F('stimmt',.1,sw(300,900,.8),.15); F('stimmt',d('stimmt')*.6,pling(),.35)
F('idee',b(6,3,'idee')-.1,pling(),.4); F('idee',b(6,3,'idee')-.1,plopp(440),.4); F('idee',b(6,7,'idee')-.1,sw(700,500,.3),.12)
F('reiben',0,reib(d('reiben')),.5); F('reiben',.1,saftig(),.45); F('brennt',0,(lambda n:n-tief(n,5))(r(d('brennt')))*.5,.2); F('brennt',b(7,9,'brennt')-.05,quietsch(.5),.2); schritte('brennt',8,.15)
F('foto',b(8,3,'foto'),frech(),.25); F('foto',b(8,6,'foto')-.08,knips(),.6); F('foto',b(8,6,'foto')+.12,motor(.45,180,230),.15); F('leer_',0,plopp(360),.4); F('leer_',b(9,6,'leer_')-.1,bumm(.4,140),.5); F('wie',.05,frech(),.35)
F('gleich',.1,plopp(500),.3); F('folgen1',1.1,pling(),.35); schritte('vorbank',4.6,.25); schritte('rein',4.,.25)
[F('grinst',i,tuet(),.12) for i in np.arange(0,d('grinst')-.2,1.)]; F('grinst',b(11,10,'grinst')-.1,pling(),.35)
scheine_('geld'); F('geld',.2,bumm(.2,170),.35); F('geld',b(12,6,'geld')-.1,sw(300,1300,.4),.3); schritte('geld',6.4,.15)
schritte('zweite',5.6,.2); F('zweite',b(13,6,'zweite')-.1,bumm(.3,170),.45); F('zweite',b(13,6,'zweite'),kling(),.35); schritte('suche',2.6,.25); F('suche',.5,traurig(),.15); scheine_('wirklich'); F('wirklich',max(0,b(14,8,'wirklich')-.3),frech(),.35)
F('tv',0,bumm(.4,130),.5); F('tv',0,rausch(max(.3,b(15,2,'tv')-.1)),.15); F('tv',b(15,2,'tv')-.1,pling(),.3); F('riesig',.03,quietsch(.35),.2); F('riesig',.05,bumm(.4,120),.5)
[F('uhr',i*.12,tick(),.35) for i in range(int(d('uhr')/.12))]; F('tuer',max(0,b(16,5,'tuer')-.05),klopf(),.6); F('tuer',b(16,9,'tuer')-.12,bumm(.5,110),.8)
F('schock',b(17,3,'schock')-.05,quietsch(.4),.2); F('saft_',b(17,10,'saft_')-.1,saftig(),.6); F('saft_',b(17,10,'saft_')+.1,traurig(),.2); F('foto2',0,plopp(360),.35); F('foto2',.35,frech(),.25); F('daneben',b(18,8,'daneben')-.05,knips(),.6); F('daneben',b(18,8,'daneben')+.15,traurig(),.25)
F('knast',b(19,2,'knast')+.01,bumm(.7,100),.9); F('knast',b(19,2,'knast')+.01,klirr(.45),.35); F('forscher',b(20,3,'forscher')-.1,pling(),.35); F('tafel',b(21,3,'tafel')-.1,plopp(400),.3); F('tafel',b(21,5,'tafel')-.05,sw(300,1400,.7),.2); F('schlau',.05,plopp(420),.4); F('schlau',b(21,10,'schlau')-.1,pling(),.4); F('frage',.1,frech(),.35); F('folgen2',1.15,pling(),.35)
for a_,b_,x,k in J['fragen']:
    put(fx,frech(),wz(*a_)-.05,.2)
    if k: put(fx,pling(),wz(*b_)+.1,.25)
fertig()
