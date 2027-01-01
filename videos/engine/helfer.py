# Gemeinsame Grundlage für neue 3D-Filme: Licht, Teilchen, Gesichter, Kamerafahrten, Wolken, Bäume.  from helfer import *
from requisiten import *; import szene3d as Z
start(); sc=Z.sc
def fig(n,**k): kulisse(n); return Figur(**k)
def frisur(f,c,zopf=False):
    A=mat(c,.9,noise=.3,skal=80); k=f.kopf; [kugel((.12,.13,.2),A,k,(sg*.29,.06,-.08)) for sg in(-1,1)]; o=kugel((.34,.32,.3),A,k,(0,.05,.12),halb=True); o.rotation_euler=(-.35,0,0)
    if zopf: [(kugel((.13,.11,.17),A,k,(sg*.4,.05,.1)),kugel(.055,mat('ff5a8a',.4),k,(sg*.32,.03,.16))) for sg in(-1,1)]
    else: kugel(.17,A,k,(0,.1,.42))
def brille(f,c='2a1c14'):   # große 80er-Brille
    g=leer(f.kopf); R=mat(c,.25); g.location=(0,-.325,.07)
    for sg in(-1,1): rohr([(sg*.118+.108*cos(a),.045*abs(cos(a))*(1 if cos(a)*sg>0 else .2),.098*sin(a)) for a in [2*pi*i/24 for i in range(25)]],.014,R,g); rohr([(sg*.225,.04,.01),(sg*.3,.16,.02),(sg*.325,.32,.0)],.012,R,g)
    rohr([(-.02,.0,.02),(0,-.012,.03),(.02,0,.02)],.012,R,g); return g
kulisse('immer'); RAU=Teile(30,rauch('4a4644',.6)); STA=Teile(64,rauch('d0a566',.75)); NEB=Teile(44,rauch('dfe5ea',.42)); KON=Teile(70,mat('ffd24a',.3,metall=.3,licht=.4),kasten((1,.2,1.5),mat('ffd24a',.3,metall=.3,licht=.4),rund=0)); KO2=Teile(50,mat('e8433a',.4,licht=.3),kasten((1,.2,1.5),mat('e8433a',.4,licht=.3),rund=0)); SW=Teile(40,mat('9fdcff',.05,alpha=.85,licht=.3)); STE=Teile(12,mat('ffe14a',licht=4)); WHI=Teile(30,mat('ffffff',licht=1.2)); FET=Teile(44,mat('ff6a4a',.4,licht=.2),kasten((1,.15,.7),mat('ff6a4a',.4,licht=.2),rund=0)); FUN=Teile(50,mat('ffe9a0',licht=6))
TEILE=[RAU,STA,NEB,KON,KO2,SW,STE,WHI,FET,FUN]
sd=bpy.data.lights.new('sonne','SUN'); sd.color=lin('ffe2b0')[:3]; SOL=neu('sonne',sd); SOL.rotation_euler=V((.45,.75,-.8)).to_track_quat('-Z','Y').to_euler(); FU=licht('AREA',(3.5,-6,4),(0,0,1),300,'dfe6ff',3)
r=random.Random(3); nx,ny=60,40; hue=lambda m,f=1.: mesh([(-40+80*i/nx,-9+42*j/ny,max(0,(-9+42*j/ny)-5)*.05*f+.12*sin(i*.9+j*.5)*cl((-9+42*j/ny-4)/4)) for j in range(ny+1) for i in range(nx+1)],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m)
def dielen(x0,x1,y0,y1,b,c):
    q=random.Random(1); C=[mat('%02x%02x%02x'%tuple(min(255,int(int(c[i:i+2],16)*f)) for i in(0,2,4)),.55,noise=.2,skal=12) for f in(.86,.95,1.04,1.12)]
    for i in range(int((x1-x0)/b)): kasten((b-.012,y1-y0,.05),q.choice(C),None,(x0+b*(i+.5),(y0+y1)/2,-.025),.006)
