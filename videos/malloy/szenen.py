import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from szene3d import *; import szene3d as Z
EIN=[((1,0),'treffer'),((1,3),'lacher'),((2,0),'strasse'),((2,3),'bande'),((2,6),'vertrag'),((3,0),'schnaps'),((3,6),'trinkt'),((4,0),'frost'),((4,5),'nocheins'),((5,0),'gift'),((5,3),'nichts'),((6,0),'brot'),((6,9),'biss'),((7,0),'schnee'),((7,9),'eimer'),((8,0),'tuer'),((9,0),'folgen1'),((10,0),'fahrer'),((10,5),'rums'),((11,0),'bett'),((11,3),'zurueck'),((12,0),'gas'),((13,0),'tuscheln'),((13,6),'grab'),((14,0),'knast'),((14,4),'stuhl'),((15,0),'folgen2')]
start(); sc=Z.sc; D,SCH,W=schnitt(EIN); F=24
# ---------- Figuren
def fig(n,**k): kulisse('F:'+n); f=Figur(**k); f.n=n; return f
MA=fig('M',rot=1,schal='a32a22',kinnbart=True,mantel='6b4a32'); BO=fig('B',mantel='23262e',hut='melone',hutf='17171b',bart='schwarz',krawatte='b3261e',haut='d99a72',bauch=1.15)
G2=fig('G2',mantel='4a4038',hut='fedora',hutf='4a4038',krawatte='2c5a7a',haut='e8b592',bauch=.88,haar='5a3a20',nase=1.35); G3=fig('G3',mantel='3d4a34',hut='kappe',hutf='3a3f30',haut='c98d68',bart='schwarz',bauch=1.05); G4=fig('G4',mantel='5a2f33',hut='fedora',hutf='2a2020',haut='efc3a4',krawatte='d9b23c',haar='a5532a',bauch=.95); G5=fig('G5',mantel='3a3550',hut='kappe',hutf='28253a',haut='dca383',bart='7a4a26',bauch=1.2,nase=.8)
PO=fig('P',mantel='1f3566',hose='182a50',hut='polizei',hutf='1f3566',marke=True,krawatte='101830',haut='efb893',haar='7a4a26',bart='7a4a26')
MV=fig('V',rot=1,schal='a32a22',kinnbart=True,mantel='6b4a32',hut='verband')
W_=mat('f4f1ea',.9,noise=.12); 
BANDE=[BO,G2,G3,G4,G5]
AKT[0]=KUL['F:M']; EIS=leer(MA.kopf); IM=mat('bfe6fb',.05,alpha=.7,licht=.1)
for i,(x,y,z,l) in enumerate([(-.05,-.38,-.06,.13),(.04,-.36,-.06,.09),(-.2,-.33,.2,.12),(-.1,-.42,.2,.16),(.02,-.44,.2,.11),(.13,-.42,.2,.17),(.22,-.33,.2,.1),(-.08,-.22,-.42,.12),(.06,-.22,-.42,.15)]): o=dreh([(0,-l),(.012,-l*.5),(.022,0),(0,0)],IM,EIS,10); o.location=(x,y,z)
EIS2=leer(MA.k); [setattr(dreh([(0,0),(.09,.02),(.1,.06),(0,.09)],mat('f2f8ff',.8,noise=.05),EIS2,16),'location',p) for p in((-.2,0,1.24),(.2,0,1.24))]; o=dreh([(0,.08),(.2,.06),(.3,0),(0,-.02)],mat('f2f8ff',.8,noise=.05),EIS,24); o.location=(0,-.02,.34)
# ---------- BAR
kulisse('bar'); dielen(-3.2,3.2,-3.5,3.4,.32); HO=mat('5a321d',.4,noise=.25,skal=9); HD=mat('3b2014',.4,noise=.25,skal=9)
flaeche((-4,3.3,0),(4,3.3,0),(4,3.3,5),(-4,3.3,5),mat('2e5a4c',.8,noise=.12,skal=5)); [kasten((.5,.06,1.1),HO,None,(-3.6+i*.55,3.26,.55),.03) for i in range(14)]; kasten((8,.12,.09),HD,None,(0,3.22,1.13))
kasten((4.6,.7,1.05),HO,None,(0,2.15,.52),.03); kasten((4.8,.85,.08),mat('7a4526',.15,noise=.2,skal=6),None,(0,2.12,1.09),.03); [kasten((.6,.03,.7),HD,None,(-1.8+i*.72,1.79,.55),.03) for i in range(6)]
r=random.Random(7); FL=[flasche(c) for c in('1f6b3a','8a3b12','c98a2b','3a5f8a','7a1d2a','dfe6d8')]
for f in FL: f.location=(0,0,-9)
def kl_fl(p):
    g=r.choice(FL); n=leer(); n.location=p; s=r.uniform(.9,1.15); n.scale=(s,s,s)
    for c in g.children: k=c.copy(); AKT[0].objects.link(k); k.parent=n
for z in(1.45,2.0,2.55): kasten((3.6,.32,.05),HD,None,(0,3.1,z),.01); [kl_fl((-1.65+i*.19+r.uniform(-.03,.03),3.1,z+.025)) for i in range(18)]
for x in(-1.95,1.95): kasten((.12,.4,2.1),HD,None,(x,3.1,2.1))
for x in(-1.1,0,1.1): licht('AREA',(x,2.7,3.0),(x,3.2,1.9),18,'ffb45e',.4)
dreh(weich([(0,.02),(.07,.02),(.24,-.14),(.25,-.15),(.05,.0),(0,0)]),mat('1c3b30',.3),None).location=(0,-.3,3.05); kugel(.07,mat('ffd89a',licht=14),None,(0,-.3,2.95)); rohr([(0,-.3,3.06),(0,-.3,5)],.012,mat('111111'))
licht('AREA',(0,-.3,2.9),(0,-.3,0),75,'ffcf92',.5); licht('AREA',(-2.3,-3.2,2.9),(0,0,1.2),150,'ffd9ae',1.6); licht('AREA',(2.6,-1.6,2.2),(0,0,1.2),60,'8fb7ff',1.2); licht('AREA',(-1.6,1.4,3.),(0,0,1.5),70,'ff9a52',1.)
TI=leer(); dreh(weich([(0,.8),(.58,.8),(.62,.785),(.62,.755),(.58,.74),(0,.74)],3),mat('6b3a1f',.22,noise=.3,skal=7),TI,48); dreh([(.06,.74),(.07,.4),(.06,.08),(.3,.04),(.3,0)],HD,TI,24); TI.location=(0,-.78,0)
GL=Glas(); GG=Glas('49e06a',1.2); FA=flasche('8a3b12'); STAP=[Glas(c) for c in ['c8842a']*22]
KAN=leer(); kasten((.2,.13,.28),mat('2f8f4a',.35),KAN,(0,0,.14),.03); rohr([(.06,0,.27),(.1,0,.36)],.025,mat('c0c4c8',.3,metall=.8),KAN); rohr([(-.07,0,.27),(-.06,0,.34),(.02,0,.34),(.03,0,.27)],.014,mat('2f8f4a',.35),KAN); text('FROST-\nSCHUTZ',.05,mat('ffffff',.6),KAN,(0,-.068,.14))
DOS=leer(); kasten((.17,.1,.24),mat('d9c06a',.7),DOS,(0,0,.12),.015); text('RATTEN-\nGIFT',.042,mat('8a1212',.6),DOS,(0,-.053,.17)); 
RT=mat('2a2622',.7); kugel((.05,.006,.024),RT,DOS,(-.005,-.052,.07)); kugel((.02,.006,.017),RT,DOS,(.05,-.052,.078)); rohr([(-.05,-.052,.068),(-.07,-.052,.08),(-.075,-.052,.1)],.004,RT,DOS)
STR=rohr([(0,0,0)]*6,.011,mat('d08a30',.1,licht=.3)); STG=rohr([(0,0,0)]*6,.012,mat('49e06a',.1,licht=1.5)); PUL=Teile(60,mat('f4f4ee',.9)); TRO=Teile(50,mat('d08a30',.1,licht=.3)); BLA=Teile(26,mat('8df0a0',.05,alpha=.55,licht=.6)); FUN=Teile(40,mat('ffd24a',.3,metall=.6,licht=.3),kasten((1,.5,1.6),mat('ffd24a',.3,metall=.6,licht=.3),rund=0)); RAU=Teile(26,rauch('8a8680',.5))
# Sandwich
TEL=dreh(weich([(0,.01),(.17,.012),(.25,.04),(.255,.045),(.17,0),(0,0)],3),mat('f2efe6',.2),None,40); SW=leer(); KR=mat('c98d4a',.85,noise=.3,skal=30); BRU=leer(SW); BRO=leer(SW)
for g,z in((BRU,.0),(BRO,.0)): kasten((.36,.25,.05),mat('ecd3a0',.95,noise=.12,skal=60),g,(0,0,z+.03),.025); kasten((.38,.27,.042),KR,g,(0,0,z+.03),.02)
FISCH=[]
for i in range(4):
    g=leer(SW); FM=mat('8fa7b5',.18,metall=.6,noise=.2,skal=60); kugel((.17,.032,.024),FM,g); kugel((.035,.008,.035),FM,g,(-.17,0,0)); kugel(.009,mat('f5f5e0',.2),g,(.12,-.025,.012)); kugel(.005,mat('050505',.2),g,(.121,-.033,.013)); g.location=(.03*(-1)**i,-.09+.06*i,.075); g.rotation_euler=(0,0,.08*(-1)**i); FISCH.append(g)
