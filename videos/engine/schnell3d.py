# Schneller Zeichner für die Blender-Szenen: eigener OpenGL-Shader (läuft auch nur mit Prozessor), rund 100-mal schneller als Cycles.
# Liest Objekte, Lage und Materialien direkt aus bpy; die Lage wird selbst aus matrix_basis berechnet, dadurch gibt es keine veralteten Zustände.
import bpy,math,numpy as np,moderngl,cv2
from mathutils import Matrix,Vector as V
def wm(o):
    m=o.matrix_basis.copy()
    while o.parent: o=o.parent; m=o.matrix_basis@m
    return m
VS='''#version 330
in vec3 p; in vec3 n; uniform mat4 MW,VP; uniform mat3 NM; out vec3 w,q,N;
void main(){ vec4 a=MW*vec4(p,1); w=a.xyz; q=p; N=NM*n; gl_Position=VP*a; }'''
SV='''#version 330
in vec3 p; uniform mat4 MW,VP; void main(){ gl_Position=VP*MW*vec4(p,1); }'''
RA='''
float h3(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vn(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
'''
FS='''#version 330
in vec3 w,q,N; out vec4 o; uniform vec3 C,E,K,SD,SC,WC,C1,C2; uniform vec4 P,P2; uniform mat4 SVP; uniform sampler2DShadow sh; uniform int nl; uniform vec3 LP[6]; uniform vec4 LC[6]; // P: rauh,metall,noise,skal  P2: alpha,sss,rauch,ziegel
'''+RA+'''
float schatten(vec3 n,float nl){ vec4 s=SVP*vec4(w+n*.03,1); vec3 a=s.xyz*.5+.5; if(any(lessThan(a,vec3(0)))||any(greaterThan(a,vec3(1)))) return 1.; float r=0.; for(int i=-1;i<2;i++) for(int j=-1;j<2;j++) r+=texture(sh,vec3(a.xy+vec2(i,j)*.9/2048.,a.z-.0009)); return r/9.; }
void main(){ vec3 n=normalize(N),v=normalize(K-w); if(dot(n,v)<0.) n=-n; vec3 a=C; float al=P2.x;
 if(P2.z>0.){ float f=max(dot(n,v),0.); al=clamp(pow(f,2.2)*P2.z*1.25,0.,1.); }
 if(P2.w>0.){ vec2 b=q.xz*P2.w; b.y*=4.; float r=floor(b.y); b.x=b.x*2.+.5*mod(r,2.); vec2 f=fract(b); float m=step(.05,f.x)*step(.1,f.y); a=mix(C2,mix(C,C1,h3(vec3(floor(b),1.))),m); }
 else if(P.z>0.){ vec3 x=q*P.w; float fw=length(fwidth(x)); float k=vn(x)*.55+vn(x*2.1)*.3+vn(x*4.3)*.15; a*=1.+P.z*(2.*k-1.)*.9*clamp(1.2-fw*.8,0.,1.); }
 float ndl=dot(n,SD),s=schatten(n,ndl); float wr=P2.y>0.?.25:.06; float d=clamp((ndl+wr)/(1.+wr),0.,1.)*s; vec3 h=normalize(SD+v); float R=clamp(P.x,.06,1.),ex=2./(R*R*R*R+.002); float sp=pow(max(dot(n,h),0.),min(ex,900.))*(1.-R)*(1.-R)*1.6*step(0.,ndl)*s;
 vec3 amb=mix(WC*vec3(.62,.56,.5),WC*1.05,n.z*.5+.5); vec3 c=a*(SC*d*.3183+amb*.85); vec3 F=mix(vec3(.05),a,P.y); c=mix(c,c*.45+a*amb*.5,P.y);
 c+=F*SC*sp*1.2; float fr=pow(1.-max(dot(n,v),0.),4.); c+=WC*fr*.28*(1.-.6*R); if(P2.y>0.) c+=a*vec3(.10,.025,.01)*(1.-abs(ndl));
 for(int i=0;i<nl;i++){ vec3 l=LP[i]-w; float r=dot(l,l); l/=sqrt(r); float e=max(dot(n,l)*.8+.2,0.); c+=a*LC[i].rgb*e/(LC[i].a*max(r,.15))*.3183; c+=F*LC[i].rgb*pow(max(dot(n,normalize(l+v)),0.),min(ex,400.))*(1.-R)/(LC[i].a*max(r,.15))*.4; }
 o=vec4(c+E,al); }'''
