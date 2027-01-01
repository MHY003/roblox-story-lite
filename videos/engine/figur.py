# 3D-Figuren und Requisiten für Blender (bpy): Figuren mit Mimik, biegsamen Armen/Beinen, alles pro Bild frei stellbar.
import bpy,math,random
from mathutils import Vector as V,Matrix,Euler
sin,cos,pi,exp=math.sin,math.cos,math.pi,math.exp
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def S(a,b,t): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def mix(a,b,k): return a+(b-a)*k if not isinstance(a,(tuple,list)) else tuple(x+(y-x)*k for x,y in zip(a,b))
def feder(t,f=3.,d=6.): return 0 if t<0 else 1-exp(-d*t)*cos(2*pi*f*t)       # 0 -> 1 mit Überschwingen
def huepf(t,f): return abs(sin(pi*f*t))
def lin(h): h=h.lstrip('#'); return tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (0,2,4)))+(1,)
M={}
def mat(c,rauh=.6,sss=0,metall=0,licht=0,noise=0,alpha=1,skal=30):
    k=(c,rauh,sss,metall,licht,noise,alpha,skal)
    if k in M: return M[k]
    m=bpy.data.materials.new(c); m.use_nodes=True; n=m.node_tree; p=n.nodes['Principled BSDF']; I=p.inputs; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=rauh; I['Metallic'].default_value=metall; I['Alpha'].default_value=alpha
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.04,.02)
    if licht: I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=licht
    if noise:   # leichte Farb- und Reliefunruhe, damit nichts nach Plastik aussieht
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=skal; t.inputs['Detail'].default_value=3; co=n.nodes.new('ShaderNodeTexCoord'); n.links.new(co.outputs['Object'],t.inputs['Vector'])
        r=n.nodes.new('ShaderNodeMix'); r.data_type='RGBA'; a=lin(c); r.inputs[6].default_value=tuple(x*(1-noise) for x in a[:3])+(1,); r.inputs[7].default_value=tuple(min(1,x*(1+noise)+noise*.01) for x in a[:3])+(1,); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[2],I['Base Color'])
        b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.02; n.links.new(t.outputs[0],b.inputs['Height']); n.links.new(b.outputs[0],I['Normal'])
    M[k]=m; return m
def rauch(c,dichte=.4,licht=.0):   # Kugel mit weichem Rand
    m=bpy.data.materials.new('rauch'); m.use_nodes=True; n=m.node_tree; I=n.nodes['Principled BSDF'].inputs; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=1; I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=licht
    l=n.nodes.new('ShaderNodeLayerWeight'); l.inputs[0].default_value=.5; a=n.nodes.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[0].default_value=1; n.links.new(l.outputs['Facing'],a.inputs[1]); b=n.nodes.new('ShaderNodeMath'); b.operation='POWER'; b.inputs[1].default_value=2.2; n.links.new(a.outputs[0],b.inputs[0]); q=n.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=dichte; n.links.new(b.outputs[0],q.inputs[0]); n.links.new(q.outputs[0],I['Alpha']); return m
def wm(o):   # Weltlage direkt berechnet, ohne Blenders (manchmal veraltete) Auswertung
    m=o.matrix_basis.copy()
    while o.parent: o=o.parent; m=o.matrix_basis@m
    return m
AKT=[None]   # Kulisse, zu der neue Objekte gehören
def neu(name,data,par=None,m=None):
    o=bpy.data.objects.new(name,data); AKT[0].objects.link(o)
    if par: o.parent=par
    if m and data: data.materials.append(m)
    return o
def leer(par=None): return neu('leer',None,par)
def mesh(vs,fs,m,par=None,glatt=True):
    d=bpy.data.meshes.new('m'); d.from_pydata([tuple(v) for v in vs],[],fs); d.update()
    if glatt: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    return neu('m',d,par,m)
def dreh(prof,m,par=None,n=40,sx=1,sy=1):   # Drehkörper aus [(r,z)]
    vs=[];fs=[]
    for r,z in prof: vs+=[(r*sx*cos(2*pi*i/n),r*sy*sin(2*pi*i/n),z) for i in range(n)]
    for k in range(len(prof)-1): fs+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    return mesh(vs,fs,m,par)
