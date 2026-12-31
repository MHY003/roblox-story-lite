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