NAG=[]
for i in range(9): g=leer(SW); NM=mat('b9c0c8',.2,metall=1.); dreh([(0,0),(.006,.02),(.006,.1),(.02,.1),(.02,.108),(0,.108)],NM,g,10); NAG.append(g)
FLI=[(lambda g:(kugel((.012,.018,.011),mat('15151a',.3),g),kugel((.014,.007,.002),mat('d8e4f0',.1,alpha=.5),g,(.012,.006,.01)),kugel((.014,.007,.002),mat('d8e4f0',.1,alpha=.5),g,(-.012,.006,.01)),g)[3])(leer()) for _ in range(5)]
# Vertrag und Stempel, Scheine
VER=leer(); kasten((.62,.86,.006),mat('efe2c0',.9,noise=.06,skal=8),VER,(0,0,0),.002); TX=mat('2a2018',.8); text('LEBENS-\nVERSICHERUNG',.075,TX,VER,(0,.29,.005),(0,0,0),.001); text('Michael Malloy',.06,mat('1d3a7a',.6),VER,(0,.1,.005),(0,0,0),.001); [kasten((.46,.006,.002),TX,VER,(0,.04-.055*i,.005),0) for i in range(5)]; STE=leer(VER); [text('ZAHLT BEI TOD',.068,mat('c01818',.6),STE,(0,0,0),(0,0,0),.001)]; [kasten(g,mat('c01818',.6),STE,p,0) for g,p in(((.52,.01,.003),(0,.06,0)),((.52,.01,.003),(0,-.06,0)),((.01,.12,.003),(.26,0,0)),((.01,.12,.003),(-.26,0,0)))]; STE.location=(0,-.3,.008); STE.rotation_euler=(0,0,.12)
STP=leer(); kasten((.3,.13,.06),HD,STP,(0,0,.03),.02); dreh(weich([(.03,.05),(.035,.13),(.055,.19),(.04,.24),(0,.25)]),mat('a52a1c',.25),STP)
SCHEIN=Teile(16,mat('6f9a68',.8),kasten((2.4,1.1,.03),mat('7fa877',.8,noise=.35,skal=4),rund=0))
TUER=leer(); kasten((1.15,.08,2.5),mat('5f3a22',.4,noise=.25,skal=9),TUER,(.575,0,1.25),.02); [kasten((.38,.03,.8),HD,TUER,(.31+.5*i,-.05,.65+1.05*j),.02) for i in(0,1) for j in(0,1)]; kugel(.045,mat('d9b04a',.2,metall=1),TUER,(1.05,-.09,1.2)); TUER.location=(.75,1.6,0)
TW=leer(); [kasten(g,m_,TW,p,0 if m_ is not HD else .02) for g,m_,p in(((2.2,.1,4),mat('2e5a4c',.8),(-.4,1.7,2)),((2,.1,4),mat('2e5a4c',.8),(2.95,1.7,2)),((1.4,.1,1.5),mat('2e5a4c',.8),(1.32,1.7,3.3)),((.12,.16,2.6),HD,(.69,1.64,1.3)),((.12,.16,2.6),HD,(1.96,1.64,1.3)),((1.4,.16,.12),HD,(1.32,1.64,2.6)))]; NAC=flaeche((-1,3,-.1),(4,3,-.1),(4,3,4),(-1,3,4),mat('4f7fc8',licht=.7)); NAC.parent=TW; SF=Teile(70,mat('ffffff',.9,licht=.4)); TL=licht('AREA',(1.32,2.8,1.8),(0,-1,.8),0,'a8cdff',1.2); KRU=leer(); rohr([(0,0,0),(0,0,1.02)],.022,mat('a87848',.5),KRU); rohr([(-.12,0,1.04),(0,0,1.0),(.12,0,1.04)],.035,mat('d8c8a8',.8),KRU)
BARX=[TW,NAC,TUER]
# ---------- STRASSE
kulisse('strasse'); AS=mat('23262c',.35,noise=.35,skal=6); flaeche((-30,-7,0),(30,-7,0),(30,1.6,0),(-30,1.6,0),AS); kasten((60,2.6,.16),mat('6d6f76',.8,noise=.2,skal=3),None,(0,2.9,.08),.03); [kasten((1.6,.12,.004),mat('d8d4c4',.8),None,(-24+3.6*i,-1.9,.004),0) for i in range(14)]
SN=mat('eef4ff',.85,noise=.06,skal=8); r=random.Random(3); [kugel((r.uniform(.5,1.3),r.uniform(.25,.45),r.uniform(.12,.3)),SN,None,(-20+i*1.15,1.55+r.uniform(-.1,.15),.05)) for i in range(35)]; [kugel((r.uniform(.6,1.4),.5,r.uniform(.15,.35)),SN,None,(-20+i*1.6,4.0,.15)) for i in range(26)]
farb=[('6e3526','7f4030'),('5a4a3e','6a5848'),('7a4a34','8a5640'),('4b3a3e','5a464a')]
for k in range(9):
    x=-20+k*4.9; h=7+k*37%4; kasten((4.8,3,h),ziegel(*farb[k%4]),None,(x,5.7,h/2),0); kasten((4.9,3.2,.25),mat('3a302c',.7),None,(x,5.7,h),.04)
    for i in range(3):
        for j in range(3):
            if j==0 and i==1: kasten((.9,.1,2),mat('3b2416',.5),None,(x,4.17,1.1),.03); continue
            an=(k*7+i*3+j*5)%3!=0; kasten((.95,.08,1.25),mat('ffcf7a',licht=1.6) if an else mat('27303f',.1),None,(x-1.5+1.5*i,4.19,1.6+2.1*j),0); kasten((1.15,.2,.1),SN,None,(x-1.5+1.5*i,4.12,.95+2.1*j),.04); kasten((.05,.12,1.25),mat('2a201c'),None,(x-1.5+1.5*i,4.15,1.6+2.1*j),0); kasten((.95,.12,.05),mat('2a201c'),None,(x-1.5+1.5*i,4.15,1.6+2.1*j),0)
text('BAR',.62,mat('ff5a3a',licht=7),None,(-.4,4.02,2.95),(pi/2,0,0),.03); kasten((1.7,.1,.85),mat('1a1414',.4),None,(-.4,4.12,2.95),.05)
for x in(-6.4,2.6,11): rohr([(x,2.1,0),(x,2.1,3.5)],.045,mat('1a1d22',.4,metall=.6)); kugel((.17,.17,.22),mat('ffdf9e',licht=9),None,(x,2.1,3.7)); dreh([(.2,3.9),(0,4.05)],mat('1a1d22',.4),None).location=(x,2.1,0); licht('POINT',(x,1.75,3.5),(x,0,0),170,'ffc57a',.2)
licht('AREA',(-5,-5,6),(0,0,.6),900,'9dbcff',4); licht('AREA',(4,-4.5,3),(0,0,1),330,'ffd2a0',2); SS_=Teile(130,mat('ffffff',.9,licht=.5))
# Taxi (Front = +x)
TX_=leer(); GE=mat('f2b51d',.18); SW_=mat('17171a',.2); CR=mat('d5d9de',.12,metall=1)
kasten((3.5,1.3,.5),GE,TX_,(0,0,.62),.12); kasten((1.25,.95,.42),GE,TX_,(1.1,0,1.02),.13); kasten((1.75,1.34,.45),GE,TX_,(-.55,0,1.0),.1); kasten((1.85,1.4,.14),SW_,TX_,(-.55,0,2.05),.06); [kasten((.07,.07,.85),GE,TX_,(x,y,1.6),.02) for x in(.28,-.55,-1.4) for y in(-.62,.62)]; kasten((.08,1.3,.8),GE,TX_,(-1.42,0,1.6),.03)
RD=[]
for x in(1.15,-1.1):
    for y in(-.66,.66): k=kugel((.52,.17,.4),SW_,TX_,(x,y,.62),halb=True); g=leer(TX_); g.location=(x,y,.36); q=dreh([(.0,-.08),(.3,-.09),(.36,-.05),(.36,.05),(.3,.09),(0,.08)],mat('101012',.7),g); q.rotation_euler=(pi/2,0,0); q=dreh([(0,-.11),(.17,-.1),(.2,-.08)],CR,g); q.rotation_euler=(pi/2*(1 if y<0 else -1),0,0); q=dreh([(0,.11),(.17,.1),(.2,.08)],CR,g); q.rotation_euler=(pi/2,0,0); [kasten((.03,.23,.34),mat('c9a02a',.4),g,(0,0,0),0,(0,a,0)) for a in(0,1.05,2.1)]; RD.append(g)
for y in(-.52,.52): kugel((.1,.15,.15),CR,TX_,(1.72,y,.98)); kugel((.05,.125,.125),mat('fff2c4',licht=16),TX_,(1.79,y,.98))
[kasten((.03,.03,.42),CR,TX_,(1.75,-.24+.08*i,.95),0) for i in range(7)]; kasten((.05,.62,.48),mat('2a2c30',.3),TX_,(1.72,0,.95),.03); kasten((.1,1.5,.11),CR,TX_,(1.93,0,.5),.04); [kasten((.1,.012,.07),SW_ if i%2 else W_,TX_,(-1.35+.1*i,-.675,1.16),0) for i in range(17)]
kasten((.2,.7,.22),mat('fff0b8',licht=2.5),TX_,(-.2,0,2.24),.04); text('TAXI',.2,SW_,TX_,(-.09,0,2.24),(pi/2,0,pi/2)); text('TAXI',.3,SW_,TX_,(-.6,-.675,.92))
o=licht('SPOT',(1.95,0,1.0),(9,0,.3),900,'ffe9b0',.2); o.parent=TX_; o.data.spot_size=1.1; o=licht('POINT',(.6,-1.0,1.75),(0,0,0),22,'ffe2b8',.25); o.parent=TX_; SPR=Teile(60,SN); STE_=Teile(12,mat('ffe14a',licht=5)); RA2=Teile(24,rauch('aab0ba',.4))
# ---------- PARK
kulisse('park'); r=random.Random(9); n=26; vs=[(-9+18*i/n,-6+14*j/n,.09*sin(i*1.1+j*.6)+.07*sin(j*1.3-i*.4)) for j in range(n+1) for i in range(n+1)]; mesh(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],SN)
RI=mat('2e2320',.9,noise=.3,skal=20)
def baum(x,y,s):
    def ast(p,d,l,rr,k):
        q=p+d*l; mi=(p+q)/2+V((r.uniform(-1,1),r.uniform(-1,1),0))*l*.08; rohr(bogen(p,mi,q,5),[mix(rr,rr*.6,i/4) for i in range(5)],RI)
        if k: [ast(q,(d+V((r.uniform(-.8,.8),r.uniform(-.5,.5),r.uniform(-.1,.5)))).normalized(),l*r.uniform(.6,.8),rr*.6,k-1) for _ in range(3)]
    ast(V((x,y,-.1)),V((0,0,1)),1.5*s,.14*s,3)
