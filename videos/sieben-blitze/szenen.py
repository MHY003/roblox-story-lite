import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from natur import *; import szene3d as Z
EIN=[((1,0),'treffer'),((1,5),'russ'),((2,0),'vorstell'),((2,4),'schild'),((3,0),'turm'),((3,3),'flucht'),((3,9),'bein'),((4,0),'truck'),((4,8),'brauen'),((5,0),'garten'),((5,5),'schulter'),((6,0),'haus'),((6,6),'haare'),((7,0),'kanister'),((8,0),'folgen1'),((9,0),'jagd'),((9,5),'jagd2'),((9,10),'loesch'),((10,0),'spazier'),((10,4),'renn'),((11,0),'angeln'),((12,0),'baer'),((13,0),'ast'),((13,6),'tafel'),((14,0),'rekord'),((14,1),'chef'),((15,0),'folgen2')]
start(); sc=Z.sc; D,SCH,W=schnitt(EIN); F=24; wz=lambda s,w:W[s-1][w][1]
# ---------- Figuren: R = Roy, S = Roy verkohlt, C = Chef, BA = Bär
def fig(n,**k): kulisse(n); f=Figur(**k); return f
RK=dict(mantel='a39a72',hose='3d4a35',schuh='3a2416',haar='6a4526',krawatte='2f3d2a',marke=True)
R=fig('R',haut='eab08c',hut='ranger',hutf='c9ab74',nase=1.15,rot=0,**RK); KR=Skelett(R)
S_=fig('S',haut='e8a27c',hut='igel',hutf='2a211d',nase=1.15,**{**RK,'mantel':'7d7558','hose':'323c2c','krawatte':'20281d'}); 
def fleck(x,z,g,n):   # Rußfleck auf der Gesichtsfläche
    q=random.Random(n); m=mat('6b625c',1,noise=.3,skal=40)
    for _ in range(4): a,b=x+q.uniform(-.03,.03)*g,z+q.uniform(-.025,.025)*g; o=kugel((.036*g*q.uniform(.6,1),.007,.03*g*q.uniform(.6,1)),m,S_.kopf,gesicht(a,b,.001)); o.rotation_euler=(math.atan2(-b*.7,.3),0,math.atan2(a,.3))
[fleck(*a) for a in((.2,-.05,1.,1),(-.19,-.09,.8,2),(-.09,.23,1.1,3),(.13,.25,.7,4),(.07,-.27,.8,5))]; [kugel((.05,.02,.04),mat('4a443c',1),S_.k,(x,-.87*math.sqrt(.33**2-x*x)*1.02,z)) for x,z in((.17,.85),(-.12,1.0),(-.2,.72))]
KS=Skelett(S_)
C=fig('C',haut='f0bf9c',hut='ranger',hutf='b8965c',bart='b9b4ab',haar='b9b4ab',bauch=1.25,nase=.85,mantel='a39a72',hose='3d4a35',krawatte='2f3d2a',marke=True)
kulisse('BA'); BA=Figur(haut='6b4426',mantel='6b4426',hose='5f3b20',schuh='4a2d18',haar='4a2d18',weste='b08a5c',hut=None,bauch=1.4,nase=.01,tier=True); BG=leer(); BG.scale=(1.3,)*3; BA.w.parent=BG
# ---------- immer da: Blitz, Feuer, Rauch, Wolke, fliegender Hut
kulisse('immer'); BZ=Blitz(); FE=Feuer(); RAU=Teile(26,rauch('4a4644',.6)); DAM=Teile(24,rauch('f0f4f8',.5)); HF=leer(); ranger_hut(mat('c9ab74',.85,noise=.2,skal=70),HF); STE=Teile(9,mat('ffe14a',licht=4)); KON=Teile(60,mat('ffd24a',.3,metall=.5,licht=.4),kasten((1,.2,1.5),mat('ffd24a',.3,metall=.5,licht=.4),rund=0)); GRA=Teile(50,mat('4a3826',1)); WT=Teile(70,mat('9fdcff',.05,alpha=.8,licht=.3)); REG=Teile(150,mat('cfe4f7',.1,alpha=.5,licht=.4))
kulisse('WO'); WOL=Wolke()
# ---------- WALD
kulisse('wald'); GRS=mat('5d8a3c',.95,noise=.28,skal=5); r=random.Random(3); nx,ny=60,40
mesh([(-40+80*i/nx,-9+42*j/ny,(max(0,(-9+42*j/ny)-4)*.05+.12*sin(i*.9+j*.5)*cl((-9+42*j/ny-3)/4))-.0) for j in range(ny+1) for i in range(nx+1)],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],GRS)
TS=mat('4d3422',.9,noise=.3); TG=[mat(c,.9,noise=.3,skal=9) for c in('2f6b3c','3a7a40','255a38')]
UR=[tanne((0,0,-50),1,m,TS) for m in TG]
def tn(p,s):
    n=leer(); n.location=p; n.scale=(s,)*3; n.rotation_euler=(0,0,r.uniform(0,6))
    for c in r.choice(UR).children: k=c.copy(); AKT[0].objects.link(k); k.parent=n
for i in range(44): y=r.uniform(5.5,17); tn((-26+i*1.2+r.uniform(-.4,.4),y,max(0,y-4)*.05-.05),r.uniform(1.,1.7))
for x,y,z,a,b in((-22,46,-2,20,11),(4,52,-3,24,15),(28,46,-2,20,12),(-6,40,-3,15,8),(16,40,-3,14,7.5)): kugel((a,5,b),mat('5f7fa6' if y>44 else '4f7a78',1,noise=.08,skal=.3),None,(x,y,z))
ga=mesh([(-.03,0,0),(.03,0,0),(.0,-.04,.22)],[(0,1,2)],mat('7bab48',.9),None,False)
ga.location=(0,0,-9)
for i in range(420): x,y=r.uniform(-9,9),r.uniform(2.2,5); klon(ga,(x,y,.02),(r.uniform(-.4,.2),0,r.uniform(-1,1)),r.uniform(.7,1.5))
blu=kugel(.045,mat('fff3c4',.6),None,(0,0,-9),n=10); blv=kugel(.045,mat('e86a8a',.6),None,(0,0,-9),n=10); [klon(r.choice((blu,blv)),(r.uniform(-9,9),r.uniform(2.2,5),.16)) for _ in range(70)]
sd=bpy.data.lights.new('sonne','SUN'); sd.angle=.12; sd.color=lin('ffe6c0')[:3]; SO=neu('sonne',sd); SO.rotation_euler=V((.45,.75,-.75)).to_track_quat('-Z','Y').to_euler(); FU=licht('AREA',(3.5,-6,4),(0,0,1),300,'bcd4ff',3)
# ---------- STRASSE, TRUCK
kulisse('strasse'); flaeche((-40,-3.2,.03),(40,-3.2,.03),(40,1.6,.03),(-40,1.6,.03),mat('3b3f46',.7,noise=.25,skal=4)); [kasten((1.5,.12,.01),mat('f0c33c',.7),None,(-36+3*i,-.85,.035),0) for i in range(25)]; [kasten((80,.1,.01),mat('e8e4d8',.7),None,(0,y,.035),0) for y in(-3.0,1.4)]
[(rohr([(x,2.1,0),(x,2.1,.75)],.05,mat('e8e4d8',.7)),kasten((.12,.03,.12),mat('d63a2a',.4,licht=.5),None,(x,2.03,.62),0)) for x in range(-36,37,4)]
kulisse('TR'); TR=Truck()
# ---------- SCHILD
kulisse('schild'); HO=mat('6b4326',.6,noise=.25,skal=8); HD=mat('4a2d18',.7,noise=.25,skal=8); GO=mat('f6d98a',.5,licht=.3)
[kasten((.18,.18,2.6),HD,None,(x-.45,1.0,1.2),.03) for x in(-.85,.85)]; [kasten((2.05,.12,.42),HO,None,(-.45,.9,1.25+.43*i),.03) for i in range(3)]; text('SHENANDOAH',.25,GO,None,(-.45,.82,2.1),tief=.015); text('NATIONALPARK',.215,GO,None,(-.45,.82,1.68),tief=.015); text('VIRGINIA',.3,GO,None,(-.45,.82,1.26),tief=.015); kasten((2.3,.4,.1),HD,None,(-.45,.95,2.6),.03)
# ---------- TURM
kulisse('turm'); TH=4.2
[rohr([(x*1.35,3.2+y*1.35,0),(x*.95,3.2+y*.95,TH)],.09,HD) for x in(-1,1) for y in(-1,1)]
for k in range(3):
    a,b=k*TH/3,(k+1)*TH/3; g=lambda z:1.35-.4*z/TH
    for sg in(-1,1): rohr([(-sg*g(a),3.2-g(a),a),(sg*g(b),3.2-g(b),b)],.045,HD); rohr([(sg*g(a),3.2-g(a),a),(sg*g(b),3.2+g(b),b)],.045,HD)
    rohr([(-g(b),3.2-g(b),b),(g(b),3.2-g(b),b)],.05,HD)
