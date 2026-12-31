import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine')); from requisiten import *; import szene3d as Z
EIN=[((1,0),'ueberhol'),((1,4),'fast'),((2,0),'roentgen'),((3,0),'start'),((3,6),'sonne'),((4,0),'hitze'),((5,0),'staub'),((5,4),'husten'),((5,9),'umfall'),((6,0),'krampf'),((6,4),'idee'),((7,0),'einsteig'),((7,5),'peng'),((8,0),'panne'),((8,2),'weiter'),((8,6),'erster'),((9,0),'jubel'),((9,2),'auf'),((9,6),'witz'),((10,0),'folgen1'),((11,0),'felix'),((11,6),'apfel'),((12,0),'frisst'),((12,2),'bauch'),((12,4),'schlaf'),((13,0),'vierter'),((13,4),'wiedas'),((14,0),'umkipp'),((15,0),'sieger'),((15,4),'bettel'),((16,0),'nein'),((16,4),'geheim'),((17,0),'zutaten'),((17,5),'ratte'),((18,0),'hallu'),((18,2),'getragen'),((18,7),'gold'),((19,0),'undfred'),((19,2),'boston'),((19,8),'zufuss'),((20,0),'drei'),((20,8),'folgen2')]
start(); sc=Z.sc; D,SCH,W=schnitt(EIN); F=24; wz=lambda s,w:W[s-1][w][1]
# ---------- Figuren
def fig(n,**k): kulisse(n); return Figur(**k)
FR=fig('FR',haut='f0b48e',mantel='c8392f',hose='f1ead8',haar='6a3f1e',hut='haar',schuh='3a2416',sport=31,nase=1.05)                       # Fred
GA=fig('GA',haut='d99c72',mantel='e0a52c',hose='3b4a6b',haar='20160f',hut='haar',bart='schwarz',schuh='2a1c14',sport=7)                      # Garcia
FX=fig('FX',haut='c98a5e',mantel='3f8a4c',hose='efe6cf',haar='20160f',hut='kappe',hutf='7a4a2a',bart='schwarz',schuh='1c1512',sport=3,nase=1.1)  # Felix
HI=fig('HI',haut='efb896',mantel='3c6fc0',hose='f1ead8',haar='caa04a',hut='haar',schuh='3a2416',sport=20,nase=.95); KH=Skelett(HI)            # Hicks
B1=fig('B1',haut='eab08c',mantel='3a3f4c',hose='2b2e38',hut='melone',hutf='231f1e',bart='8a5a2c',haar='8a5a2c',krawatte='a8352c',bauch=1.25,nase=1.2)
B2=fig('B2',haut='f0bf9c',mantel='6b5138',hose='3b3026',hut='fedora',hutf='8a6f4c',haar='b9b4ab',krawatte='2f5a4a',bauch=.95,nase=1.4,bart='b9b4ab')
kulisse('immer'); RAU=Teile(30,rauch('4a4644',.6)); STA=Teile(64,rauch('d0a566',.75)); KON=Teile(70,mat('ffd24a',.3,metall=.3,licht=.4),kasten((1,.2,1.5),mat('ffd24a',.3,metall=.3,licht=.4),rund=0)); KO2=Teile(50,mat('e8433a',.4,licht=.3),kasten((1,.2,1.5),mat('e8433a',.4,licht=.3),rund=0)); SW=Teile(40,mat('9fdcff',.05,alpha=.85,licht=.3)); STE=Teile(10,mat('ffe14a',licht=4)); GRA=Teile(40,mat('8a6a42',1)); FLA=Feuer(30)
kulisse('SO'); SON=Sonne()
# ---------- LAND
kulisse('land'); r=random.Random(3); nx,ny=60,40; GRS=mat('8c9a3f',.95,noise=.28,skal=5)
mesh([(-40+80*i/nx,-9+42*j/ny,max(0,(-9+42*j/ny)-5)*.05+.12*sin(i*.9+j*.5)*cl((-9+42*j/ny-4)/4)) for j in range(ny+1) for i in range(nx+1)],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],GRS)
ST_=mat('6b4a2c',.9,noise=.3); LG=[mat(c,.9,noise=.35,skal=6) for c in('5d8a38','6f9a3c','4d7a34')]
def laubbaum(m):
    g=leer(); g.location=(0,0,-60); rohr([(0,0,0),(.05,0,.7),(0,0,1.4)],[.16,.12,.1],ST_,g); [kugel(q,m,g,p,n=14) for q,p in((.75,(0,0,2.0)),(.55,(.55,.1,1.7)),(.55,(-.55,0,1.75)),(.5,(.2,-.2,2.5)))]; return g
UR=[laubbaum(m) for m in LG]
for i in range(40): y=r.uniform(7,18); klonp(r.choice(UR),(-26+i*1.3+r.uniform(-.4,.4),y,(y-5)*.05-.05),r.uniform(0,6),r.uniform(.9,1.5))
for x,y,z,a,b in((-22,46,-2,20,9),(4,52,-3,24,12),(28,46,-2,20,10),(-6,40,-3,15,6.5),(16,40,-3,14,6)): kugel((a,5,b),mat('8fa8a0' if y>44 else 'a5a860',1,noise=.08,skal=.3),None,(x,y,z))
ga=mesh([(-.03,0,0),(.03,0,0),(.0,-.04,.2)],[(0,1,2)],mat('b8a84a',.9),None,False); ga.location=(0,0,-9)
for i in range(380): klon(ga,(r.uniform(-9,9),r.uniform(2.2,5.5),.02),(r.uniform(-.4,.2),0,r.uniform(-1,1)),r.uniform(.7,1.5))
sd=bpy.data.lights.new('sonne','SUN'); sd.angle=.1; sd.color=lin('ffe2b0')[:3]; SOL=neu('sonne',sd); SOL.rotation_euler=V((.45,.75,-.8)).to_track_quat('-Z','Y').to_euler(); FU=licht('AREA',(3.5,-6,4),(0,0,1),300,'dfe6ff',3)
kulisse('weg'); flaeche((-40,-3.6,.03),(40,-3.6,.03),(40,1.7,.03),(-40,1.7,.03),mat('c39a60',.95,noise=.22,skal=3)); [rohr([(-40+4*i,y+.05*sin(i*1.7+y),.035) for i in range(21)],.05,mat('a37c48',1,noise=.2),None) for y in(-1.5,-.3,.75)]; [kugel((r.uniform(.03,.1),)*3,mat('a89272',.95,noise=.2),None,(r.uniform(-12,12),r.choice((r.uniform(-3.6,-2),r.uniform(1.3,2))),.04),n=8) for _ in range(90)]
[(rohr([(x,2.6,0),(x,2.6,.8)],.05,ST_),rohr([(x,2.6,.65),(x+2.2,2.6,.65)],.035,ST_),rohr([(x,2.6,.35),(x+2.2,2.6,.35)],.035,ST_)) for x in [-22+2.2*i for i in range(20)]]
# ---------- STADION: Aschenbahn auf die Kamera zu, Tribünen, Tor
kulisse('stadion'); flaeche((-2.1,-8,.03),(2.1,-8,.03),(2.1,16,.03),(-2.1,16,.03),mat('b5613a',.95,noise=.2,skal=4)); [kasten((.06,24,.01),mat('f4efe2',.8),None,(x,4,.035),0) for x in(-1.9,-.65,.65,1.9)]
HO=mat('8a5a34',.7,noise=.25,skal=8); HD=mat('5a3a22',.7,noise=.25,skal=8); WE=mat('f4efe2',.7,noise=.05)
kulisse('volk'); VK=[puppe('4a6fa5',hut='stroh',arme=True),puppe('d8d0c0',hut='dutt',haar='6a3f1e',hose='d8d0c0',arme=True),puppe('7a3a3a',hut='melone',haut='d99c72',arme=True),puppe('d98a9a',hut='dutt',haar='c08a3a',hose='d98a9a',arme=True),puppe('5a7a4a',hut='stroh',haut='a86e48',arme=True)]; [setattr(g,'location',(0,0,-60)) for g in VK]; VO=[]
for sg in(-1,1):
    for z in range(4):
        for i in range(5): a=.55*sg; b=(i-2)*.68+.2*(z%2); c=1.0*z; x,y=sg*3.35+b*cos(a)+c*sin(a)*1.0,3.6-b*sin(a)*-1*-1+c*cos(a); VO.append((klonp(r.choice(VK),(x,y,.25+.5*z),-a*.6),x,y,.25+.5*z,r.random()))
AKT[0]=KUL['stadion']
for sg in(-1,1):
    for z in range(4): a=.55*sg; o=kasten((3.7,1.0,.5*z+.28),HO,None,(sg*3.35+z*sin(a),3.6+z*cos(a),(.5*z+.28)/2),.02,(0,0,-a))
WI=[mat(c,.7) for c in('d63a2a','f4efe2','3c6fc0','ffd24a')]
def wimpel(a,b,n=14):
    P=[V(a).lerp(V(b),i/n)+V((0,0,-1.4*(i/n)*(1-i/n))) for i in range(n+1)]; rohr(P,.012,WE); [mesh([P[i]+V((-.12,0,0)),P[i]+V((.12,0,0)),P[i]+V((0,0,-.3))],[(0,1,2)],WI[i%4],None,False) for i in range(1,n)]
