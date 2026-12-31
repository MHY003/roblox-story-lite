import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from requisiten import *; import szene3d as Z
EIN=[((1,0),'hook'),((2,0),'flug'),((2,5),'ruhm'),((3,0),'london'),((3,5),'heim'),((4,0),'dieb'),((4,6),'tochter'),((5,0),'gruebel'),((6,0),'band'),((7,0),'bauen'),((7,6),'farbe'),((8,0),'deckel'),((8,2),'nebel'),((8,6),'fest'),((9,0),'abflug'),((9,4),'raus'),((9,7),'muss'),((10,0),'dose_'),((10,4),'stehen'),((11,0),'paris'),((11,6),'angst'),((12,0),'streich'),((13,0),'folgen1'),((14,0),'bombay'),((14,10),'kopf'),((15,0),'heiss'),((15,5),'auszieh'),((16,0),'landung'),((16,6),'lauscht'),((17,0),'werkzeug'),((17,3),'saege'),((17,9),'anzug'),((18,0),'tramp'),((18,6),'feier'),((19,0),'frau'),((20,0),'oops'),((20,5),'kumpel'),((21,0),'anruf'),((21,8),'zeitung'),((22,0),'rechnung'),((23,0),'frage'),((23,6),'folgen2')]
start(); sc=Z.sc
def dielen(x0,x1,y0,y1,b,c):
    q=random.Random(1); C=[mat('%02x%02x%02x'%tuple(min(255,int(int(c[i:i+2],16)*f)) for i in(0,2,4)),.55,noise=.2,skal=12) for f in(.86,.95,1.04,1.12)]
    for i in range(int((x1-x0)/b)): kasten((b-.012,y1-y0,.05),q.choice(C),None,(x0+b*(i+.5),(y0+y1)/2,-.025),.006)
D,SCH,W=schnitt(EIN); F=24; wz=lambda s,w:W[s-1][w][1]
# ---------- Figuren
def fig(n,**k): kulisse(n); return Figur(**k)
RK=dict(haut='f0b48e',haar='7a4a22',hut='haar',nase=1.05)
RE=fig('RE',mantel='c8392f',hose='3b4a6b',schuh='3a2416',weste='f4efe2',**RK)                                  # Reg
RO=fig('RO',mantel='f0b48e',hose='3c78d8',schuh='f0b48e',sport='ohne',**RK)                                     # Reg ohne Hemd
RS=fig('RS',mantel='2f3d5c',hose='2f3d5c',schuh='1c1512',krawatte='d8a02c',**RK)                                # Reg im Anzug
KU=fig('KU',haut='efb896',mantel='e0a52c',hose='4a4036',haar='c9702e',hut='kappe',hutf='4f7a52',nase=1.2,bauch=1.1)   # Kumpel
P1=fig('P1',haut='eab08c',mantel='3c6fc0',hose='2b3e6b',hut='kappe',hutf='2b3e6b',bart='schwarz',haar='20160f',schal='d63a2a',bauch=1.2,nase=1.3)
P2=fig('P2',haut='f0bf9c',mantel='3c6fc0',hose='2b3e6b',hut='kappe',hutf='2b3e6b',haar='8a5a2c',schal='f4efe2',bauch=.9,nase=1.5)
DI=fig('DI',haut='d99c72',mantel='2a2a30',hose='2a2a30',hut='kappe',hutf='1a1a1f',bart='schwarz',haar='20160f',nase=1.2); BR=mat('121216',.7); [kugel((.125,.05,.085),BR,DI.kopf,(x,-.235,.075)) for x in(-.115,.115)]; [setattr(o,'location',o.location+V((0,-.055,0))) for o in(DI.auge[0][0],DI.auge[1][0])]
AM=fig('AM',haut='f0bf9c',mantel='3a3f4c',hose='2b2e38',hut='polizei',hutf='2b3e6b',haar='b9b4ab',bart='b9b4ab',krawatte='a8352c',bauch=1.25,nase=1.3)
def frisur(f,c,zopf=False):
    A=mat(c,.9,noise=.3,skal=80); k=f.kopf; [kugel((.12,.13,.2),A,k,(sg*.29,.06,-.08)) for sg in(-1,1)]; o=kugel((.34,.32,.3),A,k,(0,.05,.12),halb=True); o.rotation_euler=(-.35,0,0)
    if zopf: [(kugel((.13,.11,.17),A,k,(sg*.4,.05,.1)),kugel(.055,mat('ff5a8a',.4),k,(sg*.32,.03,.16))) for sg in(-1,1)]
    else: kugel(.17,A,k,(0,.1,.42))
    [rohr([V(gesicht(sg*x,.13+y,.01)) for x,y in((.17,.0),(.2,.03),(.225,.07))],[.012,.01,.003],mat('20160f',.5),k) for sg in(-1,1)]
FA=fig('FA',haut='f3c0a0',mantel='d9668a',hose='d9668a',haar='4a2a18',hut='',nase=.75,schuh='a8352c',bauch=1.1); frisur(FA,'4a2a18')
TO=fig('TO',haut='f3c0a0',mantel='f4c13a',hose='f4c13a',haar='7a4a22',hut='',nase=.6,schuh='e8485a',bauch=1.15); frisur(TO,'7a4a22',True); TOW=leer(); TOW.scale=(.62,)*3; TO.w.parent=TOW
ALLE=[RE,RO,RS,KU,P1,P2,DI,AM,FA]
kulisse('immer'); RAU=Teile(30,rauch('4a4644',.6)); STA=Teile(64,rauch('d0a566',.75)); NEB=Teile(44,rauch('dfe5ea',.42)); KON=Teile(70,mat('ffd24a',.3,metall=.3,licht=.4),kasten((1,.2,1.5),mat('ffd24a',.3,metall=.3,licht=.4),rund=0)); KO2=Teile(50,mat('e8433a',.4,licht=.3),kasten((1,.2,1.5),mat('e8433a',.4,licht=.3),rund=0)); SW=Teile(40,mat('9fdcff',.05,alpha=.85,licht=.3)); STE=Teile(12,mat('ffe14a',licht=4)); SPA=Teile(40,mat('e8c98e',.8),kasten((1,.5,.3),mat('e8c98e',.8),rund=0)); WHI=Teile(16,mat('ffffff',licht=5))
kulisse('SO'); SON=Sonne()
# ---------- LAND
kulisse('sonne_'); sd=bpy.data.lights.new('sonne','SUN'); sd.angle=.1; sd.color=lin('ffe2b0')[:3]; SOL=neu('sonne',sd); SOL.rotation_euler=V((.45,.75,-.8)).to_track_quat('-Z','Y').to_euler(); FU=licht('AREA',(3.5,-6,4),(0,0,1),300,'dfe6ff',3)
r=random.Random(3); nx,ny=60,40; hue=lambda m,f=1.: mesh([(-40+80*i/nx,-9+42*j/ny,max(0,(-9+42*j/ny)-5)*.05*f+.12*sin(i*.9+j*.5)*cl((-9+42*j/ny-4)/4)) for j in range(ny+1) for i in range(nx+1)],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m)
ST_=mat('6b4a2c',.9,noise=.3)
def laubbaum(c,hoch=1.4):
    m=mat(c,.9,noise=.35,skal=6); g=leer(); g.location=(0,0,-60); rohr([(0,0,0),(.05,0,.7),(0,0,hoch)],[.16,.12,.1],ST_,g); [kugel(q,m,g,(p[0],p[1],p[2]+hoch-1.4),n=14) for q,p in((.75,(0,0,2.0)),(.55,(.55,.1,1.7)),(.55,(-.55,0,1.75)),(.5,(.2,-.2,2.5)))]; return g
kulisse('oz'); hue(mat('c2622f',.95,noise=.22,skal=4),.35); UZ=[laubbaum(c,1.9) for c in('7d9150','8f9c58')]   # Australien: rote Erde, großer Fels, Eukalyptus
o=kugel((9,3.5,3.4),mat('b1502a',.95,noise=.2,skal=.8),None,(7,30,.6)); [kugel((a,3,b),mat('c98a5a',1),None,(x,36,0)) for x,a,b in((-16,12,2.4),(20,14,2.))]
for i in range(15): x=r.choice((-1,1))*r.uniform(3,18); klonp(r.choice(UZ),(x,r.uniform(8,18),.1),r.uniform(0,6),r.uniform(.8,1.3))
bu=kugel((.22,.2,.16),mat('a8a060',.95,noise=.4,skal=30),None,(0,0,-9),n=10); [klon(bu,(r.uniform(-9,9),r.uniform(2.6,8),.08),None,(r.uniform(.12,.4),.2,r.uniform(.1,.24))) for _ in range(46)]
kulisse('strasse'); flaeche((-40,-2.4,.03),(40,-2.4,.03),(40,1.6,.03),(-40,1.6,.03),mat('6a5f58',.9,noise=.15,skal=5)); [kasten((1.1,.12,.01),mat('f4efe2',.8),None,(x,-.4,.036),0) for x in range(-20,21,2)]
kulisse('KG'); g=leer(); g.location=(-1.75,1.9,0); rohr([(0,.05,0),(0,.05,2.2)],.04,mat('8d9298',.4,metall=.6),g); kasten((1.25,.05,1.25),mat('f7c21e',.5,licht=.15),g,(0,0,2.55),.06,(0,pi/4,0)); B_=mat('15151a',.7)
[kugel(q,B_,g,(p[0],-.035,2.52+p[1])).__setattr__('rotation_euler',(0,a,0)) for q,p,a in(((.2,.015,.13),(.03,.03),.5),((.07,.015,.12),(-.17,.2),-.3),((.09,.015,.055),(-.24,.35),0),((.02,.012,.07),(-.2,.44),.2),((.11,.015,.1),(.14,-.07),0),((.13,.012,.03),(.04,-.2),.5),((.12,.012,.025),(-.03,-.29),0))]; rohr([(.18,-.035,2.47),(.33,-.035,2.35),(.45,-.035,2.36)],[.05,.03,.012],B_,g)
# ---------- FLUGHAFEN
def rollfeld(c): flaeche((-60,-12,.0),(60,-12,.0),(60,70,.0),(-60,70,.0),mat(c,.9,noise=.08,skal=2)); [kasten((2.2,.16,.01),mat('f4efe2',.8),None,(x,1.9,.01),0) for x in range(-20,21,4)]; rohr([(-40,-1.7,.01),(40,-1.7,.01)],.04,mat('f2c230',.7))
def halle_(c,x=0,y=16): kasten((13,3,2.6),mat(c,.8),None,(x,y,1.3),.05); [kasten((.8,.1,.8),mat('7fb0d8',.15,licht=.25),None,(x-5.4+1.2*i,y-1.52,1.5),0) for i in range(10)]; kasten((13.6,3.4,.25),mat('f4efe2',.7),None,(x,y,2.7),.03)
kulisse('fLON'); rollfeld('70767c'); halle_('9c5f4a',-3); glockenturm((4.6,19,0),.95); [kasten((2.2,2,q),mat(c,.85,noise=.1),None,(x,24,q/2),.02) for x,q,c in((-9,5,'8a5a48'),(-6.5,6.2,'9a6a54'),(-2,4.6,'7a5548'),(1,5.6,'94644e'),(8,5,'8a5a48'),(11,6,'7a5548'))]
kulisse('fPAR'); rollfeld('83868c'); halle_('d8ccb0',3.5); eiffelturm((-3.6,22,0),1.35); [kasten((3,2,q),mat('d9cdb4',.85),None,(x,27,q/2),.02) for x,q in((-11,3.2),(-7,3.8),(3,3.4),(7,4),(11,3.2))]
kulisse('fBOM'); rollfeld('b59a78'); GOL=mat('f0d9a8',.6); kasten((7,3,3),mat('f4e6c8',.7),None,(3.5,22,1.5),.05); o=dreh(weich([(0,3.4),(.12,3.),(.9,2.2),(1.6,1.2),(1.35,.2),(1.3,0)],4),GOL,None,32); o.location=(3.5,22,3.); [(dreh([(.3,0),(.26,5),(.42,5.05),(.3,5.4),(0,6.3)],mat('f4e6c8',.7),None,18).__setattr__('location',(x,21,0)),) for x in(-.6,7.6)]; [kasten((.9,.1,1.7),mat('8a5a3a',.7),None,(x,20.45,.85),.1) for x in(1.4,3.5,5.6)]; [palme((x,y,0),s) for x,y,s in((-3.4,9,1.25),(-5.6,12,1.4),(-1.6,14,1.2),(9.5,12,1.4),(5.6,10,.95))]
kulisse('fOZ'); flaeche((-60,-12,.02),(60,-12,.02),(60,6.5,.02),(-60,6.5,.02),mat('8f7a6c',.9,noise=.1,skal=2)); [kasten((2.2,.16,.01),mat('f4efe2',.8),None,(x,2.2,.03),0) for x in range(-20,21,4)]
kulisse('FL'); FL=Flieger(); kulisse('F2'); F2=Flieger('2f7d8a','AIR'); 
kulisse('WK'); WM=mat('ffffff',1,licht=.25); WKS=[]
for i in range(11): g=leer(); [kugel((q,q*.8,q*.7),WM,g,p,n=14) for q,p in((.8,(0,0,0)),(.55,(.75,0,-.1)),(.6,(-.75,.1,-.08)),(.5,(.3,.1,.38)))]; WKS.append(g)
# ---------- INNENRÄUME
kulisse('halle'); dielen(-6,6,-4,2.4,.5,'a5764a'); PW=[mat(c,.8,noise=.2,skal=5) for c in('8d6a48','7f5f40','97744f')]; [kasten((.49,.1,4.4),PW[i%3],None,(-6+.5*i,2.4,2.2),.01) for i in range(25)]; HO=mat('8a5a34',.7,noise=.25,skal=8); HD=mat('5a3a22',.7,noise=.25,skal=8); [kasten((12,.4,.07),HO,None,(0,2.1,z),.01) for z in(1.35,2.35,3.3)]; [kasten((.08,.4,3.4),HO,None,(x,2.1,1.7),.01) for x in(-4.4,-1.9,1.9,4.4)]
for z in(0,1.39,2.39):
    x=-4.1
    while x<4.2: b=r.uniform(.4,.75); h=r.uniform(.35,.72); kasten((b,.36,h),mat(r.choice(('b98a52','c9a06a','a5673a','4f7a8a','a8483a','d8c49a')),.8,noise=.15),None,(x+b/2,2.05,z+h/2),.02); x+=b+r.uniform(.04,.25)