kasten((2.9,2.9,.14),HO,None,(0,3.2,TH+.05),.02); [kasten((.12,.12,1.9),HO,None,(x,3.2+y,TH+1.),.02) for x in(-1,1) for y in(-1,1)]; [kasten((2.1,.1,.85),HO,None,(0,3.2+y,TH+.5),.02) for y in(-1,1)]; [kasten((.1,2.,.85),HO,None,(x,3.2,TH+.5),.02) for x in(-1,1)]; o=dreh([(1.95,0),(0,1.05)],mat('7a3a2a',.8,noise=.2),None,4); o.location=(0,3.2,TH+1.95); o.rotation_euler=(0,0,pi/4); o.data.polygons.foreach_set('use_smooth',[False]*4)
[rohr([(x,1.75,0),(x,2.05,TH+.1)],.035,HO) for x in(-.25,.25)]; [rohr([(-.25,1.75+.3*i/14,.3*i),(.25,1.75+.3*i/14,.3*i)],.028,HO) for i in range(1,14)]; FE2=Feuer(60); FE3=Feuer(40); TL=licht('POINT',(0,1.2,TH+1.2),(0,0,0),0,'ff8a3a',.5)
# ---------- GARTEN
kulisse('garten'); PU=mat('f4efe2',.8,noise=.04); kasten((7,3,3.2),mat('e9d9b0',.85,noise=.06,skal=4),None,(-1.2,5.2,1.6),0); [kasten((7,.05,.03),mat('c9b78a',.8),None,(-1.2,3.68,.35+.3*i),0) for i in range(10)]; o=mesh([(-5.1,3.2,3.1),(2.7,3.2,3.1),(2.7,5.3,4.7),(-5.1,5.3,4.7)],[(0,1,2,3)],mat('8a3f34',.85,noise=.2,skal=5),None,False); kasten((1.05,.12,2.1),mat('3f6b8a',.4),None,(.9,3.66,1.05),.03); kasten((1.3,.1,2.3),PU,None,(.9,3.69,1.12),.02); kugel(.05,mat('d9b04a',.2,metall=1),None,(.5,3.56,1.05))
kasten((1.5,.1,1.35),PU,None,(-1.2,3.67,1.75),.03); [kasten((.6,.1,.55),mat('bfe0f5',.1,licht=.5),None,(-1.2+x,3.64,1.75+z),0) for x in(-.34,.34) for z in(-.3,.3)]
[(kasten((.13,.05,.85),PU,None,(-6+.28*i,2.3,.43),.02),dreh([(.09,0),(0,.1)],PU,None,4)) for i in range(44)]; [kasten((12.5,.05,.09),PU,None,(0,2.35,z),.01) for z in(.25,.62)]
BLU=[]; q=[mat(c,.6) for c in('e8433a','ffb52e','f07ab0','fff3c4')]
for i in range(16):
    g=leer(); x=-1.9+.27*i; g.location=(x,1.2+.35*(i%2),0); h=.45+.2*((i*7)%5)/5; rohr([(0,0,0),(.02,0,h)],.014,mat('3f7a35'),g); [kugel((.075,.03,.075),q[i%4],g,(.085*cos(a),-.02,h+.085*sin(a))) for a in [pi/3*j for j in range(6)]]; kugel(.05,mat('6b4326' if i%4 else 'ffd23c'),g,(0,-.04,h)); BLU.append(g)
