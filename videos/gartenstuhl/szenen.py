import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from helfer import *
EIN=[((1,0),'hook'),((2,0),'dunkel'),((3,0),'pilot'),((3,6),'augen'),((4,0),'kauf'),((4,5),'ballons'),((5,0),'plan_'),((6,0),'gewehr'),((7,0),'demo'),((8,0),'seil'),((9,0),'rakete'),((10,0),'hoch'),((11,0),'kalt'),((11,5),'duenn'),((12,0),'folgen1'),((13,0),'cockpit'),((13,3),'fenster_'),((14,0),'zielt'),((14,7),'peng_'),((15,0),'sinkt'),((15,4),'weg'),((16,0),'steuern'),((16,6),'wo'),((17,0),'leitung'),((17,4),'zack'),((18,0),'kratzer'),((19,0),'polizei'),((19,6),'strafe'),((20,0),'warum'),((21,0),'sitzen'),((22,0),'stuhl_'),((22,3),'museum'),((23,0),'frage'),((23,5),'folgen2')]
D,SCH,W=schnitt(EIN); F=30; wz=lambda s,w:W[s-1][w][1]
# ---------- Figuren
LA=fig('LA',haut='f0b48e',mantel='f0702a',hose='3f5f95',schuh='f4efe2',weste='f4efe2',haar='6a3f1e',hut='haar',bart='6a3f1e',nase=1.1,bauch=1.1); BRI=brille(LA)
FR=fig('FR',haut='d99c72',mantel='4fae5a',hose='4a4036',haar='20160f',hut='kappe',hutf='d63a2a',nase=1.2,bauch=1.25)        # Freund
DO=fig('DO',haut='f3c0a0',mantel='f4f6f8',hose='8fa3b5',haar='b9b4ab',hut='haar',krawatte='2f7d8a',nase=1.2)               # Arzt
P1=fig('P1',haut='f0bf9c',mantel='24345c',hose='24345c',hut='polizei',hutf='24345c',haar='b9b4ab',bart='b9b4ab',krawatte='15151a',nase=1.2,bauch=1.1)
P2=fig('P2',haut='a86e48',mantel='24345c',hose='24345c',hut='polizei',hutf='24345c',haar='20160f',krawatte='15151a',nase=1.3)
C1=fig('C1',haut='f0bf9c',mantel='c2a878',hose='8a7448',hut='ranger',hutf='8a7448',haar='8a5a2c',bart='8a5a2c',marke=True,krawatte='3a2416',bauch=1.35,nase=1.4)
C2=fig('C2',haut='8a5a3a',mantel='c2a878',hose='8a7448',hut='ranger',hutf='8a7448',haar='20160f',marke=True,krawatte='3a2416',bauch=.9,nase=1.2)
OM=fig('OM',haut='f3c0a0',mantel='8a6ac0',hose='8a6ac0',haar='d8d4cc',hut='',nase=.9,schuh='a8352c',bauch=1.15); frisur(OM,'d8d4cc')
ALLE=[LA,FR,DO,P1,P2,C1,C2,OM]; AL=mat('d5dade',.25,metall=.7)
HS=[mat('15151a',.4)]; [(rohr([V(gesicht(0,0,0))*0+V((.34*cos(a),.02,.06+.36*sin(a))) for a in [pi*i/12 for i in range(13)]],.022,HS[0],f.kopf),[kugel((.05,.09,.1),HS[0],f.kopf,(sg*.33,.0,-.0)) for sg in(-1,1)],rohr([(-.33,-.03,-.05),(-.28,-.28,-.2),(-.1,-.36,-.2)],.012,HS[0],f.kopf)) if (AKT.__setitem__(0,KUL[n]) or True) else 0 for f,n in((P1,'P1'),(P2,'P2'))]
# ---------- Gartenstuhl (Ursprung am Boden), Ballons, Gewehr; alles hängt an GON
kulisse('GON'); GON=leer(); ST=leer(GON)
for sg in(-1,1):
    rohr([(sg*.43,-.42,.0),(sg*.43,-.4,.5),(sg*.43,.3,.5)],.026,AL,ST); rohr([(sg*.43,.46,.0),(sg*.43,-.1,.5)],.026,AL,ST); rohr([(sg*.43,.28,.5),(sg*.43,.42,.95),(sg*.43,.55,1.35)],.026,AL,ST); rohr([(sg*.45,-.38,.5),(sg*.47,-.36,.78),(sg*.47,.1,.8),(sg*.45,.42,.82)],.026,AL,ST); kasten((.1,.5,.035),mat('f4efe2',.4),ST,(sg*.47,-.12,.82),.015)
rohr([(-.43,-.4,.5),(.43,-.4,.5)],.026,AL,ST); rohr([(-.43,.55,1.35),(.43,.55,1.35)],.026,AL,ST); rohr([(-.43,-.42,.02),(.43,-.42,.02)],.026,AL,ST); rohr([(-.43,.46,.02),(.43,.46,.02)],.026,AL,ST)
GW=[mat(c,.7) for c in('2fa36b','f4efe2')]; [kasten((.13,.72,.018),GW[i%2],ST,(-.34+.136*i,-.06,.5+.004*(i%2)),.004) for i in range(6)]; [kasten((.86,.1,.016),GW[(i+1)%2],ST,(0,-.33+.14*i,.512),.004) for i in range(5)]
RL=leer(ST); RL.location=(0,.28,.52); RL.rotation_euler=(-.3,0,0); [kasten((.13,.018,.85),GW[i%2],RL,(-.34+.136*i,0,.43),.004) for i in range(6)]; [kasten((.86,.016,.1),GW[(i+1)%2],RL,(0,-.012,.1+.15*i),.004) for i in range(6)]
kulisse('BAL'); KN=V((0,.05,2.3)); BW=mat('e9e4d6',.8); [rohr([p,KN],.011,BW,GON) for p in((-.47,-.36,.82),(.47,-.36,.82),(-.43,.55,1.35),(.43,.55,1.35))]; kugel(.05,BW,GON,KN); TRA=leer(GON); TRA.location=KN; BALL=[]; qf=random.Random(7)
BF=[mat(c,.16,.1,licht=.1) for c in('ef3b36','ffc93a','2f86e0','39b46a','ff7ab0','ff8a2a','f6f2ea')]; bform=weich([(0,-.56),(.05,-.52),(.2,-.38),(.42,-.05),(.44,.16),(.32,.38),(.14,.47),(0,.49)],4)
for z,n,R in((.75,6,.62),(1.35,9,1.12),(2.05,10,1.3),(2.8,9,1.12),(3.45,6,.72),(3.95,2,.24)):
    for i in range(n):
        a=2*pi*(i+.5*(z>1.3)*(len(BALL)%2))/n+z; g=leer(TRA); g.location=(R*cos(a),R*sin(a)*.9,z+qf.uniform(-.1,.1)); c=BF[len(BALL)%7]; dreh(bform,c,g,22); q=-V(g.location); zz=q.z+max(.2,-q.z-1.25); rohr([(0,0,-.55),(.12*q.x,.12*q.y,-.62),(.8*q.x,.8*q.y,min(-.7,zz)),q],.006,BW,g); g.rotation_euler=(0,0,0); BALL.append((g,V(g.location)))
VORN=sorted(range(15),key=lambda i:BALL[i][1].x*sin(.8)+BALL[i][1].y*cos(.8)-.15*BALL[i][1].z)   # vorn sichtbare Ballons, wenn Larry zielt
def traube(t,weg=(),n=42,s=1.): TRA.rotation_euler=(.03*sin(t*1.7),.05*sin(t*1.3),.06*sin(t*.8)); [(setattr(g,'scale',(max(.001,s if not callable(s) else s(i)),)*3),zeig(g,i<n and i not in weg)) for i,(g,p) in enumerate(BALL)]
def flieg(p=(0,0,0),rot=(0,0,0),g=1.): GON.location=p; GON.rotation_euler=rot; GON.scale=(g,)*3
def sitz(f=None,**k): f=f or LA; f.w.parent=GON; f.pose(**{**dict(pos=(0,-.02,-.1),fl=(-.15,-.52,.2),fr=(.15,-.52,.2),hl=(-.47,-.3,.98),hr=(.47,-.3,.98)),**k})
kulisse('GW'); GEW=leer(); HZ=mat('8a4f2a',.4,noise=.2,skal=12); EI=mat('3a4048',.3,metall=.6); kasten((.05,.42,.12),HZ,GEW,(0,.22,-.05),.02,(.25,0,0)); kasten((.055,.42,.08),HZ,GEW,(0,-.2,-.01),.02); rohr([(0,.05,.045),(0,-.95,.045)],.024,EI,GEW); rohr([(0,-.05,-.05),(0,.0,-.11),(0,.06,-.06)],.01,EI,GEW); kasten((.02,.03,.05),EI,GEW,(0,-.92,.085),0)
# ---------- Kulissen
SDW=mat('e7cf9c',.9,noise=.1,skal=4); DACH=mat('c9553a',.8,noise=.15,skal=8); RAS=mat('7fae3e',.95,noise=.25,skal=5); FENa=mat('ffd873',.3,licht=1.1); FENd=mat('1e2a3c',.15); ASP=mat('6d6f78',.9,noise=.12,skal=5)
def bungalow(x,y,c,d,s=1.,par=None,fen=None):   # flaches kalifornisches Haus, Front -y
    g=leer(par); g.location=(x,y,0); g.scale=(s,)*3; kasten((5,3,2.3),c,g,(0,0,1.15),.03); mesh([(-2.9,-1.9,2.25),(2.9,-1.9,2.25),(2.9,1.9,2.25),(-2.9,1.9,2.25),(-1.9,0,3.3),(1.9,0,3.3)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],d,g,False); kasten((.95,.1,1.8),mat('3f7a8a',.5),g,(0,-1.52,.9),.02)
    for X in(-1.55,1.55):
        kasten((1.3,.1,1.05),mat('f4efe2',.6),g,(X,-1.51,1.35),.02); a=kasten((1.14,.12,.9),FENa,g,(X,-1.515,1.35),0); b=kasten((1.14,.12,.9),mat('8fc4e8',.1,licht=.15) if fen is None else FENd,g,(X,-1.515,1.35),0); [kasten(q,mat('f4efe2',.6),g,(X,-1.58,1.35),0) for q in((.05,.03,.9),(1.14,.03,.05))]; (fen.append((a,b)) if fen is not None else setattr(a,'hide_render',True) or a.data.materials.clear())
    return g
