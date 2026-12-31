# Weitere Figuren und Requisiten: freche Sonne, Oldtimer, Ratte, einfache Puppen (Publikum, Läuferfeld), Giftflasche, Apfel
from natur import *
class Sonne:
    def __init__(s):
        s.w=leer(); m=mat('ffc42e',.7,licht=.9); kugel((1,.4,1),m,s.w,n=48); s.str=leer(s.w); z=mat('ff9a1f',.7,licht=1.)
        for i in range(12): o=dreh([(0,.42),(.2,0),(0,-.02)],z,s.str,10); a=pi/6*i; o.location=(1.16*cos(a),0,1.16*sin(a)); o.rotation_euler=(0,pi/2-a,0)
        B=mat('101014',.08); [kasten((.6,.12,.36),B,s.w,(x,-.4,.2),.05) for x in(-.36,.36)]; kasten((.3,.08,.07),B,s.w,(0,-.42,.3),.02); [kasten((.07,.02,.2),mat('ffffff',.2,licht=1.),s.w,(x,-.47,.24),0,(0,.5,0)) for x in(-.45,.27)]
        s.mund=mesh([(0,0,0)]*34,[(i,i+1,i+18,i+17) for i in range(16)],mat('6b1a12',.5),s.w); s.zahn=mesh([(0,0,0)]*34,[(i,i+1,i+18,i+17) for i in range(16)],mat('fbf8f2',.3,licht=.3),s.w); [kugel((.16,.05,.1),mat('ff8a5a',.7,licht=.5),s.w,(x,-.36,-.17)) for x in(-.62,.62)]
    def setz(s,p,g=1.,t=0,auf=.6,rot=0):
        s.w.location=p; s.w.scale=(g*(1+.02*sin(t*6)),g,g*(1-.02*sin(t*6))); s.w.rotation_euler=(0,.06*sin(t*3),rot); s.str.rotation_euler=(0,t*.7,0)
        for o,k,y in((s.mund,1,-.42),(s.zahn,.35,-.43)):
            O=[(.42*(-1+i/8),-.2-.16*(1-(-1+i/8)**2)) for i in range(17)]; vs=[(x,y,z) for x,z in O]+[(x,y,z-k*auf*.3*math.sqrt(max(0,1-(x/.42)**2))) for x,z in O]
            o.data.vertices.foreach_set('co',[c for v in vs for c in v]); o.data.update()
class Oldtimer:   # offener Wagen um 1904, Front +x, Sitzbank bei x=-.25, Sitzhöhe .95
    def __init__(s,c='2f6b5a'):
        s.w=T=leer(); G=mat(c,.2); S_=mat('17171a',.5); C=mat('d9a83a',.2,metall=1); L=mat('7a3420',.5,noise=.2,skal=20); HO=mat('6b4326',.5,noise=.25,skal=8)
        kasten((3.1,.95,.16),G,T,(.05,0,.6),.05); kasten((.95,.85,.42),G,T,(1.1,0,.88),.1); kasten((.06,.8,.4),C,T,(1.6,0,.86),.02); [kasten((.03,.7,.03),S_,T,(1.635,0,.74+.08*i),0) for i in range(4)]; kasten((.95,1.3,.06),HO,T,(.2,0,.7),.01); kasten((.08,1.15,.5),G,T,(.62,0,.95),.03)
        kasten((.62,1.4,.26),L,T,(-.3,0,.83),.1); kasten((.2,1.4,.62),L,T,(-.68,0,1.15),.09,(0,-.15,0)); kasten((.7,1.15,.36),G,T,(-1.12,0,.86),.08); kasten((.5,.9,.3),HO,T,(-1.15,0,1.18),.03); s.rad=[]
        for x in(1.12,-1.12):
            for y in(-.66,.66):
                g=leer(T); g.location=(x,y,.47); Kr=lambda r_:[(r_*cos(a),0,r_*sin(a)) for a in [2*pi*i/28 for i in range(29)]]; rohr(Kr(.43),.045,mat('e8e2d4',.6),g); rohr(Kr(.37),.022,HO,g); [rohr([(0,0,0),(.37*cos(a),0,.37*sin(a))],.014,HO,g) for a in [2*pi*i/10 for i in range(10)]]; o=dreh([(0,-.09),(.07,-.06),(.07,.06),(0,.09)],C,g,16); o.rotation_euler=(pi/2,0,0); s.rad.append(g)
                rohr([(x+.55*cos(a),y,.47+.55*sin(a)) for a in [.15+2.8*i/12 for i in range(13)]],[.05]*13,G,T)
        for y in(-.5,.5): kugel((.12,.13,.13),C,T,(1.42,y,1.12)); kugel((.05,.11,.11),mat('fff2c4',licht=5),T,(1.51,y,1.12)); rohr([(1.42,y,1.),(1.42,y*.8,.7)],.02,C,T)
        rohr([(.6,.32,1.1),(.3,.32,1.38)],.018,C,T); rohr([(.28+.06*sin(a),.32+.19*cos(a),1.4+.17*sin(a)) for a in [2*pi*i/20 for i in range(21)]],.018,S_,T); rohr([(.62,-.6,1.05),(.8,-.68,1.15),(1.05,-.68,1.15)],[.015,.02,.06],C,T); kugel(.06,S_,T,(.6,-.6,1.03))
    def setz(s,x,y=0,rz=0,t=0,n=0,z=0,wack=1.): s.w.location=(x,y,z+.025*wack*sin(t*34)); s.w.rotation_euler=(0,n+.012*wack*sin(t*23),rz); [setattr(g,'rotation_euler',(0,x/.45,0)) for g in s.rad]
