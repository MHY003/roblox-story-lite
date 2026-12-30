# Kulissen-Bausteine, Kamera und Renderer für 3D-Filme mit figur.py
from figur import *
import json,os,subprocess,sys,time
sc=None;KUL={};KAM=None
def start():
    global sc,KAM
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); sc=bpy.context.scene
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
    c=bpy.data.cameras.new('c'); KAM=bpy.data.objects.new('c',c); sc.collection.objects.link(KAM); sc.camera=KAM
    r=sc.render; r.resolution_x,r.resolution_y=720,1280; r.engine='CYCLES'; r.use_persistent_data=True; r.image_settings.file_format='JPEG'; r.image_settings.quality=96; k=sc.cycles; k.use_denoising=True; k.denoiser='OPENIMAGEDENOISE'; k.max_bounces=4; k.transparent_max_bounces=16; k.caustics_reflective=k.caustics_refractive=False; k.sample_clamp_indirect=3; k.samples=int(os.environ.get('SAMPLES',8)); k.use_adaptive_sampling=False
    try: k.denoising_quality='FAST' if 'SCHNELL' in os.environ else 'BALANCED'
    except Exception: pass
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def kulisse(n): c=bpy.data.collections.new(n); sc.collection.children.link(c); KUL[n]=c; AKT[0]=c; return c
def zeig(o,an):
    if o.hide_render==(not an): return
    o.hide_render=not an
    for c in o.children_recursive: c.hide_render=not an
def welt(c,e): b=sc.world.node_tree.nodes['Background'].inputs; b[0].default_value=lin(c); b[1].default_value=e
def kam(p,z,linse=50,roll=0,wack=0,t=0):
    q=V(p)+V((sin(t*41)+sin(t*67+1),0,sin(t*53+2)+sin(t*31)))*wack*.03+V((sin(t*1.1),0,sin(t*1.7)))*.008; KAM.location=q; KAM.rotation_euler=((V(z)-q).to_track_quat('-Z','Y').to_matrix()@Euler((0,0,roll)).to_matrix()).to_euler(); KAM.data.lens=linse
def ziegel(a='6e3526',b='7f4030',f='3a2a26',skal=3.2):
    m=mat(a,.9,noise=.01,skal=skal+.001); n=m.node_tree; p=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value=skal; t.inputs['Color1'].default_value=lin(a); t.inputs['Color2'].default_value=lin(b); t.inputs['Mortar'].default_value=lin(f); g=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(pi/2,0,0); n.links.new(g.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs[0]); n.links.new(t.outputs[0],p.inputs['Base Color']); return m
def flaeche(a,b,c,d,m): return mesh([a,b,c,d],[(0,1,2,3)],m,None,False)
def dielen(x0,x1,y0,y1,b,c='6d4328'):
    r=random.Random(1); x=x0
    while x<x1: kasten((b-.012,y1-y0,.05),mat(('%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*(.8+.4*r.random())) for i in (0,2,4))) if True else c,.5,noise=.25,skal=12),None,(x+b/2,(y0+y1)/2,-.025),.006); x+=b
def klon(o,pos,rot=None,s=None):
    n=o.copy(); AKT[0].objects.link(n); n.location=pos
    if rot: n.rotation_euler=rot
    if s: n.scale=(s,)*3 if not isinstance(s,tuple) else s
    return n
def flasche(c,par=None,etikett='e9dcc0'):
    g=leer(par); dreh(weich([(0,0),(.055,0),(.062,.02),(.062,.2),(.05,.25),(.022,.3),(.02,.38)],4),mat(c,.08,licht=.12),g,24); dreh([(.0635,.07),(.0635,.17)],mat(etikett,.8),g,24); dreh([(.0,.41),(.017,.41),(.017,.37)],mat('b08a55',.8),g,16); return g
class Glas:
    def __init__(s,c='c8842a',leucht=.25):
        s.w=leer(); dreh([(0,0),(.058,0),(.062,.012),(.072,.19),(.067,.19),(.057,.02),(0,.02)],mat('dff0f5',.05,alpha=.28),s.w,28); s.f=leer(s.w); s.f.location=(0,0,.02); dreh([(0,0),(.056,0),(.064,.14),(0,.14)],mat(c,.1,licht=leucht),s.f,28)
    def setz(s,p,rx=0,ry=0,voll=1.,an=True): s.w.location=p; s.w.rotation_euler=(rx,ry,0); zeig(s.w,an); s.f.scale=(1,1,max(.001,voll)); [setattr(c,'hide_render',(not an) or voll<.03) for c in s.f.children]
class Teile:   # viele kleine Dinge, Lage je Bild aus Funktion i -> (pos, größe) oder None
    def __init__(s,n,m,form=None,r=1): 
        a=form or kugel(1,m,n=10); s.o=[a]+[klon(a,(0,0,0)) for _ in range(n-1)]; s.r=random.Random(4); s.z=[[s.r.random() for _ in range(8)] for _ in range(n)]
    def setz(s,f):
        for i,(o,z) in enumerate(zip(s.o,s.z)):
            q=f(i,z) if f else None; o.hide_render=q is None
            if q: o.location=q[0]; o.scale=(q[1],)*3 if not isinstance(q[1],tuple) else q[1]; o.rotation_euler=q[2] if len(q)>2 else (0,0,0)
def spritz(t,p,v=2.,g=5.,dauer=1.,gr=.02,boden=None):   # Funktion für Teile: Fontäne ab t=0
    def f(i,z):
        if t<0 or t>dauer*(.6+.4*z[3]): return None
        a=2*pi*z[0]; q=v*(.4+.6*z[1]); h=z[2]; e=V(p)+V((cos(a)*q*(1-h*.6),sin(a)*q*(1-h*.6),q*(.3+h)))*t-V((0,0,g*t*t/2))
        if boden is not None: e.z=max(boden,e.z)
        return e,gr*(.5+z[4])*(1-.5*t/dauer)
    return f
def schnee(t,x=4,y0=-3,y1=4,h=4.5,wind=.3,gr=.014):
    def f(i,z): q=(z[0]-t*(.16+.1*z[1]))%1; return V(((z[2]-.5)*2*x+wind*sin(t*1.3+z[3]*6),mix(y0,y1,z[4]),q*h)),gr*(.6+z[5]*.8)
    return f
def plan(datei='script.mjs'):
    T=json.loads(subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify(m.default)))'],capture_output=True,text=True,check=True).stdout); X=json.load(open('voice/timings.json')); t=0; w=[]; st=[]
    for s,v in zip(T,X): st.append(t); w.append([(k,t+a) for k,a in zip(s['text'].split(' '),v['w'])]); t+=v['d']
    return round(t+.6,2),st,w
def schnitt(EIN):   # EIN: [((satz,wort),name)] -> [{t,e,n}]
    D,st,w=plan(); o=[{'t':0 if k==0 else (st[i-1] if j==0 else w[i-1][j][1]-.05),'n':n} for k,((i,j),n) in enumerate(EIN)]
    for a,b in zip(o,o[1:]+[{'t':D}]): a['e']=b['t']; assert a['e']>a['t'],a
    return D,o,w