def weich(prof,k=5):   # Catmull-Rom durch die Profilpunkte
    P=[prof[0]]+list(prof)+[prof[-1]]; o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(k):
            t=i/k; o.append(tuple(max(0 if q==0 else -99,.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3)) for q in (0,1)))
    return o+[prof[-1]]
def kugel(r,m,par=None,pos=(0,0,0),halb=False,n=28):
    R=n//2; o=dreh([(sin(pi*k/R*(.5 if halb else 1)),cos(pi*k/R*(.5 if halb else 1))) for k in range(R+1)],m,par,n); o.scale=r if isinstance(r,(tuple,list)) else (r,)*3; o.location=pos; return o
def kasten(g,m,par=None,pos=(0,0,0),rund=.02,rot=(0,0,0)):
    x,y,z=[a/2 for a in g]; o=mesh([(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,par,False); o.location=pos; o.rotation_euler=rot
    if rund: b=o.modifiers.new('b','BEVEL'); b.width=min(rund,min(g)*.45); b.segments=3; b.harden_normals=False; o.data.polygons.foreach_set('use_smooth',[True]*6)
    return o
def rohr(pts,r,m,par=None):   # r: Zahl oder Liste
    c=bpy.data.curves.new('r','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=5; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(pts)-1); o=neu('r',c,par,m); setz(o,pts,r); s.use_smooth=True; return o
def setz(o,pts,r=None):
    s=o.data.splines[0]
    for i,(p,q) in enumerate(zip(s.points,pts)):
        p.co=(*q,1)
        if r is not None: p.radius=r[i] if isinstance(r,(list,tuple)) else r
def bogen(a,b,c,n=11): return [a*(1-t)**2+b*2*t*(1-t)+c*t*t for t in (i/(n-1) for i in range(n))]
def text(s,g,m,par=None,pos=(0,0,0),rot=(pi/2,0,0),tief=.01):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=g; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=tief; o=neu('t',c,par,m); o.location=pos; o.rotation_euler=rot; return o
def licht(art,pos,ziel,e,farbe='ffffff',g=1.):
    d=bpy.data.lights.new('l',art); d.energy=e; d.color=lin(farbe)[:3]
    if art=='AREA': d.size=g
    else: d.shadow_soft_size=g
    o=neu('l',d); o.location=pos; o.rotation_euler=(V(ziel)-V(pos)).to_track_quat('-Z','Y').to_euler(); return o
HR=(.31,.29,.35)
def gesicht(x,z,off): q=1-(x/HR[0])**2-(z/HR[2])**2; return (x,-HR[1]*math.sqrt(max(.02,q))-off,z)
def ranger_hut(X,par):   # breite Krempe, Krone mit vier Dellen
    v=weich([(0,.27),(.06,.3),(.14,.27),(.235,.15),(.29,.06),(.295,.02)]); dreh(v,X,par); dreh(weich([(.28,.02),(.4,.03),(.55,.02),(.555,.035),(.4,.045),(.28,.05)],3),X,par); dreh([(.299,.03),(.292,.085)],mat('3a2416',.4),par)
class Figur:
    def __init__(s,haut='e3a27e',mantel='6b4a32',hose='2f2f38',schuh='2a1c14',haar='b9b4ab',hut='kappe',hutf='5b5248',bart=None,schal=None,krawatte=None,nase=1.,rot=0,bauch=1.,weste=None,kinnbart=False,marke=False,tier=False,sport=None):   # sport: Startnummer -> Trikot, kurze Hose, nackte Arme und Beine; 'ohne' = oben ohne, nur kurze Hose
        s.w=leer(); s.k=leer(s.w); s.kopf=leer(s.k); H=mat(haut,.5,.25); T=H if sport=='ohne' else mat(mantel,.85,noise=.22,skal=60); s.H=H; b=bauch
        s.rumpf=dreh(weich([(0,.55),(.27*b,.56),(.32*b,.66),(.335*b,.85),(.29*b,1.08),(.235,1.24),(.12,1.34),(0,1.36)]),T,s.k,sx=1,sy=.86)
        def vorn(x,z):   # Punkt auf der Bauchfläche
            P=weich([(.27*b,.56),(.32*b,.66),(.335*b,.85),(.29*b,1.08),(.235,1.24),(.12,1.34)]); r=min(P,key=lambda p:abs(p[1]-z))[0]; return (x,-.86*math.sqrt(max(.001,r*r-x*x))-.006,z)
        hemd=H if sport=='ohne' else mat(mantel,.85,noise=.22,skal=60) if tier or sport else mat('efe9dc',.8); n=8; vs=[];fs=[]
        for i in range(n+1): z=1.33-.36*i/n; w=.115*(1-i/n)+.004; vs+=[vorn(-w,z),vorn(-w/2,z),vorn(0,z),vorn(w/2,z),vorn(w,z)]
        for i in range(n): fs+=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for j in range(4)]
        mesh(vs,fs,mat(weste,.8) if weste else hemd,s.k)
        if sport and sport!='ohne': q=mat('f7f4ea',.8); kasten((.27,.02,.21),q,s.k,V(vorn(0,1.0))+V((0,-.012,0)),.01,(.16,0,0)); text(str(sport),.17,mat('1b1b22',.6),s.k,V(vorn(0,1.0))+V((0,-.03,0)),(pi/2+.16,0,0),.004)
        if sport: dreh(weich([(.268*b,.545),(.327*b,.65),(.345*b,.78),(.338*b,.8)]),mat(hose,.85,noise=.2,skal=60),s.k,sy=.88)
        for sg in(() if sport else (-1,1)): rohr([vorn(sg*(.125*(1-i/8)+.012),1.33-.37*i/8) for i in range(9)],[.03-.0015*i for i in range(9)],T,s.k)
        for z in(() if tier or sport else (.9,.78,.67)): kugel((.022,.012,.022),mat('1d1511',.35),s.k,vorn(.0,z))
        if krawatte: K=mat(krawatte,.6); kugel((.04,.03,.035),K,s.k,(0,-.2,1.27)); rohr([V(vorn(0,1.25-.04*i))+V((0,-.008,0)) for i in range(7)],[.018,.024,.03,.035,.036,.028,.006],K,s.k)
        if schal:
            K=mat(schal,.95,noise=.3,skal=50); rohr([(.17*cos(a),.15*sin(a)-.01,1.31+.015*sin(3*a)) for a in [2*pi*i/24 for i in range(25)]],.055,K,s.k); rohr([V(vorn(.08,1.28-.05*i))+V((0,-.03,0)) for i in range(7)],[.045]*6+[.05],K,s.k)
        if marke: kugel((.045,.015,.05),mat('ffd24a',.25,metall=.9),s.k,vorn(.14,1.1))
        dreh([(.105,1.28),(.1,1.42)],H,s.k)
        # Kopf
        k=s.kopf; k.location=(0,-.02,1.68); kugel(HR,H,k,n=40)
        kugel((.23,.2,.15),H,k,(0,-.035,-.2))   # Kinn/Wangen
        for sg in(-1,1): kugel((.045,.03,.07),H,k,(sg*.305,.02,-.02)); kugel((.085,.03,.06),mat('dc8a6c' if rot else haut,.6,.3),k,(sg*.165,-.213,-.095))
        kugel((.062*nase,.075*nase,.058*nase),mat('d4614a' if rot else haut,.42,.3),k,(0,-.31,-.035))
        s.auge=[]
        for sg in(-1,1):
            e=leer(k); e.location=(sg*.112,-.215,.07); kugel(.088,mat('fbf8f2',.15),e); p=leer(e); kugel((.044,.018,.044),mat('4d7fa8' if rot else '5a3a1e',.2),p,(0,-.078,0)); kugel((.026,.012,.026),mat('0a0a0c',.08),p,(0,-.089,0)); kugel(.009,mat('ffffff',.1,licht=2.),p,(.014,-.097,.016)); l=kugel(.096,H,e,halb=True); u=kugel(.094,H,e,halb=True); s.auge.append((e,p,l,u))
        A=mat(haar if bart!='schwarz' else '1c1512',.9,noise=.3,skal=80); s.braue=[rohr([(0,0,0)]*5,[.012,.02,.022,.018,.008],A,k) for _ in(0,1)]
        def streif(m): n,r=16,4; o=mesh([(0,0,0)]*((n+1)*(r+1)),[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(r) for i in range(n)],m,k); return o
        s.mund=[streif(mat('4a0f12',.5)),streif(mat('f7f1e4',.25)),streif(mat('d25a5a',.4))]; s.lippe=rohr([(0,0,0)]*17,.009,mat('8e3b30' if rot else '8a4a3a',.5),k)
        # Haare hinten und an den Seiten
        h=dreh([(sin(a),cos(a)) for a in [pi/2*i/10*1.12 for i in range(11)]],A,k,n=32); h.scale=(.332,.312,.362); h.location=(0,.03,.01); h.rotation_euler=(-.75,0,0)
        if bart: 
            B=mat('1c1512' if bart=='schwarz' else bart,.8,noise=.3,skal=80)
            for sg in(-1,1): rohr([(sg*x,-.318+.35*x*x*4+.02*x,z) for x,z in((.0,-.095),(.05,-.1),(.1,-.112),(.145,-.108),(.175,-.075),(.185,-.045))],[.03,.034,.03,.02,.011,.004],B,k)
        if kinnbart: kugel((.17,.12,.11),mat(haar,.95,noise=.35,skal=70),k,(0,-.13,-.31)); [kugel((.05,.09,.15),mat(haar,.95,noise=.35,skal=70),k,(q*.262,-.06,-.13)) for q in(-1,1)]
        if tier:
            for sg in(-1,1): kugel((.11,.06,.11),H,k,(sg*.235,.0,.27)); kugel((.07,.03,.07),mat(weste,.8),k,(sg*.235,-.045,.27))
            kugel((.085,.05,.06),mat('17110e',.15),k,(0,-.36,-.0))
        s.hut=leer(k); s.hut.location=(0,0,.17); X=mat(hutf,.85,noise=.2,skal=70); h=s.hut
        if hut=='kappe': o=dreh(weich([(0,.2),(.2,.19),(.34,.12),(.355,.06),(.32,.02),(.3,0)]),X,h,sy=1.02); o.location=(0,-.02,0); o.rotation_euler=(.1,0,0); v=kugel((.25,.17,.025),X,h,(0,-.29,.02)); v.rotation_euler=(.25,0,0); kugel(.025,X,h,(0,-.01,.2))
        if hut=='haar':
            o=kugel((.33,.31,.25),A,h,(0,.045,.0),halb=True); o.rotation_euler=(-.38,0,0); [rohr([(x,-.13,.1),(x*1.1+.03,-.27,.17),(x*1.2+.09,-.31,.13)],[.05,.045,.008],A,h) for x in(-.2,-.12,-.04,.04,.12)]
        if hut=='ranger': ranger_hut(X,h)
        if hut=='igel':   # verkohlte, abstehende Haare
            q=random.Random(2)
            for i in range(46):
                a=q.uniform(0,2*pi); e=q.uniform(.1,1.45); d=V((cos(a)*cos(e),sin(a)*cos(e)*.9+.12,sin(e))).normalized()
                if d.y<-.2 and d.z<.72: continue
                p=V((d.x*.27,d.y*.25+.02,d.z*.31-.17)); rohr([p,p+d*q.uniform(.12,.2)+V((q.uniform(-.03,.03),0,.02)),p+d*q.uniform(.26,.36)+V((q.uniform(-.07,.07),0,.04))],[.04,.026,.003],X,h)
        if hut=='melone': dreh(weich([(0,.31),(.14,.3),(.255,.2),(.285,.08),(.29,.02)]),X,h); dreh(weich([(.28,.03),(.36,.015),(.43,.035),(.435,.05),(.36,.035),(.28,.05)],3),X,h); dreh([(.293,.03),(.293,.085)],mat('14100e',.5),h)
        if hut=='fedora': dreh(weich([(0,.25),(.1,.29),(.2,.3),(.26,.22),(.3,.05),(.3,.02)]),X,h,sx=.95); o=dreh(weich([(.28,.03),(.38,.0),(.47,.03),(.475,.045),(.38,.02),(.28,.05)],3),X,h); dreh([(.303,.03),(.3,.09)],mat('7a1f1c',.5),h,sx=.96)
        if hut=='polizei': dreh(weich([(0,.21),(.3,.22),(.4,.17),(.33,.08),(.31,.0)]),X,h); v=kugel((.25,.16,.02),mat('0c0c10',.15),h,(0,-.29,.015)); v.rotation_euler=(.35,0,0); kugel((.05,.02,.06),mat('ffd24a',.25,metall=.9),h,(0,-.36,.12))
        if hut=='verband': W=mat('f2eee6',.9,noise=.1); [rohr([(.322*cos(a),.302*sin(a),z+.03*sin(a+q)) for a in [2*pi*i/24 for i in range(25)]],.035,W,h) for q,z in enumerate((-.0,.05,.1))]; kugel((.29,.27,.2),W,h,(0,0,.03))
        # Arme, Beine
        s.arm=[rohr([(0,0,0)]*11,[.03,.082,.088,.084,.079,.076,.074,.072,.072,.075,.08],H if sport else T,s.k) for _ in(0,1)]; s.hand=[]; s.aerm=[rohr([(0,0,0)]*4,[.06,.098,.108,.112],T,s.k) for _ in(0,1)] if sport else None; s.kurz=[rohr([(0,0,0)]*5,[.13,.135,.137,.14,.145],mat(hose,.85,noise=.2,skal=60),s.w) for _ in(0,1)] if sport else None
        for sg in(-1,1):
            g=leer(s.k); kugel((.075,.062,.075),H,g); [rohr([(x,-.01,-.03),(x*1.15,-.05,-.075),(x*1.1,-.07,-.05),(x,-.075,-.02)],[.025,.025,.023,.018],H,g) for x in(-.048,-.016,.016,.048)]; rohr([(-sg*.05,-.0,.02),(-sg*.085,-.045,.02),(-sg*.06,-.085,.02)],[.028,.026,.02],H,g); dreh([(.082,.045),(.085,.1)],hemd,g) if not sport else None; s.hand.append(g)
        P=mat(hose,.85,noise=.2,skal=60); s.bein=[rohr([(0,0,0)]*11,[.12,.118,.112,.106,.1,.096,.092,.09,.09,.09,.092],H if sport else P,s.w) for _ in(0,1)]; s.schuh=[]
        for _ in(0,1): g=leer(s.w); kugel((.085,.16,.075),mat(schuh,.3),g,(0,-.06,.05)); kugel((.08,.09,.08),mat(schuh,.3),g,(0,.02,.06)); s.schuh.append(g)
        s.G=0
    def pose(s,pos=(0,0,0),rot=0,rx=0,ry=0,lean=0,roll=0,dreh_=0,bob=0,kopf=(0,0,0),blick=(0,0),lid=.0,ulid=0.,braue=(0,0),mund=(.0,.1,.5),hl=(-.42,-.05,.72),hr=(.42,-.05,.72),fl=(-.13,0,0),fr=(.13,0,0),hrl=None,hrr=None,flr=0,frr=0,kaltesgesicht=0,squash=1,mitte=None):
        # rx/ry: ganzer Körper kippt um die Mitte (Liegen, Fliegen)
        c=V((0,0,.9)); s.w.matrix_basis=Matrix.Translation(V(pos))@Euler((0,0,rot)).to_matrix().to_4x4()@(Matrix.Translation(c)@Euler((rx,ry,0)).to_matrix().to_4x4()@Matrix.Translation(-c))
        hp=V((0,0,.66)); K=Matrix.Translation(hp+V((0,0,bob)))@Euler((lean,roll,dreh_)).to_matrix().to_4x4()@Matrix.Diagonal((1/math.sqrt(squash),1/math.sqrt(squash),squash,1))@Matrix.Translation(-hp); s.k.matrix_basis=K
        s.kopf.rotation_euler=(kopf[0],kopf[1],kopf[2])
        for i,(e,p,l,u) in enumerate(s.auge):
            b=blick[0]; p.rotation_euler=(-blick[1]*.6,0,b*.6); L=lid[i] if isinstance(lid,(tuple,list)) else lid; l.rotation_euler=(mix(-.45,1.62,L),0,0); u.rotation_euler=(pi+.5-ulid*.9,0,0)
        for i,o in enumerate(s.braue):
            sg=(-1,1)[i]; h,a=braue; setz(o,[V(gesicht(sg*x,.185+h*.07+zz+a*(x-.115)*.9,.012)) for x,zz in((.045,-.005),(.08,.006),(.115,.01),(.15,.004),(.185,-.012))])
        of,br,la=mund; n=16
        def pu(u): return br*u,-.155+la*.09*(u*u-.35)
        ob=[pu(-1+2*i/n) for i in range(n+1)]; un=[(x,z-of*math.sqrt(max(0,1-(x/br)**2))) for x,z in ob]
        def st(o,a,b,off):
            vs=[]
            for j in range(5):
                for (x,z),(_,zz) in zip(ob,un): q=mix(a,b,j/4); vs+=gesicht(x,z+(zz-z)*q,off+.016)
            o.data.vertices.foreach_set('co',vs); o.data.update()
        st(s.mund[0],0,1,.0); st(s.mund[1],0,min(.42,.035/max(of,.001)) if of>.02 else 0,.003); st(s.mund[2],.68,1,.002)
        setz(s.lippe,[V(gesicht(x,z,.017)) for x,z in ob])
        for i,(H,R) in enumerate(((hl,hrl),(hr,hrr))):
            sg=(-1,1)[i]; a=V((sg*.2,0,1.21)); h=V(H); d=h-a; L=.62
            if d.length>L: h=a+d*(L/d.length); d=h-a
            q=math.sqrt(max(0,(L/2)**2-(d.length/2)**2)); pol=V((sg*.7,.45,-.6)); pol=(pol-d.normalized()*pol.dot(d.normalized())).normalized(); el=(a+h)/2+pol*q*1.5; r=(h-el).normalized(); B=bogen(a,el,h-r*.06); setz(s.arm[i],B); s.aerm and setz(s.aerm[i],B[:4])
            s.hand[i].location=h; s.hand[i].rotation_euler=R if R else (-r).to_track_quat('Z','Y').to_euler()
        for i,(F,R) in enumerate(((fl,flr),(fr,frr))):
            sg=(-1,1)[i]; a=K@V((sg*.13,0,.66)); f=V(F)+V((0,0,.09)); d=f-a; L=.66; q=math.sqrt(max(0,(L/2)**2-min(L/2,d.length/2)**2)); kn=(a+f)/2+V((sg*.1,-1,0)).normalized()*q*1.6; B=bogen(a,kn,f); setz(s.bein[i],B); s.kurz and setz(s.kurz[i],B[:5]); s.schuh[i].location=F; s.schuh[i].rotation_euler=(R,0,sg*.18)
    def handw(s,i): return wm(s.hand[i]).translation.copy()
def lauf(t,f=1.8,w=.3):   # Laufzyklus: Fuß- und Handziele
    a=2*pi*f*t; F=lambda p:((0),-w*cos(p),max(0,-sin(p))*.17); l,r=F(a),F(a+pi)
    return dict(fl=(-.12,l[1],l[2]),fr=(.12,r[1],r[2]),flr=-.5*max(0,-sin(a)),frr=.5*max(0,sin(a)) *-1,hl=(-.36,-.05+w*cos(a)*.9,.85),hr=(.36,-.05-w*cos(a)*.9,.85),bob=abs(sin(a))*.045-.03,roll=.04*sin(a))