class Ratte:   # aufrecht, schaut nach -y, etwa .5 hoch
    def __init__(s):
        s.w=leer(); F=mat('8b8790',.9,noise=.3,skal=60); B=mat('d8cfc8',.9); R=mat('e8a0a0',.5); kugel((.15,.13,.2),F,s.w,(0,0,.2)); kugel((.1,.05,.14),B,s.w,(0,-.1,.19)); s.kopf=k=leer(s.w); k.location=(0,-.03,.43); kugel((.12,.12,.11),F,k); kugel((.07,.12,.06),F,k,(0,-.12,-.03)); kugel(.028,R,k,(0,-.245,-.02))
        for sg in(-1,1): kugel((.075,.025,.08),F,k,(sg*.11,.02,.1)); kugel((.05,.015,.055),R,k,(sg*.11,-.005,.1)); kugel(.035,mat('fbf8f2',.15),k,(sg*.05,-.105,.045)); kugel(.02,mat('0a0a0c',.1),k,(sg*.05,-.135,.047)); [rohr([(sg*.04,-.2,-.03+.015*j),(sg*.17,-.2,-.05+.045*j)],.003,mat('f4f4f0'),k) for j in(-1,0,1)]; kugel((.055,.1,.03),R,s.w,(sg*.08,-.06,.02))
        kasten((.03,.01,.045),mat('fbf8f2',.3),k,(0,-.2,-.09),.004); s.arm=[rohr([(0,0,0)]*5,[.035,.03,.027,.025,.03],F,s.w) for _ in(0,1)]; s.schw=rohr([(0,.1,.05),(.12,.25,.03),(.3,.25,.05),(.42,.15,.12),(.46,.1,.25)],[.03,.025,.018,.012,.004],R,s.w)
    def setz(s,p,rot=0,t=0,g=1.,rx=0,arme=.0,nick=0): s.w.location=p; s.w.rotation_euler=(rx,0,rot); s.w.scale=(g,)*3; s.kopf.rotation_euler=(nick,.1*sin(t*8),0); [setz(o,bogen(V((sg*.11,-.04,.29)),V((sg*.22,-.1,.27+.1*arme)),V((sg*(.12+.12*arme),-.16,.24+.35*arme+.03*sin(t*18+sg))),5)) for sg,o in zip((-1,1),s.arm)]
def puppe(c,haut='e3a27e',hose='f4efe2',hut=None,haar='3a2416',arme=False):   # billige Figur aus wenigen Teilen, schaut nach -y; mit klonp vervielfachen
    g=leer(); H=mat(haut,.5,.2); dreh(weich([(0,.5),(.24,.52),(.29,.7),(.24,1.0),(.1,1.2),(0,1.22)],3),mat(c,.85),g,18); kugel((.27,.25,.3),H,g,(0,0,1.45),n=18); kugel((.06,.07,.055),H,g,(0,-.26,1.43),n=10)
    for sg in(-1,1): kugel((.055,.03,.065),mat('fbf8f2',.2),g,(sg*.095,-.215,1.52),n=10); kugel((.026,.02,.03),mat('0a0a0c',.1),g,(sg*.095,-.243,1.52),n=8); rohr([(sg*.12,0,.55),(sg*.12,0,.05)],[.12,.075],mat(hose,.85),g); kugel((.085,.15,.06),mat('2a1c14',.4),g,(sg*.12,-.05,.05),n=10); rohr([(sg*.2,0,1.08),(sg*.42,-.06,1.32),(sg*.4,-.12,1.66)] if arme else [(sg*.2,0,1.08),(sg*.36,-.06,.85),(sg*.3,-.22,.72)],[.07,.06,.065],H if not hut else mat(c,.85),g)
    if hut=='stroh': dreh([(0,1.86),(.2,1.86),(.21,1.72),(.36,1.71),(.36,1.69),(.0,1.69)],mat('e6cf94',.8),g,20); dreh([(.215,1.73),(.212,1.79)],mat('8a1f1c',.6),g,20)
    elif hut=='melone': dreh(weich([(0,1.92),(.18,1.88),(.24,1.72),(.35,1.7),(.35,1.68),(0,1.68)],3),mat('2a2422',.8),g,20)
    elif hut=='dutt': kugel((.29,.27,.24),mat(haar,.9),g,(0,.05,1.58),n=16); kugel(.13,mat(haar,.9),g,(0,.03,1.86),n=12)
    else: kugel((.285,.265,.2),mat(haar,.9),g,(0,.045,1.62),n=16)
    dreh([(0,-.02),(.06,0),(0,.0)],mat('6b1a12',.5),g,12).matrix_basis=Matrix.Translation((0,-.262,1.33))@Matrix.Rotation(pi/2,4,'X')
    return g