for x,y,s in((-2.4,3.2,1.1),(2.3,4.4,1.3),(-.4,6.5,1.4),(4.5,3,1.),(-5,5,1.2)): baum(x,y,s)
BK=mat('5a3a22',.6,noise=.2); [kasten((1.8,.13,.05),BK,None,(1.7,2.1+.15*i,.5),.015) for i in range(3)]; [kasten((1.8,.05,.13),BK,None,(1.7,2.55,.68+.17*i),.015) for i in range(3)]; [kasten((.07,.5,.5),mat('17191d',.4),None,(1.7+q,2.25,.22),.02) for q in(-.75,.75)]; kasten((1.8,.4,.08),SN,None,(1.7,2.25,.56),.04)
rohr([(-1.5,2.4,0),(-1.5,2.4,3.2)],.05,mat('1a1d22',.4,metall=.6)); kugel((.18,.18,.23),mat('ffdf9e',licht=11),None,(-1.5,2.4,3.4)); licht('POINT',(-1.5,2.0,3.2),(0,0,0),260,'ffc57a',.2); licht('AREA',(3,-4,6),(0,0,.5),520,'86adff',3); licht('AREA',(-3.5,-3,2.4),(0,0,.8),170,'ffe6cc',1.5); licht('AREA',(1,5,5),(0,0,1),160,'6f9dff',2)
SP=Teile(120,mat('ffffff',.9,licht=.4)); SPA=Teile(80,SN); EI=leer(); dreh(weich([(0,0),(.13,0),(.14,.02),(.19,.34),(.2,.35),(.18,.34),(.125,.03),(0,.03)],2),mat('9aa3ad',.3,metall=.9),EI,32); EIW=dreh([(0,.3),(.172,.3)],mat('5fb7ea',.05,licht=.3),EI,32); WAS=rohr([(0,0,0)]*9,[.04,.07,.08,.085,.085,.09,.1,.12,.15],mat('8fd4f7',.05,alpha=.75,licht=.25)); WTR=Teile(70,mat('9fdcff',.05,alpha=.8,licht=.3)); HAU=leer(); [kugel((.45,.3,.12),SN,HAU,(x,y,.02)) for x,y in((-.7,-.35),(0,-.42),(.7,-.35),(-.95,.1),(.95,.1),(.3,.4),(-.4,.4))]
KRI=[]; 
for i in range(16): g=leer(); a=r.uniform(.08,.2); dreh([(0,a*1.6),(a*.35,a),(a*.4,0),(0,-.05)],IM,g,6); g.location=(r.uniform(-.95,.75),r.uniform(-.35,-.05) if i%2 else r.uniform(.05,.3),.25+r.uniform(0,.2)); g.rotation_euler=(r.uniform(-.7,.7),r.uniform(-.7,.7),0); KRI.append(g)
# ---------- ZIMMER (Krankenhaus / Gas)
kulisse('zimmer'); WAN=mat('b9d3d0',.85,noise=.05,skal=3); flaeche((-4,2,0),(4,2,0),(4,2,5),(-4,2,5),WAN); kasten((8,.05,1.15),mat('6fa39c',.7,noise=.06,skal=3),None,(0,1.98,.57),0)
for i in range(9):
    for j in range(8): kasten((.69,.69,.03),mat('dfe3df' if (i+j)%2 else '7b9a96',.25),None,(-2.8+.7*i,1.6-.7*j,-.015),.006)
ME=mat('e8eaec',.25,metall=.4); BE=leer(); kasten((2.5,1.15,.22),mat('ffffff',.9,noise=.04),BE,(0,0,.62),.08); [rohr([(x,-.55,.0),(x,-.55,h),(x,-.45,h+.12),(x,.45,h+.12),(x,.55,h),(x,.55,0)],.035,ME,BE) for x,h in((-1.35,1.25),(1.35,.95))]; [rohr([(x,y,.42),(x,y,h)],.018,ME,BE) for x,h in((-1.35,1.35),(1.35,1.05)) for y in(-.3,-.1,.1,.3)]; kasten((2.6,.9,.08),ME,BE,(0,0,.45),.02); kugel((.3,.42,.13),mat('ffffff',.95,noise=.04),BE,(-.93,0,.8)); DEC=leer(BE); kasten((1.35,1.24,.42),mat('7fa9cf',.95,noise=.15,skal=14),DEC,(.42,0,.86),.19); kasten((.22,1.26,.44),mat('f5f5f2',.95),DEC,(-.24,0,.865),.1)
GIP=leer(); rohr([(0,0,0),(.4,0,.42),(.62,0,.72)],[.12,.12,.13],W_,GIP); kugel((.1,.09,.17),W_,GIP,(.6,0,.86)); rohr([(.58,0,.95),(.58,0,3.2)],.012,mat('8a8f94',.4),GIP); GIP.location=(.55,-.15,.95)
FE=leer(); kasten((1.3,.06,1.5),mat('bfe2ff',licht=1.3),FE,(.95,1.96,2.35),0); [kasten(g,mat('f4f4f0',.6),FE,p,.02) for g,p in(((1.45,.12,.1),(.95,1.92,3.1)),((1.45,.2,.1),(.95,1.9,1.6)),((.1,.12,1.5),(.25,1.92,2.35)),((.1,.12,1.5),(1.65,1.92,2.35)),((.05,.1,1.5),(.95,1.93,2.35)),((1.3,.1,.05),(.95,1.93,2.35)))]
KAL=leer(); kasten((.62,.05,.72),W_,KAL,(0,0,0),.02); kasten((.62,.056,.16),mat('c23a2a',.6),KAL,(0,0,.29),.02); KZ=[text('WOCHE\n%d'%i,.17,mat('22252a',.7),KAL,(0,-.03,-.07)) for i in(1,2,3)]; KAL.location=(-.75,1.93,2.35); KBL=[kasten((.6,.01,.55),W_,None,(0,0,-5),0) for _ in(1,2)]
LA=leer(); rohr([(0,0,-.5),(0,0,-.1),(0,-.1,0)],.02,mat('b8903a',.25,metall=1),LA); dreh([(.02,0),(.07,.05),(.08,.17),(.06,.17),(.05,.05),(0,.02)],mat('ffe9b8',.2,alpha=.4),LA).location=(0,-.1,.02); FLA=kugel((.028,.028,.06),mat('ffc04a',licht=22),LA,(0,-.1,.1)); LA.location=(.1,1.9,2.2); SCHL=rohr([(.1,1.75,1.75),(.1,1.3,1.2),(-.3,.95,.6),(-.7,.8,1.0),(-.85,.45,1.25)],.028,mat('7a4a2a',.6)); GASW=Teile(34,rauch('8fe070',.14,.3))
L1=licht('AREA',(-2,-3,3.6),(0,0,.8),190,'fff4e2',2.); L2=licht('AREA',(2.5,-1.5,2.6),(0,0,.8),70,'bcd8ff',1.5); L3=licht('POINT',(.1,1.5,2.35),(0,0,0),0,'ffb050',.1); HUT=leer(); 
# ---------- FRIEDHOF
kulisse('grab'); ER=mat('3a2a1e',1,noise=.4,skal=10); GR=mat('33422f',.95,noise=.35,skal=9); n=20
mesh([(-6+12*i/n,-3+11*j/n,.05*sin(i*1.3)*cos(j)) for j in range(n+1) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],GR)
ST=mat('8b9096',.9,noise=.25,skal=8)
def stein(x,y,s,q=0,t=None):
    g=leer(); kasten((.8,.17,.8),ST,g,(0,0,.4),.0); o=dreh([(0,-.09),(.4,-.09),(.4,.09),(0,.09)],ST,g,40); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); o.rotation_euler=(pi/2,0,0); o.location=(0,0,.8); kasten((1,.34,.14),ST,g,(0,0,.05),.03); g.location=(x,y,0); g.scale=(s,)*3; g.rotation_euler=(0,q,q)
    if t: text(t,.15,mat('1d2024',.9),g,(0,-.095,.72))