kasten((4.6,1.0,.12),mat('4a3020',1,noise=.4,skal=12),None,(0,1.35,.02),.05)
GK=leer(); BL=mat('4b87b8',.25,metall=.4); dreh([(0,0),(.15,0),(.15,.27),(.13,.29)],BL,GK,24); rohr([(.13,0,.08),(.3,0,.2),(.36,0,.33)],[.03,.022,.02],BL,GK); dreh([(.02,0),(.06,.04),(0,.05)],BL,GK,14).location=(.37,0,.33); rohr([(-.14,0,.05),(-.27,0,.16),(-.14,0,.28)],.018,BL,GK)
# ---------- WACHHAUS
kulisse('haus'); dielen(-3,3,-4,2.4,.3); WB=[mat(c,.7,noise=.2,skal=6) for c in('9a6b42','8d6039')]; [kasten((6.4,.1,.29),WB[i%2],None,(0,2.4,.15+.3*i),.02) for i in range(4)]; [kasten((g,.1,.29),WB[i%2],None,(x,2.4,.15+.3*i),.02) for i in range(4,9) for g,x in((2.3,-2.05),(2.75,1.82))]; [kasten((6.4,.1,.29),WB[i%2],None,(0,2.4,.15+.3*i),.02) for i in range(9,14)]; FL_=flaeche((-1.2,3.2,1),(.7,3.2,1),(.7,3.2,3),(-1.2,3.2,3),mat('3c5478',licht=.9)); [kasten(g,HD,None,p,.02) for g,p in(((1.5,.16,.1),(-.23,2.36,1.2)),((1.5,.16,.1),(-.23,2.36,2.7)),((.1,.16,1.6),(-.95,2.36,1.95)),((.1,.16,1.6),(.48,2.36,1.95)),((.06,.12,1.5),(-.23,2.38,1.95)))]
kasten((2.2,.85,.09),mat('7a4a2a',.3,noise=.25,skal=7),None,(0,-.72,.84),.02); [kasten((.1,.1,.8),HD,None,(x,y,.4),.01) for x in(-1,1) for y in(-1.05,-.4)]; kasten((1.1,.05,.8),mat('e6d8a8',.9,noise=.1),None,(1.55,2.32,2.0),.01); text('PARK',.2,mat('7a3a2a'),None,(1.55,2.28,2.25)); rohr([(1.15,2.28,1.75),(1.4,2.28,1.95),(1.65,2.28,1.8),(1.95,2.28,2.05)],.015,mat('c23a2a')); 
TA=leer(); dreh([(0,0),(.06,0),(.065,.15),(.055,.15),(.05,.02)],mat('f2efe6',.2),TA,20); rohr([(.06,0,.12),(.11,0,.08),(.06,0,.03)],.012,mat('f2efe6',.2),TA); TA.location=(.45,-.85,.89); RA=leer(); kasten((.46,.2,.3),mat('8a3f34',.4),RA,(0,0,.15),.04); dreh([(.0,0),(.09,.0)],mat('e6d8a8',.6),RA,20).rotation_euler=(pi/2,0,0); RA.children[1].location=(-.1,-.105,.16); rohr([(.18,0,.3),(.3,0,.75)],.007,mat('c0c4c8',.3,metall=.8),RA); RA.location=(-.7,-.68,.885)
HL1=licht('AREA',(-1.5,-3.4,3.2),(0,0,1.2),200,'ffd9ae',1.6); HL2=licht('AREA',(2.4,-1.8,2.6),(0,0,1.2),70,'9dbcff',1.4); HL3=licht('AREA',(0,.8,3.7),(0,0,1),90,'ffb870',1.)
# ---------- KANISTER, TEICH, ANGEL, FORELLE, AST
kulisse('KA'); KAN=leer(); KM=mat('2f6fae',.35); kasten((.34,.2,.42),KM,KAN,(0,0,.21),.04); rohr([(-.12,0,.42),(-.12,0,.5),(.06,0,.5),(.06,0,.42)],.02,KM,KAN); rohr([(.12,0,.41),(.15,0,.48)],.035,mat('e8e4d8',.4),KAN); text('WASSER',.075,mat('ffffff',.6),KAN,(0,-.105,.24)); STRL=rohr([(0,0,0)]*8,.05,mat('8fd4f7',.05,alpha=.75,licht=.3))
kulisse('teich'); WA=mat('2f7fa8',.06,noise=.05,skal=2); q=dreh([(2.9,.05),(0,.05)],WA,None,60); q.location=(-1.5,-2.75,0); q.scale=(1,.75,1); [kugel((r.uniform(.15,.3),r.uniform(.12,.22),r.uniform(.1,.2)),mat('8b9096',.9,noise=.25,skal=8),None,(-1.5+3.*cos(a),-2.75+2.25*sin(a),.05)) for a in [2*pi*i/40+.02*(i%3) for i in range(40)]]
for i in range(16): x,y=-3.6+.12*i,-1.0+.25*(i%3); h=r.uniform(.7,1.2); rohr([(x,y,0),(x+.06,y,h)],.015,mat('5d8a3c')); kugel((.03,.03,.11),mat('5a3a20',.9),None,(x+.06,y,h))
kulisse('AN'); RUT=rohr([(0,0,0)]*8,[.022-.0024*i for i in range(8)],mat('a87848',.4)); SNR=rohr([(0,0,0)]*8,.006,mat('f4f4f0',.5,licht=.4)); SWI=kugel(.06,mat('e8433a',.3),None,(0,0,0)); FI=leer(); FM=mat('8fa88a',.2,metall=.4,noise=.35,skal=26); kugel((.09,.055,.27),FM,FI); kugel((.12,.018,.07),FM,FI,(0,0,-.3)); kugel((.03,.012,.08),mat('c97a5a',.4),FI,(.085,0,.0)); kugel((.05,.05,.12),mat('d9a58a',.3),FI,(-.035,-.015,.02)); [(kugel(.026,mat('fbf8f2',.2),FI,(0,sg*.045,.18)),kugel(.013,mat('0a0a0c',.1),FI,(0,sg*.066,.185))) for sg in(-1,1)]
kulisse('AS'); AST=leer(); rohr([(0,0,-.15),(.02,0,.4),(-.02,.02,.95),(.03,0,1.25)],[.045,.055,.06,.05],HD,AST); rohr([(.0,0,.6),(.2,0,.85)],[.03,.015],HD,AST); [kugel((.07,.02,.11),mat('4f8a3a',.8),AST,(.2+.05*i,0,.92+.05*i)) for i in(0,1)]; BEU=kugel((.11,.1,.14),mat('e06a5a',.35),None,(0,0,-9))
kulisse('TA'); kasten((1.75,.08,1.5),mat('26332c',.9,noise=.1),None,(-.55,.7,1.55),.02); [kasten(g,HO,None,p,.02) for g,p in(((1.95,.12,.1),(-.55,.68,2.34)),((1.95,.12,.1),(-.55,.68,.78)),((.1,.12,1.6),(-1.47,.68,1.55)),((.1,.12,1.6),(.37,.68,1.55)),((.1,.1,1.),(-1.2,.75,.4)),((.1,.1,1.),(.1,.75,.4)))]; KRE=mat('f2f0e6',.9,licht=.35); text('BÄREN',.27,KRE,None,(-.55,.65,2.1),tief=.004); STRI=[]
for i in range(22):
    g_,j=divmod(i,5); x=-1.27+.52*(g_%3); z=1.6-.52*(g_//3); STRI.append(rohr([(x+.1*j,.645,z-.17),(x+.1*j,.645,z+.17)] if j<4 else [(x-.06,.64,z-.12),(x+.36,.64,z+.12)],.014,KRE))
KRD=rohr([(0,0,0),(0,0,.12)],.016,mat('ffffff',.9))
kulisse('PO'); [kasten(g,mat(c,.4),None,p,.03) for g,c,p in(((1.3,.9,.45),'c9a24a',(0,0,.22)),((1.2,.9,.28),'9aa3ad',(-1.25,0,.14)),((1.2,.9,.18),'a5673a',(1.25,0,.09)))]; text('1',.34,mat('3a2416'),None,(0,-.46,.23)); POK=leer(); GP=mat('ffd24a',.15,metall=.9,licht=.15); dreh(weich([(0,0),(.13,0),(.12,.04),(.03,.09),(.035,.17),(.14,.26),(.17,.45),(.15,.45),(0,.25)]),GP,POK,32); [rohr([(sg*.15,0,.42),(sg*.26,0,.38),(sg*.2,0,.26),(sg*.1,0,.24)],.018,GP,POK) for sg in(-1,1)]; [rohr(p,.02,mat('d63a2a',.4),POK) for p in([(.02,-.165,.42),(-.04,-.17,.35),(.03,-.165,.35),(-.03,-.15,.27)],)]
kulisse('SI'); SCM=leer(); rohr([(0,0,0),(0,0,1.25)],.018,mat('c0c4c8',.2,metall=.9),SCM); dreh([(0,1.25),(.012,1.4),(0,1.5)],mat('c0c4c8',.2,metall=.9),SCM,10); [mesh([(0,0,1.25)]+[(.72*sin(pi/2*k/6)*cos(a),.72*sin(pi/2*k/6)*sin(a),.93+.32*cos(pi/2*k/6)) for k in range(1,7) for a in(2*pi*i/8,2*pi*(i+1)/8)],[(0,1,2)]+[(2*k+1,2*k+2,2*k+4,2*k+3) for k in range(5)],mat('d63a2a' if i%2 else 'f4efe2',.6),SCM) for i in range(8)]
# =================== Helfer
def gluck(t): return .5+.5*sin(t*13)
FI.scale=(1.55,)*3
def drauf(o,p,rot=(0,0,0),an=True): o.location=p; o.rotation_euler=rot; zeig(o,an)
def kopfp(f,z=.36): bpy.context.view_layer.update(); return f.kopf.matrix_world@V((0,0,z))
def rq(p,v,an=True,c=RAU,gr=1.,h=1.1):   # Qualm ab Punkt p
    c.setz((lambda i,z:(V(p)+V(((z[1]-.5)*.35+.12*sin(v*2+i),(z[2]-.5)*.3,((z[0]+v*.7)%1)*h)),gr*(.05+.17*((z[0]+v*.7)%1))) if (z[0]+v*.7)>=1 or v>1 else None) if an else None)
def licht_(tag=1.,f=1.): sd.energy=3.4*tag; FU.data.energy=360*mix(1,tag,.4 if tag>.1 else 1)*f
LI=[1.]
def dunkel(): licht_(.05); [setattr(l.data,'energy',4) for l in(HL1,HL2,HL3)]; welt('0a1430',.35)
def zitter(f,t,beine=True,**k):
    j=.03*sin(t*95); f.pose(**{**dict(mund=(.16,.15,-.2),lid=0,braue=(1.7,-.4),hl=(-.6,-.1,1.45+j),hr=(.6,-.1,1.45-j),fl=(-.26,0,.02),fr=(.26,0,.02),bob=.06,kopf=(0,j*2,0)),**k})
    if not f.sk.kn[0].hide_render: f.sk.an(True,beine)
def schlag(t,T,ziel,A,KA_,oben=None,dick=1.,B='S'):   # 0 davor, 1 Lichtblitz, 2 Skelett, 3 danach
    v=t-T; n=0 if v<0 else 1 if v<.085 else 2 if v<.36 else 3; KUL[A].hide_render=n==3 and A!=B; KUL[B].hide_render=not(n==3 or A==B)
    if n in(1,2): BZ.setz(oben or V(ziel)+V((-.5,.6,5.2)),ziel,int(v*16)+int(T*7),dick*(1.5 if n==1 else 1.),1000 if n==1 else 260)
    if n==1: welt('dcecff',1.4)
    if n==2: dunkel(); KA_.an(True)
    return n
def hut_weg(v,p,an=True): drauf(HF,V(p)+V((.9*v,-.5*v,3.4*v-4.2*v*v)),(5*v,3*v,2*v),an and 0<v<1.5)
LAUF=lambda u,f=2.2,w=.36:lauf(u,f,w)
ANGST=dict(mund=(.13,.13,-.7),lid=0,braue=(1.6,-.5)); BAFF=dict(mund=(.035,.07,-.1),lid=(.12,.12),ulid=.0,blick=(0,0))
# =================== Spielszenen
def sz_treffer(u,p,d,t):
    licht_(.75); REG.setz(regen(t)); T=[.32,1.02,1.72]; T=[x for x in T if x<d-.45]; k=[x for x in T if x<=t]; j=len(k)-1; l=huepf(u,2.4); WOL.setz((-.35,1.2,3.65),.0,.95,(.2,-.9),l,t=t)
    R.pose(lean=-.05,bob=.03*l,mund=(.1,.15,1),lid=.15,braue=(.9,0),hr=(.45,-.4,1.65+.06*sin(u*16)),hl=(-.42,-.1,.85)); KUL['S'].hide_render=j<0
    if j>=0:
        v=t-k[-1]; A,K=(R,KR) if j==0 else (S_,KS); q=min(1,v/.3); n=schlag(t,k[-1],(0,-.05,2.0),'R' if j==0 else 'S',K); KUL['R'].hide_render=j>0 or n==3
        if n in(1,2): zitter(A,t)
        else: S_.pose(pos=(0,0,.0),bob=-.08*exp(-(v-.36)*8),mund=(.03+.05*j,.08,-.4),lid=.0,braue=(1.3,-.2),kopf=(0,.12*sin(v*14),0),hl=(-.6,-.1,1.05),hr=(.6,-.1,1.05)); rq(kopfp(S_),v+.6)
        hut_weg(t-k[0]-.1,(0,0,2.0)); 
    w=2.2*exp(-(t-k[-1])*7) if k else .1; kam(mix((.25,-5.2,1.75),(0,-3.9,1.75),S(0,d,u)),(0,0,1.72),40,wack=w,t=t)
def sz_russ(u,p,d,t):
    licht_(.8); k=S(.55,.85,u); b=1 if .28<u<.36 or 1.3<u<1.38 else 0; S_.pose(rot=0,mund=mix((.02,.06,-.2),(.09+.04*gluck(u*.7),.16,1),k),lid=b,braue=(.8,.1),kopf=(0,.05*sin(u*4),0),hr=mix((.36,-.2,.85),(.42,-.5,1.38+.02*sin(u*12)),k),hrr=(-pi/2,0,0) if k>.5 else None,hl=(-.4,-.1,.8)); rq(kopfp(S_),u+1.2,gr=1.2); h=S(.05,.3,u); m=S_.kopf.matrix_world@V((0,-.34,-.2))
    DAM.setz((lambda i,z:(m+V(((z[1]-.5)*.25,-.75*(u-.3),.35*(u-.3)+(z[2]-.5)*.2)),.035+.06*(u-.3)) if i<9 else None) if .3<u<1. else None); WOL.setz((-.7,2.2,3.0),.1,.8,(.4,-.6),.8,t=t); kam(mix((.1,-3.1,1.7),(-.05,-2.35,1.68),S(0,d,u)),(0,0,1.62),42,t=t)
def sz_vorstell(u,p,d,t):
    licht_(1.25); TR.setz(1.4,1.2,2.6); k=S(.1,.4,u); R.pose(pos=(-.25,0,0),rot=.08,bob=.012*sin(u*7),mund=(.05+.07*gluck(u*.6),.15,1),lid=.12,braue=(.7,.1),kopf=(0,.05*sin(u*3),0),hr=mix((.4,-.1,.8),(.3,-.36,1.83),k),hrr=(-.5,.7,0) if k>.6 else None,hl=(-.3,-.26,.95)); kam(mix((.9,-4.6,1.3),(.1,-3.4,1.55),S(0,d,u)),(-.05,0,1.42),40,t=t)
def sz_schild(u,p,d,t):
    licht_(1.2); k=S(.05,.35,u); R.pose(pos=(.88,.05,0),rot=-.3,lean=.02,mund=(.05+.08*gluck(u*.6),.15,1),lid=(.1,.1) if not .7<u<.95 else (.1,1),braue=(.8,.1),hl=mix((-.4,-.1,.8),(-.5,.0,1.0),k),hr=mix((.3,-.26,.95),(.25,-.55,1.4),k),blick=(-.2,0)); z=mix(4.6,3.15,S(.35,.85,u)); WOL.setz((-.75,1.7,z),.25,.72,(.6,-.8),.3+.3*sin(u*5),t=t); kam(mix((0,-5.2,1.6),(0,-4.7,1.8),S(0,d,u)),(-.12,.4,1.75),31,t=t)
def turmfeuer(t,n=1.): FE2.setz((0,3.4,TH+2.2),t,1.3,1.7,.42,n); FE3.setz((0,4.3,TH+.3),t+.4,1.0,1.5,.4,n); TL.data.energy=130+40*sin(t*17)
def sz_turm(u,p,d,t):
    licht_(.6); REG.setz(regen(t,5,-3,3,8)); turmfeuer(t,S(-.4,.5,u)); T=.12; v=u-T
    if 0<v<.34: BZ.setz((-1.4,3.4,TH+7),(0,3.0,TH+2.9),int(v*16),1.6,2500)
    R.pose(pos=(.0,2.35,TH+.1),rot=.3*sin(u*9),**ANGST,hl=(-.5,-.2,1.6+.12*sin(u*22)),hr=(.5,-.2,1.6-.12*sin(u*22)),bob=.05*huepf(u,3)); WOL.setz((1.5,4.6,TH+3.3),-.15,1.1,(-.4,-.6),.9,t=t); kam(mix((1.4,-5.6,1.2),(.7,-4.0,2.9),S(0,d,u)),mix((0,2.6,4.2),(0,2.6,TH+1.2),S(0,d,u)),30,wack=2*exp(-v*6) if v>0 else .1,t=t)
def sz_flucht(u,p,d,t):
    licht_(.65); REG.setz(regen(t,5,-3,3,8)); turmfeuer(t); y=mix(1.2,-1.4,p); R.pose(pos=(.0,y,0),rot=.1*sin(u*5),lean=.2,**ANGST,kopf=(-.1,0,.5*sin(u*4)),**LAUF(u)); WOL.setz((mix(1.3,.9,p),2.2,mix(4.6,3.5,p)),-.1,1.,(-.3,-.8),.9,t=t); kam((.5,y-3.9,1.0),(0,y+.4,1.75),32,wack=.3,t=t)
def sz_bein(u,p,d,t):
    licht_(.7); REG.setz(regen(t)); turmfeuer(t); T=t-u+.1; a=(.16,-1.6,.45); n=schlag(t,T,a,'R',KR,(1.2,-.6,6)); WOL.setz((.9,1.6,3.45),-.1,.9,(-.3,-.8),1,t=t)
    if n<3: zitter(R,t,pos=(0,-1.4,0),fr=(.45,-.3,.35))
    else:
        v=t-T-.36; h=huepf(v,2.6); S_.pose(pos=(.25*sin(v*3),-1.4,.22*h),rot=.25*sin(v*5),lean=.12,mund=(.11,.12,-.7),lid=(.7,.7) if h<.5 else 0,braue=(1.2,-.9),fr=(.1,-.46,.55),fl=(-.08,0,0),hl=(-.05,-.52,.78),hr=(.22,-.52,.8)); bpy.context.view_layer.update(); f=S_.schuh[1].matrix_world.translation; rq(f+V((0,-.05,.1)),v+1.2,gr=.9,h=.8); FE.setz(f+V((0,-.05,.1)),t,.08,.35,.08); hut_weg(v,(0,-1.4,2))
    kam(mix((.4,-5.9,1.3),(.2,-5.2,1.3),S(0,d,u)),(.05,-1.4,1.15),38,wack=2.5*exp(-(t-T)*6) if t>T else .1,t=t)
def beinlos(f): [setattr(o,'hide_render',True) for o in f.bein+[c for g in f.schuh for c in g.children]]
def fahrer(x,f,t,**k):
    f.pose(pos=(x-.12,-.05,-.06+.015*sin(t*30)),rot=pi/2-.75,hl=(-.15,-.5,1.12),hr=(.15,-.5,1.12),squash=.93,**k); beinlos(f)
def sz_truck(u,p,d,t):
    licht_(.8); REG.setz(regen(t,9,-3,4,6)); x=-4+u*3.2; T=wz(4,7)-.05; TR.setz(x,0,0,t); WOL.setz((x-.4,1.8,3.45),.1,.95,(.2,-.8),.4+.5*(t>T-.3),t=t); n=schlag(t,T,(x-.0,-.1,2.3),'R',KR,(x-.4,1.2,3.2),1.2)
    if n in(1,2): zitter(R,t,pos=(x-.12,-.05,-.06),rot=.6,hl=(-.4,-.2,1.5),hr=(.4,-.2,1.5),squash=.93,beine=False)
    else: fahrer(x,R,t,mund=(.03+.06*gluck(u*.7),.14,1) if u<T-(t-u)-.2 else (.08,.1,-.3),lid=.15,braue=(.5,0)); fahrer(x,S_,t,**BAFF)
    if n==3: rq((x-.1,-.4,1.9),1.5+t-T)
    k=S(0,d,u); kam((x+mix(2.4,1.2,k),mix(-5.6,-4.6,k),1.7),(x+mix(.2,.0,k),0,mix(1.55,1.75,k)),34,wack=2.5*exp(-(t-T)*6) if t>T else .35,t=t)
BRW=None
def sz_brauen(u,p,d,t):
    licht_(.9); x=3+u*.8; TR.setz(x,0,0,t); b=1 if .15<u<.23 or .32<u<.4 else 0; k=S(.45,.8,u); S_.pose(pos=(x-.12,-.05,-.06),rot=.55,squash=.93,mund=mix((.02,.06,-.2),(.06,.11,-.9),k),lid=b,ulid=0,blick=(0,1.1*k),kopf=(-.08*k,0,0),hl=(-.2,-.38,1.36),hr=mix((.2,-.38,1.36),(.2,-.46,1.66),k),hrr=(-.4,0,0)); beinlos(S_); [setattr(o,'hide_render',True) for o in S_.braue]
    bpy.context.view_layer.update(); 
    for i,o in enumerate(BRA): v=max(0,u-.25-.12*i); q=S_.kopf.matrix_world@V(((-.115,.115)[i],-.33-.12*v,.2)); drauf(o,q+V((.05*sin(v*9),0,-.9*v*v-.15*v)),(0,.6*sin(v*8),.55),v<1.1)
    rq(kopfp(S_),u+1.5); kam((x+mix(1.35,1.05,p),-2.75,1.72),(x-.05,-.1,1.64),40,wack=.2,t=t)
def sz_garten(u,p,d,t):
    T=wz(5,5)-.42; licht_(1.2 if t<T else .8); s=S(T-.75,T-.25,t); q=.0; w=.25*sin(u*2.2); R.pose(pos=(-.35,.35,0),rot=pi-1.05 if 0 else .75,lean=.12,mund=(.0+.04*huepf(u,1.5),.13,1),lid=.35,braue=(.5,0),kopf=(.1,.08*sin(u*4),0),blick=(.3,-.5),hr=(.18,-.56,1.12),hl=(-.38,-.1,.85)); n=schlag(t,T,(-.6,.25,1.45),'R',KR,(-1.6,1.,6))
    if n in(1,2): zitter(R,t,pos=(-.35,.35,0),rot=.3)
    h=R.handw(1); drauf(GK,h+V((.1,-.02,-.24)),(0,.5+.08*sin(u*5),.55),n<3); o=GK.matrix_world@V((.4,0,.36)) if n<3 else V((0,0,0)); WT.setz((lambda i,z:(h+V((.45,.22,.02))+V((.35*q_(z,u)+(z[1]-.5)*.12,.35*q_(z,u)+(z[2]-.5)*.12,-2.6*q_(z,u)**2)),.02)) if n==0 else None)
    if n==3: S_.pose(pos=(-.35,.35,0),rot=.4,**BAFF); hut_weg(t-T-.36,(-.35,.35,2)); rq((-.55,.3,1.35),1.5)
    WOL.setz((mix(-2.6,-.9,s),1.5,mix(4.9,3.65,s)),.15,.85,(.3,-.9),s,t=t); kam(mix((1.1,-5.4,1.7),(.6,-4.5,1.7),S(0,d,u)),(.05,.6,1.6),38,wack=2.4*exp(-(t-T)*6) if t>T else .05,t=t)
def q_(z,u): return ((z[0]+u*1.7)%1)*.62
def sz_schulter(u,p,d,t):
    licht_(.95); zeig(GK,False); S_.pose(pos=(-.1,.1,0),rot=-.15,roll=-.05,mund=(.03+.09*gluck(u*1.1),.12,-.7),lid=.05,braue=(1.2,-.8),kopf=(.12,-.1,-.55),blick=(-.7,-.7),hl=(-.42,-.1,.8),hr=mix((-.02,-.46,1.42),(-.12,-.42,1.33),huepf(u,4.5)),hrr=(-.5,0,.8)); bpy.context.view_layer.update(); f=S_.k.matrix_world@V((-.27,-.06,1.24)); FE.setz(f,t,.13,.5,.12,1-.55*p); rq(f+V((0,0,.2)),u+1.5,gr=.9); kam(mix((-.5,-3.3,1.7),(-.35,-2.6,1.6),S(0,d,u)),(-.1,.1,1.45),42,wack=.12,t=t)
def sz_haus(u,p,d,t):
    T=wz(6,6)-.42; HL1.data.energy=200;HL2.data.energy=70;HL3.data.energy=90; k=S(.2,.6,u)*(1-S(1.3,1.6,u)); an=S(T-.7,T-.3,t); REG.setz(lambda i,z:(V((-1.1+1.7*z[1],2.9,1+1.9*(1-(z[3]+t*2)%1))),(.006,.006,.1),(0,.12,0)))
    R.pose(pos=(0,.0,0),lean=.05,mund=(.02+.05*gluck(u*.5)*(1-k),.12,1),lid=.45*(1-an),braue=(.4+.8*an,.1),kopf=(-.12*k,0,.5*an),blick=(.6*an,0),hr=mix((.42,-.6,1.02),(.16,-.5,1.5),k),hl=(-.35,-.55,.98)); q=R.handw(1); drauf(TA,q+V((-.02,-.1,-.08)),(-.8*k,0,0)); WOL.setz((mix(-1.6,-.2,S(.1,.9,u)),3.05,1.95),0,.5,(.2,-.2),an,t=t)
    n=schlag(t,T,(0,-.05,2.05),'R',KR,(-.2,2.8,2.35),1.); 
    if n in(1,2): zitter(R,t)
    if n==3: S_.pose(**BAFF,braue=(1,0),hl=(-.5,-.2,1.1),hr=(.5,-.2,1.1)); FE.setz(kopfp(S_,.22),t,.24,.6,.14); hut_weg(t-T-.36,(0,0,2))
    kam(mix((.35,-5.0,1.85),(.1,-3.9,1.75),S(0,d,u)),(0,0,1.5),36,wack=2.2*exp(-(t-T)*6) if t>T else .04,t=t)
def sz_haare(u,p,d,t):
    HL1.data.energy=170;HL2.data.energy=60;HL3.data.energy=70; a=u*4.6; x,y=.75*sin(a),.65+.3*cos(a); S_.pose(pos=(x,y,0),rot=.9*cos(a),**ANGST,**{**LAUF(u,2.8,.25),'hl':(-.45,-.2,1.9+.1*sin(u*25)),'hr':(.45,-.2,1.9-.1*sin(u*25))}); zeig(TA,False); FE.setz(kopfp(S_,.2),t,.27,.85,.17); BZ.l.location=kopfp(S_,.6)+V((0,-.4,.2)); BZ.l.data.energy=60+20*sin(t*23); rq(kopfp(S_,1.),u+1.5); kam(mix((0,-4.6,1.9),(0,-3.9,1.85),S(0,d,u)),(.25*sin(a),.2,1.62),36,wack=.25,t=t)
def sz_kanister(u,p,d,t):
    licht_(1.2); k=S(.05,.4,u); b=huepf(u,2.); R.pose(rot=.05,bob=.02*b,mund=(.05+.08*gluck(u*.7),.16,1),lid=(.1,.1) if not 1.3<u<1.65 else (.1,1),braue=(.8,.1),kopf=(0,.08*sin(u*4),0),hl=mix((-.3,-.3,.8),(-.3,-.52,1.2),k),hr=(.05,-.6,1.32) if (u>.5 and huepf(u,3)>.6) else (.12,-.52,1.42)); q=R.handw(0); drauf(KAN,q+V((.22,-.12,-.34)),(0,.05*sin(u*8),.05)); zeig(STRL,False); WT.setz(spritz((u-.45)%.9,(.0,-.7,1.4),1.,5,.7,.016)); kam(mix((.4,-4.0,1.5),(.05,-2.9,1.5),S(0,d,u)),(0,-.1,1.45),42,t=t)
def sz_folgen1(u,p,d,t):
    licht_(mix(1.1,.65,p)); k=S(.05,.3,u); R.pose(pos=(0,-.3,0),lean=.12*k,mund=(.03+.11*gluck(u),.14,.9 if u<d*.6 else -.2),lid=(.1,.1) if not .8<u<1.05 else (.1,1),braue=(.9,.2),blick=(0,0) if u<d*.62 else (.9,.3),kopf=(0,.07*sin(u*5),0),hr=mix((.4,-.1,.8),(.16,-.66,1.3+.03*sin(u*16)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.4,-.15,.85)); q=S(.1,d,u); WOL.setz((mix(2.8,.55,q)+.2*sin(u*4),mix(7,.9,q),mix(4.4,2.95,q)),-.1,mix(1,.95,q),(-.3,-.8),q,t=t); kam((0,-4.1,1.6),(.08,0,1.85),40,wack=.3*p*p,t=t)
def sz_jagd(u,p,d,t):
    licht_(.75); x=-8+u*5.5; TR.setz(x,0,0,t,-.05); fahrer(x,R,t,**{**ANGST,'mund':(.07+.06*gluck(u),.12,-.5)},kopf=(0,.06*sin(t*20),-.2)); WOL.setz((x-1.9+.3*sin(u*4),.7,3.05+.15*sin(u*6)),.55,.9,(.7,-.5),.6+.4*sin(u*8),t=t); RAU.setz(lambda i,z:(V((x-1.9-z[0]*2.6,-.3+(z[1]-.5)*1.2,.2+z[2]*.6)),.1+.25*z[0])); REG.setz(regen(t,9,-3,4,6)); k=S(0,d,u); kam((x+mix(1.6,.4,k),-5.6,1.5),(x-.45,0,1.85),29,roll=.05,wack=.5,t=t)
def sz_jagd2(u,p,d,t):
    x=u*5.5; T=wz(9,10)-.45; licht_(.7); TR.setz(x,0,0,t); REG.setz(regen(t,30,-3,4,6)); WOL.setz((x-1.1,.0,mix(3.9,3.45,p)),pi/2,1.05,(0,-.8),.5+.5*S(T-.4,T,t),t=t); n=schlag(t,T,(x+.1,0,2.35),'R',KR,(x-.8,0,3.2),1.3); po=dict(pos=(x-.12,0,-.06),rot=pi/2-.12,squash=.93)
    if n in(1,2): zitter(R,t,beine=False,**po,hl=(-.4,-.3,1.5),hr=(.4,-.3,1.5))
    else: R.pose(**po,**ANGST,blick=(0,.8 if u%.7>.35 else 0),kopf=(-.1,0,.5*sin(u*6)),hl=(-.17,-.45,1.3),hr=(.17,-.45,1.3)); S_.pose(**po,**BAFF,hl=(-.17,-.45,1.3),hr=(.17,-.45,1.3))
    beinlos(R); beinlos(S_)
    if n==3: FE.setz((x,-.0,2.2),t,.3,.8,.2)
    kam((x+5.4,-.9-.5*p,1.55),(x,0,2.15),33,roll=.05*sin(u*3),wack=2.4*exp(-(t-T)*6) if t>T else .45,t=t)
def sz_loesch(u,p,d,t):
    licht_(.9); T=.55; k=S(T-.35,T,u); f=max(0,1-S(T+.1,T+.6,u)); TR.setz(1.3,1.6,.5); S_.pose(pos=(-.1,0,0),bob=-.04*k,mund=mix((.12,.12,-.6),(.03,.13,.5),S(T+.2,T+.8,u)),lid=1 if T<u<T+.7 else .1,braue=(.9,0),kopf=(.1*k,0,.02*sin(t*40)*(u>T)),hr=mix((.3,-.45,1.2),(.22,-.32,1.98),k),hl=mix((-.3,-.45,1.2),(-.14,-.3,1.98),k)); m=(S_.handw(0)+S_.handw(1))/2; drauf(KAN,m+V((-.02,-.08,mix(-.2,.12,k))),(0,mix(0,-2.1,k),0)); h=kopfp(S_,.3)
    zeig(STRL,T<u<T+.8); setz(STRL,[V((h.x-.05,h.y-.12,mix(m.z+.12,h.z-.05,i/7))) for i in range(8)]); FE.setz(h-V((0,0,.12)),t,.27,.8*f+.1,.16*f+.001) if f>.05 else FE.setz(None); WT.setz(spritz((u-T)%.35,h,1.7,6,.4,.03) if T<u<T+.95 else None); DAM.setz((lambda i,z:(h+V(((z[1]-.5)*.9,(z[2]-.5)*.5,((z[0]+u*.8)%1)*1.1)),.08+.22*((z[0]+u*.8)%1))) if u>T+.15 else None); kam(mix((.3,-4.4,1.7),(0,-3.5,1.75),S(0,d,u)),(0,0,1.62),40,t=t)
def sz_spazier(u,p,d,t):
    licht_(1.25); x=-1.2+u*.85; L=lauf(u,1.15,.24); R.pose(pos=(x,0,0),rot=.8,mund=(.03,.035,0),lid=.3,braue=(.8,0),kopf=(-.06,.08*sin(u*5),0),blick=(.2,.4),**L); s=S(d*.55,d,u); WOL.setz((mix(-3.6,x-.7,s),1.6,3.4),.3,.85,(.7,-.7),s,t=t); STE.setz(None); kam((x+mix(1.4,.9,p),-4.9,1.45),(x,0,1.6),35,t=t)
def sz_renn(u,p,d,t):
    T=wz(10,7)+.12; v=max(0,t-T); y=1.6-min(u,T-(t-u))*2.6; licht_(.75); REG.setz(regen(t,3,y-3,y+4)); R.pose(pos=(.15*sin(u*4),y,0),lean=.22,**ANGST,kopf=(-.1,0,.6*sin(u*7)),**LAUF(u,2.7)); n=schlag(t,T,(0,y,2.0),'R',KR,(.1,y+.9,3.1),1.2); WOL.setz((.12*sin(u*6),y+1.3,3.15),0,1.,(0,-1),.6+.4*sin(u*9),t=t)
    if n in(1,2): zitter(R,t,pos=(0,y,.25))
    if n==3: q=S(.36,.8,v); S_.pose(pos=(0,y,-.72*q),rx=-1.5*q,mund=(.03,.08,-.3),lid=0 if v<.7 else 1,braue=(1,0),hl=(-.6,0,1.3),hr=(.6,0,1.3)); rq((0,y,.5),1.5); hut_weg(v-.36,(0,y,2))
    kam((.35,y-4.3,1.05+.5*S(.3,.8,v)),(0,y,1.75-.7*S(.36,.8,v)),33,wack=2.4*exp(-v*6) if t>T else .35,t=t)
def angel(f,t,fisch=None,sp=None,bieg=0):
    a=f.handw(1); e=sp or a+V((-1.15,-.55,1.25)); m=(a+e)/2+V((0,0,.18+bieg)); P=bogen(a+(a-e).normalized()*.25,m,e,8); setz(RUT,P); g=fisch or V((e.x-.25,e.y-.3,.1+.03*sin(t*4))); setz(SNR,bogen(e,(e+g)/2+V((0,0,-.12 if not fisch else 0)),g,8)); drauf(SWI,g,(0,0,0),fisch is None); return e,g
def sz_angeln(u,p,d,t):
    T=wz(11,4)+.05; v=t-T; licht_(1.15 if t<T else .8); s=S(T-.8,T-.2,t); P0=dict(pos=(.55,-.1,0),rot=-.55); R.pose(**P0,mund=(.0+.03*huepf(u,1.4),.13,1),lid=.35,braue=(.6,0),kopf=(0,.06*sin(u*3),0),blick=(-.4,-.3),hr=(.1,-.55,1.1),hl=(-.1,-.55,1.02)); n=schlag(t,T,(.55,-.1,2.05),'R',KR,(.3,.9,3.1),1.2); f=R
    if n in(1,2): zitter(R,t,**P0,hr=(.35,-.5,1.3),hl=(-.6,-.1,1.4))
    if n==3: f=S_; w=v-.36; S_.pose(**P0,roll=.1*sin(w*6),mund=(.03+.03*huepf(w,2),.1,.2),lid=(.1,.45),braue=(1,.2),blick=(.6*sin(w*9),.5*cos(w*9)),kopf=(0,.15*sin(w*6),0),hr=(.1,-.55,1.1),hl=(-.4,-.2,.85)); h=kopfp(S_,.45); FE.setz(h-V((0,0,.22)),t,.25,.55,.13); STE.setz(lambda i,z:(h+V((.5*cos(t*5+i*1.26),.5*sin(t*5+i*1.26),.12)),.05) if i<5 else None); hut_weg(w,(.55,-.1,2))
    angel(f,t); zeig(FI,False); WOL.setz((mix(2.6,.35,s),1.3,mix(4.8,3.2,s)),-.1,.9,(-.1,-.9),s,t=t); kam(mix((-.6,-6.0,1.9),(-.1,-4.9,1.75),S(0,d,u)),(.05,0,1.55),36,wack=2.6*exp(-v*6) if v>0 else .05,t=t)
def sz_baer(u,p,d,t):
    licht_(1.1); k=S(.15,.6,u); g=S(.75,1.0,u); z=.06*sin(u*20)*g; S_.pose(pos=(.85,-.1,0),rot=-.75,lean=-.12*g+z,mund=mix((.03,.1,.5),(.13,.12,-.6),g),lid=.02,braue=mix((.8,0),(-.4,1.1),g),blick=(-.5,0),hr=(.1,-.55,1.15),hl=(-.08,-.55,1.05)); fi=V((-.12+.12*z*5,-.75,1.45+.05*sin(u*16))); BG.location=(0,0,0); BA.pose(pos=(mix(-2.1,-.78,k),.25,0),rot=mix(.9,.55,k),lean=.08-z,bob=.03*huepf(u,3),mund=(.05+.09*gluck(u*.8),.15,.9),lid=.2,braue=(-.4,1.),blick=(.5,-.1),hr=mix((.45,-.2,.9),(.2,-.62,1.12),g),hl=mix((-.45,-.2,.9),(-.1,-.55,1.2),g)); angel(S_,t,fi+V((0,0,.4)),V((.1,-.8,2.3-.12*g)),.1*g); drauf(FI,fi,(.0,.25*sin(u*22)*(1-.5*g),.2)); rq(kopfp(S_),u+1.5,gr=.8); GRA.setz(None); kam(mix((.1,-6.2,1.7),(0,-5.0,1.7),S(0,d,u)),(-.02,0,1.42),34,wack=.2*g,t=t)
def sz_ast(u,p,d,t):
    licht_(1.1); T=max(.45,wz(13,5)-(t-u)); T=min(T,d-.5); a=S(T-.5,T-.18,u)*(1-S(T-.1,T,u)); s=S(T-.1,T,u); v=u-T; w=S(.15,.75,v) if v>0 else 0
    S_.pose(pos=(.75,-.15,0),rot=-.95,lean=mix(-.12*a,.28,s),mund=(.1,.14,-.3+1.2*(v>.2)),lid=.05,braue=(-.5,1.2) if v<.3 else (.8,.1),hr=mix(mix((.2,-.45,1.2),(.25,.05,1.75),a),(.02,-.6,1.42),s),hl=mix(mix((-.05,-.45,1.1),(-.05,-.1,1.72),a),(-.1,-.55,1.32),s)); h1=S_.handw(1); q=mix(-.2,.9,a) if s==0 else mix(.9,-1.25,s); drauf(AST,h1,(0,q,0)); q0=V((0,0,0)); BA.pose(pos=(-.62,.05,-.0-.75*w),rot=.75,roll=-.05,rx=-1.45*w,lean=.1*exp(-v*5)*(v>0),bob=-.16*exp(-max(0,v)*7)*(v>0),mund=(.06,.13,.8) if v<0 else (.12,.09,-.5),lid=.15 if v<0 else (0 if v<.35 else 1),braue=(-.4,1) if v<0 else (1.4,-.4),hl=(-.35,-.4,1.1),hr=(.35,-.4,1.1)); BG.location=(0,0,0); h=kopfp(BA,.42); drauf(BEU,h-V((0,0,.08)),(0,0,0),v>.03); BEU.scale=(.12*min(1,max(.01,v*4)),.11*min(1,max(.01,v*4)),.17*min(1,max(.01,v*4)))
    STE.setz(((lambda i,z:(h+V((cos(i*.7),-.4,sin(i*.7)))*v*3.2,.09*(1-v/.4),(0,0,u*9))) if v<.4 else (lambda i,z:(h+V((.5*cos(t*5+i*1.26),.35*sin(t*5+i*1.26),.25)),.06) if i<5 else None)) if v>0 else None); kam(mix((.1,-5.6,1.7),(-.1,-4.8,1.6),S(0,d,u)),(0,0,1.45),36,wack=2.*exp(-v*7) if v>0 else .05,t=t)
def sz_tafel(u,p,d,t):
    licht_(1.2); T=max(.4,wz(13,10)-(t-u)+.15); n=0 if u<.05 else 21 if u>T-.25 else int(21*S(.0,T-.3,u)); n+=u>T; [zeig(o,i<n) for i,o in enumerate(STRI)]; k=S(T-.25,T,u); tip=V((-1.2+.52*4%1.5+.2,.55,1.1)); R.pose(pos=(.72,.05,0),rot=-.1+.5*(u<T),mund=(.05+.08*gluck(u*.7),.16,1),lid=.15,braue=(.8,.1),blick=(-.5,0) if u<T else (0,0),hl=mix((-.45,-.2,1.2),(-.6,.1,1.4+.03*sin(u*30)),1-S(T+.1,T+.4,u)),hr=mix((.4,-.1,.8),(.4,-.45,1.4),S(T+.1,T+.4,u)),hrr=(-pi/2,0,0) if u>T+.3 else None); q=R.handw(0); setz(KRD,[q+V((-.03,.03,.0)),q+V((-.08,.12,.06))]); kam(mix((0,-5.2,1.7),(-.05,-4.6,1.7),S(0,d,u)),(-.15,.3,1.55),35,wack=.6*exp(-(u-T)*8) if u>T else 0,t=t)
def sz_rekord(u,p,d,t):
    licht_(1.3); k=S(.0,.3,u); R.pose(pos=(0,-.05,.45),bob=.04*huepf(u,2.6),mund=(.13,.16,1),lid=.3,braue=(1,.1),hr=mix((.3,-.4,1.),(.2,-.52,.93),k),hl=mix((-.3,-.4,1.),(-.2,-.52,.93),k)); m=(R.handw(0)+R.handw(1))/2; POK.scale=(1.1,)*3; drauf(POK,m+V((0,-.03,-.12)),(0,.08*sin(u*7),0)); KON.setz(lambda i,z:(V(((z[0]-.5)*3.4+.1*sin(t*3+i),-1.2+z[1]*2,4-((z[2]+u*.5)%1)*4)),.03,(t*4+i,t*3+i,i))); kam(mix((0,-5.4,1.4),(0,-4.6,1.7),p),(0,0,1.85),37,t=t)
def sz_chef(u,p,d,t):
    T=max(.3,wz(14,3)-.1-(t-u)); G=wz(14,4)-(t-u); v=u-T; x=-.55+min(u,T)*.25; licht_(1.2 if v<0 else .95); welt('6fa8e0' if v<0 else '5f7ba6',1.)
    if 0<v<.3: BZ.setz((2.4,9,9),(1.6,10,2.),int(v*14),2.2,3000); welt('dcecff',1.4)
    L=lauf(u,1.2,.2) if u<T else {}; R.pose(pos=(x-.05,0,0),rot=.35 if u<G else mix(.35,.9,S(G,G+.3,u)),mund=(.04+.06*gluck(u)*(v<0),.13,.9 if u<G+.4 else -.8),lid=.15,braue=(.6,.1) if u<G+.2 else (1.2,-.7),blick=(.6,0),**(L or dict(hl=(-.38,-.1,.8),hr=mix((.38,-.1,.8),(.5,-.42,1.45),S(G+.3,G+.6,u)))))
    g=max(0,u-G); C.pose(pos=(x+.95+g*1.9*min(1,g*2.5),-.1+.0,0),rot=-.35 if g==0 else mix(-.35,1.35,S(0,.2,g)),**({**(L or dict(hl=(-.45,-.3,1.3),hr=(.45,-.3,1.3))),**dict(mund=(.05,.12,.8) if v<0 else (.13,.12,-.7),lid=.1,braue=(.5,.1) if v<0 else (1.6,-.5),blick=(-.4,0) if v<0 else (.7,.5))} if g==0 else {**ANGST,**LAUF(u,3.,.42),'lean':.2})); GRA.setz(lambda i,z:(V((x+1+g*1.9*z[0],-.2+(z[1]-.5)*.5,.1+.5*z[2]*abs(sin(g*9+i)))),.03) if .1<g<1. else None); RAU.setz((lambda i,z:(V((x+.9+g*1.5*z[0],-.1+(z[1]-.5)*.5,.12+.3*z[2])),.1+.15*z[3])) if .15<g<1.3 else None); kam(mix((.25,-5.4,1.5),(.35,-4.9,1.6),p),(.0+.25*S(0,.8,u-G),0,1.45),35,wack=.8*exp(-v*5) if v>0 else .05,t=t)
def sz_folgen2(u,p,d,t):
    T=wz(15,6)+.25; v=t-T; licht_(mix(1.1,.75,p)); q=S(.2,.9,p); WOL.setz((.25*sin(u*2),1.0,mix(4.6,3.72,q)),0,.95,(0,-.9),q,t=t); k=S(.05,.35,u); R.pose(lean=.06,mund=(.03+.1*gluck(u*.8),.15,1),lid=(.12,.12) if not 1.1<u<1.45 else (.12,1),braue=(.9,.2),kopf=(0,.08*sin(u*3.5),0),hr=mix((.35,-.4,.9),(.17,-.66,1.3+.03*sin(u*14)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.36,-.42,1.25)); n=schlag(t,T,(-.42,-.3,2.72),'R',KR,(-.1,.8,3.6),1.3)
    f=R
    if n in(1,2): zitter(R,t,hl=(-.36,-.42,1.25))
    if n==3: f=S_; S_.pose(mund=(.06,.14,.9),lid=(.1,.1),braue=(1,.1),hl=(-.36,-.42,1.25),hr=(.42,-.5,1.38),hrr=(-pi/2,0,0)); rq(kopfp(S_),1.6); hut_weg(v-.36,(0,0,2))
    h=f.handw(0); drauf(SCM,h+V((0,-.02,-.05)),(0,-.1+.04*sin(u*4),u*1.2)); kam(mix((0,-4.6,1.65),(0,-3.9,1.7),S(0,d,u)),(0,0,1.95),35,wack=2.2*exp(-v*6) if v>0 else 0,t=t)
AKT[0]=KUL['S']; BRA=[(lambda g:(rohr([(-.07,0,-.01),(0,0,.01),(.07,0,-.01)],[.014,.022,.01],mat('1c1512',.9),g),g)[1])(leer()) for _ in(0,1)]
BES=dict(treffer='wald R S WO',russ='wald S WO',vorstell='wald strasse TR R',schild='wald schild R WO',turm='wald turm R WO',flucht='wald turm R WO',bein='wald turm R S WO',truck='wald strasse TR R S WO',brauen='wald strasse TR S',garten='wald garten R S WO',schulter='wald garten S',haus='haus R S WO',haare='haus S',kanister='wald KA R',folgen1='wald R WO',jagd='wald strasse TR R WO',jagd2='wald strasse TR R S WO',loesch='wald strasse TR KA S',spazier='wald R WO',renn='wald R S WO',angeln='wald teich AN R S WO',baer='wald teich AN S BA',ast='wald teich AS S BA',tafel='wald TA R',rekord='wald PO R',chef='wald strasse R C',folgen2='wald SI R S WO')
HELL=set('vorstell schild garten schulter kanister spazier angeln baer ast tafel rekord'.split())
for f in(R,S_): f.braue_=f.braue
def bild(t):
    s=[x for x in SCH if x['t']<=t+1e-6][-1]; an=set(BES[s['n']].split())|{'immer'}
    for n,c in KUL.items(): c.hide_render=c.hide_viewport=n not in an
    KR.an(False); KS.an(False); [setattr(o,'hide_render',False) for o in S_.braue]; [zeig(o,False) for o in BRA+[HF]]; BZ.aus(); FE.setz(None); [q.setz(None) for q in(RAU,DAM,STE,KON,GRA,WT,REG)]
    welt(*(('7a96b8',.35) if s['n'] in('haus','haare') else ('6fa8e0',.95) if s['n'] in HELL else ('5f7ba6',1.0))); u=t-s['t']; d=s['e']-s['t']; globals()['sz_'+s['n']](u,u/d,d,t)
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