def klonp(v,p,rot=0,s=1.):
    g=leer(); g.location=p; g.rotation_euler=(0,0,rot); g.scale=(s,)*3
    for c in v.children: k=c.copy(); AKT[0].objects.link(k); k.parent=g
    return g
def totenkopf(par,p,g=1.,c='f7f4ea'):
    q=leer(par); q.location=p; q.scale=(g,)*3; W=mat(c,.6); D=mat('0c0c10',.6); [rohr([(-.09*s,.0,-.1),(.09*s,.0,.0)],.013,W,q) for s in(-1,1)]; kugel((.062,.014,.06),W,q,(0,-.01,.02)); kasten((.062,.02,.045),W,q,(0,-.01,-.035),.01); [kugel((.018,.01,.02),D,q,(s*.024,-.022,.02),n=10) for s in(-1,1)]; kugel((.008,.01,.01),D,q,(0,-.022,-.008),n=8); return q
def apfel(par=None,c='d6302a'):
    g=leer(par); dreh(weich([(0,.055),(.04,.075),(.085,.05),(.095,0),(.07,-.06),(.03,-.08),(0,-.07)]),mat(c,.25,.1,noise=.15,skal=20),g,24); rohr([(0,0,.05),(.015,0,.12)],.007,mat('4a2d18'),g); o=kugel((.045,.01,.022),mat('5a9a3a',.6),g,(.05,0,.11),n=10); return g
# ---------- Luftfracht (ab `paket`): Holzkiste mit abnehmbarer Front, Frachtflugzeug, Laderaum
class Kiste:   # Ursprung unten in der Mitte, 1.9 breit, 1.24 tief, 1.9 hoch; Front zeigt nach -y
    def __init__(s,c='b98a52',schrift='FARBE',B=1.9,D=1.24,H=1.9):
        s.w=T=leer(); m=[mat(x,.75,noise=.28,skal=7) for x in(c,'ad7f49','c4965d')]; K=mat('8f6536',.75,noise=.25,skal=8); s.H=H; n=5; q=H/n
        for i in range(n): z=q*(i+.5); kasten((B,.05,q-.012),m[i%3],T,(0,D/2,z),.01); [kasten((.05,D,q-.012),m[(i+1)%3],T,(sg*B/2,0,z),.01) for sg in(-1,1)]
        kasten((B,D,.06),K,T,(0,0,.03),.01); [kasten((.11,.07,H),K,T,(sg*(B/2-.03),D/2+.03,H/2),.01) for sg in(-1,1)]; [kasten((.07,.11,H),K,T,(sg*(B/2+.03),y,H/2),.01) for sg in(-1,1) for y in(-D/2+.05,D/2-.05)]
        s.front=F=leer(T); F.location=(0,-D/2,0); [kasten((B,.05,q-.012),m[(i+2)%3],F,(0,0,q*(i+.5)),.01) for i in range(n)]; [kasten((.13,.05,H),K,F,(sg*(B/2-.05),-.04,H/2),.01) for sg in(-1,1)]; [kasten((B-.2,.05,.12),K,F,(0,-.04,z),.01) for z in(.08,H-.08)]
        S_=mat('23232a',.7); s.text=[text(b,.42,S_,F,(-.6+1.2*i/(len(schrift)-1),-.045,1.12),tief=.006) for i,b in enumerate(schrift)]; s.pfeil=leer(F); [(mesh([(x-.13,-.045,.62),(x+.13,-.045,.62),(x,-.045,.82)],[(0,1,2)],S_,s.pfeil,False),kasten((.09,.01,.26),S_,s.pfeil,(x,-.04,.5),0)) for x in(-.6,.6)]; text('OBEN',.24,S_,s.pfeil,(0,-.045,.56),tief=.006)
        s.kopf=[]; s.dec=E=leer(T); E.location=(0,D/2,H); [kasten((B+.08,D/4-.01,.06),m[i%3],E,(0,-D/4*(i+.5),.03),.01) for i in range(4)]; [kasten((.12,D,.05),K,E,(sg*.7,-D/2,.08),.01) for sg in(-1,1)]
    def setz(s,p=(0,0,0),rot=(0,0,0),deckel=0.,front=True,g=1.): s.w.location=p; s.w.rotation_euler=rot; s.w.scale=(g,)*3; s.dec.rotation_euler=(-deckel,0,0); [setattr(o,'hide_render',not front) for o in s.front.children_recursive]