stein(-.62,1.0,1.35,0,'MICHAEL\nMALLOY\n1933'); [stein(*a) for a in((-2.6,2.6,1,.1),(1.9,2.9,1.1,-.08),(.5,4.2,.9,.05),(-1.3,5,1,-.06),(3.2,4.6,1,.1))]; r=random.Random(5); baum(2.6,5.5,1.3); baum(-3.4,5,1.1)
kugel(.9,mat('f4f0d8',licht=2.2),None,(1.9,14,7.2)); kugel((.95,.75,.3),ER,None,(1.35,.75,.0)); dreh([(0,.012),(.95,.012)],mat('120c08',1),None).scale=(.95,.62,1); licht('AREA',(3,3,6),(0,0,.5),800,'8fb2ff',2.5); licht('AREA',(-3,-4,3),(0,0,1),260,'ffe0c0',2); LAT=leer(); dreh([(.1,0),(.1,.03),(.07,.05),(.07,.24),(.1,.26),(.03,.33),(0,.33)],mat('ffcf70',licht=5),LAT,16); LAT.location=(-1.0,-.35,.02); licht('POINT',(-.95,-.55,.45),(0,0,0),80,'ffb050',.1)
SAR=leer(); kasten((1.5,.7,.35),mat('6b4326',.5,noise=.2,skal=8),SAR,(0,0,0),.04); DEK=leer(SAR); kasten((1.56,.76,.07),mat('7a4e2c',.4,noise=.2,skal=8),DEK,(0,0,.2),.03); [kasten(g,mat('d9b04a',.2,metall=1),DEK,p,.01) for g,p in(((.42,.05,.02),(-.1,0,.245)),((.05,.26,.02),(-.2,0,.245)))]
SCF=leer(); rohr([(0,0,0),(0,0,1.0)],.022,mat('a87848',.5),SCF); rohr([(-.07,0,1.),(.07,0,1.)],.022,mat('a87848',.5),SCF); kasten((.22,.03,.28),mat('8d959c',.25,metall=.9),SCF,(0,0,-.1),.012); ERD=Teile(46,ER)
# ---------- KNAST
kulisse('knast'); flaeche((-5,-5,0),(5,-5,0),(5,2,0),(-5,2,0),mat('4a4d52',.6,noise=.2,skal=3)); flaeche((-5,1.6,0),(5,1.6,0),(5,1.6,6),(-5,1.6,6),ziegel('565b62','60666e','3a3d42',2.2)); GI=leer(); [rohr([(-2.6+.26*i,-.95,0),(-2.6+.26*i,-.95,3.4)],.028,mat('23262b',.25,metall=.9),GI) for i in range(21)]; [kasten((5.6,.07,.09),mat('23262b',.25,metall=.9),GI,(0,-.95,z),.01) for z in(.35,2.9)]
K1=licht('AREA',(0,-1.2,4.6),(0,0,.8),230,'ffe9c4',1.2); K2=licht('AREA',(-2.6,-4,2.6),(0,0,1.),120,'a9c6ff',1.6); BLZ=licht('AREA',(0,-3,4),(0,0,1),0,'bfe4ff',3); FUK=Teile(70,mat('bfeaff',licht=16)); RA3=Teile(40,rauch('a0a5ac',.3)); HU=[]
for n_,x in(('melone',-.95),('fedora',-.32),('kappe',.32),('fedora',.95)):
    g=leer(); X=mat({'melone':'17171b','fedora':'4a4038','kappe':'3a3f30'}[n_] if x<.9 else '2a2020',.85,noise=.2,skal=70); prof={'melone':[(0,.31),(.14,.3),(.255,.2),(.285,.08),(.3,.03),(.36,.015),(.43,.04)],'fedora':[(0,.25),(.1,.29),(.2,.3),(.26,.22),(.3,.05),(.38,.0),(.47,.04)],'kappe':[(0,.2),(.2,.19),(.34,.12),(.355,.06),(.32,.02),(.3,0)]}[n_]; dreh(weich(prof),X,g); g.location=(x,0,0); HU.append((g,x))
# =================== Spielszenen: f(u=Sekunden, p=0..1, d=Dauer, t=Filmzeit)
def bar_leer():
    for g in[KAN,DOS,FA,VER,STP,SW,TEL,STR,STG,KRU]+BARX+FLI: zeig(g,False)
    for g in[GL,GG]+STAP: g.setz((0,0,-9),an=False)
    for q in(PUL,TRO,BLA,FUN,RAU,SCHEIN,SF): q.setz(None)
    TL.data.energy=0; zeig(TI,True); TI.location=(0,-.78,0)
def eis(an): zeig(EIS,an); zeig(EIS2,an)
def drauf(o,p,rot=(0,0,0),an=True): o.location=p; o.rotation_euler=rot; zeig(o,an)
TH=dict(hl=(-.34,-.5,.86),hr=(.34,-.5,.86))
def gluck(t): return .5+.5*sin(t*13)
def trinkpose(k,t,kau=0): # k: 0 Tisch, 1 am Mund
    return dict(hr=mix((.3,-.55,.95),(.14,-.5,1.55),k),hl=(-.34,-.48,.87),kopf=(mix(.05,-.32,k),0,0),lean=mix(.05,-.12,k),mund=(mix(.03,.075,k),mix(.13,.06,k),mix(.9,0,k)),lid=mix(.3,.8,k),braue=(mix(.3,.8,k),.1),squash=1+.012*sin(t*13)*k)
def glas_an(G,F,k,voll): p=F.handw(1); G.setz(p+V((-.05-.05*k,-.09+.01*k,-.08+.03*k)),rx=-1.75*k,voll=voll)
def sz_treffer(u,p,d,t): strasse_treffer(u+.25,d,t)
def taxi(x,y=-.6,rz=0,t=0,n=0): TX_.location=(x,y,.02*sin(t*30)); TX_.rotation_euler=(0,n,rz); [setattr(g,'rotation_euler',(0,x/.36,0)) for g in RD]; zeig(TX_,True)
def strasse_treffer(u,d,t,T=.38):
    SS_.setz(schnee(t,6,-3,4,5)); x=-1.9-(T-u)*13 if u<T else -1.9+(u-T)*mix(3,1.2,S(0,.8,u-T)); taxi(x,-.5,0,t,.05*S(T,T+.2,u)*(1-S(T+.3,T+.9,u)))
    if u<T: MA.pose(pos=(.35,-.5,0),rot=.35-1.2*S(.1,.3,u),mund=(.02+.12*S(.12,.3,u),.13,.9-1.6*S(.12,.3,u)),lid=.35-.35*S(.1,.25,u),ulid=0,braue=(1.5*S(.1,.25,u),-.4),hl=(-.45,-.3,1.0+.5*S(.15,.35,u)),hr=(.45,-.3,1+.5*S(.15,.35,u)))
    else:
        v=u-T; h=v*(1.0 if v<.12 else 1); z=4.6*h-3.3*h*h; MA.pose(pos=(.35+2.6*v,-.5-1.6*v,max(0,z)),rot=.5,rx=-7.2*v,ry=2.4*v,mund=(.17,.14,-.6),lid=0,braue=(1.6,-.5),hl=(-.6,.1+.2*sin(v*22),1.35+.15*cos(v*20)),hr=(.6,.1+.2*cos(v*22),1.35+.15*sin(v*20)),fl=(-.35,-.3+.2*sin(v*18),.1),fr=(.35,.25*cos(v*18),.05),blick=(.5*sin(v*20),0))
    SPR.setz(spritz(u-T,(-.0,-.6,.4),4.5,6,1.1,.06,.02)); STE_.setz((lambda i,z:(V((.3,-.7,1.1))+V((cos(i*.52),-.3,sin(i*.52)))*(u-T)*4.5,.07*(1-(u-T)/.45),(0,0,u*9)) if 0<u-T<.45 else None)); RA2.setz(lambda i,z:(V((x-2-z[0]*1.5,-.6+z[1]-.5,.2+z[2]*.5)),.15+.2*z[3]) if u<1.5 else None)
    w=3*exp(-max(0,u-T)*5) if u>T else .15; k=S(T,T+.8,u); kam(mix((1.1,-6.2,1.5),(1.6,-6.8,1.9),k),mix((-.2,-.4,1.15),(1.0,-1.2,1.75),k),34,roll=.05*k,wack=w,t=t)
def sz_lacher(u,p,d,t):
    bar_leer(); eis(False); l=huepf(u,2.6); e=S(0,.25,u); MA.pose(rot=.05,lean=-.1*l,bob=.03*l,kopf=(-.16*l,.08*sin(u*4),.06*sin(u*3)),mund=(.12+.06*l,.15,1),lid=.45+.4*l,ulid=.3*l,braue=(.9,.2),hr=mix((.35,-.4,.95),(.42,-.5,1.62+.05*sin(u*8)),e),hl=(-.38,-.45,.9),squash=1+.03*l)
    q=MA.handw(1); GL.setz(q+V((-.03,-.1,-.05)),ry=.12*sin(u*8),voll=.75); TRO.setz(spritz((u-.25)%.8,q+V((-.03,-.1,.12)),.9,4,.6,.012)); RAU.setz(lambda i,z:(V(((z[0]-.5)*.6+.1*sin(t*2+i),.05+z[1]*.2,1.5+((z[2]+u*.35)%1)*1.3)),.05+.12*((z[2]+u*.35)%1))); kam(mix((.25,-4.3,1.55),(.1,-3.1,1.6),S(0,d,u)),(.02,0,1.5),50,t=t)
def sz_strasse(u,p,d,t):
    SS_.setz(schnee(t,6,-3,4,6)); taxi(-14+u*.8,-.9,0,t); SPR.setz(None);STE_.setz(None);RA2.setz(None); L=lauf(u,1.1,.22); L['roll']=.16*sin(u*3.4); L['hr']=(.4,-.42,1.35+.1*sin(u*7)); MA.pose(pos=(-1.6+u*.75,1.2,.02),rot=.75,kopf=(-.1,.15*sin(u*3.4),0),mund=(.04+.1*gluck(u),.12,.8),lid=.55,braue=(.8,.1),**L)
    k=S(0,d,u); kam(mix((.2,-7.5,5.2),(-.5,-3.4,1.7),k),mix((-.3,2.5,3.2),(-.5,2,1.75),k),32,t=t)
PLAT=[(0,.42,0),(-.62,.28,.25),(.62,.28,-.25),(-1.02,-.3,.75),(1.02,-.3,-.75)]
def bande(u,t,evil=1,blick=None):
    for i,(f,(x,y,r_)) in enumerate(zip(BANDE,PLAT)):
        l=huepf(u+i*.13,2.7)*evil; f.pose(pos=(x,y,0),rot=r_,lean=.14+.05*l,bob=.02*l,kopf=(.06-.12*l,.05*sin(u*2+i),0),mund=(.03+.1*l,.13,.95),lid=.32,braue=(-.45,1.),blick=blick or(-.3*x,-.2),hl=(-.1+.05*sin(u*9+i),-.42,1.02),hr=(.1-.05*sin(u*9+i),-.42,1.03),squash=1+.02*l)
def sz_bande(u,p,d,t):
    bar_leer(); bande(u,t); drauf(VER,(0,-.78,.81),(0,0,.1)); k=S(0,d,u); GL.setz((-.42,-.6,.8),voll=.6); kam(mix((.0,-5.4,2.4),(0,-4.4,2.05),k),(0,0,1.32),33,t=t)