def laubbaum(c,hoch=1.4,st='6b4a2c'):
    m=mat(c,.9,noise=.35,skal=6); g=leer(); g.location=(0,0,-60); rohr([(0,0,0),(.05,0,.7),(0,0,hoch)],[.16,.12,.1],mat(st,.9,noise=.3),g); [kugel(q,m,g,(p[0],p[1],p[2]+hoch-1.4),n=14) for q,p in((.75,(0,0,2.0)),(.55,(.55,.1,1.7)),(.55,(-.55,0,1.75)),(.5,(.2,-.2,2.5)))]; return g
kulisse('WK'); WM=mat('ffffff',1,licht=.25); WKS=[]
for i in range(11): g=leer(); [kugel((q,q*.8,q*.7),WM,g,p,n=14) for q,p in((.8,(0,0,0)),(.55,(.75,0,-.1)),(.6,(-.75,.1,-.08)),(.5,(.3,.1,.38)))]; WKS.append(g)
def himmel(t,vx=0.,vz=0.,n=11,z0=2.):   # Wolken rundum; vz>0: wir sinken, Wolken steigen
    for i,g in enumerate(WKS):
        zeig(g,i<n); near=i%4==3; w=13 if not near else 7.; h=20 if not near else 12; x=((i*7.3+t*vx*(.6+.09*i))%w)-w/2; z=((i*5.9+t*vz*(.7+.07*i)*(1.7 if near else 1))%h)-h/2+z0; g.location=(x+(0 if not near else (1.6 if x>0 else -1.6)),(8+2.2*(i%5)) if not near else 1.5,z); g.scale=((1.+.25*(i%3))*(1 if not near else .55),)*3
def drauf(o,p,rot=(0,0,0),an=True): o.location=p; o.rotation_euler=rot; zeig(o,an)
def gluck(t): return .5+.5*sin(t*13)
def kopfp(f,z=.36): return wm(f.kopf)@V((0,0,z))
def licht_(tag=1.,f=1.): sd.energy=3.6*tag; FU.data.energy=380*f*mix(1,tag,.4 if tag>.1 else 1)
def kamf(t,d,u,a,b,z,l,wack=0,zb=None,roll=0): k=S(0,d,u); kam(mix(a,b,k),mix(z,zb or z,k),l,wack=wack,t=t,roll=roll)
ANGST=dict(mund=(.13,.13,-.7),lid=0,braue=(1.6,-.5)); BAFF=dict(mund=(.035,.07,-.1),lid=(.12,.12)); MATT=dict(mund=(.1,.11,-.3),lid=.45,braue=(.9,-.7)); FROH=dict(mund=(.09,.16,1),lid=.12,braue=(.9,.1)); FRECH=dict(mund=(.03,.15,1),lid=(.35,.2),braue=(.1,.6)); WUT=dict(mund=(.11,.13,-.8),lid=.1,braue=(-.7,1.3)); TRAU=dict(mund=(.02,.1,-.9),lid=.3,braue=(1.1,-1.))
def rede(u,d=1.): return (.03+.1*gluck(u*.8),.15,d)
def schweiss(f,t,n=1.): h=kopfp(f,.1); SW.setz(lambda i,z:(h+V(((.3+.35*((z[0]+t*1.3)%1))*cos(6.3*z[1]),-.12+(.3+.35*((z[0]+t*1.3)%1))*sin(6.3*z[1])*.7,.2-.9*((z[0]+t*1.3)%1)**2)),.024) if z[4]<n*.55 else None)
def konf(t,u=9,y=-.8): [T.setz(lambda i,z:(V(((z[0]-.5)*3.8+.12*sin(t*3+i),y+z[1]*2.2,4.4-((z[2]+t*.45)%1)*4.4)),.03,(t*4+i,t*3+i,i)) if u>z[3]*.4 else None) for T in(KON,KO2)]
def stern5(p,t,r_=.35,n=5,g=.05): STE.setz(lambda i,z:(V(p)+V((r_*cos(t*5+i*2*pi/n),.1*sin(t*5+i),.1*sin(t*5+i*2*pi/n))),g) if i<n else None)
def pop(u,T=0,d=.18): v=u-T; return .001 if v<=0 else min(1,v/d)*(1+.35*exp(-v*8)*sin(v*22))
def stoss(u,T,a=1.,f=8): return a*exp(-max(0,u-T)*f)*(u>T)
def schwenk(a,b,n=1.): return dict(hl=a,hr=b)
def lichtweg(SCHs): pass
