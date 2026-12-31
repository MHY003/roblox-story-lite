# Ton: nur Stimme und Geräusche -> assets/mix.wav (-12 LUFS). Musik ("Voyage Voyage") wird erst in TikTok dazugelegt.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from geraeusche import *
for i,s in enumerate(P['SCH']):
    if i: put(fx,wisch(),s['t']-.16,.2)
def b(s,w,n): return max(0,wz(s,w)-S[n]['t'])
def duese(dd,a=.4,e=1.): n=r(dd); x=T(dd); return (tief(n,5)-tief(n,60))*np.linspace(a,e,len(x))*1.3+.14*np.sin(2*pi*np.cumsum(np.linspace(420,640,len(x)))/SR)*np.linspace(a,e,len(x))
def brumm(dd): n=r(dd); x=T(dd); return (tief(n,60)*5+.25*np.sin(2*pi*88*x))*np.minimum(1,np.minimum(x*12,(dd-x)*12))
def klopf(): return bumm(.09,210)+.5*(lambda n:n-tief(n,6))(r(.09))*np.exp(-T(.09)*60)
def saege(dd,f_=4.8): x=T(dd); n=r(dd); return (tief(n,2)-tief(n,12))*np.abs(np.sin(pi*f_*x))**1.5*1.6
def ring(): x=T(.5); return (np.sin(2*pi*1320*x)+np.sin(2*pi*1660*x))*(np.sign(np.sin(2*pi*22*x))*.5+.5)*.35*np.minimum(1,(.5-x)*20)
def klick(h=1800): x=T(.03); return np.sin(2*pi*h*x)*np.exp(-x*160)
def papier(): n=r(.35); x=T(.35); return (n-tief(n,4))*np.abs(np.sin(2*pi*9*x))*np.exp(-x*5)
def tick(n,f_=2.): [F(n,i/f_,klick(2100 if i%2 else 1600),.35) for i in range(int(d(n)*f_))]
F('hook',.1,plopp(420),.4); F('hook',b(1,4,'hook'),sw(700,200,.2),.3); F('hook',b(1,4,'hook')+.18,bumm(.5,150),1.1); F('hook',b(1,6,'hook')-.05,bumm(.7,110),1.3); F('hook',b(1,6,'hook')-.05,peng()[:int(.3*SR)],.35)
F('flug',0,duese(d('flug'),.5,.8),.3); F('flug',.2,quietsch(.3),.15); F('ruhm',0,volk(d('ruhm')),.5); [F('ruhm',.25+.33*i,klick(2600),.5) for i in range(int(d('ruhm')*2.6))]; F('ruhm',b(2,10,'ruhm'),pling(),.5)
F('london',0,(lambda n:(n-tief(n,3)))(r(d('london')))*.16,.4); schritte('london',3.8,.22); [F('london',.1+i*.75,np.sin(2*pi*330*T(1.4))*np.exp(-T(1.4)*3)+.5*np.sin(2*pi*664*T(1.4))*np.exp(-T(1.4)*4),.28) for i in(0,1)]
F('heim',.1,sw(300,900,.35),.22); F('heim',.55,pling(),.45); schritte('dieb',5.8,.32); F('dieb',b(4,5,'dieb')-.05,sw(500,1700,.2),.35); F('dieb',b(4,5,'dieb')+.1,bumm(.4,150),.5)
F('tochter',b(4,11,'tochter')-.1,traurig(),.32); F('gruebel',.2,duese(min(3.,d('gruebel')-.3),.2,.7),.22); F('gruebel',b(5,3,'gruebel'),frech(),.4)
[F('band',i/7,klick(500),.22) for i in range(int(d('band')*7))]; F('band',0,brumm(d('band')),.25); F('band',b(6,1,'band')-.02,pling(),.7); F('band',b(6,6,'band')-.1,plopp(500),.6)
[F('bauen',.0+i/3.1,klopf(),.85) for i in range(int(d('bauen')*3.1)+1)]; F('farbe',.1,saege(max(.3,d('farbe')-.2),6)*.5,.3); [F('farbe',.12+i*(b(7,9,'farbe')+.13)/5,plopp(300+60*i),.35) for i in range(5)]
F('deckel',b(8,1,'deckel')-.02,bumm(.5,140),1.2); F('nebel',0,wind(d('nebel')),.6); F('nebel',.2,np.tanh(3*np.sin(2*pi*98*T(1.)))*np.sin(pi*T(1.))*.5,.35); tick('fest',4.); F('fest',b(8,10,'fest'),plopp(320),.5); F('fest',.3,blub(.4,.4),.3)
F('abflug',0,duese(d('abflug'),.4,1.),.75)
for n in('raus','muss','dose_','stehen','folgen1'): F(n,0,brumm(d(n)),.3)
F('raus',.05,quietsch(.3),.3); F('raus',.2,plopp(380),.5); [F('muss',i/7,bumm(.07,190),.4) for i in range(int(d('muss')*7))]; F('muss',.3,blub(max(.3,d('muss')-.4),1.2),.45)
F('dose_',b(10,3,'dose_')-.1,klirr(.7),.6); F('dose_',b(10,3,'dose_'),pling(),.4); F('stehen',.24,klirr(.5),.6); F('stehen',.24,bumm(.2,240),.5); F('stehen',b(10,7,'stehen'),frech(),.45)
schritte('paris',4.4,.22); F('paris',b(11,5,'paris'),sw(900,200,.4),.35); [F('angst',.1+i*.42,bumm(.16,70),1.1) for i in range(int(d('angst')/.42))]; [F('angst',.24+i*.42,bumm(.12,60),.7) for i in range(int(d('angst')/.42))]
F('streich',0,pling(),.3); [F('streich',.3+.5*i,sw(200,150,.2)*.8,.35) for i in range(int(d('streich')*1.7))]; F('streich',.2,klirr(.55),.3)
F('folgen1',1.15,pling(),.5); [F('folgen1',2.+.3*i,quietsch(.25),.2) for i in range(max(0,int((d('folgen1')-2)/.3)))]
F('bombay',.05,sw(300,900,.35),.25); F('bombay',b(14,5,'bombay'),plopp(300),.6); F('bombay',0,wind(d('bombay')),.25); F('kopf',.02,sw(900,250,.28),.45); F('kopf',.3,bumm(.6,120),1.2); F('kopf',.35,scherb(),.2)
F('heiss',.1,(lambda n:(n-tief(n,3)))(r(max(.4,d('heiss')-.1)))*.35*np.linspace(.3,1,int(max(.4,d('heiss')-.1)*SR)),.35); [F('heiss',.2+.4*i,blub(.2,.8),.4) for i in range(int(d('heiss')/.4))]
[(F('auszieh',.12+.3*i,sw(300,1200,.18),.35),F('auszieh',.12+.3*i,plopp(260+60*i),.45)) for i in range(4)]
T2=b(16,5,'landung'); F('landung',0,duese(d('landung'),1.,.35),.55); F('landung',.75*T2,quietsch(.35),.4); F('landung',b(16,1,'landung'),pling(),.5); F('lauscht',.1,quietsch(.4),.3); [F('lauscht',.3+.45*i,bumm(.13,70),.7) for i in range(int(d('lauscht')/.45))]
F('werkzeug',b(17,2,'werkzeug')-.05,klirr(1.1),.6); F('werkzeug',b(17,2,'werkzeug'),pling(),.45); F('saege',0,saege(max(.3,d('saege')-.12)),1.); F('anzug',.38,bumm(.8,95),1.3); schritte('anzug',3.4,.3); F('anzug',.5,frech(),.35)
F('tramp',0,motor(.6,110,70),.3); F('tramp',.4,quietsch(.25),.35); F('tramp',.95,motor(max(.3,d('tramp')-.95),65,130),.32); F('tramp',.7,hupe(.25),.3)
F('feier',.35,volk(max(.4,d('feier')-.35)),.45); F('feier',b(18,10,'feier')-.1,pling(),.6); F('feier',b(18,10,'feier')-.1,bumm(.3,240),.4); F('frau',.1,sw(350,250,.3),.25); F('frau',b(19,5,'frau')-.1,traurig(),.35)
F('oops',.1,plopp(400),.4); F('oops',b(20,4,'oops')-.05,bumm(.8,100),1.); F('oops',b(20,4,'oops')-.05,sw(1200,300,.35),.3); tick('kumpel',2.4); tick('anruf',2.4); F('anruf',.05,klick(700),.8); F('anruf',b(21,4,'anruf')-.4,klirr(.6),.4); F('anruf',b(21,4,'anruf')+.1,ring(),.35)
F('zeitung',0,sw(300,1500,.42),.35); F('zeitung',.42,bumm(.6,120),1.1); F('zeitung',.1,papier(),.4); F('zeitung',.45,volk(max(.4,d('zeitung')-.45)),.5); [F('zeitung',.5+.31*i,klick(2600),.45) for i in range(int((d('zeitung')-.5)*3))]
F('rechnung',.05,papier(),.5); F('rechnung',b(22,6,'rechnung')-.05,bumm(.7,110),1.3); F('rechnung',b(22,6,'rechnung')+.1,frech(),.35); F('frage',.05,sw(350,800,.3),.3); F('folgen2',1.15,pling(),.5); F('folgen2',0,volk(d('folgen2')),.22)
for a_,b_,x,k in J['fragen']:
    put(fx,frech(),wz(*a_)-.05,.35)
    if k: put(fx,pling() if k==1 else sw(400,130,.4),wz(*b_)+.1,.42)
fertig()