HV='''#version 330
in vec2 p; out vec2 u; void main(){ u=p*.5+.5; gl_Position=vec4(p,.99999,1); }'''
HF='''#version 330
in vec2 u; out vec4 o; uniform mat4 IV; uniform vec3 WC,K,SD; void main(){ vec4 a=IV*vec4(u*2.-1.,1,1); vec3 d=normalize(a.xyz/a.w-K); float h=clamp(d.z*1.9+.04,0.,1.); vec3 c=mix(WC*.75+vec3(.30,.29,.26)*max(WC.r,max(WC.g,WC.b)),WC*vec3(.74,.86,1.02),sqrt(h)); if(d.z<-.03) c=mix(c,WC*vec3(.8,.85,.9),clamp(-d.z*4.,0.,1.)); o=vec4(c,1); }'''
AO='''#version 330
in vec2 u; out vec4 o; uniform sampler2D D,F; uniform vec2 T; uniform vec4 B; // B: nah,fern,tan x,tan y
float z(vec2 a){ float d=texture(D,a).r*2.-1.; return 2.*B.x*B.y/(B.y+B.x-d*(B.y-B.x)); } vec3 P(vec2 a){ float k=z(a); return vec3((a*2.-1.)*B.zw*k,-k); }
void main(){ vec3 p=P(u); vec3 bl=vec3(0); for(int i=0;i<20;i++){ float t=2.4*i,r=.045*sqrt((i+.5)/20.); bl+=min(max(texture(F,u+vec2(cos(t),sin(t)*.5625)*r).rgb-1.5,0.),vec3(2.))*(1.-r/.05); } bl*=.025; if(-p.z>B.y*.5){ o=vec4(bl,1.); return; } vec3 a=P(u+vec2(T.x,0))-p,a2=p-P(u-vec2(T.x,0)),b=P(u+vec2(0,T.y))-p,b2=p-P(u-vec2(0,T.y)); if(abs(a2.z)<abs(a.z)) a=a2; if(abs(b2.z)<abs(b.z)) b=b2; vec3 n=normalize(cross(a,b)); float r=.32,s=0.,ro=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.067,.00584))))*6.283; for(int i=0;i<12;i++){ float t=(i+.5)/12.,g=ro+i*2.4; vec2 e=u+vec2(cos(g),sin(g))*r*sqrt(t)/(B.zw*-p.z)*.5; vec3 v=P(e)-p; float l=length(v); s+=max(dot(v/max(l,1e-4),n)-.12,0.)*smoothstep(r*1.6,r*.4,l); } o=vec4(bl,clamp(1.-s/12.*1.9,0.,1.)); }'''
EN='''#version 330
in vec2 u; out vec4 o; uniform sampler2D F,A,D; uniform vec2 T; uniform float be;
void main(){ vec3 c=texture(F,u).rgb; float s=0.,g=0.; vec3 bl=vec3(0); float z0=texture(D,u).r; for(int i=-1;i<2;i++) for(int j=-1;j<2;j++){ vec2 e=u+vec2(i,j)*T*2.6; float k=exp(-abs(texture(D,e).r-z0)*3000.); vec4 q=texture(A,e); s+=q.a*k; g+=k; bl+=q.rgb/9.; } float a=s/g; float hell=max(c.r,max(c.g,c.b)); a=mix(a,1.,smoothstep(1.1,2.2,hell)); c*=mix(vec3(1),vec3(a,a*a*.3+a*.7,a*a*.3+a*.7),.9);
 c+=bl;
 c*=be*vec3(1.05,.965,1.); float l=dot(c,vec3(.25,.65,.1)); c=max(mix(vec3(l),c,1.0),0.); c=c*(c*2.2+.12)/(c*(c*2.0+.72)+.16); c=mix(1.055*pow(clamp(c,0.,1.),vec3(1./2.4))-.055,c*12.92,lessThan(c,vec3(.0031))); vec2 e=u-.5; c*=1.-.32*dot(e,e); o=vec4(clamp(c,0.,1.),1); }'''