class Flieger:   # Nase +x, Rumpfmitte im Ursprung, rund 8 lang
    def __init__(s,c='d8442e',name='LUFTPOST'):
        s.w=T=leer(); W=mat('f2f2ee',.25); R=mat(c,.3); D=mat('1d2733',.08); G=mat('b9bfc6',.25,metall=.7)
        o=dreh(weich([(0,-4.2),(.12,-4.1),(.3,-3.3),(.56,-2.),(.6,-1),(.6,1.6),(.58,2.6),(.44,3.3),(.2,3.72),(0,3.82)],4),W,T,36); o.rotation_euler=(0,pi/2,0)
        o=dreh([(.606,-2.),(.608,2.4)],R,T,36,1,1); o.rotation_euler=(0,pi/2,0); o.scale=(.24,1,1); o.location=(0,0,-.13)
        pr=lambda P,d,m,ach:mesh([tuple(V(p)+V(ach)*sg*d) for sg in(-1,1) for p in P],[(0,1,2,3),(7,6,5,4)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],m,T,False)
        for sg in(-1,1):
            pr([(1.1,sg*.4,-.22),(-.6,sg*.4,-.22),(-1.7,sg*4.0,.1),(-1.1,sg*4.0,.1)],.05,W,(0,0,1)); pr([(-3.2,sg*.15,.2),(-3.9,sg*.15,.2),(-4.3,sg*1.4,.3),(-3.95,sg*1.4,.3)],.035,W,(0,0,1))
            for y,x in((1.5,.3),(2.7,-.35)): q=dreh([(.0,-.4),(.15,-.42),(.2,.1),(.21,.42),(.16,.44),(.13,.3),(0,.3)],G,T,20); q.rotation_euler=(0,pi/2,0); q.location=(x,sg*y,-.34)
            [kugel((.07,.02,.09),D,T,(-1.9+.32*i,sg*.585,.16),n=10) for i in range(13)]; kugel((.16,.05,.1),D,T,(3.1,sg*.4,.2),n=14)
        pr([(-3.0,0,.3),(-3.9,0,.25),(-4.45,0,1.7),(-3.95,0,1.7)],.05,R,(0,1,0)); text(name,.23,W,T,(.2,-.615,-.13),tief=.004); kugel((.22,.33,.12),D,T,(3.12,0,.33),n=16)
        s.rad=leer(T); [(rohr([(x,y,-.5),(x,y,-.95)],.05,G,s.rad),setattr(dreh([(0,-.07),(.17,-.07),(.17,.07),(0,.07)],mat('17171a',.7),s.rad,18),'matrix_basis',Matrix.Translation((x,y,-.98))@Matrix.Rotation(pi/2,4,'X'))) for x,y in((2.6,0),(-.5,.55),(-.5,-.55))]
    def setz(s,p,rot=(0,0,0),g=1.,rad=True): s.w.location=p; s.w.rotation_euler=rot; s.w.scale=(g,)*3; [setattr(o,'hide_render',not rad) for o in s.rad.children_recursive]