def zaun(y,x0=-7,x1=7): [kasten((.16,.05,.95),mat('f7f3ea',.7),None,(x,y,.47),.02) for x in [x0+.28*i for i in range(int((x1-x0)/.28)+1)]]; [kasten((x1-x0,.04,.09),mat('f7f3ea',.7),None,((x0+x1)/2,y+.04,z),0) for z in(.28,.7)]
kulisse('garten'); hue(RAS); bungalow(1.3,8,SDW,DACH); bungalow(-7.5,9.5,mat('a9d3d0',.85),mat('5d6b78',.8)); bungalow(9.5,9.5,mat('f2b8a0',.85),DACH); zaun(5.2,-9,9); [palme((x,y,0),s) for x,y,s in((-2.9,6.4,1.15),(4.9,7,1.25),(-5.5,11,1.4),(7.2,12,1.5))]; bu=kugel((.5,.4,.4),mat('5d9a3a',.95,noise=.3,skal=12),None,(-1.8,5.7,.25),n=14); [klon(bu,(x,5.8,.2),None,(s,.4,s*.8)) for x,s in((-1.1,.35),(3.9,.45),(5.3,.4),(-4,.5))]
kulisse('wueste'); hue(mat('e0a25a',.95,noise=.18,skal=3),.4); [(kasten((a,2.5,h),mat('c9683a',.9,noise=.2,skal=1.2),None,(x,y,h/2-.2),.25),kasten((a*1.25,3.,h*.45),mat('d77f48',.9,noise=.2,skal=1.2),None,(x,y,h*.2),.25)) for x,y,a,h in((-7,24,4,4.6),(6.5,27,5,3.8),(0,31,3,2.8))]
KAK=mat('4f8f4a',.8,noise=.2,skal=10)
for x,y,s in((-1.9,2.6,1.),(2.3,4.2,1.3),(-4.2,7,1.2),(4.6,8.5,1.),(.6,9.5,.9),(1.7,1.0,.5)): g=leer(); g.location=(x,y,0); g.scale=(s,)*3; rohr([(0,0,0),(0,0,.9),(0,0,1.9)],.19,KAK,g); rohr([(0,0,.8),(.45,0,.82),(.5,0,1.35)],.12,KAK,g); rohr([(0,0,1.05),(-.4,0,1.08),(-.45,0,1.6)],.11,KAK,g)
kulisse('feld'); flaeche((-60,-12,.0),(60,-12,.0),(60,70,.0),(-60,70,.0),mat('868a92',.9,noise=.08,skal=2)); [kasten((2.2,.16,.01),mat('f4efe2',.8),None,(x,2.6,.01),0) for x in range(-20,21,4)]; kasten((13,3,2.6),mat('d9dfe4',.8),None,(-2,18,1.3),.05); [kasten((.8,.1,.8),mat('7fb0d8',.15,licht=.25),None,(-7.4+1.2*i,16.46,1.5),0) for i in range(10)]; kasten((1.1,1.1,5),mat('f4efe2',.7),None,(4.6,18,2.5),.05); kasten((1.9,1.9,1.),mat('4a86b8',.15,licht=.2),None,(4.6,18,5.3),.1); kasten((2.2,2.2,.2),mat('d8442e',.5),None,(4.6,18,5.9),.05); [palme((x,15,0),1.3) for x in(-4.6,7.2,-9)]
kulisse('FL'); FL=Flieger('d8442e','PACIFIC'); kulisse('F2'); F2=Flieger('2f7d8a','SUNAIR')
kulisse('praxis'); dielen(-6,6,-4,2.4,.5,'b98a5a'); flaeche((-7,2.4,0),(7,2.4,0),(7,2.4,6),(-7,2.4,6),mat('a8d4cf',.9,noise=.03)); kasten((14,.06,.25),mat('f4efe2',.7),None,(0,2.36,.12),.01); kasten((1.75,.06,2.5),mat('fbfaf4',.7,licht=.15),None,(.55,2.3,2.35),.03); S0=mat('15151a',.7)
for b,z,g_ in(('E',3.15,.62),('F P',2.55,.42),('T O Z',2.08,.3),('L P E D',1.74,.2),('P E C F D',1.48,.13)): text(b,g_,S0,None,(.55,2.25,z),tief=.003)
kasten((.9,.5,1.1),mat('f4efe2',.5),None,(-1.75,2.,.55),.03); kugel((.2,.2,.28),mat('7fd0c0',.1,alpha=.6),None,(-1.9,2.,1.35)); kulisse('NEIN'); NEI=leer(); [kasten(g,mat('d6241c',.5,licht=.25),NEI,p,.01) for g,p in(((1.5,.05,.08),(0,0,.33)),((1.5,.05,.08),(0,0,-.33)),((.08,.05,.74),(-.75,0,0)),((.08,.05,.74),(.75,0,0)))]; text('NEIN!',.5,mat('d6241c',.5,licht=.25),NEI,(0,-.03,0),tief=.02); kasten((1.45,.03,.62),mat('fbf3dc',.7),NEI,(0,.02,0),.01)
kulisse('PS'); PRS=leer(); kasten((.7,.03,.36),mat('ffce2e',.5,licht=.2),PRS,(0,0,0),.03); text('NEU!',.22,mat('a81414',.6),PRS,(0,-.03,0),tief=.005)
kulisse('TX'); T42=text('42!',1.15,mat('ffce2e',.5,licht=.5),None,(0,0,0),tief=.08); T42.data.offset=.02; TMI=text('20 MINUTEN',.5,mat('ffce2e',.5,licht=.6),None,(0,0,0),tief=.05); FZ=text('?',.85,mat('ffce2e',.6,licht=.8),None,(0,0,0),tief=.05); FZ.data.offset=.022; HM=[text(f'{k}00 m' if k<10 else f'{k//10}.{k%10}00 m',.6,mat('ffffff',.5,licht=.7),None,(0,0,0),tief=.05) for k in range(3,50,2)]; TM=text('METER',.3,mat('ffce2e',.5,licht=.6),None,(0,0,0),tief=.03)
# Stadt von oben (GRD wird versetzt/verkleinert)
kulisse('unten'); GRD=leer(); qg=random.Random(5); FDR=[mat(c,.95,noise=.15,skal=.6) for c in('8fb04a','7fa044','a9b85a','d8c07a','6f9a48')]
for i in range(-9,10):
    for j in range(-3,16): kasten((3.6,3.6,.1),FDR[qg.randrange(5)],GRD,(i*4.,j*4.,-.05),0)
kasten((90,90,.05),mat('8d8f96',.9),GRD,(0,24,-.12),0); HK=[bungalow(0,0,mat(c,.85),mat(e,.8),.32,GRD) for c,e in(('e7cf9c','c9553a'),('a9d3d0','5d6b78'),('f2b8a0','c9553a'),('f4efe2','8a5a48'))]; [setattr(h,'location',(0,0,-400)) for h in HK]
for i in range(-6,7):
    for j in range(-2,11):
        for dx,dy in((-.9,-.7),(.9,.8)):
            if qg.random()<.75: h=klonp(qg.choice(HK),(i*4+dx,j*4+dy,0),0,.32); h.parent=GRD
