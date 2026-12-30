# Wettergewalten und Natur für die 3D-Filme: böse Wolke, Blitz, Röntgen-Skelett, Feuer, Tannen, Truck
from szene3d import *
class Wolke:
    def __init__(s,c='566072'):
        s.w=leer(); m=mat(c,1,noise=.12,skal=3)
        for x,y,z,r_ in((0,0,0,.62),(.62,.05,-.08,.46),(-.62,.05,-.08,.48),(.3,.05,.38,.45),(-.34,.05,.36,.42),(1.05,.1,-.18,.3),(-1.08,.1,-.18,.31),(.3,-.1,-.25,.42),(-.32,-.1,-.25,.42)): kugel(r_,m,s.w,(x,y,z))
        s.auge=[]
        for sg in(-1,1): e=leer(s.w); e.location=(sg*.24,-.56,.1); kugel((.15,.09,.17),mat('fbf8f2',.15),e); p=kugel((.065,.03,.075),mat('0a0a0c',.1),e,(0,-.08,0)); s.auge.append(p); rohr([(-sg*.17,-.09,.09),(0,-.12,.16),(sg*.17,-.08,.27)],[.05,.055,.02],mat('252b36',.9),e)
        s.mund=kugel((.24,.06,.1),mat('2a0d12',.5),s.w,(0,-.64,-.24)); s.zahn=[dreh([(0,-.09),(.035,0),(0,.01)],mat('fbf8f2',.3),s.w,8) for _ in range(4)]
    def setz(s,pos,rot=0,g=1.,blick=(0,-.4),auf=.5,an=True,t=0):
        s.w.location=V(pos)+V((0,0,.05*sin(t*2.3))); s.w.rotation_euler=(0,.05*sin(t*3),rot); s.w.scale=(g*(1+.03*sin(t*5)),g,g*(1-.03*sin(t*5))); zeig(s.w,an)
        for p in s.auge: p.location=(.07*blick[0],-.08,.08*blick[1])
        s.mund.scale=(.26,.06,.05+.11*auf)
        for i,z in enumerate(s.zahn): z.location=(-.15+.1*i,-.7,-.24+(.05+.11*auf)*.75)
