# Kinobild-Stil: aus Standbildern wird Film (3D-Kamerafahrt über Tiefenkarten, Kiefer bewegt sich zur Stimme, fliegende Teile, Wackeln, Untertitel mit 1-2 Wörtern).
#   python ../engine/film.py tiefe               Tiefenkarten (TIEFE=/pfad/Depth-Anything-V2-Small-hf)
#   python ../engine/film.py bild 1.2 3.4 ...    Standbilder nach roh/
#   python ../engine/film.py film name.mp4       ganzer Film mit assets/mix.wav
import json,os,sys,subprocess,wave,numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Process
W,H,F=1080,1920,30; cv2.setNumThreads(1)
def plan():
    S=json.loads(subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify(m.default)))'],capture_output=True,text=True,check=True).stdout)
    V=json.load(open('voice/timings.json')); t=0; w=[]; st=[]
    for s,v in zip(S,V):
        tk=s['text'].split(' '); st.append(t); w.append([(k,round(t+a,3)) for k,a in zip(tk,v['w'])]); t+=v['d']
    D=round(t+.55,2); shots=json.load(open('szenen.json')); 
    for s in shots:
        i,j=s['ab']; s['t']=0 if (i,j)==(1,0) else (st[i-1] if j==0 else w[i-1][j][1]-.06)
    for a,b in zip(shots,shots[1:]+[{'t':D}]): a['e']=b['t']; assert a['e']>a['t'],a
    cap=[]
    for s,e in zip(w,st[1:]+[t]):
        g=[]
        for k,(x,a) in enumerate(s):
            if g and len(g)<2 and len(g[0][0]+x)<11 and g[-1][0][-1] not in '.,!?:' : g.append((x,a))
            else:
                if g: cap.append(g)
                g=[(x,a)]
        cap.append(g)
    C=[(g[0][1]-.04,' '.join(x for x,_ in g)) for g in cap]; C=[(a,b,t) for (a,t),b in zip(C,[x[0] for x in C[1:]]+[D])]
    return D,shots,C,w
def tiefe():
    import torch; from transformers import pipeline
    p=pipeline('depth-estimation',model=os.environ['TIEFE'],device='cpu'); os.makedirs('tiefe',exist_ok=True)
    for f in sorted(os.listdir('bilder')):
        if os.path.exists('tiefe/'+f): continue
        d=np.array(p(Image.open('bilder/'+f).convert('RGB'))['predicted_depth'].squeeze(),dtype=np.float32); lo,hi=np.percentile(d,[1,99]); d=np.clip((d-lo)/(hi-lo),0,1)
        cv2.imwrite('tiefe/'+f,(d*255).astype(np.uint8))