BG=kugel((.28,.28,.34),mat('4f8f3a',.95,noise=.3,skal=6),GRD,(0,0,-300),n=10)
for i in range(70): o=klon(BG,(qg.uniform(-24,24),qg.uniform(-8,42),.25)); o.parent=GRD
# Straße am Abend, Fenster schaltbar
kulisse('abend'); FEN=[]; hue(mat('5f8a48',.95,noise=.2,skal=5)); flaeche((-40,-3.2,.03),(40,-3.2,.03),(40,1.2,.03),(-40,1.2,.03),ASP); [kasten((1.2,.12,.01),mat('f4efe2',.8),None,(x,-1,.04),0) for x in range(-20,21,2)]; [bungalow(x,y,mat(c,.85),mat(e,.8),s,None,FEN) for x,y,c,e,s in((-3.1,7,'e7cf9c','c9553a',1.),(3.3,7.2,'a9d3d0','5d6b78',1.),(-.2,13,'f2b8a0','c9553a',1.15),(-7.,13.5,'f4efe2','8a5a48',1.15),(7.,13.5,'e7cf9c','5d6b78',1.15),(.5,20,'a9d3d0','c9553a',1.4))]
LAT=[]
for x in(-1.9,1.9): rohr([(x,2.,0),(x,2.,2.9),(x*.8,1.8,3.1)],.045,mat('3a4048',.4,metall=.5)); LAT.append(kugel((.16,.16,.12),mat('ffe9b0',licht=5),None,(x*.76,1.78,3.02),n=14))
kulisse('tag_str'); hue(RAS); flaeche((-40,-3.6,.03),(40,-3.6,.03),(40,1.6,.03),(-40,1.6,.03),ASP); [kasten((1.2,.12,.01),mat('f4efe2',.8),None,(x,-1,.04),0) for x in range(-20,21,2)]; [bungalow(x,y,mat(c,.85),mat(e,.8),s) for x,y,c,e,s in((-3.4,8,'e7cf9c','c9553a',1.),(3.4,8.2,'a9d3d0','5d6b78',1.),(0,15,'f2b8a0','c9553a',1.15))]; [palme((x,y,0),s) for x,y,s in((-.4,6.6,1.2),(6.4,6.5,1.2),(-6.6,7,1.3))]
kulisse('MA'); HM_=mat('8a6a48',.9,noise=.2,skal=10); MAS=leer(); KAB=[]
for x in(-3.2,3.2): rohr([(x,1.6,0),(x,1.6,6.6)],.13,HM_,MAS); kasten((.14,1.9,.14),HM_,MAS,(x,1.6,6.1),.02); kasten((.14,1.5,.14),HM_,MAS,(x,1.6,5.5),.02); [dreh([(0,0),(.07,0),(.07,.1),(.03,.16),(0,.16)],mat('4a86b8',.2),MAS,12).__setattr__('location',(x,1.6+q,6.17)) for q in(-.85,-.3,.3,.85)]
KABM=mat('1b1b20',.6); KAB=[rohr([(0,0,0)]*40,.024,KABM,MAS) for _ in range(4)]
def kabel(t,zug=0.): 
    for j,o in enumerate(KAB): y=1.6+(-.85,-.3,.3,.85)[j]; setz(o,[(-9.6+19.2*i/39,y,6.3-.55*(1-(2*(((-9.6+19.2*i/39)+3.2)%6.4)/6.4-1)**2)-(zug*(1+.2*sin(t*9+j)) if j<2 else zug*.4)*exp(-((-9.6+19.2*i/39)/1.3)**2)) for i in range(40)])
kulisse('ck'); DU=mat('2b3240',.6); GR=mat('59636f',.6,noise=.05,skal=4); flaeche((-5,1.5,-1),(5,1.5,-1),(5,1.5,5),(-5,1.5,5),GR); qk=random.Random(2); [kasten((.1,.05,.07),mat(c,.4,licht=1.),None,(-1.9+.24*i,1.44,2.55+.2*j),.01) for i in range(17) for j in range(6) for c in [qk.choice(('ff5a4a','ffce2e','5adf7a','6ab8ff','8d98a5','8d98a5'))]]; kasten((5,.06,.06),DU,None,(0,1.43,2.4),0); [kasten((.95,.35,1.9),mat('34415e',.7),None,(x,.75,1.),.12) for x in(-.6,.6)]; kasten((6,1.,.85),DU,None,(0,-1.15,.42),.15); [(dreh([(0,0),(.17,0),(.17,.05),(0,.05)],mat('101319',.3),None,20).__setattr__('matrix_basis',Matrix.Translation((x,-1.15,.9))),kasten((.06,.06,.3),DU,None,(x,-.95,.95),.02)) for x in(-.6,.6)]
kulisse('cf'); [kasten(g,DU,None,p,.04,rt) for g,p,rt in(((7,.3,.9),(0,-3.2,.5),(0,0,0)),((7,.3,1.2),(0,-3.2,3.22),(0,0,0)),((.09,.2,3),(-.1,-3.2,1.8),(0,.12,0)),((.09,.2,3),(1.02,-3.2,1.8),(0,-.12,0)))]; [kasten((.12,.05,.08),mat(c,.4,licht=1.),None,(-1.2+.24*i,-3.38,.86),.01) for i,c in enumerate(('ff5a4a','ffce2e','5adf7a','6ab8ff','5adf7a','ffce2e','ff5a4a','6ab8ff','5adf7a','ffce2e','ff5a4a'))]
kulisse('MU'); flaeche((-9,-6,0),(9,-6,0),(9,4,0),(-9,4,0),mat('c9a87a',.35,noise=.06,skal=3)); flaeche((-9,4,0),(9,4,0),(9,4,9),(-9,4,9),mat('7f4a52',.9,noise=.03)); kasten((18,.1,.4),mat('f4efe2',.6),None,(0,3.95,.2),.02); [dreh(weich([(0,7.5),(.5,7.5),(.36,7.1),(.33,.6),(.5,.3),(.5,0)],3),mat('f4ecd8',.6),None,22).__setattr__('location',(x,3.,0)) for x in(-2.9,2.9)]; kasten((1.9,1.7,.7),mat('f4ecd8',.5),None,(0,1.2,.35),.04); kasten((1.1,.04,.3),mat('d8a83a',.3,metall=.7),None,(0,.33,.38),.01); text('LARRYS STUHL',.12,S0,None,(0,.3,.38),tief=.003); text('MUSEUM',.62,mat('ffce2e',.5,licht=.4),None,(0,3.85,4.9),tief=.05); GO_=mat('d8a83a',.3,metall=.7); [dreh([(0,1.),(.05,.98),(.03,.9),(.03,.08),(.16,.03),(.16,0)],GO_,None,16).__setattr__('location',(x,-.35,0)) for x in(-1.35,1.35)]; rohr([(-1.35+2.7*i/12,-.35,.9-.9*(1-(i/6-1)**2)*.35) for i in range(13)],.04,mat('b81f24',.8)); SPOT=licht('POINT',(0,-.6,5.2),(0,0,0),420,'fff0c8',.3)
kulisse('volk'); VK=[puppe('4a6fa5',hut='stroh'),puppe('d98a9a',hut='dutt',haar='c08a3a',hose='d98a9a'),puppe('7a3a3a',haut='d99c72'),puppe('5a7a4a',hut='stroh',haut='a86e48')]; [setattr(g,'location',(0,0,-60)) for g in VK]; VO=[klonp(VK[i%4],(0,0,-60)) for i in range(7)]
kulisse('MI'); MIC=[]
for c in('d6241c','2f86e0','39b46a','ffce2e'): g=leer(); rohr([(0,0,-.9),(0,0,0)],.03,S0,g); kugel(.1,mat('3a4048',.7),g,(0,0,.1)); kasten((.19,.19,.14),mat(c,.5),g,(0,0,-.06),.02); MIC.append(g)
kulisse('ZE'); ZET=leer(); kasten((1.35,.03,1.6),mat('fbf6e6',.9),ZET,(0,0,0),.01); text('STRAFE',.27,S0,ZET,(0,-.03,.55),tief=.004); text('4.000 $',.36,mat('d6241c',.5,licht=.2),ZET,(0,-.03,.05),tief=.01); [kasten((1.,.01,.04),mat('9a958a',.9),ZET,(0,-.02,-.35-.14*i),0) for i in range(3)]
kulisse('SE'); SEI=rohr([(0,0,0)]*16,.035,mat('d8a05a',.9,noise=.3,skal=40)); SE2=rohr([(0,0,0)]*16,.035,mat('d8a05a',.9,noise=.3,skal=40)); kulisse('PFL'); kasten((.16,.16,.5),mat('6b4a2c',.9),None,(0,-.25,.2),.02)
kulisse('SO'); SON=Sonne(); kulisse('EIS'); EZ=[dreh([(0,-.13),(.024,-.02),(.022,.01),(0,.02)],mat('bfe6ff',.08,alpha=.8,licht=.15),LA.kopf,8) for _ in range(7)]; [setattr(o,'location',p) for o,p in zip(EZ,((-.02,-.37,-.07),(.045,-.36,-.08),(-.12,-.3,-.16),(.12,-.3,-.16),(-.27,-.16,-.2),(.27,-.16,-.2),(.0,-.28,-.3)))]
# =================== Spielszenen
TAG=lambda:(licht_(1.25),welt('7fc0f2',1.05))
def winde(t,u,n=18,v=9.,hoch=True): WHI.setz(lambda i,z:(V(((z[0]-.5)*5.5,-.8+z[1]*3,6.5-((z[2]+u*v/8)%1)*9)),(.012,.012,.35+.3*z[3])) if i<n else None)
def platzer(j,u,T,g=1.):   # Ballon j zerplatzt bei T: Fetzen und Ring
    p=wm(BALL[j][0]).translation; v=u-T
    return lambda i,z:(p+V((cos(6.3*z[0])*(.3+2.2*v)*(.4+z[1]),-.3*z[2],sin(6.3*z[0])*(.3+2.2*v)*(.4+z[1])-2.5*v*v)),(.2*g*(1-v/.6),)*3,(v*9+i,i,v*7)) if 0<v<.6 else None