class Blitz:
    def __init__(s):
        s.w=leer(); m=mat('e8f4ff',licht=30); s.a=rohr([(0,0,0)]*13,.05,m,s.w); s.b=[rohr([(0,0,0)]*5,.02,m,s.w) for _ in range(4)]; s.k=kugel(.16,m,s.w); s.l=licht('POINT',(0,0,0),(0,0,-1),0,'cfe6ff',.3)
    def aus(s): zeig(s.w,False); s.l.data.energy=0
    def setz(s,a,b,n,dick=1.,e=900):
        zeig(s.w,True); r=random.Random(n); a,b=V(a),V(b); L=(b-a).length; dick*=min(1,.35+L/6); P=[a.lerp(b,i/12)+V((r.uniform(-1,1),r.uniform(-.4,.4),r.uniform(-.3,.3)))*L*.05*(0<i<12) for i in range(13)]
        if L<2.4:   # kurzer Weg: klares Zickzack ohne Äste
            K=[a]+[a.lerp(b,q/4)+V(((-1)**(q+n)*.2,0,.06*(-1)**q)) for q in(1,2,3)]+[b]; P=[K[min(3,i//3)].lerp(K[min(3,i//3)+1],(i-3*min(3,i//3))/3) for i in range(13)]
        setz(s.a,P,[dick*mix(.085,.045,i/12) for i in range(13)])
        for o in s.b: i=r.randint(2,9); d=V((r.choice((-1,1))*r.uniform(.5,1),0,-r.uniform(.4,.9)))*L*.07; q=P[i]; setz(o,[q+d*j+V((0,0,r.uniform(-.1,.1)))*(j>0) for j in range(5)],[dick*.035*(1-j/4.4)*(L>=2.4) for j in range(5)])
        s.k.location=b; s.k.scale=(.16*dick,)*3; s.l.location=b+V((0,-.9,.4)); s.l.data.energy=e
class Skelett:   # Knochen in einer Figur, bei Blitzschlag sichtbar
    def __init__(s,F):
        s.F=F; s.haut=[o for o in F.w.children_recursive if o.type!='EMPTY']; m=mat('f3f7ff',.5,licht=1.6); D=mat('05070c',.9); k=F.kopf; K=F.k; n=len(F.w.children_recursive)
        kugel((.27,.25,.28),m,k,(0,0,.05)); kugel((.17,.17,.13),m,k,(0,-.05,-.2)); [kugel((.085,.06,.095),D,k,(sg*.11,-.21,.05)) for sg in(-1,1)]; kugel((.035,.04,.05),D,k,(0,-.245,-.075)); kasten((.24,.05,.1),D,k,(0,-.215,-.195),.01); [kasten((.036,.05,.038),m,k,(-.09+.045*i,-.228,-.195+z),.005) for i in range(5) for z in(-.024,.024)]
        rohr([(0,.02,.62),(0,.05,.9),(0,.02,1.35)],.035,m,K); [rohr([(r_*cos(a),-.03+r_*.75*sin(a),z+.03*sin(a)) for a in [-pi*.5+.14+(2*pi-.28)*i/16 for i in range(17)]],.02,m,K) for r_,z in((.2,1.2),(.235,1.1),(.245,1.0),(.225,.9))]; rohr([(-.24,-.02,1.26),(0,-.1,1.25),(.24,-.02,1.26)],.024,m,K); kugel((.2,.1,.09),m,K,(0,0,.66))
        s.arm=[rohr([(0,0,0)]*11,.03,m,K) for _ in(0,1)]; s.bein=[rohr([(0,0,0)]*11,.036,m,F.w) for _ in(0,1)]; [rohr([(0,0,.05),(x*.6,-.02,-.02),(x,-.03,-.1)],.014,m,h) for h in F.hand for x in(-.07,-.035,0,.035,.07)]; [kugel((.06,.15,.04),m,g,(0,-.06,.05)) for g in F.schuh]
        F.sk=s; s.kn=[o for o in F.w.children_recursive if o not in s.haut and o.type!='EMPTY']; s.an(False)
    def an(s,j,beine=True):
        for o in s.haut: o.hide_render=j
        for o in s.kn: o.hide_render=not j
        if not beine: [setattr(o,'hide_render',True) for o in s.bein+[c for g in s.F.schuh for c in g.children]]
        if j:
            for A,B in((s.arm,s.F.arm),(s.bein,s.F.bein)):
                for a,b in zip(A,B): P=[tuple(p.co)[:3] for p in b.data.splines[0].points]; g=1.; setz(a,P,[.03*(1.7 if i in(0,5,10) else 1) for i in range(11)])
class Feuer:
    def __init__(s,n=34): f=weich([(0,-.5),(.42,-.25),(.5,.05),(.3,.5),(0,1.25)],4); s.T=[Teile(n,None,dreh(f,mat('ff4a00',licht=1.5),None,12)),Teile(n//2,None,dreh(f,mat('ffb000',licht=2.6),None,12))]
    def setz(s,p,t=0,br=.22,h=.6,g=.13,n=1.):   # p: Fußpunkt oder None
        for j,T in enumerate(s.T):
            def f(i,z):
                if z[6]>n: return None
                q=(z[0]+t*(1.5+z[3]))%1; a=2*pi*z[1]; r_=br*math.sqrt(z[2])*(1-.75*q); return V(p)+V((cos(a)*r_+.05*sin(t*9+i)*q,sin(a)*r_-j*.05,q*h*(1-.3*j))),g*(1.1-q)*(.7+.6*z[4])*(1-.35*j),(0,.3*sin(t*11+i),0)
            T.setz(f if p is not None else None)
def tanne(p,s,m,st): g=leer(); g.location=p; g.scale=(s,)*3; rohr([(0,0,0),(0,0,1)],.13,st,g); [dreh([(0,z+1.15*k),(.3*k,z+.62*k),(.95*k,z),(.3*k,z+.1*k),(0,z+.1*k)],m,g,11) for z,k in((.7,1.),(1.45,.8),(2.1,.6),(2.65,.4))]; return g
class Truck:   # Front +x, Fahrer sitzt bei x=-.05
    def __init__(s,c='4f7f58',schild='RANGER'):
        s.w=T=leer(); G=mat(c,.2); S_=mat('17171a',.25); C=mat('d5d9de',.12,metall=1); W=mat('f0ead8',.3)
        kasten((3.7,1.35,.42),G,T,(0,0,.62),.1); kasten((1.15,1.15,.42),G,T,(1.2,0,1.0),.14); kasten((1.25,1.36,.5),G,T,(.0,0,1.02),.08); kasten((1.38,1.44,.13),W,T,(-.02,0,2.24),.06); [kasten((.07,.07,1.02),G,T,(x,y,1.72),.02) for x in(.6,-.6) for y in(-.63,.63)]; kasten((.07,1.3,.6),G,T,(-.62,0,1.5),.02)
        [kasten(g,G,T,p,.03) for g,p in(((1.25,.08,.45),(-1.25,-.64,1.0)),((1.25,.08,.45),(-1.25,.64,1.0)),((.08,1.3,.45),(-1.86,0,1.0)))]; kasten((3.72,1.38,.07),W,T,(0,0,.83),.01); s.rad=[]
        l=licht('POINT',(.62,-.25,2.1),(0,0,0),26,'ffe2b8',.2); l.parent=T
        for x in(1.2,-1.2):
            for y in(-.68,.68): k=kugel((.5,.15,.42),G,T,(x,y,.6),halb=True); g=leer(T); g.location=(x,y,.38); q=dreh([(0,-.08),(.32,-.09),(.38,-.05),(.38,.05),(.32,.09),(0,.08)],mat('101012',.7),g); q.rotation_euler=(pi/2,0,0); [setattr(dreh([(0,-.12),(.18,-.1),(.21,-.08)],C,g),'rotation_euler',(pi/2*z,0,0)) for z in(1,-1)]; [kasten((.05,.25,.3),mat('8d9298',.3,metall=.8),g,(0,0,0),0,(0,a,0)) for a in(0,1.05,2.1)]; s.rad.append(g)
        for y in(-.42,.42): kugel((.08,.14,.14),C,T,(1.78,y,1.02)); kugel((.05,.115,.115),mat('fff2c4',licht=9),T,(1.83,y,1.02))
        [kasten((.03,.03,.3),C,T,(1.79,-.2+.08*i,1.0),0) for i in range(6)]; kasten((.1,1.5,.13),C,T,(1.95,0,.52),.04); text(schild,.19,W,T,(-.02,-.7,1.08)); rohr([(.5,-.3,1.3),(.35,-.3,1.38)],.02,S_,T); L=rohr([(.33+.05*sin(a),-.3+.17*cos(a),1.42+.16*sin(a)) for a in [2*pi*i/20 for i in range(21)]],.02,S_,T)
    def setz(s,x,y=0,rz=0,t=0,n=0,z=0): s.w.location=(x,y,z+.02*sin(t*30)); s.w.rotation_euler=(0,n,rz); [setattr(g,'rotation_euler',(0,x/.38,0)) for g in s.rad]
def regen(t,x=3,y0=-2.5,y1=4,h=5): return lambda i,z:(V(((z[0]-.5)*2*x-.6*((z[3]+t*2.2)%1),mix(y0,y1,z[1]),h*(1-(z[3]+t*2.2)%1))),(.006,.006,.13),(0,.12,0))