def sz_vertrag(u,p,d,t):
    bar_leer(); bande(u,t,.6,blick=(0,-.7)); drauf(VER,(0,-.8,.81),(0,0,.04)); T=.5; z=mix(.55,.0,S(T-.16,T,u)) if u<T else .7*S(T+.12,T+.5,u); drauf(STP,(-.02+.25*S(T+.2,T+.6,u),-1.09,.82+z),(0,0,.16)); zeig(STE,u>=T); BO.pose(pos=(.2,.42,0),rot=0,lean=.3,mund=(.05,.13,1),lid=.3,braue=(-.5,1),hr=(.1,-.6,1.25),hl=(-.3,-.5,.9))
    SCHEIN.setz(lambda i,z:(V(((z[0]-.5)*1.5+.12*sin(t*3+i),-.8+(z[1]-.5)*.9,max(.825+.004*i,2.6+z[2]*1.2-(u-T-.1)*2.4))),.075,(.5*sin(t*4+i)*(2.6+z[2]*1.2-(u-T-.1)*2.4>.9),.4*cos(t*3+i)*(2.6+z[2]*1.2-(u-T-.1)*2.4>.9),z[3]*6)) if u>T+.1 else None); kam((0,-1.75+.1*p,2.45-.15*p),(0,-.78,.82),40,wack=1.2*exp(-(u-T)*9) if u>T else 0,t=t)
def giess(G,FL_,STR_,u,a,b,ziel,tr,farbe=None):   # Gefäß FL_ kippt und füllt Glas
    k=S(a-.25,a,u)*(1-S(b,b+.25,u)); e=S(0,a-.25,u); return k,S(a,b,u)
def sz_schnaps(u,p,d,t):
    bar_leer(); a,b=.75,d-.35; f=S(a,b,u); k=S(a-.3,a,u)*(1-S(b,b+.2,u)); GL.setz((.02,-.95,.8),voll=1.05*f); BO.pose(pos=(.78,-.12,0),rot=-.55,lean=.12,kopf=(.1,0,-.1),mund=(.02,.13,1),lid=.35,braue=(-.4,1),blick=(-.5,-.4),hl=(-.38,-.62,1.32+.08*k),hr=(.3,-.3,.95))
    MA.pose(pos=(-.42,.05,0),rot=.12,lean=.1+.05*f,bob=.02*huepf(u,3),kopf=(.12,.0,.12),mund=(.03+.05*f,.14,1),lid=.1,braue=(1.2,.2),blick=(.4,-.6),hl=(-.25+.05*sin(u*14),-.5,.98),hr=(.1-.05*sin(u*14),-.5,1.0))
    q=BO.handw(0); g=V((.02,-.95,.8)); tip=V((.05,-.95,1.27)); o=tip-V((-sin(2.05*k)*.41,0,cos(2.05*k)*.41)); drauf(FA,mix(tuple(q-V((0,.07,.15))),tuple(o),S(.05,.5,u)),(0,-2.05*k,0)); zeig(STR,.0<f<1)
    if 0<f<1: setz(STR,[mix(tuple(tip),(.02,-.95,.83+.14*f),i/5) for i in range(6)])
    TRO.setz(spritz((u-a)%.3,(.02,-.95,.83+.14*f),.35,3,.3,.007) if 0<f<1 else None); kam(mix((-.1,-3.7,1.75),(-.02,-2.7,1.45),S(0,d,u)),(.05,-.3,1.22),42,t=t)
def sz_trinkt(u,p,d,t):
    bar_leer(); n=22; tk=.24; k=.5-.5*cos(2*pi*u/tk/1.4); MA.pose(rot=.0,**trinkpose(k,t)); glas_an(GL,MA,k,1-S(.4,1,k)); j=int(cl(u/d*1.15)*n)
    for i in range(n):
        s=i%2; r_=i//2; px=(-.47 if s==0 else .47)+.0; x=px+(.075*((r_%3)-1)); z=.8+.2*(r_//3); a=(u/d*1.15*n-i); STAP[i].setz((x,-.83+.05*(r_%3==1),z+max(0,.35*(1-a*2.5))),voll=.0,ry=.05*sin(t*9+i)*(z>1.1),an=i<j+1 and a>0)
    BO.pose(pos=(.95,.75,0),rot=-.35,mund=(.02+.2*S(.2,.8,u),.1,-.4),lid=.0,braue=(1.5*S(.2,.6,u),-.4),kopf=(0,0,-.2),blick=(-.5,0),hl=(-.25,-.3,1.5),hr=(.25,-.3,1.5)); G3.pose(pos=(-.95,.75,0),rot=.35,mund=(.02+.16*S(.4,1,u),.1,-.4),lid=0,braue=(1.4,-.4),blick=(.5,0)); kam(mix((0,-4.6,1.6),(0,-3.7,1.5),p),(0,0,1.32),42,t=t)
def sz_frost(u,p,d,t):
    bar_leer(); a,b=.8,d-.25; f=S(a,b,u); k=S(a-.35,a,u); GG.setz((-.05,-.95,.8),voll=1.05*f); BO.pose(pos=(.62,.0,0),rot=-.35,lean=.2,kopf=(.12,0,-.1),mund=(.03+.07*huepf(u,2.5),.14,1),lid=.38,braue=(-.5,1.1),blick=(-.2,-.5),hl=(-.32,-.6,1.36+.05*k),hr=(.28,-.42,1.0)); MA.pose(pos=(-.75,.35,0),rot=.4,kopf=(0,0,.1),mund=(.0,.12,.9),lid=.2,braue=(.7,0),blick=(.5,-.4),**TH)
    tip=V((.0,-.95,1.24)); an=1.75*k; loc=V((.1,0,.36)); R=Euler((0,-an,0)).to_matrix(); o=tip-R@loc; o2=V((.2,-.95,1.0+.18*S(0,.4,u))); drauf(KAN,tuple(o2.lerp(o,k)),(0,-an,0)); zeig(STG,0<f<1)
    if 0<f<1: setz(STG,[mix(tuple(tip),(-.05,-.95,.83+.14*f),i/5) for i in range(6)])
    BLA.setz(lambda i,z:(V((-.05+(z[0]-.5)*.12,-.95+(z[1]-.5)*.1,.95+((z[2]+u*.8)%1)*.45)),.018*(1-((z[2]+u*.8)%1))) if f>.1 else None); kam(mix((.15,-3.1,1.5),(.05,-2.5,1.3),S(0,d,u)),(.08,-.4,1.18),42,t=t)
def sz_nocheins(u,p,d,t):
    bar_leer(); a=.42; k=S(0,.12,u)*(1-S(a,a+.15,u)); v=u-a-.1; z=.02*sin(t*60)*exp(-max(0,v)*3)*(v>0); P=trinkpose(k,t)
    if v>0: P.update(kopf=(-.05,.25*sin(t*40)*exp(-v*5),.0),mund=(.05+.1*huepf(v,3),.15,1),lid=0 if v<.3 else (.2,.2),braue=(1.6*exp(-v*2)+.4,.2),hl=(-.42,-.5,mix(.9,1.72+.04*sin(u*9),S(.1,.35,v))),hrl=(-.1,0,0) if v>.2 else None,blick=(.3*sin(t*30)*exp(-v*4),0),squash=1+.12*(feder(v,3,5)-1))
    MA.pose(rot=0,**P); q=MA.handw(1)
    if v<0: glas_an(GG,MA,k,1-S(.1,a,u))
    else: GG.setz((.3,-.72,.8),voll=0)
    BLA.setz(lambda i,zz:(V((zz[0]*.3-.15+.1*sin(t*3+i),-.45-.2*zz[1],1.52+(v-zz[2]*.5)*.9)),.02+.035*zz[3]) if v>zz[2]*.5 else None); kam(mix((0,-3.4,1.55),(0,-2.8,1.58),p),(0,0,1.5),46,wack=.6*exp(-v*5) if v>0 else 0,t=t)
def sz_gift(u,p,d,t):
    bar_leer(); b=d-.15; sh=.05*sin(u*32)*(u>.3); GL.setz((-.12,-.95,.8),voll=.8); BO.pose(pos=(.55,-.02,0),rot=-.3,lean=.18,kopf=(.1,0,-.05+.1*sin(u*5)),mund=(.05+.09*huepf(u,3),.14,1),lid=.3,braue=(-.5,1.1),blick=(-.2,-.5),hl=(-.38,-.55,1.42+sh),hr=(.28,-.4,1.05)); MA.pose(pos=(-.72,.3,0),rot=.35,mund=(.0,.12,.9),lid=.3,braue=(.7,0),blick=(.4,-.4),**TH)
    q=V((.0,-.97,1.33+sh)); drauf(DOS,tuple(q-V((-.05,0,.0))),(0,-1.9,0)); PUL.setz(lambda i,z:(V((-.12+(z[0]-.5)*.07,-.96+(z[1]-.5)*.05,1.3-((z[2]+u*2.2)%1)*.42)),.007) if u>.3 else None); kam(mix((.0,-3.0,1.45),(-.05,-2.35,1.28),S(0,d,u)),(.02,-.4,1.17),42,t=t)
def sz_nichts(u,p,d,t):
    bar_leer(); b=1 if (.35<u<.45 or .6<u<.7) else 0; s=S(.75,1.,u); GL.setz((.3,-.72,.8),voll=0); MA.pose(rot=0,lid=max(b,.12),mund=(.0,.1,.1+.7*s),braue=(.3+.7*s,0),kopf=(0,.12*s,0),hl=mix((-.34,-.5,.86),(-.52,-.4,1.18),s),hr=mix((.34,-.5,.86),(.52,-.4,1.18),s),bob=.03*s,hrl=(-1.2,0,0) if s>.5 else None,hrr=(-1.2,0,0) if s>.5 else None)
    for f,x,r_ in((BO,-.72,.3),(G2,.72,-.3)): f.pose(pos=(x,.7,0),rot=r_,mund=(.1,.08,-.7),lid=0,braue=(1.6,-.3),blick=(-x*.8,-.1),kopf=(.05,0,0))
    kam((0,-3.7+.25*p,1.55),(0,0,1.42),46,t=t)