wimpel((-5,2.8,4.6),(5,2.8,4.6)); wimpel((-5,5.4,5.4),(5,5.4,5.4))
kulisse('tor'); [rohr([(x,0,0),(x,0,3.1)],.09,WE) for x in(-1.5,1.5)]; [rohr([(x,0,z),(x,0,z+.3)],.095,WI[0]) for x in(-1.5,1.5) for z in(.3,.9,1.5,2.1)]; kasten((3.5,.12,.75),WE,None,(0,0,3.2),.04); kasten((3.36,.13,.6),mat('c8392f',.6),None,(0,0,3.2),.02)
for n,s_,g in(('tZ','ZIEL',.52),('tS','ST. LOUIS 1904',.33),('tB','BOSTON 1905',.4)): kulisse(n); text(s_,g,mat('ffffff',.6,licht=.3),None,(0,-.08,3.2),tief=.012)
kulisse('ZB'); ZIB=[rohr([(0,0,0)]*7,.035,mat('ffffff',.6,licht=.3)) for _ in(0,1)]
def band(v=None,z=1.12,y=-.05):   # v: Zeit seit dem Riss
    for sg,o in zip((-1,1),ZIB):
        if v is None: P=[V((sg*1.45*(1-i/6),y,z-.03*sin(pi*i/12))) for i in range(7)]
        else: q=min(1,v*2.2); P=[V((sg*(1.45*(1-i/6)+.25*q*i/6),y-1.1*q*(i/6)**1.2*(1-.4*q),z-(.95*q*q)*(i/6)+.1*sin(v*16+i)*(i/6))) for i in range(7)]
        setz(o,P)
# ---------- Autos und Requisiten
kulisse('OT'); OT=Oldtimer(); RADL=OT.rad
kulisse('PO'); [kasten(g,mat(c,.4),None,p,.03) for g,c,p in(((1.1,.9,.6),'c9a24a',(0,0,.3)),((1.05,.9,.4),'9aa3ad',(-1.08,0,.2)),((1.05,.9,.26),'a5673a',(1.08,0,.13)))]; [text(s_,.32,mat('3a2416'),None,(x,-.46,z)) for s_,x,z in(('1',0,.32),('2',-1.08,.21),('3',1.08,.13))]
GP=mat('ffd24a',.15,metall=.9,licht=.15); kulisse('ME'); MED=leer(); o=dreh([(0,-.025),(.15,-.03),(.17,-.015),(.17,.015),(.15,.03),(0,.025)],GP,MED,36); o.rotation_euler=(pi/2,0,0); text('1',.19,mat('8a5a10',.4),MED,(0,-.035,0),tief=.008); BDL=[rohr([(0,0,0)]*6,.024,mat('d63a2a' if i else '3c6fc0',.7)) for i in(0,1)]
def medaille(f=None,frei=None,s=1.):
    MED.scale=(s,)*3
    if f: bpy.context.view_layer.update(); M_=f.k.matrix_world; q=M_@V((0,-.37,.82)); drauf(MED,q); [setz(o,[M_@V(p) for p in((sg*.12,-.05,1.36),(sg*.15,-.17,1.27),(sg*.14,-.27,1.15),(sg*.09,-.34,1.02),(sg*.03,-.375,.92),(0,-.38,.9))]) for sg,o in zip((-1,1),BDL)]
    else: q,o_=frei; drauf(MED,q); [setz(o,bogen(V(o_)+V((sg*.03,0,0)),(V(o_)+V(q))/2+V((sg*.12,0,0)),V(q)+V((0,0,.16*s)),6)) for sg,o in zip((-1,1),BDL)]
kulisse('KZ'); KRZ=leer(); GB=mat('4f8a3a',.6); [(lambda o,a:(setattr(o,'location',(.33*cos(a),.31*sin(a),.02*(-1)**i)),setattr(o,'rotation_euler',(0,.5*(-1)**i,a+pi/2))))(kugel((.1,.03,.045),GB,KRZ,n=10),2*pi*i/20) for i in range(20)]; rohr([(.33*cos(2*pi*i/24),.31*sin(2*pi*i/24),0) for i in range(25)],.02,GB,KRZ)
kulisse('FZ'); FZ=text('?',.85,mat('1fc436',.6,licht=.9),None,(0,0,0),tief=.05); FZ.data.offset=.022; FZL=licht('POINT',(0,0,0),(0,0,0),0,'6bff5a',.2)
kulisse('PI'); PIS=leer(); kasten((.05,.3,.06),mat('30343a',.25,metall=.8),PIS,(0,-.12,.06),.015); kasten((.045,.09,.17),HD,PIS,(0,.03,-.03),.02)
kulisse('TH'); THM=leer(); kasten((.62,.08,2.0),WE,THM,(0,0,0),.12); rohr([(0,-.05,-.7),(0,-.05,.42)],.07,mat('d8dde2',.2),THM); kugel(.15,mat('e8332a',.2,licht=.8),THM,(0,-.07,-.72)); THS=rohr([(0,0,0),(0,0,1)],.05,mat('e8332a',.2,licht=.8),THM); [kasten((.1,.02,.02),mat('2a2a30'),THM,(-.18,-.05,-.4+.2*i),0) for i in range(7)]; THT=text('32°',.27,mat('b81f18',.5,licht=.4),THM,(.03,-.13,.66),tief=.02)
kulisse('LA'); LAM=leer(); kugel((.17,.17,.18),mat('ffe680',.1,licht=7),LAM,(0,0,.1)); dreh([(.08,-.18),(.085,-.04)],mat('b8bcc2',.25,metall=.9),LAM,16); [rohr([(.24*cos(a),0,.1+.24*sin(a)),(.36*cos(a),0,.1+.36*sin(a))],.018,mat('ffe14a',licht=5),LAM) for a in [pi*i/5-.0 for i in range(6)]]
kulisse('TS'); TAS=leer(); kasten((.42,.2,.28),mat('f4f1ea',.6),TAS,(0,0,0),.05); [kasten(g,mat('d6241c',.5),TAS,(0,-.105,0),0) for g in((.18,.012,.06),(.06,.012,.18))]; rohr([(-.1,0,.13),(-.07,0,.22),(.07,0,.22),(.1,0,.13)],.018,HD,TAS)
kulisse('BM'); BAU=leer(); BAU.location=(.75,.9,0); rohr([(0,0,0),(.06,0,.8),(0,0,1.7)],[.26,.19,.16],ST_,BAU); rohr([(0,0,1.3),(-.5,-.1,1.9)],[.1,.07],ST_,BAU); [kugel(q,LG[i%3],BAU,p,n=20) for i,(q,p) in enumerate(((1.05,(0,.1,2.75)),(.75,(-.85,0,2.35)),(.75,(.85,.05,2.4)),(.7,(-.3,-.35,3.3)),(.6,(.5,-.35,2.95))))]; [setattr(apfel(BAU),'location',p) for p in((-1.0,-.72,2.3),(-.55,-.72,2.7),(-.1,-.95,2.55),(.35,-.95,2.75),(.85,-.7,2.25),(-.35,-1.0,3.2),(.2,-.9,3.15),(-1.3,-.55,2.55),(.1,-.92,2.15),(-.7,-.7,2.05))]
[setattr(apfel(),'location',p) for p in((.1,-.1,.08),(.35,-.3,.08),(1.3,-.2,.08),(1.1,.1,.08),(-.2,.2,.08))]
kulisse('AP'); APF=apfel(); APF.scale=(1.35,)*3; AP2=Teile(9,mat('e9dcae',.6),dreh(weich([(0,.8),(.5,.7),(.2,0),(.5,-.7),(0,-.8)]),mat('e9dcae',.6),None,12)); KRU=Teile(26,mat('f4ecc4',.7)); ZZZ=[text('Z',.3+.1*i,mat('ffffff',.6,licht=1.2),None,(0,0,0),tief=.02) for i in range(3)]
kulisse('HF'); HAUF=[(apfel(),r.uniform(-.2,.2),r.uniform(-.12,.12),z) for z in(.0,.0,.0,.0,.1,.1,.18)]
kulisse('KB'); K4=leer(); kasten((.62,.5,.3),mat('b98a52',.7,noise=.25,skal=8),K4,(0,0,.15),.02); text('4',.26,mat('3a2416'),K4,(0,-.26,.15))
kulisse('GL'); GLA=Glas('6fc4f2',.35); GLA.w.scale=(1.5,)*3
def giftflasche(par=None):
    g=leer(par); m=mat('6b3a14',.12,licht=.05); dreh(weich([(0,0),(.15,0),(.16,.03),(.16,.36),(.13,.44),(.055,.5),(.055,.6)],4),m,g,30); dreh([(0,.7),(.062,.7),(.062,.58)],mat('1b1b1f',.5),g,20); return g