def laderaum(L=7.,R=2.5,zm=1.05):   # hintere Rumpfhälfte mit Spanten, Netz, runden Fenstern; gibt die Fensterscheiben zurück
    n=18; W=[-.35+(pi+.1)*i/n*.62 for i in range(n+1)]; P=lambda a,r:(r*cos(a),zm+r*sin(a)); m=mat('8d97a3',.5,noise=.05,skal=4); G=mat('5d6671',.4,metall=.4)
    mesh([(x,*P(a,R)) for x in(-L,L) for a in W],[(i,i+1,i+n+2,i+n+1) for i in range(n)],m); flaeche_=mesh([(-L,-4,0),(L,-4,0),(L,2.6,0),(-L,2.6,0)],[(0,1,2,3)],mat('6b7078',.6,noise=.1,skal=6),None,False)
    [rohr([(x,*P(a,R-.05)) for a in W],.07,G) for x in [-L+1.4*i for i in range(int(2*L/1.4)+1)]]; [rohr([(-L,*P(a,R-.1)),(L,*P(a,R-.1))],.035,G) for a in(.12,.95,1.45)]; F=[]
    for x in(-3.5,-.7,.7,3.5): kugel((.36,.06,.4),G,None,(x,P(.5,R)[0]-.05,P(.5,R)[1])).rotation_euler=(.5,0,0); f=kugel((.29,.07,.33),mat('9fd4ff',.3,licht=1.6),None,(x,P(.5,R)[0]-.085,P(.5,R)[1]-.02)); f.rotation_euler=(.5,0,0); F.append(f)
    return F
def dose(par=None,c='4f8f4a'):
    g=leer(par); dreh([(0,0),(.12,0),(.125,.015),(.125,.3),(.115,.31),(.115,.29),(0,.29)],mat('c9ced4',.2,metall=.8),g,28); dreh([(.127,.05),(.127,.26)],mat(c,.6),g,28); text('SUPPE',.062,mat('fbf3d8',.6),g,(0,-.13,.155),tief=.003); return g
def palme(p,s=1.):
    g=leer(); g.location=p; g.scale=(s,)*3; St=mat('8a6a48',.9,noise=.3); B=mat('4f8a3c',.8,noise=.2); rohr([(0,0,0),(.12,0,1.),(.1,0,2.),(.3,0,3.)],[.14,.11,.1,.09],St,g)
    for i in range(9): a=2*pi*i/9; P=[V((.3+cos(a)*r_,sin(a)*r_,3.+.45*sin(r_*1.9)-.32*r_*r_)) for r_ in(0,.35,.75,1.15,1.5)]; q=V((-sin(a),cos(a),0)); vs=[tuple(p_+q*w*sg-V((0,0,.05*abs(sg)))) for p_,w in zip(P,(.05,.2,.24,.16,.01)) for sg in(-1,0,1)]; mesh(vs,[(3*k+j,3*k+j+1,3*k+j+4,3*k+j+3) for k in range(4) for j in(0,1)],B,g)
    return g
def eiffelturm(p,s=1.):
    g=leer(); g.location=p; g.scale=(s,)*3; m=mat('7d6a58',.7); [rohr([(sx*1.5,sy*1.5,0),(sx*.95,sy*.95,1.3),(sx*.55,sy*.55,2.8),(sx*.22,sy*.22,5.),(0,0,8.)],[.2,.16,.13,.1,.06],m,g) for sx in(-1,1) for sy in(-1,1)]; [kasten((w,w,.16),m,g,(0,0,z),.02) for w,z in((2.3,1.3),(1.35,2.8),(.6,5.))]; rohr([(0,0,7.9),(0,0,9)],.04,m,g)
    [rohr([(-w*1.*sg,-w,z),(v*sg,-v,y)],.05,m,g) for w,v,z,y in((.95,.55,1.35,2.7),(.55,.3,2.9,4.1),(.4,.2,3.6,5.)) for sg in(-1,1)]; rohr([(1.25*cos(a),-1.3,.35+.85*sin(a)) for a in [pi*i/14 for i in range(15)]],.06,m,g); return g
def glockenturm(p,s=1.):   # Londoner Uhrturm
    g=leer(); g.location=p; g.scale=(s,)*3; m=mat('b59a66',.85,noise=.15,skal=5); d=mat('8f7748',.85); kasten((1.5,1.5,6),m,g,(0,0,3),.03); [kasten((.09,.06,5.8),d,g,(x,-.77,3),.01) for x in(-.55,-.2,.2,.55)]; kasten((1.8,1.8,1.6),m,g,(0,0,6.7),.04); o=dreh([(0,-.05),(.62,-.05),(.62,.05),(0,.05)],mat('fbf6e2',.4,licht=.5),g,32); o.matrix_basis=Matrix.Translation((0,-.92,6.7))@Matrix.Rotation(pi/2,4,'X')
    rohr([(0,-1.,6.7),(0,-1.,7.15)],.035,mat('1b1b1f'),g); rohr([(0,-1.,6.7),(.28,-1.,6.6)],.045,mat('1b1b1f'),g); q=dreh([(1.35,7.5),(.75,8.3),(.7,8.6),(.0,10.)],mat('5a6a62',.6),g,4); q.rotation_euler=(0,0,pi/4); return g