def sz_brot(u,p,d,t):
    bar_leer(); drauf(TEL,(0,-.85,.8)); drauf(SW,(0,-.85,.825)); T=d-.55; au=1-S(T,T+.18,u); BRO.location=(-.02-.33*au,0,.09+.04*au); BRO.rotation_euler=(0,-2.4*au,0)
    BRO.location.z+=.12*sin(pi*S(T,T+.18,u)); 
    for i,g in enumerate(FISCH): v=u-.25-.16*i; zeig(g,v>-.25); g.location.z=.075+max(0,-v)*4+(.05*abs(sin(v*14))*exp(-v*7) if v>0 else 0); g.rotation_euler.y=.25*sin(t*9+i)*exp(-max(0,v)*2.2)
    for i,g in enumerate(NAG): v=u-1.35-.09*i; h=.11+max(0,-v)*4; zeig(g,-.3<v); a=i*2.4; g.location=(.13*cos(a),.08*sin(a),h); g.rotation_euler=(1.2*sin(a*3)+max(0,-v)*9,1.3*cos(a*2),a)
    for i,g in enumerate(FLI): a=t*(3+i*.7)+i*1.3; drauf(g,(.32*cos(a),-.85+.24*sin(a*1.3),1.1+.1*sin(a*2.1)),(0,0,a+pi))
    MA.pose(pos=(-.0,.05,0),rot=0,lean=.16,kopf=(.22,0,0),mund=(.05+.03*sin(u*6),.14,1),lid=.05,braue=(1.2,.1),blick=(0,-.8),hl=(-.46,-.55,.9),hr=(.46,-.55,.9)); kam(mix((.35,-2.9,2.0),(-.15,-2.35,1.75),S(0,d,u)),mix((0,-.55,1.05),(0,-.6,1.0),p),40,wack=.5*exp(-(u-T-.15)*8) if u>T+.15 else 0,t=t)
def sz_biss(u,p,d,t):
    bar_leer(); n=3; c=u*n/ max(.7,d-.35); i=min(n,int(c)); q=c-i; k=1-.5*S(.3,.6,q)+.5*S(.6,1,q) if i<n else 0; au=.13*(1-S(.75,1,q)) if i<n else 0; fe=i>=n; kau=sin(u*24)
    MA.pose(rot=0,lean=.05*k,kopf=(.05+.05*kau*(not fe),0,.03*sin(u*9)),mund=(max(.02,au if not fe else .1),.13 if not fe else .15,.4 if not fe else 1),lid=.2 if not fe else (.2,.95),braue=(.8,.2),hl=(-.17,-.52,1.28+.12*k) if not fe else (-.36,-.5,.88),hr=(.17,-.52,1.28+.12*k) if not fe else (.4,-.55,1.5),hrr=(0,1.2,0) if fe else None,squash=1+.02*kau)
    g=(MA.handw(0)+MA.handw(1))/2; s=max(.01,1-i*.33); drauf(SW,tuple(g+V((0,-.02,.05))),(-.5,0,0),i<n); BRO.location=(0,0,.09); BRO.rotation_euler=(0,0,0); SW.scale=(1,s,1); [zeig(x,i<n) for x in FISCH]; [zeig(x,i<n) for x in NAG]
    for j,x in enumerate(FISCH): x.location.z=.075
    for j,x in enumerate(NAG): a=j*2.4; x.location=(.13*cos(a),.08*sin(a),.11)
    PUL.setz(lambda j,z:(V(((z[0]-.5)*.35,-.42-.15*z[1],1.45+z[3]*.1+.3*(q*.6)-(q*1.6)**2)),.012+.012*z[2]) if (i>0 and q<.7) else None); zeig(SW,i<n); kam((0,-2.9+.25*p,1.5),(0,0,1.45),46,wack=.5*exp(-q*8)*(i>0),t=t)
def liegen(z=-.58,x=0,y=0,rot=pi/2): return dict(pos=(x,y,z),rot=rot,rx=-pi/2)
def park_aus():
    for q in(SP,SPA,WTR): q.setz(None)
    zeig(EI,False); zeig(WAS,False); zeig(HAU,False); [zeig(g,False) for g in KRI]
def sz_schnee(u,p,d,t):
    park_aus(); eis(False); SP.setz(schnee(t,3.5,-3.5,4,4.5)); T=1.05; s=S(0,.9,u); sw=.35*sin(u*6)*(1-S(.85,T,u)); 
    for f,x,r_ in((BO,-.92,-.95),(G4,.92,.95)):
        l=lauf(u,2.,.1) if u<.7 else {}; 
        f.pose(pos=(x,.3,0),rot=(pi/2 if x<0 else -pi/2)*.75,lean=mix(.35,-.05,S(T,T+.3,u)),mund=(.06+.06*huepf(u,3),.13,.9 if u>T else -.3),lid=.3,braue=(-.4,1),blick=(0,-.5),hl=mix((-.2,-.5,.8),(-.1,-.42,1.1),S(T,T+.3,u)),hr=mix((.2,-.5,.8),(.1,-.42,1.12),S(T,T+.3,u)))
    v=max(0,u-T+.12); zz=mix(.12,.0,0)+1.3*v-4.9*v*v if v>0 else .12; zz=max(-.62,zz); im=zz<=-.6; y=-.22-.28*S(0,.35,v)
    MA.pose(pos=(0,y,zz+.03*sin(u*8)*(v==0)),rot=pi/2,rx=-pi/2,ry=.15*sw,mund=(.03+.05*gluck(u*.35),.1,.6),lid=1,braue=(.4,0),hl=(-.5,.1,1.3 if im else 1.7),hr=(.5,.1,1.3 if im else 1.7),fl=(-.25,0,0),fr=(.25,0,0)); zeig(HAU,im); HAU.location=(0,y,.05); SPA.setz(spritz(u-T-.42,(0,y,.12),3.6,6,1.2,.05,.05)); kam(mix((.4,-5.2,2.2),(-.1,-4.5,1.7),S(0,d,u)),(0,0,.9),38,wack=1.*exp(-(u-T-.42)*6) if u>T+.42 else 0,t=t)
def sz_eimer(u,p,d,t):
    park_aus(); SP.setz(schnee(t+2,3.5,-3.5,4,4.5)); y=-.5; a=.3; k=S(a-.2,a+.1,u); fr=S(a+.55,a+.95,u); BO.pose(pos=(-.1,.35,.05),rot=0,lean=.25+.1*k,mund=(.05+.1*huepf(u,3),.14,1),lid=.32,braue=(-.4,1),blick=(0,-.7),hl=(-.16,-.55,1.28),hr=(.16,-.55,1.28)); G4.pose(pos=(1.05,.5,0),rot=-.5,mund=(.05+.1*huepf(u+.2,3),.14,1),lid=.4,braue=(.3,.5),blick=(-.4,-.4),hr=(.2,-.4,1.1),hl=(-.2,-.4,1.12))
    zit=.012*sin(t*70)*fr; MA.pose(pos=(zit,y,-.6),rot=pi/2,rx=-pi/2,mund=(.0 if u<a+.2 else .07,.12,-.5),lid=1 if u<a+.25 else 0,braue=(.4+1*S(a,a+.3,u),-.2),hl=(-.45,-.1,1.0),hr=(.45,-.1,1.0),fl=(-.2,0,0),fr=(.2,0,0)); zeig(HAU,True); HAU.location=(0,y,.05)
    m=(BO.handw(0)+BO.handw(1))/2; drauf(EI,tuple(m+V((0,-.08,-.12))),(2.0*k,0,0)); tip=V(tuple(m+V((0,-.38,.0)))); zeig(WAS,a<u<a+.75); zeig(EIW,u<a+.3)
    if a<u<a+.75: q=S(a,a+.2,u); q0=S(a+.5,a+.75,u); setz(WAS,[tip.lerp(V((0,y-.12,.3)),mix(q0,q,i/8))+V((0,-.12*sin(pi*i/8),.0)) for i in range(9)])
    WTR.setz(spritz((u-a-.18)%.45,(0,y,.35),1.8,6,.45,.03) if a+.18<u<a+1. else None); [(zeig(g,fr>i/18),setattr(g,'scale',(max(.01,S(i/18,i/18+.15,fr)),)*3)) for i,g in enumerate(KRI)]
    for i,g in enumerate(KRI): g.location.y=y+(-.3 if i%2 else .12)+.02*(i%5); 
    kam(mix((-.7,-4.1,2.1),(-.4,-3.5,1.85),S(0,d,u)),(0,-.1,.85),38,t=t)
def sz_tuer(u,p,d,t):
    bar_leer(); eis(True); [zeig(g,True) for g in BARX]; zeig(TI,False); TL.data.energy=520*S(.0,.3,u); o=feder(u-.02,1.4,4); TUER.rotation_euler=(0,0,2.0*o if u>.02 else 0); SF.setz(lambda i,z:(V((1.3+(z[0]-.5)*1.3-((z[3]+u*.6)%1)*.8,2.4-((z[3]+u*.6)%1)*3.2,z[1]*2.3)),.012+.012*z[2])); x=S(.15,1.35,u); L=lauf(u,1.6,.25) if u<1.35 else dict(hl=(-.4,-.1,.8)); L['hr']=mix((.4,-.2,.9),(.45,-.35,1.75+.0),S(1.,1.3,u)); L['hr']=(L['hr'][0]+.09*sin(u*16)*S(1.1,1.3,u),L['hr'][1],L['hr'][2])
    MA.pose(pos=(mix(1.32,.55,x),mix(2.3,-.15,x),0),rot=-.25*(1-x),kopf=(0,.06*sin(t*50),0),mund=(.03+.1*huepf(u,2.6)*S(1,1.2,u),.15,1),lid=.15,braue=(1,.2),**L)
    s=S(.25,.45,u); BO.pose(pos=(-.55,-.2,0),rot=mix(0,.75,s),mund=(.02+.17*s,.1,mix(.8,-.6,s)),lid=.3*(1-s),braue=(1.7*s,-.4*s),blick=(.6*s,0),hl=mix((-.1,-.45,1.1),(-.45,-.35,1.5),s),hr=mix((.1+.05*sin(u*20),-.45,1.12),(.45,-.35,1.5),s),bob=.12*sin(pi*S(.3,.6,u)),kopf=(-.1*s,0,.2*s)); v=u-.42; GL.setz(tuple(BO.handw(0)+V((0,-.08,-.05))) if v<0 else (-.9,-.6,max(.05,1.25-4*v*v)),ry=0 if v<0 else 5*v,voll=0,an=v<.55); kam(mix((-.1,-5.2,1.65),(.0,-4.2,1.6),S(0,d,u)),(.1,0,1.3),37,t=t)