class Maler:
    def __init__(s,sc,W=1080,H=1920,msaa=4,belichtung=.98):
        s.sc=sc; s.W,s.H=W,H; g=s.g=moderngl.create_context(standalone=True,backend='egl'); s.P=g.program(VS,FS); s.S=g.program(SV,'#version 330\nvoid main(){}'); s.h=g.program(HV,HF); s.ao=g.program(HV,AO); s.en=g.program(HV,EN); s.be=belichtung
        q=g.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()); s.q=[g.vertex_array(x,[(q,'2f','p')]) for x in(s.h,s.ao,s.en)]
        s.ms=g.framebuffer([g.renderbuffer((W,H),4,samples=msaa,dtype='f2')],g.depth_renderbuffer((W,H),samples=msaa)); s.ft=g.texture((W,H),4,dtype='f2'); s.dt=g.depth_texture((W,H)); s.dt.compare_func=''; s.dt.filter=(moderngl.NEAREST,)*2; s.rf=g.framebuffer([s.ft],s.dt); s.at=g.texture((W//2,H//2),4,dtype='f2'); s.af=g.framebuffer([s.at]); s.et=g.framebuffer([g.renderbuffer((W,H),3)])
        s.sd=g.depth_texture((2048,2048)); s.sd.compare_func='<='; s.sd.repeat_x=s.sd.repeat_y=False; s.sf=g.framebuffer([],s.sd); s.N={}; s.M={}; s.vor={}
    def mat_(s,m):
        k=m.name
        if k in s.M: return s.M[k]
        I=m.node_tree.nodes['Principled BSDF'].inputs; f=lambda n:I[n].default_value; c=list(f('Base Color'))[:3]; e=f('Emission Strength'); E=[x*e for x in list(f('Emission Color'))[:3]]; no=sk=ra=zi=0; C1=C2=(0,0,0)
        for n in m.node_tree.nodes:
            if n.type=='TEX_NOISE': sk=n.inputs['Scale'].default_value
            if n.type=='MIX' and n.data_type=='RGBA': a,b=n.inputs[6].default_value[1],n.inputs[7].default_value[1]; no=(b-a)/max(1e-4,b+a)
            if n.type=='LAYER_WEIGHT': ra=[x for x in m.node_tree.nodes if x.type=='MATH' and x.operation=='MULTIPLY'][0].inputs[1].default_value
            if n.type=='TEX_BRICK': zi=n.inputs['Scale'].default_value; C1=list(n.inputs['Color2'].default_value)[:3]; C2=list(n.inputs['Mortar'].default_value)[:3]
        s.M[k]=dict(C=tuple(c),E=tuple(E),P=(f('Roughness'),f('Metallic'),min(no,.6) if sk else 0,sk),P2=(f('Alpha'),f('Subsurface Weight'),ra,zi),C1=tuple(C1),C2=tuple(C2),durch=ra>0 or f('Alpha')<.99,hell=max(E)>1.5); return s.M[k]
    def netz(s,v,n,ix,dyn=False):   # -> Puffer
        g=s.g; d=np.concatenate([v,n],1).astype('f4'); b=g.buffer(d.tobytes(),dynamic=dyn); i=g.buffer(ix.astype('i4').tobytes()); c=(v.min(0)+v.max(0))/2
        return dict(b=b,a=g.vertex_array(s.P,[(b,'3f 3f','p','n')],i,skip_errors=True),s=g.vertex_array(s.S,[(b,'3f 12x','p')],i),c=c,r=float(np.linalg.norm(v-c,axis=1).max()))
    def rohr_(s,o):
        d=o.data; sp=d.splines[0]; n=len(sp.points); a=np.empty(n*4,'f4'); sp.points.foreach_get('co',a); P=a.reshape(n,4)[:,:3].astype('f8'); r=np.empty(n,'f4'); sp.points.foreach_get('radius',r); r=r*d.bevel_depth; k=(d.name,); h=P.tobytes()+r.tobytes(); e=s.N.get(k)
        if e and e['h']==h: return e
        if n<2 or np.ptp(P,0).max()<1e-6: return None
        m=12; T=np.gradient(P,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1),1e-9)[:,None]; u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(T[0],[0,1.,0]); u/=np.linalg.norm(u); U=[u]
        for i in range(1,n): u=u-T[i]*(u@T[i]); l=np.linalg.norm(u); u=u/l if l>1e-6 else U[-1]; U.append(u)
        U=np.array(U); Q=np.cross(T,U); w=np.arange(m)*2*np.pi/m; R=U[:,None]*np.cos(w)[None,:,None]+Q[:,None]*np.sin(w)[None,:,None]
        kap=[(-.9,.44),(-.5,.87)]   # runde Enden
        Vv=[P[0]-T[0]*r[0]*.0+T[0]*a_*r[0]*.6+R[0]*r[0]*b_ for a_,b_ in kap]+[P[i]+R[i]*r[i] for i in range(n)]+[P[-1]-T[-1]*a_*r[-1]*.6+R[-1]*r[-1]*b_ for a_,b_ in kap[::-1]]; Nn=[T[0]*a_+R[0]*b_ for a_,b_ in kap]+list(R)+[-T[-1]*a_+R[-1]*b_ for a_,b_ in kap[::-1]]; L=len(Vv)
        v=np.concatenate([np.concatenate(Vv),[P[0]-T[0]*r[0]*.6],[P[-1]+T[-1]*r[-1]*.6]]); nn=np.concatenate([np.concatenate(Nn),[-T[0]],[T[-1]]])
        if e: e['b'].write(np.concatenate([v,nn],1).astype('f4').tobytes()); c=(v.min(0)+v.max(0))/2; e.update(h=h,c=c,r=float(np.linalg.norm(v-c,axis=1).max())); return e
        i=np.arange(m); j=(i+1)%m; F=[np.stack([q*m+i,q*m+j,(q+1)*m+j,q*m+i,(q+1)*m+j,(q+1)*m+i],1).ravel() for q in range(L-1)]+[np.stack([0*i+L*m,j,i],1).ravel(),np.stack([0*i+L*m+1,(L-1)*m+i,(L-1)*m+j],1).ravel()]
        e=s.N[k]=s.netz(v,nn,np.concatenate(F),True); e['h']=h; return e
    def auswerten(s,O):   # alle Formen auf einmal in einer eigenen kleinen Szene auswerten
        w=bpy.context.window_manager; sc=bpy.data.scenes.new('aus'); N_={}
        for o in O:
            k=(o.data.name,o.type,len(o.modifiers))
            if k in s.vor or k in N_ or not o.data.materials: continue
            c=o.copy(); c.parent=None; c.hide_viewport=c.hide_render=False; sc.collection.objects.link(c); N_[k]=c
        vl=sc.view_layers[0]; vl.update(); dg=vl.depsgraph
        for k,c in N_.items(): s.vor[k]=(c,c.evaluated_get(dg))
    def fest(s,o):   # Netze und Schrift: einmal auswerten; winzige, veränderliche Netze (Mund) jedes Mal prüfen
        d=o.data; k=(d.name,o.type,len(o.modifiers)); e=s.N.get(k); h=None
        if o.type=='MESH' and len(d.vertices)==85: a=np.empty(255,'f4'); d.vertices.foreach_get('co',a); h=a.tobytes()
        if e and e.get('h')==h: return e
        if h:
            f=np.array([p.vertices for p in d.polygons]); ix=f[:,[0,1,2,0,2,3]].ravel(); v=a.reshape(-1,3); t=v[ix].reshape(-1,3,3); fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n=np.zeros_like(v); [np.add.at(n,ix.reshape(-1,3)[:,c],fn) for c in range(3)]; n/=np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None]
            if e: e['b'].write(np.concatenate([v,n],1).astype('f4').tobytes()); e['h']=h; return e
        else:
            if k not in s.vor: s.auswerten([x for x in bpy.data.objects if x.type in('MESH','FONT')])
            if k not in s.vor: s.auswerten([o])
            c,ev=s.vor[k]; m=ev.to_mesh()
            m.calc_loop_triangles(); nt=len(m.loop_triangles); vi=np.empty(nt*3,'i4'); m.loop_triangles.foreach_get('vertices',vi); li=np.empty(nt*3,'i4'); m.loop_triangles.foreach_get('loops',li); co=np.empty(len(m.vertices)*3,'f4'); m.vertices.foreach_get('co',co); cn=np.empty(len(m.loops)*3,'f4'); m.corner_normals.foreach_get('vector',cn)
            if nt==0: ev.to_mesh_clear(); s.N[k]=dict(h=None,leer=1); return s.N[k]
            x=np.concatenate([co.reshape(-1,3)[vi],cn.reshape(-1,3)[li]],1); x,ix=np.unique(x.round(5),axis=0,return_inverse=True); v,n=x[:,:3],x[:,3:]; ix=ix.ravel(); ev.to_mesh_clear()
        e=s.N[k]=s.netz(v,n,ix,h is not None); e['h']=h; return e
    def bild(s):
        g=s.g; sc=s.sc; cam=sc.camera; c=wm(cam); K=c.translation; W,H=s.W,s.H; nah,fern=.1,400.; l=cam.data.lens/36.; ty=.5/l; tx=ty*W/H
        Pm=np.array([[1/tx,0,0,0],[0,1/ty,0,0],[0,0,-(fern+nah)/(fern-nah),-2*fern*nah/(fern-nah)],[0,0,-1,0]]); Vm=np.array(c.inverted()); VP=Pm@Vm; fw=np.array(c.to_3x3()@V((0,0,-1)))
        bg=sc.world.node_tree.nodes['Background'].inputs; WC=np.array(bg[0].default_value[:3])*bg[1].default_value; L=[]; LI=[]; SD=V((0,0,1)); SC=(0,0,0); seen=set()
        for col in [sc.collection]+[x for x in sc.collection.children if not x.hide_render]:
            for o in col.objects:
                if o.hide_render or o.type=='EMPTY' or o.type=='CAMERA': continue
                if o.type=='LIGHT':
                    d=o.data; m=wm(o)
                    if d.type=='SUN': SD=(m.to_3x3()@V((0,0,1))).normalized(); SC=tuple(x*d.energy for x in d.color)
                    elif d.energy>0: LI.append((tuple(m.translation),tuple(x*d.energy for x in d.color)+((4*math.pi) if d.type!='AREA' else math.pi,)))
                    continue
                e=s.rohr_(o) if o.type=='CURVE' else s.fest(o)
                if not e or 'leer' in e or not o.data.materials: continue
                m=wm(o); M=np.array(m); sk=np.linalg.norm(M[:3,:3],axis=0).max()
                if sk<.0015: continue
                z=M[:3,:3]@e['c']+M[:3,3]; r=e['r']*sk; L.append((o,e,M,z,r,s.mat_(o.data.materials[0])))
        # Schatten um den Blickpunkt
        kv=np.array(K); ab=7.; pz=kv+fw*ab; R=8.5; sd=np.array(SD); a=np.cross(sd,[0,1.,0]); a/=np.linalg.norm(a); b=np.cross(sd,a); O=np.eye(4); O[0,:3]=a/R; O[1,:3]=b/R; O[2,:3]=-sd/30.; O[:3,3]=-O[:3,:3]@pz; B=lambda m:np.asarray(m,'f4').T.tobytes()
        g.enable(moderngl.DEPTH_TEST); g.disable(moderngl.CULL_FACE); g.disable(moderngl.BLEND); s.sf.use(); s.sf.clear(depth=1.); s.S['VP'].write(B(O)); mw=s.S['MW']
        for o,e,M,z,r,mt in L:
            if mt['durch'] or mt['hell']: continue
            q=O[:3,:3]@z+O[:3,3]
            if abs(q[0])<1+r/R and abs(q[1])<1+r/R and abs(q[2])<1+r/30: mw.write(B(M)); e['s'].render()
        s.ms.use(); s.ms.clear(0,0,0,1,depth=1.); IV=np.linalg.inv(VP); s.h['IV'].write(B(IV)); s.h['WC']=tuple(WC); s.h['K']=tuple(K); g.disable(moderngl.DEPTH_TEST); s.q[0].render(vertices=3); g.enable(moderngl.DEPTH_TEST)
        P=s.P; P['VP'].write(B(VP)); P['SVP'].write(B(O)); P['K']=tuple(K); P['SD']=tuple(SD); P['SC']=SC; P['WC']=tuple(WC); s.sd.use(0); P['sh']=0; LI=LI[:6]; P['nl']=len(LI); LI+= [((0,0,0),(0,0,0,1))]*(6-len(LI)); P['LP']=[x[0] for x in LI]; P['LC']=[x[1] for x in LI]
        nx,ny=math.hypot(1,tx),math.hypot(1,ty); X=[]
        for q in L:
            z,r=q[3],q[4]; v=Vm[:3,:3]@z+Vm[:3,3]
            if -v[2]+r<nah or abs(v[0])>-v[2]*tx+r*nx or abs(v[1])>-v[2]*ty+r*ny: continue
            X.append((-v[2],q))
        mw,nm=P['MW'],P['NM']; last=None
        def mal(q):
            nonlocal last
            o,e,M,z,r,mt=q; mw.write(B(M)); nm.write(np.asarray(np.linalg.inv(M[:3,:3]+np.eye(3)*1e-9),'f4').tobytes())
            if mt is not last: [P.__setitem__(k,mt[k]) for k in('C','E','P','P2','C1','C2')]; last=mt
            e['a'].render()
        for d,q in sorted((x for x in X if not x[1][5]['durch']),key=lambda x:x[0]): mal(q)
        g.copy_framebuffer(s.rf,s.ms)   # Tiefe ohne Durchsichtiges für die Kontaktschatten
        g.enable(moderngl.BLEND); g.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA); s.ms.use(); s.ms.depth_mask=False
        D=sorted((x for x in X if x[1][5]['durch']),key=lambda x:-x[0]); [mal(q) for d,q in D]; s.ms.depth_mask=True; g.disable(moderngl.BLEND); g.disable(moderngl.DEPTH_TEST)
        s.af.use(); s.dt.use(1); s.ft.use(0); s.ao['F']=0; s.ao['D']=1; s.ao['T']=(1/W,1/H); s.ao['B']=(nah,fern,tx,ty); s.q[1].render(vertices=3)
        if D: s.ft2=getattr(s,'ft2',None) or g.texture((W,H),4,dtype='f2'); s.rf2=getattr(s,'rf2',None) or g.framebuffer([s.ft2]); g.copy_framebuffer(s.rf2,s.ms); s.ft2.use(0)
        else: s.ft.use(0)
        s.et.use(); s.at.use(2); s.en['F']=0; s.en['D']=1; s.en['A']=2; s.en['T']=(1/W,1/H); s.en['be']=s.be; s.q[2].render(vertices=3); return np.frombuffer(s.et.read(components=3,alignment=1),'u1').reshape(H,W,3)[::-1,:,::-1]