kulisse('GF'); GIF=giftflasche(); ETK=leer(GIF); kasten((.25,.03,.29),mat('f4e9c4',.8),ETK,(0,-.158,.2),.008); totenkopf(ETK,(0,-.18,.255),1.05,'1b1b1f'); text('STRYCHNIN',.043,mat('a81414',.6),ETK,(0,-.18,.088),tief=.003); ETF=leer(GIF); kasten((.25,.03,.29),mat('2a2a30',.8),ETF,(0,-.16,.2),.008); text('?',.24,mat('ffd24a',.5,licht=1.),ETF,(0,-.18,.2),tief=.006)
kulisse('TI'); kasten((2.1,.9,.09),HO,None,(0,0,.86),.02); [kasten((.1,.1,.82),HD,None,(x,y,.41),.01) for x in(-.95,.95) for y in(-.35,.35)]; EI=leer(); kugel((.15,.15,.2),mat('f7e8cf',.5),EI,(0,0,.19)); dreh(weich([(.0,0),(.09,.0),(.05,.06),(.12,.13)]),mat('f4f4f0',.3),EI,24); BRY=leer(); g=flasche('a8561c',BRY); g.scale=(2.1,)*3; text('BRANDY',.055,mat('5a1a10'),BRY,(0,-.142,.25),tief=.003)
kulisse('RT'); RAT=Ratte(); kulisse('R2'); RAS=[Ratte() for _ in range(4)]
kulisse('DO'); DOL=[(lambda g,i:(g,-1.45+.415*(i%8),-.2+.75*(i//8)))(leer(),i) for i in range(32)]; DV=[puppe(c,haut=h,haar=a) for c,h,a in(('c8392f','f0b48e','6a3f1e'),('3c6fc0','a86e48','20160f'),('f4efe2','e3a27e','caa04a'),('3f8a4c','d99c72','20160f'),('e0a52c','efb896','8a5a2c'))]; [setattr(g,'location',(0,0,-60)) for g in DV]
for i,(g,x,y) in enumerate(DOL): k=klonp(DV[(i*7+i//8)%5],(0,0,0),0,.62); k.parent=g
kulisse('FE_'); FEL=[(klonp(DV[(i*3)%5],(0,0,0)),) for i in range(7)]
kulisse('ZA'); ZT=[text(str(n),.8,mat('d8281e',.4,licht=.35),None,(0,.2,2.75),tief=.06) for n in range(32,13,-1)]
# =================== Helfer
def drauf(o,p,rot=(0,0,0),an=True): o.location=p; o.rotation_euler=rot; zeig(o,an)
def gluck(t): return .5+.5*sin(t*13)
def kopfp(f,z=.36): bpy.context.view_layer.update(); return f.kopf.matrix_world@V((0,0,z))
def rq(p,v,c=None,gr=1.,h=1.1,br=.35,n=1.): (c or RAU).setz(lambda i,z:(V(p)+V(((z[1]-.5)*br+.12*sin(v*2+i),(z[2]-.5)*br,((z[0]+v*.7)%1)*h)),gr*(.05+.17*((z[0]+v*.7)%1))) if ((z[0]+v*.7)>=1 or v>1) and z[5]<n else None)
def licht_(tag=1.,f=1.): sd.energy=3.6*tag; FU.data.energy=380*f*mix(1,tag,.4 if tag>.1 else 1)
def kamf(t,d,u,a,b,z,l,wack=0,zb=None,roll=0): k=S(0,d,u); kam(mix(a,b,k),mix(z,zb or z,k),l,wack=wack,t=t,roll=roll)
LAUF=lambda u,f=2.2,w=.36:lauf(u,f,w)
ANGST=dict(mund=(.13,.13,-.7),lid=0,braue=(1.6,-.5)); BAFF=dict(mund=(.035,.07,-.1),lid=(.12,.12),blick=(0,0)); MATT=dict(mund=(.1,.11,-.3),lid=.45,braue=(.9,-.7)); FROH=dict(mund=(.09,.16,1),lid=.12,braue=(.9,.1)); FRECH=dict(mund=(.03,.15,1),lid=(.35,.2),braue=(.1,.6))
def rede(u,d=1.): return (.03+.1*gluck(u*.8),.15,d)
def schweiss(f,t,n=1.): h=kopfp(f,.1); SW.setz(lambda i,z:(h+V(((.3+.35*((z[0]+t*1.3)%1))*cos(6.3*z[1]),-.12+(.3+.35*((z[0]+t*1.3)%1))*sin(6.3*z[1])*.7,.2-.9*((z[0]+t*1.3)%1)**2)),.024) if z[4]<n*.55 else None)
def jubelvolk(t,an=1.): [setattr(g,'location',(x,y,z+an*.16*huepf(t+q*2,2.2+q*.8))) for g,x,y,z,q in VO]
def staubw(x0,x1,y,h,g,t,n=1.): STA.setz(lambda i,z:(V((mix(x0,x1,z[0])+.15*sin(t*2+i),y+(z[1]-.5)*1.3,(z[2]*h)*(.6+.4*sin(t*1.3+i)**2)+.1)),g*(.55+.7*z[3])) if z[4]<n else None)
def sitz(f,x,y,rot,t,hoch=False,**k): f.pose(**{**dict(pos=(x-.3,y,.3+.02*sin(t*34)),rot=rot,lean=-.12 if hoch else 0,fl=(-.12,-.62,.86) if hoch else (-.13,-.5,.44),fr=(.13,-.68,.9) if hoch else (.13,-.5,.44)),**k})
def fahrer(x,t,**k): sitz(B1,x,.34,pi/2-.45,t,**{**dict(hl=(-.3,-.52,1.12),hr=(.1,-.56,1.12),mund=(.04,.12,.8),lid=.2,braue=(.4,0)),**k})
def konf(t,u=9,y=-.8): [T.setz(lambda i,z:(V(((z[0]-.5)*3.8+.12*sin(t*3+i),y+z[1]*2.2,4.4-((z[2]+t*.45)%1)*4.4)),.03,(t*4+i,t*3+i,i)) if u>z[3]*.4 else None) for T in(KON,KO2)]
# =================== Spielszenen
def sz_ueberhol(u,p,d,t):
    x=-1.2+u*3.6; OT.setz(x,0,0,t); fahrer(x,t); sitz(FR,x,-.36,pi/2-.85,t,True,mund=(.05+.06*gluck(u*.7),.16,1),lid=(.3,.15),braue=(.6,.2),kopf=(-.05,.08*sin(u*5),0),hl=(-.32,.08,1.6),hr=(.42,-.3,1.72+.1*sin(u*16)))
    a=x+1.15-1.7*u; HI.pose(pos=(a,1.55,0),rot=pi/2-.6,lean=.22,**{**MATT,**LAUF(u,2.4)}); GA.pose(pos=(a-1.35,1.75,0),rot=pi/2-.6,lean=.22,**{**MATT,**LAUF(u+.2,2.3)}); schweiss(HI,t)
    RAU.setz(None); STA.setz(lambda i,z:(V((x-1.6-z[0]*2.6,(z[1]-.5)*1.4,.15+z[2]*.8*z[0])),.12+.25*z[0]) if i<34 else None); kam((x+mix(1.5,.75,p),mix(-6.0,-5.1,p),1.75),(x+.05,0,1.55),34,wack=.12,t=t)
def sz_fast(u,p,d,t):
    T=wz(1,7)-(t-u); k=S(T-.12,T+.12,u); h=huepf(u,2.6)*(1-k); FR.pose(pos=(0,0,.6+.16*h),mund=(.12,.16,1) if k<.5 else (.07,.1,-.8),lid=0,braue=(1.5,.1) if k<.5 else (1.3,-.8),blick=(0,.9),kopf=(-.18,0,0),hl=(-.22,-.32,1.72-.1*k),hr=(.22,-.32,1.72+.12*k+.05*sin(u*14)),fl=(-.14,0,0),fr=(.14,0,0)); q=V((.1*sin(u*5),-.55,2.78+.95*k)); medaille(None,(q,(0,-.4,6)),1.25)
    jubelvolk(t); kamf(t,d,u,(.25,-5.2,1.9),(.0,-4.4,2.0),(0,0,2.05),36,wack=.25*k)
def sz_roentgen(u,p,d,t):
    T=wz(2,6)-.05; v=t-T; ro=v>0; HI.pose(pos=(0,0,0),mund=rede(u) if not ro else (.05,.14,.8),lid=(.12,.12) if not .6<u<.74 else 1,braue=(.7,.1),kopf=(0,.06*sin(u*4),0),hr=(.5,-.3,1.62+.08*sin(u*12)),hl=(-.42,-.2,1.0)); medaille(HI); zeig(FZ,ro); FZL.data.energy=0
    if ro:
        welt('02040a',.25); licht_(.04); KH.an(True); g=min(1,v/.18); g=g*(1+.12*sin(v*9)); FZ.location=(0,-.5,.98); FZ.scale=(g,)*3; FZ.rotation_euler=(pi/2,.12*sin(v*4),0); FZL.location=(0,-.3,.6); FZL.data.energy=22; [zeig(o,False) for o in [MED]+BDL]
        KUL['volk'].hide_render=KUL['stadion'].hide_render=True
    jubelvolk(t); kamf(t,d,u,(.2,-5.2,1.6),(0,-3.6,1.45),(0,0,1.62),36,wack=1.2*exp(-v*7) if ro else 0,zb=(0,0,1.38))
def feld(t,y,v,an=True):
    for i,(g,) in enumerate(FEL): zeig(g,an); g.location=((-1.35,-.45,.45,1.35,-.95,0,.95)[i],y+.9+(.9 if i>3 else 0),.12*huepf(t+i*.13,3.)*v); g.rotation_euler=(.12*v,.08*sin(t*9+i)*v,0)
def sz_start(u,p,d,t):
    T=wz(3,3)-.08-(t-u); v=max(0,u-T); y=.9-v*2.1; g=v>0
    for f,x,q in((FR,-.78,0),(HI,-.08,.2),(GA,.6,.45)): f.pose(pos=(x,y+(.35 if f is HI else 0),0),lean=.22,**({**dict(mund=(.03,.12,.3),lid=.15,braue=(-.3,.7)),**LAUF(0,1,.3),'bob':-.06+.01*sin(u*9)} if not g else {**dict(mund=(.1,.15,.7),lid=.05,braue=(.5,.4)),**LAUF(u+q,2.5,.4)}))
    B1.pose(pos=(1.22,.75,0),rot=-.3,mund=(.03,.1,.5) if not g else (.1,.12,.5),lid=.1 if not 0<v<.3 else 1,braue=(.6,0),hl=(-.42,-.1,.8),hr=(.38,-.1,1.86+.12*exp(-v*8)*g)); h=B1.handw(1); drauf(PIS,h+V((0,0,.05)),(-1.45,0,0)); STA.setz(None); FLA.setz(None)
    if g: RAU.setz(lambda i,z:(h+V((.0,-.0,.32))+V(((z[0]-.5)*v*1.2,(z[1]-.5)*v,.2+v*.8*z[2])),.09+.16*v*z[3]) if v<.9 else None)
    feld(t,y+.5,1. if g else 0.); jubelvolk(t); kamf(t,d,u,(.1,-6.4,1.6),(.1,-6.2,1.6),(.05,0,1.95),32,wack=.8*exp(-v*7)*g)
def sz_sonne(u,p,d,t):
    k=S(.0,.35,u); SON.setz((-.35,2.4,mix(5.2,3.35,k)),1.02,t,.5+.5*gluck(u*.8),.0); h=S(.2,max(.5,wz(3,7)-(t-u)+.2),u); drauf(THM,(1.0,.3,1.45),(0,.04*sin(t*20)*h,-.15)); setz(THS,[(0,-.1,-.7),(0,-.1,-.6+.95*h)]); THT.scale=(max(.01,S(.75,1.,h)*(1+.25*exp(-max(0,u-.8)*6))),)*3
    GA.pose(pos=(-.45,-.4,0),**MATT,rot=.1,roll=.04*sin(u*6),kopf=(.1,.1*sin(u*4),0),hr=(.12,-.36,1.88+.03*sin(u*20)),hrr=(-.4,.9,0),hl=(-.36,-.1,.72)); schweiss(GA,t,2.); kamf(t,d,u,(.1,-5.6,1.7),(.05,-5.0,1.7),(.1,0,2.05),34)
def sz_hitze(u,p,d,t):
    T=wz(4,5)-.1-(t-u); k=S(T,T+.3,u); x=-.2; SON.setz((.95,5.2,3.95),.9,t,.8); GA.pose(pos=(x,-.5,0),rot=.15,lean=.12*(1-k),**{**(MATT if k<.5 else dict(mund=(.05+.06*k,.1,-.5),lid=0,braue=(1.5,-.4))),**(LAUF(u,1.1,.16) if k<.3 else {})},kopf=(.12*(1-k),0,1.0*k),blick=(1.*k,0)); schweiss(GA,t,1.5*(1-.6*k)); q=S(T-.1,d+.3,u); STA.setz(lambda i,z:(V((mix(9,1.5,q)+z[0]*5,.6+3.*z[1],z[2]*3.2)),.45+.6*z[3])); kamf(t,d,u,(.2,-5.4,1.6),(-.05,-4.6,1.65),(.05,0,1.75),34,wack=.35*q)
def sz_staub(u,p,d,t):
    x=-6+u*7.; OT.setz(x,-1.15,0,t); fahrer(x,t); B1.w.matrix_basis=Matrix.Translation((0,-1.15,0))@B1.w.matrix_basis; GA.pose(pos=(.25,.55,0),rot=.0,**ANGST,hl=(-.4,-.4,1.3),hr=(.4,-.4,1.3),kopf=(0,0,-.5+1.*S(.3,1.,u))); HI.pose(pos=(-.75,1.0,0),rot=.1,**ANGST,hl=(-.4,-.4,1.3),hr=(.4,-.4,1.3))
    STA.setz(lambda i,z:(V((x-1.4-z[0]*(1.+u*4.6),-.9+(z[1]-.4)*2.2,.2+z[2]*(1.2+1.4*u))),(.25+.45*z[0])*(.7+.6*z[3]))); kamf(t,d,u,(.5,-6.2,1.5),(.2,-5.6,1.6),(.0,0,1.55),34,wack=.5)
def sz_husten(u,p,d,t):
    h=huepf(u,1.6); GA.pose(pos=(0,0,0),lean=.12+.12*h,mund=(.14,.13,-.3) if h<.6 else (.05,.06,0),lid=(.25,.25) if h<.6 else 1,braue=(1.3,-.8),kopf=(.1*h,0,.05*sin(u*20)),hl=(-.12,-.36,1.4),hr=(.3,-.5,1.3+.1*h)); bpy.context.view_layer.update(); m=GA.kopf.matrix_world@V((0,-.3,-.19))
    def f(i,z):
        q=(z[0]+u*1.1)%1; a=6.3*z[1]
        if i<34: return m+V((cos(a)*1.5*(1-q),-.3*(1-q)-.05,sin(a)*1.2*(1-q))),.02+.2*(1-q)
        return V(((z[2]-.5)*5,1.+z[3]*2,z[4]*3)),.6
    STA.setz(f); GRA.setz(lambda i,z:(m+V((cos(6.3*z[1])*1.2*(1-(z[0]+u*1.3)%1),-.2*(1-(z[0]+u*1.3)%1),sin(6.3*z[1])*(1-(z[0]+u*1.3)%1))),.015)); kamf(t,d,u,(.2,-3.9,1.65),(0,-3.0,1.62),(0,0,1.55),40,wack=.15)
def sz_umfall(u,p,d,t):
    q=S(.05,.5,u)**1.5; b=exp(-max(0,u-.5)*7)*sin(max(0,u-.5)*18)*.05*(u>.5); GA.pose(pos=(-.15,-.2,-.72*q+abs(b)),rx=-1.45*q,rot=.55,mund=(.06,.08,-.4),lid=mix(.3,1,S(.4,.6,u)),braue=(1.2,-.7),hl=(-.62,0,1.2),hr=(.62,0,1.2)); STA.setz(lambda i,z:(V((-.15+cos(6.3*z[0])*(.3+1.6*(u-.45)),.0+sin(6.3*z[0])*(.3+1.4*(u-.45)),.1+.3*z[1])),.1+.2*z[2]) if .45<u<1.5 else (V(((z[2]-.5)*5,1.8+z[3]*2,z[4]*2.4)),.5) if i<14 else None)
    k=S(.35,1.0,u); B2.pose(pos=(mix(2.6,.95,k),.35,0),rot=-.8,lean=.15,**{**ANGST,**(LAUF(u,2.8) if k<1 else dict(hl=(-.4,-.4,.9),hr=(.35,-.3,.75)))},kopf=(.2,0,0)); h=B2.handw(1); drauf(TAS,h+V((0,0,-.25)),(0,.1*sin(u*18)*(k<1),-.3)); STE.setz((lambda i,z:(V((-.15+.45*cos(t*5+i*1.26),1.05+.1*sin(i),.75+.12*sin(t*5+i*1.26))),.05) if i<5 else None) if u>.55 else None); kamf(t,d,u,(.4,-5.2,1.9),(.25,-4.7,1.9),(.25,0,1.15),36,wack=1.3*exp(-abs(u-.5)*9))
def sz_krampf(u,p,d,t):
    h=huepf(u,2.8); FR.pose(pos=(.25*sin(u*3),-.2,.2*h),rot=.35*sin(u*4),lean=.1,mund=(.11,.12,-.7),lid=(.8,.8) if h<.45 else 0,braue=(1.2,-.9),fr=(.1,-.46,.55),fl=(-.08,0,0),hl=(-.05,-.52,.72),hr=(.22,-.52,.74)); bpy.context.view_layer.update(); q=FR.schuh[1].matrix_world.translation; STE.setz(lambda i,z:(q+V((.28*cos(t*6+i*1.26),-.15,.12+.25*sin(t*6+i*1.26))),.05) if i<5 else None); HI.pose(pos=(1.3-u*.6,2.0,0),rot=-pi/2+.4,lean=.2,**{**MATT,**LAUF(u)}); kamf(t,d,u,(.4,-5.0,1.4),(.1,-4.1,1.45),(0,0,1.35),38)
def sz_idee(u,p,d,t):
    T=wz(6,7)-(t-u); k=S(T-.15,T+.1,u); x=mix(-5.4,-1.7,S(0,d,u)); OT.setz(x,2.4,0,t); fahrer(x,t); B1.w.matrix_basis=Matrix.Translation((0,2.4,0))@B1.w.matrix_basis; FR.pose(pos=(.2,-.3,0),rot=-.1,**(FRECH if k>.5 else dict(mund=(.02,.08,-.1),lid=.15,braue=(.6,.1))),blick=(-.9 if u<T*.75 else 0,0),kopf=(0,.05*sin(u*4),-.55*(1-k)),hl=(-.36,-.2,.95),hr=mix((.4,-.1,.8),(.42,-.36,1.75),k)); h=kopfp(FR,.5); g=k*(1+.35*exp(-max(0,u-T)*7)); drauf(LAM,h+V((0,0,.18)),(0,.1*sin(u*6),0),k>.05); LAM.scale=(max(.01,g),)*3; kamf(t,d,u,(.1,-4.2,1.75),(.1,-3.6,1.85),(.05,0,1.9),40)
def sz_einsteig(u,p,d,t):
    T=min(.75,wz(7,4)-(t-u)); q=cl((u-.2)/(T-.2)); x=0+max(0,u-T-.35)**2*3.2; OT.setz(x,0,0,t,wack=.6); sg=exp(-max(0,u-T)*7)*(u>T); fahrer(x,t,kopf=(0,0,-.3),mund=(.08,.13,.9) if u>T else (.03,.1,.2))
    if q<1: a=(-1.9,-1.5,0); b=(x-.3,-.36,.3); pos=mix(a,b,q); FR.pose(pos=(pos[0],pos[1],pos[2]+.75*sin(pi*q)),rot=mix(1.2,pi/2-.85,q),**FROH,hl=(-.55,-.2,1.6),hr=(.55,-.2,1.6),fl=(-.2,-.35*q,.35),fr=(.2,-.4,.5))
    else: sitz(FR,x,-.36,pi/2-.85,t,True,**FRECH,hl=(-.32,.08,1.6),hr=mix((.3,-.5,1.2),(.42,-.3,1.72+.06*sin(u*14)),S(T,T+.3,u)))
    OT.w.location.z-=.09*sg; STA.setz((lambda i,z:(V((x-1.5-z[0]*2.*min(1,u-T),(z[1]-.5)*1.2,.15+z[2]*.7)),.12+.22*z[0]) if i<30 else None) if u>T+.35 else None); kamf(t,d,u,(.3,-6.2,1.8),(.35,-5.0,1.75),(-.15,0,1.4),34,wack=.6*sg,zb=(.1,0,1.5))
def sz_peng(u,p,d,t):
    T=wz(7,9)-.04-(t-u); v=u-T; s=lambda w:3.6*w; x=s(u) if v<0 else s(T)+.9*(1-exp(-v*4)); OT.setz(x,0,0,t,n=.0 if v<0 else .09*min(1,v*6),wack=1 if v<0 else 2*exp(-v*4)); fahrer(x,t,**({} if v<0 else {**ANGST,'hl':(-.45,-.2,1.6),'hr':(.45,-.2,1.6)})); sitz(FR,x,-.36,pi/2-.85,t,v<0,**(dict(mund=rede(u),lid=.2,braue=(.6,.1),hl=(-.32,.08,1.6),hr=(.42,-.3,1.72+.08*sin(u*14))) if v<0 else {**ANGST,'hl':(-.5,-.2,1.6),'hr':(.5,-.2,1.6)}))
    if v>0:
        g=RADL[2-2]; w=V((1.12+.3*v,-.66-2.2*v,.47+3.4*v-5.2*v*v)); w.z=max(.47,w.z); g.location=w; m=V((x+1.2,0,1.0)); RAU.setz(lambda i,z:(m+V(((z[0]-.5)*(.8+2*v),(z[1]-.5)*(.6+v),z[2]*(.5+2.2*v))),.2+.45*min(1,v*3)*z[3])); STE.setz(lambda i,z:(m+V((cos(i*.7),-.5,sin(i*.7)))*min(1.3,v*5),.13*max(0,1-v/.4)) if v<.4 else None); FLA.setz(m,t,.35,.8*exp(-v*1.5)+.2,.2)
        if v<.07: welt('fff2d0',1.6)
    else: RADL[0].location=(1.12,-.66,.47); STA.setz(lambda i,z:(V((x-1.6-z[0]*2.6,(z[1]-.5)*1.4,.15+z[2]*.8*z[0])),.12+.25*z[0]) if i<34 else None)
    kam((x+mix(1.8,1.0,p),mix(-6.4,-5.4,p),1.6),(x+.3,0,1.45),34,wack=2.6*exp(-v*5) if v>0 else .12,t=t)
def wrack(x,t,y=0.): OT.setz(x,y,0,0,n=.13,z=-.05); RADL[0].location=(1.12,-.66,-9); m=V((x+1.2,y,1.1)); RAU.setz(lambda i,z:(m+V(((z[1]-.5)*.5+.25*((z[0]+t*.5)%1),(z[2]-.5)*.4,((z[0]+t*.5)%1)*2.2)),.1+.32*((z[0]+t*.5)%1)))
def sz_panne(u,p,d,t):
    wrack(0,t); o=.0; sitz(B1,0,.34,pi/2-.6,0,**BAFF,hl=(-.3,-.5,1.05),hr=(.2,-.5,1.05)); sitz(FR,0,-.36,pi/2-1.0,0,mund=(.03,.08,-.5),lid=1 if .35<u<.45 else .1,braue=(1,0),blick=(0,0),hl=(-.25,-.5,.95),hr=(.25,-.5,.95)); g=RADL[0]; g.location=(.75+.7*u,-1.9-.2*u,.5); g.rotation_euler=(.25*sin(u*7),u*4,.6); kamf(t,d,u,(.5,-6.2,1.8),(.5,-5.6,1.7),(.3,0,1.5),34)
def sz_weiter(u,p,d,t):
    wrack(-.5,t,2.0); sitz(B1,-.5,.34,pi/2-.9,0,**ANGST,hl=(-.4,-.4,1.1),hr=(.45,-.3,1.6+.1*sin(u*20))); B1.w.matrix_basis=Matrix.Translation((0,2.,0))@B1.w.matrix_basis; y=mix(.5,-1.3,p); FR.pose(pos=(.35,y,0),rot=.1*sin(u*4),lean=.14,**{**FROH,**LAUF(u,2.6,.4)}); STA.setz(lambda i,z:(V((.35+(z[0]-.5)*.8,y+.3+z[1]*1.6,.08+.3*z[2])),.07+.13*z[1]) if i<26 else None); kam((.3,y-4.3,1.25),(.1,y+.6,1.6),34,wack=.15,t=t)
def sz_erster(u,p,d,t):
    T=wz(8,8)-(t-u); y=(T-u)*2.6+.12 if u<T else -min(1.1,(u-T)*2.4); FR.pose(pos=(0,y,0),lean=.05,**{**dict(mund=(.13,.17,1),lid=.05,braue=(1.1,.1)),**(LAUF(u,2.6,.42) if u<T+.45 else {}),'hl':(-.5,-.05,1.78),'hr':(.5,-.05,1.78)},kopf=(-.08,0,0)); band(None if u<T else u-T); jubelvolk(t); konf(t,u-T); kamf(t,d,u,(.3,-6.4,1.5),(.1,-5.6,1.6),(0,0,1.95),33,wack=.25)
def krz(f,an=True): bpy.context.view_layer.update(); q=f.kopf.matrix_world@V((0,.02,.2)); drauf(KRZ,q,f.kopf.matrix_world.to_euler(),an)
def sz_jubel(u,p,d,t):
    FR.pose(pos=(0,0,.12*huepf(u,2.6)),mund=(.12,.17,1),lid=.35,braue=(1.1,.1),kopf=(-.05,.12*sin(u*5),0),hl=(-.5,-.1,1.72+.08*sin(u*15)),hr=(.5,-.1,1.72-.08*sin(u*15))); krz(FR); jubelvolk(t); konf(t); kamf(t,d,u,(.1,-4.4,1.6),(-.0,-3.6,1.65),(0,0,1.75),36,wack=.15)
def sz_auf(u,p,d,t):
    T=wz(9,3)-.05-(t-u); k=S(T-.2,T,u); FR.pose(pos=(-.55,.1,0),rot=.35,mund=(.02,.12,.3) if u>T else (.09,.16,1),lid=0,braue=(1.5,-.4) if u>T else (.8,.1),blick=(.9,0),kopf=(0,0,.55*k),hl=(-.4,-.15,.9),hr=mix((.45,-.2,1.6),(.16,-.33,1.28),k)); krz(FR); B1.pose(pos=(mix(2.4,.72,S(0,T,u)),-.1,0),rot=-.75,lean=.08,mund=(.05+.1*gluck(u),.13,-.5),lid=.1,braue=(-.5,1.1),hl=mix((-.3,-.4,1.1),(-.35,-.55,1.42),k),hr=(.35,-.3,1.1)); h=B1.handw(1); drauf(OT.w,(0,0,-60)); g=RADL[0]; g.parent=None; g.location=h+V((.12,-.12,-.1)); g.rotation_euler=(0,.2*sin(u*9),.3); jubelvolk(0,0); schweiss(FR,t,1.2*k); kamf(t,d,u,(.2,-5.2,1.7),(.15,-4.5,1.7),(.15,0,1.68),37,wack=.9*exp(-max(0,u-T)*7)*(u>T))
def sz_witz(u,p,d,t):
    T=wz(9,8)-.1-(t-u); k=S(T-.1,T+.15,u); FR.pose(pos=(0,0,0),rot=.05,mund=mix((.02,.08,-.3),(.07+.05*gluck(u*.8),.17,1),k),lid=(.1,.1) if k<.5 else (.1,.1+.9*S(T+.5,T+.6,u)),braue=mix((1.2,-.6),(1.3,-.1),k),blick=(.7*sin(u*7)*(1-k),0),kopf=(0,.16*k,0),bob=.05*k,hl=mix((-.36,-.2,.8),(-.6,-.35,1.25),k),hr=mix((.36,-.2,.8),(.6,-.35,1.25),k),hrl=(-pi/2-.5,0,0) if k>.5 else None,hrr=(-pi/2-.5,0,0) if k>.5 else None); krz(FR); schweiss(FR,t,.9); jubelvolk(0,0); kamf(t,d,u,(.1,-3.9,1.65),(0,-3.0,1.68),(0,0,1.62),38)
def sz_folgen1(u,p,d,t):
    k=S(.05,.3,u); FR.pose(pos=(-.25,-.5,0),lean=.12*k,mund=rede(u),lid=(.1,.1) if not .8<u<1.0 else (.1,1),braue=(.9,.2),kopf=(0,.07*sin(u*5),0),blick=(0,0) if u<d*.6 else (.9,0),hr=mix((.4,-.1,.8),(.16,-.66,1.3+.03*sin(u*16)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.4,-.15,.85)); x=mix(2.4,.7,S(.3,d,u)); FX.pose(pos=(x,1.0,0),rot=-.55,lean=.18,**{**FRECH,**LAUF(u,1.5,.2),'hl':(-.17,-.42,1.12),'hr':(.17,-.42,1.12)},blick=(-.4,.2)); m=(FX.handw(0)+FX.handw(1))/2; [drauf(g,m+V((a*.8,-.06+b*.6,.08+z*.9))) for g,a,b,z in HAUF]; kamf(t,d,u,(.05,-4.6,1.6),(.05,-4.1,1.6),(.1,0,1.8),38)
def sz_felix(u,p,d,t):
    x=-2.5+u*2.5; FX.pose(pos=(x,0,0),rot=pi/2-.6,lean=.16,mund=(.06+.05*huepf(u,3),.14,.9),lid=.1,braue=(.4,.3),**LAUF(u,2.5,.42)); STA.setz(lambda i,z:(V((x-.2-z[0]*1.8,(z[1]-.5)*.5,.06+.35*z[2]*z[0])),.06+.14*z[0]) if i<26 else None); HI.pose(pos=(-1.0+u*1.5,1.5,0),rot=pi/2-.5,lean=.2,**{**MATT,**LAUF(u+.3,2.2)}); SON.setz((x+.95,6.5,4.6),.9,t,.6); kam((x+mix(1.4,.7,p),-5.0,1.5),(x+.1,0,1.65),35,wack=.1,t=t)
def sz_apfel(u,p,d,t):
    k=S(0,.3,u); x=mix(-1.5,-.55,k); T=wz(11,8)-(t-u); v=max(0,u-T); FX.pose(pos=(x,-.5,0),rot=mix(1.2,.75,k),lean=-.1*(1-k)+.02,mund=(.1+.05*v,.14,1),lid=0,braue=(1.7,.1),blick=(.5,.8),kopf=(-.15,0,.25),hl=mix((-.4,-.2,.9),(-.2,-.5,1.35),S(.2,.6,u)),hr=mix((.4,-.2,.9),(.2,-.5,1.35),S(.2,.6,u))); [setattr(a[1],'scale',(1+1.1*min(1,v*5),)*3) for a in FX.auge]; BAU.rotation_euler=(0,.02*sin(t*2),0); STE.setz(lambda i,z:(V((-.6+1.9*z[0],-.35,2.1+1.5*z[1])),.05*abs(sin(t*5+i))) if u>T-.2 else None); STA.setz(lambda i,z:(V((x+.3*z[0],-.6,.1+.2*z[1])),.1*(1-u/.8)) if u<.6 and i<10 else None); kamf(t,d,u,(.2,-6.2,1.7),(.15,-5.3,1.85),(.15,0,1.9),34)
def sz_frisst(u,p,d,t):
    b=huepf(u,4.2); FX.pose(pos=(0,-.6,0),lean=.05,mund=(.03+.12*b,.13,.8),lid=.3*b,braue=(.8,.1),kopf=(-.05+.08*b,0,0),hl=(-.12,-.5,1.32+.16*b),hr=(.12,-.5,1.48-.16*b)); q=FX.handw(0); drauf(APF,q+V((.03,-.1,.04))); m=FX.handw(1); AP2.setz(lambda i,z:(m+V(((z[1]-.5)*2.2*((z[0]+u*1.5)%1),-.2-.4*z[3],.3+1.4*((z[0]+u*1.5)%1)-2.6*((z[0]+u*1.5)%1)**2)),.055,(u*9+i,i,0))); KRU.setz(lambda i,z:(V((0,-1.02,1.5))+V(((z[1]-.5)*1.2*((z[0]+u*2)%1),-.2*z[2],.15*z[3]-1.1*((z[0]+u*2)%1)**2)),.016)); kamf(t,d,u,(.15,-4.4,1.6),(0,-3.6,1.6),(.05,0,1.62),38,wack=.12)
def sz_bauch(u,p,d,t):
    k=S(.1,.35,u); w=sin(u*30)*.03; FX.pose(pos=(0,-.6,0),lean=.22*k,roll=w,mund=(.08,.13,-.9),lid=(0,0) if u<.3 else (.5,.5),braue=(1.5,-1.),kopf=(.05,w*2,0),hl=mix((-.3,-.4,1.2),(-.1,-.42,.88),k),hr=mix((.3,-.4,1.2),(.12,-.42,.82),k),fl=(-.13,.05,0),fr=(.13,-.05,0),bob=-.05*k); schweiss(FX,t,1.2); STE.setz(lambda i,z:(V((.42*cos(t*7+i*1.26),-1.15,.9+.28*sin(t*7+i*1.26))),.055) if i<5 else None); zeig(APF,False); kamf(t,d,u,(.2,-4.3,1.4),(0,-3.5,1.45),(.05,0,1.5),38,wack=.35*k)
def sz_schlaf(u,p,d,t):
    a=.5+.5*sin(u*3.4); zeig(APF,False); FX.pose(pos=(.35,-.15,-.6),rx=-1.12,rot=.95,mund=(.02+.05*a,.05+.02*a,.1),lid=1,braue=(.4,.1),kopf=(.25,.12,0),hl=(-.2,-.36,.86+.02*a),hr=(.2,-.36,.9+.02*a),fr=(.1,-.12,.12),squash=1+.03*a); h=kopfp(FX,.2)
    for i,o in enumerate(ZZZ): q=(u*.55+i/3)%1; o.hide_render=False; o.location=h+V((-.15-.55*q+.1*sin(u*4+i),-.35,.35+1.1*q)); s=min(1,q*4)*min(1,(1-q)*5); o.scale=(max(.01,s),)*3; o.rotation_euler=(pi/2,.3*sin(u*3+i),0)
    for f,x0,y,o in((HI,-3.1,1.9,0),(GA,-4.3,2.2,.2)): f.pose(pos=(x0+u*2.1,y,0),rot=pi/2-.5,lean=.2,**{**MATT,**LAUF(u+o,2.3)},kopf=(0,0,-.5))
    kamf(t,d,u,(-.1,-5.4,1.8),(.05,-4.8,1.7),(.1,0,1.45),35)
def sz_vierter(u,p,d,t):
    T=wz(13,3)-.1-(t-u); k=S(T-.15,T+.05,u); drauf(K4,(0,-.6,0)); K4.scale=(1.35,)*3; FX.pose(pos=(0,-.6,.4+.35*(1-S(0,.25,u))),mund=(.06+.06*gluck(u*.8),.16,1),lid=.2,braue=(1.,.1),kopf=(0,.1*sin(u*5),0),hr=mix((.3,-.4,1.1),(.46,-.3,1.82+.05*sin(u*14)),k),hl=(-.3,-.36,1.1)); q=FX.handw(1); drauf(APF,q+V((0,-.05,.12))); jubelvolk(t); konf(t,u-T,-.4); kamf(t,d,u,(.2,-5.6,1.6),(0,-4.9,1.75),(0,0,1.75),35)
def sz_wiedas(u,p,d,t):
    B2.pose(pos=(-.42,-.2,0),rot=.3,mund=(.02,.08,-.3),lid=.1,braue=(1.4,-.1),blick=(.7*sin(u*6),.4),kopf=(0,.18*sin(u*3),0),hr=(.28,-.2,1.95+.03*sin(u*22)),hl=(-.38,-.15,.8)); B1.pose(pos=(.52,.05,0),rot=-.3,mund=(.05+.05*gluck(u),.09,-.4),lid=.1,braue=(1.5,0),kopf=(0,-.12*sin(u*3),0),hl=(-.55,-.35,1.2),hr=(.6,-.35,1.2),hrl=(-pi/2-.5,0,0),hrr=(-pi/2-.5,0,0)); zeig(FZ,True); g=min(1,u/.2); FZ.location=(.05,-.1,2.62+.06*sin(u*5)); FZ.scale=(1.0*g,)*3; FZ.rotation_euler=(pi/2,.25*sin(u*4),0); jubelvolk(t,.3); kamf(t,d,u,(0,-5.0,1.7),(.0,-4.3,1.75),(.05,0,1.78),37)
KI=random.Random(8).sample(range(32),18)
def sz_umkipp(u,p,d,t):
    T0,T1=.25,max(.9,wz(14,5)-(t-u)); n=0
    for i,(g,x,y) in enumerate(DOL):
        a=0
        if i in KI: v=u-mix(T0,T1,KI.index(i)/17); a=0 if v<0 else -1.52*min(1,(v/.3)**2)+.12*exp(-max(0,v-.3)*9)*sin(max(0,v-.3)*22)*(v>.3); n+=v>.12
        g.location=(x,y,.05*huepf(u*1.0+i*.17,2.4) if a==0 else .06); g.rotation_euler=(a,0,.06*sin(i))
    [zeig(o,i==n) for i,o in enumerate(ZT)]; q=ZT[n]; q.location=(0,.3,2.72); s=1.45+.12*abs(sin(u*14))*(0<n<18)+.3*exp(-max(0,u-T1)*5)*(u>T1); q.scale=(s,)*3; STA.setz(None); kamf(t,d,u,(.3,-5.4,2.7),(.0,-5.0,2.5),(0,.6,1.55),34,wack=.25)
def sz_sieger(u,p,d,t):
    y=mix(2.4,.3,p); HI.pose(pos=(.18*sin(u*3.2),y,0),rot=.2*sin(u*2.6),lean=.18,**{**LAUF(u,1.1,.2),'roll':.16*sin(u*3.2),'hl':(-.4,-.1,.6),'hr':(.4,-.15,.6)},mund=(.09,.1,-.6),lid=.55,braue=(1.1,-.9),kopf=(.2,.2*sin(u*3),0)); STA.setz(lambda i,z:(V(((z[0]-.5)*5,y+.6+z[1]*2.2,z[2]*2.8)),.35+.45*z[3]) if i<54 else None); schweiss(HI,t); licht_(.95); kamf(t,d,u,(.2,-4.6,1.35),(.05,-4.2,1.5),(0,0,1.65),36,zb=(0,0,1.55))
def sz_bettel(u,p,d,t):
    k=S(.1,.5,u); HI.pose(pos=(-.5,-.35,-.46*k),rot=.75,lean=-.06,mund=rede(u,-.5),lid=0,braue=(1.7,-1.),blick=(.4,.6),kopf=(-.18,.05*sin(u*6),0),hl=(-.0,-.55,1.45+.03*sin(u*18)),hr=(.18,-.6,1.5+.03*sin(u*18)),fl=(-.14,.42,.34*k),fr=(.14,.42,.34*k),flr=1.2*k,frr=1.2*k); B1.pose(pos=(.72,-.05,0),rot=-.7,mund=(.0,.11,-.5),lid=.35,braue=(-.2,.7),kopf=(.12,0,0),hl=(-.32,-.5,1.62),hr=(.4,-.1,.8)); q=B1.handw(0); GLA.setz(q+V((-.03,-.1,-.05)),0,.05*sin(u*8)); SW.setz(lambda i,z:(q+V(((z[1]-.5)*.2,-.12+(z[2]-.5)*.1,-.05-.7*((z[0]+u)%1)**2)),.018) if i<5 else None); kamf(t,d,u,(.1,-5.4,1.6),(.1,-4.4,1.6),(.05,0,1.5),36)
def sz_nein(u,p,d,t):
    T=wz(16,3)-.05-(t-u); k=S(T-.1,T+.1,u); w=sin(u*16)*.14*k; B1.pose(pos=(.45,-.1,0),rot=-.35,mund=(.03+.06*gluck(u)*(u>T-.2),.1,-.6),lid=.3,braue=(-.4,1.),kopf=(0,0,.35*sin(u*13)*k),hr=mix((.35,-.4,1.2),(.45,.1,1.0),S(0,.3,u)),hl=mix((-.35,-.3,1.),(-.44+w,-.55,1.48),k)); B2.pose(pos=(-.5,.25,0),rot=.25,mund=(.0,.11,-.6),lid=.4,braue=(-.4,.9),kopf=(0,0,-.35*sin(u*13)*k),hl=(.12,-.36,1.0),hr=(-.1,-.38,1.05)); q=B1.handw(1); GLA.setz(q+V((.03,-.09,-.05)),.0,.0); HI.pose(pos=(-.05,-1.2,-1.05),rot=pi-.05,mund=(.05,.1,-1),lid=0,braue=(1.5,-1)); kamf(t,d,u,(0,-4.9,1.65),(0,-4.1,1.7),(0,0,1.65),38,wack=.4*exp(-abs(u-T)*6))
def sz_geheim(u,p,d,t):
    k=S(.25,.65,u); licht_(.6); B2.pose(pos=(0,-.2,0),rot=-.1,lean=.08,mund=(.02+.05*gluck(u*.7),.16,1),lid=(.35,.35),braue=(-.1,.8),blick=(.0,0) if u>.5 else (.8,0),kopf=(.06,.08*sin(u*3),0),hr=mix((.12,-.3,.9),(.34,-.58,1.08),k),hl=mix((-.3,-.3,1.),(-.24,-.42,1.12),k)); q=B2.handw(1); drauf(GIF,q+V((-.02,-.12,-.3)),(0,.12*sin(u*5),0),u>.2); GIF.scale=(1.0*max(.3,k),)*3; zeig(ETK,False); zeig(ETF,u>.2); STE.setz(lambda i,z:(q+V((.32*cos(6.3*z[0]),-.25,.1+.4*sin(6.3*z[0]))),.04*abs(sin(t*6+i))) if u>.6 else None); kamf(t,d,u,(.15,-4.0,1.6),(.08,-3.0,1.55),(.03,0,1.5),38)
def fall(T,u,h=2.4): v=u-T; return h*(1-S(-.18,0,v))+.12*exp(-max(0,v)*9)*abs(sin(max(0,v)*20))*(v>0)
def sz_zutaten(u,p,d,t):
    Ts=[wz(17,j)-(t-u) for j in(1,2,4)]; Ts[0]=max(.2,Ts[0]-.15); [drauf(o,(x,-.1,.905+fall(T,u)),(0,.0,0),u>T-.2) for o,x,T in zip((EI,BRY,GIF),(-.62,0,.62),Ts)]; EI.scale=(1.6,)*3; BRY.scale=(.95,)*3; GIF.scale=(1.25,)*3; zeig(ETK,False); zeig(ETF,u>Ts[2]-.2); B2.pose(pos=(-.42,.95,0),rot=.1,**{**FRECH,'mund':rede(u)},blick=(.2,-.5),hl=(-.4,-.4,1.1),hr=(.4,-.45,1.1)); B1.pose(pos=(.55,1.0,0),rot=-.1,**FRECH,blick=(-.2,-.5),hl=(-.4,-.4,1.1),hr=(.4,-.45,1.1)); W_=sum(exp(-(u-T)*9) for T in Ts if u>T); GRA.setz(None); kamf(t,d,u,(.1,-4.4,2.0),(.05,-3.7,1.9),(0,0,1.45),38,wack=1.*W_)
def sz_ratte(u,p,d,t):
    T=wz(17,7)-(t-u); v=u-T; [zeig(o,False) for o in(EI,BRY)]; zeig(ETK,v>0); zeig(ETF,v<=0); q=S(T-.25,T,u); drauf(GIF,(-.3,-.05,.905),(0,0,2*pi*q*.999)); zeig(ETK,v>-.12); zeig(ETF,v<=-.12); GIF.scale=(1.95*(1+.12*exp(-max(0,v)*7)*(v>0)),)*3; k=S(T+.12,T+.4,u); h=S(.0,.3,u); RAT.setz((.5+.12*k,-.1,.905+.05*huepf(u,3)*(v<0)+.06*k),-.45*(1-k)+.0,t,1.45*h+.001,-1.45*k,.3 if v<0 else 1.,.1); FLA.setz(None); STE.setz((lambda i,z:(V((.62+.3*cos(t*6+i*1.26),.4,1.35+.1*sin(t*6+i*1.26))),.04) if i<5 else None) if k>.9 else None); licht_(.75); kamf(t,d,u,(.15,-4.2,1.6),(.1,-3.3,1.5),(.1,0,1.42),38,wack=1.6*exp(-max(0,v)*7)*(v>0),zb=(.1,0,1.45))
def sz_hallu(u,p,d,t):
    welt(('b05ad8','4ac8c0','e86a9a')[int(t*3)%3],1.0); licht_(.7); a=u*5; HI.pose(pos=(0,-.2,0),roll=.12*sin(a),lean=.05,mund=(.07+.05*sin(a),.13,.5),lid=(.05,.3),braue=(1.6,-.2),blick=(.9*cos(a*1.7),.9*sin(a*1.7)),kopf=(0,.2*sin(a),0),hl=(-.55,-.2,1.2+.1*sin(a*2)),hr=(.55,-.2,1.2-.1*sin(a*2))); [setattr(x[1],'scale',(1.5+.5*sin(t*12),)*3) for x in HI.auge]
    for i,g in enumerate(RAS): w=a*.55+i*pi/2; g.setz((1.25*cos(w),-.2+.9*sin(w),.55+1.2*(i%2)+.2*sin(t*6+i)),.4*sin(t*7+i),t,1.15,0,.9)
    kamf(t,d,u,(0,-5.0,1.6),(0,-4.2,1.6),(0,0,1.6),36,roll=.14*sin(a*.8))
def sz_getragen(u,p,d,t):
    y=mix(1.7,-.35,p); b=huepf(u,2.2); L=LAUF(u,2.2,.3); HI.pose(pos=(0,y,.12+.04*b),lean=.1,roll=.06*sin(u*7),mund=(.05,.09,-.5),lid=(.6,.75),braue=(1.,-.8),kopf=(.28,.25*sin(u*4),0),hl=(-.56,.02,1.32),hr=(.56,.02,1.32),fl=(-.12,-.1-.25*sin(u*14),.14),fr=(.12,-.1+.25*sin(u*14),.14))
    B1.pose(pos=(.78,y+.05,0),rot=-.1,lean=.15,**{**dict(mund=(.08,.13,-.3),lid=.1,braue=(.3,.8)),**L,'hl':(-.28,-.18,1.12)}); B2.pose(pos=(-.76,y+.05,0),rot=.1,lean=.15,**{**dict(mund=(.08,.13,-.3),lid=.1,braue=(.3,.8)),**LAUF(u+.2,2.2,.3),'hr':(.28,-.18,1.12)}); band(None if p<S01 else u-d*S01); jubelvolk(t); schweiss(HI,t); kamf(t,d,u,(.2,-6.2,1.5),(.0,-5.6,1.6),(0,0,1.85),34,wack=.15)
S01=(1.7-.12)/2.05
def sz_gold(u,p,d,t):
    k=S(0,.3,u); HI.pose(pos=(0,0,.6),roll=.1*sin(u*5),mund=(.05,.15,.9),lid=(.35,.6),braue=(1.1,-.3),blick=(.6*cos(u*8),.5*sin(u*8)),kopf=(0,.2*sin(u*5),0),hl=(-.42,-.1,.85),hr=mix((.42,-.1,.85),(.5,-.2,1.75),k)); medaille(HI,s=1.2); jubelvolk(t); konf(t); kamf(t,d,u,(.2,-5.2,1.9),(0,-3.8,2.0),(0,0,2.0),37,wack=.8*exp(-u*7))
def sz_undfred(u,p,d,t):
    wrack(-.2,t,.3); k=S(.1,.4,u); FR.pose(pos=(.1,-1.3,-1.15+1.0*k-.0),mund=(.05,.15,1),lid=.05,braue=(1.4,.1),kopf=(0,.12*sin(u*5),0),blick=(.6*sin(u*7),0),hl=(-.38,-.3,1.35),hr=(.42,-.25,1.7+.08*sin(u*18))); kamf(t,d,u,(.1,-5.8,1.4),(.1,-5.1,1.4),(.1,0,1.35),36)
def sz_boston(u,p,d,t):
    T=min(d-.75,wz(19,7)-(t-u)); y=(T-u)*2.0+.12 if u<T else -min(1.0,(u-T)*2.); FR.pose(pos=(0,y,0),lean=.08,**{**dict(mund=(.11,.16,1),lid=.05,braue=(.9,.2)),**LAUF(u,2.6,.42),**({'hl':(-.5,-.05,1.78),'hr':(.5,-.05,1.78)} if u>T-.25 else {})}); band(None if u<T else u-T); jubelvolk(t); konf(t,u-T); schweiss(FR,t,.7)
    for i,(g,) in enumerate(FEL): zeig(g,i<4); g.location=((-1.4,1.4,-.75,.8)[i%4],y+2.2+.7*(i%4),.12*huepf(t+i*.13,3.)); g.rotation_euler=(.12,.08*sin(t*9+i),0)
    kamf(t,d,u,(-.3,-6.4,1.5),(-.1,-5.6,1.6),(0,0,1.95),33,wack=.2)
def sz_zufuss(u,p,d,t):
    k=S(0,.3,u); a=u*2*pi*2.2; FR.pose(pos=(0,-.2,0),rot=.25,mund=(.08+.06*gluck(u*.7),.17,1),lid=(.1,.1) if not .7<u<.9 else (.1,1),braue=(1.1,.1),kopf=(.06,.08*sin(u*5),0),blick=(0,-.4 if u<.6 else 0),hl=mix((-.4,-.1,.8),(-.32,-.55,.86+.03*sin(u*18)),k),hr=(.45,-.2,1.0),fl=(-.13,0,0),fr=(.16,-.42*k,.3*k+.04*sin(u*14)),frr=-.35*k); medaille(FR); q=FR.schuh[1].matrix_world.translation; STE.setz(lambda i,z:(q+V((.32*cos(6.3*z[0]),-.15,.1+.3*sin(6.3*z[0]))),.055*abs(sin(t*6+i)))); jubelvolk(t); konf(t); kamf(t,d,u,(.2,-5.0,1.2),(.05,-4.2,1.4),(0,0,1.25),37,zb=(0,0,1.45))
def dreier(u,t,wer,hoehe=True):
    for f,x,z,j in((FR,-1.08,.4,0),(FX,0,.6,1),(HI,1.08,.26,2)):
        a=wer==j; b=huepf(u,2.6) if a else 0; m={0:FRECH,1:dict(mund=(.05,.13,.8),lid=.75 if not a else .3,braue=(.5,0)),2:dict(mund=(.06,.13,.5),lid=(.3,.6),braue=(1.1,-.3),blick=(.6*cos(t*8),.5*sin(t*8)))}[j]
        yield f,x,z,a,b,m
def sz_drei(u,p,d,t):
    T=[wz(20,j)-.08-(t-u) for j in(4,5,6)]; wer=max([-1]+[i for i,x in enumerate(T) if u>x]); v=u-T[wer] if wer>=0 else 0
    for f,x,z,a,b,m in dreier(u,t,wer): f.pose(pos=(x,0,z+.22*b),rot=-.12*x,**m,kopf=(0,.1*sin(u*4+x),0),**(dict(hl=(-.42,-.2,1.75),hr=(.42,-.2,1.75)) if a else dict(hl=(-.3,-.35,1.05),hr=(.3,-.35,1.05))))
    q=V((mix(0,(-1.08,0,1.08)[wer] if wer>=0 else 0,S(0,.2,v)),-.5,3.05+.05*sin(u*5))); medaille(None,(q,(q.x*.6,-.4,6.5)),1.35); jubelvolk(t); kx=q.x*.35; kam(mix((0,-7.0,2.0),(kx,-6.2,2.0),S(0,d,u)),(kx*.8,0,1.98),36,t=t)
def sz_folgen2(u,p,d,t):
    k=S(.05,.35,u)
    for f,x,y,o in((HI,-.72,.35,.3),(FX,.72,.35,.6),(FR,0,-.35,0)): f.pose(pos=(x,y,.05*huepf(u+o,2.)),rot=-.25*x,lean=.08,mund=rede(u+o),lid=(.12,.12) if not .9+o<u<1.1+o else (.12,1),braue=(.9,.2),kopf=(0,.08*sin(u*3.5+o),0),hr=mix((.35,-.4,.9),(.17,-.62,1.28+.03*sin(u*14)),k),hrr=(-1.4,0,0) if k>.6 else None,hl=(-.38,-.15,.85))
    zeig(MED,False); [zeig(o,False) for o in BDL]; jubelvolk(t); konf(t); kamf(t,d,u,(0,-5.6,1.65),(0,-4.9,1.65),(0,0,1.85),36)
WG='land weg '; SD='land stadion volk '
BES=dict(ueberhol=WG+'OT FR B1 HI GA',fast=SD+'PO FR ME',roentgen=SD+'HI ME FZ',start=SD+'tor tS FR HI GA B1 PI FE_',sonne=WG+'SO TH GA',hitze=WG+'SO GA',staub=WG+'OT B1 GA HI',husten=WG+'GA',umfall=WG+'GA B2 TS',krampf=WG+'FR HI',idee=WG+'FR LA OT B1',einsteig=WG+'OT B1 FR',peng=WG+'OT B1 FR',panne=WG+'OT B1 FR',weiter=WG+'OT B1 FR',erster=SD+'tor tZ ZB FR',jubel=SD+'FR KZ',auf=SD+'FR KZ B1 OT',witz=SD+'FR KZ',folgen1=WG+'FR FX HF',felix=WG+'FX HI SO',apfel=WG+'FX BM',frisst=WG+'FX BM AP',bauch=WG+'FX BM AP',schlaf=WG+'FX BM AP HI GA',vierter=SD+'FX KB AP',wiedas=SD+'B1 B2 FZ',umkipp=WG+'DO ZA',sieger=WG+'HI',bettel=WG+'HI B1 GL',nein=WG+'HI B1 B2 GL',geheim=WG+'B2 GF',zutaten=WG+'TI GF B1 B2',ratte=WG+'TI GF RT',hallu='land HI R2',getragen=SD+'tor tZ ZB HI B1 B2',gold=SD+'PO HI ME',undfred=WG+'OT FR',boston=SD+'tor tB ZB FR FE_',zufuss=SD+'FR ME',drei=SD+'PO ME FR FX HI',folgen2=SD+'ME FR FX HI')
def bild(t):
    s=[x for x in SCH if x['t']<=t+1e-6][-1]; an=set(BES[s['n']].split())|{'immer'}
    for n,c in KUL.items(): c.hide_render=c.hide_viewport=n not in an
    KH.an(False); [q.setz(None) for q in(RAU,STA,KON,KO2,SW,STE,GRA,AP2,KRU,FLA)]; zeig(FZ,False); FZL.data.energy=0; [setattr(o,'hide_render',True) for o in ZZZ]
    RADL[0].parent=OT.w; RADL[0].location=(1.12,-.66,.47); OT.w.location=(0,0,0); [zeig(o,True) for o in [MED]+BDL+[EI,BRY,GIF,APF]]
    for f in(FX,HI): [setattr(a[1],'scale',(1,)*3) for a in f.auge]
    licht_(1.2); welt('8cc4ee',1.); u=t-s['t']; d=s['e']-s['t']; globals()['sz_'+s['n']](u,u/d,d,t)
if __name__=='__main__':
    a=sys.argv; os.makedirs('roh/f',exist_ok=True)
    if a[1]=='plan': json.dump(dict(D=D,SCH=SCH,W=W),open('roh/plan.json','w')); print(D); [print(s['n'],round(s['t'],2),round(s['e']-s['t'],2)) for s in SCH]
    else:
        sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('KERNE',4))
        if a[1]=='probe':   # probe <teil/teile> <szenen> <anteile...>
            i,n=map(int,a[2].split('/')); L=[(s['t']+(s['e']-s['t'])*float(q),f"roh/p_{k:02d}_{s['n']}_{q}.jpg") for k,s in enumerate(SCH) for q in a[4:] if a[3] in('alle',) or s['n'] in a[3].split(',')][i::n]; sc.render.resolution_percentage=int(os.environ.get('PROZ',40))
        elif a[1]=='bilder': i,n=map(int,a[2].split('/')); sc.render.resolution_percentage=80; L=[(int((s['t']+(s['e']-s['t'])*float(q))*F)/F,f"roh/f/{int((s['t']+(s['e']-s['t'])*float(q))*F):05d}.jpg") for s in SCH for q in a[4:] if a[3]=='alle' or s['n'] in a[3].split(',')][i::n]   # einzelne Filmbilder in voller Güte
        else: sc.render.resolution_percentage=int(os.environ.get('PROZ',80)); i,n=map(int,a[2].split('/')); N=int(D*F); L=[(k/F,f'roh/f/{k:05d}.jpg') for k in range(N)]; L=L[N*i//n:N*(i+1)//n]; L=[x for x in L if not os.path.exists(x[1])]
        for t,f in L:
            z0=time.time(); bild(t); sc.render.filepath=os.path.abspath(f)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(f+'.tmp.jpg',f); print('B',f,round(time.time()-z0,1),flush=True)