rohr([(0,.3,5),(0,.3,4.1)],.015,mat('1b1b1f')); dreh([(.05,.22),(.42,0),(.4,0)],mat('2f6b5a',.4),None,28).location=(0,.3,3.95); kugel(.11,mat('fff0c0',licht=14),None,(0,.3,3.93))
kulisse('rumpf'); FEN=laderaum(); [kasten((a,b,c),mat(f,.8,noise=.2,skal=7),None,(x,y,z),.02,(0,0,q)) for a,b,c,f,x,y,z,q in((1.1,1.,.9,'a5673a',-2.7,1.2,.45,.1),(.8,.8,.7,'c9a06a',-2.75,1.2,1.25,-.2),(1.2,1.,1.1,'c9a06a',2.6,1.3,.55,-.1),(.7,.7,.6,'4f7a8a',2.5,1.2,1.4,.3),(1.,.9,.7,'8d6a48',4.3,1.2,.35,0),(1.,.9,1.,'b98a52',-4.5,1.2,.5,0))]
kulisse('stube'); dielen(-6,6,-4,2.4,.4,'9a6a40'); flaeche((-7,2.4,0),(7,2.4,0),(7,2.4,5),(-7,2.4,5),mat('5f8a86',.9,noise=.03)); [kasten((.03,.02,5),mat('6f9a94',.9),None,(-6+.5*i,2.39,2.5),0) for i in range(25)]; kasten((12,.06,.25),mat('f4efe2',.7),None,(0,2.36,.12),.01); kasten((1.5,.08,1.6),mat('f4efe2',.6),None,(1.35,2.36,2.4),.03); kasten((1.3,.09,1.4),mat('26364f',.3,licht=.25),None,(1.35,2.34,2.4),0); [kasten(g,mat('f4efe2',.6),None,(1.35,2.28,2.4),0) for g in((.05,.03,1.4),(1.3,.03,.05))]
kulisse('garten'); hue(mat('8c9a3f',.95,noise=.28,skal=5)); GA_=[laubbaum(c) for c in('5d8a38','6f9a3c')]; [klonp(r.choice(GA_),(-13+i*2.+r.uniform(-.4,.4),r.uniform(9,13),.2),r.uniform(0,6),r.uniform(1.,1.4)) for i in range(14)]; WX=mat('f2e2c0',.8); kasten((6,3,2.8),WX,None,(1.2,6.5,1.4),.03); o=mesh([(-2.2,4.7,2.7),(4.6,4.7,2.7),(4.6,8.3,2.7),(-2.2,8.3,2.7),(-1.4,6.5,4.1),(3.8,6.5,4.1)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('b5482f',.8,noise=.15,skal=8),None,False); kasten((.95,.1,1.9),mat('3f7a8a',.5),None,(.4,4.97,.95),.02); [(kasten((1.,.1,.9),mat('f4efe2'),None,(x,4.97,1.6),.02),kasten((.85,.12,.75),mat('8fc4e8',.1,licht=.2),None,(x,4.96,1.6),0)) for x in(-.9,2.4)]
WI=[mat(c,.7) for c in('d63a2a','f4efe2','3c6fc0','ffd24a')]
def wimpel(a,b,n=14):
    P=[V(a).lerp(V(b),i/n)+V((0,0,-1.4*(i/n)*(1-i/n))) for i in range(n+1)]; rohr(P,.012,WI[1]); [mesh([P[i]+V((-.12,0,0)),P[i]+V((.12,0,0)),P[i]+V((0,0,-.3))],[(0,1,2)],WI[i%4],None,False) for i in range(1,n)]
kulisse('party'); wimpel((-4,1.6,3.7),(4,1.6,3.7)); BAL=[]; [(lambda g:(kugel((.24,.24,.3),mat(c,.2,.1,licht=.15),g,(0,0,0)),rohr([(0,0,-.3),(.05,0,-.7),(0,0,-1.1)],.008,WI[1],g),BAL.append((g,x,z))))(leer()) for c,x,z in(('e8433a',-1.75,2.7),('ffd24a',-1.4,3.05),('3c6fc0',1.75,2.75),('4fae5a',1.4,3.1))]
kulisse('KC'); KCH=leer(); kasten((1.5,.8,.07),HO,KCH,(0,0,.72),.02); [kasten((.08,.08,.7),HD,KCH,(x,y,.35),.01) for x in(-.65,.65) for y in(-.3,.3)]; [dreh([(0,b),(q,b),(q,a),(0,a)],mat(c,.6),KCH,30) for q,a,b,c in((.36,.76,1.0,'f7e2ec'),(.25,1.0,1.2,'f49ab8'))]; [(rohr([(.17*cos(a),.17*sin(a),1.2),(.17*cos(a),.17*sin(a),1.38)],.018,mat('ffffff',.5),KCH),kugel((.022,.022,.04),mat('ffb52a',licht=9),KCH,(.17*cos(a),.17*sin(a),1.43))) for a in [2*pi*i/5 for i in range(5)]]
kulisse('GE'); GES=leer(); kasten((.5,.4,.36),mat('6a4fc0',.4),GES,(0,0,.18),.02); [kasten(g,mat('ffd24a',.3),GES,(0,0,.18),.005) for g in((.08,.41,.37),(.51,.08,.37))]; [kugel((.11,.03,.07),mat('ffd24a',.3),GES,(x,0,.42)).__setattr__('rotation_euler',(0,x*4,0)) for x in(-.1,.1)]
# ---------- STADT London, 1964
kulisse('stadt'); flaeche((-40,-9,0),(40,-9,0),(40,40,0),(-40,40,0),mat('7a7d80',.8,noise=.15,skal=6)); zi=ziegel(); glockenturm((-2.2,17,0),1.1)
for i in range(9):
    x=-14+3.4*i+(2.2 if i>=4 else 0); h=[5,5.6,5.2,5.8][i%4]
    if i==3 or i==4: x+=-1.6 if i==3 else .8
    kasten((3.2,3,h),zi if i%2 else mat('c9b48e',.85,noise=.1),None,(x,11,h/2),.02); [(kasten((.6,.08,.9),mat('f4efe2'),None,(x+a,9.47,z),.01),kasten((.48,.1,.78),mat('f8dc8a',.3,licht=.5) if (i+int(z))%3==0 else mat('3a4a5c',.15),None,(x+a,9.46,z),0)) for a in(-.95,0,.95) for z in(1.9,3.7)]
kulisse('BOX'); g=leer(); g.location=(1.75,1.7,0); RT=mat('c8241c',.35); [kasten(q,RT,g,p,.02) for q,p in(((1.05,1.05,.25),(0,0,2.35)),((1.,1.,.14),(0,0,.07)),((.95,.95,.12),(0,0,2.52)))]; [kasten((.1,.1,2.2),RT,g,(x,y,1.2),.01) for x in(-.45,.45) for y in(-.45,.45)]; [kasten((.86,.03,.05),RT,g,(0,-.45,.5+.45*i),0) for i in range(4)]; kasten((.84,.02,2.1),mat('a8c8d8',.05,alpha=.35),g,(0,-.44,1.2),0); text('TELEPHONE',.13,mat('fbf8f2',licht=.6),g,(0,-.54,2.36),tief=.004)
# ---------- WAND mit Loch (Schuppen von außen, Perth)
kulisse('wand'); WL=[mat(c,.6,noise=.1,skal=5) for c in('9fb0b4','93a5aa')]; LX,LZ=.62,2.2
for i in range(-14,15):
    x=.3*i; a=.03 if i%2 else 0; z0=LZ if abs(x)<LX else 0; kasten((.3,.1,3.4-z0),WL[i%2],None,(x,-a,z0+(3.4-z0)/2),.01)
kasten((9.4,2.2,.14),mat('a8483a',.6),None,(0,.8,3.45),.02,(.12,0,0)); kasten((9,.1,.1),HD,None,(0,-.08,3.3),.01); text('FRACHT',.5,mat('b5281f',.7),None,(0,-.12,2.72),tief=.01); flaeche((-3,1.4,.01),(3,1.4,.01),(3,1.4,3.4),(-3,1.4,3.4),mat('17130f',1))
kulisse('PL'); PLT=leer(); [kasten((.3,.08,LZ),WL[i%2],PLT,(.3*i,-.03 if i%2 else 0,LZ/2),.005) for i in(-2,-1,0,1,2)]; SCHN=rohr([(0,0,0)]*40,.022,mat('120e0b',1))
kulisse('SG'); SAG=leer(); mesh([(-.02,0,.05),(.62,0,.12),(.62,0,.02),(-.02,0,-.12)],[(0,1,2,3)],mat('fbfdff',.35,licht=.35),SAG,False).modifiers.new('s','SOLIDIFY').thickness=.012; [mesh([(.04*i,0,-.115+.0094*i),(.04*i+.04,0,-.106+.0094*i),(.04*i+.02,0,-.15+.0094*i)],[(0,1,2)],mat('fbfdff',.35,licht=.35),SAG,False) for i in range(15)]; rohr([(-.02,0,.08),(-.2,0,.1),(-.25,0,-.05),(-.15,0,-.15),(-.02,0,-.1)],.04,HO,SAG)
# ---------- Kisten und Kleinkram
kulisse('KI'); KI=Kiste(); TL=licht('POINT',(0,-.35,1.3),(0,0,0),0,'ffd9a0',.12); TL.parent=KI.w; AK=leer(KI.front); [kasten(g,mat(c,.6),AK,p,.01) for g,c,p in(((.62,.02,.44),'f4e9c4',(.42,-.05,1.55)),)]; text('AUSTRALIEN',.085,mat('a81414'),AK,(.42,-.065,1.62),tief=.003); text('ZAHLT EMPFÄNGER',.055,mat('1b1b22'),AK,(.42,-.065,1.47),tief=.003)
kulisse('SP'); STP=leer(); [kasten(g,mat('d6241c',.5,licht=.25),STP,p,.01) for g,p in(((2.0,.05,.07),(0,0,.27)),((2.0,.05,.07),(0,0,-.27)),((.07,.05,.61),(-1.,0,0)),((.07,.05,.61),(1.,0,0)))]; text('PER POST!',.4,mat('d6241c',.5,licht=.25),STP,(0,-.03,0),tief=.02); kasten((1.95,.03,.52),mat('fbf3dc',.7),STP,(0,.02,0),.01)
kulisse('DS'); DSE=dose(); kulisse('KO_'); KOF=leer(); kasten((.62,.24,.44),mat('8a4f2a',.5,noise=.15),KOF,(0,0,.22),.05); [kasten((.05,.25,.45),mat('d8a83a',.3,metall=.7),KOF,(x,0,.22),.01) for x in(-.2,.2)]; rohr([(-.1,0,.44),(-.08,0,.53),(.08,0,.53),(.1,0,.44)],.02,HD,KOF)
kulisse('SPE'); SPR=leer(); rohr([(0,0,-1.1),(0,0,1.)],.022,mat('d8a05a',.5),SPR); dreh([(0,.28),(.035,0),(0,-.02)],mat('c9ced4',.2,metall=.9),SPR,14).location=(0,0,1.)
kulisse('GB'); GBO=leer(); kasten((.34,.06,.24),mat('7a4a24',.5,noise=.15),GBO,(0,0,0),.03); [kasten((.3,.012,.18),mat('5fae5a',.7),GBO,(.02*i,-.0,.09+.02*i),0) for i in range(3)]
kulisse('LA'); LAM=leer(); kugel((.17,.17,.18),mat('ffe680',.1,licht=7),LAM,(0,0,.1)); dreh([(.08,-.18),(.085,-.04)],mat('b8bcc2',.25,metall=.9),LAM,16); [rohr([(.24*cos(a),0,.1+.24*sin(a)),(.36*cos(a),0,.1+.36*sin(a))],.018,mat('ffe14a',licht=5),LAM) for a in [pi*i/5 for i in range(6)]]
kulisse('FZ'); FZ=text('?',.85,mat('ffce2e',.6,licht=.8),None,(0,0,0),tief=.05); FZ.data.offset=.022
kulisse('BA'); [kasten((14,1.1,.12),mat('2a2a30',.7),None,(0,-.1,.72),.03)]; [kasten((14,.08,.2),mat('d8a02c',.4),None,(0,y,.74),.02) for y in(-.68,.48)]; ROL=[dreh([(0,-.5),(.07,-.5),(.07,.5),(0,.5)],mat('9aa3ad',.3,metall=.7),None,14) for _ in range(20)]; [(setattr(o,'matrix_basis',Matrix.Translation((-6.6+.7*i,-.1,.6))@Matrix.Rotation(pi/2,4,'X'))) for i,o in enumerate(ROL)]; [kasten((.12,.9,.6),mat('5d6671',.5),None,(x,-.1,.3),.01) for x in(-5,-2.5,2.5,5)]
PAK=[]
for i,(a,c) in enumerate(((.7,'c9a06a'),(.95,'b98a52'),(.6,'d8c49a'),(.8,'c9a06a'),(1.,'b98a52'))): g=leer(); kasten((a,.7,a*.8),mat(c,.8,noise=.12,skal=8),g,(0,0,a*.4),.02); kasten((.1,.71,a*.8+.01),mat('e8d8a8',.4),g,(0,0,a*.4),0); PAK.append(g)
SCI=leer(PAK[4]); kasten((.86,.02,.34),mat('d6241c',.5),SCI,(0,-.37,.42),.01); text('EMPFÄNGER',.125,mat('ffffff',licht=.5),SCI,(0,-.39,.49),tief=.003); text('ZAHLT!',.15,mat('ffe14a',licht=.6),SCI,(0,-.39,.34),tief=.003)
kulisse('HM'); HAM=leer(); rohr([(0,0,-.05),(0,0,.42)],.026,HO,HAM); kasten((.26,.1,.1),mat('5d6671',.3,metall=.8),HAM,(0,0,.45),.015)
kulisse('PN'); PIN=leer(); rohr([(0,0,-.1),(0,0,.24)],.02,HO,PIN); kasten((.1,.05,.09),mat('b8bcc2',.3,metall=.8),PIN,(0,0,.27),.01); kasten((.095,.045,.11),mat('1b1b1f',.8),PIN,(0,0,.36),.01)
kulisse('UH'); UHR=leer(); o=dreh([(0,-.04),(.42,-.04),(.46,0),(.42,.04),(0,.04)],mat('fbf6e2',.4,licht=.35),UHR,36); o.rotation_euler=(pi/2,0,0); rohr([(.44*cos(2*pi*i/32),-.02,.44*sin(2*pi*i/32)) for i in range(33)],.035,mat('d8a02c',.3,metall=.6),UHR); [kasten((.03,.02,.08),B_,UHR,(.35*sin(a),-.05,.35*cos(a)),0,(0,a,0)) for a in [2*pi*i/12 for i in range(12)]]; ZG=[leer(UHR),leer(UHR)]; kasten((.05,.02,.24),B_,ZG[0],(0,-.06,.1),0); kasten((.035,.02,.34),mat('d6241c',.5),ZG[1],(0,-.075,.15),0)
kulisse('TX'); T24=text('24 STUNDEN',.3,mat('ffffff',.5,licht=.7),None,(0,0,0),tief=.03); T63=text('63 STUNDEN',.62,mat('ffce2e',.5,licht=.6),None,(0,0,0),tief=.05); T4=text('4 STUNDEN',.5,mat('b01410',.5,licht=.5),None,(0,0,0),tief=.05); T4.data.offset=.012
kulisse('KL'); KLE=[]
for c,a in(('c8392f',0),('3b4a6b',1),('f4efe2',2),('3a2416',3)):
    g=leer(); m=mat(c,.85)
    if a==0: kasten((.5,.1,.55),m,g,(0,0,0),.05); [kasten((.18,.1,.42),m,g,(sg*.33,0,.05),.05,(0,sg*.5,0)) for sg in(-1,1)]
    elif a==1: [kasten((.2,.1,.75),m,g,(sg*.12,0,-.1),.05,(0,-sg*.08,0)) for sg in(-1,1)]; kasten((.44,.11,.2),m,g,(0,0,.3),.04)
    elif a==2: [rohr([(0,0,.2),(0,0,-.05),(-.16,0,-.1)],[.06,.06,.05],m,g)]
    else: kugel((.2,.1,.09),m,g); kugel((.09,.09,.13),m,g,(.1,0,.08))
    KLE.append(g)
kulisse('TE'); TEL=leer(); kasten((.42,.34,.16),B_,TEL,(0,0,.08),.05); q=dreh([(0,.03),(.12,.02),(.13,0)],mat('c9ced4',.3,metall=.7),TEL,20); q.location=(0,-.05,.17); HOE=leer(); rohr([(-.02,-.02,.17),(-.02,.06,.1),(-.02,.06,-.1),(-.02,-.02,-.17)],[.06,.035,.035,.06],B_,HOE); KAB=rohr([(0,0,0)]*24,.012,B_)
kulisse('TI'); kasten((1.3,.8,.08),HO,None,(0,0,.9),.02); [kasten((.09,.09,.86),HD,None,(x,y,.43),.01) for x in(-.55,.55) for y in(-.3,.3)]
kulisse('ZT'); ZTG=leer(); kasten((2.5,.05,3.2),mat('efe8d4',.9,noise=.04,skal=8),ZTG,(0,0,0),.01); SZ=mat('1b1b1f',.8); text('MORGENPOST',.33,SZ,ZTG,(0,-.04,1.32),tief=.004); kasten((2.3,.01,.025),SZ,ZTG,(0,-.035,1.1),0); text('MANN SCHICKT',.3,mat('b81414',.7),ZTG,(0,-.04,.87),tief=.004); text('SICH PER POST!',.3,mat('b81414',.7),ZTG,(0,-.04,.55),tief=.004); [kasten((w,.01,.05),mat('8a857a',.9),ZTG,(x,-.035,z),0) for x,w in((-.72,.85),(.72,.85)) for z in [-.1*i-1.0+.1 for i in range(6)]]; kasten((1.6,.01,1.15),mat('b8b4a8',.9),ZTG,(0,-.033,-.2),0); kasten((.8,.02,.75),mat('8d877a',.8),ZTG,(0,-.045,-.35),.01); [kasten((.8,.03,.02),mat('5d584e',.8),ZTG,(0,-.05,-.6+.17*i),0) for i in range(4)]; kugel((.17,.03,.2),mat('d8d2c4',.8),ZTG,(0,-.06,.13)); [kugel((.022,.02,.028),SZ,ZTG,(x,-.09,.17),n=8) for x in(-.06,.06)]; rohr([(-.07,-.09,.06),(0,-.095,.03),(.07,-.09,.06)],.012,SZ,ZTG); kugel((.18,.03,.09),mat('5d584e',.8),ZTG,(0,-.055,.29))
kulisse('RG'); REC=leer(); kasten((.95,.02,1.45),mat('fbf6e6',.9),REC,(0,0,0),.005); text('RECHNUNG',.15,SZ,REC,(0,-.02,.56),tief=.003); [kasten((w,.01,.035),mat('9a958a',.9),REC,(x,-.013,.32-.14*i),0) for i in range(5) for x,w in((-.17,.45),(.3,.2))]; kasten((.8,.01,.02),SZ,REC,(0,-.013,-.38),0); text('1 MANN',.12,SZ,REC,(-.18,-.02,-.52),tief=.003); OFF=leer(REC); [kasten(g,mat('d6241c',.5,licht=.2),OFF,p,.005) for g,p in(((.98,.02,.045),(0,0,.2)),((.98,.02,.045),(0,0,-.2)))]; text('NIE BEZAHLT',.15,mat('d6241c',.5,licht=.2),OFF,(0,-.01,0),tief=.008); kasten((.98,.01,.4),mat('fbf6e6',.9),OFF,(0,.005,0),0)
kulisse('volk'); VK=[puppe('4a6fa5',hut='stroh',arme=True),puppe('d8d0c0',hut='dutt',haar='6a3f1e',hose='d8d0c0',arme=True),puppe('7a3a3a',hut='melone',haut='d99c72',arme=True),puppe('d98a9a',hut='dutt',haar='c08a3a',hose='d98a9a',arme=True),puppe('5a7a4a',hut='stroh',haut='a86e48',arme=True)]; [setattr(g,'location',(0,0,-60)) for g in VK]; VO=[]
for sg in(-1,1):
    for z in range(3):
        for i in range(4): x,y=sg*(1.75+.72*i-.1*z),.2+.55*i*.6+.95*z; VO.append((klonp(r.choice(VK),(x,y,0),-sg*.5),x,y,.0+.22*z,r.random()))
kulisse('tep'); flaeche((-.95,-9,.02),(.95,-9,.02),(.95,12,.02),(-.95,12,.02),mat('b81f24',.95,noise=.15,skal=8)); [rohr([(x,-9,.03),(x,12,.03)],.03,mat('d8a83a',.3,metall=.7)) for x in(-.95,.95)]
kulisse('TR'); TRK=Truck('3f8a8f','OUTBACK')
# =================== Helfer
def drauf(o,p,rot=(0,0,0),an=True): o.location=p; o.rotation_euler=rot; zeig(o,an)
def gluck(t): return .5+.5*sin(t*13)
def kopfp(f,z=.36): bpy.context.view_layer.update(); return f.kopf.matrix_world@V((0,0,z))
def licht_(tag=1.,f=1.): sd.energy=3.6*tag; FU.data.energy=380*f*mix(1,tag,.4 if tag>.1 else 1)
def kamf(t,d,u,a,b,z,l,wack=0,zb=None,roll=0): k=S(0,d,u); kam(mix(a,b,k),mix(z,zb or z,k),l,wack=wack,t=t,roll=roll)
LAUF=lambda u,f=2.2,w=.36:lauf(u,f,w)
ANGST=dict(mund=(.13,.13,-.7),lid=0,braue=(1.6,-.5)); BAFF=dict(mund=(.035,.07,-.1),lid=(.12,.12)); MATT=dict(mund=(.1,.11,-.3),lid=.45,braue=(.9,-.7)); FROH=dict(mund=(.09,.16,1),lid=.12,braue=(.9,.1)); FRECH=dict(mund=(.03,.15,1),lid=(.35,.2),braue=(.1,.6)); WUT=dict(mund=(.11,.13,-.8),lid=.1,braue=(-.7,1.3)); TRAU=dict(mund=(.02,.1,-.9),lid=.3,braue=(1.1,-1.))
def rede(u,d=1.): return (.03+.1*gluck(u*.8),.15,d)
def schweiss(f,t,n=1.): h=kopfp(f,.1); SW.setz(lambda i,z:(h+V(((.3+.35*((z[0]+t*1.3)%1))*cos(6.3*z[1]),-.12+(.3+.35*((z[0]+t*1.3)%1))*sin(6.3*z[1])*.7,.2-.9*((z[0]+t*1.3)%1)**2)),.024) if z[4]<n*.55 else None)
def konf(t,u=9,y=-.8): [T.setz(lambda i,z:(V(((z[0]-.5)*3.8+.12*sin(t*3+i),y+z[1]*2.2,4.4-((z[2]+t*.45)%1)*4.4)),.03,(t*4+i,t*3+i,i)) if u>z[3]*.4 else None) for T in(KON,KO2)]
def jubel(t,an=1.): [setattr(g,'location',(x,y,z+an*.16*huepf(t+q*2,2.2+q*.8))) for g,x,y,z,q in VO]
def drin(f,**k): f.w.parent=KI.w; f.pose(**{**dict(pos=(0,.14,-.36),fl=(-.2,-.42,.42),fr=(.2,-.42,.42),hl=(-.34,-.42,.95),hr=(.34,-.42,.95)),**k})   # sitzt in der Kiste
def lampe(e,p=(0,-.3,1.45)): TL.data.energy=e; TL.location=p
def himmel(u,v=4.,z0=0,s=1.,n=11):
    for i,g in enumerate(WKS): zeig(g,i<n); w=26; x=((i*7.3-u*v*(.6+.09*i))%w)-w/2; near=i%4==3; g.location=(x*(1.4 if not near else .8),(9+3.1*(i%5)) if not near else 3.4,z0+[-2.6,2.9,.5,-3.1,4.2,-1.2,1.9,-3.4,3.3,-.2,-2.][i]*(1.35 if not near else 1.)); g.scale=(s*(1.1+.25*(i%3)),)*3
def fenster(u): [setattr(o,'location',o.location) for o in FEN]
def stern5(p,t,r_=.35,n=5,g=.05): STE.setz(lambda i,z:(V(p)+V((r_*cos(t*5+i*2*pi/n),.1*sin(t*5+i),.1*sin(t*5+i*2*pi/n))),g) if i<n else None)
def pop(u,T=0,d=.18): v=u-T; return .001 if v<=0 else min(1,v/d)*(1+.35*exp(-v*8)*sin(v*22))
def mief(p,u): NEB.setz(lambda i,z:(V(p)+V((.06*sin(u*5+i)+(z[1]-.5)*.18,(z[2]-.5)*.1,.7*((z[0]+u*.6)%1))),.025+.05*((z[0]+u*.6)%1)) if i<9 else None)
# =================== Spielszenen
def sz_hook(u,p,d,t):
    T=wz(1,4)-.02-(t-u); T2=wz(1,6)-.05-(t-u); k=S(T-.12,T+.1,u); dk=S(T+.0,T+.22,u); b=exp(-max(0,u-T-.2)*9)*sin(max(0,u-T-.2)*30)*(u>T+.2); KI.setz((0,0,0),(0,0,.0),1.95*(1-dk)+.05*abs(b),True,1+.02*b); AK.hide_render=False
    RE.w.parent=KI.w; RE.pose(pos=(0,.05,mix(1.02+.05*huepf(u,2.6),-.5,k)),mund=(.07+.06*gluck(u*.7),.17,1),lid=0 if not .55<u<.68 else 1,braue=(1.1,.1),kopf=(-.05,.1*sin(u*6),0),hl=(-.5,-.42,1.0),hr=(.52,-.25,1.72+.1*sin(u*17)),fl=(-.13,-.1,.2),fr=(.13,-.1,.2))
    v=u-T2; drauf(STP,(-.0,-.76-1.6*(1-S(-.12,0,v)),1.36),(0,-.16,0),v>-.12); STP.scale=(1.+1.4*(1-S(-.12,0,v)),)*3; [setattr(o,'hide_render',True) for o in list(AK.children)+KI.text]; SPA.setz(None); STA.setz(lambda i,z:(V((cos(6.3*z[0])*(1.+1.5*(u-T-.2)),-.7+.6*sin(6.3*z[0]),1.9+.5*z[1])),.06+.13*z[2]) if T+.2<u<T+.75 and i<30 else None)
    kamf(t,d,u,(.5,-6.5,2.2),(.1,-5.6,1.9),(0,0,1.75),36,wack=1.6*exp(-max(0,v)*8)*(v>0)+.6*exp(-max(0,u-T-.2)*9)*(u>T+.2),zb=(0,0,1.5))
def sz_flug(u,p,d,t):
    FL.setz((-.7+1.3*p,0,1.9+.12*sin(u*3)),(.12*sin(u*2),-.08,-.35),1.); FL.rad.hide_render=True; [setattr(o,'hide_render',True) for o in FL.rad.children_recursive]; himmel(u,6,1.7); [setattr(o,'hide_render',False) for o in KI.front.children_recursive]; q=FL.w.matrix_world; KI.setz((-.7+1.3*p-.9,-.25,2.55+.12*sin(u*3)),(0,-.1+.05*sin(u*9),-.35),.25+.12*huepf(u,3),True,.62); RE.w.parent=KI.w; RE.pose(pos=(0,.05,.85),mund=(.1,.16,.9),lid=.05,braue=(1.2,.1),kopf=(0,0,.35+.15*sin(u*4)),hl=(-.55,-.45,1.0),hr=(.55,-.35,1.55+.12*sin(u*15)),fl=(-.13,0,.2),fr=(.13,0,.2)); KI.dec.rotation_euler=(-2.0-.1*sin(u*12),0,0); kam((1.2-1.4*p,-7.6,2.7),(-.2,0,1.95),36,t=t,wack=.12)
def sz_ruhm(u,p,d,t):
    y=mix(1.6,-.3,p); RS.pose(pos=(0,y,0),lean=.02,**{**FROH,**LAUF(u,1.5,.24),'hl':(-.5,-.15,1.7+.06*sin(u*12)),'hr':(.5,-.15,1.72+.08*sin(u*14+1))},kopf=(0,.1*sin(u*4),.25*sin(u*3))); jubel(t); WHI.setz(lambda i,z:(V(((-1,1)[i%2]*(1.5+1.6*z[0]),.2+1.6*z[1],1.45+.5*z[2])),.17*(1-((t*2.6+z[3])%1)*4)) if ((t*2.6+z[3])%1)<.25 else None); konf(t); kamf(t,d,u,(.2,-6.0,1.5),(0,-5.3,1.6),(0,0,1.55),35,wack=.12)
def sz_london(u,p,d,t):
    licht_(.75); welt('a9b8c4',.95); x=mix(-1.6,-.15,S(0,.9,u)); g=S(.9,1.1,u); RE.pose(pos=(x,-.4,0),rot=mix(pi/2-.6,.0,g),lean=.05,**{**dict(mund=(.03,.13,.7),lid=.15,braue=(.6,.1)),**(LAUF(u,1.9,.3) if g<.5 else {}),'hr':(.5,-.18,1.12),'hl':(-.42,-.05,.72)},kopf=(-.05,.06*sin(u*5),.3*sin(u*2)*g)); h=RE.handw(1); drauf(SPR,h+V((0,0,.35)),(0,.06,0)); h=RE.handw(0); drauf(KOF,h+V((0,0,-.55)),(0,0,RE.w.rotation_euler.z)); SW.setz(lambda i,z:(V(((z[0]-.5)*5,-1.5+3*z[1],4.5-((z[2]+t*1.6)%1)*4.5)),(.006,.006,.1))); kamf(t,d,u,(.4,-6.0,1.5),(.2,-5.2,1.6),(.15,0,1.95),34)
def sz_heim(u,p,d,t):
    SON.setz((1.2,7.5,mix(2.5,4.75,S(0,.5,u))),1.15,t,.6); g=1; RE.pose(pos=(.35,-.5,.1*huepf(u,2.2)),mund=(.05+.03*gluck(u),.16,1),lid=.75,braue=(1.,.0),kopf=(-.12,.12*sin(u*3),0),hl=(-.12,-.38,1.12),hr=(.12,-.38,1.16)); kamf(t,d,u,(.0,-5.6,1.6),(-.1,-5.0,1.65),(0,0,1.95),35)
def sz_dieb(u,p,d,t):
    licht_(.75); welt('a9b8c4',.95); T=wz(4,5)-.05-(t-u); x=mix(-2.6,3.0,cl((u-.1)/(T+.55))); DI.pose(pos=(x,-1.0,0),rot=pi/2-.55,lean=.25,**{**dict(mund=(.05,.15,1),lid=.1,braue=(-.2,.8)),**LAUF(u,2.9,.42),'hl':(-.25,-.45,1.35)}); q=DI.handw(0); k=u>(.1+(T+.55)*.42); RE.pose(pos=(.1,.1,0),rot=.0,**(dict(mund=(.05,.1,.2),lid=.1,braue=(.7,0),blick=(-.5,0)) if not k else {**ANGST,'blick':(.9,0),'kopf':(0,0,.6)}),hl=(-.4,-.15,.9),hr=(.3,-.42,1.15) if not k else (.58,-.3,1.5)); h=RE.handw(1); drauf(GBO,q+V((0,-.08,.1)) if k else h+V((0,-.08,.08)),(0,.2*sin(u*20)*k,0)); STA.setz(None); stern5(kopfp(RE,.5),t) if u>T else None; SPA.setz(lambda i,z:(V((x-.2-z[0]*1.6,-1.0+(z[1]-.5)*.6,1.35-((z[2]+u*1.2)%1)*1.2)),(.1,.02,.06),(u*5+i,i,0)) if k and i<9 else None); kamf(t,d,u,(.3,-5.6,1.5),(.2,-5.0,1.6),(.1,0,1.7),35)
def sz_tochter(u,p,d,t):
    TO.pose(pos=(-.42/.62,-.5/.62,0),mund=(.02,.1,-.9) if u<d*.55 else (.03,.1,-.7),lid=.2,braue=(1.5,-1.),blick=(.7*sin(u*3),0),kopf=(.1,.08*sin(u*3),.4*sin(u*2.2)),hl=(-.2,-.42,.95),hr=(.2,-.42,.95)); drauf(KCH,(.75,.1,0),(0,0,-.15)); [setattr(g,'location',(x,.7,z+.06*sin(t*2+x))) for g,x,z in BAL]; kamf(t,d,u,(.3,-4.8,1.4),(.05,-3.8,1.3),(.1,0,1.3),36)
def sz_gruebel(u,p,d,t):
    licht_(.85); T=wz(5,3)-(t-u); F2.setz((mix(-9,8,cl((u-.2)/(d+.3))),6.5,mix(2.2,5.2,p)),(0,-.16,0),.95,False); RE.pose(pos=(-.05,-.5,0),rot=.05,mund=(.02,.08,-.2) if u<T else rede(u,.1),lid=.12,braue=(1.2,-.3) if int(u*1.4)%2 else (.2,.7),blick=(.5*sin(u*2.5),.8),kopf=(-.12,.14*sin(u*2.2),0),hr=(.14,-.38,1.42),hl=(-.1,-.38,1.0)); drauf(KOF,(.75,-.35,0),(0,0,-.2)); h=kopfp(RE,.5); zeig(FZ,True); g=pop(u,T); FZ.location=h+V((.62,0,.12+.05*sin(u*5))); FZ.scale=(.8*g,)*3; FZ.rotation_euler=(pi/2,.2*sin(u*4),0); kamf(t,d,u,(.2,-5.2,1.5),(.0,-4.4,1.65),(.05,0,1.95),36)
def sz_band(u,p,d,t):
    T=wz(6,1)-(t-u); T2=wz(6,6)-.1-(t-u); v=1.15
    for i,g in enumerate(PAK): x=[-5.3,-3.9,-6.8,.95,-1.75][i]+v*min(u,1.9) if i!=3 else 1.6+v*u; drauf(g,(x,-.1,.8),(0,0,.0)); g.location.z+=.02*huepf(u+i*.3,5)
    [setattr(o,'rotation_euler',(pi/2,u*9,0)) for o in ROL]; k=S(T-.1,T+.15,u); RE.pose(pos=(-.25,1.05,.35),mund=mix((.02,.08,-.1),(.1,.16,1),k),lid=.05,braue=mix((.4,.1),(1.5,.1),k),blick=(.1,-.6),kopf=(.12*(1-k),0,0),hr=mix((.3,-.35,1.1),(.42,-.36,1.78),k),hl=(-.35,-.4,1.12)); h=kopfp(RE,.52); g=pop(u,T); drauf(LAM,h+V((0,0,.18)),(0,.1*sin(u*6),0),u>T); LAM.scale=(g,)*3; s=1+.3*exp(-max(0,u-T2)*7)*(u>T2); PAK[4].scale=(s,)*3; kamf(t,d,u,(.2,-5.4,1.9),(.1,-4.3,1.75),(0,0,1.75),36,zb=(0,0,1.65))
def sz_bauen(u,p,d,t):
    f=3.1; h=huepf(u,f); KI.setz((.45,.3,0),(0,.01*sin(u*20)*(h<.2),0),1.95,False); KI.dec.rotation_euler=(-1.95,0,0); lampe(0); a=(-.02,-.62,mix(1.05,1.72,h)); KU.pose(pos=(-.95,-.15,0),rot=.85,lean=.08,mund=(.03,.15,1),lid=.15,braue=(.3,.5),kopf=(.1,0,.1),hr=a,hl=(-.1,-.5,1.0)); q=KU.handw(1); drauf(HAM,q,(0,mix(1.25,.2,h),.3)); RE.w.parent=KI.w; RE.pose(pos=(.0,.1,.02),mund=(.05+.05*gluck(u),.15,1),lid=0 if h>.15 else 1,braue=(1.3,0),kopf=(-.05,.12*sin(u*4),0),hl=(-.5,-.4,1.1),hr=(.45,-.45,1.5+.05*sin(u*9))); m=q+V((.42,-.1,-.05)); SPA.setz(lambda i,z:(m+V(((z[1]-.4)*1.5*((z[0]+u*f)%1),-.5*z[2]*((z[0]+u*f)%1),.9*((z[0]+u*f)%1)-1.9*((z[0]+u*f)%1)**2)),.05,(u*9+i,i,0)) if i<22 else None); KU.w.matrix_basis; kamf(t,d,u,(.3,-6.0,1.9),(.1,-5.1,1.8),(0,0,1.6),35,wack=.25*(h<.15))
def sz_farbe(u,p,d,t):
    Ts=wz(7,6)-(t-u); T=wz(7,9)-.05-(t-u); KI.setz((.15,.3,0),(0,0,0),0.,True); n=(u-.12)/max(.1,T+.25-.12)*5
    for i,o in enumerate(KI.text): o.hide_render=n<i+.4; o.scale=(max(.01,min(1,(n-i)*2)),)*3
    [setattr(o,'hide_render',True) for o in KI.pfeil.children]; i=cl(n,0,5)/5; tx=mix(-.55,.8,i)+.15; zt=1.12+.12*sin(u*26); KU.pose(pos=(tx-.75,-.95,0),rot=2.35,mund=(.03,.14,1),lid=.2,braue=(.4,.4),hl=(.22,-.55,1.25+.12*sin(u*26)),hr=(.42,-.1,.8),kopf=(0,0,-.15) if u<T else (0,0,-1.0)); q=KU.handw(0); drauf(PIN,q,(.5,.35,0)); kamf(t,d,u,(.5,-5.4,1.75),(.35,-4.7,1.6),(.1,0,1.4),36)
def sz_deckel(u,p,d,t):
    T=wz(8,1)-.02-(t-u); k=S(T-.2,T,u); b=exp(-max(0,u-T)*9)*(u>T); KI.setz((0,.2,0),(0,0,0),1.95*(1-k),False); lampe(2.5); drin(RE,mund=(.06,.14,.8) if u<T else (.02,.08,-.3),lid=.05 if u<T else 0,braue=(1.2,-.1),blick=(0,.8),kopf=(-.14+.1*k,0,0),hl=(-.4,-.45,.98),hr=mix((.42,-.4,1.65),(.4,-.45,.98),k),squash=1-.12*b); KU.pose(pos=(1.55,.15,0),rot=-.9,mund=(.04,.15,1),lid=.25,braue=(.2,.6),hl=mix((-.3,-.35,1.7),(-.5,-.4,1.55),k),hr=(.35,-.35,1.2)); STA.setz(lambda i,z:(V((((z[0]-.5)*2.2)*(1+u-T),-.5+z[1]*1.2,1.95+.3*z[2])),.06+.12*z[3]) if T<u<T+.5 and i<30 else None); kamf(t,d,u,(.3,-5.6,1.8),(.15,-4.9,1.6),(.25,0,1.5),36,wack=1.4*b)
def nebel(u,t,n=1.): NEB.setz(lambda i,z:(V(((z[0]-.5)*9+.5*sin(t*.5+i),-1.6+z[1]*6,.25+2.9*z[2]*z[3]+.0)),(.7+.8*z[4])*n))
def sz_nebel(u,p,d,t):
    licht_(.55); welt('c3ccd3',1.05); FL.setz((-.5,4.2,1.35),(0,0,-.12),1.1); KI.setz((.55,-.2,0),(0,0,-.12),0,True,.9); k=S(.1,d*.9,u); nebel(u,t,.25+.5*k); AM.pose(pos=(-1.05,-.1,0),rot=.15,mund=(.05,.09,-.5),lid=.15,braue=(1.1,-.3),blick=(.6*sin(u*3),.4),kopf=(-.05,0,.4*sin(u*2.4)),hl=(-.55,-.3,1.25),hr=(.55,-.3,1.25),hrl=(-pi/2-.5,0,0),hrr=(-pi/2-.5,0,0)); kamf(t,d,u,(.3,-6.4,1.7),(.1,-5.7,1.6),(0,0,1.6),35)
def sz_fest(u,p,d,t):
    licht_(.42); welt('5d6a78',.6); KI.setz((0,.2,0),(0,0,0),0,False); lampe(5); a=int(u*1.6)%2; drin(RE,mund=(.02,.09,-.7) if u<d*.6 else (.12,.1,-.1),lid=.5 if u<d*.6 else .85,braue=(.8,-.6),kopf=(.05,.22 if a else -.05,.1),blick=(0,.4),hl=(-.17,-.42,1.33),hr=(.3,-.5,.85+.04*huepf(u,3)),fr=(.2,-.42,.42+.05*huepf(u,3.))); NEB.setz(lambda i,z:(V(((z[0]-.5)*8+.4*sin(t*.5+i),1.6+z[1]*3,.3+2.6*z[2])),.8+.7*z[4])); drauf(UHR,(.0,-.35,2.62),(0,.05*sin(u*8),0)); UHR.scale=(1.05*pop(u,.02),)*3; ZG[0].rotation_euler=(0,u*4.2,0); ZG[1].rotation_euler=(0,u*18,0); T=wz(8,10)-(t-u); g=pop(u,T); T24.hide_render=u<T; T24.location=(0,-1.25,.12); T24.scale=(1.15*g,)*3; kamf(t,d,u,(.15,-6.0,1.7),(0,-5.2,1.6),(0,0,1.65),36)
def sz_abflug(u,p,d,t):
    x=-3.5+3.4*u+2.0*u*u; z=1.12+max(0,u-.45)**1.7*1.5; FL.setz((x,2.,z),(0,-.26*S(.4,.9,u),-.0),1.); STA.setz(None); NEB.setz(lambda i,z_:(V((x-2.5-z_[0]*3,2.+(z_[1]-.5)*1.4,.2+z_[2]*.7)),.2+.4*z_[0]) if i<30 else None); kam((mix(.6,1.6,p),-8.2,1.6),(mix(x,x*.8,.5),2,mix(1.6,z+.3,.7)),34,wack=.35,t=t)
def innen(u,v=1.): licht_(.8,.9); welt('7d93ad',.8)
def sz_raus(u,p,d,t):
    innen(u); KI.setz((0,.55,0),(0,.012*sin(u*11),0),mix(.1,1.95,S(0,.22,u)),True); [setattr(o,'hide_render',False) for o in KI.text]; k=S(.1,.45,u); RE.w.parent=KI.w; RE.pose(pos=(0,.05,mix(-.4,1.05,k)),mund=(.05,.15,1),lid=0,braue=(1.3,.1),blick=(.9*sin(u*7),0),kopf=(0,0,.6*sin(u*5)),hl=(-.52,-.45,.98),hr=(.52,-.45,.98),fl=(-.13,0,.2),fr=(.13,0,.2)); [setattr(o,'location',o.location) for o in FEN]; kamf(t,d,u,(.4,-5.8,2.0),(.2,-5.1,1.95),(0,0,1.75),35)
def sz_muss(u,p,d,t):
    innen(u); KI.setz((1.45,.75,0),(0,0,-.2),1.95,True); w=sin(u*22); RE.pose(pos=(-.35,-.5,.03*abs(w)),rot=.1*w,lean=.12,roll=.05*w,mund=(.04,.15,-.8) if int(u*3)%2 else (.1,.12,-.7),lid=(.1,.1),braue=(1.6,-1.),blick=(.8*sin(u*9),.2),kopf=(.05,.08*w,0),hl=(-.05,-.4,.74),hr=(.05,-.42,.72),fl=(.05,-.05,.05*max(0,w)),fr=(-.04,.02,.05*max(0,-w))); schweiss(RE,t,1.4); kamf(t,d,u,(.1,-4.9,1.5),(-.1,-4.0,1.45),(-.1,0,1.4),37)
def sz_dose_(u,p,d,t):
    innen(u); T=wz(10,3)-.1-(t-u); k=S(T-.2,T+.05,u); KI.setz((1.45,.75,0),(0,0,-.2),0,True); w=sin(u*22)*(1-k); RE.pose(pos=(-.35,-.5,0),rot=.05,roll=.04*w,mund=(.03,.1,-.4) if k<.5 else (.1,.16,1),lid=.05,braue=(1.5,-.4) if k<.5 else (1.3,.2),blick=(-.4,-.4) if k<.5 else (.4,.4),hr=mix((.2,-.45,.8),(.4,-.5,1.62),k),hl=mix((.0,-.42,.75),(-.35,-.3,.95),k),fl=(-.02,0,0),fr=(.02,0,0),kopf=(0,.1*k,-.1*k)); q=RE.handw(1); drauf(DSE,q+V((.0,-.1,-.12)),(0,.1*sin(u*8),0),True); DSE.scale=(1.35,)*3; STE.setz(lambda i,z:(q+V((.36*cos(6.3*z[0]),-.1,.1+.36*sin(6.3*z[0]))),.045*abs(sin(t*6+i))) if u>T else None); kamf(t,d,u,(.1,-4.5,1.6),(.05,-3.7,1.6),(.0,0,1.55),37)
def sz_stehen(u,p,d,t):
    innen(u); T=wz(10,7)-(t-u); KI.setz((0,.4,0),(0,.01*sin(u*11),0),0.12*S(.5,1.,u)*(1-S(1.2,1.5,u)),True); w=.02+.05*exp(-max(0,u-.25)*4)*sin(u*20); drauf(DSE,(.25,-.15,1.96+.9*(1-S(0,.25,u))),(0,w*2,0)); DSE.scale=(1.9,)*3; mief((.25,-.2,2.55),u) if u>.4 else None; RE.w.parent=KI.w; RE.pose(pos=(0,.05,-.42),mund=(.04,.1,.9),lid=.1,braue=(1,.1)); sg=pop(u,T); STE.setz(lambda i,z:(V((.25+.55*cos(t*3+i*pi/4),-.3,2.25+.5*sin(t*3+i*pi/4))),.05) if u>T and i<8 else None); kamf(t,d,u,(.4,-5.2,2.3),(.25,-3.4,2.4),(.1,0,1.9),37,zb=(.2,0,2.15))
def sz_paris(u,p,d,t):
    T=wz(11,5)-(t-u); KI.setz((.0,.35,0),(0,0,0),0,True); drauf(DSE,(.1,.1,1.96),(0,0,0)); DSE.scale=(1.9,)*3; mief((.1,.0,2.55),u); k=S(.2,.55,u); x=mix(-2.4,-1.35,k)
    for f,sg,o in((P1,-1,0),(P2,1,.25)): f.pose(pos=(sg*mix(2.5,1.35,S(.1+o,.5+o,u)),.05,0),rot=-sg*.75,lean=.1,**{**(dict(mund=(.03,.08,.1),lid=.1,braue=(.9,.1),blick=(-sg*.3,.6)) if u<T+o else {**ANGST,'blick':(-sg*.4,.6)}),**(LAUF(u+o,2.) if u<.5+o else {}),**({'hr' if sg<0 else 'hl':(-sg*.38,-.45,1.72)} if u>T-.3 else {}),**({'hl' if sg<0 else 'hr':(-.08*sg*-1*-1,-.42,1.5)} if u>T+o else {})}); 
    kamf(t,d,u,(.5,-6.6,1.9),(.1,-5.5,1.95),(0,0,1.9),35)
def sz_angst(u,p,d,t):
    licht_(.5); KI.setz((0,.35,0),(0,0,0),0,False); lampe(5); drauf(DSE,(.1,.1,1.96)); DSE.scale=(1.9,)*3; drin(RE,**{**ANGST,'mund':(.03,.14,-.9)},blick=(.9*sin(u*6),.8),kopf=(-.1,.02*sin(u*40),0),hl=(-.13,-.44,1.32+.01*sin(u*50)),hr=(.13,-.44,1.32),bob=.008*sin(u*60)); schweiss(RE,t,1.5); [f.pose(pos=(sg*1.45,.1,0),rot=-sg*.8,**{**WUT,'mund':rede(u+sg,-.5)},blick=(-sg*.3,.4),hl=(-.4,-.35,1.3),hr=(.4,-.35,1.3)) for f,sg in((P1,-1),(P2,1))]; kamf(t,d,u,(.1,-5.6,1.5),(0,-4.2,1.45),(0,0,1.5),36,zb=(0,0,1.35))
def sz_streich(u,p,d,t):
    T=wz(12,6)-(t-u); a=huepf(u,2.6); P1.pose(pos=(-.55,-.3,.05*a),rot=.35,lean=.06,**{**WUT,'mund':(.05+.1*gluck(u),.14,-.6)},kopf=(0,0,.2*sin(u*6)),hr=(.42,-.42,1.72+.14*sin(u*22)),hl=(-.38,-.36,1.05)); q=P1.handw(0); drauf(DSE,q+V((0,-.12,-.1)),(0,.25*sin(u*9),0)); DSE.scale=(1.35,)*3; mief(q+V((0,-.12,.32)),u); P2.pose(pos=(.75,0,0),rot=-.35,**{**WUT,'mund':(.06,.13,-.9),'lid':.35},kopf=(0,.1*sin(u*5),.25*sin(u*7)),hl=(-.1,-.4,1.35),hr=(.5,-.35,1.5+.1*sin(u*18+1))); RAU.setz(lambda i,z:(kopfp_(P1)+V(((-1,1)[i%2]*(.32+.5*((z[0]+u*1.4)%1)),0,-.1+.3*((z[0]+u*1.4)%1))),.03+.08*((z[0]+u*1.4)%1)) if i<14 else None); kamf(t,d,u,(.3,-5.6,1.7),(.1,-4.4,1.7),(.05,0,1.7),36,wack=.1)
def kopfp_(f): return kopfp(f,.05)
def sz_folgen1(u,p,d,t):
    innen(u); k=S(.05,.3,u); RE.pose(pos=(0,-.5,0),lean=.12*k,mund=rede(u),lid=(.1,.1) if not .8<u<1.0 else (.1,1),braue=(.9,.2),kopf=(0,.07*sin(u*5),0),hr=mix((.4,-.1,.8),(.16,-.66,1.3+.03*sin(u*16)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.4,-.15,.85)); KI.setz((1.35,.9,0),(0,.04*sin(u*9)*S(1.2,2,u),-.25),1.95); T=d*.62; q=S(T,d,u); licht_(.8+.25*q,.9); sd.color=lin('ffb070')[:3] if u>T else lin('ffe2b0')[:3]; kamf(t,d,u,(.05,-4.6,1.6),(.05,-4.1,1.6),(.1,0,1.75),38,wack=.5*q)
def sz_bombay(u,p,d,t):
    T=wz(14,5)-(t-u); licht_(1.25); welt('ffcf8f',1.0); SON.setz((-.62,5.5,mix(5.6,4.15,S(0,.4,u))),1.15,t,.6); KI.setz((.35,-.1,1.9),(0,pi,.2),0,True); g=pop(u,T); T4.hide_render=u<T; T4.location=(.12,-2.1,.16); T4.scale=(.72*g,)*3; STA.setz(lambda i,z:(V((-3+6*z[0],-.8+z[1]*2,.1+((z[2]+t*.5)%1)*1.5)),.05+.05*z[3]) if i<14 else None); FL.setz((-3.8,7.5,1.12),(0,0,.25),.9); kamf(t,d,u,(.6,-6.8,1.7),(.2,-5.8,1.75),(.1,0,1.85),35)
def kopfueber(u,f,**k): KI.w.location=(0,.2,1.9); KI.w.rotation_euler=(pi,0,pi); drin(f,**{**dict(pos=(0,.14,-.14),hl=(-.42,-.4,1.68),hr=(.42,-.4,1.68),fl=(-.2,-.3,.62+.03*sin(u*7)),fr=(.18,-.36,.72+.04*sin(u*6+1))),**k})
def sz_kopf(u,p,d,t):
    q=S(0,.28,u); KI.setz((0,.2,0),(0,0,0),0,False); kopfueber(u,RE,**{**ANGST,'mund':(.1,.13,-.8)},blick=(.7*sin(u*8),0),kopf=(0,.1*sin(u*9),0)); a=pi*(1-S(0,.3,u))*1.; M_=Matrix.Translation((0,0,.95))@Matrix.Rotation(a+.08*exp(-max(0,u-.3)*6)*sin(u*30),4,'Y')@Matrix.Translation((0,0,-.95)); KI.w.matrix_basis=M_@Matrix.Translation((0,.2,1.9))@Euler((pi,0,pi)).to_matrix().to_4x4(); licht_(1.2); welt('ffcf8f',1.); lampe(3); stern5((0,-.8,.35),t,.45); kamf(t,d,u,(.2,-5.6,1.5),(0,-4.7,1.35),(0,0,1.15),36,wack=1.*exp(-abs(u-.3)*8))
def sz_heiss(u,p,d,t):
    licht_(1.2); welt('ffb070',1.); KI.setz((0,.2,0),front=False); kopfueber(u,RE,**{**MATT,'mund':(.12,.12,-.2)},blick=(0,0),kopf=(0,.08*sin(u*5),0)); lampe(7); TL.data.color=lin('ff8a3a')[:3]; SW.setz(lambda i,z:(V(((z[0]-.5)*1.1,-.35-.2*z[1],1.6-((z[2]+t*.8)%1)*1.5)),.028)); STA.setz(None); NEB.setz(lambda i,z:(V(((z[0]-.5)*2.2,-.5+z[1],1.9+((z[2]+t*.6)%1)*1.2)),.06+.12*((z[2]+t*.6)%1)) if i<20 else None); SON.setz((1.35,4.5,3.75),.85,t,.7); kamf(t,d,u,(.15,-4.8,1.35),(0,-3.6,1.1),(0,0,1.15),37,zb=(0,0,.9))
def sz_auszieh(u,p,d,t):
    licht_(1.2); welt('ffb070',1.); T=wz(15,8)-(t-u); KI.setz((0,.2,0),front=False); w=sin(u*34)*.03*(1-S(T,T+.4,u)); k=S(T-.1,T+.25,u); kopfueber(u,RO,mund=mix((.05,.12,-.5),(.07,.16,1),k),lid=mix(1.,.3,k),braue=(.9,.0),kopf=(0,w*3,0),hl=mix((-.4,-.45,1.2+.25*sin(u*26)),(-.45,-.42,1.6),k),hr=mix((.4,-.45,1.2+.25*sin(u*26+2)),(.45,-.42,1.6),k)); KI.w.rotation_euler=(pi,w,pi); lampe(6); TL.data.color=lin('ffb060')[:3]
    for i,g in enumerate(KLE):
        v=u-.12-i*.3; sg=(-1,1)[i%2]; drauf(g,(sg*(.8+1.1*v),-.75,1.2+2.6*v-2.6*v*v),(0,sg*v*5,.3),0<v<1.6 and 1.2+2.6*v-2.6*v*v>.1); g.scale=(1.15*min(1,.3+v*4) if v>0 else .01,)*3
    schweiss(RO,t,.6); kamf(t,d,u,(.1,-5.4,1.5),(0,-4.7,1.45),(0,0,1.35),36,wack=.35*(1-k))
def sz_landung(u,p,d,t):
    T=wz(16,1)-.05-(t-u); T2=wz(16,5)-(t-u); q=cl(u/T2); x=mix(-5.5,.4,1-(1-q)**2); z=mix(4.2,1.02,S(0,.75,q)); FL.setz((x,1.2,z),(0,.14*(1-S(.5,.85,q)),-.15),1.); g=pop(u,T); T63.hide_render=u<T; T63.location=(0,-1.2,3.45); T63.scale=(1.05*g,)*3; NEB.setz(lambda i,z_:(V((x-.6-z_[0]*2.6,1.1+(z_[1]-.5),.15+.4*z_[2])),.12+.3*z_[0]) if i<26 and .72<q<1.0 else None); kamf(t,d,u,(.4,-9.2,1.9),(.2,-8.4,1.9),(0,0,1.9),33,wack=.5*exp(-abs(q-.75)*9))
def sz_lauscht(u,p,d,t):
    licht_(.55); welt('6b7888',.7); k=S(.15,.5,u); KI.setz((0,.2,0),(0,0,0),.0,True); a=.42*k; KI.dec.rotation_euler=(-a,0,0); RO.w.parent=KI.w; RO.pose(pos=(0,-.06,mix(-.45,.16,k)),mund=(.02,.09,-.2),lid=.05,braue=(1.4,-.2),blick=(.95*sin(u*4.5),0),kopf=(-.05,0,.35*sin(u*4.5)),hl=(-.4,-.5,1.72),hr=(.4,-.5,1.72),fl=(-.13,0,.3),fr=(.13,0,.3)); KI.w.rotation_euler=(0,0,0); lampe(1.5); kamf(t,d,u,(.3,-5.4,2.0),(.1,-4.3,2.0),(0,0,1.75),36)
def sz_werkzeug(u,p,d,t):
    licht_(.7); T=wz(17,2)-(t-u); k=S(T-.2,T+.1,u); KI.setz((-1.25,.7,0),(0,0,.25),1.95); RS.pose(pos=(.25,-.5,0),rot=-.05,mund=(.04,.15,1) if k>.5 else (.03,.08,.2),lid=(.25,.1) if k>.5 else .05,braue=(.5,.6),blick=(.3,.6),kopf=(0,.1*k,0),hr=mix((.4,-.3,.9),(.44,-.45,1.72),k),hl=(-.4,-.2,.9)); q=RS.handw(1); drauf(SAG,q+V((.02,-.03,.02)),(0,-1.0,-.2)); SAG.scale=(1.25,)*3; STE.setz(lambda i,z:(q+V((.25+.4*cos(6.3*z[0]),-.1,.35+.4*sin(6.3*z[0]))),.05*abs(sin(t*7+i))) if u>T else None); kamf(t,d,u,(.2,-4.8,1.7),(.15,-3.9,1.7),(.1,0,1.65),37)
def umriss(q):   # Punkt auf dem Lochrand, q 0..1
    a=LZ; b=2*.75; L=2*a+b; s=q*L; return (-.75,s) if s<a else ((-.75+s-a,LZ) if s<a+b else (.75,LZ-(s-a-b)))
def sz_saege(u,p,d,t):
    licht_(1.25); q=cl(u/(d-.15))*.985; drauf(PLT,(0,0,0)); setz(SCHN,[V((umriss(q*i/39)[0],-.1,umriss(q*i/39)[1]+.02)) for i in range(40)]); x,z=umriss(q); w=.16*sin(u*30); hori=LZ<z+.02; drauf(SAG,(x+.0,.0+w,z),(0,0,0)); SAG.scale=(2.1,)*3; SAG.rotation_euler=(.35 if not hori else 1.2,0,-pi/2-.55*(1 if x<.1 else -1)); SPA.setz(lambda i,z_:(V((x+(z_[1]-.5)*.5*((z_[0]+u*2)%1),-.2-.4*z_[2]*((z_[0]+u*2)%1),z-1.3*((z_[0]+u*2)%1)**2)),.04,(u*9+i,i,0)) if z-1.3*((z_[0]+u*2)%1)**2>.02 else None); SON.setz((2.2,8,5.2),.9,t,.5); kamf(t,d,u,(.8,-6.4,1.7),(.4,-5.6,1.6),(-.1,0,1.65),35,wack=.12)
def sz_anzug(u,p,d,t):
    licht_(1.25); f=min(1,(u/.4))**2; b=.06*abs(sin(max(0,u-.4)*18))*exp(-max(0,u-.4)*8); PLT.location=(0,-.05,.02); PLT.rotation_euler=(pi/2*f-b*3 if False else (pi/2)*f-b,0,0); setz(SCHN,[V((0,0,-9))]*40); y=mix(1.0,-2.0,cl((u-.25)/(d-.25))); RS.pose(pos=(0,y,.06),lean=-.03,**{**dict(mund=(.04,.17,1),lid=(.2,.2),braue=(.8,.2)),**LAUF(u,1.7,.3),'hr':(.42,-.3,1.25+.05*sin(u*12)),'hl':(-.38,-.12,.8)},kopf=(-.08,.1*sin(u*5),0)); h=RS.handw(0); drauf(KOF,h+V((0,0,-.55)),(0,0,.1)); STA.setz(lambda i,z:(V(((z[0]-.5)*(2+u),-1.2-z[1]*1.4,.1+.4*z[2])),(.1+.25*z[3])*(1-(u-.35)/1.)) if .35<u<1.35 else None); SON.setz((2.2,8,5.2),.9,t,.8); kamf(t,d,u,(.5,-7.2,1.6),(.2,-6.6,1.6),(0,0,1.7),34,wack=1.*exp(-abs(u-.4)*8))
def sz_tramp(u,p,d,t):
    T=.62; licht_(1.2); x=-9+11*min(u,T)/T*.75 if u<T else -.75+max(0,u-T-.35)*4.2; TRK.setz(x,.5,0,t*(u<T or u>T+.35)); 
    if u<T: RS.pose(pos=(1.0,-1.1,0),rot=-.7,lean=.02,mund=(.05,.16,1),lid=.1,braue=(.9,.1),kopf=(0,0,-.2),hl=(-.55,-.35,1.32+.05*sin(u*12)),hr=(.38,-.1,.8)); q=RS.handw(1); drauf(KOF,q+V((0,0,-.55)),(0,0,-.7))
    else: k=S(T,T+.3,u); a=(1.0,-1.1,0); b=(x-1.25,.45,.42); pos=mix(a,b,k); RS.pose(pos=(pos[0],pos[1],pos[2]+.9*sin(pi*k)*(k<1)),rot=.35,**FROH,hl=(-.5,-.2,1.65),hr=(.5,-.2,1.7+.08*sin(u*16)),fl=(-.13,-.45,.42),fr=(.13,-.45,.42)); drauf(KOF,(x-1.65,.2,.85),(0,0,.4))
    AM.pose(pos=(x-.1,.52,.32),rot=pi/2-.4,mund=(.05,.15,.9),lid=.2,braue=(.6,.1),hl=(-.3,-.42,1.1),hr=(.2,-.45,1.1),fl=(-.13,-.4,.45),fr=(.13,-.4,.45)); STA.setz(lambda i,z:(V((x-2.-z[0]*3.,.4+(z[1]-.5)*1.5,.1+.8*z[2]*z[0])),.15+.3*z[0])); SON.setz((2.6,9,5.4),1.,t,.5); kam((mix(.6,1.0,p),-7.0,1.8),(mix(.2,.9,p*p),0,1.65),34,wack=.1,t=t)
def feier(t): [setattr(g,'location',(x,.7,z+.06*sin(t*2+x))) for g,x,z in BAL]
def sz_feier(u,p,d,t):
    T=wz(18,10)-.1-(t-u); k=S(0,.4,u); TO.pose(pos=(-.55/.62,-.5/.62,.35*huepf(u,2.8)),rot=.5*(1-S(T,T+.1,u)),mund=(.13,.16,1),lid=.05,braue=(1.4,.1),kopf=(-.15,0,0),hl=(-.55,-.2,1.8),hr=(.55,-.2,1.8)); RS.pose(pos=(mix(2.4,.5,k),-.35,0),rot=-.5,lean=.12,**{**FROH,**(LAUF(u,2.6) if k<1 else {}),'hr':(.25,-.5,1.15),'hl':(-.25,-.5,1.15)}); q=(RS.handw(0)+RS.handw(1))/2; drauf(GES,q+V((0,-.05,-.12)),(0,0,-.5)); drauf(KCH,(-1.7,.5,0),(0,0,.2)); feier(t); konf(t,u-T+.3); kamf(t,d,u,(.2,-5.8,1.6),(0,-4.9,1.5),(-.05,0,1.5),36)
def sz_frau(u,p,d,t):
    T=wz(19,5)-(t-u); FA.pose(pos=(-.55,-.2,0),rot=.35,mund=(.02,.09,-.7) if u<T-.3 else (.05*gluck(u)+.02,.08,-.6),lid=(.45,.3),braue=(.1,.9) if int(u*1.7)%2 else (.6,.8),blick=(.75,0),kopf=(0,.06*sin(u*3),.25+.22*sin(u*9)*S(T-.2,T,u)),hl=(.16,-.38,1.02),hr=(-.14,-.4,1.06)); RS.pose(pos=(.75,-.15,0),rot=-.45,mund=rede(u,.8),lid=.05,braue=(1.5,-.3),blick=(-.5,0),kopf=(0,.08*sin(u*7),0),hl=(-.55,-.4,1.2+.12*sin(u*8)),hr=(.55,-.4,1.2+.12*sin(u*8+1)),hrl=(-pi/2-.5,0,0),hrr=(-pi/2-.5,0,0)); schweiss(RS,t,.7); feier(t); kamf(t,d,u,(.2,-5.0,1.6),(.05,-4.0,1.65),(.05,0,1.65),37)
def sz_oops(u,p,d,t):
    T=wz(20,4)-(t-u); k=S(T-.1,T+.12,u); RS.pose(pos=(0,-.4,0),mund=mix((.03,.13,.8),(.12,.11,-.5),k),lid=.1*(1-k),braue=mix((.7,.1),(1.7,-.6),k),blick=(.6*sin(u*3)*(1-k),.6*(1-k)),kopf=(0,.12*(1-k),0),hr=mix((.14,-.38,1.4),(.24,-.3,1.92),k),hl=mix((-.1,-.38,1.),(-.24,-.3,1.92),k)); feier(t); zeig(FZ,True); h=kopfp(RS,.45); FZ.location=h+V((.6,0,.1+.04*sin(u*5))); FZ.scale=(.75*pop(u,.15),)*3; FZ.rotation_euler=(pi/2,.2*sin(u*4),0); kamf(t,d,u,(.1,-4.8,1.65),(.05,-3.5,1.72),(.05,0,1.85),38,wack=.8*exp(-max(0,u-T)*7)*(u>T))
def telefon(f,am_ohr,u,x=0):
    TEL.location=(x,-.15,.94); bpy.context.view_layer.update()
    if am_ohr: h=f.handw(1); HOE.location=h+V((-.03,-.03,.03)); HOE.rotation_euler=(0,.25,-.3); a=h+V((0,0,-.15))
    else: HOE.location=(x,-.15,.94+.26); HOE.rotation_euler=(0,pi/2,0); a=V((x+.2,-.15,1.15))
    b=V((x+.18,-.1,1.0)); setz(KAB,[a.lerp(b,i/23)+V((.025*cos(i*2.2),.025*sin(i*2.2),-.3*sin(pi*i/23)*(1 if am_ohr else 0))) for i in range(24)])
def nacht(): licht_(.45); welt('6a7690',.75)
def sz_kumpel(u,p,d,t):
    nacht(); KU.pose(pos=(-.35,.85,0),rot=.1,mund=(.03,.09,-.9),lid=.2 if not .5<u<.62 else 1,braue=(1.5,-1.),blick=(.3,-.8),kopf=(.18,.05*sin(u*2),0),hl=(-.18,-.45,1.42),hr=(.3,-.55,1.05+.03*huepf(u,4))); telefon(KU,False,u,.25); drauf(UHR,(-1.35,2.25,2.55)); ZG[0].rotation_euler=(0,u*2,0); ZG[1].rotation_euler=(0,u*12,0); UHR.scale=(1.1,)*3; kamf(t,d,u,(.2,-4.9,1.8),(.05,-3.9,1.75),(0,0,1.6),36)
def sz_anruf(u,p,d,t):
    nacht(); T=wz(21,4)-(t-u); k=u>T-.25; KU.pose(pos=(-.35,.85,0),rot=.05,**({**ANGST,'mund':(.08+.08*gluck(u*1.2),.13,-.5)} if k else {**ANGST}),blick=(.3*sin(u*9),0),kopf=(0,.06*sin(u*20),0),hl=(-.55,-.35,1.55+.08*sin(u*17)) if k else (-.3,-.35,1.75),hr=(.36,-.22,1.6) if k else (.3,-.35,1.75)); telefon(KU,k,u,.25); schweiss(KU,t,1.2); drauf(UHR,(-1.35,2.25,2.55)); UHR.scale=(1.1,)*3; kamf(t,d,u,(.2,-4.6,1.7),(.0,-3.5,1.75),(0,0,1.65),37,wack=.15)
def sz_zeitung(u,p,d,t):
    T=wz(21,10)-(t-u); k=S(0,.42,u); drauf(ZTG,(0,mix(-1.6,-1.2,k)+S(T,T+.35,u)*.0,mix(1.75,1.95,k)),(.0,(1-k)*4*pi,0)); s=mix(.05,.95,k)*(1+.1*exp(-max(0,u-.42)*8)*(u>.42)); ZTG.scale=(s,)*3; jubel(t,1.); WHI.setz(lambda i,z:(V(((-1,1)[i%2]*(1.3+1.6*z[0]),.2+1.6*z[1],1.4+.6*z[2])),.16*(1-((t*2.6+z[3])%1)*4)) if ((t*2.6+z[3])%1)<.25 else None); konf(t,u-T); kamf(t,d,u,(0,-6.9,1.95),(0,-6.1,1.95),(0,0,1.9),35,wack=.9*exp(-max(0,u-.42)*8)*(u>.42))
def sz_rechnung(u,p,d,t):
    T=wz(22,6)-.05-(t-u); v=u-T; AM.pose(pos=(-.95,.1,0),rot=.5,**({**dict(mund=rede(u,-.3),lid=.1,braue=(-.3,.9))} if v<0 else ANGST),blick=(.4,0),hr=(.5,-.35,1.42),hl=(-.38,-.2,.95)); q=AM.handw(1); drauf(REC,(-.08,-.75,1.3),(0,.03*sin(u*4),0)); REC.scale=(.98,)*3; OFF.location=(0,-.03-1.5*(1-S(-.12,0,v)),-.02); OFF.rotation_euler=(0,-.28,0); OFF.scale=(1.05+1.3*(1-S(-.12,0,v)),)*3; zeig(OFF,v>-.12); RS.pose(pos=(1.0,.1,0),rot=-.35,mund=(.05,.16,1),lid=(.3,.3) if v<0 else (.1,1),braue=(1.2,.0),kopf=(0,.18*sin(u*3),0),hl=(-.55,-.35,1.22+.06*huepf(u,2)),hr=(.55,-.35,1.22+.06*huepf(u,2)),hrl=(-pi/2-.5,0,0),hrr=(-pi/2-.5,0,0),bob=.03*huepf(u,2)); kamf(t,d,u,(.1,-6.0,1.7),(.0,-5.0,1.6),(0,0,1.6),36,wack=1.3*exp(-max(0,v)*8)*(v>0))
def sz_frage(u,p,d,t):
    KI.setz((.35,.35,0),(0,0,0),1.95+.05*sin(u*3),False); lampe(4); RE.pose(pos=(-1.15,-.35,0),rot=.35,lean=.05,mund=rede(u),lid=(.1,.1) if not .9<u<1.02 else 1,braue=(1.,.2),kopf=(0,.08*sin(u*5),0),hr=(.62,-.35,1.3+.05*sin(u*9)),hl=(-.38,-.2,.9),hrr=(-pi/2-.3,0,.6)); zeig(FZ,True); FZ.location=(.35,.1,1.0+.05*sin(u*4)); FZ.scale=(1.35*pop(u,.25),)*3; FZ.rotation_euler=(pi/2,.18*sin(u*4),0); kamf(t,d,u,(.2,-5.8,1.75),(.1,-5.0,1.65),(-.1,0,1.55),36)
def sz_folgen2(u,p,d,t):
    k=S(.05,.35,u); KI.setz((0,.45,0),(0,.02*sin(u*7),0),1.95,True); [setattr(o,'hide_render',False) for o in KI.text]
    RS.w.parent=KI.w; RS.pose(pos=(0,-.05,1.02+.05*huepf(u,2)),mund=rede(u),lid=(.12,.12) if not .9<u<1.1 else (.12,1),braue=(.9,.2),kopf=(0,.08*sin(u*3.5),0),hr=mix((.4,-.4,1.3),(.18,-.68,1.32+.03*sin(u*14)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.52,-.45,1.0),fl=(-.13,0,.2),fr=(.13,0,.2)); KU.pose(pos=(-1.5,.1,.05*huepf(u+.3,2.)),rot=.35,**{**FROH,'mund':rede(u+.3)},hl=(-.5,-.2,1.7+.06*sin(u*13)),hr=(.4,-.35,1.1)); TO.pose(pos=(1.4/.62,-.25/.62,.08*huepf(u+.5,2.4)),rot=-.3,mund=(.12,.16,1),lid=.05,braue=(1.2,.1),hl=(-.5,-.2,1.7),hr=(.5,-.2,1.7+.08*sin(u*15))); konf(t); SON.setz((-2.1,9,5.6),1.,t,.7); kamf(t,d,u,(0,-6.4,1.8),(0,-5.8,1.8),(0,0,1.75),36)
OZ='oz strasse '; LO='fLON '
BES=dict(hook='fLON KI RE SP',flug='WK FL KI RE',ruhm='oz tep volk RS',london='stadt BOX RE SPE KO_',heim='oz strasse KG SO RE',dieb='stadt BOX DI RE GB',tochter='garten party KC TO',gruebel=LO+'F2 RE KO_ FZ',band='halle BA RE LA',bauen='halle KI KU RE HM',farbe='halle KI KU PN',deckel='halle KI RE KU',nebel=LO+'FL KI AM',fest=LO+'KI RE UH TX',abflug=LO+'FL WK',raus='rumpf KI RE',muss='rumpf KI RE',dose_='rumpf KI RE DS',stehen='rumpf KI DS RE',paris='fPAR KI DS P1 P2',angst='fPAR KI DS RE P1 P2',streich='fPAR P1 P2 DS',folgen1='rumpf KI RE',bombay='fBOM SO KI TX FL',kopf='fBOM KI RE',heiss='fBOM SO KI RE',auszieh='fBOM KI RO KL',landung='oz fOZ FL TX KG',lauscht='halle KI RO',werkzeug='halle KI RS SG',saege='oz wand PL SG SO',anzug='oz wand PL RS KO_ SO',tramp='oz strasse TR RS AM KO_ SO KG',feier='garten party KC TO RS GE',frau='garten party FA RS',oops='garten party RS FZ',kumpel='stube TI TE KU UH',anruf='stube TI TE KU UH',zeitung='oz volk ZT',rechnung='oz fOZ AM RS RG',frage='halle KI RE FZ',folgen2='oz KI RS KU TO SO')
def bild(t):
    s=[x for x in SCH if x['t']<=t+1e-6][-1]; an=set(BES[s['n']].split())|{'immer','sonne_'}
    for n,c in KUL.items(): c.hide_render=c.hide_viewport=n not in an
    for f in ALLE: f.w.parent=None
    [q.setz(None) for q in(RAU,STA,NEB,KON,KO2,SW,STE,SPA,WHI)]; zeig(FZ,False); [setattr(o,'hide_render',True) for o in(T24,T63,T4)]; [setattr(o,'scale',(1,)*3) for o in KI.text]; [setattr(o,'hide_render',False) for o in KI.text+list(KI.pfeil.children)+list(AK.children)]; lampe(0); TL.data.color=lin('ffd9a0')[:3]; sd.color=lin('ffe2b0')[:3]; PAK[4].scale=(1,)*3; KI.w.scale=(1,)*3
    licht_(1.2); welt('8cc4ee',1.); u=t-s['t']; d=s['e']-s['t']; globals()['sz_'+s['n']](u,u/d,d,t)
if __name__=='__main__':
    a=sys.argv; os.makedirs('roh/f',exist_ok=True)
    if a[1]=='plan': json.dump(dict(D=D,SCH=SCH,W=W),open('roh/plan.json','w')); print(D); [print(s['n'],round(s['t'],2),round(s['e']-s['t'],2)) for s in SCH]
    else:
        for c in KUL.values(): c.hide_render=c.hide_viewport=False   # alles einmal sichtbar auswerten, sonst fehlt beim ersten Auftritt die Handgröße
        bpy.context.view_layer.update(); bpy.context.view_layer.update()
        sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('KERNE',4))
        if a[1]=='probe':   # probe <teil/teile> <szenen> <anteile...>
            i,n=map(int,a[2].split('/')); L=[(s['t']+(s['e']-s['t'])*float(q),f"roh/p_{k:02d}_{s['n']}_{q}.jpg") for k,s in enumerate(SCH) for q in a[4:] if a[3] in('alle',) or s['n'] in a[3].split(',')][i::n]; sc.render.resolution_percentage=int(os.environ.get('PROZ',40))
        elif a[1]=='bilder': i,n=map(int,a[2].split('/')); sc.render.resolution_percentage=80; L=[(int((s['t']+(s['e']-s['t'])*float(q))*F)/F,f"roh/f/{int((s['t']+(s['e']-s['t'])*float(q))*F):05d}.jpg") for s in SCH for q in a[4:] if a[3]=='alle' or s['n'] in a[3].split(',')][i::n]   # einzelne Filmbilder in voller Güte
        else: sc.render.resolution_percentage=int(os.environ.get('PROZ',80)); i,n=map(int,a[2].split('/')); N=int(D*F); L=[(k/F,f'roh/f/{k:05d}.jpg') for k in range(N)]; L=[x for x in L if not os.path.exists(x[1])]; L=L[len(L)*i//n:len(L)*(i+1)//n]
        if os.environ.get('TROCKEN'): [bild(t) for t,f in L[::3]]; print('trocken ok',len(L[::3])); sys.exit()   # nur auf Fehler prüfen, ohne zu rechnen
        for t,f in L:
            z0=time.time(); bild(t); sc.render.filepath=os.path.abspath(f)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(f+'.tmp.jpg',f); print('B',f,round(time.time()-z0,1),flush=True)