def blitz_(u,L):   # heller Ring beim Platzen
    for j,q in L:
        v=u-q
        if 0<=v<.16: p=wm(BALL[j][0]).translation; STE.setz(lambda i,z:(p+V((cos(pi*i/6)*(.25+4*v),-.5,sin(pi*i/6)*(.25+4*v))),(.1*(1-v/.16)+.02)))
def sz_hook(u,p,d,t):
    TAG(); T=wz(1,2)-.1-(t-u); flieg((.05*sin(u*2),0,.12*sin(u*2.6)),(0,.06*sin(u*2.2),.12*sin(u*1.4))); traube(t); k=S(T,T+.35,u); sitz(mund=(.06+.07*gluck(u*.8),.17,1) if u<T else (.12,.15,-.3+.5*(u>T+.9)),lid=0 if not .5<u<.62 else 1,braue=(1.2,.1) if u<T else (1.7,-.3),kopf=(0,.08*sin(u*5),mix(0,.55*sin((u-T)*3.4+1.2),k)),blick=(mix(0,.8*sin((u-T)*3.4+1.2),k),.2),hr=(.5,-.3,1.72+.09*sin(u*16)),hl=(-.47,-.3,.98),fl=(-.15,-.52,.2+.07*sin(u*6)),fr=(.15,-.52,.2-.07*sin(u*6)))
    v=u-T; FL.setz((-9.5+14.*max(0,v),3.2,-.55),(.05*sin(u*4),-.03,0),.85,False); F2.setz((12-13*max(0,v-.75),8.5,1.9),(0,.03,pi),.95,False); himmel(t,-.9 if u<T else -2.5,0,z0=1.5); kamf(t,d,u,(.5,-5.4,1.5),(-.15,-6.6,1.7),(0,0,1.55),36,wack=.1+1.1*exp(-abs(v-.62)*5),zb=(0,0,1.95))
def fenster(an): [(setattr(a,'hide_render',not an(i)),setattr(b,'hide_render',an(i))) for i,(a,b) in enumerate(FEN)]
def sz_cover(u,p,d,t):
    TAG(); himmel(3.,0,0,11,1.5); flieg((-.1,0,-.35),(0,-.05,.12)); traube(1.); sitz(mund=(.15,.16,-.1),lid=0,braue=(1.9,-.4),kopf=(-.05,.06,0),blick=(.55,-.1),hl=(-.6,-.35,1.55),hr=(.6,-.35,1.6),fl=(-.25,-.5,.25),fr=(.25,-.5,.15)); FL.setz((1.5,3.4,-.55),(.1,-.1,pi+.35),.8,False); F2.setz((-3.3,9,2.0),(0,-.08,.2),.9,False); kam((.25,-5.6,1.1),(0,0,1.25),36)