def sz_folgen1(u,p,d,t):
    eis(False); SS_.setz(schnee(t,6,-3,4,5)); SPR.setz(None);STE_.setz(None);RA2.setz(None); TX_.location=(1.2,mix(17,3.4,p**1.3)*0+0,0); x=mix(-17,-3.6,p**1.2); taxi(x,mix(.55,.1,p),0,t); k=S(.05,.3,u); MA.pose(pos=(.0,-.75,0),rot=pi/2,lean=.12*k,kopf=(0,.08*sin(u*5),0),mund=(.03+.1*gluck(u),.14,.9),lid=(.15,.15) if not .8<u<1.05 else (.1,1),braue=(.9,.2),hr=mix((.4,-.1,.8),(.16,-.62,1.32+.03*sin(u*16)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.4,-.15,.85)); kam((4.4-.4*p,-1.0,1.6),(0,-.6,1.42),38,wack=.35*p*p,t=t)
def sz_fahrer(u,p,d,t):
    SS_.setz(None);SPR.setz(None);STE_.setz(None); x=-3.2+u*2.6; taxi(x,-.6,0,t); G3.pose(pos=(x-.35,-.62,-.08+.02*sin(t*30)),rot=pi/2-.6,lean=.25,mund=(.07+.1*huepf(u,3.2),.15,.95),lid=.1,braue=(-.7,1.3),hl=(-.15,-.5,1.05),hr=(.15,-.5,1.08),kopf=(0,.06*sin(t*20),0),squash=.93); RA2.setz(lambda i,z:(V((x-2-z[0]*2.6,-.6+(z[1]-.5)*1.4,.15+z[2]*.7)),.12+.3*z[0])); SS_.setz(lambda i,z:(V((x+5-((z[0]+t*2.2)%1)*10,mix(-2.6,2,z[1]),z[2]*4)),(.12,.006,.006))); k=S(0,d,u); kam((x+mix(3.4,2.6,k),-4.6,mix(1.2,1.5,k)),(x+mix(.2,-.1,k),-.6,1.35),34,roll=.07,wack=.55,t=t)
def sz_rums(u,p,d,t):
    T=.3; v=(u-T)*1.45; SS_.setz(schnee(t,6,-3,4,5)); taxi(-2.2-(T-u)*15 if u<T else -2.2+v*mix(2.4,.7,S(0,1.2,v)),-.2,0,t,.06*(0<v<.3))
    if v<0: MA.pose(pos=(0.1,-.2,0),rot=.9,mund=(.03+.1*S(.0,.2,u),.13,-.3),lid=0,braue=(1.5,-.3),hr=(.45,-.3,1.2),hl=(-.45,-.3,1.2))
    else:
        vv=min(v,1.2); z=5.0*vv-4.17*vv*vv; h=max(-.6,z) ; bo=0 if v<1.2 else .35*abs(sin((v-1.2)*8))*exp(-(v-1.2)*5); MA.pose(pos=(.1+2.0*S(0,1.2,v),-.2-1.6*S(0,1.2,v),(z if v<1.2 else -.6+bo)-.6*S(.6,1.2,v)*(v<1.2)),rot=mix(.9,pi/2-.3,S(0,1.2,v)),rx=-pi/2-4*pi*(1-S(0,1.2,v)),mund=(.16 if v<1.3 else .05,.13,-.6 if v<1.3 else .9),lid=0 if v<1.25 else (.35,.7),braue=(1.6,-.4),hl=(-.6,.1+.25*sin(v*20)*(v<1.2),1.2),hr=(.6,.1+.25*cos(v*20)*(v<1.2),1.2),fl=(-.35,.25*sin(v*17)*(v<1.2),.05),fr=(.35,.25*cos(v*17)*(v<1.2),.05))
    SPR.setz(spritz(v,(0,-.3,.4),5,6,1.,.06,.02) if v<1.05 else spritz(v-1.2,(2.1,-1.8,.1),3,6,1,.05,.02)); STE_.setz(lambda i,z:(V((0,-.5,1.1))+V((cos(i*.52),-.3,sin(i*.52)))*v*5,.08*(1-v/.45),(0,0,u*9)) if 0<v<.45 else ((V((2.1+.38*cos(t*5+i*2.1)-.8,-1.8+.2*sin(t*5+i*2.1),.85)),.04) if v>1.25 and i<3 else None)); RA2.setz(None); k=S(0,1.3,v); kam(mix((.9,-6.4,1.5),(1.5,-6.6,1.7),k),mix((.0,-.3,1.4),(1.4,-1.4,1.0),k) if v>0 else (0,-.3,1.4),36,wack=3*exp(-v*5) if 0<v<1.2 else (1.*exp(-(v-1.2)*6) if v>1.2 else .2),t=t)
def zimmer_aus():
    BE.location=(0,0,0); zeig(KAL,False); zeig(FE,False); zeig(GIP,False); zeig(LA,False); zeig(SCHL,False); GASW.setz(None); L1.data.energy=190; L2.data.energy=70; L3.data.energy=0; [zeig(b,False) for b in KBL]
def sz_bett(u,p,d,t):
    zimmer_aus(); zeig(FE,True); zeig(KAL,True); zeig(GIP,True); j=min(2,int(u/d*3)); [zeig(o,i==j) for i,o in enumerate(KZ)]; GIP.rotation_euler=(.06*sin(t*4),0,0)
    for i,b in enumerate(KBL): v=u-(i+1)*d/3; zeig(b,0<v<.9); b.location=(-.75+.6*v+.1*sin(v*9),1.85-1.2*v,2.3+.5*v-2.2*v*v); b.rotation_euler=(-2*v,.8*sin(v*6),v)
    MV.pose(pos=(-.05,0,-.02),rot=pi/2,rx=-pi/2+.28,mund=(.02+.05*gluck(u*.5),.14,.95),lid=(.25,.25) if int(u*2.2)%3 else 1,braue=(.8,.1),blick=(.5,0),kopf=(.1,.0,.75),hl=(-.45,-.35,1.0),hr=(.42,-.45,1.25+.1*sin(u*12))); kam(mix((.1,-5.2,2.3),(-.05,-4.5,2.1),S(0,d,u)),(-.1,0,1.4),36,t=t)
def sz_zurueck(u,p,d,t):
    bar_leer(); k=S(.1,.45,u); MV.pose(rot=0,mund=(.04+.1*huepf(u,2.6),.15,1),lid=.2,braue=(1,.2),kopf=(-.05,.08*sin(u*5),0),hr=mix((.35,-.5,.9),(.42,-.5,1.62+.04*sin(u*10)),k),hl=(-.4,-.3,1.02)); q=MV.handw(1); GL.setz(q+V((-.03,-.1,-.05)),ry=.1*sin(u*10),voll=.02); h=MV.handw(0); drauf(KRU,(h.x-.12,h.y+.05,.0),(0,.08,0))
    for i,(f,x) in enumerate(((G2,-.95),(BO,.0),(G4,.95))): v=u-.55-.18*i; w_=S(0,.45,v); f.pose(pos=(x,.95,-.45*w_),rot=-x*.3,rx=-1.45*w_,mund=(.13,.1,-.6),lid=0 if v<.15 else 1,braue=(1.6,-.4),hl=(-.4,-.2,1.5),hr=(.4,-.2,1.5))
    kam(mix((0,-4.6,1.75),(0,-3.8,1.65),p),(0,0,1.36),42,t=t)
def sz_gas(u,p,d,t):
    zimmer_aus(); zeig(LA,True); zeig(SCHL,True); a=1-S(d-.9,d-.35,u); fl=(.8+.2*sin(t*17)*sin(t*7))*a; L1.data.energy=14+22*a; L2.data.energy=34; L3.data.energy=60*fl; zeig(FLA,a>.05); FLA.scale=(.028,.028,.06*(.7+.3*fl)); at=sin(u*2.6); MA.pose(pos=(-.05,0,-.03),rot=pi/2,rx=-pi/2+.14,mund=(.03+.03*at,.07,-.0),lid=1,braue=(.2,0),kopf=(.05,0,.55),hl=(-.3,-.35,1.0),hr=(.3,-.35,1.0),squash=1+.012*at)
    GASW.setz(lambda i,z:(V((mix(-1.9,1.9,(z[0]+t*.05)%1),mix(-.9,1.4,z[1]),.15+z[2]*1.7*S(0,1.4,u)+.08*sin(t+i))),(.42+.3*z[3])*S(0,1.,u-z[4]*.7+.4)) if u-z[4]*.7+.4>0 else None); kam(mix((.35,-4.6,2.3),(-.25,-3.6,1.95),S(0,d,u)),mix((0,0,1.35),(-.35,0,1.15),p),36,t=t)
def sz_tuscheln(u,p,d,t):
    bar_leer(); GL.setz((-.35,-.6,.8),voll=.5); STAP[0].setz((.35,-.62,.8),voll=.4); m=gluck(u*1.3); G5.pose(pos=(-.47,0,0),rot=.5,lean=.08,roll=.08,kopf=(0,.1,.2),mund=(.02+.09*m,.09,.3),lid=.3,braue=(.4,.5),blick=(.5,0),hr=(.12,-.42,1.5),hl=(-.3,-.45,.88),hrr=(-.4,.4,0)); G2.pose(pos=(.47,.05,0),rot=-.15,roll=-.04,kopf=(0,-.06,.0),mund=(.0+.13*S(.5,.9,u),.08,-.5),lid=.25*(1-S(.5,.8,u)),braue=(1.6*S(.4,.8,u),-.2),blick=(-.5,0),hl=(-.3,-.5,.88),hr=(.32,-.35,1.0+.5*S(.6,.9,u)))
    s=S(d*.45,d*.7,u); PO.pose(pos=(mix(1.7,.02,s),1.05,0),rot=0,mund=(.0,.1,-.3),lid=.25,braue=(-.1,.6),kopf=(0,.0,.15),blick=(-.3*sin(u*3),-.3),hl=(-.35,-.2,1.0),hr=(.32,-.25,1.55)); kam(mix((0,-3.7,1.6),(0,-3.1,1.58),p),(.02,0,1.42),42,t=t)
def sz_grab(u,p,d,t):
    f=1.15; q=(u*f)%1; a=S(0,.35,q); b=S(.4,.62,q); c=S(.7,1,q); st=a*(1-b); wu=b*(1-c); e=S(0,d,u); SAR.location=(.0,-.02,mix(-.42,.22,S(.45,.85,p))); o=S(.86,.97,p); DEK.location=(0,.35*o,.05*o); DEK.rotation_euler=(-1.15*o,0,0)
    PO.pose(pos=(.85,.55,.05),rot=-.75,lean=.15+.35*st-.1*wu,dreh_=.5*wu,mund=(.03+.05*wu,.1,-.4),lid=.15,braue=(.2,.6),kopf=(.1,0,0),blick=(-.3,-.5),hl=mix((-.05,-.5,.72),(.25,-.45,1.25),wu),hr=mix((.2,-.42,1.02),(.42,-.25,1.35),wu)); h1,h2=PO.handw(0),PO.handw(1); r_=(h2-h1).normalized(); SCF.location=h1-r_*.38; SCF.rotation_euler=r_.to_track_quat('Z','Y').to_euler(); v=q-.5; s0=h1-r_*.5
    ERD.setz(lambda i,z:(V((.35,.1,.7))+V((.9+z[0]*1.0,.2+z[1]*.6,1.6+z[2]*1.6))*v*1.3-V((0,0,5*(v*1.3)**2)),.03+.04*z[3]) if 0<v<.5 else None); kam(mix((-.6,-4.6,1.9),(-.15,-3.7,1.75),e),(.12,.3,1.0),38,wack=.4*exp(-(p-.9)*30) if p>.9 else 0,t=t)
XS=[-.98,-.5,0,.5,.98]
def knast_aus(): FUK.setz(None); RA3.setz(None); BLZ.data.energy=0; K1.data.energy=330; K2.data.energy=260; [zeig(g,False) for g,_ in HU]
def sz_knast(u,p,d,t):
    knast_aus(); z=mix(3.6,0,min(1,(u/.28)**2)); GI.location=(0,0,z); w=1.6*exp(-(u-.28)*7) if u>.28 else 0
    for i,(f,x) in enumerate(zip([BO,G2,G3,G4,G5],XS)): v=u-.28; s=S(0,.2,v); f.pose(pos=(x*1.12,-.05+.28*(i%2),0),rot=-x*.15,bob=.1*sin(pi*cl(v/.25)),mund=(.02+.12*s*(1-.5*S(.5,.9,v)),.1,mix(.6,-.8,s)),lid=.25*(1-s),braue=(1.4*s,-.6*s),blick=(.6*sin(u*7+i),0),kopf=(0,0,.25*sin(u*5+i*2)),hl=(-.2,-.6 if i%2==0 else -.4,1.3) if s>.5 else (-.4,-.1,.75),hr=(.2,-.6 if i%2==0 else -.4,1.3) if s>.5 else (.4,-.1,.75))
    kam(mix((0,-6.2,1.9),(0,-5.4,1.7),S(0,d,u)),(0,0,1.32),34,wack=w,t=t)
def sz_stuhl(u,p,d,t):
    knast_aus(); zeig(GI,False); T=.55; T2=T+.6; fk=T<u<T2; bl=(1 if sin(t*47)+sin(t*71)>.2 else 0) if fk else 0; K1.data.energy=330*(1 if u<T else (.1+.3*bl if fk else S(T2,T2+.4,u)*.85)); K2.data.energy=260*(1 if u<T else .25 if fk else .8); BLZ.data.energy=700*bl
    for i,(f,(g,x)) in enumerate(zip([BO,G2,G3,G4],HU)):
        if u<T2: zt=.03*sin(t*90+i)*fk; f.pose(pos=(x*1.08+zt,0,0),mund=(.02+.1*S(.2,.6,u) if not fk else .15,.11 if not fk else .15,-.7 if not fk else 0),lid=0,braue=(1.5,-.6),kopf=(0,.1*sin(t*80)*fk,.2*sin(u*5+i)*(not fk)),blick=(0,.6),hl=(-.35,-.1,.75) if not fk else (-.55,-.1,1.3),hr=(.35,-.1,.75) if not fk else (.55,-.1,1.3))
        else: f.pose(pos=(0,40,0))
        v=u-T2; zeig(g,v>=0); g.location=(x*1.08,-.02,max(0,1.75-5*v*v) if v>0 else 0); zz=v-.59; g.location.z+=.12*abs(sin(zz*10))*exp(-zz*7) if zz>0 else 0; g.rotation_euler=(.1*sin(v*9)*exp(-v*2),.12*sin(v*7+i)*exp(-v*2),0)
    FUK.setz(lambda i,z:(V((HU[i%4][1]*1.08,-.1,1.9))+V(((z[0]-.5)*2.4,(z[1]-.7)*1.4,1.6*z[2]))*((u*3+z[3])%1)*.6-V((0,0,1.4*((u*3+z[3])%1)**2)),.012+.012*z[4]) if fk else None); RA3.setz(lambda i,z:(V((HU[i%4][1]*1.08+(z[0]-.5)*.5,(z[1]-.5)*.4,.1+z[2]*.9+(u-T2)*.7)),(.2+.25*z[3])*(1-S(.3,1.3,u-T2))) if 0<=u-T2<1.3 else None); k=S(T2,T2+.6,u); kam(mix((0,-5.2,1.75),(0,-4.4,1.3),k),mix((0,0,1.3),(0,0,.75),k),34,wack=.9*fk,t=t)
def sz_folgen2(u,p,d,t):
    bar_leer(); eis(False); k=S(.05,.35,u); w=1 if 1.1<u<1.45 or 2.2<u<2.5 else .15; MA.pose(rot=0,lean=.06,bob=.015*sin(u*8),kopf=(0,.1*sin(u*3.5),0),mund=(.03+.1*gluck(u*.8),.15,1),lid=(.15,w),braue=(.9,.2),hr=mix((.35,-.5,.9),(.17,-.66,1.3+.03*sin(u*14)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=mix((-.35,-.5,.9),(-.45,-.45,1.55+.03*sin(u*6)),k)); q=MA.handw(0); GL.setz(q+V((.03,-.1,-.05)),ry=.12*sin(u*6),voll=.8); RAU.setz(None); FUN.setz(lambda i,z:(V(((z[0]-.5)*2.2+.1*sin(t*3+i),-.2+z[1]*1.2,3-((z[2]+u*.35)%1)*3)),.018,(t*4+i,t*3+i,i))); kam(mix((0,-3.9,1.55),(0,-3.0,1.56),S(0,d,u)),(0,0,1.45),46,t=t)
BES=dict(treffer='strasse M',lacher='bar M',strasse='strasse M',bande='bar B G2 G3 G4 G5',vertrag='bar B G2 G3 G4 G5',schnaps='bar B M',trinkt='bar B M G3',frost='bar B M',nocheins='bar M',gift='bar B M',nichts='bar M B G2',brot='bar M',biss='bar M',schnee='park M B G4',eimer='park M B G4',tuer='bar M B',folgen1='strasse M',fahrer='strasse G3',rums='strasse M',bett='zimmer V',zurueck='bar V G2 B G4',gas='zimmer M',tuscheln='bar G5 G2 P',grab='grab P',knast='knast B G2 G3 G4 G5',stuhl='knast B G2 G3 G4',folgen2='bar M')
WEL=dict(bar=('3a4a5a',.25),strasse=('2a4580',.8),park=('2a4a8a',.8),zimmer=('8fb0c0',.35),grab=('24407a',.9),knast=('5a6880',.6))
def bild(t):
    s=[x for x in SCH if x['t']<=t+1e-6][-1]; b=BES[s['n']].split(); an={b[0]}|{'F:'+x for x in b[1:]}
    for n,c in KUL.items(): c.hide_render=c.hide_viewport=n not in an
    welt(*WEL[b[0]]); 
    if 'M' in b[1:] and s['n'] not in('tuer',): eis(False)
    if s['n'] in('nocheins','biss') : pass
    SW.scale=(1,1,1); u=t-s['t']; d=s['e']-s['t']; globals()['sz_'+s['n']](u,u/d,d,t)
if __name__=='__main__':
    a=sys.argv; os.makedirs('roh/f',exist_ok=True)
    if a[1]=='plan': json.dump(dict(D=D,SCH=SCH,W=W),open('roh/plan.json','w')); print(D); [print(s['n'],round(s['t'],2),round(s['e']-s['t'],2)) for s in SCH]
    else:
        sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('KERNE',4))
        if a[1]=='probe':   # probe <teil/teile> <anteile...>
            i,n=map(int,a[2].split('/')); L=[(s['t']+(s['e']-s['t'])*float(q),f"roh/p_{k:02d}_{s['n']}_{q}.jpg") for k,s in enumerate(SCH) for q in a[4:] if a[3] in('alle',) or s['n'] in a[3].split(',')][i::n]; sc.render.resolution_percentage=int(os.environ.get('PROZ',40))
        else: sc.render.resolution_percentage=int(os.environ.get('PROZ',80)); i,n=map(int,a[2].split('/')); N=int(D*F); L=[(k/F,f'roh/f/{k:05d}.jpg') for k in range(N)]; L=L[N*i//n:N*(i+1)//n]; L=[x for x in L if not os.path.exists(x[1])]
        for t,f in L:
            z0=time.time(); bild(t); sc.render.filepath=os.path.abspath(f)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(f+'.tmp.jpg',f); print('B',f,round(time.time()-z0,1),flush=True)