class Szene:
    def __init__(s,n):
        im=cv2.imread(f'bilder/{n}.png'); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4) if abs(im.shape[0]/im.shape[1]-H/W)<.02 else im
        b=cv2.GaussianBlur(im,(0,0),2.2); s.im=cv2.addWeighted(im,1.55,b,-.55,0)
        d=cv2.resize(cv2.imread(f'tiefe/{n}.png',0),(W//2,H//2),interpolation=cv2.INTER_CUBIC); d=cv2.dilate(d,np.ones((9,9),np.uint8)); s.d=cv2.resize(cv2.GaussianBlur(d,(0,0),5),(W,H)).astype(np.float32)/255
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
MOVES={'rein':(1.05,.16,0,0,0,0),'raus':(1.17,-.11,0,0,0,0),'links':(1.13,.03,70,-70,0,0),'rechts':(1.13,.03,-70,70,0,0),'hoch':(1.14,.03,0,0,-80,80),'runter':(1.14,.03,0,0,80,-80),'schock':(1.02,.34,0,0,0,0)}
def welle(t,a): return a*(math.sin(t*7.3)+.6*math.sin(t*12.7+1)+.4*math.sin(t*19.1+2))/2
def klumpen(n):
    im=cv2.imread(f'bilder/{n}.png').astype(np.float32); b,g,r=im[...,0],im[...,1],im[...,2]; a=np.clip((r-g-8)/45,0,1); im[...,1]=np.minimum(g,np.maximum(r,b)); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1)
    y,x=np.where(a>.5); m=slice(max(0,y.min()-6),y.max()+6),slice(max(0,x.min()-6),x.max()+6); return np.dstack([im[m],a[m]*255])
def lege(fr,sp,x,y,s,r,weich=0,vy=0):
    h,w=sp.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),r,s); q=int(math.hypot(w,h)*s)+8+int(abs(vy)); M[0,2]+=q/2-w/2; M[1,2]+=q/2-h/2
    p=sp.copy(); p[...,:3]*=p[...,3:]/255; o=cv2.warpAffine(p,M,(q,q),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    if weich>0: o=cv2.GaussianBlur(o,(0,0),weich)
    if vy>6: o=cv2.filter2D(o,-1,np.ones((int(vy)|1,1),np.float32)/(int(vy)|1))
    x0,y0=int(x-q/2),int(y-q/2); a,b,c,d=max(0,x0),max(0,y0),min(W,x0+q),min(H,y0+q)
    if c<=a or d<=b: return
    o=o[b-y0:d-y0,a-x0:c-x0]; fr[b:d,a:c]=np.clip(fr[b:d,a:c]*(1-o[...,3:]/255)+o[...,:3],0,255).astype(np.uint8)
FT=[f for f in ('/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf') if os.path.exists(f)][0]; SCH={}
def schrift(t,key):
    if (t,key) in SCH: return SCH[t,key]
    fs=104; f=ImageFont.truetype(FT,fs)
    while f.getlength(t)>880: fs-=4; f=ImageFont.truetype(FT,fs)
    w=int(f.getlength(t))+70; im=Image.new('RGBA',(w,fs+90),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((w/2+3,(fs+90)/2+7),t,font=f,anchor='mm',fill=(0,0,0,170),stroke_width=13,stroke_fill=(0,0,0,170)); d.text((w/2,(fs+90)/2),t,font=f,anchor='mm',fill=(255,222,40,255) if key else (255,255,255,255),stroke_width=9,stroke_fill=(0,0,0,255))
    a=np.array(im).astype(np.float32); SCH[t,key]=a[...,[2,1,0,3]]; return SCH[t,key]
class Film:
    def __init__(s):
        s.D,s.shots,s.cap,s.w=plan(); s.c={}; s.kl=[klumpen(k) for k in ('k1','k2') if os.path.exists(f'bilder/{k}.png')]
        J=json.load(open('stil.json')) if os.path.exists('stil.json') else {}; s.key=J.get('gelb',[]); 
        with wave.open('voice/full.wav') as v: x=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768.; n=v.getframerate()//F
        e=np.sqrt(np.array([np.mean(x[i:i+n]**2) for i in range(0,len(x)-n,n)])); s.laut=np.clip(e/np.percentile(e,92),0,1)
        v=cv2.resize(1-.42*np.clip(np.hypot((X-W/2)/W*1.15,(Y-H/2)/H*1.25)-.32,0,1)[::4,::4],(W,H)); s.vig=v[...,None]
    def bild(s,n):
        if n not in s.c:
            if len(s.c)>3: s.c.pop(next(iter(s.c)))
            s.c[n]=Szene(n)
        return s.c[n]
    def frame(s,t):
        k=max(i for i,z in enumerate(s.shots) if z['t']<=t+1e-6); z=s.shots[k]; B=s.bild(z['bild']); u=t-z['t']; d=z['e']-z['t']; p=min(1,u/max(.8,d)); p=p*(2-p)*.6+p*.4
        z0,dz,x0,x1,y0,y1=MOVES[z.get('kamera','rein')]; punch=.10*math.exp(-u*14); sc=z0+dz*p*.5+punch; rel=(B.d-.35)
        g=sc+dz*p*rel*.7+punch*rel*1.5; sx,sy=x0+(x1-x0)*p,y0+(y1-y0)*p; wk=z.get('wackeln',1)*(5+34*math.exp(-u*3) if z.get('knall') else 5)
        wx,wy=welle(t,wk),welle(t+9,wk); cx,cy=[a*b for a,b in zip(z.get('mitte',[.5,.45]),(W,H))]; fx=np.clip(cx,W*.3,W*.7); 
        mx=fx+(X-fx+(sx+wx)*(.5+rel*.75))/g; my=cy+(Y-cy+(sy+wy)*(.5+rel*.75))/g
        if 'kiefer' in z:   # unteres Gesicht klappt mit der Stimme auf: [x, Mundhöhe, halbe Breite, Kinnhöhe] in Anteilen
            a,b,c,q=z['kiefer']; lt=s.laut[min(len(s.laut)-1,int(t*F))]*.6+s.laut[min(len(s.laut)-1,max(0,int(t*F)-1))]*.4; am=z.get('auf',44)*lt
            v=np.clip((my/H-b)/(q-b),0,1); v=v*v*(3-2*v); aus=np.clip(1-(my/H-q)/.16,0,1); br=np.exp(-((mx/W-a)/c)**4); my=my-am*v*aus*br
        fr=cv2.remap(B.im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for q in range(z.get('regen',0)):
            r=np.random.default_rng(k*100+q); P=.55+.5*r.random(); f=((u+P*r.random())%P)/P; g2=.25+r.random()**2*.9; m=s.kl[q%len(s.kl)]; y=-300+(H+600)*(f**1.4); x=W*r.random()+ (r.random()-.5)*200*f
            if z.get('frei'): x=(x*.2-40) if q%2 else W-x*.2+40   # Gesicht in der Mitte bleibt frei
            lege(fr,m,x,y,g2*520/max(m.shape[:2]),r.random()*360+f*200*(r.random()-.5),weich=max(0,(g2-.75)*14),vy=g2*34)
        if z.get('rauch'):  # Dunst zieht durchs Bild
            r=np.random.default_rng(3); n=cv2.resize(r.random((14,9),np.float32),(W,H*2),interpolation=cv2.INTER_CUBIC); o=int(t*90)%H; m=np.clip(n[o:o+H]-.45,0,1)[...,None]*z['rauch']; fr=np.clip(fr*(1-m)+np.array(z.get('rauchfarbe',[205,212,216]))*m,0,255).astype(np.uint8)
        fr=fr.astype(np.float32)*s.vig; bl=math.exp(-u*(7 if z.get('blitz') else 1e9)) if z.get('blitz') else 0
        if bl>.01: fr=fr*(1-bl)+np.array([190,235,255])*bl*1.05
        fr=(fr-128)*1.06+131+np.random.default_rng(int(t*F)).normal(0,3,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]
        fr=np.clip(fr,0,255).astype(np.uint8)
        for a,b,x in s.cap:
            if a<=t<b:
                q=min(1,(t-a)/.1); e=1+.28*(1-q)**2-.0; X_=x.upper().rstrip('.,:'); sp=schrift(X_,any(i in x for i in s.key)); lege(fr,sp,W/2,1345,e,0)
        if z.get('folgen'):
            q=min(1,max(0,u-.15)/.18)
            if q>0: tap=1-.12*math.exp(-((u-.95)/.07)**2); lege(fr,s.knopf(u>.95),W/2,z.get('knopf_y',1080),(.4+.6*q*(2-q))*tap*(1+.02*math.sin(t*9)),0)
        return fr
    def knopf(s,ja):
        if ('knopf',ja) in SCH: return SCH['knopf',ja]
        im=Image.new('RGBA',(720,230),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((14,24,706,214),95,fill=(0,0,0,110)); d.rounded_rectangle((14,14,706,204),95,fill=(255,255,255,255) if ja else (254,44,85,255)); f=ImageFont.truetype(FT,92); c=(20,20,20,255) if ja else (255,255,255,255)
        if ja: d.line([(90,112),(130,152),(204,70)],fill=c,width=22,joint='curve'); d.text((430,109),'GEFOLGT',font=f,anchor='mm',fill=c)
        else: d.text((360,109),'+ FOLGEN',font=f,anchor='mm',fill=c)
        SCH['knopf',ja]=np.array(im).astype(np.float32)[...,[2,1,0,3]]; return SCH['knopf',ja]
def teil(a,b,o):
    f=Film(); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(f.frame(i/F).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    os.makedirs('roh',exist_ok=True)
    if sys.argv[1]=='tiefe': tiefe()
    elif sys.argv[1]=='bild':
        f=Film(); A=sys.argv[2:]; A=[z['t']+(z['e']-z['t'])*float(A[0][1:]) for z in f.shots] if A[0][0]=='@' else map(float,A)
        for t in A: cv2.imwrite(f'roh/{t:06.2f}.jpg',f.frame(t))
    elif sys.argv[1]=='plan':
        D,S,C,_=plan(); print(D); [print(round(z['t'],2),round(z['e']-z['t'],2),z['bild']) for z in S]
    else:
        N=int(plan()[0]*F); c=[N*i//4 for i in range(5)]; P=[Process(target=teil,args=(c[i],c[i+1],f'roh/t{i}.mp4')) for i in range(4)]; [p.start() for p in P]; [p.join() for p in P]; assert all(p.exitcode==0 for p in P)
        open('roh/l.txt','w').write(''.join(f"file 't{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','roh/l.txt','-i','assets/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True); print('fertig',N/F)
