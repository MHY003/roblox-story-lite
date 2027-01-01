# Ton: nur Stimme und leise Geräusche -> assets/mix.wav. Musik ("Major Tom") wird erst in TikTok dazugelegt.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from geraeusche import *
for i,s in enumerate(P['SCH']):
    if i: put(fx,wisch(),s['t']-.14,.16)
def b(s,w,n): return max(0,wz(s,w)-S[n]['t'])
def duese(dd,a=.4,e=1.): n=r(dd); x=T(dd); return (tief(n,5)-tief(n,60))*np.linspace(a,e,len(x))*1.3+.1*np.sin(2*pi*np.cumsum(np.linspace(420,560,len(x)))/SR)*np.linspace(a,e,len(x))
def vorbei(dd=1.6): x=T(dd); n=r(dd); h=np.exp(-((x-dd*.5)/(dd*.2))**2); return ((tief(n,5)-tief(n,70))*1.4+.12*np.sin(2*pi*np.cumsum(520-260/(1+np.exp(-(x-dd*.5)*9)))/SR))*h
def plopper(): x=T(.16); n=r(.16); return (n*np.exp(-x*55)+1.2*np.sin(2*pi*np.cumsum(520*np.exp(-x*22)+120)/SR)*np.exp(-x*24))*.8
def gummi(h=300): x=T(.16); return np.sin(2*pi*np.cumsum(h+900*x)/SR)*np.sin(pi*x/.16)
def brummen(dd): x=T(dd); return np.tanh(2*np.sin(2*pi*100*x)+.8*np.sin(2*pi*200*x+.4))*.4*np.minimum(1,np.minimum(x*20,(dd-x)*20))
def zisch(dd): x=T(dd); n=r(dd); return (n-tief(n,4))*(np.sin(2*pi*13*x)>.1)*np.exp(-x*1.6)*.8
def w_(n,v=.28): F(n,0,wind(d(n)),v)
F('hook',0,wind(d('hook')),.3); F('hook',max(0,b(1,2,'hook')-.1),vorbei(1.6),.6); F('hook',b(1,5,'hook'),vorbei(1.3),.45)
F('dunkel',b(2,9,'dunkel')-.05,sw(400,60,.35),.5); F('dunkel',b(2,9,'dunkel')-.05,bumm(.4,120),.5); F('pilot',0,duese(d('pilot'),.3,.7),.25); F('pilot',.4,pling(),.3)
F('augen',b(3,10,'augen')-.05,bumm(.5,130),.7); F('augen',b(3,10,'augen')+.1,traurig(),.25); F('kauf',b(4,4,'kauf')-.45,bumm(.35,170),.6); F('kauf',b(4,4,'kauf')-.35,quietsch(.25),.15); F('kauf',b(4,4,'kauf')-.1,pling(),.3)
[F('ballons',.07*i,gummi(260+14*i),.3) for i in range(int(d('ballons')*.8/.07))]; F('ballons',b(4,6,'ballons'),pling(),.35); w_('plan_',.3)
F('gewehr',b(6,3,'gewehr')-.1,klirr(.7),.3); F('gewehr',b(6,5,'gewehr')-.1,frech(),.3)
for w in(5,7): F('demo',b(7,w,'demo'),plopper(),.8)
F('seil',0,quietsch(.5),.15); F('seil',b(8,2,'seil')+.05,peng()[:int(.25*SR)],.45); F('seil',b(8,2,'seil')+.1,sw(250,1300,.9),.25); F('rakete',0,duese(d('rakete'),.8,1.),.4); F('rakete',0,sw(300,1500,min(1.5,d('rakete'))),.15)
w_('hoch',.35); [F('hoch',i*.12,plopp(320+12*i),.12) for i in range(int(d('hoch')*.8/.12))]; F('hoch',d('hoch')*.84,pling(),.35); w_('kalt',.5); [F('kalt',.15+i*.11,plopp(900),.1) for i in range(int((d('kalt')-.2)/.11))]; F('kalt',b(11,4,'kalt')-.1,klirr(1.3),.3); w_('duenn',.4)
w_('folgen1',.25); F('folgen1',1.15,pling(),.35); F('folgen1',b(12,5,'folgen1')-.05,vorbei(1.5),.5); F('cockpit',0,brummen(d('cockpit'))*.3,.3); F('cockpit',0,zisch(.25),.3); w_('fenster_',.25); F('fenster_',b(13,9,'fenster_')-.1,frech(),.3)
w_('zielt',.25); F('zielt',b(14,3,'zielt')-.05,klirr(.6),.3); [F('peng_',b(14,i,'peng_')-.02,plopper(),.9) for i in(7,8,9)]; F('sinkt',0,sw(900,350,.6),.25); F('sinkt',.1,pling(),.3); F('weg',b(15,6,'weg'),quietsch(.2),.25); F('weg',b(15,6,'weg')+.1,sw(1300,200,1.3),.3)
w_('steuern',.4); F('wo',.05,frech(),.3); T1=b(17,3,'leitung')-.12; F('leitung',T1,bumm(.4,130),.5); F('leitung',T1,zisch(max(.4,d('leitung')-T1)),.4); F('zack',b(17,5,'zack')-.05,sw(400,60,.35),.5); F('zack',b(17,5,'zack')-.05,bumm(.4,120),.5)
F('kratzer',0,sw(900,300,max(.3,b(18,3,'kratzer')-.15)),.2); F('kratzer',b(18,3,'kratzer')-.15,bumm(.3,160),.55); F('kratzer',b(18,3,'kratzer')+.05,pling(),.35); schritte('polizei',4.4,.2); F('polizei',.5,frech(),.25); F('strafe',b(19,8,'strafe')-.08,bumm(.5,120),.7); F('strafe',b(19,8,'strafe')+.1,traurig(),.25)
[F('warum',.15+.3*i,klick_,.3) for klick_ in [np.sin(2*pi*2600*T(.03))*np.exp(-T(.03)*160)] for i in range(int(d('warum')/.3))]; F('sitzen',b(21,6,'sitzen')+.1,plopp(380),.4); F('sitzen',b(21,8,'sitzen'),pling(),.4); F('stuhl_',0,sw(300,900,.3),.25); F('museum',.05,pling(),.35); F('frage',.3,frech(),.3); F('folgen2',1.15,pling(),.35); w_('folgen2',.2)
for a_,b_,x,k in J['fragen']:
    put(fx,frech(),wz(*a_)-.05,.2)
    if k: put(fx,pling(),wz(*b_)+.1,.25)
fertig()