def sz_dunkel(u,p,d,t):
    T=wz(2,8)-.05-(t-u); licht_(.34,.5); welt('33507f',.75); fenster(lambda i:u<T+.07*(i//2)); [setattr(o,'hide_render',u>T+.1) for o in LAT]; k=S(T,T+.15,u); licht_(mix(.34,.16,k),.5); welt(('33507f','1a2a4a')[u>T],mix(.75,.55,k)); OM.pose(pos=(.0,-.6,0),rot=.1*sin(u*2),**(dict(mund=(.03,.13,.9),lid=.3,braue=(.7,.1)) if u<T else {**ANGST,'kopf':(-.1,0,.4*sin(u*7))}),hl=(-.25,-.42,1.) if u<T else (-.55,-.25,1.55),hr=(.25,-.42,1.) if u<T else (.55,-.25,1.55+.05*sin(u*20))); FUN.setz(lambda i,z:(V(((z[0]-.5)*5,2.2+z[1]*2,3.4+.9*z[2]-2.*max(0,u-T)**2)),.03*(1-(u-T)/.5)) if T<u<T+.5 else None); kamf(t,d,u,(.3,-6.4,1.9),(0,-5.6,1.8),(0,0,2.0),35,wack=stoss(u,T,.9))
def sz_pilot(u,p,d,t):
    TAG(); FL.setz((mix(-7,6.5,p),8.5,mix(3.1,5.6,p)),(0,-.18,0),.9,False); k=S(.3,.7,u); LA.pose(pos=(0,-.4,.06*huepf(u,2.4)),rot=.1,mund=(.06+.05*gluck(u),.17,1),lid=.05,braue=(1.3,.0),kopf=(-.18,.08*sin(u*4),.3*cos(p*3)),blick=(.3*-cos(p*3),.8),hr=mix((.4,-.1,.8),(.3,-.3,1.86),k),hl=(-.55,-.2,1.2+.1*sin(u*9))); himmel(t,-.5,0,6,4.5); STE.setz(lambda i,z:(kopfp(LA,.35)+V((.75*cos(6.3*z[0]),0,.1+.5*sin(6.3*z[0])*abs(sin(6.3*z[0])))),.05*abs(sin(t*6+i))) if u>.5 and i<8 else None); kamf(t,d,u,(.3,-5.6,1.5),(0,-4.7,1.6),(0,0,1.95),36)
def sz_augen(u,p,d,t):
    licht_(.8); welt('dfeaf0',.85); T=wz(3,10)-.05-(t-u); v=u-T; LA.pose(pos=(-.75,-.3,0),rot=-.35 if v<0 else -.1,lean=.18 if v<0 else 0,**(dict(mund=(.03,.09,-.3),lid=.55,braue=(-.4,.9)) if v<0 else {**TRAU,'mund':(.1,.1,-.9)}),kopf=(.0,0,-.5+.1*sin(u*4)) if v<0 else (.15,.05*sin(u*9),0),hl=(-.3,-.4,1.1),hr=(.3,-.42,1.2)); DO.pose(pos=(1.15,.5,0),rot=-.3,mund=rede(u,-.3),lid=.2,braue=(.3,.5),kopf=(0,0,.25*sin(u*7)*(v>0)),hl=(-.45,-.1,1.72 if v<0 else 1.3),hr=(.4,-.2,1.)); drauf(NEI,(.25,-1.05-1.8*(1-S(-.12,0,v)),2.55),(0,-.15,0),v>-.12); NEI.scale=(.95+1.4*(1-S(-.12,0,v)),)*3; kamf(t,d,u,(.2,-5.4,1.8),(.05,-4.8,1.8),(.1,0,1.85),36,wack=stoss(u,T,1.2))
def sz_kauf(u,p,d,t):
    TAG(); T=wz(4,4)-.45-(t-u); z=6*(1-min(1,max(0,(u-T+.32)/.32))**2)*(u<T); sq=1-.18*stoss(u,T,1,9)*cos((u-T)*26); flieg((.35,-.1,z),(0,0,.0)); GON.scale=(1,1,sq); k=S(T-.1,T+.1,u); LA.pose(pos=(-.95,.1,.1*huepf(u,2.6)*k),rot=.35,**(dict(mund=(.03,.1,.4),lid=.1,braue=(.6,.2),blick=(.4,.9)) if u<T else {**FROH,'blick':(.5,-.3)}),hl=mix((-.3,-.4,1.1),(-.5,-.3,1.7),k),hr=mix((.3,-.4,1.1),(.55,-.35,1.25),k),kopf=(-.15*(1-k)+.1*k,0,.2)); drauf(PRS,(.62,-.6,1.0),(0,.12*sin(u*8),0),u>T); PRS.scale=(.95*pop(u,T+.08),)*3; STA.setz(lambda i,z_:(V((.35+(z_[0]-.5)*(1.6+2*(u-T)),-.1+(z_[1]-.5)*1.4,.08+.3*z_[2])),(.08+.14*z_[3])*(1-(u-T)/.6)) if T<u<T+.6 and i<36 else None); kamf(t,d,u,(.3,-5.6,1.5),(0,-4.7,1.35),(-.1,0,1.35),36,wack=stoss(u,T,.9))
def sz_ballons(u,p,d,t):
    TAG(); T=wz(4,6)-.05-(t-u); n=cl((u+.25)/(d*.8)); flieg((0,.4,0)); traube(t,s=lambda i:pop(n*48-i,0,3.)); k=u; LA.pose(pos=(-1.05,-.2,.08*huepf(u,2.2)),rot=.4,**{**FROH,'mund':(.12,.16,1)},kopf=(-.25,0,.2),blick=(.3,.9),hl=(-.55,-.2,1.75+.05*sin(u*14)),hr=(.5,-.35,1.6)); FR.pose(pos=(1.15,-.1,0),rot=-.4,mund=(.07,.12,.2),lid=0,braue=(1.5,0),kopf=(-.25,0,-.2),blick=(-.3,.9),hl=(-.4,-.35,1.1),hr=(.42,-.1,.8)); T42.hide_render=u<T; T42.location=(0,-2.3,.25); T42.scale=(.7*pop(u,T),)*3; T42.rotation_euler=(pi/2,.06*sin(u*6),0); kamf(t,d,u,(.3,-6.6,1.5),(0,-7.8,1.9),(0,0,2.0),36,zb=(0,0,2.75))
def sz_plan_(u,p,d,t):
    licht_(1.3); welt('ffd9a0',1.0); flieg((mix(-.9,.7,p),0,.75+.14*sin(u*2.4)),(0,.05*sin(u*2),.12)); traube(t); sitz(mund=(.03,.16,1),lid=.75,braue=(.9,.0),kopf=(-.15,.1*sin(u*2),0),hl=(-.3,-.05,1.72),hr=(.3,-.05,1.72),fl=(-.1,-.6,.45),fr=(.06,-.62,.52)); SON.setz((3.3,14,2.9),1.1,t,.7); kamf(t,d,u,(.2,-6.6,1.8),(.1,-6.0,2.),(0,0,2.1),36)
def halt_gewehr(f,hoch=.0): a=wm(f.hand[1]).translation; drauf(GEW,a+V((0,-.03,.02)),(-hoch,0,0))
def sz_gewehr(u,p,d,t):
    TAG(); T=wz(6,3)-.1-(t-u); T2=wz(6,5)-.1-(t-u); flieg((0,0,0)); traube(t); k=S(T-.15,T+.1,u); sitz(**(FRECH if u<T2 else dict(mund=(.04,.08,-.1),lid=.05,braue=(1.5,-.2))),kopf=(0,.1*sin(u*4),.2*k),blick=(.5*k,.4*k),hr=mix((.47,-.3,.98),(.5,-.42,1.5),k),hl=(-.47,-.3,.98)); q=LA.handw(1); drauf(GEW,q+V((0,-.06,.1)),(-1.35,.25+.05*sin(u*6),0),u>T-.15); STE.setz(lambda i,z:(q+V((.42*cos(6.3*z[0]),-.15,.3+.5*sin(6.3*z[0]))),.05*abs(sin(t*6+i))) if T<u<T2 else None); zeig(FZ,u>T2); FZ.location=kopfp(LA,.45)+V((-.72,-.1,.0+.05*sin(u*5))); FZ.scale=(1.05*pop(u,T2),)*3; FZ.rotation_euler=(pi/2,.2*sin(u*4),0); kamf(t,d,u,(.3,-4.9,1.5),(.1,-4.0,1.5),(.05,0,1.5),36)
RZ=.8
def ziel(f,u,t,mund=(.03,.1,-.2),**k): GON.rotation_euler.z=RZ; sitz(f,**{**dict(mund=mund,lid=(.05,1.),braue=(-.3,.8),kopf=(-.5,0,-.1),blick=(.1,.9),hr=(.24,-.4,1.38),hl=(.14,-.58,1.6)),**k}); a=wm(f.hand[1]).translation; b=wm(f.hand[0]).translation; GEW.location=(a+b)/2+V((0,0,.05)); GEW.rotation_euler=(-1.05,0,RZ+.1); zeig(GEW,True)
def sz_demo(u,p,d,t):
    TAG(); T=wz(7,5)-.02-(t-u); T2=wz(7,7)-(t-u); sk=S(T,d,u)*1.5; flieg((0,0,1.1-sk+.06*sin(u*3)),(0,.04*sin(u*3),0)); w=[j for j,q in((VORN[0],T),(VORN[1],T2)) if u>q]; traube(t,w)
    if u<T-.25: sitz(mund=rede(u),lid=.1,braue=(.8,.2),hl=(-.35,-.5,1.2+.1*sin(u*12)),kopf=(0,.1*sin(u*5),0)); halt_gewehr(LA,1.3)
    else: ziel(LA,u,t)
    f1,f2=platzer(VORN[0],u,T),platzer(VORN[1],u,T2); FET.setz(lambda i,z:f1(i,z) if i%2 else f2(i,z)); blitz_(u,((VORN[0],T),(VORN[1],T2))); himmel(t,-.3,0,8,4.5); kamf(t,d,u,(.4,-6.8,2.2),(.1,-6.3,2.0),(0,0,2.7),36,zb=(0,0,2.3),wack=stoss(u,T,.7)+stoss(u,T2,.7))
def seil_(a,b,o,h=.0,t=0): setz(o,[V(a).lerp(V(b),i/15)+V((.02*sin(i*1.3+t*20)*(h==0),0,-h*(1-(2*i/15-1)**2))) for i in range(16)])
def sz_seil(u,p,d,t):
    TAG(); T=wz(8,2)+.05-(t-u); v=max(0,u-T); z=.85+.05*sin(u*13)*(v<=0)+(1.5*v*v+.6*v); flieg((0,0,z),(0,.05*sin(u*9),0)); traube(t); sitz(**(dict(mund=(.05,.15,1),lid=.1,braue=(.8,.1)) if v<=0 else ANGST),kopf=(.3 if v>0 else 0,.1*sin(u*6),0),blick=(0,-.9 if v>0 else 0),hl=(-.47,-.3,.98) if v<=0 else (-.6,-.3,1.5),hr=(.47,-.3,.98) if v<=0 else (.6,-.3,1.5+.1*sin(u*30)),fl=(-.15-.15*(v>0),-.45,.2),fr=(.15+.15*(v>0),-.45,.2)); m=V((0,-.3,.68))
    if v<=0: q=.5; seil_((0,-.25,.35),(0,-.25,z+.05),SEI,0,t); setz(SE2,[V((0,0,-9+.01*i)) for i in range(16)])
    else: seil_((0,-.25,.35),(.35+.9*v,-.35,max(.05,.55-2*v)),SEI,-.15,t); seil_((0,-.25,z+.05),(.25*sin(u*18),-.3,z-.45),SE2,.02,t)
    FR.pose(pos=(1.35,.2,.0),rot=-.5,**({**FROH} if v<=0 else ANGST),kopf=(-.35*S(0,.4,v),0,0),blick=(-.5,.3 if v<=0 else .9),hl=(-.5,-.35,1.2) if v<=0 else (-.5,-.2,1.75),hr=(.42,-.1,.8) if v<=0 else (.5,-.2,1.75)); WHI.setz(lambda i,z_:(m+V((cos(6.3*z_[0])*(.1+2*v),-.1,sin(6.3*z_[0])*(.1+2*v))),.05*(1-v/.35)) if 0<v<.35 and i<14 else None); STA.setz(lambda i,z_:(V(((z_[0]-.5)*(1.5+2*v),z_[1]-.4,.1+.3*z_[2])),(.08+.16*z_[3])*(1-v/.9)) if 0<v<.9 and i<40 else None); q=S(T+.1,d,u); himmel(t,-.3,0,11,7); kam((.2,-5.4-.5*min(v,1.5),1.35+.7*(z-.85)),(.12,0,1.45+.93*(z-.85)),36,t=t,wack=.1+stoss(u,T,1.2))
def sz_rakete(u,p,d,t):
    TAG(); h=.5+9*u+8*u*u; drauf(GRD,(0,3,-h*.9)); GRD.scale=(1.7,)*3; GRD.rotation_euler=(0,0,.25+u*.25); himmel(u,0,-13,11,1); flieg((.1*sin(u*17),0,.1*sin(u*23)),(.03*sin(u*19),.08*sin(u*7),.35*sin(u*2))); traube(t); sitz(mund=(.16+.02*sin(u*40),.15,-.4),lid=0,braue=(1.8,-.6),kopf=(-.42,.06*sin(u*30),0),blick=(0,-.5),hl=(-.47,-.36,.95),hr=(.47,-.36,.95),fl=(-.25,-.35,-.02+.04*sin(u*30)),fr=(.25,-.35,-.02+.04*sin(u*30+1)),squash=.93); winde(t,u,26,14); kamf(t,d,u,(.9,-4.6,4.4),(.2,-5.2,4.0),(0,.1,1.25),34,wack=.18)
def sz_hoch(u,p,d,t):
    TAG(); q=S(0,d*.86,u); drauf(GRD,(0,16,-16-26*q)); GRD.scale=(1.1,)*3; GRD.rotation_euler=(0,0,.3); himmel(t,0,-4.5*(1-q)-.4,11,1); flieg((.0,0,.3+.1*sin(u*3)),(0,.07*sin(u*2.3),.2*sin(u*1.1)),.85); traube(t); sitz(**{**ANGST,'mund':(.08+.04*sin(u*9),.12,-.7)},kopf=(.25,0,.5*sin(u*2.4)),blick=(.5*sin(u*2.4),-.9),hl=(-.47,-.36,.95),hr=(.47,-.36,.95)); i=int(cl(q)*(len(HM)-1)); g=.95+.3*stoss(u,d*.84,1,7)
    for j,o in enumerate(HM): o.hide_render=j!=i; o.location=(0,-1.3,-.7-.3*cl(1-u/d)); o.scale=(g,)*3; o.data.materials[0]=T42.data.materials[0]
    kamf(t,d,u,(.3,-7.2,2.0),(0,-6.6,1.6),(0,0,1.0),36,wack=.1)
def eis(an): [setattr(o,'hide_render',not an) for o in EZ]
def flocken(t,u): WHI.setz(lambda i,z:(V(((z[0]-.5)*4.5+.3*sin(t*2+i),-1.6+3*z[1],4.-((z[2]+t*(.25+.2*z[3]))%1)*5)),.022+.02*z[4]))
def sz_kalt(u,p,d,t):
    licht_(.8); sd.color=lin('cfe4ff')[:3]; welt('7fb2e8',1.); T=wz(11,4)-(t-u); himmel(t,-1.2,0,11,1); z=.03*sin(u*70); flieg((z,0,.05*sin(u*3)),(0,.04*sin(u*2),0)); traube(t); eis(u>T-.1); sitz(mund=(.03+.02*sin(u*60),.13,-.5),lid=.15,braue=(1.3,-.9),kopf=(.05,.02*sin(u*55),.05*sin(u*60)),hl=(.16,-.32,1.0+.01*sin(u*60)),hr=(-.14,-.38,1.07+.01*sin(u*60)),hrl=(0,1.2,0),hrr=(0,-1.2,0)); flocken(t,u); NEB.setz(lambda i,zz:(kopfp(LA,-.2)+V((.28+.5*((zz[0]+u*1.)%1),-.45-.1*zz[1],.03+.2*((zz[0]+u*1.)%1))),.03+.09*((zz[0]+u*1.)%1)) if i<7 else None); kamf(t,d,u,(.3,-4.6,1.5),(0,-3.3,1.55),(0,0,1.5),36,wack=.08)
def sz_duenn(u,p,d,t):
    licht_(.8); sd.color=lin('cfe4ff')[:3]; welt('6fa4de',1.); a=.5+.5*sin(u*9); himmel(t,-1.2,0,11,1); flieg((0,0,.05*sin(u*3)),(0,.07*sin(u*2),0)); traube(t); eis(True); sitz(mund=(.05+.1*a,.08,-.1),lid=.35+.2*a,braue=(1.4,-.9),kopf=(-.12*a,.15*sin(u*2.5),0),hl=(-.14,-.36,1.08),hr=(.16,-.36,1.0),squash=1+.05*a); flocken(t,u); stern5(kopfp(LA,.42),t,.42); kamf(t,d,u,(.1,-3.9,1.6),(0,-3.2,1.65),(0,0,1.62),36,roll=.1*sin(u*2))
def sz_folgen1(u,p,d,t):
    TAG(); T=wz(12,5)-.1-(t-u); k=S(.05,.3,u); himmel(t,-1.,0,11,1); flieg((0,0,.05*sin(u*3)),(0,.04*sin(u*2),0)); traube(t); sitz(mund=rede(u) if u<T else ANGST['mund'],lid=(.1,.1) if not .8<u<.95 else (.1,1),braue=(.9,.2) if u<T else (1.7,-.5),kopf=(0,.07*sin(u*5),0 if u<T else .9*S(T,T+.2,u)),blick=(0 if u<T else .8,0),hr=mix((.47,-.3,.98),(.14,-.66,1.3+.03*sin(u*16)),k) if u<T else (.5,-.3,1.5),hrr=(-1.4,0,0) if k>.6 and u<T else None); FL.setz((11-13.*max(0,u-T),4.5,2.0),(0,-.0,pi),.95,False); kamf(t,d,u,(.1,-4.5,1.6),(0,-5.0,1.7),(0,0,1.55),37,wack=.05+.9*exp(-abs(u-T-.75)*5))
def sz_cockpit(u,p,d,t):
    licht_(.85); welt('a9c4dc',.85); T=.25; w=.02*sin(u*31); P1.pose(pos=(-.6,.25,.02),rot=.12,mund=rede(u,-.4),lid=0,braue=(1.6,-.3),blick=(.2,.1),kopf=(0,w,.1),hl=(-.35,-.6,1.02),hr=(.3,-.45,1.45),fl=(-.13,-.3,0),fr=(.13,-.3,0)); P2.pose(pos=(.6,.25,.02),rot=-.12,mund=(.12,.1,-.2),lid=0,braue=(1.8,-.4),blick=(-.1,.2),kopf=(0,-w,-.45*S(.4,.6,u)*(u<.9)),hl=(-.35,-.6,1.02+w),hr=(.35,-.6,1.02-w),fl=(-.13,-.3,0),fr=(.13,-.3,0)); kamf(t,d,u,(.15,-4.3,1.9),(0,-3.6,1.75),(0,0,1.5),37,wack=.12)
def sz_fenster_(u,p,d,t):
    TAG(); T=wz(13,9)-.1-(t-u); himmel(t,-4.,0,11,2); x=mix(2.6,.3,S(0,.7,u)); flieg((x,1.5,.35+.1*sin(u*3)),(0,.05*sin(u*2),.0)); traube(t); k=S(T,T+.15,u); sitz(**(FROH if u<T else {**FRECH,'mund':(.08,.17,1)}),kopf=(0,.12*sin(u*6),.15),hl=(-.5,-.3,1.65+.12*sin(u*15)),hr=mix((.47,-.3,.98),(.5,-.35,1.75),k)); q=LA.handw(1); drauf(GEW,q+V((0,-.06,.1)),(-1.4,.3*k,0),u>T-.05); kamf(t,d,u,(.45,-5.2,1.75),(.5,-4.9,1.8),(.45,0,1.85),34,wack=.15+stoss(u,T,.6))
def sz_zielt(u,p,d,t):
    TAG(); T=wz(14,3)-.1-(t-u); himmel(t,-.6,0,11,2); flieg((0,0,.06*sin(u*3)),(0,.04*sin(u*2),0)); traube(t)
    if u<T: sitz(mund=(.03,.1,-.8),lid=.1,braue=(1.2,-.9),kopf=(.35,.1*sin(u*5),0),blick=(0,-.9),hl=(-.47,-.36,.95),hr=(.4,-.4,1.15)); halt_gewehr(LA,1.3)
    else: ziel(LA,u,t,mund=(.02,.08,-.5)); schweiss(LA,t,.8)
    kamf(t,d,u,(.5,-5.0,1.2),(.8,-3.9,1.0),(0,0,1.5),36,zb=(.05,0,1.75))
def sz_peng_(u,p,d,t):
    TAG(); TT=[wz(14,i)-.02-(t-u) for i in(7,8,9)]; J3=VORN[:3]; w=[j for j,q in zip(J3,TT) if u>q]; himmel(t,-.4,.6*len(w),11,2); flieg((0,0,.05*sin(u*3)-.08*len(w)),(0,.05*sin(u*2)+sum(stoss(u,q,.07,6)*(-1)**i for i,q in enumerate(TT)),0)); traube(t,w); b=sum(stoss(u,q,1,14) for q in TT); ziel(LA,u,t,mund=(.08,.15,.6)); GEW.location=GEW.location+V((0,.08*b,-.1*b)); m=wm(GEW)@V((0,-1.02,.045)); FUN.setz(lambda i,z:(m+V(((z[0]-.5)*.3,-.2*z[1],.3*z[2])),.05*b) if b>.25 and i<14 else None); fs=[platzer(j,u,q) for j,q in zip(J3,TT)]; FET.setz(lambda i,z:fs[i%3](i,z)); blitz_(u,tuple(zip(J3,TT))); kamf(t,d,u,(.5,-6.2,1.5),(.2,-5.7,1.7),(0,0,2.6),36,wack=sum(stoss(u,q,1.,9) for q in TT))
WEG=VORN[:5]
def sz_sinkt(u,p,d,t):
    TAG(); himmel(t,0,3.2,11,1); drauf(GRD,(0,16,-30+6*p)); GRD.scale=(1.1,)*3; flieg((.1*sin(u*2),0,.1*sin(u*4)),(0,.06*sin(u*3),0)); traube(t,WEG[:3]); sitz(**{**FROH,'mund':(.12,.17,1)},kopf=(-.1,.15*sin(u*7),0),hl=(-.55,-.2,1.75+.08*sin(u*16)),hr=(.55,-.2,1.6+.08*sin(u*16+1))); q=LA.handw(1); drauf(GEW,q+V((0,-.06,.08)),(-1.2,.4,0)); kamf(t,d,u,(.2,-5.6,1.9),(0,-5.0,1.7),(0,0,1.7),36)
def sz_weg(u,p,d,t):
    TAG(); T=wz(15,6)-(t-u); v=max(0,u-T); himmel(t,0,2.6,11,1); drauf(GRD,(0,12,-26)); GRD.scale=(1.1,)*3; flieg((0,0,.05*sin(u*4)),(0,.05*sin(u*3)-.16*S(0,.3,v),0)); traube(t,WEG[:3]); k=S(0,.25,v); sitz(**({**FROH,'hl':(-.47,-.3,.98)} if v<=0 else {**ANGST,'hl':(-.47,-.36,.95)}),kopf=(.35*k,0,.35*k),blick=(.6*k,-.9*k),hr=mix((.52,-.45,1.35),(.62,-.45,.8),k)); q=LA.handw(1); a=V((.55,-.5,1.45)); drauf(GEW,a+V((.25*v,-.1*v,-3.6*v*v+.9*v)),(-1.2+v*5,.4+v*7,0)); kamf(t,d,u,(.3,-5.2,2.1),(.6,-4.9,2.6),(.1,0,1.5),36,zb=(.25,0,.9),wack=stoss(u,T,.5))
def sz_steuern(u,p,d,t):
    TAG(); himmel(t,1.8,2.2,11,1); drauf(GRD,(0,13,-20+5*p)); GRD.scale=(1.2,)*3; flieg((.45*sin(u*2.3),0,.1*sin(u*5)),(0,.18*sin(u*2.9),.9*sin(u*1.7))); traube(t,WEG[:4]); sitz(**MATT if False else dict(mund=(.1,.13,-.9),lid=.05,braue=(1.6,-1.)),kopf=(.05,0,.4*sin(u*5)),hl=(-.6,-.3,1.25+.25*sin(u*11)),hr=(.6,-.3,1.25+.25*sin(u*11+2.5)),fl=(-.2,-.5,.2+.12*sin(u*10)),fr=(.2,-.5,.2+.12*sin(u*10+2))); schweiss(LA,t,1.); kamf(t,d,u,(.3,-5.8,1.8),(0,-5.3,1.7),(0,0,1.6),36,wack=.15)
def sz_wo(u,p,d,t):
    TAG(); drauf(GRD,(1,8,-8.5+5.*p)); GRD.scale=(1.5,)*3; GRD.rotation_euler=(0,0,.2+.1*u); flieg((-.1,0,.2),(.05,.08*sin(u*4),pi+.3*sin(u*2)),.75); traube(t,WEG[:4]); sitz(kopf=(.3,0,.3*sin(u*6)),hl=(-.6,-.3,1.5),hr=(.6,-.3,1.5+.1*sin(u*12)),**dict(mund=(.1,.1,-.5))); zeig(FZ,True); FZ.location=(1.0,-.6,1.9+.06*sin(u*5)); FZ.scale=(1.25*pop(u,.08),)*3; FZ.rotation_euler=(pi/2-.35,.2*sin(u*4),0); kam(mix((.2,-4.9,4.6),(0,-4.6,4.9),p),(0,.6,1.1),36,t=t,wack=.1)
def haengt(u,t,zug): kabel(t,zug); flieg((0,.45,2.95-zug*.5+.03*sin(u*9)),(0,.12*sin(u*4)*exp(-u*.6),0)); traube(t,WEG)
def sz_leitung(u,p,d,t):
    TAG(); T=wz(17,3)-.12-(t-u); k=S(0,T,u); v=max(0,u-T); kabel(t,.35*S(0,.15,v)); flieg((mix(-1.6,0,k),.45,mix(5.6,2.8,k*k)+.12*stoss(u,T,1,5)*sin(v*25)),(0,mix(.25,0,k)+.14*stoss(u,T,1,3)*sin(v*12),0)); traube(t,WEG); sitz(**ANGST,kopf=(.3*(v<=0),0,.1*sin(u*20)),hl=(-.6,-.3,1.5),hr=(.6,-.3,1.5),fl=(-.25,-.5,.25),fr=(.25,-.5,.2)); o=V((0,.75,5.9)); FUN.setz(lambda i,z:(o+V((cos(6.3*z[0])*2.2*((z[1]+u*2.3)%1),-.4*z[2],1.2*sin(6.3*z[0])*((z[1]+u*2.3)%1)-1.8*((z[1]+u*2.3)%1)**2)),.05*(1-(z[1]+u*2.3)%1)) if v>0 else None); kamf(t,d,u,(.4,-6.8,3.6),(.1,-6.2,3.7),(0,0,4.6),36,wack=.1+stoss(u,T,1.6,5),zb=(0,0,4.3))
def sz_zack(u,p,d,t):
    T=wz(17,5)-.05-(t-u); T2=wz(17,6)-.05-(t-u); k=S(T,T+.08,u); licht_(mix(.34,.16,k),.5); welt(('33507f','1a2a4a')[u>T],mix(.75,.55,k)); fenster(lambda i:u<T+.03*(i//2)); [setattr(o,'hide_render',u>T) for o in LAT]; f=(u>T+.0) and (u<T+.08); OM.pose(pos=(-.75,-.6,0),rot=.3,**(BAFF if u<T else {**WUT,'mund':(.06+.1*gluck(u),.13,-.8)}),hl=(-.5,-.3,1.2),hr=(.5,-.35,1.55+.14*sin(u*18) if u>T else 1.)); FR.pose(pos=(.85,-.5,0),rot=-.3,**(BAFF if u<T else ANGST),kopf=(0,0,.3*sin(u*6)),hl=(-.5,-.3,1.5 if u>T else 1.),hr=(.5,-.3,1.5 if u>T else 1.)); TMI.hide_render=u<T2; TMI.location=(0,-1.5,2.75); TMI.scale=(.6*pop(u,T2),)*3; kamf(t,d,u,(.2,-6.2,1.9),(0,-5.5,1.8),(0,0,1.95),35,wack=stoss(u,T,1.5))
def sz_kratzer(u,p,d,t):
    TAG(); T=wz(18,3)-.15-(t-u); kabel(t,.3); flieg((1.7,2.4,2.9),(0,.05*sin(u*3),0)); traube(t,WEG); k=cl(u/T); z=2.7*(1-k*k); v=max(0,u-T); a=huepf(v,2.) if v>.25 else 0
    if u<T: LA.pose(pos=(-.35,-.1,z),rot=0,mund=(.1,.16,.8),lid=0,braue=(1.4,0),kopf=(.1,0,0),hl=(-.42,-.25,1.75),hr=(.42,-.25,1.75),fl=(-.2,-.1,.1),fr=(.2,-.1,.1))
    else: LA.pose(pos=(-.35,-.1,.12*a),rot=.15*sin(u*4),**{**FROH,'mund':(.11,.17,1)},kopf=(0,.12*sin(u*6),0),hl=(-.58,-.2,1.62),hr=(.58,-.2,1.62+.05*sin(u*14)),squash=1-.2*stoss(u,T,1,9))
    if u<T: seil_((-.35,-.15,z+1.75),(-.35,.6,6.),SEI,0,t); setz(SE2,[V((0,0,-9+.01*i)) for i in range(16)])
    else: [setz(o,[V((0,0,-9+.01*i)) for i in range(16)]) for o in(SEI,SE2)]
    STA.setz(lambda i,z_:(V((-.35+(z_[0]-.5)*(1+3*v),-.2+(z_[1]-.5),.08+.2*z_[2])),(.06+.13*z_[3])*(1-v/.6)) if 0<v<.6 and i<34 else None); STE.setz(lambda i,z_:(kopfp(LA,0)+V((.8*cos(6.3*z_[0]),-.1,.1+.7*sin(6.3*z_[0]))),.05*abs(sin(t*6+i))) if v>.2 else None); kamf(t,d,u,(.2,-6.0,1.8),(-.1,-5.0,1.6),(-.05,0,2.1),36,zb=(-.2,0,1.6),wack=stoss(u,T,.7))
def sz_polizei(u,p,d,t):
    TAG(); k=S(.1,.5,u); LA.pose(pos=(0,-.55,0),rot=0,mund=(.03,.15,.9) if u<.55 else (.03,.12,-.5),lid=.1,braue=(1.3,-.2),blick=(.8*sin(u*6),0),kopf=(0,0,.45*sin(u*6)),hl=(-.55,-.25,1.55),hr=(.55,-.25,1.55))
    for f,sg in((C1,-1),(C2,1)): f.pose(pos=(sg*mix(2.9,1.12,k),.25,0),rot=-sg*.5,**{**WUT,'mund':(.02,.12,-.9) if sg<0 else rede(u,-.5),'lid':.3},**(LAUF_(u,2.2) if k<1 else dict(hl=(.1,-.36,1.02),hr=(-.1,-.4,1.1)) if sg<0 else dict(hl=(-.35,-.5,1.35+.08*sin(u*14)),hr=(.3,-.3,.95))),kopf=(0,.08*sin(u*4+sg),0))
    for i in range(7): VO[i].location=(-3+i*1.0,5.1,0) if i!=3 else (0,0,-60)
    kamf(t,d,u,(.2,-5.8,1.5),(0,-5.0,1.55),(0,0,1.6),36)
LAUF_=lambda u,f=2.2,w=.36:lauf(u,f,w)
def sz_strafe(u,p,d,t):
    TAG(); T=wz(19,8)-.08-(t-u); v=u-T; C1.pose(pos=(-1.05,.2,0),rot=.45,mund=rede(u,-.4),lid=.25,braue=(-.4,1.1),kopf=(0,.05*sin(u*5),.1),hr=(.5,-.4,1.35),hl=(-.38,-.2,.95)); LA.pose(pos=(1.0,-.1,0),rot=-.4,**(BAFF if v<0 else ANGST),blick=(-.7,.1),kopf=(0,0,-.2),hl=(-.5,-.3,1.3) if v<0 else (-.28,-.25,1.55),hr=(.5,-.3,1.3) if v<0 else (.32,-.25,1.55)); drauf(ZET,(-.02,-.9-1.6*(1-S(-.15,0,v)),1.4),(0,.04*sin(u*4),0),v>-.15); ZET.scale=(.95+1.2*(1-S(-.15,0,v))+.08*stoss(u,T,1,8)*sin(v*30),)*3; schweiss(LA,t,1.) if v>0 else None; kamf(t,d,u,(.2,-5.9,1.7),(0,-5.0,1.6),(0,0,1.6),36,wack=stoss(u,T,1.3))
def sz_warum(u,p,d,t):
    TAG(); k=S(0,.3,u); LA.pose(pos=(0,.3,0),mund=(.03,.11,.3),lid=.1,braue=(1.3,.1),blick=(.7*sin(u*5),-.1),kopf=(0,.05*sin(u*4),.25*sin(u*5)),hl=(-.42,-.05,.72),hr=(.1,-.38,1.42))
    for i,(x,z,q) in enumerate(((-.62,1.28,.45),(-.25,1.12,.15),(.28,1.14,-.15),(.66,1.3,-.45))): drauf(MIC[i],(x*(1+.3*(1-k)),-.75-.9*(1-k),z-.9*(1-k)+.03*sin(u*9+i)),(.9,q,0))
    for i in range(7): s=(-1,1)[i%2]; VO[i].location=(s*(1.25+.55*(i//2)),-.15+.7*(i//2),.05*huepf(u+i*.2,2.5)); VO[i].rotation_euler=(0,0,-s*1.1)
    WHI.setz(lambda i,z:(V(((-1,1)[i%2]*(1.1+.8*z[0]),-.2+z[1],1.7+.5*z[2])),.2*(1-((t*2.6+z[3])%1)*4)) if i<10 and ((t*2.6+z[3])%1)<.25 else None); zeig(FZ,True); FZ.location=kopfp(LA,.5)+V((.62,0,.05+.05*sin(u*5))); FZ.scale=(1.1*pop(u,.15),)*3; FZ.rotation_euler=(pi/2,.2*sin(u*4),0); kamf(t,d,u,(.2,-5.6,1.6),(0,-4.7,1.6),(0,0,1.75),36)
def sz_sitzen(u,p,d,t):
    TAG(); T=wz(21,6)-.05-(t-u); flieg((0,.1,0)); k=S(T-.1,T+.25,u); himmel(t,-.4,0,6,5)
    if u<T-.1: sitz(mund=rede(u),lid=(.15,.15) if not .7<u<.85 else 1,braue=(1.1,.1),kopf=(0,.12*sin(u*4),0),hl=(-.55,-.4,1.15+.08*sin(u*7)),hr=(.55,-.4,1.15+.08*sin(u*7)),hrl=(-pi/2-.5,0,0),hrr=(-pi/2-.5,0,0))
    else: LA.pose(pos=(0,mix(.05,-.75,k),.45*sin(pi*k)+.1*huepf(max(0,u-T-.25),2.2)),mund=(.07+.06*gluck(u),.17,1),lid=(.1,.1) if u<d-.35 else (.1,1),braue=(1.2,.1),kopf=(0,.12*sin(u*5),0),hl=(-.58,-.25,1.6),hr=(.58,-.25,1.6+.06*sin(u*12))); konf(t,u-T)
    kamf(t,d,u,(.3,-4.8,1.4),(0,-4.9,1.5),(0,0,1.35),36,zb=(0,0,1.6),wack=stoss(u,T+.2,.5))
def sz_stuhl_(u,p,d,t):
    TAG(); g=pop(u,.02,.25); flieg((0,0,.25+.08*sin(u*5)),(0,0,(u-d)*2.8+.35),1.3*g); zeig(FZ,u>.3); FZ.location=(.72,-.7,2.3); FZ.scale=(1.1*pop(u,.35),)*3; FZ.rotation_euler=(pi/2,.2*sin(u*4),0); STE.setz(lambda i,z:(V((1.15*cos(t*1.5+i*pi/6),-.3,1.35+1.1*sin(t*1.5+i*pi/6))),.05*abs(sin(t*5+i)))); kamf(t,d,u,(.2,-5.2,1.9),(0,-4.5,1.8),(0,0,1.3),36)
def sz_museum(u,p,d,t):
    licht_(.5); welt('c9b09a',.62); flieg((0,1.2,.7),(0,0,.25*sin(u*.8)),1.25); FL.setz((-1.9+.5*u,2.2,6.0),(.05,-.1,.15),.34,False); k=S(.0,.5,u)
    for i,(x,y,ro) in enumerate(((-1.75,-.55,2.3),(1.8,-.5,-2.3),(-1.05,-1.25,2.8),(1.15,-1.3,-2.8))): VO[i].location=(x*(1+.5*(1-k)),y,.05*huepf(u+i*.3,2.)); VO[i].rotation_euler=(0,0,ro)
    WHI.setz(lambda i,z:(V(((-1,1)[i%2]*(1.3+.4*z[0]),-.9,1.9+.3*z[2])),.2*(1-((t*2.+z[3])%1)*4)) if i<8 and ((t*2.+z[3])%1)<.25 else None); STE.setz(lambda i,z:(V((1.0*(z[0]-.5)*2,.4,1.1+1.6*z[1])),.045*abs(sin(t*4+i)))); kamf(t,d,u,(.5,-6.6,2.5),(0,-5.5,2.2),(0,1,2.35),36)
def sz_frage(u,p,d,t):
    TAG(); flieg((.45,.1,0),(0,0,.0),1.1); himmel(t,-.4,0,6,5); k=S(.15,.4,u); LA.pose(pos=(-.95,-.3,0),rot=.3,lean=.04,mund=rede(u),lid=.1 if not .9<u<1.03 else 1,braue=(1.1,.2),kopf=(0,.08*sin(u*5),0),hr=mix((.42,-.1,.8),(.62,-.35,1.25+.05*sin(u*9)),k),hrr=(-pi/2-.3,0,.6) if k>.5 else None,hl=(-.4,-.2,.9)); zeig(FZ,u>.3); FZ.location=(.5,-.1,1.95+.05*sin(u*4)); FZ.scale=(1.3*pop(u,.3),)*3; FZ.rotation_euler=(pi/2,.18*sin(u*4),0); kamf(t,d,u,(.2,-5.6,1.6),(.05,-4.8,1.55),(-.1,0,1.5),36)
def sz_folgen2(u,p,d,t):
    TAG(); himmel(t,-1.,0,11,1.5); k=S(.05,.35,u); flieg((0,0,.25+.12*sin(u*2.6)),(0,.05*sin(u*2.2),.0)); traube(t); sitz(mund=rede(u),lid=(.12,.12) if not .9<u<1.1 else (.12,1),braue=(1.,.2),kopf=(0,.08*sin(u*3.5),0),hr=mix((.47,-.3,.98),(.16,-.68,1.32+.03*sin(u*14)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.52,-.3,1.7+.08*sin(u*15)),fl=(-.15,-.52,.2+.06*sin(u*6)),fr=(.15,-.52,.2-.06*sin(u*6))); konf(t); FL.setz((-9+6.5*u,9,4.9),(0,-.05,0),.8,False); kamf(t,d,u,(.2,-5.6,1.7),(0,-5.0,1.75),(0,0,1.75),36)
L_='GON LA '; B_=L_+'BAL WK '
BES=dict(hook=B_+'FL F2',cover=B_+'FL F2',dunkel='abend OM',pilot='feld LA FL WK',augen='praxis LA DO NEIN',kauf='garten GON LA PS',ballons='garten TX FR '+L_+'BAL',plan_='wueste SO '+L_+'BAL',gewehr='garten TX GW '+L_+'BAL',demo='garten GW '+B_,seil='garten PFL SE FR '+B_,rakete='unten '+B_,hoch='unten TX '+B_,kalt='EIS '+B_,duenn='EIS '+B_,folgen1='FL '+B_,cockpit='ck P1 P2',fenster_='cf GW '+B_,zielt='GW '+B_,peng_='GW '+B_,sinkt='GW unten '+B_,weg='GW unten '+B_,steuern='unten '+B_,wo='unten TX '+L_+'BAL',leitung='tag_str MA '+L_+'BAL',zack='abend OM FR TX',kratzer='tag_str MA SE '+L_+'BAL',polizei='tag_str LA C1 C2 volk',strafe='tag_str C1 LA ZE',warum='tag_str LA MI volk TX',sitzen='garten WK '+L_,stuhl_='garten GON TX',museum='MU GON FL volk',frage='garten TX WK '+L_,folgen2='FL '+B_)
def bild(t):
    s=[x for x in SCH if x['t']<=t+1e-6][-1]; an=set(BES[s['n']].split())|{'immer'}
    for n,c in KUL.items(): c.hide_render=n not in an
    for f in ALLE: f.w.parent=None
    [q.setz(None) for q in TEILE]; [setattr(o,'hide_render',True) for o in [T42,TMI,FZ,TM]+HM]; eis(False); [setattr(g,'location',(0,0,-60)) for g in VO]; sd.color=lin('ffe8c4')[:3]; GON.scale=(1,)*3; GRD.rotation_euler=(0,0,0); [zeig(g,False) for g in WKS] if 'WK' not in an else None
    licht_(1.2); welt('8cc4ee',1.); u=t-s['t']; d=s['e']-s['t']; globals()['sz_'+s['n']](u,u/d,d,t)
if __name__=='__main__': from laufwerk import los; los(globals())
